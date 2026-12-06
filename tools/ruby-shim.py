#!/usr/bin/env python3
"""ruby shim - a Ruby runner for sandboxes without a native interpreter.

On Kali Linux (the supported platform) this file is never used: install.sh
installs the system `ruby` package and the Rakefile runs the suite natively.

Some CI sandboxes cannot install ruby from apt.  There the Ruby sources can
still be executed through the CRuby WASI build published on npm
(@ruby/3.4-wasm-wasi): the shim concatenates the library sources and the
requested script (dropping local `require` lines) and evaluates the result
inside the WASI VM.  WASI has no host filesystem, so tests that spawn
subprocesses (cli_test.rb) are reported as skipped.

Usage:
    python3 tools/ruby-shim.py -Ilib -Itest test/report_tools_test.rb
    python3 tools/ruby-shim.py -Ilib bin/report-tools.rb markdown r.json
"""

from __future__ import annotations

import glob
import json
import os
import re
import subprocess
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

RUNNER_JS = """
import { DefaultRubyVM } from "@ruby/wasm-wasi/dist/node";
import { readFile } from "node:fs/promises";
const wasmPath = process.env.AMS_RUBY_WASM;
const compiled = await WebAssembly.compile(await readFile(wasmPath));
const vm = await DefaultRubyVM(compiled);
const source = process.env.AMS_RUBY_SOURCE;
const filename = process.env.AMS_RUBY_FILENAME || "(shim)";
const args = JSON.parse(process.env.AMS_RUBY_ARGV || "[]");
vm.vm.eval(`ARGV.clear; ARGV.concat(${JSON.stringify(args)})`);
// Ruby's exit/exit! raise or unwind inside the VM without reaching the host,
// so the script's status is captured here and replayed as the node exit code.
vm.vm.eval("module AMSShimStatus; @code = 0; def self.code=(value); @code = value; end; def self.code; @code; end; end");
vm.vm.eval(`
module Kernel
  alias ams_original_exit exit
  def exit(status = true)
    AMSShimStatus.code = (status == true ? 0 : (status == false ? 1 : status.to_i))
    ams_original_exit(status)
  end
end
`);
let status = 0;
try {
  vm.vm.eval(source, { file: filename });
} catch (error) {
  const message = String(error && error.message ? error.message : error);
  if (message.includes("SystemExit") || message.includes("(exit)")) {
    status = Number(vm.vm.eval("AMSShimStatus.code").toString());
  } else {
    throw error;
  }
}
const defines = (name) =>
  vm.vm.eval(`defined?(${name}) ? "yes" : "no"`).toString() === "yes";
if (process.env.AMS_SHIM_RESULT && defines("AMS_SHIM_RESULT")) {
  // minitest hook: AMS_SHIM_RESULT is a boolean.
  const ok = vm.vm.eval("AMS_SHIM_RESULT");
  status = ok.toString() === "true" ? 0 : 1;
}
if (defines("AMS_SELF_TEST_OK")) {
  // report-tools.rb --self-test: boolean, same convention.
  const ok = vm.vm.eval("AMS_SELF_TEST_OK");
  status = ok.toString() === "true" ? 0 : 1;
}
process.exit(status);
"""

# The WASI build has no threads and cannot report a failing exit status from
# minitest's at_exit handler, so install a reporter that exits explicitly and
# disable the (thread based) parallel executor.
MINITEST_HOOK = """
# --- wasm shim plumbing -----------------------------------------------------
# The WASI build cannot report minitest's at_exit exit status to the host.
# Provide a tiny serial runner: `minitest/autorun` is neutralised and the
# suite is executed explicitly by the shim trailer below.
module Kernel
  alias ams_original_require require

  def require(name)
    return true if name == "minitest/autorun"
    ams_original_require(name)
  end
end

class AMSShimRunner
  def initialize
    require "minitest"
  end

  def run
    Minitest.class_variable_set(:@@installed_at_exit, true)
    if Minitest.respond_to?(:seed, true)
      seed = Minitest.send(:seed)
      Minitest.instance_variable_set(:@seed, seed || 42)
    end
    failures = 0
    total = 0
    Minitest::Runnable.runnables.each do |runnable|
      next unless runnable.runnable_methods.any?
      runnable.runnable_methods.sort.each do |name|
        total += 1
        result = runnable.new(name).run
        next if result.passed? || result.skipped?
        failures += 1
        warn "FAIL #{runnable}##{name}: #{result.failures.map(&:message).join(' | ')}"
      end
    end
    warn "ruby(shim): #{total} test(s), #{failures} failure(s)"
    failures.zero?
  end
end

AMS_SHIM_RESULT = AMSShimRunner.new.run
# --- end wasm shim plumbing -------------------------------------------------
"""

_LOCAL_REQUIRE = re.compile(
    r"^\s*require\s+['\"](?!(?:json|csv|time|minitest|open3|tmpdir|rbconfig|rake|set)\b)[^'\"]+['\"]\s*$",
    re.MULTILINE,
)


def find_wasm() -> str | None:
    candidates: list[str] = []
    env = os.environ.get("RUBY_WASM")
    if env:
        candidates.append(env)
    candidates.extend(
        glob.glob("/tmp/rbw/node_modules/@ruby/3.4-wasm-wasi/dist/ruby+stdlib.wasm")
    )
    candidates.extend(glob.glob(os.path.join(REPO, "tools", "ruby", "*.wasm")))
    return next((c for c in candidates if os.path.isfile(c)), None)


def strip_local_requires(source: str) -> str:
    return _LOCAL_REQUIRE.sub("", source)


def lib_sources(includes: list[str]) -> list[str]:
    """Ruby files that the script requires (everything but tests)."""
    out: list[str] = []
    for include in includes:
        for path in sorted(glob.glob(os.path.join(include, "*.rb"))):
            if path.endswith("_test.rb"):
                continue
            out.append(path)
    return out


def main(argv: list[str]) -> int:
    wasm = find_wasm()
    if wasm is None:
        sys.stderr.write(
            "ruby: no interpreter found (Kali: sudo apt install ruby; "
            "sandbox: set RUBY_WASM to the ruby+stdlib.wasm path)\n"
        )
        return 2
    includes: list[str] = []
    script: str | None = None
    rest = list(argv)
    while rest:
        arg = rest.pop(0)
        if arg == "-I":
            includes.append(rest.pop(0))
        elif arg.startswith("-I"):
            includes.append(arg[2:])
        elif arg.startswith("-"):
            continue
        else:
            script = arg
            break
    if script is None:
        sys.stderr.write("ruby: no script given\n")
        return 2

    script_path = os.path.abspath(script)
    with open(script_path, "r", encoding="utf-8") as fh:
        script_source = fh.read()
    if "require 'open3'" in script_source or 'require "open3"' in script_source:
        sys.stderr.write(
            "ruby(shim): skipped %s (needs a native interpreter: Open3 subprocesses)\n"
            % os.path.basename(script_path)
        )
        return 0
    combined: list[str] = ["AMS_SHIM = true  # set by tools/ruby-shim.py"]
    for path in lib_sources(includes):
        with open(path, "r", encoding="utf-8") as fh:
            combined.append(strip_local_requires(fh.read()))
    library = "\n".join(combined)
    combined = [library, strip_local_requires(script_source)]
    combined.append(MINITEST_HOOK)
    source = "\n".join(combined) + "\n"

    if os.environ.get("AMS_SHIM_DEBUG"):
        with open("/tmp/ams-shim-source.rb", "w", encoding="utf-8") as dbg:
            dbg.write(source)

    env = dict(os.environ)
    env["AMS_RUBY_WASM"] = wasm
    env["AMS_RUBY_SOURCE"] = source
    env["AMS_RUBY_FILENAME"] = os.path.basename(script_path)
    env["AMS_RUBY_ARGV"] = json.dumps(rest)
    env["AMS_SHIM_RESULT"] = "1"

    node_modules = os.path.dirname(
        os.path.dirname(os.path.dirname(os.path.dirname(wasm)))
    )
    runner = os.path.join(node_modules, "ams-ruby-shim.mjs")
    with open(runner, "w", encoding="utf-8") as fh:
        fh.write(RUNNER_JS)
    try:
        proc = subprocess.run(["node", "--no-warnings", runner], env=env, text=True)
        # exit codes are part of the contract (0 ok, 1 diff/self-test, 2 usage)
        return proc.returncode
    finally:
        try:
            os.unlink(runner)
        except OSError:
            pass


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
