"""Command line interface for the Android Manifest Analyzer.

Exit codes
    0  clean: no findings
    1  findings present
    2  error (bad input, missing dependency, rule engine failure, ...)
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

from . import __version__, banner
from .analyzer import AaptError, analyze_source, find_aapt2
from . import core as core_module
from .core import load_core
from .history import HistoryError, HistoryStore
from .report import render_json, render_text, write_json
from .rules import DEFAULT_RULE_PACK, RuleEngineError, RulePack
from .severity import Finding, Severity, worst_severity

__all__ = ["build_parser", "main"]

EXIT_CLEAN = 0
EXIT_FINDINGS = 1
EXIT_ERROR = 2

REPO_ROOT = Path(__file__).resolve().parents[2]


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="manifest-analyzer",
        description=(
            "Static security analysis for AndroidManifest.xml files and APKs. "
            "Read-only: the app is never executed."
        ),
        epilog=(
            "exit codes: 0 = clean, 1 = findings, 2 = error. "
            "Examples: ./run.sh AndroidManifest.xml --json out.json "
            "--html report.html --db history.db"
        ),
    )
    parser.add_argument(
        "target",
        nargs="?",
        help="AndroidManifest.xml, an APK/AAB/XAPK, or a directory with extacted manifest",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument("--about", action="store_true", help="print branding links and exit")
    parser.add_argument("--no-banner", action="store_true", help="suppress the startup banner")
    parser.add_argument("--no-color", action="store_true", help="disable ANSI colours")
    parser.add_argument(
        "--format",
        choices=["text", "json", "both"],
        default="text",
        help="primary report format (default: text)",
    )
    parser.add_argument("--json", metavar="PATH", help="write the JSON report (use - for stdout)")
    parser.add_argument("--html", metavar="PATH", help="write an HTML report (via Node.js)")
    parser.add_argument("--db", metavar="PATH", help="append the scan to a SQLite history database")
    parser.add_argument("--aapt-output", metavar="PATH", help="parse 'aapt2 dump xmltree' output")
    parser.add_argument(
        "--engine",
        choices=["auto", "native", "python"],
        default="auto",
        help="rule engine: 'native' = C++ binary, 'python' = built-in port (default: auto)",
    )
    parser.add_argument("--rules", metavar="PATH", default=str(DEFAULT_RULE_PACK),
                        help="rule pack (default: rules/rules.json)")
    parser.add_argument("--min-sdk", type=int, metavar="N",
                        help="minSdkVersion threshold (default 24)")
    parser.add_argument("--permission-multiplier", type=float, metavar="F",
                        help="scale dangerous-permission risk scores (default 1.0)")
    parser.add_argument("--fail-on", choices=[s.value for s in Severity] + ["never"],
                        default=None,
                        help="only exit 1 when the worst finding is at least this severity")
    parser.add_argument("--no-info", action="store_true", help="omit Info findings")
    parser.add_argument("--quiet", "-q", action="store_true", help="only print the summary line")
    parser.add_argument("--verbose", "-v", action="store_true",
                        help="include descriptions, fixes and references")
    parser.add_argument("--no-aapt", action="store_true",
                        help="refuse to decode binary manifests with aapt2")
    parser.add_argument("--list-rules", action="store_true", help="print the loaded rules and exit")
    parser.add_argument("--check-deps", action="store_true",
                        help="report which optional components are available and exit")
    return parser


def _no_banner_requested(args: argparse.Namespace) -> bool:
    return bool(
        args.no_banner
        or args.about
        or args.version
        or args.list_rules
        or args.check_deps
        or args.format in ("json",)
        or args.json
        or args.quiet
        or args.no_color
        or "NO_COLOR" in os.environ
        or not sys.stdout.isatty()
    )


def _print_banner(args: argparse.Namespace) -> None:
    kwargs = {}
    try:
        if args.no_color:
            os.environ["NO_COLOR"] = "1"
        banner.print_banner(no_banner=_no_banner_requested(args))
    except (AttributeError, ValueError):  # stream replaced by a test harness
        pass


def _check_deps() -> int:
    def status(cmd: str | None) -> str:
        return cmd if cmd else "not found"

    aapt2 = find_aapt2()
    node = shutil.which("node")
    sqlite = "bundled (python sqlite3)"
    print(f"python      {sys.version.split()[0]}")
    load_core()
    print(
        f"c core      {core_module.CORE_STATUS}  "
        f"{core_module.CORE_PATH or '(python fallback)'}"
    )
    print(f"rule engine {'native' if (REPO_ROOT / 'build' / 'rule_engine').is_file() else 'python fallback'}")
    print(f"aapt2       {status(aapt2)}")
    print(f"node        {status(node)}")
    print(f"sqlite      {sqlite}")
    print(f"rule pack   {DEFAULT_RULE_PACK}")
    return EXIT_CLEAN


def _list_rules(path: str) -> int:
    pack = RulePack.load(path)
    print(f"rule pack {pack.version} ({len(pack.rules)} rules) from {pack.source}")
    for rule in pack.rules:
        print(
            f"  {rule.get('severity', '?'):8} {rule.get('id', '?'):32} "
            f"{rule.get('cwe', '?'):10} {rule.get('title', '')}"
        )
    for warning in pack.warnings:
        print(f"warning: {warning}", file=sys.stderr)
    return EXIT_CLEAN


def _run_node_html(json_path: str, html_path: str, verbose: bool) -> tuple[bool, str]:
    node = shutil.which("node")
    script = REPO_ROOT / "js" / "generate-report.js"
    if node is None:
        return False, "node.js not found; install nodejs to render HTML reports"
    if not script.is_file():
        return False, f"HTML generator not found at {script}"
    proc = subprocess.run(
        [node, str(script), json_path, "--out", html_path],
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )
    if proc.returncode != 0:
        return False, proc.stderr.strip() or f"node exited {proc.returncode}"
    if verbose and proc.stdout.strip():
        print(proc.stdout.strip(), file=sys.stderr)
    return True, ""


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.about:
        banner.print_about()
        return EXIT_CLEAN
    if args.check_deps:
        _print_banner(args)
        return _check_deps()
    if args.list_rules:
        return _list_rules(args.rules)
    if not args.target:
        parser.print_usage()
        print("manifest-analyzer: error: a target path is required", file=sys.stderr)
        return EXIT_ERROR

    if args.no_color:
        os.environ["NO_COLOR"] = "1"
    _print_banner(args)

    try:
        result = analyze_source(
            args.target,
            rule_pack=args.rules,
            engine_preference=args.engine,
            min_sdk_threshold=args.min_sdk,
            dangerous_permission_multiplier=args.permission_multiplier,
            report_info=not args.no_info,
            aapt_output=args.aapt_output,
            allow_aapt=not args.no_aapt,
            verbose=args.verbose,
        )
    except (AaptError, RuleEngineError, FileNotFoundError, OSError, ValueError) as exc:
        print(f"manifest-analyzer: error: {exc}", file=sys.stderr)
        return EXIT_ERROR

    # -- console -----------------------------------------------------
    text = ""
    if args.format in ("text", "both") and not args.quiet:
        text = render_text(result, verbose=args.verbose, show_meta=True)
    elif args.quiet:
        from .report import summary_line

        print(summary_line(result))

    # -- JSON --------------------------------------------------------
    if args.json:
        if args.json == "-":
            sys.stdout.write(render_json(result) + "\n")
        else:
            write_json(result, args.json)
            if not args.quiet:
                print(f"JSON report written to {args.json}")
    elif args.format == "json" and not args.html and not args.db:
        sys.stdout.write(render_json(result) + "\n")

    # -- HTML (Node.js) ---------------------------------------------
    if args.html:
        import tempfile

        with tempfile.NamedTemporaryFile(
            "w", suffix=".json", delete=False, encoding="utf-8"
        ) as tmp:
            tmp.write(render_json(result))
            tmp_json = tmp.name
        try:
            ok, error = _run_node_html(tmp_json, args.html, args.verbose)
        finally:
            try:
                os.unlink(tmp_json)
            except OSError:
                pass
        if not ok:
            print(f"manifest-analyzer: error: HTML report failed: {error}", file=sys.stderr)
            return EXIT_ERROR
        if not args.quiet:
            print(f"HTML report written to {args.html}")

    # -- SQLite ------------------------------------------------------
    if args.db:
        try:
            with HistoryStore(args.db) as history:
                scan_id = history.record(result)
                totals = history.counts()
            if not args.quiet:
                print(
                    f"history    : scan #{scan_id} stored in {args.db} "
                    f"({totals['scans']} scans, {totals['findings']} findings)"
                )
        except HistoryError as exc:
            print(f"manifest-analyzer: error: {exc}", file=sys.stderr)
            return EXIT_ERROR

    # -- exit code ---------------------------------------------------
    if args.fail_on and args.fail_on != "never":
        worst = worst_severity(result.findings)
        if worst is None:
            return EXIT_CLEAN
        threshold = Severity.parse(args.fail_on)
        return EXIT_FINDINGS if worst.weight >= threshold.weight else EXIT_CLEAN
    if args.fail_on == "never":
        return EXIT_CLEAN
    return result.exit_code


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
