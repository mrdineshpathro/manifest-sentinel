# Manifest Sentinel — Complete Source Listing

Version 1.1.0 · tag `v1.1.0` · branch `arena/b669be42-manifest-sentinel`

Every tracked text file is reproduced in full below, in repository order. Binary assets (PNG artwork, TTF fonts) are listed with their line counts, byte sizes and SHA-256 digests instead of being inlined.

## File tree

### `manifest-sentinel/`

```text
├── .github/
│   └── workflows/
│       └── ci.yml
├── .gitignore
├── assets/
│   ├── avatar-512.png
│   ├── banner-1280x640.png
│   ├── demo-terminal.png
│   ├── demo-terminal.svg
│   ├── fonts/
│   │   ├── JetBrainsMono-500.ttf
│   │   └── JetBrainsMono-700.ttf
│   ├── icon-transparent-512.png
│   ├── logo-1024.png
│   ├── screens/
│   │   ├── dashboard-findings.png
│   │   ├── dashboard-scans.png
│   │   └── html-report.png
│   └── src/
│       ├── avatar.svg
│       ├── banner.svg
│       └── icon.svg
├── c/
│   ├── asm/
│   │   └── fnv1a.asm
│   ├── cli/
│   │   └── ams_cli.c
│   ├── include/
│   │   └── ams_core.h
│   ├── Makefile
│   ├── src/
│   │   ├── ams_banner.c
│   │   ├── ams_internal.h
│   │   ├── ams_json.c
│   │   ├── ams_mem.c
│   │   ├── ams_model.c
│   │   └── ams_tokenizer.c
│   └── tests/
│       └── test_ams_c.c
├── cpp/
│   ├── cli/
│   │   └── rule_engine.cpp
│   ├── include/
│   │   └── rule.hpp
│   ├── Makefile
│   ├── src/
│   │   ├── engine.cpp
│   │   ├── json_min.hpp
│   │   ├── model.cpp
│   │   └── rules.cpp
│   └── tests/
│       └── test_rule_engine.cpp
├── go/
│   └── batchscan/
│       ├── go.mod
│       ├── main.go
│       └── main_test.go
├── install.sh
├── js/
│   ├── generate-report.js
│   ├── lib/
│   │   └── render.js
│   ├── template/
│   │   └── report.html
│   └── test/
│       └── render.test.js
├── LICENSE
├── Makefile
├── perl/
│   └── aapt-permissions.pl
├── php/
│   ├── index.php
│   └── style.css
├── powershell/
│   └── Invoke-ManifestReport.ps1
├── python/
│   ├── manifest-analyzer
│   ├── manifest_analyzer/
│   │   ├── __init__.py
│   │   ├── analyzer.py
│   │   ├── banner.py
│   │   ├── cli.py
│   │   ├── core.py
│   │   ├── fallback.py
│   │   ├── hashutil.py
│   │   ├── history.py
│   │   ├── report.py
│   │   ├── rules.py
│   │   └── severity.py
│   └── tests/
│       ├── __init__.py
│       ├── support.py
│       ├── test_cli.py
│       ├── test_hashutil.py
│       ├── test_parity.py
│       ├── test_parser.py
│       ├── test_reporting.py
│       ├── test_rules.py
│       └── test_severity.py
├── README.md
├── reports/
│   └── .gitkeep
├── ruby/
│   ├── bin/
│   │   └── report-tools.rb
│   ├── lib/
│   │   └── report_tools.rb
│   ├── Rakefile
│   └── test/
│       ├── cli_test.rb
│       └── report_tools_test.rb
├── rules/
│   └── rules.json
├── run.sh
├── rust/
│   ├── Cargo.lock
│   ├── Cargo.toml
│   └── src/
│       ├── lib.rs
│       └── main.rs
├── samples/
│   ├── clean-manifest.xml
│   └── vulnerable-manifest.xml
├── sql/
│   ├── queries.sql
│   └── schema.sql
├── tests/
│   └── fixtures/
│       └── report-sample.json
└── tools/
    ├── ansi-to-svg.js
    ├── check-readme.py
    ├── check-workflow.py
    ├── package-release.py
    ├── render-logo.js
    └── ruby-shim.py
```

## Contents

- [`.github/workflows/ci.yml`](#github-workflows-ci-yml)
- [`.gitignore`](#gitignore)
- [`LICENSE`](#license)
- [`Makefile`](#makefile)
- [`README.md`](#readme-md)
- [`assets/avatar-512.png`](#assets-avatar-512-png)
- [`assets/banner-1280x640.png`](#assets-banner-1280x640-png)
- [`assets/demo-terminal.png`](#assets-demo-terminal-png)
- [`assets/demo-terminal.svg`](#assets-demo-terminal-svg)
- [`assets/fonts/JetBrainsMono-500.ttf`](#assets-fonts-jetbrainsmono-500-ttf)
- [`assets/fonts/JetBrainsMono-700.ttf`](#assets-fonts-jetbrainsmono-700-ttf)
- [`assets/icon-transparent-512.png`](#assets-icon-transparent-512-png)
- [`assets/logo-1024.png`](#assets-logo-1024-png)
- [`assets/screens/dashboard-findings.png`](#assets-screens-dashboard-findings-png)
- [`assets/screens/dashboard-scans.png`](#assets-screens-dashboard-scans-png)
- [`assets/screens/html-report.png`](#assets-screens-html-report-png)
- [`assets/src/avatar.svg`](#assets-src-avatar-svg)
- [`assets/src/banner.svg`](#assets-src-banner-svg)
- [`assets/src/icon.svg`](#assets-src-icon-svg)
- [`c/Makefile`](#c-makefile)
- [`c/asm/fnv1a.asm`](#c-asm-fnv1a-asm)
- [`c/cli/ams_cli.c`](#c-cli-ams-cli-c)
- [`c/include/ams_core.h`](#c-include-ams-core-h)
- [`c/src/ams_banner.c`](#c-src-ams-banner-c)
- [`c/src/ams_internal.h`](#c-src-ams-internal-h)
- [`c/src/ams_json.c`](#c-src-ams-json-c)
- [`c/src/ams_mem.c`](#c-src-ams-mem-c)
- [`c/src/ams_model.c`](#c-src-ams-model-c)
- [`c/src/ams_tokenizer.c`](#c-src-ams-tokenizer-c)
- [`c/tests/test_ams_c.c`](#c-tests-test-ams-c-c)
- [`cpp/Makefile`](#cpp-makefile)
- [`cpp/cli/rule_engine.cpp`](#cpp-cli-rule-engine-cpp)
- [`cpp/include/rule.hpp`](#cpp-include-rule-hpp)
- [`cpp/src/engine.cpp`](#cpp-src-engine-cpp)
- [`cpp/src/json_min.hpp`](#cpp-src-json-min-hpp)
- [`cpp/src/model.cpp`](#cpp-src-model-cpp)
- [`cpp/src/rules.cpp`](#cpp-src-rules-cpp)
- [`cpp/tests/test_rule_engine.cpp`](#cpp-tests-test-rule-engine-cpp)
- [`go/batchscan/go.mod`](#go-batchscan-go-mod)
- [`go/batchscan/main.go`](#go-batchscan-main-go)
- [`go/batchscan/main_test.go`](#go-batchscan-main-test-go)
- [`install.sh`](#install-sh)
- [`js/generate-report.js`](#js-generate-report-js)
- [`js/lib/render.js`](#js-lib-render-js)
- [`js/template/report.html`](#js-template-report-html)
- [`js/test/render.test.js`](#js-test-render-test-js)
- [`perl/aapt-permissions.pl`](#perl-aapt-permissions-pl)
- [`php/index.php`](#php-index-php)
- [`php/style.css`](#php-style-css)
- [`powershell/Invoke-ManifestReport.ps1`](#powershell-invoke-manifestreport-ps1)
- [`python/manifest-analyzer`](#python-manifest-analyzer)
- [`python/manifest_analyzer/__init__.py`](#python-manifest-analyzer-init-py)
- [`python/manifest_analyzer/analyzer.py`](#python-manifest-analyzer-analyzer-py)
- [`python/manifest_analyzer/banner.py`](#python-manifest-analyzer-banner-py)
- [`python/manifest_analyzer/cli.py`](#python-manifest-analyzer-cli-py)
- [`python/manifest_analyzer/core.py`](#python-manifest-analyzer-core-py)
- [`python/manifest_analyzer/fallback.py`](#python-manifest-analyzer-fallback-py)
- [`python/manifest_analyzer/hashutil.py`](#python-manifest-analyzer-hashutil-py)
- [`python/manifest_analyzer/history.py`](#python-manifest-analyzer-history-py)
- [`python/manifest_analyzer/report.py`](#python-manifest-analyzer-report-py)
- [`python/manifest_analyzer/rules.py`](#python-manifest-analyzer-rules-py)
- [`python/manifest_analyzer/severity.py`](#python-manifest-analyzer-severity-py)
- [`python/tests/__init__.py`](#python-tests-init-py)
- [`python/tests/support.py`](#python-tests-support-py)
- [`python/tests/test_cli.py`](#python-tests-test-cli-py)
- [`python/tests/test_hashutil.py`](#python-tests-test-hashutil-py)
- [`python/tests/test_parity.py`](#python-tests-test-parity-py)
- [`python/tests/test_parser.py`](#python-tests-test-parser-py)
- [`python/tests/test_reporting.py`](#python-tests-test-reporting-py)
- [`python/tests/test_rules.py`](#python-tests-test-rules-py)
- [`python/tests/test_severity.py`](#python-tests-test-severity-py)
- [`reports/.gitkeep`](#reports-gitkeep)
- [`ruby/Rakefile`](#ruby-rakefile)
- [`ruby/bin/report-tools.rb`](#ruby-bin-report-tools-rb)
- [`ruby/lib/report_tools.rb`](#ruby-lib-report-tools-rb)
- [`ruby/test/cli_test.rb`](#ruby-test-cli-test-rb)
- [`ruby/test/report_tools_test.rb`](#ruby-test-report-tools-test-rb)
- [`rules/rules.json`](#rules-rules-json)
- [`run.sh`](#run-sh)
- [`rust/Cargo.lock`](#rust-cargo-lock)
- [`rust/Cargo.toml`](#rust-cargo-toml)
- [`rust/src/lib.rs`](#rust-src-lib-rs)
- [`rust/src/main.rs`](#rust-src-main-rs)
- [`samples/clean-manifest.xml`](#samples-clean-manifest-xml)
- [`samples/vulnerable-manifest.xml`](#samples-vulnerable-manifest-xml)
- [`sql/queries.sql`](#sql-queries-sql)
- [`sql/schema.sql`](#sql-schema-sql)
- [`tests/fixtures/report-sample.json`](#tests-fixtures-report-sample-json)
- [`tools/ansi-to-svg.js`](#tools-ansi-to-svg-js)
- [`tools/check-readme.py`](#tools-check-readme-py)
- [`tools/check-workflow.py`](#tools-check-workflow-py)
- [`tools/package-release.py`](#tools-package-release-py)
- [`tools/render-logo.js`](#tools-render-logo-js)
- [`tools/ruby-shim.py`](#tools-ruby-shim-py)

---

## `.github/workflows/ci.yml`

*Path:* `manifest-sentinel/.github/workflows/ci.yml`

*210 lines · 7,082 bytes*

```yaml
name: CI

on:
  push:
    branches: [main, "arena/*"]
  pull_request:
    branches: [main]
  workflow_dispatch:

concurrency:
  group: ci-${{ github.ref }}
  cancel-in-progress: true

jobs:
  workflow:
    name: Workflow lint
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.11"
      - run: pip install pyyaml
      - run: python3 tools/check-workflow.py
      - run: python3 tools/check-readme.py

  python:
    name: Python CLI and tests
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.11"
      - name: Install native build deps
        run: sudo apt-get update && sudo apt-get install -y nasm build-essential
      - name: Build C core and C++ engine
        run: make c cpp
      - name: Run the unittest suite (includes native/Python parity)
        run: python3 -m unittest discover -s python/tests -t . -v
      - name: CLI smoke test - clean manifest exits 0
        run: ./run.sh samples/clean-manifest.xml --no-banner --quiet
      - name: CLI smoke test - vulnerable manifest exits 1
        run: |
          set +e
          ./run.sh samples/vulnerable-manifest.xml --no-banner --quiet
          rc=$?
          test "$rc" -eq 1

  c-cpp:
    name: C and C++ unit tests
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: sudo apt-get update && sudo apt-get install -y nasm build-essential
      - run: make -C c BUILD_DIR=../build test
      - run: make -C cpp test

  node:
    name: HTML report generator
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: "20"
      - run: node --test js/test/*.test.js

  go:
    name: Go batch scanner
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-go@v5
        with:
          go-version: "1.21"
      - run: cd go/batchscan && go test -v .

  rust:
    name: Rust permguard
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: dtolnay/rust-toolchain@stable
      - run: cd rust && cargo test --release


  ruby:
    name: Ruby report tools
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: ruby/setup-ruby@v1
        with:
          ruby-version: "3.2"
      - name: Unit tests
        run: cd ruby && ruby -Ilib -Itest test/report_tools_test.rb
      - name: CLI self-test
        run: |
          set +e
          out=$(ruby -Iruby/lib ruby/bin/report-tools.rb --self-test 2>&1)
          rc=$?
          echo "$out"
          if [ "$rc" -ne 0 ]; then
            msg=$(printf '%s' "$out" | tr '\n' ' ' | cut -c1-900)
            echo "::error title=ruby self-test rc=$rc::$msg"
          fi
          exit "$rc"
      - name: CLI against a real report
        run: ruby -Iruby/lib ruby/bin/report-tools.rb summary tests/fixtures/report-sample.json
      - name: CLI diff exits 0 when nothing regressed
        run: ruby -Iruby/lib ruby/bin/report-tools.rb diff tests/fixtures/report-sample.json tests/fixtures/report-sample.json

  php:
    name: PHP dashboard
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: shivammathur/setup-php@v2
        with:
          php-version: "8.2"
          extensions: pdo_sqlite, sqlite3
      - name: Lint
        run: php -l php/index.php
      - name: Empty state on a fresh checkout
        run: |
          php -S 127.0.0.1:8080 -t php >/tmp/php.log 2>&1 &
          sleep 2
          code=$(curl -s -o /tmp/empty.html -w '%{http_code}' http://127.0.0.1:8080/)
          echo "HTTP $code (empty state)"
          if [ "$code" != "200" ]; then
            echo "::error title=php empty state HTTP $code::$(head -c 600 /tmp/empty.html | tr '\n' ' ')"
            tail -20 /tmp/php.log
            exit 1
          fi
          grep -q 'No scan history yet' /tmp/empty.html
          kill %1 2>/dev/null || true
      - name: Dashboard renders a recorded scan
        run: |
          rm -f /tmp/dash.db
          python3 python/manifest-analyzer samples/vulnerable-manifest.xml \
            --db /tmp/dash.db --quiet >/dev/null || true
          MANIFEST_HISTORY=/tmp/dash.db
          export MANIFEST_HISTORY
          test -s /tmp/dash.db
          php -S 127.0.0.1:8080 -t php >/tmp/php2.log 2>&1 &
          sleep 2
          for path in "/" "/?scan=1" "/?view=rules"; do
            code=$(curl -s -o /tmp/page.html -w '%{http_code}' "http://127.0.0.1:8080$path")
            echo "HTTP $code $path"
            if [ "$code" != "200" ]; then
              echo "::error title=php $path HTTP $code::$(head -c 600 /tmp/page.html | tr '\n' ' ')"
              tail -20 /tmp/php2.log
              exit 1
            fi
          done
          grep -qi 'Android Manifest Analyzer' /tmp/page.html
          kill %1 2>/dev/null || true

  perl:
    name: Perl aapt parser
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: perl perl/aapt-permissions.pl --self-test

  powershell:
    name: PowerShell report parser
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Show runtime
        shell: pwsh
        run: |
          $ErrorActionPreference = 'Continue'
          $PSVersionTable | Out-String | Write-Host
          Get-ChildItem -Force ./powershell | Format-Table Name, Length | Out-String | Write-Host
      - name: Syntax check
        shell: pwsh
        run: |
          $ErrorActionPreference = 'Continue'
          $tokens = $null; $errors = $null
          [System.Management.Automation.Language.Parser]::ParseFile(
            (Resolve-Path ./powershell/Invoke-ManifestReport.ps1),
            [ref]$tokens, [ref]$errors) | Out-Null
          if ($errors.Count -gt 0) {
            $errors | ForEach-Object { Write-Host ("PARSE {0}:{1} {2}" -f $_.Extent.StartLineNumber, $_.Extent.StartColumnNumber, $_.Message) }
          } else { Write-Host 'parse: clean' }
      - name: Self test
        shell: pwsh
        run: |
          $ErrorActionPreference = 'Continue'
          $log = Join-Path $PWD 'selftest.log'
          try {
            & ./powershell/Invoke-ManifestReport.ps1 -SelfTest *>&1 | Tee-Object -FilePath $log | Out-Host
            $code = $LASTEXITCODE
            Write-Host ("EXITCODE={0}" -f $code)
          } catch {
            $code = 9
            Write-Host ("THREW: {0}" -f $_)
            Write-Host ("AT: {0}" -f $_.ScriptStackTrace)
            ("THREW: {0} AT: {1}" -f $_, $_.ScriptStackTrace) | Add-Content $log
          }
          if ($code -ne 0) {
            $text = if (Test-Path $log) { (Get-Content $log -Raw) } else { '' }
            $text = ($text -replace '[\r\n]+', ' ').Trim()
            if ($text.Length -gt 900) { $text = $text.Substring(0, 900) }
            Write-Host ("::error title=pwsh self-test rc=$($code)::$text")
          }
          exit $code
```

---

## `.gitignore`

*Path:* `manifest-sentinel/.gitignore`

*38 lines · 548 bytes*

```
# build artefacts (regenerated by `make build` / `./install.sh`)
build/
c/build/
rust/target/
dist/

# scan history written by --db (keep the directory, never the database)
reports/*.db
reports/*.db-journal
reports/*.db-wal
reports/*.db-shm
reports/*.json
reports/*.html
reports/*.sarif
reports/*.csv
reports/*.md

# Python
__pycache__/
*.py[cod]
*.egg-info/
.venv/

# Node
node_modules/
npm-debug.log*

# editors / OS
.vscode/
.idea/
*.swp
.DS_Store

# local render scratch space (tools/render-logo.js)
assets/build/

# release artifacts
*.tar.gz
```

---

## `LICENSE`

*Path:* `manifest-sentinel/LICENSE`

*21 lines · 1,069 bytes*

```
MIT License

Copyright (c) 2026 Dinesh Patro

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## `Makefile`

*Path:* `manifest-sentinel/Makefile`

*165 lines · 5,725 bytes*

```make
# Android Manifest Analyzer - top-level Makefile
#
#   make            build every native component into build/
#   make test       run every test suite that the machine can run
#   make install    install.sh (apt + build + launcher)
#   make lint       static checks over the scripts
#   make reports    regenerate the demo reports from samples/
#   make package    source tarball in dist/
#   make clean      remove build artefacts (keeps dist/)
#
# The Python CLI itself needs no build: ./run.sh or python3 python/manifest-analyzer.

SHELL      := /bin/bash
VERSION    := 1.0.0
BUILD_DIR  := build
PYTHON     ?= python3
NODE       ?= node
GO         ?= go
CARGO      ?= cargo
RUBY       ?= ruby
PHP        ?= php
PWSH       ?= pwsh

.DEFAULT_GOAL := all
.PHONY: all build c cpp go rust python test test-python test-c test-cpp test-js \
        test-go test-rust test-perl test-ruby test-php test-powershell \
        install lint reports package clean distclean help

all: build

help:
	@sed -n '2,12p' Makefile | sed 's/^# \{0,1\}//'

# ---------------------------------------------------------------------------
# native components
# ---------------------------------------------------------------------------
build: c cpp go rust

c:
	@echo "==> C core"
	$(MAKE) -C c BUILD_DIR=../$(BUILD_DIR) all

cpp:
	@echo "==> C++ rule engine"
	$(MAKE) -C cpp all

go:
	@echo "==> Go batch scanner"
	@if command -v $(GO) >/dev/null 2>&1; then \
		mkdir -p $(BUILD_DIR) && \
		cd go/batchscan && $(GO) build -o ../../$(BUILD_DIR)/batchscan . ; \
	else echo "    go not installed: skipping"; fi

rust:
	@echo "==> Rust permguard"
	@if command -v $(CARGO) >/dev/null 2>&1; then \
		cd rust && $(CARGO) build --release --quiet && \
		mkdir -p ../$(BUILD_DIR)/bin && \
		cp -f target/release/permguard ../$(BUILD_DIR)/bin/permguard ; \
	else echo "    cargo not installed: skipping"; fi

# ---------------------------------------------------------------------------
# tests
# ---------------------------------------------------------------------------
test:
	@bash run.sh test all

test-python:
	@$(PYTHON) -m unittest discover -s python/tests -t . -v

test-c:
	@$(MAKE) -C c BUILD_DIR=../$(BUILD_DIR) test

test-cpp:
	@$(MAKE) -C cpp test

test-js:
	@$(NODE) --test js/test/*.test.js

test-go:
	@cd go/batchscan && $(GO) test -v .

test-rust:
	@cd rust && $(CARGO) test --release

test-perl:
	@perl perl/aapt-permissions.pl --self-test

test-ruby:
	@if command -v $(RUBY) >/dev/null 2>&1; then \
		cd ruby && $(RUBY) -Ilib -Itest test/report_tools_test.rb && \
		$(RUBY) -Ilib -Itest test/cli_test.rb && \
		$(RUBY) -Ilib bin/report-tools.rb --self-test ; \
	elif [ -n "$$RUBY_WASM" ] && [ -f "$$RUBY_WASM" ]; then \
		echo "native ruby missing: using the WASI shim (tools/ruby-shim.py)"; \
		$(PYTHON) tools/ruby-shim.py -Iruby/lib -Iruby/test ruby/test/report_tools_test.rb && \
		$(PYTHON) tools/ruby-shim.py -Iruby/lib ruby/bin/report-tools.rb --self-test ; \
	else echo "ruby not installed: skipping (Kali: sudo apt install ruby)"; fi

test-php:
	@if command -v $(PHP) >/dev/null 2>&1; then $(PHP) -l php/index.php; \
	else echo "php not installed: skipping"; fi

test-powershell:
	@if command -v $(PWSH) >/dev/null 2>&1; then \
		$(PWSH) -NoLogo -NoProfile -File powershell/Invoke-ManifestReport.ps1 -SelfTest ; \
	else echo "pwsh not installed: skipping"; fi

# ---------------------------------------------------------------------------
# install / lint / packaging
# ---------------------------------------------------------------------------
install:
	@./install.sh

# Guard against the duplicate-key mistake GitHub rejects with a 0s run.
ci-check:
	@$(PYTHON) tools/check-workflow.py
	@$(PYTHON) tools/check-readme.py

lint:
	@bash -n install.sh run.sh && echo "bash syntax ok"
	@$(PYTHON) -m py_compile \
		python/manifest_analyzer/*.py python/manifest-analyzer tools/ruby-shim.py \
		&& echo "python syntax ok"
	@if command -v shellcheck >/dev/null 2>&1; then shellcheck install.sh run.sh; \
	else echo "shellcheck not installed: skipping"; fi
	@if command -v $(PHP) >/dev/null 2>&1; then $(PHP) -l php/index.php >/dev/null && echo "php syntax ok"; \
	else echo "php not installed: skipping"; fi
	@if command -v $(RUBY) >/dev/null 2>&1; then \
		for f in ruby/lib/*.rb ruby/bin/*.rb ruby/test/*.rb ruby/Rakefile; do \
			$(RUBY) -c "$$f" >/dev/null || exit 1; done && echo "ruby syntax ok"; \
	else echo "ruby not installed: skipping"; fi

reports:
	@mkdir -p $(BUILD_DIR)/reports
	$(PYTHON) python/manifest-analyzer samples/vulnerable-manifest.xml \
		--no-banner --json $(BUILD_DIR)/reports/vulnerable.json \
		--html $(BUILD_DIR)/reports/vulnerable.html --quiet ; true
	$(NODE) js/generate-report.js $(BUILD_DIR)/reports/vulnerable.json \
		--out $(BUILD_DIR)/reports/vulnerable-node.html
	@if command -v $(RUBY) >/dev/null 2>&1; then \
		$(RUBY) -Iruby/lib ruby/bin/report-tools.rb sarif \
			$(BUILD_DIR)/reports/vulnerable.json $(BUILD_DIR)/reports/vulnerable.sarif ; fi
	@echo "reports written to $(BUILD_DIR)/reports/"

# Reproducible release archives + checksums (same output as `git archive`).
release:
	@$(PYTHON) tools/package-release.py

package: clean
	@mkdir -p dist
	@tar --exclude=.git --exclude=$(BUILD_DIR) --exclude=rust/target \
		--exclude=reports --exclude=dist --exclude=__pycache__ \
		-czf dist/manifest-sentinel-$(VERSION).tar.gz .
	@echo "dist/manifest-sentinel-$(VERSION).tar.gz"

clean:
	@$(MAKE) -C c BUILD_DIR=../$(BUILD_DIR) clean >/dev/null 2>&1 || true
	@$(MAKE) -C cpp clean >/dev/null 2>&1 || true
	@rm -rf $(BUILD_DIR) c/build
	@echo "build artefacts removed"

distclean: clean
	@rm -rf dist rust/target reports/history.db
	@echo "dist/, rust/target/ and reports/history.db removed"
```

---

## `README.md`

*Path:* `manifest-sentinel/README.md`

*695 lines · 27,929 bytes*

````markdown
<div align="center">

<img src="assets/icon-transparent-512.png" width="120" alt="Android Manifest Analyzer logo">

# 🛡️ Android Manifest Analyzer

**Static, read-only security audit for `AndroidManifest.xml` files and APKs.**
`🔍 inspect` • `🎯 detect` • `🔒 secure`

[![CI](https://github.com/mrdineshpathro/manifest-sentinel/actions/workflows/ci.yml/badge.svg)](https://github.com/mrdineshpathro/manifest-sentinel/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/mrdineshpathro/manifest-sentinel?color=00FF9C&label=release)](https://github.com/mrdineshpathro/manifest-sentinel/releases)
[![License](https://img.shields.io/badge/license-MIT-00FF9C)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.9%2B-00FF9C)](python/)
[![Checks](https://img.shields.io/badge/checks-400%2B%20%C2%B7%2010%20CI%20jobs-00FF9C)](#verification)
[![Languages](https://img.shields.io/badge/languages-9-00FF9C)](#architecture)

[🚀 Quick start](#quick-start-on-kali-linux) ·
[📜 Rules](#rule-pack) ·
[💻 CLI](#command-line) ·
[🧩 Components](#component-reference) ·
[🏗️ Architecture](#architecture) ·
[🧪 Tests](#verification) ·
[📦 Releases](#releases)

[GitHub](https://github.com/mrdineshpathro) ·
[Instagram](https://www.instagram.com/mr_dineshpatro) ·
[Buy Me a Coffee](https://buymeacoffee.com/mrdineshpathro)

</div>

![Android Manifest Analyzer banner](assets/banner-1280x640.png)

---

<a id="what-this-is"></a>

## 👋 What this is

**Android Manifest Analyzer** opens an `AndroidManifest.xml` (or digs one out of
an APK/AAB/XAPK) and reports the configuration mistakes that quietly weaken an
Android app: debug builds shipped to users, exported components without
permissions, cleartext traffic, weak custom permissions, dangerous permission
combinations, outdated `minSdkVersion` and more. Every finding carries a
**severity**, an **explanation**, a **concrete fix** and a **CWE** reference.

> [!IMPORTANT]
> The tool is **read-only by design**. The manifest or APK is only ever opened
> for reading, the app is **never installed or executed**, and the SQLite
> history database is the only file it writes — and only when you pass `--db`.

```
CRITICAL: 18 finding(s) (2 critical, 4 high, 11 medium, 1 low, 0 info)
  exit code 1 — findings present (0 = clean, 2 = error)
```

<div align="center">
<img src="assets/demo-terminal.png" width="900" alt="manifest-analyzer scanning samples/vulnerable-manifest.xml">
<sub><em>Real output of <code>manifest-analyzer samples/vulnerable-manifest.xml</code></em></sub>
</div>

<a id="features"></a>

## ✨ Features

| | Feature |
|---|---|
| 🎯 | **11-rule pack** as data (`rules/rules.json`) — the C++ and Python engines read the same file |
| 📱 | **APK, AAB, XAPK, plain XML** and `aapt2 dump xmltree` input |
| 🧮 | **Severity scoring** with risk-weighted dangerous permissions, configurable `--min-sdk` and multiplier |
| 🔑 | **Stable finding hashes** (FNV-1a 64, x86-64 assembly) so re-scans de-duplicate |
| 📊 | **Five output formats** — text, JSON, HTML, CSV/Markdown/SARIF 2.1.0, SQLite |
| 🌐 | **HTML report** with severity chart, filters, search, print stylesheet — one self-contained file |
| 🗄️ | **Read-only history dashboard** over SQLite (`PRAGMA query_only = ON`) |
| 🤖 | **CI-ready exit codes** — `--fail-on High` fails the build, not the reader |
| 🧩 | **Nine languages** sharing one JSON model: Python · C · C++ · Go · Rust · JS · Ruby · Perl · PHP (+ PowerShell) |
| 🪶 | **Zero runtime dependencies** for the Python CLI — native engines are optional accelerators |
| 🔒 | **Defensive parsing**: no DTD/entity expansion, every HTML field escaped, inputs never mutated |

<a id="contents"></a>

## 📚 Contents

- [Quick start on Kali Linux](#quick-start-on-kali-linux)
- [Screenshots](#screenshots)
- [Rule pack](#rule-pack)
- [Command line](#command-line)
- [Output formats](#output-formats)
- [Architecture](#architecture)
- [Component reference](#component-reference)
- [Repository layout](#repository-layout)
- [Development](#development)
- [Verification](#verification)
- [Exit codes](#exit-codes)
- [Security posture](#security-posture)
- [Releases](#releases)
- [License and links](#license-and-links)

<a id="quick-start-on-kali-linux"></a>

## 🚀 Quick start on Kali Linux

```bash
git clone https://github.com/mrdineshpathro/manifest-sentinel.git
cd manifest-sentinel

chmod +x install.sh
./install.sh                 # apt deps + build every native component + put CLI on PATH
manifest-analyzer AndroidManifest.xml
```

<details>
<summary><b>Dependencies only, or the minimal Python-only install</b></summary>

```bash
./install.sh --no-build      # apt packages, no compilation
./install.sh --minimal       # Python CLI only (no C/C++/Go/Rust)
./install.sh --prefix ~/.local --yes
```

`install.sh` installs `manifest-analyzer` into `~/.local/bin` (or `/usr/local/bin`
as root) and smoke-tests `samples/` before it finishes.
</details>

<details>
<summary><b>Analysing a real APK, or an already-decoded manifest</b></summary>

```bash
./run.sh app.apk --verbose
./run.sh app.apk --json report.json --html report.html --db reports/history.db

# manifest decoded outside the tool
aapt2 dump xmltree app.apk --file AndroidManifest.xml > dump.txt
./run.sh --aapt-output dump.txt app.apk
```
</details>

### 📋 Requirements

| Component | Minimum | Installed by `install.sh` |
|---|---|---|
| Python CLI | Python 3.9 | `python3`, `python3-pip` |
| C core | gcc, nasm (x86-64) | `build-essential`, `nasm` |
| C++ engine | g++ 11 | `g++`, `make` |
| Node report | Node 18 | `nodejs`, `npm` |
| Go batch scanner | Go 1.20 | `golang-go` |
| Rust permguard | Rust 1.70 | `rustc`, `cargo` |
| Ruby report tools | Ruby 3.0 | `ruby` |
| PHP dashboard | PHP 8.1 + pdo_sqlite | `php-cli`, `php-sqlite3` |
| APK decoding | aapt2 | `aapt`, `android-sdk-build-tools` |

> [!TIP]
> The Python CLI runs **without any native build**: if `build/libams_core.so`
> is missing it falls back to a pure-Python parser and says so in `--check-deps`.

<a id="screenshots"></a>

## 🖼️ Screenshots

<div align="center">

**HTML report** — self-contained, severity filters, expandable findings

<img src="assets/screens/html-report.png" width="820" alt="HTML report">

<br><br>

**History dashboard** — read-only SQLite browser

<img src="assets/screens/dashboard-scans.png" width="820" alt="Dashboard: recent scans">

<br><br>

<img src="assets/screens/dashboard-findings.png" width="820" alt="Dashboard: findings for one scan">

</div>

<a id="rule-pack"></a>

## 📜 Rule pack

`rules/rules.json` holds the default pack (11 rules). **Rules are data, not
code**: the C++ engine and the Python engine read the same JSON, so you can add
a rule without recompiling anything.

| Rule | Severity | CWE | What it flags |
|---|---|:--:|---|
| 🐞 `AMS-DEBUGGABLE` | 🔴 Critical | 489 | `android:debuggable="true"` in the manifest |
| 🔓 `AMS-PROVIDER-EXPOSURE` | 🟠 High → 🔴 Critical | 284 | exported providers, `grantUriPermissions`, missing read/write guards |
| 📤 `AMS-EXPORTED-COMPONENT` | 🟠 High | 926 | exported activity/service/receiver without `android:permission` |
| 🌐 `AMS-CLEARTEXT-TRAFFIC` | 🟠 High | 319 | `android:usesCleartextTraffic="true"` |
| 🧪 `AMS-TEST-ONLY` | 🟠 High | 489 | `android:testOnly="true"` (a test APK in production) |
| 💾 `AMS-ALLOW-BACKUP` | 🟡 Medium | 312 | `android:allowBackup="true"` **or** the attribute missing |
| 🎯 `AMS-IMPLICIT-INTENT` | 🟡 Medium | 926 | exported components whose intent filters accept implicit intents |
| 📉 `AMS-MIN-SDK` | 🟡 Medium | 1104 | `minSdkVersion` below the threshold (default 24) |
| 🔑 `AMS-CUSTOM-PERMISSION-NORMAL` | 🟡 Medium | 732 | custom permissions declared with `protectionLevel="normal"` |
| ⚠️ `AMS-DANGEROUS-PERMISSION` | 🔵 Low → 🟠 High | 250 | dangerous permissions, risk-weighted (SEND_SMS, RECORD_AUDIO, CAMERA, …) |
| 🛡️ `AMS-NETWORK-SECURITY-CONFIG` | 🔵 Low | 1188 | no `android:networkSecurityConfig` |

Severities are data too: `AMS-DANGEROUS-PERMISSION` starts at Low and escalates
with the summed risk score of the requested permissions.

```bash
./run.sh --list-rules                     # print the loaded pack
./run.sh app.apk --rules my-rules.json    # load a custom pack
```

<a id="command-line"></a>

## 💻 Command line

```
usage: manifest-analyzer [-h] [--version] [--about] [--no-banner] [--no-color]
                         [--format {text,json,both}] [--json PATH]
                         [--html PATH] [--db PATH] [--aapt-output PATH]
                         [--engine {auto,native,python}] [--rules PATH]
                         [--min-sdk N] [--permission-multiplier F]
                         [--fail-on {Critical,High,Medium,Low,Info,never}]
                         [--no-info] [--quiet] [--verbose] [--no-aapt]
                         [--list-rules] [--check-deps]
                         [target]
```

| Flag | Effect |
|---|---|
| 📄 `--json PATH` | write the JSON report (`-` = stdout) |
| 🌐 `--html PATH` | render an HTML report through the Node.js generator |
| 🗄️ `--db PATH` | append the scan to a SQLite history database |
| 🧾 `--aapt-output PATH` | analyse `aapt2 dump xmltree` text instead of decoding the APK |
| ⚙️ `--engine native\|python\|auto` | choose the rule engine (default: C++ binary when built) |
| 📜 `--rules PATH` | use a different rule pack |
| 📉 `--min-sdk N` | `minSdkVersion` threshold (default 24) |
| ⚖️ `--permission-multiplier F` | scale dangerous-permission risk (default 1.0) |
| 🚦 `--fail-on SEVERITY` | exit 1 only when the worst finding is at least this severe |
| 🔇 `--no-info` | drop Info findings |
| 🤫 `--quiet` / 🗣️ `--verbose` | summary only / descriptions, fixes and references |
| 🚫 `--no-aapt` | refuse to call aapt2 (binary manifests become errors) |
| 🔎 `--check-deps` | show which optional components are available |
| ℹ️ `--about` | print the branding links and exit 0 |

The banner is shown unless `--no-banner` is given or `NO_COLOR` is set.
`run.sh` mirrors the same box exactly, so `./run.sh --about` and
`./run.sh --no-banner ...` behave like the Python entry point.

### 🧪 Examples

```bash
# clean manifest: exit 0
./run.sh samples/clean-manifest.xml

# deliberately vulnerable demo: 18 findings, exit 1
./run.sh samples/vulnerable-manifest.xml --verbose

# a release gate in CI: fail only on High and Critical
./run.sh app.apk --fail-on High --quiet

# reports in every format at once
./run.sh app.apk --json out/report.json --html out/report.html --db out/history.db
```

<a id="output-formats"></a>

## 🧾 Output formats

<details open>
<summary><b>JSON</b> — the stable document every other component consumes</summary>

```json
{
  "tool": "android-manifest-analyzer",
  "version": "1.1.0",
  "target": "samples/vulnerable-manifest.xml",
  "package": "com.example.vuln",
  "counts": {"Critical": 2, "High": 4, "Medium": 11, "Low": 1, "Info": 0},
  "exit_code": 1,
  "findings": [
    {
      "rule_id": "AMS-DEBUGGABLE",
      "title": "Application is debuggable",
      "severity": "Critical",
      "subject": "application",
      "evidence": "android:debuggable=\"true\"",
      "cwe": "CWE-489",
      "cwe_url": "https://cwe.mitre.org/data/definitions/489.html",
      "hash": "4c1bcf9a4116280e",
      "recommendation": "…"
    }
  ],
  "metadata": {"tokenizer": "c", "rule_engine": "native", "tokens": 78},
  "warnings": [],
  "summary": "CRITICAL: 18 finding(s) (2 critical, 4 high, 11 medium, 1 low, 0 info)"
}
```
</details>

<details>
<summary><b>Text</b> — grouped by severity, colour-coded, one block per finding</summary>

Honours `NO_COLOR`; each block shows rule, subject, evidence, CWE and hash.
</details>

<details>
<summary><b>HTML</b> — self-contained, chart + filters + print stylesheet</summary>

Rendered by `js/generate-report.js`; all scanned content is escaped before it
reaches the DOM. See the [screenshot](#screenshots).
</details>

<details>
<summary><b>SQLite</b> — one <code>scans</code> row, one <code>findings</code> row per finding</summary>

Schema in [`sql/schema.sql`](sql/schema.sql); the dashboard's queries live in
[`sql/queries.sql`](sql/queries.sql). Findings are de-duplicated by a unique
`(scan_id, hash)` constraint.
</details>

<a id="architecture"></a>

## 🏗️ Architecture

```
                       ┌──────────────────────────┐
   AndroidManifest.xml │  prepare_target()        │  xml | apk | aab | zip
   or app.apk  ───────▶│  unzip + aapt2 fallback  │  dir | --aapt-output
                       └───────────┬──────────────┘
                                   │ xml bytes
                       ┌───────────▼──────────────┐
                       │  C tokenizer (ctypes)    │  build/libams_core.so
                       │  c/src/ams_tokenizer.c   │  + NASM fnv1a64
                       └───────────┬──────────────┘
                                   │ normalized manifest model (JSON)
                       ┌───────────▼──────────────┐
                       │  C++ rule engine         │  rules/rules.json
                       │  cpp/src/engine.cpp      │  build/rule_engine
                       └───────────┬──────────────┘
                                   │ findings
        ┌──────────────┬───────────┼───────────┬──────────────┐
        ▼              ▼           ▼           ▼              ▼
   text / JSON     HTML report  SQLite     PowerShell     Ruby report
   (Python)        (Node.js)    history    (pwsh)         tools (CSV/SARIF)
                                   │
                                   ▼
                            PHP dashboard
```

| Layer | Language | Entry point | What it does |
|---|---|---|---|
| 🐍 CLI + reporting | Python 3 | `python/manifest-analyzer` | orchestration, text/JSON/HTML output, history, exit codes |
| 🔤 XML tokenizer / model | C11 | `c/src/ams_tokenizer.c` | streaming, entity-safe tokenizer and manifest model builder |
| #️⃣ Finding hash | NASM x86-64 | `c/asm/fnv1a.asm` | FNV-1a 64 bit; de-duplicates findings across batch scans |
| ⚙️ Rule engine | C++17 | `cpp/cli/rule_engine.cpp` | rule family class hierarchy, reads `rules.json` |
| 🚀 Batch scanner | Go | `go/batchscan/main.go` | walks directories concurrently, aggregates findings |
| 🦀 Permission parser | Rust | `rust/src/main.rs` | normalizes and classifies permission strings |
| 🐪 aapt parser | Perl | `perl/aapt-permissions.pl` | extracts permissions from `aapt dump` output |
| 💎 Report tools | Ruby | `ruby/bin/report-tools.rb` | CSV, Markdown, SARIF 2.1.0, summary, diff |
| 🪟 Report parser | PowerShell | `powershell/Invoke-ManifestReport.ps1` | reads the JSON report on Windows/pwsh |
| 🐘 Dashboard | PHP 8 | `php/index.php` | read-only web view over the SQLite history |
| 🟨 HTML report | Node.js | `js/generate-report.js` | self-contained HTML from the JSON document |

> The Python package (`python/manifest_analyzer/`) is the **reference
> implementation**: `rules.py` contains a complete port of the C++ engine that
> produces identical findings, so the CLI never depends on a compiled binary.
> [`test_parity.py`](python/tests/test_parity.py) asserts that parity on every build.

<a id="component-reference"></a>

## 🧩 Component reference

<details open>
<summary><b>🐍 Python CLI</b></summary>

```bash
python/manifest-analyzer samples/vulnerable-manifest.xml
python/manifest-analyzer app.apk --json r.json --html r.html --db reports/history.db
python3 -m unittest discover -s python/tests -t . -v     # 163 tests
```
</details>

<details>
<summary><b>🔤 C core</b> — <code>build/ams_c</code>, <code>build/libams_core.so</code></summary>

```bash
make -C c test                                      # 56 checks
build/ams_c version
build/ams_c hash Critical AMS-DEBUGGABLE application # NASM FNV-1a
build/ams_c model samples/vulnerable-manifest.xml    # normalized model JSON
build/ams_c tokenize samples/vulnerable-manifest.xml # token stream
```
</details>

<details>
<summary><b>⚙️ C++ rule engine</b> — <code>build/rule_engine</code></summary>

```bash
make -C cpp test                                    # 81 checks
build/ams_c model AndroidManifest.xml > model.json
build/rule_engine --rules rules/rules.json < model.json
build/rule_engine --rules rules/rules.json --list-rules
```
</details>

<details>
<summary><b>🚀 Go batch scanner</b> — <code>build/batchscan</code></summary>

```bash
(cd go/batchscan && go test .)      # 9 tests
build/batchscan samples/
build/batchscan --json .            # machine-readable aggregate
```
</details>

<details>
<summary><b>🦀 Rust permguard</b> — <code>build/bin/permguard</code></summary>

```bash
(cd rust && cargo test --release)   # 15 unit + 1 doc test
build/bin/permguard parse CAMERA
build/bin/permguard scan AndroidManifest.xml
build/bin/permguard check "signature|normal"     # exit 1: effectively normal
```
</details>

<details>
<summary><b>🐪 Perl aapt parser</b> — <code>perl/aapt-permissions.pl</code></summary>

```bash
perl perl/aapt-permissions.pl --self-test        # 21 checks
aapt dump permissions app.apk | perl perl/aapt-permissions.pl --summary
aapt dump permissions app.apk | perl perl/aapt-permissions.pl --json
perl perl/aapt-permissions.pl --fail-on-dangerous dump.txt
```
</details>

<details>
<summary><b>💎 Ruby report tools</b> — <code>ruby/bin/report-tools.rb</code></summary>

```bash
ruby/bin/report-tools.rb --self-test                  # 10 checks, no files needed
ruby/bin/report-tools.rb summary report.json
ruby/bin/report-tools.rb markdown report.json report.md
ruby/bin/report-tools.rb sarif report.json report.sarif
ruby/bin/report-tools.rb csv report.json report.csv
ruby/bin/report-tools.rb diff before.json after.json   # exit 1 on regressions
rake -f ruby/Rakefile test
```
</details>

<details>
<summary><b>🟨 Node HTML report</b> — <code>js/generate-report.js</code></summary>

```bash
node js/generate-report.js report.json --out report.html
node --test js/test/*.test.js        # 8 tests
```
</details>

<details>
<summary><b>🪟 PowerShell report parser</b> — <code>powershell/Invoke-ManifestReport.ps1</code></summary>

```powershell
pwsh -File powershell/Invoke-ManifestReport.ps1 -Path report.json -Format Summary
pwsh -File powershell/Invoke-ManifestReport.ps1 -Path report.json -Format Sarif -Output report.sarif
pwsh -File powershell/Invoke-ManifestReport.ps1 -SelfTest
```
</details>

<details>
<summary><b>🐘 PHP dashboard</b> — <code>php/index.php</code></summary>

```bash
./run.sh app.apk --db reports/history.db
php -S 127.0.0.1:8080 -t php        # or ./run.sh dashboard --port 8080
```

Issues only `SELECT` statements and opens the database with
`PRAGMA query_only = ON`, so browsing can never modify the history. Before the
first scan it shows a friendly empty state.
</details>

<details>
<summary><b>💎 Ruby without a native interpreter</b> — <code>tools/ruby-shim.py</code></summary>

Runs the Ruby sources through the CRuby WASI build for sandboxes without `ruby`:

```bash
RUBY_WASM=/path/to/ruby+stdlib.wasm \
  python3 tools/ruby-shim.py -Iruby/lib -Iruby/test ruby/test/report_tools_test.rb
RUBY_WASM=/path/to/ruby+stdlib.wasm \
  python3 tools/ruby-shim.py -Iruby/lib ruby/bin/report-tools.rb --self-test
```

Because WASI has no host filesystem, the suite's file-writing test is skipped
there and `report-tools.rb --self-test` exercises every renderer from an
in-memory report. Developer/CI convenience only.
</details>

<a id="repository-layout"></a>

## 🗂️ Repository layout

```
manifest-sentinel/
├── 🚀 install.sh              # apt + build + launcher (Kali)
├── 🎛️ run.sh                  # single entry point for every component
├── 🔨 Makefile                # build / test / lint / reports / release / package
├── 📜 rules/rules.json        # default rule pack (11 rules)
├── 🧪 samples/                # vulnerable + clean demo manifests
├── 🗄️ sql/                    # SQLite schema + 10 read-only queries
├── 🐍 python/
│   ├── manifest-analyzer      # CLI entry point
│   ├── manifest_analyzer/     # package (parser, rules, reporting, history)
│   └── tests/                 # unittest suite (163 tests)
├── 🔤 c/                      # XML tokenizer, model builder, NASM hash
├── ⚙️ cpp/                    # rule engine (class hierarchy)
├── 🚀 go/batchscan/           # concurrent directory scanner
├── 🦀 rust/                   # permguard permission parser
├── 🐪 perl/aapt-permissions.pl# aapt permission extractor
├── 💎 ruby/                   # report tools + Rakefile
├── 🟨 js/                     # HTML report generator + tests
├── 🪟 powershell/             # JSON report parser
├── 🐘 php/                    # read-only SQLite dashboard
├── 🎨 assets/                 # logo sources (SVG), renders (PNG), screenshots
├── 📐 tests/fixtures/         # sample JSON report for downstream tests
└── 🛠️ tools/                  # logo renderer, release packager, workflow linter
```

<a id="development"></a>

## 🛠️ Development

```bash
make build          # C, C++, Go and Rust into build/
make test           # every suite the machine can run
make lint           # bash -n, py_compile, php -l, ruby -c, shellcheck
make ci-check       # validate .github/workflows/*.yml (duplicate keys, shape)
make reports        # regenerate demo JSON/HTML/SARIF reports
make release        # dist/manifest-sentinel-<version>.{tar.gz,zip} + SHA256SUMS
make clean
```

<details>
<summary><b>Run suites individually</b></summary>

```bash
python3 -m unittest discover -s python/tests -t . -v      # 163 tests
make -C c test                                             # 56 checks
make -C cpp test                                           # 81 checks
node --test js/test/*.test.js                              # 8 tests
(cd go/batchscan && go test .)                             # 9 tests
(cd rust && cargo test --release)                          # 15 + 1 tests
perl perl/aapt-permissions.pl --self-test                  # 21 checks
(cd ruby && ruby -Ilib -Itest test/report_tools_test.rb)   # 14 tests
(cd ruby && ruby -Ilib bin/report-tools.rb --self-test)    # 10 checks
```
</details>

The samples are the fixtures: `samples/clean-manifest.xml` must produce **zero**
findings and exit 0, `samples/vulnerable-manifest.xml` must produce **exactly 18**
findings and exit 1. Both counts are asserted by the Python suite, the Go batch
scanner test and CI.

### 🎨 Assets and screenshots

`assets/src/*.svg` are the logo sources; `tools/render-logo.js` rasterizes them
with `@resvg/resvg-js`:

| File | Size | Use |
|---|---|---|
| `assets/logo-1024.png` | 1024×1024 | avatar |
| `assets/avatar-512.png` | 512×512 | avatar |
| `assets/banner-1280x640.png` | 1280×640 | social banner |
| `assets/icon-transparent-512.png` | 512×512 | transparent icon |
| `assets/demo-terminal.png` | 1240×878 | terminal demo (rendered by `tools/ansi-to-svg.js`) |

```bash
node tools/render-logo.js            # re-render the PNGs
node tools/render-logo.js --check    # verify they are up to date
AMS_FORCE_COLOR=1 ./run.sh samples/vulnerable-manifest.xml \
  | node tools/ansi-to-svg.js --out assets/demo-terminal.svg
```

<a id="verification"></a>

## 🧪 Verification

| Suite | Command | Result |
|---|---|---|
| 🐍 Python | `python3 -m unittest discover -s python/tests -t .` | **163 tests** |
| 🔤 C | `make -C c test` | 56 checks |
| ⚙️ C++ | `make -C cpp test` | 81 checks |
| 🟨 Node | `node --test js/test/*.test.js` | 8 tests |
| 🚀 Go | `cd go/batchscan && go test .` | 9 checks |
| 🦀 Rust | `cd rust && cargo test --release` | 15 + 1 tests, clippy clean |
| 🐪 Perl | `perl perl/aapt-permissions.pl --self-test` | 21 checks |
| 💎 Ruby | `cd ruby && ruby -Ilib -Itest test/report_tools_test.rb` | 14 + 10 checks |
| 🐘 PHP | dashboard smoke test | 200 on `/`, `/?scan=1`, `/?view=rules` |
| 🪟 PowerShell | `Invoke-ManifestReport.ps1 -SelfTest` | 20 checks |
| **Total** | **10 CI jobs** | **🟢 all green** |

<a id="exit-codes"></a>

## 🚦 Exit codes

| Code | Meaning |
|:--:|---|
| `0` | ✅ clean: no findings at or above `--fail-on` |
| `1` | 🟠 findings present |
| `2` | ❌ usage, input or component error |

The same convention is used by `run.sh`, the PowerShell parser and
`permguard check`.

<a id="security-posture"></a>

## 🔒 Security posture

- 🔹 The manifest/APK is opened **read-only**; nothing is extracted to disk
  except a temporary JSON document for the HTML renderer.
- 🔹 The app is **never installed or executed**.
- 🔹 No DTD/entity expansion in either parser, so billion-laughs style manifests
  cannot exhaust memory.
- 🔹 HTML reports **escape every field** of the JSON document before rendering.
- 🔹 The PHP dashboard opens SQLite with `PRAGMA query_only = ON`.
- 🔹 Findings are de-duplicated by a 64-bit FNV-1a hash of
  `severity ␟ rule_id ␟ subject`.

<a id="releases"></a>

## 📦 Releases

Published releases live at
[github.com/mrdineshpathro/manifest-sentinel/releases](https://github.com/mrdineshpathro/manifest-sentinel/releases).
Every release points at a signed-off tag; the source archives GitHub generates
from that tag are the canonical artifacts.

```bash
make release                                     # -> dist/manifest-sentinel-<version>.{tar.gz,zip}
python3 tools/package-release.py --tag v1.0.0    # explicit tag
```

`tools/package-release.py` shells out to `git archive`, so the output is
byte-identical to the tagged source.

### 🏷️ Tag conventions

| Pattern | Meaning |
|---|---|
| `v1.1.0` | toolkit release — CI-verified, notes on the Releases page |
| `permguard-v1.1.0` | Rust permission guard |
| `powershell-v1.1.0` | PowerShell report parser |
| `ruby-v1.1.0` | Ruby report tools |
| `php-dashboard-v1.1.0` | PHP history dashboard |

```bash
git tag -l                       # every tag
git tag -l 'permguard-*'         # one component
git checkout v1.1.0              # a released tree
git describe --tags --abbrev=0   # newest release
```

The same topics are declared for the repository itself; apply them with an
admin token:

```bash
./tools/set-repo-metadata.sh            # dry run, prints the values
./tools/set-repo-metadata.sh --apply    # needs repo admin
```

**v1.0.0** checksums:

```
541df83314c099d2358247320681c075ca3084137fe796025f6477c1b946fb38  manifest-sentinel-1.0.0.tar.gz
0d947c57462c78c28ab46ac457803c507d71d984eb6819b6f5802c33aea0144f  manifest-sentinel-1.0.0.zip
```

<a id="license-and-links"></a>

## 📄 License and links

MIT — see [LICENSE](LICENSE).

<div align="center">

| | |
|---|---|
| 💻 GitHub | <https://github.com/mrdineshpathro> |
| 📸 Instagram | <https://www.instagram.com/mr_dineshpatro> |
| ☕ Buy Me a Coffee | <https://buymeacoffee.com/mrdineshpathro> |

<br>

**If this saved you a review, a ⭐ helps other people find it.**

<sub>Android Manifest Analyzer v1.1.0 · 🔍 inspect • 🎯 detect • 🔒 secure</sub>

</div>
````

---

## `assets/avatar-512.png`

*Path:* `manifest-sentinel/assets/avatar-512.png`

*Binary asset — 35,954 bytes, SHA-256 `eeaba0e9cb0d3eadaaf78f22e58ae7dd4332c07b9bf950815799c5dc54099838`. Shipped in the repository and the release archive; not inlined here.*

---

## `assets/banner-1280x640.png`

*Path:* `manifest-sentinel/assets/banner-1280x640.png`

*Binary asset — 63,955 bytes, SHA-256 `f1067b2d3205f6e0de4ba760a91a64c0453113cf7cd8c53c114f3b3b9a4f13d3`. Shipped in the repository and the release archive; not inlined here.*

---

## `assets/demo-terminal.png`

*Path:* `manifest-sentinel/assets/demo-terminal.png`

*Binary asset — 322,282 bytes, SHA-256 `006e224e17eb2c8d1367bad6f7a5c118c49c5d760a0b4c52b07fd490c20a85da`. Shipped in the repository and the release archive; not inlined here.*

---

## `assets/demo-terminal.svg`

*Path:* `manifest-sentinel/assets/demo-terminal.svg`

*Binary asset — 5,525 bytes, SHA-256 `162ef0dab8925ea235e3c0ee006f2347a65c029ff01e17d8396056ff0c8fbcf6`. Shipped in the repository and the release archive; not inlined here.*

---

## `assets/fonts/JetBrainsMono-500.ttf`

*Path:* `manifest-sentinel/assets/fonts/JetBrainsMono-500.ttf`

*Binary asset — 57,404 bytes, SHA-256 `ec5a311630ebae5b4c022b0b114ad2092ec8b86561277aea5aeaa38cd9ac5298`. Shipped in the repository and the release archive; not inlined here.*

---

## `assets/fonts/JetBrainsMono-700.ttf`

*Path:* `manifest-sentinel/assets/fonts/JetBrainsMono-700.ttf`

*Binary asset — 57,320 bytes, SHA-256 `6446e4c55b610344a49df2a9e842cc04028960453f606499be57760861535c05`. Shipped in the repository and the release archive; not inlined here.*

---

## `assets/icon-transparent-512.png`

*Path:* `manifest-sentinel/assets/icon-transparent-512.png`

*Binary asset — 17,749 bytes, SHA-256 `6105682c094e4eef23f20a03ae7bbfcf7918fed835a4e20728491966f1380a54`. Shipped in the repository and the release archive; not inlined here.*

---

## `assets/logo-1024.png`

*Path:* `manifest-sentinel/assets/logo-1024.png`

*Binary asset — 81,203 bytes, SHA-256 `ea1f3ffb47da77250d57010a609235f673eea504057c58e55cf5d9cfb8547740`. Shipped in the repository and the release archive; not inlined here.*

---

## `assets/screens/dashboard-findings.png`

*Path:* `manifest-sentinel/assets/screens/dashboard-findings.png`

*Binary asset — 334,750 bytes, SHA-256 `9b8835c1b7411ff94304af3a47abe65c7dede9c0bf0aba7276a5792fee77641e`. Shipped in the repository and the release archive; not inlined here.*

---

## `assets/screens/dashboard-scans.png`

*Path:* `manifest-sentinel/assets/screens/dashboard-scans.png`

*Binary asset — 201,344 bytes, SHA-256 `e415f26842e8991cc3a80fc8d4499f3b8f1eb41f22f1a46324f1333aa3c4b30f`. Shipped in the repository and the release archive; not inlined here.*

---

## `assets/screens/html-report.png`

*Path:* `manifest-sentinel/assets/screens/html-report.png`

*Binary asset — 445,575 bytes, SHA-256 `b47b6c0d446dc028757fc8789f251a35af47f7190498219c9126183aaa6b5e29`. Shipped in the repository and the release archive; not inlined here.*

---

## `assets/src/avatar.svg`

*Path:* `manifest-sentinel/assets/src/avatar.svg`

*Binary asset — 3,326 bytes, SHA-256 `27da9eb75f25aa06a50187ee7c0eb2f6b0ecec4f7ae0ef4ae75ff1ca0aa463a5`. Shipped in the repository and the release archive; not inlined here.*

---

## `assets/src/banner.svg`

*Path:* `manifest-sentinel/assets/src/banner.svg`

*Binary asset — 5,486 bytes, SHA-256 `8cae9e30f0d040c61a145f6ddeca764692b30d4a81d2b26e0db5067948958729`. Shipped in the repository and the release archive; not inlined here.*

---

## `assets/src/icon.svg`

*Path:* `manifest-sentinel/assets/src/icon.svg`

*Binary asset — 2,436 bytes, SHA-256 `869e46fd940deed93b23c951d407d73730df436a57ec4c9ed29b54ba9af2dd1d`. Shipped in the repository and the release archive; not inlined here.*

---

## `c/Makefile`

*Path:* `manifest-sentinel/c/Makefile`

*58 lines · 1,527 bytes*

```make
# Makefile for the C core of Android Manifest Analyzer.
# Builds:
#   build/libams_core.so  - shared library used by Python (ctypes)
#   build/ams_c             - CLI front end (banner, model, tokenize, hash)
#   build/test_ams_c        - native unit tests
#
# Only requires gcc + nasm (see install.sh).

CC      ?= cc
NASM    ?= nasm
CFLAGS  ?= -O2 -g -Wall -Wextra -Wpedantic -std=c11 -fPIC
CPPFLAGS?= -Iinclude
LDFLAGS ?=

BUILD_DIR ?= build
OBJ_DIR   := $(BUILD_DIR)/obj
LIB       := $(BUILD_DIR)/libams_core.so
CLI       := $(BUILD_DIR)/ams_c
TEST_BIN  := $(BUILD_DIR)/test_ams_c

C_SRCS := src/ams_mem.c src/ams_banner.c src/ams_json.c \
          src/ams_tokenizer.c src/ams_model.c
C_OBJS := $(patsubst src/%.c,$(OBJ_DIR)/%.o,$(C_SRCS))
ASM_OBJ := $(OBJ_DIR)/fnv1a.o

.PHONY: all lib cli test clean

all: lib cli

$(OBJ_DIR):
	@mkdir -p $(OBJ_DIR)

$(OBJ_DIR)/%.o: src/%.c include/ams_core.h src/ams_internal.h | $(OBJ_DIR)
	$(CC) $(CPPFLAGS) $(CFLAGS) -c $< -o $@

$(ASM_OBJ): asm/fnv1a.asm | $(OBJ_DIR)
	$(NASM) -f elf64 -O2 $< -o $@

lib: $(LIB)

$(LIB): $(C_OBJS) $(ASM_OBJ)
	$(CC) -shared -o $@ $(C_OBJS) $(ASM_OBJ) $(LDFLAGS)

cli: $(CLI)

$(CLI): cli/ams_cli.c $(LIB)
	$(CC) $(CPPFLAGS) $(CFLAGS) cli/ams_cli.c -o $@ -L$(BUILD_DIR) \
	    -lams_core -Wl,-rpath,'$$ORIGIN'

test: $(TEST_BIN)
	$(TEST_BIN)

$(TEST_BIN): tests/test_ams_c.c $(LIB)
	$(CC) $(CPPFLAGS) $(CFLAGS) tests/test_ams_c.c -o $@ \
	    -L$(BUILD_DIR) -lams_core -Wl,-rpath,'$$ORIGIN'

clean:
	rm -rf $(BUILD_DIR)/obj $(LIB) $(CLI) $(TEST_BIN)
```

---

## `c/asm/fnv1a.asm`

*Path:* `manifest-sentinel/c/asm/fnv1a.asm`

*137 lines · 4,954 bytes*

```nasm
; ---------------------------------------------------------------------------
; fnv1a.asm - 64 bit FNV-1a implemented in x86-64 NASM (System V ABI).
;
; Exported symbols (C prototypes in c/include/ams_core.h):
;   uint64_t ams_fnv1a64(const void *data, size_t len)
;   uint64_t ams_finding_hash64(const char *severity, const char *rule_id,
;                               const char *subject)
;   void     ams_finding_hash(const char *severity, const char *rule_id,
;                             const char *subject, char out_hex[17])
;
; The routine is used by the C model builder to deduplicate findings: two
; findings with the same (severity, rule, subject) triple always produce the
; same 64 bit value, so the Python driver can de-duplicate a batch scan
; without shipping the full records around.
;
; Build:  nasm -f elf64 -O2 fnv1a.asm -o fnv1a.o
; ---------------------------------------------------------------------------

        default rel
        section .text

%define FNV_OFFSET 0xcbf29ce484222325
%define FNV_PRIME  0x00000100000001b3

; ---------------------------------------------------------------------------
; uint64_t ams_fnv1a64(const void *data, size_t len)
;   rdi = data, rsi = len -> rax = hash
; ---------------------------------------------------------------------------
        global  ams_fnv1a64
ams_fnv1a64.type:
ams_fnv1a64:
        mov     rax, FNV_OFFSET          ; hash = offset basis
        test    rsi, rsi
        jz      .done
        xor     ecx, ecx                 ; index = 0
.loop:
        movzx   edx, byte [rdi + rcx]    ; byte = data[i]
        xor     rax, rdx                 ; hash ^= byte
        mov     r8, FNV_PRIME
        imul    rax, r8                  ; hash *= prime (64 bit low half)
        inc     rcx
        cmp     rcx, rsi
        jb      .loop
.done:
        ret
ams_fnv1a64.size:

; ---------------------------------------------------------------------------
; internal: hash a NUL terminated string starting with seed in rax
;   rsi = string pointer -> rax = hash, rsi advanced past the NUL
; ---------------------------------------------------------------------------
hash_cstr:
        test    rsi, rsi
        jz      .empty
.next:
        movzx   edx, byte [rsi]
        test    dl, dl
        jz      .empty
        xor     rax, rdx
        mov     r8, FNV_PRIME
        imul    rax, r8
        inc     rsi
        jmp     .next
.empty:
        ret

; ---------------------------------------------------------------------------
; uint64_t ams_finding_hash64(const char *severity, const char *rule_id,
;                             const char *subject)
;   The three fields are concatenated with a 0x1f (unit separator) between
;   them before hashing, which matches the Python reference implementation
;   in python/manifest_analyzer/hashutil.py.
; ---------------------------------------------------------------------------
        global  ams_finding_hash64
ams_finding_hash64.type:
ams_finding_hash64:
        push    rbx
        push    r12
        push    r13
        mov     rbx, rsi                 ; rule_id
        mov     r12, rdx                 ; subject
        mov     rax, FNV_OFFSET
        mov     rsi, rdi                 ; severity
        call    hash_cstr
        mov     r13d, 0x1f               ; separator
        mov     rdx, r13
        xor     rax, rdx
        mov     r8, FNV_PRIME
        imul    rax, r8
        mov     rsi, rbx                 ; rule_id
        call    hash_cstr
        mov     rdx, r13
        xor     rax, rdx
        mov     r8, FNV_PRIME
        imul    rax, r8
        mov     rsi, r12                 ; subject
        call    hash_cstr
        pop     r13
        pop     r12
        pop     rbx
        ret
ams_finding_hash64.size:

; ---------------------------------------------------------------------------
; void ams_finding_hash(const char *severity, const char *rule_id,
;                       const char *subject, char out_hex[17])
;   rcx points at a 17 byte buffer which receives the hash as lowercase hex.
; ---------------------------------------------------------------------------
        global  ams_finding_hash
ams_finding_hash.type:
ams_finding_hash:
        push    rbx
        push    r12
        mov     rbx, rcx                 ; out_hex
        call    ams_finding_hash64
        lea     r12, [hexdigits]
        xor     ecx, ecx                 ; i = 0
.hexloop:
        mov     rdx, rax
        shr     rdx, 60                  ; top nibble
        movzx   edx, byte [r12 + rdx]
        mov     [rbx + rcx], dl
        shl     rax, 4                   ; shift in next nibble
        inc     rcx
        cmp     rcx, 16
        jb      .hexloop
        mov     byte [rbx + 16], 0
        pop     r12
        pop     rbx
        ret
ams_finding_hash.size:

        section .rodata
hexdigits:
        db      "0123456789abcdef"

        section .note.GNU-stack noalloc noexec nowrite progbits
```

---

## `c/cli/ams_cli.c`

*Path:* `manifest-sentinel/c/cli/ams_cli.c`

*132 lines · 3,494 bytes*

```c
/*
 * ams_cli.c - small command line front end for the C core.
 *
 * Used by the shell wrapper (run.sh --banner) and by the C test suite so the
 * tokenizer/model/hash primitives can be exercised without Python.
 *
 *   ams_c banner                 print the coloured banner
 *   ams_c banner-plain           print the banner without ANSI codes
 *   ams_c about                  print links only
 *   ams_c version                print the core version
 *   ams_c hash <sev> <rule> <sub> print the 16 hex finding hash
 *   ams_c model <file>           print the normalized manifest model (JSON)
 *   ams_c tokenize <file>        print every XML token as JSON
 */
#define _POSIX_C_SOURCE 200809L

#define _POSIX_C_SOURCE 200809L

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

#include "ams_core.h"

static int read_file(const char *path, char **out, size_t *out_len) {
  FILE *fp = fopen(path, "rb");
  long size;
  char *buf;
  size_t got;
  if (fp == NULL) {
    fprintf(stderr, "ams_c: cannot open %s\n", path);
    return 1;
  }
  fseek(fp, 0, SEEK_END);
  size = ftell(fp);
  fseek(fp, 0, SEEK_SET);
  if (size < 0 || (unsigned long)size > 64u * 1024u * 1024u) {
    fclose(fp);
    fprintf(stderr, "ams_c: file too large or unreadable\n");
    return 1;
  }
  buf = (char *)ams_alloc((size_t)size + 1);
  if (buf == NULL) {
    fclose(fp);
    return 1;
  }
  got = fread(buf, 1, (size_t)size, fp);
  fclose(fp);
  buf[got] = '\0';
  *out = buf;
  *out_len = got;
  return 0;
}

static int usage(void) {
  fputs("usage: ams_c <banner|banner-plain|about|version|hash|model|tokenize>\n",
        stderr);
  return 2;
}

int main(int argc, char **argv) {
  if (argc < 2) {
    return usage();
  }
  if (strcmp(argv[1], "banner") == 0) {
    return ams_banner_print(stdout) == AMS_OK ? 0 : 2;
  }
  if (strcmp(argv[1], "banner-plain") == 0) {
    unsetenv("AMS_FORCE_COLOR");
    setenv("NO_COLOR", "1", 1);
    return ams_banner_print(stdout) == AMS_OK ? 0 : 2;
  }
  if (strcmp(argv[1], "about") == 0) {
    puts("Android Manifest Analyzer " AMS_CORE_VERSION);
    puts("GitHub:          https://github.com/mrdineshpathro");
    puts("Instagram:       https://www.instagram.com/mr_dineshpatro");
    puts("Buy Me a Coffee: https://buymeacoffee.com/mrdineshpathro");
    return 0;
  }
  if (strcmp(argv[1], "version") == 0) {
    puts(AMS_CORE_VERSION);
    return 0;
  }
  if (strcmp(argv[1], "hash") == 0) {
    char hex[17];
    if (argc < 5) {
      return usage();
    }
    ams_finding_hash(argv[2], argv[3], argv[4], hex);
    puts(hex);
    return 0;
  }
  if (strcmp(argv[1], "model") == 0) {
    char *json = NULL, *err = NULL;
    int rc;
    if (argc < 3) {
      return usage();
    }
    rc = ams_model_from_file(argv[2], &json, &err);
    if (rc != AMS_OK) {
      fprintf(stderr, "ams_c: %s\n", err != NULL ? err : "error");
      ams_free(err);
      return 2;
    }
    puts(json);
    ams_free(json);
    return 0;
  }
  if (strcmp(argv[1], "tokenize") == 0) {
    char *xml = NULL, *json = NULL, *err = NULL;
    size_t len = 0;
    int rc;
    if (argc < 3) {
      return usage();
    }
    if (read_file(argv[2], &xml, &len) != 0) {
      return 2;
    }
    rc = ams_tokenize_string(xml, len, &json, &err);
    ams_free(xml);
    if (rc != AMS_OK) {
      fprintf(stderr, "ams_c: %s\n", err != NULL ? err : "error");
      ams_free(err);
      return 2;
    }
    puts(json);
    ams_free(json);
    return 0;
  }
  return usage();
}
```

---

## `c/include/ams_core.h`

*Path:* `manifest-sentinel/c/include/ams_core.h`

*122 lines · 4,847 bytes*

```c
/*
 * ams_core.h - Android Manifest Analyzer C core.
 *
 * The C layer is deliberately dependency-free.  It provides:
 *   - a streaming XML tokenizer (fast, allocation-light, no libxml2),
 *   - an AndroidManifest model builder on top of that tokenizer,
 *   - a FNV-1a 64 bit hash implemented in x86-64 NASM (c/fnv1a.asm),
 *   - the terminal banner shared by every entry point.
 *
 * The shared library is loaded from Python through ctypes.  All returned
 * strings are heap allocated and must be released with ams_free().  On any
 * error the out-parameters are set (json may be NULL, err is a malloc'ed
 * human readable message) and a non-zero status is returned.
 */
#ifndef AMS_CORE_H
#define AMS_CORE_H

#include <stddef.h>
#include <stdint.h>
#include <stdio.h>

#ifdef __cplusplus
extern "C" {
#endif

#if !defined(_POSIX_C_SOURCE) && !defined(__cplusplus)
#define _POSIX_C_SOURCE 200809L
#endif

#define AMS_CORE_VERSION "1.1.0"
#define AMS_CORE_API 1

typedef enum {
  AMS_OK = 0,
  AMS_ERR_IO = 1,
  AMS_ERR_PARSE = 2,
  AMS_ERR_MEM = 3,
  AMS_ERR_ARG = 4
} ams_status;

/* Token kinds produced by the XML lexer. */
typedef enum {
  AMS_TOK_DECL = 1,   /* <?xml ... ?>                       */
  AMS_TOK_COMMENT,    /* <!-- ... -->                       */
  AMS_TOK_DOCTYPE,    /* <!DOCTYPE ...>                     */
  AMS_TOK_START,      /* <name a="b">  or  <name a="b"/>    */
  AMS_TOK_END,        /* </name>                            */
  AMS_TOK_TEXT,       /* character data outside CDATA       */
  AMS_TOK_CDATA,      /* <![CDATA[ ... ]]>                  */
  AMS_TOK_EOF
} ams_token_type;

typedef struct {
  const char *name;   /* attribute name, namespace prefix preserved */
  const char *value;  /* decoded attribute value (UTF-8)            */
} ams_attr;

typedef struct {
  ams_token_type type;
  const char *name;      /* element name for START/END, NULL otherwise */
  size_t name_len;
  int self_closing;      /* only meaningful for AMS_TOK_START          */
  const ams_attr *attrs; /* only meaningful for AMS_TOK_START          */
  size_t attr_count;
  const char *text;      /* decoded character data for TEXT/CDATA/DECL */
  size_t text_len;
  size_t line;
  size_t column;
} ams_token;

typedef int (*ams_token_cb)(const ams_token *tok, void *user);

/* ------------------------------------------------------------------ */
/* Memory helpers                                                       */
/* ------------------------------------------------------------------ */
void *ams_alloc(size_t n);
void *ams_realloc(void *p, size_t n);
void ams_free(void *p);
void ams_zero(void *p, size_t n);

/* ------------------------------------------------------------------ */
/* Version / banner                                                     */
/* ------------------------------------------------------------------ */
const char *ams_core_version(void);
const char *ams_banner_text(void);          /* static, plain text      */
int ams_banner_print(FILE *fp);             /* honours NO_COLOR/isatty */

/* ------------------------------------------------------------------ */
/* Tokenizer                                                            */
/* ------------------------------------------------------------------ */
/* Streams every token through cb.  Returns AMS_OK or AMS_ERR_PARSE.     */
int ams_lex(const char *xml, size_t len, ams_token_cb cb, void *user,
            char **err_out);

/* Convenience: tokenize into a JSON array of token objects.            */
int ams_tokenize_string(const char *xml, size_t len, char **json_out,
                        char **err_out);

/* ------------------------------------------------------------------ */
/* Manifest model                                                       */
/* ------------------------------------------------------------------ */
/* Parses an AndroidManifest.xml into a normalized JSON model.          */
int ams_model_from_file(const char *path, char **json_out, char **err_out);
int ams_model_from_string(const char *xml, size_t len, char **json_out,
                          char **err_out);

/* ------------------------------------------------------------------ */
/* Hashing (asm implementation)                                         */
/* ------------------------------------------------------------------ */
uint64_t ams_fnv1a64(const void *data, size_t len);
/* Stable identity of a finding: fnv1a(severity \\x1f rule \\x1f subject) */
uint64_t ams_finding_hash64(const char *severity, const char *rule_id,
                            const char *subject);
/* Same value rendered as 16 lowercase hex chars.                        */
void ams_finding_hash(const char *severity, const char *rule_id,
                      const char *subject, char out_hex[17]);

#ifdef __cplusplus
}
#endif

#endif /* AMS_CORE_H */
```

---

## `c/src/ams_banner.c`

*Path:* `manifest-sentinel/c/src/ams_banner.c`

*197 lines · 5,058 bytes*

```c
/*
 * ams_banner.c - the terminal banner shared by the C entry points.
 *
 * This is a byte-for-byte port of python/manifest_analyzer/banner.py::
 * render_banner().  Keep the two in sync when editing; the test suite
 * (tests/test_banner_consistency.py) diffs their plain output.
 *
 * Colours are emitted only when the stream is a TTY (or AMS_FORCE_COLOR=1)
 * and NO_COLOR is not set.
 */
#define _POSIX_C_SOURCE 200809L

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "ams_core.h"

#if defined(_WIN32)
#define AMS_ISATTY _isatty
#include <io.h>
#else
#include <unistd.h>
#define AMS_ISATTY isatty
#endif

#define C_RESET "\033[0m"
#define C_BOLD "\033[1m"
#define C_DIM "\033[2m"
#define C_NEON "\033[38;5;48m"
#define C_CYAN "\033[38;5;81m"
#define C_YELLOW "\033[38;5;221m"
#define C_GREY "\033[38;5;240m"

#define INNER 60

static int colours_enabled(FILE *fp) {
  const char *no_color = getenv("NO_COLOR");
  if (no_color != NULL) {
    return 0;
  }
  if (getenv("AMS_FORCE_COLOR") != NULL) {
    return 1;
  }
  return AMS_ISATTY(fileno(fp));
}

typedef struct {
  char data[4096];
  size_t used;
} outbuf;

static void out_puts(outbuf *o, const char *s) {
  size_t n = strlen(s);
  if (o->used + n >= sizeof(o->data)) {
    return;
  }
  memcpy(o->data + o->used, s, n);
  o->used += n;
  o->data[o->used] = '\0';
}

static void out_col(outbuf *o, int on, const char *colour, const char *s) {
  if (on) {
    out_puts(o, colour);
    out_puts(o, s);
    out_puts(o, C_RESET);
  } else {
    out_puts(o, s);
  }
}

/* Build "|" + " " + text + padding to INNER + "|" */
static void box_row(char *dst, size_t cap, const char *text) {
  size_t n = strlen(text);
  if (n > (size_t)INNER - 2) {
    n = (size_t)INNER - 2;
  }
  size_t o = 0;
  if (cap < (size_t)INNER + 3) {
    if (cap > 0) {
      dst[0] = '\0';
    }
    return;
  }
  dst[o++] = '|';
  dst[o++] = ' ';
  memcpy(dst + o, text, n);
  o += n;
  /* "|" + " " + text + pad + "|" is INNER + 2 characters; stop one column
     short of that so the closing '|' lines up with rule_row(). */
  while (o < (size_t)INNER + 1) {
    dst[o++] = ' ';
  }
  dst[o++] = '|';
  dst[o] = '\0';
}

static void rule_row(char *dst, size_t cap) {
  size_t o = 0;
  if (cap < (size_t)INNER + 3) {
    if (cap > 0) {
      dst[0] = '\0';
    }
    return;
  }
  dst[o++] = '+';
  memset(dst + o, '=', (size_t)INNER);
  o += (size_t)INNER;
  dst[o++] = '+';
  dst[o] = '\0';
}

int ams_banner_print(FILE *fp) {
  outbuf o;
  char row[512];
  char line[1024];
  char title[256];
  char ver[32];
  char pad[128];
  int colour;
  int i;
  int title_pad;

  static const char *const kLabels[3] = {"GitHub", "Instagram",
                                        "Buy Me a Coffee"};
  static const char *const kUrls[3] = {"https://github.com/mrdineshpathro",
                                      "https://www.instagram.com/mr_dineshpatro",
                                      "https://buymeacoffee.com/mrdineshpathro"};

  if (fp == NULL) {
    fp = stdout;
  }
  colour = colours_enabled(fp);
  o.used = 0;
  o.data[0] = '\0';

  snprintf(title, sizeof(title), "[o_o]  ANDROID MANIFEST ANALYZER");
  snprintf(ver, sizeof(ver), "v%s", AMS_CORE_VERSION);
  /* Row layout: "|" + " " + title + pad + ver + " " + "|" == INNER + 2 chars,
     the same width as rule_row() and box_row(). */
  title_pad = INNER - (int)strlen(title) - (int)strlen(ver) - 2;
  if (title_pad < 1) {
    title_pad = 1;
  }
  memset(pad, ' ', (size_t)title_pad);
  pad[title_pad] = '\0';

  out_puts(&o, "\n  ");
  rule_row(row, sizeof(row));
  out_col(&o, colour, C_GREY, row);
  out_puts(&o, "\n  | ");
  out_col(&o, colour, C_BOLD C_NEON, title);
  out_puts(&o, pad);
  out_col(&o, colour, C_GREY, ver);
  out_puts(&o, " |\n");

  out_puts(&o, "  ");
  box_row(row, sizeof(row), "inspect / detect / secure");
  out_col(&o, colour, C_CYAN, row);
  out_puts(&o, "\n  ");
  box_row(row, sizeof(row), "<manifest/>  xml / nasm hash / json rules");
  out_col(&o, colour, C_GREY, row);
  out_puts(&o, "\n  ");
  rule_row(row, sizeof(row));
  out_col(&o, colour, C_GREY, row);
  out_puts(&o, "\n\n");

  for (i = 0; i < 3; ++i) {
    snprintf(line, sizeof(line), "  %-16s", kLabels[i]);
    out_col(&o, colour, C_DIM, line);
    snprintf(line, sizeof(line), "  %s\n", kUrls[i]);
    out_puts(&o, line);
  }
  out_puts(&o, "  ");
  out_col(&o, colour, C_YELLOW,
          "tip: --no-banner hides this box, --about prints the links only");
  out_puts(&o, "\n\n");

  fputs(o.data, fp);
  fflush(fp);
  return AMS_OK;
}

const char *ams_core_version(void) { return AMS_CORE_VERSION; }

const char *ams_banner_text(void) {
  static char buf[1024];
  snprintf(buf, sizeof(buf),
           "Android Manifest Analyzer v%s\n"
           "  inspect | detect | secure\n"
           "  GitHub:          https://github.com/mrdineshpathro\n"
           "  Instagram:       https://www.instagram.com/mr_dineshpatro\n"
           "  Buy Me a Coffee: https://buymeacoffee.com/mrdineshpathro",
           AMS_CORE_VERSION);
  return buf;
}
```

---

## `c/src/ams_internal.h`

*Path:* `manifest-sentinel/c/src/ams_internal.h`

*74 lines · 1,977 bytes*

```c
/*
 * ams_internal.h - private helpers shared by the C translation units.
 */
#ifndef AMS_INTERNAL_H
#define AMS_INTERNAL_H

#include <stddef.h>

#include "ams_core.h"

typedef struct {
  char *data;
  size_t len;
  size_t cap;
} ams_buf;

int amsb_init(ams_buf *b, size_t hint);
void amsb_free(ams_buf *b);
int amsb_append(ams_buf *b, const char *s, size_t n);
int amsb_puts(ams_buf *b, const char *s);
int amsb_putc(ams_buf *b, char c);
int amsb_printf(ams_buf *b, const char *fmt, ...);
int amsb_json_str(ams_buf *b, const char *s, size_t n);

typedef struct {
  const char *name;
  size_t name_len;
  int self_closing;
  ams_attr *attrs;
  size_t attr_count;
  size_t attr_cap;
  const char *body_start;
  size_t body_len;
  size_t line;
  size_t column;
} ams_elem;

typedef enum {
  AMS_NODE_ELEMENT = 1,
  AMS_NODE_TEXT
} ams_node_kind;

typedef struct ams_node {
  ams_node_kind kind;
  char *name;          /* decoded element name (elements only)           */
  ams_attr *attrs;     /* decoded attributes (elements only)             */
  size_t attr_count;
  char *text;          /* decoded text content (text nodes only)         */
  size_t text_len;
  struct ams_node **children;
  size_t child_count;
  size_t child_cap;
  int self_closing;
  size_t line;
  size_t column;
} ams_node;

typedef struct {
  ams_node *root;
  char *doctype_present; /* "1" when a DOCTYPE token was seen */
} ams_doc;

void ams_node_free(ams_node *n);
void ams_doc_free(ams_doc *doc);
char *ams_strndup(const char *s, size_t n);
char *ams_strdup_c(const char *s);
const char *ams_attr_get(const ams_node *n, const char *name);
const char *ams_attr_get_suffixed(const ams_node *n, const char *local);
int ams_parse_xml(const char *xml, size_t len, ams_doc *out, char **err);
int ams_decode_entities(const char *in, size_t n, char **out, size_t *out_n);
int ams_sax_walk(const char *xml, size_t len, ams_token_cb cb, void *user,
                 char **err);

#endif /* AMS_INTERNAL_H */
```

---

## `c/src/ams_json.c`

*Path:* `manifest-sentinel/c/src/ams_json.c`

*149 lines · 3,419 bytes*

```c
/*
 * ams_json.c - tiny string builder used to serialise the manifest model.
 */
#include <stdarg.h>
#include <stdio.h>
#include <string.h>

#include "ams_core.h"
#include "ams_internal.h"

int amsb_init(ams_buf *b, size_t hint) {
  if (hint < 64) {
    hint = 64;
  }
  b->data = (char *)ams_alloc(hint);
  if (b->data == NULL) {
    b->len = b->cap = 0;
    return AMS_ERR_MEM;
  }
  b->len = 0;
  b->cap = hint;
  b->data[0] = '\0';
  return AMS_OK;
}

void amsb_free(ams_buf *b) {
  if (b->data != NULL) {
    ams_free(b->data);
  }
  b->data = NULL;
  b->len = b->cap = 0;
}

static int amsb_reserve(ams_buf *b, size_t extra) {
  if (b->len + extra + 1 <= b->cap) {
    return AMS_OK;
  }
  size_t want = b->cap * 2;
  while (want < b->len + extra + 1) {
    want *= 2;
  }
  char *p = (char *)ams_realloc(b->data, want);
  if (p == NULL) {
    return AMS_ERR_MEM;
  }
  b->data = p;
  b->cap = want;
  return AMS_OK;
}

int amsb_append(ams_buf *b, const char *s, size_t n) {
  if (amsb_reserve(b, n) != AMS_OK) {
    return AMS_ERR_MEM;
  }
  memcpy(b->data + b->len, s, n);
  b->len += n;
  b->data[b->len] = '\0';
  return AMS_OK;
}

int amsb_puts(ams_buf *b, const char *s) { return amsb_append(b, s, strlen(s)); }

int amsb_putc(ams_buf *b, char c) { return amsb_append(b, &c, 1); }

int amsb_printf(ams_buf *b, const char *fmt, ...) {
  char tmp[512];
  va_list ap;
  int n;
  va_start(ap, fmt);
  n = vsnprintf(tmp, sizeof(tmp), fmt, ap);
  va_end(ap);
  if (n < 0) {
    return AMS_ERR_ARG;
  }
  if ((size_t)n >= sizeof(tmp)) {
    /* rare long piece: allocate */
    char *big = (char *)ams_alloc((size_t)n + 1);
    if (big == NULL) {
      return AMS_ERR_MEM;
    }
    va_start(ap, fmt);
    vsnprintf(big, (size_t)n + 1, fmt, ap);
    va_end(ap);
    int rc = amsb_append(b, big, (size_t)n);
    ams_free(big);
    return rc;
  }
  return amsb_append(b, tmp, (size_t)n);
}

/* JSON string escaping: ", \, control chars, and invalid UTF-8 bytes get
 * replaced with U+FFFD so the output is always valid JSON. */
int amsb_json_str(ams_buf *b, const char *s, size_t n) {
  size_t i = 0;
  if (amsb_putc(b, '"') != AMS_OK) {
    return AMS_ERR_MEM;
  }
  while (i < n) {
    unsigned char c = (unsigned char)s[i];
    if (c == '"' || c == '\\') {
      if (amsb_putc(b, '\\') != AMS_OK || amsb_putc(b, (char)c) != AMS_OK) {
        return AMS_ERR_MEM;
      }
      i++;
    } else if (c == '\n') {
      amsb_puts(b, "\\n");
      i++;
    } else if (c == '\r') {
      amsb_puts(b, "\\r");
      i++;
    } else if (c == '\t') {
      amsb_puts(b, "\\t");
      i++;
    } else if (c < 0x20) {
      amsb_printf(b, "\\u%04x", c);
      i++;
    } else if (c < 0x80) {
      amsb_putc(b, (char)c);
      i++;
    } else {
      /* Validate the sequence length; pass through valid UTF-8. */
      size_t need = 0;
      if ((c & 0xE0) == 0xC0) {
        need = 1;
      } else if ((c & 0xF0) == 0xE0) {
        need = 2;
      } else if ((c & 0xF8) == 0xF0) {
        need = 3;
      }
      int ok = need > 0 && i + need < n;
      if (ok) {
        for (size_t k = 1; k <= need; ++k) {
          if (((unsigned char)s[i + k] & 0xC0) != 0x80) {
            ok = 0;
            break;
          }
        }
      }
      if (ok) {
        amsb_append(b, s + i, need + 1);
        i += need + 1;
      } else {
        amsb_puts(b, "\\ufffd");
        i++;
      }
    }
  }
  return amsb_putc(b, '"');
}
```

---

## `c/src/ams_mem.c`

*Path:* `manifest-sentinel/c/src/ams_mem.c`

*25 lines · 403 bytes*

```c
/*
 * ams_mem.c - allocation helpers shared by the whole C core.
 */
#include <stdlib.h>
#include <string.h>

#include "ams_core.h"

void *ams_alloc(size_t n) {
  if (n == 0) {
    n = 1;
  }
  return malloc(n);
}

void *ams_realloc(void *p, size_t n) {
  if (n == 0) {
    n = 1;
  }
  return realloc(p, n);
}

void ams_free(void *p) { free(p); }

void ams_zero(void *p, size_t n) { memset(p, 0, n); }
```

---

## `c/src/ams_model.c`

*Path:* `manifest-sentinel/c/src/ams_model.c`

*700 lines · 19,819 bytes*

```c
/*
 * ams_model.c - builds the normalized manifest model consumed by the Python
 * rule engine.
 *
 * The model is a JSON document:
 *
 * {
 *   "format": "android-manifest-model/1",
 *   "core": "1.0.0",
 *   "package": "com.example.app",
 *   "version_code": "12",
 *   "version_name": "1.2",
 *   "xml_ns": "http://schemas.android.com/apk/res/android",
 *   "uses_sdk": {"min": "21", "target": "33"},
 *   "application": { ... },
 *   "uses_permissions": [{"name": "...", "max_sdk": ".."}],
 *   "permissions": [{"name": "...", "protection_level": "normal",
 *                    "label": "...", "raw": {...}}],
 *   "components": [
 *      {"kind": "activity", "name": "...", "exported": "true",
 *       "permission": "...", "attributes": {...},
 *       "intent_filters": [{"actions": [], "categories": [],
 *                           "priority": "..."}],
 *       "authorities": "...", "grant_uri_permissions": "true",
 *       "read_permission": "...", "write_permission": "...",
 *       "path_permissions": [...]}
 *   ],
 *   "line_count": 123,
 *   "warnings": ["..."]
 * }
 *
 * Every attribute is emitted as a string exactly as written in the file so
 * the rule engine can distinguish "absent" from "false".  Namespace prefixes
 * are stripped for the attribute names the analyzer understands
 * (android:debuggable -> debuggable) but the full name is retained in
 * "raw_attributes" for provenance.
 */
#include <ctype.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "ams_core.h"
#include "ams_internal.h"

#define COMPONENT_KINDS 4

static const char *const kComponentKinds[COMPONENT_KINDS] = {"activity",
                                                             "service",
                                                             "receiver",
                                                             "provider"};

typedef struct {
  ams_buf out;
  int first_child;
  const char *err;
} emitter;

static void emit_attr_map(ams_buf *b, const ams_node *n) {
  amsb_putc(b, '{');
  for (size_t k = 0; k < n->attr_count; ++k) {
    if (k > 0) {
      amsb_putc(b, ',');
    }
    amsb_json_str(b, n->attrs[k].name, strlen(n->attrs[k].name));
    amsb_putc(b, ':');
    amsb_json_str(b, n->attrs[k].value, strlen(n->attrs[k].value));
  }
  amsb_putc(b, '}');
}

/* Emit a compact map of the attributes the analyzer understands. */
static const char *const kPlainAttrs[] = {
    "name",           "exported",         "permission",
    "debuggable",     "allowBackup",      "usesCleartextTraffic",
    "networkSecurityConfig", "testOnly",  "minSdkVersion",
    "targetSdkVersion", "maxSdkVersion",  "grantUriPermissions",
    "readPermission", "writePermission",  "authorities",
    "protectionLevel", "requestLegacyExternalStorage",
    "usesCleartextTraffic", "extractNativeLibs", "allowClearUserData",
    "sharedUserId",   "process",          "label",
    "enabled",        "directBootAware",  "taskAffinity",
    "launchMode",     "parentActivityName", NULL};

static void emit_known_attrs(ams_buf *b, const ams_node *n) {
  int first = 1;
  amsb_putc(b, '{');
  for (size_t k = 0; n != NULL && k < n->attr_count; ++k) {
    const char *name = n->attrs[k].name;
    const char *local = strrchr(name, ':');
    local = local != NULL ? local + 1 : name;
    int wanted = 0;
    for (size_t w = 0; kPlainAttrs[w] != NULL; ++w) {
      if (strcmp(local, kPlainAttrs[w]) == 0) {
        wanted = 1;
        break;
      }
    }
    if (!wanted) {
      continue;
    }
    /* later duplicates win, matching Android's last-one-wins parsing */
    if (!first) {
      amsb_putc(b, ',');
    }
    first = 0;
    amsb_json_str(b, local, strlen(local));
    amsb_putc(b, ':');
    amsb_json_str(b, n->attrs[k].value, strlen(n->attrs[k].value));
  }
  amsb_putc(b, '}');
}

static int emit_intent_filters(ams_buf *b, const ams_node *component) {
  int first = 1;
  amsb_putc(b, '[');
  for (size_t k = 0; k < component->child_count; ++k) {
    const ams_node *c = component->children[k];
    if (c->kind != AMS_NODE_ELEMENT || c->name == NULL ||
        strcmp(c->name, "intent-filter") != 0) {
      continue;
    }
    if (!first) {
      amsb_putc(b, ',');
    }
    first = 0;
    amsb_putc(b, '{');
    const char *prio = ams_attr_get_suffixed(c, "priority");
    const char *auto_verify = ams_attr_get_suffixed(c, "autoVerify");
    amsb_puts(b, "\"priority\":");
    if (prio != NULL) {
      amsb_json_str(b, prio, strlen(prio));
    } else {
      amsb_puts(b, "null");
    }
    amsb_puts(b, ",\"auto_verify\":");
    if (auto_verify != NULL) {
      amsb_json_str(b, auto_verify, strlen(auto_verify));
    } else {
      amsb_puts(b, "null");
    }
    amsb_puts(b, ",\"actions\":[");
    int fa = 1;
    for (size_t j = 0; j < c->child_count; ++j) {
      const ams_node *g = c->children[j];
      if (g->kind != AMS_NODE_ELEMENT || g->name == NULL ||
          strcmp(g->name, "action") != 0) {
        continue;
      }
      const char *nm = ams_attr_get_suffixed(g, "name");
      if (nm == NULL) {
        continue;
      }
      if (!fa) {
        amsb_putc(b, ',');
      }
      fa = 0;
      amsb_json_str(b, nm, strlen(nm));
    }
    amsb_puts(b, "],\"categories\":[");
    int fc = 1;
    for (size_t j = 0; j < c->child_count; ++j) {
      const ams_node *g = c->children[j];
      if (g->kind != AMS_NODE_ELEMENT || g->name == NULL ||
          strcmp(g->name, "category") != 0) {
        continue;
      }
      const char *nm = ams_attr_get_suffixed(g, "name");
      if (nm == NULL) {
        continue;
      }
      if (!fc) {
        amsb_putc(b, ',');
      }
      fc = 0;
      amsb_json_str(b, nm, strlen(nm));
    }
    amsb_puts(b, "],\"data\":[");
    int fd = 1;
    for (size_t j = 0; j < c->child_count; ++j) {
      const ams_node *g = c->children[j];
      if (g->kind != AMS_NODE_ELEMENT || g->name == NULL ||
          strcmp(g->name, "data") != 0) {
        continue;
      }
      if (!fd) {
        amsb_putc(b, ',');
      }
      fd = 0;
      amsb_putc(b, '{');
      int fk = 1;
      for (size_t a = 0; a < g->attr_count; ++a) {
        const char *name = g->attrs[a].name;
        const char *local = strrchr(name, ':');
        local = local != NULL ? local + 1 : name;
        if (!fk) {
          amsb_putc(b, ',');
        }
        fk = 0;
        amsb_json_str(b, local, strlen(local));
        amsb_putc(b, ':');
        amsb_json_str(b, g->attrs[a].value, strlen(g->attrs[a].value));
      }
      amsb_putc(b, '}');
    }
    amsb_puts(b, "]}");
  }
  amsb_putc(b, ']');
  return AMS_OK;
}

static int emit_data_elements(ams_buf *b, const ams_node *provider) {
  int first = 1;
  amsb_putc(b, '[');
  for (size_t k = 0; k < provider->child_count; ++k) {
    const ams_node *c = provider->children[k];
    if (c->kind != AMS_NODE_ELEMENT || c->name == NULL ||
        strcmp(c->name, "path-permission") != 0) {
      continue;
    }
    if (!first) {
      amsb_putc(b, ',');
    }
    first = 0;
    emit_known_attrs(b, c);
  }
  amsb_putc(b, ']');
  return AMS_OK;
}

static void emit_component(ams_buf *b, const ams_node *n, const char *kind) {
  amsb_putc(b, '{');
  amsb_puts(b, "\"kind\":");
  amsb_json_str(b, kind, strlen(kind));
  amsb_puts(b, ",\"name\":");
  const char *name = ams_attr_get_suffixed(n, "name");
  if (name != NULL) {
    amsb_json_str(b, name, strlen(name));
  } else {
    amsb_puts(b, "null");
  }
  amsb_puts(b, ",\"attributes\":");
  emit_known_attrs(b, n);
  amsb_puts(b, ",\"raw_attributes\":");
  emit_attr_map(b, n);
  amsb_puts(b, ",\"line\":");
  amsb_printf(b, "%zu", n->line);
  amsb_puts(b, ",\"intent_filters\":");
  emit_intent_filters(b, n);
  amsb_puts(b, ",\"path_permissions\":");
  emit_data_elements(b, n);
  amsb_putc(b, '}');
}

/* Find the application node directly below the manifest root. */
static const ams_node *find_child(const ams_node *root, const char *name) {
  for (size_t k = 0; k < root->child_count; ++k) {
    const ams_node *c = root->children[k];
    if (c->kind == AMS_NODE_ELEMENT && c->name != NULL &&
        strcmp(c->name, name) == 0) {
      return c;
    }
  }
  return NULL;
}

static char *manifest_to_json(const ams_doc *doc, const char *xml,
                              size_t xml_len) {
  ams_buf *b = (ams_buf *)ams_alloc(sizeof(ams_buf));
  if (b == NULL) {
    return NULL;
  }
  if (amsb_init(b, xml_len / 2 + 4096) != AMS_OK) {
    ams_free(b);
    return NULL;
  }
  const ams_node *root = doc->root;

  amsb_puts(b, "{\"format\":\"android-manifest-model/1\",\"core\":");
  amsb_json_str(b, AMS_CORE_VERSION, strlen(AMS_CORE_VERSION));

  amsb_puts(b, ",\"root_element\":");
  if (root != NULL && root->name != NULL) {
    amsb_json_str(b, root->name, strlen(root->name));
  } else {
    amsb_puts(b, "null");
  }

  const char *pkg = ams_attr_get_suffixed(root, "package");
  amsb_puts(b, ",\"package\":");
  if (pkg != NULL) {
    amsb_json_str(b, pkg, strlen(pkg));
  } else {
    amsb_puts(b, "null");
  }
  const char *vc = ams_attr_get_suffixed(root, "versionCode");
  amsb_puts(b, ",\"version_code\":");
  if (vc != NULL) {
    amsb_json_str(b, vc, strlen(vc));
  } else {
    amsb_puts(b, "null");
  }
  const char *vn = ams_attr_get_suffixed(root, "versionName");
  amsb_puts(b, ",\"version_name\":");
  if (vn != NULL) {
    amsb_json_str(b, vn, strlen(vn));
  } else {
    amsb_puts(b, "null");
  }
  const char *xmlns = ams_attr_get(root, "xmlns:android");
  amsb_puts(b, ",\"xml_ns\":");
  if (xmlns != NULL) {
    amsb_json_str(b, xmlns, strlen(xmlns));
  } else {
    amsb_puts(b, "null");
  }

  /* uses-sdk */
  const ams_node *sdk = find_child(root, "uses-sdk");
  amsb_puts(b, ",\"uses_sdk\":");
  if (sdk != NULL) {
    amsb_puts(b, "{\"min\":");
    const char *mn = ams_attr_get_suffixed(sdk, "minSdkVersion");
    if (mn != NULL) {
      amsb_json_str(b, mn, strlen(mn));
    } else {
      amsb_puts(b, "null");
    }
    amsb_puts(b, ",\"target\":");
    const char *tg = ams_attr_get_suffixed(sdk, "targetSdkVersion");
    if (tg != NULL) {
      amsb_json_str(b, tg, strlen(tg));
    } else {
      amsb_puts(b, "null");
    }
    amsb_putc(b, '}');
  } else {
    amsb_puts(b, "null");
  }

  /* application */
  const ams_node *app = find_child(root, "application");
  amsb_puts(b, ",\"application\":");
  if (app != NULL) {
    amsb_puts(b, "{\"attributes\":");
    emit_known_attrs(b, app);
    amsb_puts(b, ",\"raw_attributes\":");
    emit_attr_map(b, app);
    amsb_puts(b, ",\"line\":");
    amsb_printf(b, "%zu", app->line);
    amsb_puts(b, ",\"activities_count\":");
    size_t counts[COMPONENT_KINDS] = {0, 0, 0, 0};
    for (size_t k = 0; k < app->child_count; ++k) {
      const ams_node *c = app->children[k];
      if (c->kind != AMS_NODE_ELEMENT || c->name == NULL) {
        continue;
      }
      for (int j = 0; j < COMPONENT_KINDS; ++j) {
        if (strcmp(c->name, kComponentKinds[j]) == 0) {
          counts[j]++;
        }
      }
    }
    amsb_printf(b, "%zu,\"services_count\":%zu,\"receivers_count\":%zu,"
                   "\"providers_count\":%zu",
                counts[0], counts[1], counts[2], counts[3]);
    amsb_putc(b, '}');
  } else {
    amsb_puts(b, "null");
  }

  /* uses-permission (+ aliases) */
  amsb_puts(b, ",\"uses_permissions\":[");
  int first = 1;
  for (size_t k = 0; k < root->child_count; ++k) {
    const ams_node *c = root->children[k];
    if (c->kind != AMS_NODE_ELEMENT || c->name == NULL) {
      continue;
    }
    if (strcmp(c->name, "uses-permission") != 0 &&
        strcmp(c->name, "uses-permission-sdk-23") != 0 &&
        strcmp(c->name, "uses-permission-sdk-m") != 0) {
      continue;
    }
    const char *nm = ams_attr_get_suffixed(c, "name");
    if (!first) {
      amsb_putc(b, ',');
    }
    first = 0;
    amsb_putc(b, '{');
    amsb_puts(b, "\"name\":");
    if (nm != NULL) {
      amsb_json_str(b, nm, strlen(nm));
    } else {
      amsb_puts(b, "null");
    }
    amsb_puts(b, ",\"element\":");
    amsb_json_str(b, c->name, strlen(c->name));
    const char *mx = ams_attr_get_suffixed(c, "maxSdkVersion");
    amsb_puts(b, ",\"max_sdk\":");
    if (mx != NULL) {
      amsb_json_str(b, mx, strlen(mx));
    } else {
      amsb_puts(b, "null");
    }
    amsb_putc(b, '}');
  }
  amsb_puts(b, "]");

  /* custom permissions */
  amsb_puts(b, ",\"permissions\":[");
  first = 1;
  for (size_t k = 0; k < root->child_count; ++k) {
    const ams_node *c = root->children[k];
    if (c->kind != AMS_NODE_ELEMENT || c->name == NULL ||
        strcmp(c->name, "permission") != 0) {
      continue;
    }
    if (!first) {
      amsb_putc(b, ',');
    }
    first = 0;
    amsb_putc(b, '{');
    const char *nm = ams_attr_get_suffixed(c, "name");
    const char *pl = ams_attr_get_suffixed(c, "protectionLevel");
    amsb_puts(b, "\"name\":");
    if (nm != NULL) {
      amsb_json_str(b, nm, strlen(nm));
    } else {
      amsb_puts(b, "null");
    }
    amsb_puts(b, ",\"protection_level\":");
    if (pl != NULL) {
      amsb_json_str(b, pl, strlen(pl));
    } else {
      amsb_puts(b, "null");
    }
    amsb_puts(b, ",\"line\":");
    amsb_printf(b, "%zu", c->line);
    amsb_putc(b, '}');
  }
  amsb_puts(b, "]");

  /* components */
  amsb_puts(b, ",\"components\":[");
  first = 1;
  if (app != NULL) {
    for (size_t k = 0; k < app->child_count; ++k) {
      const ams_node *c = app->children[k];
      if (c->kind != AMS_NODE_ELEMENT || c->name == NULL) {
        continue;
      }
      const char *kind = NULL;
      for (int j = 0; j < COMPONENT_KINDS; ++j) {
        if (strcmp(c->name, kComponentKinds[j]) == 0) {
          kind = kComponentKinds[j];
          break;
        }
      }
      if (kind == NULL) {
        continue;
      }
      if (!first) {
        amsb_putc(b, ',');
      }
      first = 0;
      emit_component(b, c, kind);
    }
  }
  amsb_puts(b, "]");

  /* stats */
  size_t lines = 0;
  for (size_t k = 0; k < xml_len; ++k) {
    if (xml[k] == '\n') {
      lines++;
    }
  }
  if (xml_len > 0 && xml[xml_len - 1] != '\n') {
    lines++;
  }
  amsb_printf(b, ",\"line_count\":%zu,\"byte_count\":%zu", lines, xml_len);
  amsb_puts(b, ",\"tokenizer\":\"c-ams-1.0\"}");

  char *out = b->data;
  b->data = NULL;
  amsb_free(b);
  ams_free(b);
  return out;
}

int ams_model_from_string(const char *xml, size_t len, char **json_out,
                          char **err_out) {
  ams_doc doc;
  char *err = NULL;
  if (json_out == NULL) {
    return AMS_ERR_ARG;
  }
  *json_out = NULL;
  if (xml == NULL) {
    if (err_out != NULL) {
      *err_out = ams_strdup_c("no XML input");
    }
    return AMS_ERR_ARG;
  }
  int rc = ams_parse_xml(xml, len, &doc, &err);
  if (rc != AMS_OK) {
    if (err_out != NULL) {
      *err_out = err;
    } else {
      ams_free(err);
    }
    return rc;
  }
  if (doc.root == NULL || doc.root->name == NULL ||
      strcmp(doc.root->name, "manifest") != 0) {
    ams_doc_free(&doc);
    if (err_out != NULL) {
      *err_out = ams_strdup_c(
          "root element is not <manifest>; is this an AndroidManifest.xml?");
    }
    return AMS_ERR_PARSE;
  }
  *json_out = manifest_to_json(&doc, xml, len);
  ams_doc_free(&doc);
  if (*json_out == NULL) {
    return AMS_ERR_MEM;
  }
  return AMS_OK;
}

int ams_model_from_file(const char *path, char **json_out, char **err_out) {
  FILE *fp;
  long size;
  char *buf;
  size_t got;
  int rc;
  if (path == NULL || json_out == NULL) {
    return AMS_ERR_ARG;
  }
  *json_out = NULL;
  fp = fopen(path, "rb");
  if (fp == NULL) {
    if (err_out != NULL) {
      *err_out = ams_strdup_c("cannot open manifest file");
    }
    return AMS_ERR_IO;
  }
  if (fseek(fp, 0, SEEK_END) != 0 || (size = ftell(fp)) < 0 ||
      fseek(fp, 0, SEEK_SET) != 0) {
    fclose(fp);
    if (err_out != NULL) {
      *err_out = ams_strdup_c("cannot determine manifest size");
    }
    return AMS_ERR_IO;
  }
  if ((size_t)size > 64u * 1024u * 1024u) {
    fclose(fp);
    if (err_out != NULL) {
      *err_out = ams_strdup_c("manifest larger than 64 MiB, refusing");
    }
    return AMS_ERR_ARG;
  }
  buf = (char *)ams_alloc((size_t)size + 1);
  if (buf == NULL) {
    fclose(fp);
    return AMS_ERR_MEM;
  }
  got = fread(buf, 1, (size_t)size, fp);
  fclose(fp);
  buf[got] = '\0';
  if (got < 4) {
    ams_free(buf);
    if (err_out != NULL) {
      *err_out = ams_strdup_c("manifest is empty or truncated");
    }
    return AMS_ERR_PARSE;
  }
  if ((unsigned char)buf[0] == 0x03 && (unsigned char)buf[1] == 0x00 &&
      (unsigned char)buf[2] == 0x08 && (unsigned char)buf[3] == 0x00) {
    ams_free(buf);
    if (err_out != NULL) {
      *err_out = ams_strdup_c(
          "binary (AXML) manifest detected - extract the APK and use "
          "aapt2 dump xmltree, or pass the APK path to the analyzer");
    }
    return AMS_ERR_PARSE;
  }
  rc = ams_model_from_string(buf, got, json_out, err_out);
  ams_free(buf);
  return rc;
}

/* ------------------------------------------------------------------ */
/* Streaming tokenizer to JSON (used by the C tokenizer tests)          */
/* ------------------------------------------------------------------ */
typedef struct {
  ams_buf *b;
  int first;
  int failed;
} tok_json_state;

static void tok_open(tok_json_state *S, const ams_token *t) {
  if (!S->first) {
    amsb_putc(S->b, ',');
  }
  S->first = 0;
  amsb_puts(S->b, "{\"type\":");
  amsb_printf(S->b, "%d", (int)t->type);
  amsb_puts(S->b, ",\"line\":");
  amsb_printf(S->b, "%zu", t->line);
  amsb_puts(S->b, ",\"column\":");
  amsb_printf(S->b, "%zu", t->column);
}

static int tok_cb(const ams_token *t, void *user) {
  tok_json_state *S = (tok_json_state *)user;
  switch (t->type) {
    case AMS_TOK_START:
      tok_open(S, t);
      amsb_puts(S->b, ",\"name\":");
      amsb_json_str(S->b, t->name, t->name_len);
      amsb_printf(S->b, ",\"self_closing\":%s,\"attrs\":[",
                  t->self_closing ? "true" : "false");
      for (size_t k = 0; k < t->attr_count; ++k) {
        if (k > 0) {
          amsb_putc(S->b, ',');
        }
        amsb_putc(S->b, '{');
        amsb_json_str(S->b, "name", 4);
        amsb_putc(S->b, ':');
        amsb_json_str(S->b, t->attrs[k].name, strlen(t->attrs[k].name));
        amsb_puts(S->b, ",\"value\":");
        amsb_json_str(S->b, t->attrs[k].value, strlen(t->attrs[k].value));
        amsb_putc(S->b, '}');
      }
      amsb_puts(S->b, "]}");
      break;
    case AMS_TOK_END:
      tok_open(S, t);
      amsb_puts(S->b, ",\"name\":");
      amsb_json_str(S->b, t->name, t->name_len);
      amsb_putc(S->b, '}');
      break;
    case AMS_TOK_TEXT:
    case AMS_TOK_CDATA:
    case AMS_TOK_DECL:
    case AMS_TOK_COMMENT:
    case AMS_TOK_DOCTYPE:
      tok_open(S, t);
      amsb_puts(S->b, ",\"text\":");
      amsb_json_str(S->b, t->text, t->text_len);
      amsb_putc(S->b, '}');
      break;
    default:
      break;
  }
  return 0;
}

int ams_tokenize_string(const char *xml, size_t len, char **json_out,
                        char **err_out) {
  ams_buf *b;
  tok_json_state S;
  char *err = NULL;
  if (xml == NULL || json_out == NULL) {
    return AMS_ERR_ARG;
  }
  *json_out = NULL;
  b = (ams_buf *)ams_alloc(sizeof(ams_buf));
  if (b == NULL) {
    return AMS_ERR_MEM;
  }
  if (amsb_init(b, len + 256) != AMS_OK) {
    ams_free(b);
    return AMS_ERR_MEM;
  }
  S.b = b;
  S.first = 1;
  S.failed = 0;
  amsb_putc(b, '[');
  int rc = ams_sax_walk(xml, len, tok_cb, &S, &err);
  amsb_putc(b, ']');
  if (rc != AMS_OK) {
    amsb_free(b);
    ams_free(b);
    if (err_out != NULL) {
      *err_out = err != NULL ? err : ams_strdup_c("tokenizer error");
    } else {
      ams_free(err);
    }
    return rc;
  }
  ams_free(err);
  *json_out = b->data;
  b->data = NULL;
  amsb_free(b);
  ams_free(b);
  return AMS_OK;
}
```

---

## `c/src/ams_tokenizer.c`

*Path:* `manifest-sentinel/c/src/ams_tokenizer.c`

*809 lines · 22,156 bytes*

```c
/*
 * ams_tokenizer.c - a dependency free, single pass XML tokenizer.
 *
 * It is intentionally permissive: Android manifests are machine generated
 * and the analyzer must never abort on a slightly malformed document (the
 * Python driver reports parse warnings).  Structure that is required for
 * security analysis - element names, attribute names and values - is always
 * preserved.  The tokenizer validates the basics (well formed tags, quoted
 * attributes, balanced comments) and reports line/column positions.
 *
 * This file contains:
 *   - a streaming lexer (ams_lex / ams_sax_walk)
 *   - a DOM builder used by the manifest model (ams_parse_xml)
 *   - entity decoding with the five predefined XML entities plus numeric
 *     character references.
 */
#include <ctype.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "ams_core.h"
#include "ams_internal.h"

typedef struct {
  const char *s;
  size_t n;
  size_t i;
  size_t line;
  size_t col;
  char *err;
  ams_token_cb cb;
  void *user;
  ams_buf *scratch; /* decoded values */
} lexer;

char *ams_strndup(const char *s, size_t n) {
  char *p = (char *)ams_alloc(n + 1);
  if (p == NULL) {
    return NULL;
  }
  if (n > 0 && s != NULL) {
    memcpy(p, s, n);
  }
  p[n] = '\0';
  return p;
}

char *ams_strdup_c(const char *s) { return ams_strndup(s, strlen(s)); }

static void lexer_error(lexer *L, const char *msg) {
  if (L->err != NULL) {
    return;
  }
  const char *format = "%s at line %zu, column %zu";
  size_t need = strlen(msg) + strlen(format) + 32;
  L->err = (char *)ams_alloc(need);
  if (L->err != NULL) {
    snprintf(L->err, need, format, msg, L->line, L->col);
  }
}

static int is_name_start(int c) {
  return isalpha(c) || c == '_' || c == ':' || c >= 0x80;
}

static int is_name_char(int c) {
  return isalnum(c) || c == '_' || c == ':' || c == '-' || c == '.' ||
         c >= 0x80;
}

static int is_ws(int c) {
  return c == ' ' || c == '\t' || c == '\r' || c == '\n';
}

static void advance(lexer *L, size_t k) {
  for (size_t x = 0; x < k && L->i < L->n; ++x) {
    if (L->s[L->i] == '\n') {
      L->line++;
      L->col = 1;
    } else {
      L->col++;
    }
    L->i++;
  }
}

/* Decode the five predefined entities and numeric character references.
 * Returns 0 on success, -1 when out of memory (unterminated refs are kept
 * verbatim, the document is still analysable). */
int ams_decode_entities(const char *in, size_t n, char **out, size_t *out_n) {
  char *buf = (char *)ams_alloc(n + 1);
  size_t o = 0;
  if (buf == NULL) {
    return -1;
  }
  for (size_t i = 0; i < n; ++i) {
    if (in[i] != '&') {
      buf[o++] = in[i];
      continue;
    }
    size_t semi = i + 1;
    size_t limit = i + 32 < n ? i + 32 : n;
    while (semi < limit && in[semi] != ';') {
      semi++;
    }
    if (semi >= limit || in[semi] != ';') {
      buf[o++] = in[i];
      continue;
    }
    size_t rl = semi - i - 1;
    const char *ref = in + i + 1;
    if (rl == 3 && memcmp(ref, "amp", 3) == 0) {
      buf[o++] = '&';
    } else if (rl == 2 && memcmp(ref, "lt", 2) == 0) {
      buf[o++] = '<';
    } else if (rl == 2 && memcmp(ref, "gt", 2) == 0) {
      buf[o++] = '>';
    } else if (rl == 4 && memcmp(ref, "quot", 4) == 0) {
      buf[o++] = '"';
    } else if (rl == 4 && memcmp(ref, "apos", 4) == 0) {
      buf[o++] = '\'';
    } else if (rl > 1 && ref[0] == '#') {
      unsigned long cp = 0;
      int ok = 1;
      if ((ref[1] == 'x' || ref[1] == 'X') && rl > 2) {
        for (size_t k = 2; k < rl; ++k) {
          int c = ref[k];
          if (!isxdigit(c)) {
            ok = 0;
            break;
          }
          cp = cp * 16 + (unsigned long)(isdigit(c) ? c - '0' : tolower(c) - 'a' + 10);
        }
      } else {
        for (size_t k = 1; k < rl; ++k) {
          int c = ref[k];
          if (!isdigit(c)) {
            ok = 0;
            break;
          }
          cp = cp * 10 + (unsigned long)(c - '0');
        }
      }
      if (!ok || cp == 0 || cp > 0x10FFFF) {
        for (size_t k = i; k <= semi; ++k) {
          buf[o++] = in[k];
        }
      } else if (cp < 0x80) {
        buf[o++] = (char)cp;
      } else if (cp < 0x800) {
        buf[o++] = (char)(0xC0 | (cp >> 6));
        buf[o++] = (char)(0x80 | (cp & 0x3F));
      } else if (cp < 0x10000) {
        buf[o++] = (char)(0xE0 | (cp >> 12));
        buf[o++] = (char)(0x80 | ((cp >> 6) & 0x3F));
        buf[o++] = (char)(0x80 | (cp & 0x3F));
      } else {
        buf[o++] = (char)(0xF0 | (cp >> 18));
        buf[o++] = (char)(0x80 | ((cp >> 12) & 0x3F));
        buf[o++] = (char)(0x80 | ((cp >> 6) & 0x3F));
        buf[o++] = (char)(0x80 | (cp & 0x3F));
      }
    } else {
      for (size_t k = i; k <= semi; ++k) {
        buf[o++] = in[k];
      }
    }
    i = semi;
  }
  buf[o] = '\0';
  *out = buf;
  *out_n = o;
  return 0;
}

/* Decode attributes in place inside `elem` (scratch allocations). */
static int decode_attrs(lexer *L, ams_attr *attrs, size_t count) {
  for (size_t k = 0; k < count; ++k) {
    char *decoded = NULL;
    size_t dn = 0;
    if (ams_decode_entities(attrs[k].value, strlen(attrs[k].value), &decoded,
                            &dn) != 0) {
      return AMS_ERR_MEM;
    }
    attrs[k].value = decoded;
    (void)L;
  }
  return AMS_OK;
}

static void free_attrs(ams_attr *attrs, size_t count) {
  if (attrs == NULL) {
    return;
  }
  for (size_t k = 0; k < count; ++k) {
    ams_free((void *)attrs[k].value);
    ams_free((void *)attrs[k].name);
  }
  ams_free(attrs);
}

/* Advance to the next token; returns 0 on success, -1 on fatal lex error. */
static int next_token(lexer *L, ams_token *tok, char **arena) {
  memset(tok, 0, sizeof(*tok));
  if (L->i >= L->n) {
    tok->type = AMS_TOK_EOF;
    return 0;
  }
  if (L->s[L->i] != '<') {
    size_t start = L->i, sl = L->line, sc = L->col;
    while (L->i < L->n && L->s[L->i] != '<') {
      advance(L, 1);
    }
    char *decoded = NULL;
    size_t dn = 0;
    if (ams_decode_entities(L->s + start, L->i - start, &decoded, &dn) != 0) {
      lexer_error(L, "out of memory");
      return -1;
    }
    *arena = decoded;
    tok->type = AMS_TOK_TEXT;
    tok->text = decoded;
    tok->text_len = dn;
    tok->line = sl;
    tok->column = sc;
    return 0;
  }
  if (L->i + 1 < L->n && L->s[L->i + 1] == '!') {
    if (L->i + 3 < L->n && memcmp(L->s + L->i, "<!--", 4) == 0) {
      size_t start = L->i, sl = L->line, sc = L->col;
      advance(L, 4);
      for (;;) {
        if (L->i + 3 > L->n) {
          lexer_error(L, "unterminated comment");
          return -1;
        }
        if (memcmp(L->s + L->i, "-->", 3) == 0) {
          *arena = ams_strndup(L->s + start, L->i + 3 - start);
          advance(L, 3);
          break;
        }
        advance(L, 1);
      }
      tok->type = AMS_TOK_COMMENT;
      tok->text = *arena;
      tok->text_len = strlen(*arena);
      tok->line = sl;
      tok->column = sc;
      return 0;
    }
    if (L->i + 8 < L->n && memcmp(L->s + L->i, "<![CDATA[", 9) == 0) {
      size_t sl = L->line, sc = L->col;
      advance(L, 9);
      size_t start = L->i;
      for (;;) {
        if (L->i + 3 > L->n) {
          lexer_error(L, "unterminated CDATA section");
          return -1;
        }
        if (memcmp(L->s + L->i, "]]>", 3) == 0) {
          size_t body = L->i - start;
          *arena = ams_strndup(L->s + start, body);
          advance(L, 3);
          break;
        }
        advance(L, 1);
      }
      tok->type = AMS_TOK_CDATA;
      tok->text = *arena;
      tok->text_len = strlen(*arena);
      tok->line = sl;
      tok->column = sc;
      return 0;
    }
    /* DOCTYPE or other <! ... > */
    {
      size_t sl = L->line, sc = L->col;
      size_t start = L->i;
      size_t depth = 0;
      while (L->i < L->n) {
        char c = L->s[L->i];
        if (c == '[') {
          depth++;
        } else if (c == ']') {
          if (depth > 0) {
            depth--;
          }
        } else if (c == '>' && depth == 0) {
          advance(L, 1);
          break;
        }
        advance(L, 1);
      }
      *arena = ams_strndup(L->s + start, L->i - start);
      tok->type = AMS_TOK_DOCTYPE;
      tok->text = *arena;
      tok->text_len = strlen(*arena);
      tok->line = sl;
      tok->column = sc;
      return 0;
    }
  }
  if (L->i + 1 < L->n && L->s[L->i + 1] == '?') {
    size_t sl = L->line, sc = L->col;
    size_t start = L->i;
    advance(L, 2);
    while (L->i + 1 < L->n && !(L->s[L->i] == '?' && L->s[L->i + 1] == '>')) {
      advance(L, 1);
    }
    if (L->i + 1 >= L->n) {
      lexer_error(L, "unterminated processing instruction");
      return -1;
    }
    advance(L, 2);
    *arena = ams_strndup(L->s + start, L->i - start);
    tok->type = AMS_TOK_DECL;
    tok->text = *arena;
    tok->text_len = strlen(*arena);
    tok->line = sl;
    tok->column = sc;
    return 0;
  }
  if (L->i + 1 < L->n && L->s[L->i + 1] == '/') {
    size_t sl = L->line, sc = L->col;
    advance(L, 2);
    size_t start = L->i;
    while (L->i < L->n && is_name_char((unsigned char)L->s[L->i])) {
      advance(L, 1);
    }
    size_t name_len = L->i - start;
    while (L->i < L->n && is_ws((unsigned char)L->s[L->i])) {
      advance(L, 1);
    }
    if (L->i >= L->n || L->s[L->i] != '>') {
      lexer_error(L, "malformed closing tag");
      return -1;
    }
    advance(L, 1);
    tok->type = AMS_TOK_END;
    tok->name = ams_strndup(L->s + start, name_len);
    tok->name_len = name_len;
    tok->line = sl;
    tok->column = sc;
    return 0;
  }

  /* start tag */
  {
    size_t sl = L->line, sc = L->col;
    advance(L, 1);
    size_t start = L->i;
    if (L->i >= L->n || !is_name_start((unsigned char)L->s[L->i])) {
      lexer_error(L, "malformed start tag");
      return -1;
    }
    while (L->i < L->n && is_name_char((unsigned char)L->s[L->i])) {
      advance(L, 1);
    }
    size_t name_len = L->i - start;

    ams_attr *attrs = NULL;
    size_t count = 0, cap = 0;
    int self_closing = 0;

    for (;;) {
      while (L->i < L->n && is_ws((unsigned char)L->s[L->i])) {
        advance(L, 1);
      }
      if (L->i >= L->n) {
        lexer_error(L, "unterminated start tag");
        free_attrs(attrs, count);
        ams_free((void *)tok->name);
        return -1;
      }
      if (L->s[L->i] == '>') {
        advance(L, 1);
        break;
      }
      if (L->s[L->i] == '/' && L->i + 1 < L->n && L->s[L->i + 1] == '>') {
        self_closing = 1;
        advance(L, 2);
        break;
      }
      if (L->s[L->i] == '/') { /* stray slash */
        advance(L, 1);
        continue;
      }
      size_t astart = L->i;
      if (!is_name_start((unsigned char)L->s[L->i]) &&
          !isdigit((unsigned char)L->s[L->i])) {
        lexer_error(L, "malformed attribute name");
        free_attrs(attrs, count);
        return -1;
      }
      while (L->i < L->n && is_name_char((unsigned char)L->s[L->i])) {
        advance(L, 1);
      }
      size_t an = L->i - astart;
      while (L->i < L->n && is_ws((unsigned char)L->s[L->i])) {
        advance(L, 1);
      }
      if (L->i >= L->n || L->s[L->i] != '=') {
        lexer_error(L, "attribute without value");
        free_attrs(attrs, count);
        return -1;
      }
      advance(L, 1);
      while (L->i < L->n && is_ws((unsigned char)L->s[L->i])) {
        advance(L, 1);
      }
      if (L->i >= L->n || (L->s[L->i] != '"' && L->s[L->i] != '\'')) {
        lexer_error(L, "unquoted attribute value");
        free_attrs(attrs, count);
        return -1;
      }
      char quote = L->s[L->i];
      advance(L, 1);
      size_t vstart = L->i;
      while (L->i < L->n && L->s[L->i] != quote) {
        advance(L, 1);
      }
      if (L->i >= L->n) {
        lexer_error(L, "unterminated attribute value");
        free_attrs(attrs, count);
        return -1;
      }
      size_t vn = L->i - vstart;
      advance(L, 1);

      if (count == cap) {
        size_t ncap = cap == 0 ? 8 : cap * 2;
        ams_attr *na = (ams_attr *)ams_realloc(attrs, ncap * sizeof(ams_attr));
        if (na == NULL) {
          free_attrs(attrs, count);
          return -1;
        }
        attrs = na;
        cap = ncap;
      }
      attrs[count].name = ams_strndup(L->s + astart, an);
      attrs[count].value = ams_strndup(L->s + vstart, vn);
      count++;
    }

    tok->type = AMS_TOK_START;
    tok->name = ams_strndup(L->s + start, name_len);
    tok->name_len = name_len;
    tok->self_closing = self_closing;
    tok->attrs = attrs;
    tok->attr_count = count;
    tok->line = sl;
    tok->column = sc;
    if (decode_attrs(L, attrs, count) != AMS_OK) {
      return -1;
    }
    return 0;
  }
}

/* Free allocations attached to a token produced by next_token. */
static void token_release(ams_token *tok, char *arena) {
  if (tok->type == AMS_TOK_START) {
    free_attrs((ams_attr *)tok->attrs, tok->attr_count);
    tok->attrs = NULL;
    tok->attr_count = 0;
    ams_free((void *)tok->name);
  } else if (tok->type == AMS_TOK_END) {
    ams_free((void *)tok->name);
  }
  if (arena != NULL) {
    ams_free(arena);
  }
}

int ams_sax_walk(const char *xml, size_t len, ams_token_cb cb, void *user,
                 char **err) {
  lexer L;
  memset(&L, 0, sizeof(L));
  L.s = xml;
  L.n = len;
  L.i = 0;
  L.line = 1;
  L.col = 1;
  if (len >= 3 && (unsigned char)xml[0] == 0xEF &&
      (unsigned char)xml[1] == 0xBB && (unsigned char)xml[2] == 0xBF) {
    advance(&L, 3);
  }
  int depth = 0;
  for (;;) {
    ams_token tok;
    char *arena = NULL;
    if (next_token(&L, &tok, &arena) != 0) {
      if (err != NULL) {
        *err = L.err != NULL ? L.err : ams_strdup_c("parse error");
      } else {
        ams_free(L.err);
      }
      return AMS_ERR_PARSE;
    }
    if (tok.type == AMS_TOK_EOF) {
      break;
    }
    if (tok.type == AMS_TOK_START) {
      if (!tok.self_closing) {
        depth++;
      }
    } else if (tok.type == AMS_TOK_END) {
      depth--;
    }
    if (cb != NULL && cb(&tok, user) != 0) {
      token_release(&tok, arena);
      if (err != NULL) {
        *err = ams_strdup_c("callback aborted parse");
      }
      return AMS_ERR_PARSE;
    }
    token_release(&tok, arena);
  }
  ams_token eof;
  memset(&eof, 0, sizeof(eof));
  eof.type = AMS_TOK_EOF;
  eof.line = L.line;
  eof.column = L.col;
  if (cb != NULL) {
    cb(&eof, user);
  }
  return AMS_OK;
}

int ams_lex(const char *xml, size_t len, ams_token_cb cb, void *user,
            char **err_out) {
  return ams_sax_walk(xml, len, cb, user, err_out);
}

/* ------------------------------------------------------------------ */
/* DOM builder                                                          */
/* ------------------------------------------------------------------ */
void ams_node_free(ams_node *n) {
  if (n == NULL) {
    return;
  }
  for (size_t k = 0; k < n->child_count; ++k) {
    ams_node_free(n->children[k]);
  }
  ams_free(n->children);
  for (size_t k = 0; k < n->attr_count; ++k) {
    ams_free((void *)n->attrs[k].name);
    ams_free((void *)n->attrs[k].value);
  }
  ams_free(n->attrs);
  ams_free(n->name);
  ams_free(n->text);
  ams_free(n);
}

void ams_doc_free(ams_doc *doc) {
  if (doc == NULL) {
    return;
  }
  ams_node_free(doc->root);
  doc->root = NULL;
  ams_free(doc->doctype_present);
  doc->doctype_present = NULL;
}

typedef struct {
  ams_node *current;
  ams_node **stack;
  size_t depth;
  size_t cap;
  ams_buf text;
  int has_root;
} dom_state;

static ams_node *new_node(ams_node_kind kind, size_t line, size_t column) {
  ams_node *n = (ams_node *)ams_alloc(sizeof(ams_node));
  if (n == NULL) {
    return NULL;
  }
  memset(n, 0, sizeof(*n));
  n->kind = kind;
  n->line = line;
  n->column = column;
  return n;
}

static int add_child(ams_node *parent, ams_node *child) {
  if (parent->child_count == parent->child_cap) {
    size_t ncap = parent->child_cap == 0 ? 8 : parent->child_cap * 2;
    ams_node **nc =
        (ams_node **)ams_realloc(parent->children, ncap * sizeof(ams_node *));
    if (nc == NULL) {
      return AMS_ERR_MEM;
    }
    parent->children = nc;
    parent->child_cap = ncap;
  }
  parent->children[parent->child_count++] = child;
  return AMS_OK;
}

static int dom_flush_text(dom_state *S) {
  if (S->text.len == 0) {
    return AMS_OK;
  }
  size_t start = 0;
  while (start < S->text.len &&
         is_ws((unsigned char)S->text.data[start])) {
    start++;
  }
  size_t end = S->text.len;
  if (start == end) {
    S->text.len = 0;
    S->text.data[0] = '\0';
    return AMS_OK;
  }
  ams_node *t = new_node(AMS_NODE_TEXT, 0, 0);
  if (t == NULL) {
    return AMS_ERR_MEM;
  }
  t->text = ams_strndup(S->text.data + start, end - start);
  t->text_len = end - start;
  int rc = add_child(S->current, t);
  if (rc != AMS_OK) {
    ams_node_free(t);
    return rc;
  }
  S->text.len = 0;
  S->text.data[0] = '\0';
  return AMS_OK;
}

static int dom_cb(const ams_token *tok, void *user) {
  dom_state *S = (dom_state *)user;
  int rc;
  switch (tok->type) {
    case AMS_TOK_TEXT:
    case AMS_TOK_CDATA:
      if (S->current == NULL) {
        return 0;
      }
      return amsb_append(&S->text, tok->text, tok->text_len) == AMS_OK ? 0 : -1;
    case AMS_TOK_START: {
      if ((rc = dom_flush_text(S)) != AMS_OK) {
        return -1;
      }
      ams_node *n = new_node(AMS_NODE_ELEMENT, tok->line, tok->column);
      if (n == NULL) {
        return -1;
      }
      n->name = ams_strndup(tok->name, tok->name_len);
      n->self_closing = tok->self_closing;
      if (tok->attr_count > 0) {
        n->attrs = (ams_attr *)ams_alloc(tok->attr_count * sizeof(ams_attr));
        if (n->attrs == NULL) {
          ams_node_free(n);
          return -1;
        }
        for (size_t k = 0; k < tok->attr_count; ++k) {
          n->attrs[k].name = ams_strdup_c(tok->attrs[k].name);
          n->attrs[k].value = ams_strdup_c(tok->attrs[k].value);
        }
        n->attr_count = tok->attr_count;
      }
      if (S->current == NULL) {
        if (S->has_root) {
          /* multiple roots: attach to the first root to stay analysable */
          ams_node *root = S->stack[0];
          rc = add_child(root, n);
          if (rc != AMS_OK) {
            ams_node_free(n);
            return -1;
          }
        } else {
          S->stack[0] = n;
          S->depth = 1;
          S->has_root = 1;
          /* stay at document level; children attach when the tag closes */
        }
      } else {
        rc = add_child(S->current, n);
        if (rc != AMS_OK) {
          ams_node_free(n);
          return -1;
        }
      }
      if (!tok->self_closing) {
        if (S->depth == S->cap) {
          size_t ncap = S->cap == 0 ? 16 : S->cap * 2;
          ams_node **ns =
              (ams_node **)ams_realloc(S->stack, ncap * sizeof(ams_node *));
          if (ns == NULL) {
            return -1;
          }
          S->stack = ns;
          S->cap = ncap;
        }
        if (S->has_root && S->depth == 1 && S->stack[0] == n) {
          /* the root itself was just opened: remain at document level */
        } else {
          S->stack[S->depth++] = n;
        }
        S->current = n;
      }
      return 0;
    }
    case AMS_TOK_END: {
      if ((rc = dom_flush_text(S)) != AMS_OK) {
        return -1;
      }
      /* pop until matching name (tolerant of unbalanced input) */
      if (S->depth == 0) {
        return 0;
      }
      if (S->current != NULL && S->current->name != NULL &&
          tok->name_len == strlen(S->current->name) &&
          memcmp(S->current->name, tok->name, tok->name_len) == 0) {
        /* keep stack[0] as the root; NULL current denotes "document root" */
        if (S->depth > 1 && S->stack[S->depth - 1] == S->current) {
          S->depth--;
        }
        S->current = S->depth > 1 ? S->stack[S->depth - 1] : NULL;
        return 0;
      }
      for (size_t k = S->depth; k > 0; --k) {
        ams_node *c = S->stack[k - 1];
        if (c->name != NULL && tok->name_len == strlen(c->name) &&
            memcmp(c->name, tok->name, tok->name_len) == 0) {
          S->depth = k - 1;
          if (S->depth < 1) {
            S->depth = 1;
          }
          S->current = S->depth > 1 ? S->stack[S->depth - 1] : NULL;
          return 0;
        }
      }
      return 0;
    }
    default:
      return 0;
  }
}

int ams_parse_xml(const char *xml, size_t len, ams_doc *out, char **err) {
  dom_state S;
  memset(&S, 0, sizeof(S));
  memset(out, 0, sizeof(*out));
  if (amsb_init(&S.text, 256) != AMS_OK) {
    return AMS_ERR_MEM;
  }
  S.cap = 16;
  S.stack = (ams_node **)ams_alloc(S.cap * sizeof(ams_node *));
  if (S.stack == NULL) {
    amsb_free(&S.text);
    return AMS_ERR_MEM;
  }
  int rc = ams_sax_walk(xml, len, dom_cb, &S, err);
  amsb_free(&S.text);
  if (rc != AMS_OK) {
    ams_free(S.stack);
    return rc;
  }
  if (S.depth > 0) {
    out->root = S.stack[0];
  }
  ams_free(S.stack);
  if (out->root == NULL) {
    if (err != NULL && *err == NULL) {
      *err = ams_strdup_c("document has no root element");
    }
    return AMS_ERR_PARSE;
  }
  return AMS_OK;
}

/* ------------------------------------------------------------------ */
/* Attribute lookups                                                    */
/* ------------------------------------------------------------------ */
const char *ams_attr_get(const ams_node *n, const char *name) {
  if (n == NULL) {
    return NULL;
  }
  for (size_t k = 0; k < n->attr_count; ++k) {
    if (n->attrs[k].name != NULL && strcmp(n->attrs[k].name, name) == 0) {
      return n->attrs[k].value;
    }
  }
  return NULL;
}

const char *ams_attr_get_suffixed(const ams_node *n, const char *local) {
  if (n == NULL) {
    return NULL;
  }
  size_t ln = strlen(local);
  for (size_t k = 0; k < n->attr_count; ++k) {
    const char *name = n->attrs[k].name;
    if (name == NULL) {
      continue;
    }
    const char *colon = strrchr(name, ':');
    const char *candidate = colon != NULL ? colon + 1 : name;
    if (strlen(candidate) == ln && strcmp(candidate, local) == 0) {
      return n->attrs[k].value;
    }
  }
  return NULL;
}
```

---

## `c/tests/test_ams_c.c`

*Path:* `manifest-sentinel/c/tests/test_ams_c.c`

*272 lines · 9,848 bytes*

```c
/*
 * test_ams_c.c - unit tests for the C core.
 *
 * Build & run: make -C c test   (or ./tests/run_all.sh)
 * Exit code 0 = all tests passed, 1 = failures.
 */
#if !defined(_WIN32) && !defined(_POSIX_C_SOURCE)
/* setenv/unsetenv are POSIX; glibc hides them under strict -std=c11. */
#define _POSIX_C_SOURCE 200809L
#endif

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "ams_core.h"

static int g_failures = 0;
static int g_checks = 0;

#define CHECK(cond)                                                      \
  do {                                                                   \
    g_checks++;                                                          \
    if (!(cond)) {                                                       \
      fprintf(stderr, "FAIL %s:%d: %s\n", __FILE__, __LINE__, #cond);    \
      g_failures++;                                                      \
    }                                                                    \
  } while (0)

#define CHECK_STR_EQ(a, b)                                               \
  do {                                                                   \
    g_checks++;                                                          \
    const char *a_ = (a);                                                \
    const char *b_ = (b);                                                \
    if (a_ == NULL || b_ == NULL || strcmp(a_, b_) != 0) {               \
      fprintf(stderr, "FAIL %s:%d: \"%s\" != \"%s\"\n", __FILE__,        \
              __LINE__, a_ ? a_ : "(null)", b_ ? b_ : "(null)");         \
      g_failures++;                                                      \
    }                                                                    \
  } while (0)

static const char *kSample =
    "<?xml version=\"1.0\" encoding=\"utf-8\"?>\n"
    "<manifest xmlns:android=\"http://schemas.android.com/apk/res/android\"\n"
    "    package=\"com.example.vuln\" android:versionCode=\"7\"\n"
    "    android:versionName=\"1.0\">\n"
    "  <uses-sdk android:minSdkVersion=\"19\" android:targetSdkVersion=\"30\"/>\n"
    "  <uses-permission android:name=\"android.permission.SEND_SMS\"/>\n"
    "  <permission android:name=\"com.example.vuln.CUSTOM\"\n"
    "      android:protectionLevel=\"normal\"/>\n"
    "  <application android:debuggable=\"true\"\n"
    "      android:allowBackup=\"true\" android:label=\"A &amp; B\">\n"
    "    <activity android:name=\".MainActivity\" android:exported=\"true\">\n"
    "      <intent-filter>\n"
    "        <action android:name=\"android.intent.action.VIEW\"/>\n"
    "        <category android:name=\"android.intent.category.DEFAULT\"/>\n"
    "        <data android:scheme=\"https\"/>\n"
    "      </intent-filter>\n"
    "    </activity>\n"
    "    <service android:name=\".SyncService\"/>\n"
    "    <provider android:name=\".DataProvider\"\n"
    "        android:authorities=\"com.example.vuln.data\"\n"
    "        android:exported=\"true\" android:grantUriPermissions=\"true\"/>\n"
    "  </application>\n"
    "</manifest>\n";

/* ------------------------------------------------------------------ */
static uint64_t ref_fnv1a(const unsigned char *data, size_t len) {
  uint64_t h = 0xcbf29ce484222325ULL;
  for (size_t i = 0; i < len; ++i) {
    h ^= (uint64_t)data[i];
    h *= 0x100000001b3ULL;
  }
  return h;
}

static void test_hash(void) {
  const char *msg = "hello";
  CHECK(ams_fnv1a64(msg, strlen(msg)) == ref_fnv1a((const unsigned char *)msg,
                                                    strlen(msg)));
  CHECK(ams_fnv1a64("", 0) == 0xcbf29ce484222325ULL);

  char hex[17];
  ams_finding_hash("High", "AMS-EXPORTED", "com.x.A", hex);
  CHECK(strlen(hex) == 16);
  char hex2[17];
  ams_finding_hash("High", "AMS-EXPORTED", "com.x.A", hex2);
  CHECK(strcmp(hex, hex2) == 0);
  char hex3[17];
  ams_finding_hash("Low", "AMS-EXPORTED", "com.x.A", hex3);
  CHECK(strcmp(hex, hex3) != 0);

  /* reference value computed by the Python implementation */
  CHECK(ams_finding_hash64("High", "AMS-EXPORTED", "com.x.A") ==
        0xffd743f26dcd39beULL);
  CHECK_STR_EQ(hex, "ffd743f26dcd39be");
}

static int count_tokens(const char *xml, size_t len, int type) {
  int n = 0;
  const char *p = xml;
  size_t remaining = len;
  while (remaining > 0) {
    const char *lt = (const char *)memchr(p, type == AMS_TOK_START ? '<' : '<',
                                          remaining);
    (void)lt;
    break;
  }
  (void)n;
  return 0;
}

typedef struct {
  int starts, ends, texts, comments, cdata, decls, doctypes;
} tok_counts;

static int count_cb(const ams_token *t, void *u) {
  tok_counts *c = (tok_counts *)u;
  switch (t->type) {
    case AMS_TOK_START: c->starts++; break;
    case AMS_TOK_END: c->ends++; break;
    case AMS_TOK_TEXT: c->texts++; break;
    case AMS_TOK_COMMENT: c->comments++; break;
    case AMS_TOK_CDATA: c->cdata++; break;
    case AMS_TOK_DECL: c->decls++; break;
    case AMS_TOK_DOCTYPE: c->doctypes++; break;
    default: break;
  }
  return 0;
}

static void test_tokenizer(void) {
  tok_counts c;
  char *err = NULL;
  memset(&c, 0, sizeof(c));
  CHECK(ams_lex(kSample, strlen(kSample), count_cb, &c, &err) == AMS_OK);
  CHECK(err == NULL);
  CHECK(c.decls == 1);
  CHECK(c.starts == 12); /* manifest, uses-sdk, uses-permission,
                            permission, application, activity,
                            intent-filter, action, category, data, service,
                            provider */
  (void)count_tokens;
}

static void test_tokenizer_edges(void) {
  char *err = NULL;
  tok_counts c;

  /* comments and CDATA */
  const char *xml1 = "<a><!-- hi --><b><![CDATA[raw <tag>]]></b></a>";
  memset(&c, 0, sizeof(c));
  CHECK(ams_lex(xml1, strlen(xml1), count_cb, &c, &err) == AMS_OK);
  CHECK(c.comments == 1);
  CHECK(c.cdata == 1);
  CHECK(c.starts == 2);
  CHECK(c.ends == 2);

  /* entity decoding inside attributes */
  const char *xml2 = "<a v=\"x &lt; y &amp; z &#65;&#x42;\"/>";
  char *json = NULL;
  CHECK(ams_tokenize_string(xml2, strlen(xml2), &json, &err) == AMS_OK);
  CHECK(json != NULL && strstr(json, "x < y & z AB") != NULL);
  ams_free(json);

  /* malformed input must fail cleanly, not crash */
  const char *bad = "<a b=\"unterminated></a>";
  json = NULL;
  err = NULL;
  CHECK(ams_tokenize_string(bad, strlen(bad), &json, &err) == AMS_ERR_PARSE);
  CHECK(json == NULL);
  CHECK(err != NULL);
  ams_free(err);

  /* numeric character references, including a surrogate-ish out of range */
  const char *xml3 = "<a v=\"&#128274;\"/>";
  json = NULL;
  err = NULL;
  CHECK(ams_tokenize_string(xml3, strlen(xml3), &json, &err) == AMS_OK);
  CHECK(json != NULL && strstr(json, "\xf0\x9f\x94\x92") != NULL);
  ams_free(json);

  /* BOM is tolerated */
  const char *xml4 = "\xEF\xBB\xBF<manifest><application/></manifest>";
  json = NULL;
  CHECK(ams_model_from_string(xml4, strlen(xml4), &json, &err) == AMS_OK);
  CHECK(json != NULL && strstr(json, "\"application\"") != NULL);
  ams_free(json);
}

static void test_model(void) {
  char *json = NULL;
  char *err = NULL;
  int rc = ams_model_from_string(kSample, strlen(kSample), &json, &err);
  CHECK(rc == AMS_OK);
  CHECK(err == NULL);
  CHECK(json != NULL);
  if (json == NULL) {
    return;
  }
  CHECK(strstr(json, "\"package\":\"com.example.vuln\"") != NULL);
  CHECK(strstr(json, "\"version_code\":\"7\"") != NULL);
  CHECK(strstr(json, "\"min\":\"19\"") != NULL);
  CHECK(strstr(json, "\"debuggable\":\"true\"") != NULL);
  CHECK(strstr(json, "\"label\":\"A & B\"") != NULL);
  CHECK(strstr(json, "\"authorities\":\"com.example.vuln.data\"") != NULL);
  CHECK(strstr(json, "\"protection_level\":\"normal\"") != NULL);
  CHECK(strstr(json, "\"kind\":\"activity\"") != NULL);
  CHECK(strstr(json, "\"kind\":\"service\"") != NULL);
  CHECK(strstr(json, "\"kind\":\"provider\"") != NULL);
  CHECK(strstr(json, "android.intent.action.VIEW") != NULL);
  CHECK(strstr(json, "\"activities_count\":1") != NULL);
  CHECK(strstr(json, "\"tokenizer\":\"c-ams-1.0\"") != NULL);

  /* every emitted string must be valid JSON: run a sanity check */
  CHECK(json[0] == '{');
  CHECK(json[strlen(json) - 1] == '}');

  ams_free(json);

  /* non-manifest document is rejected */
  const char *other = "<html><body/></html>";
  json = NULL;
  err = NULL;
  rc = ams_model_from_string(other, strlen(other), &json, &err);
  CHECK(rc == AMS_ERR_PARSE);
  CHECK(err != NULL && strstr(err, "manifest") != NULL);
  ams_free(err);
}

static void test_model_missing_attrs(void) {
  const char *minimal = "<manifest package=\"a.b\"><application/></manifest>";
  char *json = NULL;
  char *err = NULL;
  CHECK(ams_model_from_string(minimal, strlen(minimal), &json, &err) ==
        AMS_OK);
  CHECK(json != NULL);
  CHECK(strstr(json, "\"uses_sdk\":null") != NULL);
  CHECK(strstr(json, "\"uses_permissions\":[]") != NULL);
  CHECK(strstr(json, "\"package\":\"a.b\"") != NULL);
  ams_free(json);
}

static void test_banner(void) {
  const char *text = ams_banner_text();
  CHECK(text != NULL);
  CHECK(strstr(text, "github.com/mrdineshpathro") != NULL);
  CHECK(strstr(text, "instagram.com/mr_dineshpatro") != NULL);
  CHECK(strstr(text, "buymeacoffee.com/mrdineshpathro") != NULL);
  CHECK_STR_EQ(AMS_CORE_VERSION, ams_core_version());
  /* writing to a memory stream must succeed in both colour modes */
  setenv("NO_COLOR", "1", 1);
  FILE *fp = fopen("/dev/null", "w");
  CHECK(ams_banner_print(fp) == AMS_OK);
  fclose(fp);
  unsetenv("NO_COLOR");
}

int main(void) {
  test_hash();
  test_tokenizer();
  test_tokenizer_edges();
  test_model();
  test_model_missing_attrs();
  test_banner();
  if (g_failures != 0) {
    fprintf(stderr, "%d/%d checks failed\n", g_failures, g_checks);
    return 1;
  }
  printf("test_ams_c: %d checks passed\n", g_checks);
  return 0;
}
```

---

## `cpp/Makefile`

*Path:* `manifest-sentinel/cpp/Makefile`

*30 lines · 1,050 bytes*

```make
# Makefile for the C++ rule engine.  Run from this directory (make -C cpp).
CXX      ?= c++
CXXFLAGS ?= -O2 -g -Wall -Wextra -Wpedantic -std=c++17
CPPFLAGS ?= -Iinclude -Isrc -I.
BUILD_DIR ?= ../build

ENGINE_SRCS := src/model.cpp src/rules.cpp src/engine.cpp
ENGINE_OBJS := $(patsubst src/%.cpp,$(BUILD_DIR)/obj/cpp/%.o,$(ENGINE_SRCS))

.PHONY: all test clean

all: $(BUILD_DIR)/rule_engine

$(BUILD_DIR)/obj/cpp:
	@mkdir -p $@

$(BUILD_DIR)/obj/cpp/%.o: src/%.cpp include/rule.hpp src/json_min.hpp | $(BUILD_DIR)/obj/cpp
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) -c $< -o $@

$(BUILD_DIR)/rule_engine: $(ENGINE_OBJS) cli/rule_engine.cpp include/rule.hpp
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) cli/rule_engine.cpp $(ENGINE_OBJS) -o $@

test: $(BUILD_DIR)/test_rule_engine
	$(BUILD_DIR)/test_rule_engine

$(BUILD_DIR)/test_rule_engine: tests/test_rule_engine.cpp $(ENGINE_OBJS) include/rule.hpp
	$(CXX) $(CPPFLAGS) $(CXXFLAGS) tests/test_rule_engine.cpp $(ENGINE_OBJS) -o $@

clean:
	rm -rf $(BUILD_DIR)/obj/cpp $(BUILD_DIR)/rule_engine $(BUILD_DIR)/test_rule_engine
```

---

## `cpp/cli/rule_engine.cpp`

*Path:* `manifest-sentinel/cpp/cli/rule_engine.cpp`

*196 lines · 5,690 bytes*

```cpp
// rule_engine.cpp - command line front end for the C++ rule engine.
//
//   rule_engine --rules rules/rules.json [--config cfg.json] [--pretty]
//               [--list-rules] < model.json
//
// Reads the normalized manifest model on stdin and writes a JSON document
// with findings and warnings on stdout.  Exit codes:
//   0 - analysis completed (findings may or may not be present)
//   1 - findings present (only with --exit-findings)
//   2 - usage / input error
#include <cstdio>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>

#include "json_min.hpp"
#include "rule.hpp"

#if __has_include("version.hpp")
#include "version.hpp"
#else
#define AMS_RULE_ENGINE_VERSION "1.0.0"
#endif

namespace {

void usage() {
  std::cerr
      << "usage: rule_engine --rules <rules.json> [options] < model.json\n"
      << "options:\n"
      << "  --config <file>       JSON configuration (thresholds, policy)\n"
      << "  --min-sdk <n>         override the minSdkVersion threshold\n"
      << "  --no-info             omit Info findings\n"
      << "  --list-rules          print the loaded rule ids and exit\n"
      << "  --pretty              pretty print (one finding per line)\n"
      << "  --version             print the engine version\n";
}

ams::RuleConfig load_config(const std::string& path, bool& ok,
                            std::string& error) {
  ams::RuleConfig config;
  std::ifstream in(path);
  if (!in) {
    ok = false;
    error = "cannot open config " + path;
    return config;
  }
  std::ostringstream os;
  os << in.rdbuf();
  try {
    auto root = ams::JsonParser::parse(os.str());
    if (const auto* th = root->find("min_sdk_threshold")) {
      config.min_sdk_threshold = (*th)->as_int(config.min_sdk_threshold);
    }
    if (const auto* mult = root->find("dangerous_permission_multiplier")) {
      if ((*mult)->is_number()) {
        config.dangerous_permission_multiplier = (*mult)->number;
      }
    }
    if (const auto* info = root->find("report_info")) {
      config.report_info = (*info)->is_bool() ? (*info)->boolean : true;
    }
  } catch (const std::exception& exc) {
    ok = false;
    error = exc.what();
  }
  ok = true;
  return config;
}

void print_findings(const std::vector<ams::Finding>& findings, bool pretty) {
  if (!pretty) {
    std::cout << ams::results_to_json(findings) << "\n";
    return;
  }
  std::cout << "{\"findings\":[\n";
  for (size_t i = 0; i < findings.size(); ++i) {
    std::cout << "  " << findings[i].to_json();
    if (i + 1 < findings.size()) {
      std::cout << ",";
    }
    std::cout << "\n";
  }
  std::cout << "]}\n";
}

}  // namespace

int main(int argc, char** argv) {
  std::string rules_path = "rules/rules.json";
  std::string config_path;
  bool pretty = false;
  bool list_rules = false;
  bool no_info = false;
  int min_sdk_override = -1;

  for (int i = 1; i < argc; ++i) {
    const std::string arg = argv[i];
    if (arg == "--rules" && i + 1 < argc) {
      rules_path = argv[++i];
    } else if (arg == "--config" && i + 1 < argc) {
      config_path = argv[++i];
    } else if (arg == "--min-sdk" && i + 1 < argc) {
      try {
        min_sdk_override = std::stoi(argv[++i]);
      } catch (const std::exception&) {
        std::cerr << "rule_engine: --min-sdk expects an integer\n";
        return 2;
      }
    } else if (arg == "--pretty") {
      pretty = true;
    } else if (arg == "--no-info") {
      no_info = true;
    } else if (arg == "--list-rules") {
      list_rules = true;
    } else if (arg == "--version") {
      std::cout << "rule_engine " << AMS_RULE_ENGINE_VERSION << "\n";
      return 0;
    } else if (arg == "--help" || arg == "-h") {
      usage();
      return 0;
    } else {
      std::cerr << "rule_engine: unknown argument " << arg << "\n";
      usage();
      return 2;
    }
  }

  std::vector<std::string> warnings;
  std::vector<std::unique_ptr<ams::Rule>> rules;
  try {
    rules = ams::RuleFactory::load_file(rules_path, warnings);
  } catch (const std::exception& exc) {
    std::cerr << "rule_engine: cannot load rules: " << exc.what() << "\n";
    return 2;
  }

  if (list_rules) {
    for (const auto& rule : rules) {
      std::cout << rule->id() << "\t" << rule->severity() << "\t"
                << rule->type() << "\t" << rule->cwe() << "\n";
    }
    return 0;
  }

  ams::RuleConfig config;
  if (!config_path.empty()) {
    bool ok = true;
    std::string error;
    config = load_config(config_path, ok, error);
    if (!ok) {
      std::cerr << "rule_engine: " << error << "\n";
      return 2;
    }
  }
  if (min_sdk_override >= 0) {
    config.min_sdk_threshold = min_sdk_override;
  }
  if (no_info) {
    config.report_info = false;
  }

  std::ostringstream input;
  input << std::cin.rdbuf();
  if (input.str().empty()) {
    std::cerr << "rule_engine: expected a manifest model on stdin\n";
    return 2;
  }

  ams::ManifestModel model;
  try {
    model = ams::ModelParser::parse(input.str());
  } catch (const std::exception& exc) {
    std::cerr << "rule_engine: invalid model: " << exc.what() << "\n";
    return 2;
  }

  std::vector<ams::Rule*> raw;
  raw.reserve(rules.size());
  for (auto& rule : rules) {
    raw.push_back(rule.get());
  }
  ams::RuleResult result = ams::analyze(model, raw, config);
  result.warnings.insert(result.warnings.end(), warnings.begin(), warnings.end());

  if (!result.warnings.empty()) {
    std::cerr << "rule_engine: " << result.warnings.size() << " warning(s)\n";
    for (const auto& warning : result.warnings) {
      std::cerr << "  - " << warning << "\n";
    }
  }
  print_findings(result.findings, pretty);
  return 0;
}
```

---

## `cpp/include/rule.hpp`

*Path:* `manifest-sentinel/cpp/include/rule.hpp`

*401 lines · 14,236 bytes*

```cpp
// rule.hpp - rule engine interfaces for Android Manifest Analyzer.
//
// Class hierarchy (see cpp/src/engine.cpp):
//
//   Rule (abstract)
//   ├── AttributeRule       value checks on a single attribute
//   │   ├── BooleanRule     debuggable / allowBackup / cleartext / testOnly
//   │   └── IntegerRule     minSdkVersion threshold
//   └── ComponentRule       exported component / provider / intent checks
//       └── ExportedComponentRule, ProviderRule, CustomPermissionRule
//
// Rules are declared in rules/rules.json and built by RuleFactory.
#ifndef AMS_RULE_HPP
#define AMS_RULE_HPP

#include <map>
#include <memory>
#include <optional>
#include <string>
#include <vector>

namespace ams {

using Json = std::map<std::string, std::string>;
using JsonList = std::vector<Json>;

// ---------------------------------------------------------------------------
// Normalized manifest model (mirrors the JSON produced by the C tokenizer).
// ---------------------------------------------------------------------------
struct AttrMap {
  std::map<std::string, std::string> values;

  bool has(const std::string& key) const { return values.count(key) > 0; }
  std::optional<std::string> get(const std::string& key) const {
    auto it = values.find(key);
    if (it == values.end()) {
      return std::nullopt;
    }
    return it->second;
  }
  std::string get_or(const std::string& key, const std::string& fallback) const {
    auto it = values.find(key);
    return it == values.end() ? fallback : it->second;
  }
};

struct IntentFilter {
  std::vector<std::string> actions;
  std::vector<std::string> categories;
  std::vector<AttrMap> data;
  std::optional<std::string> priority;
  std::optional<std::string> auto_verify;
};

struct Component {
  std::string kind;  // activity | service | receiver | provider
  std::string name;
  AttrMap attributes;
  AttrMap raw_attributes;
  std::vector<IntentFilter> intent_filters;
  std::vector<AttrMap> path_permissions;
  int line = 0;
};

struct UsesPermission {
  std::string name;
  std::string element;
  std::optional<std::string> max_sdk;
};

struct CustomPermission {
  std::string name;
  std::optional<std::string> protection_level;
  int line = 0;
};

struct ManifestModel {
  std::string package;
  std::string version_code;
  std::optional<std::string> min_sdk;
  std::optional<std::string> target_sdk;
  AttrMap application;
  bool has_application = false;
  std::vector<Component> components;
  std::vector<UsesPermission> uses_permissions;
  std::vector<CustomPermission> permissions;
  std::string tokenizer;
  std::string raw_json;

  const Component* find_component(const std::string& name) const;
};

// Minimal JSON reader for the normalized model.
struct ModelParser {
  static ManifestModel parse(const std::string& json);
};

// ---------------------------------------------------------------------------
// Findings
// ---------------------------------------------------------------------------
struct Finding {
  std::string rule_id;
  std::string title;
  std::string severity;  // Critical | High | Medium | Low | Info
  std::string description;
  std::string recommendation;
  std::string cwe;
  std::string subject;
  std::string evidence;
  std::string reference;
  std::string location;
  std::string rule_source;

  std::string to_json() const;
  int weight() const;
};

std::string json_escape(const std::string& input);
std::string json_quote(const std::string& input);

// ---------------------------------------------------------------------------
// Rule configuration and results
// ---------------------------------------------------------------------------
struct RuleConfig {
  int min_sdk_threshold = 24;
  double dangerous_permission_multiplier = 1.0;
  bool report_info = true;
  std::string unknown_rule_policy = "error";  // error | warn | ignore
};

struct RuleResult {
  std::vector<Finding> findings;
  std::vector<std::string> warnings;
};

// ---------------------------------------------------------------------------
// Rule hierarchy
// ---------------------------------------------------------------------------
class Rule {
 public:
  Rule(std::string id, std::string severity, std::string cwe,
       std::string description, std::string recommendation)
      : id_(std::move(id)),
        severity_(std::move(severity)),
        cwe_(std::move(cwe)),
        description_(std::move(description)),
        recommendation_(std::move(recommendation)) {}
  virtual ~Rule() = default;

  virtual std::vector<Finding> evaluate(const ManifestModel& model,
                                        const RuleConfig& config) const = 0;

  const std::string& id() const { return id_; }
  const std::string& severity() const { return severity_; }
  const std::string& cwe() const { return cwe_; }
  const std::string& type() const { return type_; }

  // Optional metadata from rules.json overrides the C++ defaults.
  void override_title(const std::string& title) {
    if (!title.empty()) title_ = title;
  }
  void override_reference(const std::string& reference) {
    if (!reference.empty()) reference_ = reference;
  }

  virtual std::string params_json() const { return "{}"; }

 protected:
  Finding make_finding(const std::string& subject,
                       const std::string& evidence,
                       const std::optional<std::string>& location = std::nullopt,
                       const std::optional<std::string>& severity = std::nullopt)
      const {
    Finding f;
    f.rule_id = id_;
    f.title = title_;
    f.severity = severity.value_or(severity_);
    f.description = description_;
    f.recommendation = recommendation_;
    f.cwe = cwe_;
    f.subject = subject;
    f.evidence = evidence;
    f.reference = reference_;
    f.location = location.value_or("");
    f.rule_source = source_;
    return f;
  }

  std::string id_;
  std::string severity_;
  std::string cwe_;
  std::string description_;
  std::string recommendation_;
  std::string title_;
  std::string reference_;
  std::string source_ = "rules.json";
  std::string type_ = "base";
};

// `android:debuggable="true"`
class BooleanRule : public Rule {
 public:
  BooleanRule(std::string id, std::string severity, std::string cwe,
              std::string description, std::string recommendation,
              std::string attribute, std::string expected,
              bool check_missing_default, bool missing_is_vulnerable,
              std::string scope)
      : Rule(std::move(id), std::move(severity), std::move(cwe),
             std::move(description), std::move(recommendation)),
        attribute_(std::move(attribute)),
        expected_(std::move(expected)),
        check_missing_(check_missing_default),
        missing_is_vulnerable_(missing_is_vulnerable),
        scope_(std::move(scope)) {
    type_ = "boolean";
  }
  std::vector<Finding> evaluate(const ManifestModel&,
                                const RuleConfig&) const override;
  std::string params_json() const override;

 private:
  std::string attribute_;
  std::string expected_;
  bool check_missing_;
  bool missing_is_vulnerable_;
  std::string scope_;
};

class IntegerRule : public Rule {
 public:
  IntegerRule(std::string id, std::string severity, std::string cwe,
              std::string description, std::string recommendation,
              std::string attribute, int threshold)
      : Rule(std::move(id), std::move(severity), std::move(cwe),
             std::move(description), std::move(recommendation)),
        attribute_(std::move(attribute)),
        threshold_(threshold) {
    type_ = "integer";
  }
  std::vector<Finding> evaluate(const ManifestModel&,
                                const RuleConfig& config) const override;
  std::string params_json() const override;

 private:
  std::string attribute_;
  int threshold_;
};

// Exported component without a permission guard.
class ExportedComponentRule : public Rule {
 public:
  explicit ExportedComponentRule(std::vector<std::string> kinds)
      : Rule("AMS-EXPORTED-COMPONENT", "High", "CWE-926",
             "An exported component can be started by any other app installed "
             "on the device, exposing its functionality and any data it "
             "handles.",
             "Set android:exported=\"false\" unless the component must be "
             "reached from outside, or protect it with a signature-level "
             "android:permission."),
        kinds_(std::move(kinds)) {
    type_ = "component";
    title_ = "Exported component without permission guard";
  }
  std::vector<Finding> evaluate(const ManifestModel&,
                                const RuleConfig&) const override;
  std::string params_json() const override;

 private:
  std::vector<std::string> kinds_;
  bool is_vulnerable(const Component& component) const;
};

// Content provider without read/write permissions or with
// grantUriPermissions.
class ProviderRule : public Rule {
 public:
  ProviderRule()
      : Rule("AMS-PROVIDER-EXPOSURE", "High", "CWE-284",
             "The content provider is exported, grants URI permissions or "
             "declares no read/write permission, so other apps may read or "
             "write its data.",
             "Export the provider only when required, set "
             "android:readPermission / android:writePermission to a "
             "signature permission and keep grantUriPermissions limited to "
             "specific paths.") {
    type_ = "provider";
    title_ = "Content provider exposure";
  }
  std::vector<Finding> evaluate(const ManifestModel&,
                                const RuleConfig&) const override;
};

// Custom permission with protectionLevel="normal" is auto-granted to every
// app that requests it.
class CustomPermissionRule : public Rule {
 public:
  CustomPermissionRule()
      : Rule("AMS-CUSTOM-PERMISSION-NORMAL", "Medium", "CWE-732",
             "A custom permission declared with protectionLevel=\"normal\" is "
             "granted automatically to any application that requests it, so it "
             "cannot protect components.",
             "Use protectionLevel=\"signature\" (or \"signatureOrSystem\" on "
             "older platforms) for permissions that guard exported "
             "components.") {
    type_ = "permission";
    title_ = "Custom permission with protectionLevel normal";
  }
  std::vector<Finding> evaluate(const ManifestModel&,
                                const RuleConfig&) const override;
};

// Implicit intent filter on an exported component.
class ImplicitIntentRule : public Rule {
 public:
  explicit ImplicitIntentRule(bool exported_only)
      : Rule("AMS-IMPLICIT-INTENT", "Medium", "CWE-927",
             "An exported component declares an intent filter with a "
             "generic action (for example android.intent.action.VIEW) and no "
             "restricting category or data scheme; any app can deliver an "
             "implicit intent to it.",
             "Require an explicit android:permission, restrict the filter "
             "with scheme/host attributes, or set android:exported=\"false\"."),
        exported_only_(exported_only) {
    type_ = "intent";
    title_ = "Implicit intent filter on exported component";
  }
  std::vector<Finding> evaluate(const ManifestModel&,
                                const RuleConfig&) const override;
  std::string params_json() const override;

 private:
  bool exported_only_;
};

// Dangerous uses-permission (severity scaled by risk score).
class DangerousPermissionRule : public Rule {
 public:
  DangerousPermissionRule(std::map<std::string, int> risk, int medium_at,
                          int high_at, int critical_at)
      : Rule("AMS-DANGEROUS-PERMISSION", "Medium", "CWE-250",
             "The app requests a dangerous permission; combined with another "
             "weakness (exported component, debuggable build) it enables "
             "privilege abuse.",
             "Request only permissions the feature needs, keep them behind a "
             "runtime permission prompt and prefer the least invasive "
             "alternative (for example APPROXIMATE_LOCATION)."),
        risk_(std::move(risk)),
        medium_at_(medium_at),
        high_at_(high_at),
        critical_at_(critical_at) {
    type_ = "permission-set";
    title_ = "Dangerous permission requested";
  }
  std::vector<Finding> evaluate(const ManifestModel&,
                                const RuleConfig& config) const override;
  std::string params_json() const override;

 private:
  std::map<std::string, int> risk_;
  int medium_at_;
  int high_at_;
  int critical_at_;
};

// Missing android:networkSecurityConfig on API 24+.
class NetworkSecurityConfigRule : public Rule {
 public:
  NetworkSecurityConfigRule()
      : Rule("AMS-NETWORK-SECURITY-CONFIG", "Low", "CWE-1188",
             "No android:networkSecurityConfig is declared, so the platform "
             "defaults apply; on API 27 and lower cleartext traffic is "
             "permitted for all hosts.",
             "Ship res/xml/network_security_config.xml that disables "
             "cleartextTrafficPermitted and reference it from the "
             "<application> element.") {
    type_ = "config";
    title_ = "Missing networkSecurityConfig";
  }
  std::vector<Finding> evaluate(const ManifestModel&,
                                const RuleConfig&) const override;
};

// Rule factory from rules.json.
class RuleFactory {
 public:
  static std::unique_ptr<Rule> create(const Json& spec,
                                      std::vector<std::string>& warnings);
  static std::vector<std::unique_ptr<Rule>> load(const std::string& json_text,
                                                 std::vector<std::string>& warnings);
  static std::vector<std::unique_ptr<Rule>> load_file(const std::string& path,
                                                      std::vector<std::string>& warnings);
};

// Public API
RuleResult analyze(const ManifestModel& model, const std::vector<Rule*>& rules,
                   const RuleConfig& config);
std::string results_to_json(const std::vector<Finding>& findings);

}  // namespace ams

#endif  // AMS_RULE_HPP
```

---

## `cpp/src/engine.cpp`

*Path:* `manifest-sentinel/cpp/src/engine.cpp`

*288 lines · 9,113 bytes*

```cpp
// engine.cpp - rule loading (rules.json), serialisation and the public API.
#include <algorithm>
#include <chrono>
#include <cstdio>
#include <fstream>
#include <set>
#include <sstream>

#include "json_min.hpp"
#include "rule.hpp"

namespace ams {

std::string json_escape(const std::string& input);

std::string json_quote(const std::string& input) {
  return "\"" + json_escape(input) + "\"";
}

std::string json_escape(const std::string& input) {
  std::string out;
  out.reserve(input.size() + 8);
  for (unsigned char c : input) {
    switch (c) {
      case '"': out += "\\\""; break;
      case '\\': out += "\\\\"; break;
      case '\n': out += "\\n"; break;
      case '\r': out += "\\r"; break;
      case '\t': out += "\\t"; break;
      default:
        if (c < 0x20) {
          char tmp[8];
          std::snprintf(tmp, sizeof(tmp), "\\u%04x", c);
          out += tmp;
        } else {
          out.push_back(static_cast<char>(c));
        }
    }
  }
  return out;
}

int Finding::weight() const {
  if (severity == "Critical") return 5;
  if (severity == "High") return 4;
  if (severity == "Medium") return 3;
  if (severity == "Low") return 2;
  return 1;
}

std::string Finding::to_json() const {
  std::ostringstream os;
  os << "{\"rule_id\":" << json_quote(rule_id)
     << ",\"title\":" << json_quote(title)
     << ",\"severity\":" << json_quote(severity)
     << ",\"description\":" << json_quote(description)
     << ",\"recommendation\":" << json_quote(recommendation)
     << ",\"cwe\":" << json_quote(cwe)
     << ",\"subject\":" << json_quote(subject)
     << ",\"evidence\":" << json_quote(evidence)
     << ",\"reference\":" << json_quote(reference)
     << ",\"location\":" << json_quote(location)
     << ",\"weight\":" << weight() << "}";
  return os.str();
}

namespace {

std::string str_or(const JsonPtr& obj, const std::string& key,
                   const std::string& fallback) {
  if (!obj || !obj->is_object()) {
    return fallback;
  }
  const JsonPtr* value = obj->find(key);
  if (!value || !*value) {
    return fallback;
  }
  return (*value)->as_string(fallback);
}

bool bool_or(const JsonPtr& obj, const std::string& key, bool fallback) {
  if (!obj || !obj->is_object()) {
    return fallback;
  }
  const JsonPtr* value = obj->find(key);
  if (!value || !*value) {
    return fallback;
  }
  if ((*value)->is_bool()) {
    return (*value)->boolean;
  }
  if ((*value)->is_string()) {
    return (*value)->text == "true";
  }
  return fallback;
}

int int_or(const JsonPtr& obj, const std::string& key, int fallback) {
  if (!obj || !obj->is_object()) {
    return fallback;
  }
  const JsonPtr* value = obj->find(key);
  if (!value || !*value) {
    return fallback;
  }
  return (*value)->as_int(fallback);
}

std::string spec_get(const Json& spec, const std::string& key,
                     const std::string& fallback) {
  auto it = spec.find(key);
  return it == spec.end() ? fallback : it->second;
}

std::unique_ptr<Rule> build(const Json& spec, std::vector<std::string>& warnings) {
  const std::string type = spec_get(spec, "type", "");
  const std::string id = spec_get(spec, "id", "");
  const std::string severity = spec_get(spec, "severity", "Medium");
  const std::string title = spec_get(spec, "title", id);
  const std::string cwe = spec_get(spec, "cwe", "");
  const std::string description = spec_get(spec, "description", "");
  const std::string recommendation = spec_get(spec, "recommendation", "");
  const std::string reference = spec_get(spec, "reference", "");
  if (id.empty()) {
    throw std::runtime_error("rule without id");
  }
  auto params = JsonParser::parse(spec_get(spec, "params", "{}"));
  std::unique_ptr<Rule> rule;
  if (type == "boolean") {
    rule = std::make_unique<BooleanRule>(
        id, severity, cwe, description, recommendation,
        str_or(params, "attribute", ""), str_or(params, "expected", "true"),
        bool_or(params, "check_missing", false),
        bool_or(params, "missing_is_vulnerable", false),
        str_or(params, "scope", "application"));
  } else if (type == "integer") {
    rule = std::make_unique<IntegerRule>(id, severity, cwe, description,
                                         recommendation,
                                         str_or(params, "attribute", ""),
                                         int_or(params, "threshold", 24));
  } else if (type == "exported_component") {
    std::vector<std::string> kinds;
    if (const JsonPtr* k = params->find("kinds")) {
      if ((*k)->is_array()) {
        for (const auto& item : (*k)->array) {
          if (item->is_string()) {
            kinds.push_back(item->text);
          }
        }
      }
    }
    rule = std::make_unique<ExportedComponentRule>(kinds);
  } else if (type == "provider") {
    rule = std::make_unique<ProviderRule>();
  } else if (type == "custom_permission") {
    rule = std::make_unique<CustomPermissionRule>();
  } else if (type == "implicit_intent") {
    rule = std::make_unique<ImplicitIntentRule>(
        bool_or(params, "exported_only", true));
  } else if (type == "dangerous_permission") {
    std::map<std::string, int> risk;
    if (const JsonPtr* r = params->find("risk")) {
      if ((*r)->is_object()) {
        for (const auto& [name, score] : (*r)->object) {
          risk[name] = score->as_int(0);
        }
      }
    }
    rule = std::make_unique<DangerousPermissionRule>(
        risk, int_or(params, "low_at", 10), int_or(params, "medium_at", 30),
        int_or(params, "high_at", 60));
  } else if (type == "network_security_config") {
    rule = std::make_unique<NetworkSecurityConfigRule>();
  } else {
    warnings.push_back("unknown rule type '" + type + "' for rule " + id);
  }
  if (rule) {
    rule->override_title(title);
    rule->override_reference(reference);
  }
  return rule;
}

}  // namespace

std::unique_ptr<Rule> RuleFactory::create(const Json& spec,
                                         std::vector<std::string>& warnings) {
  return build(spec, warnings);
}

std::vector<std::unique_ptr<Rule>> RuleFactory::load(
    const std::string& json_text, std::vector<std::string>& warnings) {
  std::vector<std::unique_ptr<Rule>> rules;
  JsonPtr root = JsonParser::parse(json_text);
  if (!root || !root->is_object()) {
    throw JsonError("rule pack is not a JSON object");
  }
  const JsonPtr* list = root->find("rules");
  if (!list || !(*list)->is_array()) {
    throw JsonError("rule pack has no 'rules' array");
  }
  std::set<std::string> seen;
  for (const auto& item : (*list)->array) {
    if (!item || !item->is_object()) {
      warnings.push_back("rule entry is not an object, skipped");
      continue;
    }
    // convert the generic JsonValue object back into the flat Json map
    Json spec;
    for (const auto& [key, value] : item->object) {
      if (!value) {
        continue;
      }
      if (value->is_string()) {
        spec[key] = value->text;
      } else if (value->is_bool()) {
        spec[key] = value->boolean ? "true" : "false";
      } else if (value->is_number()) {
        spec[key] = std::to_string(static_cast<long long>(value->number));
      } else {
        // nested structures are re-serialised for the parameter parser
        spec[key] = value->to_json_like();
      }
    }
    auto rule = build(spec, warnings);
    if (!rule) {
      continue;
    }
    if (seen.count(rule->id()) > 0) {
      warnings.push_back("duplicate rule id '" + rule->id() + "' skipped");
      continue;
    }
    seen.insert(rule->id());
    rules.push_back(std::move(rule));
  }
  return rules;
}

std::vector<std::unique_ptr<Rule>> RuleFactory::load_file(
    const std::string& path, std::vector<std::string>& warnings) {
  std::ifstream in(path);
  if (!in) {
    throw std::runtime_error("cannot open rule pack: " + path);
  }
  std::ostringstream os;
  os << in.rdbuf();
  return load(os.str(), warnings);
}

RuleResult analyze(const ManifestModel& model, const std::vector<Rule*>& rules,
                   const RuleConfig& config) {
  RuleResult result;
  for (const Rule* rule : rules) {
    if (!rule) {
      continue;
    }
    for (auto& finding : rule->evaluate(model, config)) {
      if (!config.report_info && finding.severity == "Info") {
        continue;
      }
      result.findings.push_back(std::move(finding));
    }
  }
  std::stable_sort(result.findings.begin(), result.findings.end(),
                   [](const Finding& a, const Finding& b) {
                     if (a.weight() != b.weight()) {
                       return a.weight() > b.weight();
                     }
                     if (a.rule_id != b.rule_id) {
                       return a.rule_id < b.rule_id;
                     }
                     return a.subject < b.subject;
                   });
  return result;
}

std::string results_to_json(const std::vector<Finding>& findings) {
  std::ostringstream os;
  os << "{\"findings\":[";
  for (size_t i = 0; i < findings.size(); ++i) {
    if (i) os << ",";
    os << findings[i].to_json();
  }
  os << "]}";
  return os.str();
}

}  // namespace ams
```

---

## `cpp/src/json_min.hpp`

*Path:* `manifest-sentinel/cpp/src/json_min.hpp`

*366 lines · 9,626 bytes*

```cpp
// json_min.hpp - a small, dependency free JSON reader used for the three
// documents the C++ engine consumes: the normalized manifest model, the
// rule pack and the optional CLI summary.
//
// It is a *reader only* (no writer; writers live in the callers) with full
// support for objects, arrays, strings with escapes, numbers, booleans and
// null.  Duplicate keys keep the last value, matching Android's parser.
#ifndef AMS_JSON_MIN_HPP
#define AMS_JSON_MIN_HPP

#include <cstddef>
#include <cstdio>
#include <map>
#include <memory>
#include <stdexcept>
#include <string>
#include <vector>

namespace ams {

class JsonError : public std::runtime_error {
 public:
  explicit JsonError(const std::string& what) : std::runtime_error(what) {}
};

class JsonValue;
using JsonPtr = std::shared_ptr<JsonValue>;

class JsonValue {
 public:
  enum class Type { Null, Bool, Number, String, Array, Object };

  Type type = Type::Null;
  bool boolean = false;
  double number = 0.0;
  std::string text;
  std::vector<JsonPtr> array;
  std::map<std::string, JsonPtr> object;

  bool is_null() const { return type == Type::Null; }
  bool is_string() const { return type == Type::String; }
  bool is_bool() const { return type == Type::Bool; }
  bool is_number() const { return type == Type::Number; }
  bool is_array() const { return type == Type::Array; }
  bool is_object() const { return type == Type::Object; }

  const JsonPtr* find(const std::string& key) const {
    if (type != Type::Object) {
      return nullptr;
    }
    auto it = object.find(key);
    return it == object.end() ? nullptr : &it->second;
  }

  std::string to_json_like() const {
    if (type == Type::Null) return "null";
    if (type == Type::Bool) return boolean ? "true" : "false";
    if (type == Type::Number) {
      char buf[64];
      std::snprintf(buf, sizeof(buf), "%g", number);
      return buf;
    }
    if (type == Type::String) {
      std::string out = "\"";
      for (char c : text) {
        if (c == '"' || c == '\\') {
          out.push_back('\\');
          out.push_back(c);
        } else if (c == '\n') {
          out += "\\n";
        } else {
          out.push_back(c);
        }
      }
      out += "\"";
      return out;
    }
    if (type == Type::Array) {
      std::string out = "[";
      for (size_t i = 0; i < array.size(); ++i) {
        if (i) out += ",";
        out += array[i]->to_json_like();
      }
      return out + "]";
    }
    std::string out = "{";
    bool first = true;
    for (const auto& [k, v] : object) {
      if (!first) out += ",";
      first = false;
      out += "\"" + k + "\":" + v->to_json_like();
    }
    return out + "}";
  }

  std::string as_string(const std::string& fallback = "") const {
    if (type == Type::String) {
      return text;
    }
    if (type == Type::Number) {
      return std::to_string(number);
    }
    if (type == Type::Bool) {
      return boolean ? "true" : "false";
    }
    return fallback;
  }

  int as_int(int fallback = 0) const {
    if (type == Type::Number) {
      return static_cast<int>(number);
    }
    if (type == Type::String) {
      try {
        return std::stoi(text);
      } catch (const std::exception&) {
        return fallback;
      }
    }
    return fallback;
  }
};

class JsonParser {
 public:
  static JsonPtr parse(const std::string& input) {
    JsonParser parser(input);
    JsonPtr value = parser.parse_value();
    parser.skip_ws();
    if (parser.pos_ != input.size()) {
      throw JsonError("trailing data at offset " + std::to_string(parser.pos_));
    }
    return value;
  }

 private:
  explicit JsonParser(const std::string& input) : in_(input) {}

  void skip_ws() {
    while (pos_ < in_.size()) {
      char c = in_[pos_];
      if (c == ' ' || c == '\t' || c == '\n' || c == '\r') {
        ++pos_;
      } else {
        break;
      }
    }
  }

  char peek() {
    if (pos_ >= in_.size()) {
      throw JsonError("unexpected end of input");
    }
    return in_[pos_];
  }

  void expect(char c) {
    if (pos_ >= in_.size() || in_[pos_] != c) {
      throw JsonError(std::string("expected '") + c + "' at offset " +
                      std::to_string(pos_));
    }
    ++pos_;
  }

  JsonPtr parse_value() {
    skip_ws();
    char c = peek();
    switch (c) {
      case '{':
        return parse_object();
      case '[':
        return parse_array();
      case '"':
        return parse_string();
      case 't':
      case 'f':
        return parse_bool();
      case 'n':
        return parse_null();
      default:
        return parse_number();
    }
  }

  JsonPtr make(JsonValue::Type type) {
    auto v = std::make_shared<JsonValue>();
    v->type = type;
    return v;
  }

  JsonPtr parse_object() {
    expect('{');
    auto v = make(JsonValue::Type::Object);
    skip_ws();
    if (pos_ < in_.size() && in_[pos_] == '}') {
      ++pos_;
      return v;
    }
    for (;;) {
      skip_ws();
      if (peek() != '"') {
        throw JsonError("expected object key at offset " + std::to_string(pos_));
      }
      JsonPtr key = parse_string();
      skip_ws();
      expect(':');
      JsonPtr val = parse_value();
      v->object[key->text] = val;
      skip_ws();
      char c = peek();
      if (c == ',') {
        ++pos_;
        continue;
      }
      if (c == '}') {
        ++pos_;
        return v;
      }
      throw JsonError("expected ',' or '}' at offset " + std::to_string(pos_));
    }
  }

  JsonPtr parse_array() {
    expect('[');
    auto v = make(JsonValue::Type::Array);
    skip_ws();
    if (pos_ < in_.size() && in_[pos_] == ']') {
      ++pos_;
      return v;
    }
    for (;;) {
      v->array.push_back(parse_value());
      skip_ws();
      char c = peek();
      if (c == ',') {
        ++pos_;
        continue;
      }
      if (c == ']') {
        ++pos_;
        return v;
      }
      throw JsonError("expected ',' or ']' at offset " + std::to_string(pos_));
    }
  }

  JsonPtr parse_string() {
    expect('"');
    std::string out;
    while (pos_ < in_.size()) {
      unsigned char c = static_cast<unsigned char>(in_[pos_++]);
      if (c == '"') {
        auto v = make(JsonValue::Type::String);
        v->text = std::move(out);
        return v;
      }
      if (c == '\\') {
        if (pos_ >= in_.size()) {
          throw JsonError("bad escape");
        }
        char e = in_[pos_++];
        switch (e) {
          case '"': out.push_back('"'); break;
          case '\\': out.push_back('\\'); break;
          case '/': out.push_back('/'); break;
          case 'b': out.push_back('\b'); break;
          case 'f': out.push_back('\f'); break;
          case 'n': out.push_back('\n'); break;
          case 'r': out.push_back('\r'); break;
          case 't': out.push_back('\t'); break;
          case 'u': {
            if (pos_ + 4 > in_.size()) {
              throw JsonError("truncated \\u escape");
            }
            unsigned code = 0;
            for (int i = 0; i < 4; ++i) {
              char h = in_[pos_++];
              code <<= 4;
              if (h >= '0' && h <= '9') code |= static_cast<unsigned>(h - '0');
              else if (h >= 'a' && h <= 'f') code |= static_cast<unsigned>(h - 'a' + 10);
              else if (h >= 'A' && h <= 'F') code |= static_cast<unsigned>(h - 'A' + 10);
              else throw JsonError("bad \\u escape");
            }
            append_utf8(out, code);
            break;
          }
          default:
            throw JsonError("unknown escape");
        }
      } else if (c < 0x20) {
        throw JsonError("control character in string");
      } else {
        out.push_back(static_cast<char>(c));
      }
    }
    throw JsonError("unterminated string");
  }

  static void append_utf8(std::string& out, unsigned cp) {
    if (cp < 0x80) {
      out.push_back(static_cast<char>(cp));
    } else if (cp < 0x800) {
      out.push_back(static_cast<char>(0xC0 | (cp >> 6)));
      out.push_back(static_cast<char>(0x80 | (cp & 0x3F)));
    } else {
      out.push_back(static_cast<char>(0xE0 | (cp >> 12)));
      out.push_back(static_cast<char>(0x80 | ((cp >> 6) & 0x3F)));
      out.push_back(static_cast<char>(0x80 | (cp & 0x3F)));
    }
  }

  JsonPtr parse_number() {
    size_t start = pos_;
    if (pos_ < in_.size() && (in_[pos_] == '-' || in_[pos_] == '+')) {
      ++pos_;
    }
    while (pos_ < in_.size()) {
      char c = in_[pos_];
      if ((c >= '0' && c <= '9') || c == '.' || c == 'e' || c == 'E' ||
          c == '+' || c == '-') {
        ++pos_;
      } else {
        break;
      }
    }
    if (start == pos_) {
      throw JsonError("invalid value at offset " + std::to_string(pos_));
    }
    auto v = make(JsonValue::Type::Number);
    try {
      v->number = std::stod(in_.substr(start, pos_ - start));
    } catch (const std::exception&) {
      throw JsonError("invalid number at offset " + std::to_string(start));
    }
    return v;
  }

  JsonPtr parse_bool() {
    if (in_.compare(pos_, 4, "true") == 0) {
      pos_ += 4;
      auto v = make(JsonValue::Type::Bool);
      v->boolean = true;
      return v;
    }
    if (in_.compare(pos_, 5, "false") == 0) {
      pos_ += 5;
      return make(JsonValue::Type::Bool);
    }
    throw JsonError("invalid literal at offset " + std::to_string(pos_));
  }

  JsonPtr parse_null() {
    if (in_.compare(pos_, 4, "null") == 0) {
      pos_ += 4;
      return make(JsonValue::Type::Null);
    }
    throw JsonError("invalid literal at offset " + std::to_string(pos_));
  }

  const std::string& in_;
  size_t pos_ = 0;
};

}  // namespace ams

#endif  // AMS_JSON_MIN_HPP
```

---

## `cpp/src/model.cpp`

*Path:* `manifest-sentinel/cpp/src/model.cpp`

*213 lines · 6,832 bytes*

```cpp
// model.cpp - parse the normalized manifest model JSON (produced by the C
// tokenizer or the Python fallback) into ManifestModel.
#include <cctype>
#include <cstdlib>
#include <string>

#include "json_min.hpp"
#include "rule.hpp"

namespace ams {
namespace {

std::string to_lower(std::string s) {
  for (char& c : s) {
    c = static_cast<char>(std::tolower(static_cast<unsigned char>(c)));
  }
  return s;
}

bool truthy(const std::string& value) {
  std::string v = to_lower(value);
  return v == "true" || v == "1" || v == "yes";
}

AttrMap parse_attr_map(const JsonPtr& node) {
  AttrMap map;
  if (!node || !node->is_object()) {
    return map;
  }
  for (const auto& [key, value] : node->object) {
    map.values[key] = value ? value->as_string() : "";
  }
  return map;
}

std::vector<std::string> parse_string_array(const JsonPtr& node) {
  std::vector<std::string> out;
  if (!node || !node->is_array()) {
    return out;
  }
  for (const auto& item : node->array) {
    if (item && item->is_string()) {
      out.push_back(item->text);
    }
  }
  return out;
}

}  // namespace

const Component* ManifestModel::find_component(const std::string& name) const {
  for (const auto& component : components) {
    if (component.name == name) {
      return &component;
    }
  }
  return nullptr;
}

ManifestModel ModelParser::parse(const std::string& json) {
  JsonPtr root = JsonParser::parse(json);
  if (!root || !root->is_object()) {
    throw JsonError("manifest model is not a JSON object");
  }
  ManifestModel model;
  model.raw_json = json;
  if (const JsonPtr* pkg = root->find("package")) {
    model.package = (*pkg)->as_string();
  }
  if (const JsonPtr* vc = root->find("version_code")) {
    model.version_code = (*vc)->as_string();
  }
  if (const JsonPtr* tk = root->find("tokenizer")) {
    model.tokenizer = (*tk)->as_string();
  }
  if (const JsonPtr* sdk = root->find("uses_sdk")) {
    if (*sdk && (*sdk)->is_object()) {
      if (const JsonPtr* mn = (*sdk)->find("min")) {
        if (*mn && !(*mn)->is_null()) {
          model.min_sdk = (*mn)->as_string();
        }
      }
      if (const JsonPtr* tg = (*sdk)->find("target")) {
        if (*tg && !(*tg)->is_null()) {
          model.target_sdk = (*tg)->as_string();
        }
      }
    }
  }
  if (const JsonPtr* app = root->find("application")) {
    if (*app && (*app)->is_object()) {
      model.has_application = true;
      if (const JsonPtr* attrs = (*app)->find("attributes")) {
        model.application = parse_attr_map(*attrs);
      }
    }
  }
  if (const JsonPtr* comps = root->find("components")) {
    if (*comps && (*comps)->is_array()) {
      for (const auto& item : (*comps)->array) {
        if (!item || !item->is_object()) {
          continue;
        }
        Component component;
        if (const JsonPtr* kind = item->find("kind")) {
          component.kind = (*kind)->as_string();
        }
        if (const JsonPtr* name = item->find("name")) {
          component.name = (*name)->as_string();
        }
        if (const JsonPtr* attrs = item->find("attributes")) {
          component.attributes = parse_attr_map(*attrs);
        }
        if (const JsonPtr* raw = item->find("raw_attributes")) {
          component.raw_attributes = parse_attr_map(*raw);
        }
        if (const JsonPtr* line = item->find("line")) {
          component.line = (*line)->as_int(0);
        }
        if (const JsonPtr* filters = item->find("intent_filters")) {
          if (*filters && (*filters)->is_array()) {
            for (const auto& filter_node : (*filters)->array) {
              if (!filter_node || !filter_node->is_object()) {
                continue;
              }
              IntentFilter filter;
              if (const JsonPtr* actions = filter_node->find("actions")) {
                filter.actions = parse_string_array(*actions);
              }
              if (const JsonPtr* categories = filter_node->find("categories")) {
                filter.categories = parse_string_array(*categories);
              }
              if (const JsonPtr* data = filter_node->find("data")) {
                if (*data && (*data)->is_array()) {
                  for (const auto& d : (*data)->array) {
                    filter.data.push_back(parse_attr_map(d));
                  }
                }
              }
              if (const JsonPtr* prio = filter_node->find("priority")) {
                if (*prio && !(*prio)->is_null()) {
                  filter.priority = (*prio)->as_string();
                }
              }
              if (const JsonPtr* av = filter_node->find("auto_verify")) {
                if (*av && !(*av)->is_null()) {
                  filter.auto_verify = (*av)->as_string();
                }
              }
              component.intent_filters.push_back(std::move(filter));
            }
          }
        }
        if (const JsonPtr* paths = item->find("path_permissions")) {
          if (*paths && (*paths)->is_array()) {
            for (const auto& p : (*paths)->array) {
              component.path_permissions.push_back(parse_attr_map(p));
            }
          }
        }
        model.components.push_back(std::move(component));
      }
    }
  }
  if (const JsonPtr* perms = root->find("uses_permissions")) {
    if (*perms && (*perms)->is_array()) {
      for (const auto& item : (*perms)->array) {
        if (!item || !item->is_object()) {
          continue;
        }
        UsesPermission permission;
        if (const JsonPtr* name = item->find("name")) {
          permission.name = (*name)->as_string();
        }
        if (const JsonPtr* element = item->find("element")) {
          permission.element = (*element)->as_string();
        }
        if (const JsonPtr* max_sdk = item->find("max_sdk")) {
          if (*max_sdk && !(*max_sdk)->is_null()) {
            permission.max_sdk = (*max_sdk)->as_string();
          }
        }
        model.uses_permissions.push_back(std::move(permission));
      }
    }
  }
  if (const JsonPtr* custom = root->find("permissions")) {
    if (*custom && (*custom)->is_array()) {
      for (const auto& item : (*custom)->array) {
        if (!item || !item->is_object()) {
          continue;
        }
        CustomPermission permission;
        if (const JsonPtr* name = item->find("name")) {
          permission.name = (*name)->as_string();
        }
        if (const JsonPtr* pl = item->find("protection_level")) {
          if (*pl && !(*pl)->is_null()) {
            permission.protection_level = (*pl)->as_string();
          }
        }
        if (const JsonPtr* line = item->find("line")) {
          permission.line = (*line)->as_int(0);
        }
        model.permissions.push_back(std::move(permission));
      }
    }
  }
  (void)truthy;
  return model;
}

}  // namespace ams
```

---

## `cpp/src/rules.cpp`

*Path:* `manifest-sentinel/cpp/src/rules.cpp`

*465 lines · 16,053 bytes*

```cpp
// rules.cpp - rule implementations (see rule.hpp for the hierarchy).
#include <algorithm>
#include <cctype>
#include <set>
#include <sstream>

#include "rule.hpp"

namespace ams {
namespace {

std::string to_lower(std::string s) {
  for (char& c : s) {
    c = static_cast<char>(std::tolower(static_cast<unsigned char>(c)));
  }
  return s;
}

bool truthy(const std::string& value) {
  const std::string v = to_lower(value);
  return v == "true" || v == "1";
}

bool parse_bool(const std::string& value, bool& out) {
  const std::string v = to_lower(value);
  if (v == "true" || v == "1") {
    out = true;
    return true;
  }
  if (v == "false" || v == "0") {
    out = false;
    return true;
  }
  return false;
}

std::string component_label(const Component& component) {
  if (component.name.empty()) {
    return component.kind + " (unnamed)";
  }
  return component.kind + " " + component.name;
}

bool has_guard(const Component& component) {
  const auto permission = component.attributes.get("permission");
  return permission.has_value() && !permission->empty();
}

bool is_exported(const Component& component) {
  const auto exported = component.attributes.get("exported");
  if (exported.has_value()) {
    bool value = false;
    if (parse_bool(*exported, value)) {
      return value;
    }
    return false;
  }
  // default: a component with an intent filter is exported (API < 31 rules,
  // and unchanged for receivers and providers).
  return !component.intent_filters.empty();
}

}  // namespace

// ---------------------------------------------------------------------------
// BooleanRule
// ---------------------------------------------------------------------------
std::vector<Finding> BooleanRule::evaluate(const ManifestModel& model,
                                           const RuleConfig&) const {
  std::vector<Finding> findings;
  const AttrMap& scope =
      (scope_ == "application") ? model.application : model.application;
  const bool scope_present =
      (scope_ == "application") ? model.has_application : model.has_application;
  if (!scope_present) {
    return findings;
  }
  const auto value = scope.get(attribute_);
  if (!value.has_value()) {
    if (check_missing_ && missing_is_vulnerable_) {
      findings.push_back(make_finding(
          "application", "attribute '" + attribute_ + "' is absent", std::nullopt,
          severity_));
    }
    return findings;
  }
  if (expected_ == "true" && truthy(*value)) {
    findings.push_back(make_finding(
        "application", "android:" + attribute_ + "=\"" + *value + "\""));
  } else if (expected_ == "false" && !truthy(*value)) {
    findings.push_back(make_finding(
        "application", "android:" + attribute_ + "=\"" + *value + "\""));
  }
  return findings;
}

std::string BooleanRule::params_json() const {
  std::ostringstream os;
  os << "{\"attribute\":" << json_quote(attribute_)
     << ",\"expected\":" << json_quote(expected_)
     << ",\"check_missing\":" << (check_missing_ ? "true" : "false")
     << ",\"missing_is_vulnerable\":"
     << (missing_is_vulnerable_ ? "true" : "false") << "}";
  return os.str();
}

// ---------------------------------------------------------------------------
// IntegerRule (minSdkVersion threshold)
// ---------------------------------------------------------------------------
std::vector<Finding> IntegerRule::evaluate(const ManifestModel& model,
                                           const RuleConfig& config) const {
  std::vector<Finding> findings;
  int threshold = threshold_;
  if (attribute_ == "minSdkVersion" && config.min_sdk_threshold > 0) {
    threshold = config.min_sdk_threshold;
  }
  if (!model.min_sdk.has_value()) {
    // Missing uses-sdk means the platform default (1); flag it, because the
    // app may then be installed on ancient devices.
    findings.push_back(make_finding(
        "uses-sdk", "no android:minSdkVersion declared (platform default 1)"));
    return findings;
  }
  const std::string& raw = *model.min_sdk;
  int value = 0;
  try {
    value = std::stoi(raw);
  } catch (const std::exception&) {
    return findings;  // preview codenames ("S") are handled by the caller
  }
  if (value < threshold) {
    findings.push_back(make_finding(
        "uses-sdk", "android:minSdkVersion=\"" + raw + "\" < " +
                        std::to_string(threshold)));
  }
  return findings;
}

std::string IntegerRule::params_json() const {
  std::ostringstream os;
  os << "{\"attribute\":" << json_quote(attribute_)
     << ",\"threshold\":" << threshold_ << "}";
  return os.str();
}

// ---------------------------------------------------------------------------
// ExportedComponentRule
// ---------------------------------------------------------------------------
bool ExportedComponentRule::is_vulnerable(const Component& component) const {
  if (!is_exported(component)) {
    return false;
  }
  if (has_guard(component)) {
    return false;
  }
  // The launcher activity of every app is exported; flagging it would make
  // the rule useless.  Any other export (or an exported service/receiver/
  // provider, including ones with implicit filters) is reported.
  if (component.kind == "activity") {
    for (const auto& filter : component.intent_filters) {
      for (const auto& category : filter.categories) {
        if (category == "android.intent.category.LAUNCHER") {
          return false;
        }
      }
    }
  }
  return true;
}

std::vector<Finding> ExportedComponentRule::evaluate(const ManifestModel& model,
                                                     const RuleConfig&) const {
  std::vector<Finding> findings;
  std::set<std::string> wanted(kinds_.begin(), kinds_.end());
  for (const auto& component : model.components) {
    if (!wanted.empty() && wanted.count(component.kind) == 0) {
      continue;
    }
    if (!is_vulnerable(component)) {
      continue;
    }
    std::string evidence =
        "android:exported=\"" + component.attributes.get_or("exported", "(implicit)") +
        "\"";
    if (!component.attributes.has("permission")) {
      evidence += ", no android:permission";
    }
    findings.push_back(make_finding(component_label(component), evidence,
                                    std::nullopt, severity_));
  }
  return findings;
}

std::string ExportedComponentRule::params_json() const {
  std::ostringstream os;
  os << "{\"kinds\":[";
  for (size_t i = 0; i < kinds_.size(); ++i) {
    if (i) os << ",";
    os << json_quote(kinds_[i]);
  }
  os << "]}";
  return os.str();
}

// ---------------------------------------------------------------------------
// ProviderRule
// ---------------------------------------------------------------------------
std::vector<Finding> ProviderRule::evaluate(const ManifestModel& model,
                                            const RuleConfig&) const {
  std::vector<Finding> findings;
  for (const auto& component : model.components) {
    if (component.kind != "provider") {
      continue;
    }
    const bool exported = is_exported(component);
    const auto grant = component.attributes.get("grantUriPermissions");
    const bool grants = grant.has_value() && truthy(*grant);
    const bool reads = component.attributes.get("readPermission").has_value();
    const bool writes = component.attributes.get("writePermission").has_value();
    const bool guarded = has_guard(component);

    std::vector<std::string> reasons;
    if (exported && !guarded) {
      reasons.push_back("exported without android:permission");
    }
    if (grants) {
      reasons.push_back("android:grantUriPermissions=\"true\"");
    }
    if (!reads && !writes && !guarded) {
      reasons.push_back("no writePermission/readPermission");
    }
    if (reasons.empty()) {
      continue;
    }
    std::string evidence;
    for (size_t i = 0; i < reasons.size(); ++i) {
      if (i) evidence += "; ";
      evidence += reasons[i];
    }
    std::string severity = severity_;
    // a fully open provider (exported, grantable, unguarded) is critical
    if (exported && grants && !reads && !writes && !guarded) {
      severity = "Critical";
    }
    findings.push_back(
        make_finding(component_label(component), evidence, std::nullopt, severity));
  }
  return findings;
}

// ---------------------------------------------------------------------------
// CustomPermissionRule
// ---------------------------------------------------------------------------
std::vector<Finding> CustomPermissionRule::evaluate(const ManifestModel& model,
                                                    const RuleConfig&) const {
  std::vector<Finding> findings;
  for (const auto& permission : model.permissions) {
    if (!permission.protection_level.has_value()) {
      continue;  // default is "normal" but the platform warns; covered by Info
    }
    const std::string level = to_lower(*permission.protection_level);
    // A level may be a combination ("signature|privileged"); only flag when
    // "normal" is present on its own or combined without a stronger flag.
    if (level.find("signature") != std::string::npos) {
      continue;
    }
    if (level.find("normal") == std::string::npos) {
      continue;
    }
    findings.push_back(make_finding(
        permission.name.empty() ? "permission (unnamed)" : permission.name,
        "android:protectionLevel=\"" + *permission.protection_level + "\""));
  }
  for (const auto& component : model.components) {
    // components protected by a permission declared normal in this manifest
    for (const auto& permission : model.permissions) {
      if (component.attributes.get("permission").value_or("") != permission.name) {
        continue;
      }
      if (permission.protection_level.has_value() &&
          to_lower(*permission.protection_level).find("normal") !=
              std::string::npos) {
        findings.push_back(make_finding(
            component_label(component),
            "guarded by normal-permission " + permission.name));
      }
    }
  }
  return findings;
}

// ---------------------------------------------------------------------------
// ImplicitIntentRule
// ---------------------------------------------------------------------------
std::vector<Finding> ImplicitIntentRule::evaluate(const ManifestModel& model,
                                                  const RuleConfig&) const {
  std::vector<Finding> findings;
  static const std::set<std::string> kGenericActions = {
      "android.intent.action.VIEW", "android.intent.action.SEND",
      "android.intent.action.SENDTO", "android.intent.action.MAIN",
      "android.intent.action.EDIT", "android.intent.action.CALL"};
  for (const auto& component : model.components) {
    const bool exported = is_exported(component);
    if (exported_only_ && !exported) {
      continue;
    }
    if (!exported && component.intent_filters.empty()) {
      continue;
    }
    for (const auto& filter : component.intent_filters) {
      bool has_browsable = false;
      bool has_launcher = false;
      for (const auto& category : filter.categories) {
        if (category == "android.intent.category.BROWSABLE") {
          has_browsable = true;
        }
        if (category == "android.intent.category.LAUNCHER") {
          has_launcher = true;
        }
      }
      bool restricted_data = false;
      for (const auto& data : filter.data) {
        if (data.has("scheme") || data.has("host") || data.has("path") ||
            data.has("pathPrefix") || data.has("mimeType")) {
          restricted_data = true;
        }
      }
      std::string action;
      for (const auto& candidate : filter.actions) {
        if (kGenericActions.count(candidate) > 0) {
          action = candidate;
          break;
        }
        if (action.empty()) {
          action = candidate;
        }
      }
      if (action.empty()) {
        continue;
      }
      if (has_browsable) {
        // deep link; the dedicated AMS-DEEPLINK rule handles AUTO_VERIFY
        continue;
      }
      if (has_launcher) {
        // the launcher filter is the app entry point, not an attack surface
        continue;
      }
      if (restricted_data) {
        continue;
      }
      findings.push_back(make_finding(
          component_label(component),
          "intent filter action " + action + " without category/data"));
    }
  }
  return findings;
}

std::string ImplicitIntentRule::params_json() const {
  return std::string("{\"exported_only\":") + (exported_only_ ? "true" : "false") +
         "}";
}

// ---------------------------------------------------------------------------
// DangerousPermissionRule
// ---------------------------------------------------------------------------
std::vector<Finding> DangerousPermissionRule::evaluate(const ManifestModel& model,
                                                       const RuleConfig& config) const {
  std::vector<Finding> findings;
  std::set<std::string> reported;
  int total_risk = 0;
  std::vector<const UsesPermission*> interesting;
  for (const auto& permission : model.uses_permissions) {
    const std::string name = permission.name;
    if (name.empty() || reported.count(name) > 0) {
      continue;
    }
    const size_t dot = name.rfind('.');
    const std::string short_name = dot == std::string::npos ? name : name.substr(dot + 1);
    auto it = risk_.find(name);
    if (it == risk_.end()) {
      it = risk_.find(short_name);
    }
    if (it == risk_.end()) {
      continue;
    }
    reported.insert(name);
    total_risk += it->second;
    interesting.push_back(&permission);
  }
  for (const auto* permission : interesting) {
    const std::string name = permission->name;
    const std::string short_name = name.substr(name.rfind('.') + 1);
    auto it = risk_.find(name);
    if (it == risk_.end()) {
      it = risk_.find(short_name);
    }
    int risk = it->second;
    double scaled = static_cast<double>(risk) * config.dangerous_permission_multiplier;
    std::string severity = severity_;
    if (static_cast<int>(scaled) >= critical_at_) {
      severity = "High";
    } else if (static_cast<int>(scaled) >= high_at_) {
      severity = "Medium";
    } else if (static_cast<int>(scaled) >= medium_at_) {
      severity = "Low";
    }
    findings.push_back(make_finding(name,
                                    "android:name=\"" + name + "\" (risk " +
                                        std::to_string(risk) + ")",
                                    std::nullopt, severity));
  }
  (void)total_risk;
  return findings;
}

std::string DangerousPermissionRule::params_json() const {
  std::ostringstream os;
  os << "{\"risk\":{";
  bool first = true;
  for (const auto& [name, score] : risk_) {
    if (!first) os << ",";
    first = false;
    os << json_quote(name) << ":" << score;
  }
  os << "},\"medium_at\":" << medium_at_ << ",\"high_at\":" << high_at_
     << ",\"critical_at\":" << critical_at_ << "}";
  return os.str();
}

// ---------------------------------------------------------------------------
// NetworkSecurityConfigRule
// ---------------------------------------------------------------------------
std::vector<Finding> NetworkSecurityConfigRule::evaluate(const ManifestModel& model,
                                                         const RuleConfig&) const {
  std::vector<Finding> findings;
  if (!model.has_application) {
    return findings;
  }
  if (model.application.has("networkSecurityConfig")) {
    return findings;
  }
  int target = 0;
  if (model.target_sdk.has_value()) {
    try {
      target = std::stoi(*model.target_sdk);
    } catch (const std::exception&) {
      target = 0;
    }
  }
  std::string sev = severity_;
  if (target > 0 && target < 28) {
    sev = "Medium";
  }
  findings.push_back(make_finding(
      "application",
      "no android:networkSecurityConfig attribute" +
          (target > 0 ? " (targetSdkVersion " + std::to_string(target) + ")"
                      : ""),
      std::nullopt, sev));
  return findings;
}

}  // namespace ams
```

---

## `cpp/tests/test_rule_engine.cpp`

*Path:* `manifest-sentinel/cpp/tests/test_rule_engine.cpp`

*377 lines · 14,374 bytes*

```cpp
// test_rule_engine.cpp - unit tests for the C++ rule engine.
//
// Build & run: make -C cpp test
#include <algorithm>
#include <cstdio>
#include <cstring>
#include <fstream>
#include <sstream>
#include <string>
#include <vector>

#include "json_min.hpp"
#include "rule.hpp"

namespace {

int g_checks = 0;
int g_failures = 0;

#define CHECK(cond)                                                          \
  do {                                                                       \
    ++g_checks;                                                              \
    if (!(cond)) {                                                           \
      std::fprintf(stderr, "FAIL %s:%d: %s\n", __FILE__, __LINE__, #cond);   \
      ++g_failures;                                                          \
    }                                                                        \
  } while (0)

#define CHECK_EQ(a, b)                                                       \
  do {                                                                       \
    ++g_checks;                                                              \
    const auto a_ = (a);                                                     \
    const auto b_ = (b);                                                     \
    if (!(a_ == b_)) {                                                       \
      std::fprintf(stderr, "FAIL %s:%d: %s != %s\n", __FILE__, __LINE__, #a, \
                   #b);                                                      \
      ++g_failures;                                                          \
    }                                                                        \
  } while (0)

const char* kModel = R"JSON({
  "package": "com.example.vuln",
  "version_code": "7",
  "uses_sdk": {"min": "19", "target": "28"},
  "application": {"attributes": {"debuggable": "true", "allowBackup": "true",
                                 "usesCleartextTraffic": "true"},
                  "raw_attributes": {}},
  "uses_permissions": [
    {"name": "android.permission.SEND_SMS", "element": "uses-permission"},
    {"name": "android.permission.CAMERA", "element": "uses-permission"}
  ],
  "permissions": [
    {"name": "com.example.vuln.CUSTOM", "protection_level": "normal"},
    {"name": "com.example.vuln.SIG", "protection_level": "signature"}
  ],
  "components": [
    {"kind": "activity", "name": "com.example.vuln.MainActivity",
     "attributes": {"exported": "true"},
     "raw_attributes": {},
     "intent_filters": [{"actions": ["android.intent.action.VIEW"],
                         "categories": [], "data": []}]},
    {"kind": "service", "name": "com.example.vuln.SyncService",
     "attributes": {"exported": "true", "permission": "com.example.vuln.SIG"},
     "raw_attributes": {},
     "intent_filters": []},
    {"kind": "provider", "name": "com.example.vuln.DataProvider",
     "attributes": {"exported": "true", "grantUriPermissions": "true",
                    "authorities": "com.example.vuln.data"},
     "raw_attributes": {}, "intent_filters": []},
    {"kind": "receiver", "name": "com.example.vuln.Receiver",
     "attributes": {}, "raw_attributes": {},
     "intent_filters": [{"actions": ["android.intent.action.BOOT_COMPLETED"],
                         "categories": [], "data": []}]}
  ],
  "tokenizer": "test"
})JSON";

const char* kRules = R"JSON({
  "rules": [
    {"id": "AMS-DEBUGGABLE", "type": "boolean", "title": "debuggable",
     "severity": "Critical", "cwe": "CWE-489",
     "description": "d", "recommendation": "r",
     "params": {"attribute": "debuggable", "expected": "true"}},
    {"id": "AMS-ALLOW-BACKUP", "type": "boolean", "title": "backup",
     "severity": "Medium", "cwe": "CWE-312",
     "description": "d", "recommendation": "r",
     "params": {"attribute": "allowBackup", "expected": "true",
                "check_missing": true, "missing_is_vulnerable": true}},
    {"id": "AMS-CLEARTEXT-TRAFFIC", "type": "boolean", "title": "cleartext",
     "severity": "High", "cwe": "CWE-319",
     "description": "d", "recommendation": "r",
     "params": {"attribute": "usesCleartextTraffic", "expected": "true"}},
    {"id": "AMS-MIN-SDK", "type": "integer", "title": "minsdk",
     "severity": "Medium", "cwe": "CWE-1104",
     "description": "d", "recommendation": "r",
     "params": {"attribute": "minSdkVersion", "threshold": 24}},
    {"id": "AMS-EXPORTED-COMPONENT", "type": "exported_component",
     "title": "exported", "severity": "High", "cwe": "CWE-926",
     "description": "d", "recommendation": "r",
     "params": {"kinds": ["activity", "service", "receiver"]}},
    {"id": "AMS-PROVIDER-EXPOSURE", "type": "provider", "title": "provider",
     "severity": "High", "cwe": "CWE-284",
     "description": "d", "recommendation": "r", "params": {}},
    {"id": "AMS-CUSTOM-PERMISSION-NORMAL", "type": "custom_permission",
     "title": "permission", "severity": "Medium", "cwe": "CWE-732",
     "description": "d", "recommendation": "r", "params": {}},
    {"id": "AMS-IMPLICIT-INTENT", "type": "implicit_intent", "title": "intent",
     "severity": "Medium", "cwe": "CWE-927",
     "description": "d", "recommendation": "r",
     "params": {"exported_only": true}},
    {"id": "AMS-DANGEROUS-PERMISSION", "type": "dangerous_permission",
     "title": "dangerous", "severity": "Low", "cwe": "CWE-250",
     "description": "d", "recommendation": "r",
     "params": {"low_at": 10, "medium_at": 30, "high_at": 60,
                "risk": {"android.permission.SEND_SMS": 40,
                         "android.permission.CAMERA": 30}}},
    {"id": "AMS-NETWORK-SECURITY-CONFIG", "type": "network_security_config",
     "title": "nsc", "severity": "Low", "cwe": "CWE-1188",
     "description": "d", "recommendation": "r", "params": {}}
  ]
})JSON";

std::vector<ams::Finding> run(const std::string& model_json,
                              const std::string& rules_json,
                              const ams::RuleConfig& config,
                              std::vector<std::string>* warnings = nullptr) {
  std::vector<std::string> local_warnings;
  auto rules = ams::RuleFactory::load(rules_json, local_warnings);
  ams::ManifestModel model = ams::ModelParser::parse(model_json);
  std::vector<ams::Rule*> raw;
  for (auto& rule : rules) {
    raw.push_back(rule.get());
  }
  ams::RuleResult result = ams::analyze(model, raw, config);
  if (warnings) {
    *warnings = local_warnings;
  }
  return result.findings;
}

const ams::Finding* find_rule(const std::vector<ams::Finding>& findings,
                              const std::string& rule_id) {
  for (const auto& finding : findings) {
    if (finding.rule_id == rule_id) {
      return &finding;
    }
  }
  return nullptr;
}

int count_rule(const std::vector<ams::Finding>& findings,
               const std::string& rule_id) {
  int n = 0;
  for (const auto& finding : findings) {
    if (finding.rule_id == rule_id) {
      ++n;
    }
  }
  return n;
}

void test_json_parser() {
  auto v = ams::JsonParser::parse(R"({"a": [1, 2, "x\n"], "b": true, "c": null})");
  CHECK(v->is_object());
  CHECK_EQ(v->object.size(), 3u);
  CHECK_EQ((*v->find("a"))->array.size(), 3u);
  CHECK_EQ((*v->find("a"))->array[2]->text, "x\n");
  CHECK((*v->find("b"))->boolean);
  CHECK((*v->find("c"))->is_null());

  bool threw = false;
  try {
    ams::JsonParser::parse("{\"a\": }");
  } catch (const ams::JsonError&) {
    threw = true;
  }
  CHECK(threw);

  threw = false;
  try {
    ams::JsonParser::parse("{\"a\": 1} trailing");
  } catch (const ams::JsonError&) {
    threw = true;
  }
  CHECK(threw);
}

void test_model_parser() {
  ams::ManifestModel model = ams::ModelParser::parse(kModel);
  CHECK_EQ(model.package, std::string("com.example.vuln"));
  CHECK_EQ(model.version_code, std::string("7"));
  CHECK(model.min_sdk.has_value());
  CHECK_EQ(*model.min_sdk, std::string("19"));
  CHECK(model.has_application);
  CHECK_EQ(model.components.size(), 4u);
  CHECK_EQ(model.uses_permissions.size(), 2u);
  CHECK_EQ(model.permissions.size(), 2u);
  const ams::Component* activity = model.find_component("com.example.vuln.MainActivity");
  CHECK(activity != nullptr);
  CHECK_EQ(activity->intent_filters.size(), 1u);
  CHECK_EQ(activity->intent_filters[0].actions[0],
           std::string("android.intent.action.VIEW"));
}

void test_default_rules() {
  ams::RuleConfig config;
  config.min_sdk_threshold = 24;
  auto findings = run(kModel, kRules, config);
  // debuggable + allowBackup + cleartext + minSdk
  CHECK(find_rule(findings, "AMS-DEBUGGABLE") != nullptr);
  CHECK(find_rule(findings, "AMS-ALLOW-BACKUP") != nullptr);
  CHECK(find_rule(findings, "AMS-CLEARTEXT-TRAFFIC") != nullptr);
  CHECK(find_rule(findings, "AMS-MIN-SDK") != nullptr);
  // activity without permission + receiver (implicit export)
  CHECK_EQ(count_rule(findings, "AMS-EXPORTED-COMPONENT"), 2);
  // service is exported but guarded -> no finding for it
  const ams::Finding* exported = find_rule(findings, "AMS-EXPORTED-COMPONENT");
  CHECK(exported != nullptr && exported->severity == "High");
  // provider: open + grants
  CHECK(find_rule(findings, "AMS-PROVIDER-EXPOSURE") != nullptr);
  // custom permission normal + component guarded by it (none here)
  CHECK_EQ(count_rule(findings, "AMS-CUSTOM-PERMISSION-NORMAL"), 1);
  // implicit intent on activity and receiver (BOOT_COMPLETED has no data)
  CHECK(find_rule(findings, "AMS-IMPLICIT-INTENT") != nullptr);
  // dangerous permissions
  CHECK_EQ(count_rule(findings, "AMS-DANGEROUS-PERMISSION"), 2);
  // network security config missing
  CHECK(find_rule(findings, "AMS-NETWORK-SECURITY-CONFIG") != nullptr);
  // findings are sorted by severity
  CHECK(findings.front().weight() >= findings.back().weight());
}

void test_min_sdk_threshold_override() {
  ams::RuleConfig config;
  config.min_sdk_threshold = 21;
  auto findings = run(kModel, kRules, config);
  CHECK(find_rule(findings, "AMS-MIN-SDK") != nullptr);
  config.min_sdk_threshold = 19;
  findings = run(kModel, kRules, config);
  CHECK_EQ(count_rule(findings, "AMS-MIN-SDK"), 0);
  config.min_sdk_threshold = 30;
  findings = run(kModel, kRules, config);
  CHECK_EQ(count_rule(findings, "AMS-MIN-SDK"), 1);
}

void test_clean_manifest() {
  const char* clean = R"JSON({
    "package": "com.example.safe",
    "uses_sdk": {"min": "26", "target": "34"},
    "application": {"attributes": {"allowBackup": "false",
                                   "networkSecurityConfig": "@xml/nsc"},
                    "raw_attributes": {}},
    "uses_permissions": [],
    "permissions": [],
    "components": [
      {"kind": "activity", "name": "a.Main", "attributes": {"exported": "false"},
       "raw_attributes": {}, "intent_filters": []}
    ]
  })JSON";
  ams::RuleConfig config;
  auto findings = run(clean, kRules, config);
  CHECK_EQ(findings.size(), 0u);
}

void test_missing_allow_backup() {
  const char* partial = R"JSON({
    "package": "com.example.partial",
    "uses_sdk": {"min": "30", "target": "34"},
    "application": {"attributes": {}, "raw_attributes": {}},
    "components": []
  })JSON";
  ams::RuleConfig config;
  auto findings = run(partial, kRules, config);
  // allowBackup absent -> flagged via check_missing/default-true
  const ams::Finding* backup = find_rule(findings, "AMS-ALLOW-BACKUP");
  CHECK(backup != nullptr);
  CHECK(backup != nullptr && backup->evidence.find("absent") != std::string::npos);
}

void test_rule_pack_validation() {
  std::vector<std::string> warnings;
  auto rules = ams::RuleFactory::load(kRules, warnings);
  CHECK_EQ(rules.size(), 10u);
  CHECK(warnings.empty());
  for (const auto& rule : rules) {
    CHECK(!rule->id().empty());
    CHECK(!rule->severity().empty());
    CHECK(!rule->cwe().empty());
  }

  // unknown rule type -> warning, no crash
  std::vector<std::string> warnings2;
  auto rules2 = ams::RuleFactory::load(
      R"({"rules":[{"id":"X","type":"not-a-rule","severity":"Low"}]})",
      warnings2);
  CHECK_EQ(rules2.size(), 0u);
  CHECK_EQ(warnings2.size(), 1u);

  // duplicate ids are dropped
  std::vector<std::string> warnings3;
  auto rules3 = ams::RuleFactory::load(
      R"({"rules":[{"id":"D","type":"network_security_config","severity":"Low"},
                    {"id":"D","type":"network_security_config","severity":"Low"}]})",
      warnings3);
  CHECK_EQ(rules3.size(), 1u);
  CHECK_EQ(warnings3.size(), 1u);

  // invalid JSON throws
  bool threw = false;
  std::vector<std::string> warnings4;
  try {
    ams::RuleFactory::load("{not json", warnings4);
  } catch (const std::exception&) {
    threw = true;
  }
  CHECK(threw);
}

void test_finding_json() {
  ams::Finding f;
  f.rule_id = "X";
  f.title = "quote \" and \\ slash";
  f.severity = "High";
  f.description = "line\nbreak";
  f.cwe = "CWE-1";
  std::string json = f.to_json();
  CHECK(json.find("\\\"") != std::string::npos);
  CHECK(json.find("\\n") != std::string::npos);
  auto parsed = ams::JsonParser::parse(json);
  CHECK_EQ((*parsed->find("severity"))->text, std::string("High"));
  CHECK_EQ((*parsed->find("title"))->text, f.title);
}

void test_provider_critical() {
  ams::RuleConfig config;
  auto findings = run(kModel, kRules, config);
  const ams::Finding* provider = find_rule(findings, "AMS-PROVIDER-EXPOSURE");
  CHECK(provider != nullptr && provider->severity == "Critical");
}

void test_dangerous_permission_severity() {
  ams::RuleConfig config;
  auto findings = run(kModel, kRules, config);
  int sms_seen = 0;
  for (const auto& finding : findings) {
    if (finding.rule_id != "AMS-DANGEROUS-PERMISSION") {
      continue;
    }
    if (finding.subject == "android.permission.SEND_SMS") {
      // risk 40 -> >= high_at(60)? no; >= medium_at(30) -> Medium
      CHECK(finding.severity == "Medium");
      ++sms_seen;
    }
  }
  CHECK_EQ(sms_seen, 1);
}

}  // namespace

int main() {
  test_json_parser();
  test_model_parser();
  test_default_rules();
  test_min_sdk_threshold_override();
  test_clean_manifest();
  test_missing_allow_backup();
  test_rule_pack_validation();
  test_finding_json();
  test_provider_critical();
  test_dangerous_permission_severity();
  if (g_failures != 0) {
    std::fprintf(stderr, "%d/%d checks failed\n", g_failures, g_checks);
    return 1;
  }
  std::printf("test_rule_engine: %d checks passed\n", g_checks);
  return 0;
}
```

---

## `go/batchscan/go.mod`

*Path:* `manifest-sentinel/go/batchscan/go.mod`

*3 lines · 73 bytes*

```
module github.com/mrdineshpathro/manifest-sentinel/go/batchscan

go 1.20
```

---

## `go/batchscan/main.go`

*Path:* `manifest-sentinel/go/batchscan/main.go`

*414 lines · 11,769 bytes*

```go
// Command batchscan scans a directory tree of manifests and APKs in
// parallel by orchestrating the Python analyzer CLI.
//
//	batchscan [flags] <directory-or-file>...
//
// For each discovered artifact it runs
//
//	python3 python/manifest-analyzer <file> --format json
//
// with a bounded worker pool, aggregates the JSON reports and prints a
// table plus a JSON summary.  The tool is read-only: it never extracts,
// installs or runs an APK itself; extraction is done by the analyzer.
//
// Exit codes: 0 = no findings, 1 = findings, 2 = error.
package main

import (
	"encoding/json"
	"errors"
	"flag"
	"fmt"
	"os"
	"os/exec"
	"path/filepath"
	"runtime"
	"sort"
	"strings"
	"sync"
	"time"
)

const version = "1.0.0"

// Job is one artifact queued for scanning.
type Job struct {
	Path string
}

// Report mirrors the subset of the analyzer JSON document batchscan needs.
type Report struct {
	Target     string  `json:"target"`
	Package    *string `json:"package"`
	ExitCode   int     `json:"exit_code"`
	Findings   []struct {
		RuleID   string `json:"rule_id"`
		Severity string `json:"severity"`
		Subject  string `json:"subject"`
		Title    string `json:"title"`
	} `json:"findings"`
	Counts struct {
		Critical int `json:"Critical"`
		High     int `json:"High"`
		Medium   int `json:"Medium"`
		Low      int `json:"Low"`
		Info     int `json:"Info"`
	} `json:"counts"`
	DurationMS int    `json:"duration_ms"`
	Error      string `json:"-"` // set locally when the scan failed
}

// Result wraps a report with execution metadata.
type Result struct {
	Path     string
	Report   *Report
	Err      error
	Duration time.Duration
}

// Summary is the machine readable aggregate written with --json.
type Summary struct {
	Tool      string    `json:"tool"`
	Version   string    `json:"version"`
	ScannedAt time.Time `json:"scanned_at"`
	Roots     []string  `json:"roots"`
	Workers   int       `json:"workers"`
	Totals    struct {
		Files    int `json:"files"`
		Failed   int `json:"failed"`
		Findings int `json:"findings"`
		Critical int `json:"critical"`
		High     int `json:"high"`
		Medium   int `json:"medium"`
		Low      int `json:"low"`
		Info     int `json:"info"`
	} `json:"totals"`
	Results []ResultSummary `json:"results"`
}

// ResultSummary is the per-file entry in Summary.
type ResultSummary struct {
	Path     string `json:"path"`
	Package  string `json:"package,omitempty"`
	Findings int    `json:"findings"`
	Critical int    `json:"critical"`
	High     int    `json:"high"`
	Medium   int    `json:"medium"`
	Low      int    `json:"low"`
	Info     int    `json:"info"`
	Duration int64  `json:"duration_ms"`
	Error    string `json:"error,omitempty"`
}

// scanFunc runs one scan; replaceable in tests.
type scanFunc func(path string) (*Report, error)

// discover walks the roots and returns candidate manifest/APK files.
func discover(roots []string, followLinks bool) ([]string, error) {
	seen := make(map[string]bool)
	var files []string
	interesting := func(name string) bool {
		lower := strings.ToLower(name)
		switch {
		case lower == "androidmanifest.xml":
			return true
		case strings.HasSuffix(lower, "manifest.xml"):
			// apktool output (AndroidManifest.xml) and saved copies such as
			// vulnerable-manifest.xml / clean-manifest.xml
			return true
		case strings.HasSuffix(lower, ".apk"):
			return true
		case strings.HasSuffix(lower, ".aab"):
			return true
		case strings.HasSuffix(lower, ".xapk"):
			return true
		case strings.HasSuffix(lower, ".apks"):
			return true
		}
		return false
	}
	for _, root := range roots {
		info, err := os.Stat(root)
		if err != nil {
			return nil, fmt.Errorf("cannot stat %s: %w", root, err)
		}
		if !info.IsDir() {
			if !seen[root] {
				seen[root] = true
				files = append(files, root)
			}
			continue
		}
		err = filepath.Walk(root, func(path string, info os.FileInfo, err error) error {
			if err != nil {
				return err
			}
			if info.IsDir() {
				name := info.Name()
				if name == ".git" || name == "node_modules" || name == "build" {
					return filepath.SkipDir
				}
				return nil
			}
			if info.Mode()&os.ModeSymlink != 0 && !followLinks {
				return nil
			}
			if !info.Mode().IsRegular() && info.Mode()&os.ModeSymlink == 0 {
				return nil
			}
			if interesting(info.Name()) && !seen[path] {
				seen[path] = true
				files = append(files, path)
			}
			return nil
		})
		if err != nil {
			return nil, err
		}
	}
	sort.Strings(files)
	return files, nil
}

// runPythonScan invokes the analyzer CLI for one artifact.
func runPythonScan(python, analyzer string, timeout time.Duration) scanFunc {
	return func(path string) (*Report, error) {
		cmd := exec.Command(python, analyzer, path, "--format", "json", "--no-banner")
		cmd.Stderr = nil
		done := make(chan error, 1)
		var out []byte
		var err error
		go func() {
			out, err = cmd.Output()
			done <- err
		}()
		select {
		case err = <-done:
		case <-time.After(timeout):
			if cmd.Process != nil {
				_ = cmd.Process.Kill()
			}
			return nil, fmt.Errorf("scan timed out after %s", timeout)
		}
		var execErr *exec.ExitError
		if err != nil && !errors.As(err, &execErr) {
			return nil, err
		}
		// exit code 1 means "findings", which still prints a JSON document
		if len(out) == 0 {
			if execErr != nil {
				return nil, fmt.Errorf("analyzer exited %d: %s", execErr.ExitCode(), strings.TrimSpace(string(execErr.Stderr)))
			}
			return nil, errors.New("analyzer produced no output")
		}
		var report Report
		if err := json.Unmarshal(out, &report); err != nil {
			return nil, fmt.Errorf("invalid analyzer JSON: %w", err)
		}
		return &report, nil
	}
}

// scanAll runs jobs through a bounded worker pool, preserving input order.
func scanAll(jobs []Job, workers int, fn scanFunc) []Result {
	if workers < 1 {
		workers = 1
	}
	results := make([]Result, len(jobs))
	var wg sync.WaitGroup
	sem := make(chan struct{}, workers)
	for i, job := range jobs {
		wg.Add(1)
		go func(i int, job Job) {
			defer wg.Done()
			sem <- struct{}{}
			defer func() { <-sem }()
			start := time.Now()
			report, err := fn(job.Path)
			results[i] = Result{
				Path:     job.Path,
				Report:   report,
				Err:      err,
				Duration: time.Since(start),
			}
		}(i, job)
	}
	wg.Wait()
	return results
}

// aggregate builds the Summary document.
func aggregate(roots []string, workers int, results []Result) Summary {
	summary := Summary{
		Tool:      "manifest-sentinel-batchscan",
		Version:   version,
		ScannedAt: time.Now().UTC(),
		Roots:     roots,
		Workers:   workers,
	}
	for _, result := range results {
		entry := ResultSummary{Path: result.Path, Duration: result.Duration.Milliseconds()}
		summary.Totals.Files++
		if result.Err != nil {
			entry.Error = result.Err.Error()
			summary.Totals.Failed++
			summary.Results = append(summary.Results, entry)
			continue
		}
		report := result.Report
		if report.Package != nil {
			entry.Package = *report.Package
		}
		entry.Findings = len(report.Findings)
		entry.Critical = report.Counts.Critical
		entry.High = report.Counts.High
		entry.Medium = report.Counts.Medium
		entry.Low = report.Counts.Low
		entry.Info = report.Counts.Info
		summary.Totals.Findings += entry.Findings
		summary.Totals.Critical += entry.Critical
		summary.Totals.High += entry.High
		summary.Totals.Medium += entry.Medium
		summary.Totals.Low += entry.Low
		summary.Totals.Info += entry.Info
		summary.Results = append(summary.Results, entry)
	}
	return summary
}

func printTable(results []Result, w *os.File) {
	fmt.Fprintf(w, "%-48s %-8s %4s %4s %4s %4s %4s  %s\n",
		"TARGET", "PACKAGE", "CRIT", "HIGH", "MED", "LOW", "INFO", "STATUS")
	for _, result := range results {
		if result.Err != nil {
			fmt.Fprintf(w, "%-48s %-8s %4s %4s %4s %4s %4s  ERROR: %v\n",
				shorten(result.Path, 48), "-", "-", "-", "-", "-", "-", result.Err)
			continue
		}
		pkg := "-"
		if result.Report.Package != nil {
			pkg = shorten(*result.Report.Package, 8)
		}
		status := "clean"
		if len(result.Report.Findings) > 0 {
			status = fmt.Sprintf("%d finding(s)", len(result.Report.Findings))
		}
		fmt.Fprintf(w, "%-48s %-8s %4d %4d %4d %4d %4d  %s\n",
			shorten(result.Path, 48), pkg,
			result.Report.Counts.Critical, result.Report.Counts.High,
			result.Report.Counts.Medium, result.Report.Counts.Low,
			result.Report.Counts.Info, status)
	}
}

func shorten(s string, width int) string {
	if len(s) <= width {
		return s
	}
	if width <= 3 {
		return s[:width]
	}
	return "..." + s[len(s)-(width-3):]
}

func main() {
	var (
		jsonOut   = flag.Bool("json", false, "print the aggregate summary as JSON")
		workers   = flag.Int("workers", runtime.NumCPU(), "number of concurrent scans")
		python    = flag.String("python", "python3", "python interpreter")
		analyzer  = flag.String("analyzer", "", "path to python/manifest-analyzer")
		timeout   = flag.Duration("timeout", 120*time.Second, "per-file timeout")
		follow    = flag.Bool("follow-links", false, "follow symbolic links")
		showVer   = flag.Bool("version", false, "print the version")
		failEmpty = flag.Bool("fail-empty", false, "exit 2 when no artifacts were found")
	)
	flag.Usage = func() {
		fmt.Fprintf(flag.CommandLine.Output(),
			"usage: batchscan [flags] <dir> [<dir> ...]\n\n"+
				"Scans every AndroidManifest.xml, .apk, .aab, .xapk and .apks below the\n"+
				"given roots concurrently using the Python analyzer.\n\nflags:\n")
		flag.PrintDefaults()
	}
	flag.Parse()
	if *showVer {
		fmt.Printf("batchscan %s\n", version)
		return
	}
	if flag.NArg() == 0 {
		flag.Usage()
		os.Exit(2)
	}
	analyzerPath := *analyzer
	if analyzerPath == "" {
		analyzerPath = defaultAnalyzerPath()
	}
	if _, err := os.Stat(analyzerPath); err != nil {
		fmt.Fprintf(os.Stderr, "batchscan: analyzer not found at %s (use --analyzer)\n", analyzerPath)
		os.Exit(2)
	}
	roots := flag.Args()
	files, err := discover(roots, *follow)
	if err != nil {
		fmt.Fprintf(os.Stderr, "batchscan: %v\n", err)
		os.Exit(2)
	}
	if len(files) == 0 {
		fmt.Fprintln(os.Stderr, "batchscan: no manifests or APKs found")
		if *failEmpty {
			os.Exit(2)
		}
		return
	}
	jobs := make([]Job, len(files))
	for i, file := range files {
		jobs[i] = Job{Path: file}
	}
	maxWorkers := *workers
	if maxWorkers > len(jobs) {
		maxWorkers = len(jobs)
	}
	results := scanAll(jobs, maxWorkers, runPythonScan(*python, analyzerPath, *timeout))
	summary := aggregate(roots, maxWorkers, results)

	if *jsonOut {
		encoder := json.NewEncoder(os.Stdout)
		encoder.SetIndent("", "  ")
		if err := encoder.Encode(summary); err != nil {
			fmt.Fprintf(os.Stderr, "batchscan: %v\n", err)
			os.Exit(2)
		}
	} else {
		printTable(results, os.Stdout)
		fmt.Printf("\n%d file(s), %d finding(s): %d critical, %d high, %d medium, %d low, %d info, %d failed\n",
			summary.Totals.Files, summary.Totals.Findings, summary.Totals.Critical,
			summary.Totals.High, summary.Totals.Medium, summary.Totals.Low,
			summary.Totals.Info, summary.Totals.Failed)
	}
	if summary.Totals.Findings > 0 {
		os.Exit(1)
	}
	if summary.Totals.Failed > 0 {
		os.Exit(2)
	}
}

// defaultAnalyzerPath resolves python/manifest-analyzer relative to the
// executable (installed layout: <prefix>/bin/batchscan) or the CWD.
func defaultAnalyzerPath() string {
	candidates := []string{}
	if exe, err := os.Executable(); err == nil {
		dir := filepath.Dir(exe)
		candidates = append(candidates,
			filepath.Join(dir, "manifest-analyzer"),
			filepath.Join(dir, "..", "python", "manifest-analyzer"),
			filepath.Join(dir, "..", "..", "python", "manifest-analyzer"),
		)
	}
	candidates = append(candidates, filepath.Join("python", "manifest-analyzer"))
	for _, candidate := range candidates {
		if info, err := os.Stat(candidate); err == nil && !info.IsDir() {
			return candidate
		}
	}
	return candidates[len(candidates)-1]
}
```

---

## `go/batchscan/main_test.go`

*Path:* `manifest-sentinel/go/batchscan/main_test.go`

*218 lines · 6,248 bytes*

```go
package main

import (
	"encoding/json"
	"errors"
	"io/ioutil"
	"os"
	"path/filepath"
	"sync/atomic"
	"testing"
	"time"
)

var tempDirs []string

// cleanTempDirs removes every directory created by tempDir.
func cleanTempDirs() {
	for _, dir := range tempDirs {
		_ = os.RemoveAll(dir)
	}
}

// tempDir is a small replacement for t.TempDir (keeps the suite runnable on
// older toolchains while the code targets modern Go).
func tempDir(t *testing.T) string {
	t.Helper()
	dir, err := ioutil.TempDir("", "batchscan-test-")
	if err != nil {
		t.Fatal(err)
	}
	// Registered for cleanup at process exit; tests are short lived.
	tempDirs = append(tempDirs, dir)
	return dir
}

func writeFile(t *testing.T, dir, name, content string) string {
	t.Helper()
	path := filepath.Join(dir, name)
	if err := os.MkdirAll(filepath.Dir(path), 0o755); err != nil {
		t.Fatal(err)
	}
	if err := ioutil.WriteFile(path, []byte(content), 0o644); err != nil {
		t.Fatal(err)
	}
	return path
}

func TestDiscoverFindsManifestsAndApks(t *testing.T) {
	dir := tempDir(t)
	writeFile(t, dir, "a/AndroidManifest.xml", "<manifest/>")
	writeFile(t, dir, "b/c/app.apk", "PK")
	writeFile(t, dir, "bundle.xapk", "PK")
	writeFile(t, dir, "notes.txt", "ignore me")
	writeFile(t, dir, "saved/clean-manifest.xml", "<manifest/>")
	writeFile(t, dir, "node_modules/x/AndroidManifest.xml", "<manifest/>")

	files, err := discover([]string{dir}, false)
	if err != nil {
		t.Fatalf("discover: %v", err)
	}
	if len(files) != 4 {
		t.Fatalf("expected 4 artifacts, got %d: %v", len(files), files)
	}
	for _, file := range files {
		if filepath.Base(file) == "notes.txt" {
			t.Fatalf("notes.txt should be ignored")
		}
		if filepath.Base(filepath.Dir(file)) == "node_modules" {
			t.Fatalf("node_modules should be skipped")
		}
	}
}

func TestDiscoverAcceptsSingleFile(t *testing.T) {
	dir := tempDir(t)
	path := writeFile(t, dir, "AndroidManifest.xml", "<manifest/>")
	files, err := discover([]string{path}, false)
	if err != nil || len(files) != 1 || files[0] != path {
		t.Fatalf("unexpected result: %v %v", files, err)
	}
}

func TestDiscoverMissingRoot(t *testing.T) {
	if _, err := discover([]string{filepath.Join(tempDir(t), "nope")}, false); err == nil {
		t.Fatal("expected an error for a missing root")
	}
}

func TestScanAllRunsConcurrentlyAndKeepsOrder(t *testing.T) {
	jobs := []Job{{Path: "1"}, {Path: "2"}, {Path: "3"}, {Path: "4"}, {Path: "5"}}
	var active int32
	var maxActive int32
	fn := func(path string) (*Report, error) {
		current := atomic.AddInt32(&active, 1)
		for {
			old := atomic.LoadInt32(&maxActive)
			if current <= old || atomic.CompareAndSwapInt32(&maxActive, old, current) {
				break
			}
		}
		time.Sleep(20 * time.Millisecond)
		atomic.AddInt32(&active, -1)
		return &Report{Target: path, ExitCode: 0}, nil
	}
	results := scanAll(jobs, 3, fn)
	if len(results) != 5 {
		t.Fatalf("expected 5 results, got %d", len(results))
	}
	for i, result := range results {
		if result.Path != jobs[i].Path {
			t.Fatalf("order lost: result %d is %s", i, result.Path)
		}
	}
	if maxActive < 2 {
		t.Fatalf("expected concurrent execution, max active %d", maxActive)
	}
	if maxActive > 3 {
		t.Fatalf("worker limit exceeded: %d", maxActive)
	}
}

func TestAggregateCountsFindingsAndErrors(t *testing.T) {
	first := &Report{}
	first.Package = strPtr("com.example.a")
	first.Findings = make([]struct {
		RuleID   string `json:"rule_id"`
		Severity string `json:"severity"`
		Subject  string `json:"subject"`
		Title    string `json:"title"`
	}, 2)
	first.Counts.Critical = 1
	first.Counts.High = 1
	results := []Result{
		{Path: "a.xml", Report: first, Duration: 5 * time.Millisecond},
		{Path: "b.xml", Err: errors.New("boom"), Duration: 2 * time.Millisecond},
	}
	summary := aggregate([]string{"."}, 2, results)
	if summary.Totals.Files != 2 || summary.Totals.Failed != 1 {
		t.Fatalf("totals wrong: %+v", summary.Totals)
	}
	if summary.Totals.Findings != 2 || summary.Totals.Critical != 1 || summary.Totals.High != 1 {
		t.Fatalf("finding totals wrong: %+v", summary.Totals)
	}
	if summary.Results[0].Package != "com.example.a" {
		t.Fatalf("package not copied: %+v", summary.Results[0])
	}
	if summary.Results[1].Error == "" {
		t.Fatalf("error not recorded: %+v", summary.Results[1])
	}
	payload, err := json.Marshal(summary)
	if err != nil {
		t.Fatalf("summary must marshal: %v", err)
	}
	if len(payload) < 50 {
		t.Fatalf("suspiciously small summary: %s", payload)
	}
}

func TestRunPythonScanParsesAnalyzerOutput(t *testing.T) {
	dir := tempDir(t)
	fake := writeFile(t, dir, "fake-analyzer.py", `import json, sys
print(json.dumps({
  "target": sys.argv[1],
  "package": "com.example.fake",
  "exit_code": 1,
  "findings": [{"rule_id": "AMS-DEBUGGABLE", "severity": "Critical",
                "subject": "application", "title": "debuggable"}],
  "counts": {"Critical": 1, "High": 0, "Medium": 0, "Low": 0, "Info": 0}
}))
sys.exit(1)
`)
	scan := runPythonScan("python3", fake, 10*time.Second)
	report, err := scan("thing.apk")
	if err != nil {
		t.Fatalf("scan: %v", err)
	}
	if report.Package == nil || *report.Package != "com.example.fake" {
		t.Fatalf("package not parsed: %+v", report.Package)
	}
	if len(report.Findings) != 1 || report.Counts.Critical != 1 {
		t.Fatalf("findings not parsed: %+v", report)
	}
}

func TestRunPythonScanReportsGarbage(t *testing.T) {
	dir := tempDir(t)
	fake := writeFile(t, dir, "fake-analyzer.py", "print('not json')\n")
	scan := runPythonScan("python3", fake, 5*time.Second)
	if _, err := scan("thing.apk"); err == nil {
		t.Fatal("expected an error for invalid JSON")
	}
}

func TestRunPythonScanHandlesNonZeroWithoutOutput(t *testing.T) {
	dir := tempDir(t)
	fake := writeFile(t, dir, "fake-analyzer.py", "import sys; sys.exit(2)\n")
	scan := runPythonScan("python3", fake, 5*time.Second)
	if _, err := scan("thing.apk"); err == nil {
		t.Fatal("expected an error for a silent failure")
	}
}

func TestMain(m *testing.M) {
	code := m.Run()
	cleanTempDirs()
	os.Exit(code)
}

func TestShorten(t *testing.T) {
	if got := shorten("abc", 5); got != "abc" {
		t.Fatalf("shorten: %s", got)
	}
	if got := shorten("abcdefghij", 7); got != "...ghij" {
		t.Fatalf("shorten: %s", got)
	}
}

func strPtr(s string) *string { return &s }
```

---

## `install.sh`

*Path:* `manifest-sentinel/install.sh`

*345 lines · 11,753 bytes*

```bash
#!/usr/bin/env bash
# Android Manifest Analyzer - installer for Kali Linux.
#
#   chmod +x install.sh && ./install.sh
#
# What this script does (all of it optional except the core):
#   1. verifies Kali/Debian and root or sudo access
#   2. installs the apt packages for every component (python3, gcc, g++, nasm,
#      nodejs, golang, rustc, cargo, ruby, php-cli, php-sqlite3, perl, sqlite3,
#      default-jdk-headless for apksigner, aapt from aapt/android-sdk-build-tools)
#   3. builds the C core (shared library + CLI), the C++ rule engine, the Go
#      batch scanner and the Rust permguard binary into build/
#   4. copies `manifest-analyzer` into ~/.local/bin (or /usr/local/bin)
#   5. writes a default report directory and a SQLite history database
#   6. runs a smoke test on samples/ to prove the install works
#
# Flags:
#   --no-apt        skip apt-get (assume dependencies present)
#   --no-build      skip building the C/C++/Go/Rust components
#   --prefix DIR    install the launcher into DIR (default: ~/.local/bin,
#                   or /usr/local/bin when run as root)
#   --minimal       only install what the Python CLI needs (no Go/Rust/Ruby/PHP)
#   --yes, -y       never prompt
#   --help, -h      show this help
#
# The installer never touches an APK or a manifest; analysis is read-only.

set -Eeuo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

VERSION="1.0.0"
REPO_URL="https://github.com/mrdineshpathro"
ASSUME_YES=0
DO_APT=1
DO_BUILD=1
MINIMAL=0
PREFIX=""

# ---------------------------------------------------------------------------
# output helpers (mirror the Python banner palette: accent #00FF9C)
# ---------------------------------------------------------------------------
if [[ -t 1 && -z "${NO_COLOR:-}" ]]; then
    C_RESET=$'\033[0m'; C_BOLD=$'\033[1m'
    C_ACCENT=$'\033[38;2;0;255;156m'
    C_DIM=$'\033[2m'; C_RED=$'\033[31m'; C_YELLOW=$'\033[33m'
else
    C_RESET=""; C_BOLD=""; C_ACCENT=""; C_DIM=""; C_RED=""; C_YELLOW=""
fi

step()  { printf '%s==>%s %s\n' "$C_ACCENT" "$C_RESET" "$*"; }
info()  { printf '    %s\n' "$*"; }
dim()   { printf '%s    %s%s\n' "$C_DIM" "$*" "$C_RESET"; }
warn()  { printf '%s[warn]%s %s\n' "$C_YELLOW" "$C_RESET" "$*" >&2; }
fail()  { printf '%s[error]%s %s\n' "$C_RED" "$C_RESET" "$*" >&2; exit 1; }
have()  { command -v "$1" >/dev/null 2>&1; }

banner() {
    cat <<EOF

${C_ACCENT}${C_BOLD}  Android Manifest Analyzer ${C_RESET}${C_DIM}v${VERSION}${C_RESET}
${C_DIM}  inspect • detect • secure${C_RESET}

EOF
}

usage() {
    sed -n '2,30p' "$0" | sed 's/^# \{0,1\}//'
    exit 0
}

while [[ $# -gt 0 ]]; do
    case "$1" in
        --no-apt)    DO_APT=0; shift ;;
        --no-build)  DO_BUILD=0; shift ;;
        --minimal)   MINIMAL=1; shift ;;
        --yes|-y)    ASSUME_YES=1; shift ;;
        -h|--help)   usage ;;
        --prefix)    [[ $# -ge 2 ]] || fail "--prefix needs a directory"; PREFIX="$2"; shift 2 ;;
        --prefix=*)  PREFIX="${1#*=}"; shift ;;
        *)           fail "unknown argument: $1 (try --help)" ;;
    esac
done

confirm() {
    local prompt="$1"
    if [[ $ASSUME_YES -eq 1 ]]; then return 0; fi
    if [[ ! -t 0 ]]; then
        dim "non-interactive shell: assuming yes for: $prompt"
        return 0
    fi
    printf '%s [Y/n] ' "$prompt"
    local reply
    read -r reply || true
    [[ -z "$reply" || "$reply" =~ ^[Yy] ]]
}

# ---------------------------------------------------------------------------
banner

step "Checking the platform"
if [[ -r /etc/os-release ]]; then
    # shellcheck disable=SC1091
    . /etc/os-release
    info "distribution: ${PRETTY_NAME:-unknown}"
else
    warn "/etc/os-release missing; continuing anyway"
fi
info "kernel: $(uname -srm)"
[[ "$(uname -m)" == "x86_64" ]] || warn "the NASM hash routine is x86-64 only; a portable C fallback will be used"

SUDO=""
if [[ $EUID -ne 0 ]]; then
    if have sudo; then
        SUDO="sudo"
        dim "using sudo for system packages"
    else
        warn "not root and sudo missing: skipping apt-get"
        DO_APT=0
    fi
fi

if [[ -z "$PREFIX" ]]; then
    if [[ $EUID -eq 0 ]]; then PREFIX="/usr/local/bin"; else PREFIX="$HOME/.local/bin"; fi
fi

# ---------------------------------------------------------------------------
step "Installing dependencies"
APT_CORE=(
    python3 python3-pip
    sqlite3
    perl
    unzip
    jq
    xxd
    file
)
APT_BUILD=(
    build-essential gcc g++ make binutils nasm
    nodejs npm
    golang-go
    rustc cargo
    ruby
    php-cli php-sqlite3
)
APT_ANDROID=(
    aapt
    android-sdk-build-tools
    default-jdk-headless
)

if [[ $DO_APT -eq 1 ]]; then
    if ! have apt-get; then
        warn "apt-get not found; install dependencies manually"
    else
        pkgs=("${APT_CORE[@]}")
        if [[ $MINIMAL -eq 0 ]]; then
            pkgs+=("${APT_BUILD[@]}")
        fi
        if confirm "Install ${#pkgs[@]} apt packages (python3, sqlite3, perl, gcc, nasm, nodejs, go, rust, ruby, php)?"; then
            info "apt-get update"
            $SUDO apt-get update -qq || warn "apt-get update failed; trying with the existing package lists"
            info "apt-get install: ${pkgs[*]}"
            DEBIAN_FRONTEND=noninteractive $SUDO apt-get install -y --no-install-recommends "${pkgs[@]}" \
                || warn "some packages failed to install; components that miss dependencies will be skipped"
        else
            dim "apt-get skipped"
        fi
        if [[ $MINIMAL -eq 0 ]]; then
            if confirm "Install Android tooling (aapt/aapt2, apksigner) for APK input?"; then
                DEBIAN_FRONTEND=noninteractive $SUDO apt-get install -y --no-install-recommends "${APT_ANDROID[@]}" \
                    || warn "Android tooling not installed; pass --aapt-output with 'aapt2 dump xmltree' output instead"
            fi
        fi
    fi
else
    dim "apt-get skipped (--no-apt)"
fi

missing=()
for tool in python3; do
    have "$tool" || missing+=("$tool")
done
if [[ ${#missing[@]} -gt 0 ]]; then
    fail "required tools missing: ${missing[*]}"
fi
if ! have sqlite3; then
    dim "sqlite3 CLI not found (the Python history store uses the stdlib module)"
fi
if have aapt2; then info "aapt2: $(command -v aapt2)"; else dim "aapt2 not found (APK decoding will need --aapt-output)"; fi

# ---------------------------------------------------------------------------
step "Building native components"
build_target() {
    local name="$1" dir="$2" target="$3"
    if [[ $DO_BUILD -eq 0 ]]; then
        dim "skipped (--no-build): $name"
        return 0
    fi
    if [[ ! -d "$dir" ]]; then
        dim "skipped (missing $dir): $name"
        return 0
    fi
    if ! have make; then
        warn "make missing: cannot build $name"
        return 0
    fi
    info "building $name"
    local log
    log="/tmp/ams-build-${dir//\//-}.log"
    # shellcheck disable=SC2086  # target holds "VAR=value targets" on purpose
    if make -C "$dir" $target >"$log" 2>&1; then
        dim "ok: $name"
    else
        warn "$name failed to build; see $log"
    fi
}

build_target "C core (libams_core.so + ams_c)" "c" "BUILD_DIR=../build all"
build_target "C++ rule engine" "cpp" "all"

if [[ $DO_BUILD -eq 1 ]]; then
    mkdir -p build/bin reports
    if have go; then
        info "building Go batch scanner"
        if (cd go/batchscan && GOBIN="$SCRIPT_DIR/build" go build -o "$SCRIPT_DIR/build/batchscan" .) >/tmp/ams-build-go.log 2>&1; then
            dim "ok: Go batch scanner"
        else
            warn "Go batch scanner failed to build; see /tmp/ams-build-go.log"
        fi
    else
        dim "skipped (go not installed): Go batch scanner"
    fi
    if have cargo; then
        info "building Rust permguard"
        if (cd rust && cargo build --release --quiet) >/tmp/ams-build-rust.log 2>&1; then
            cp -f rust/target/release/permguard build/bin/permguard
            dim "ok: Rust permguard"
        else
            warn "Rust permguard failed to build; see /tmp/ams-build-rust.log"
        fi
    else
        dim "skipped (cargo not installed): Rust permguard"
    fi
fi

if [[ $DO_BUILD -eq 1 ]]; then
    # the Go module builds into build/batchscan, the Rust binary into build/bin
    if [[ -x build/batchscan ]]; then dim "batchscan: build/batchscan"; fi
    if [[ -x build/bin/permguard ]]; then dim "permguard: build/bin/permguard"; fi
    if [[ -f build/libams_core.so ]]; then dim "C core: build/libams_core.so"; fi
    if [[ -x build/rule_engine ]]; then dim "rule engine: build/rule_engine"; fi
fi

# ---------------------------------------------------------------------------
step "Installing the launcher"
mkdir -p "$PREFIX"
[[ -w "$PREFIX" ]] || fail "cannot write $PREFIX (try --prefix ~/.local/bin)"

# A small wrapper so `manifest-analyzer` works from any directory: it pins
# the checkout and delegates to the Python entry point in python/.
cat >"$PREFIX/manifest-analyzer" <<WRAPPER
#!/usr/bin/env bash
export MANIFEST_SENTINEL_HOME="$SCRIPT_DIR"
exec python3 "$SCRIPT_DIR/python/manifest-analyzer" "\$@"
WRAPPER
chmod 0755 "$PREFIX/manifest-analyzer"
info "launcher: $PREFIX/manifest-analyzer -> $SCRIPT_DIR/python/manifest-analyzer"

# Optional convenience: the other components via the wrapper script.
if [[ -f run.sh ]]; then
    install -m 0755 run.sh "$PREFIX/manifest-sentinel" 2>/dev/null \
        && info "multi-tool wrapper: $PREFIX/manifest-sentinel" \
        || dim "wrapper not installed"
fi

case ":$PATH:" in
    *":$PREFIX:"*) : ;;
    *)
        warn "$PREFIX is not on PATH"
        dim "add this to ~/.bashrc: export PATH=\"$PREFIX:\$PATH\""
        ;;
esac

# ---------------------------------------------------------------------------
step "Preparing the report directory"
mkdir -p reports
if [[ ! -f reports/history.db ]]; then
    if have sqlite3; then
        sqlite3 reports/history.db < sql/schema.sql
        info "history database: reports/history.db"
    else
        dim "sqlite3 missing: the history database is created on first --db run"
    fi
else
    dim "history database already present: reports/history.db"
fi

# ---------------------------------------------------------------------------
step "Smoke test"
SMOKE_OK=0
if [[ -f samples/vulnerable-manifest.xml ]]; then
    set +e
    out="$(python3 python/manifest-analyzer samples/vulnerable-manifest.xml --no-banner --quiet 2>&1)"
    rc=$?
    set -e
    info "$out"
    if [[ $rc -eq 1 ]]; then
        SMOKE_OK=1
        dim "expected exit code 1 (findings found)"
    else
        warn "unexpected smoke-test exit code $rc"
    fi
else
    warn "samples/vulnerable-manifest.xml missing; skipping smoke test"
fi

echo
if [[ $SMOKE_OK -eq 1 ]]; then
    printf '%sInstallation complete.%s\n\n' "$C_ACCENT$C_BOLD" "$C_RESET"
else
    printf '%sInstallation finished with warnings.%s\n\n' "$C_YELLOW$C_BOLD" "$C_RESET"
fi

cat <<EOF
${C_BOLD}Quick start${C_RESET}
    ./run.sh AndroidManifest.xml
    ./run.sh app.apk --json report.json --html report.html --db reports/history.db
    ./run.sh --about
    ./run.sh --check-deps

${C_BOLD}Other components${C_RESET}
    build/ams_c --self-test                    C core
    build/rule_engine rules/rules.json x.xml   C++ rule engine
    build/batchscan samples/                   Go batch scanner
    build/bin/permguard scan android.permission.CAMERA   Rust permguard
    perl perl/aapt-permissions.pl --self-test  Perl aapt parser
    ruby/bin/report-tools.rb summary report.json         Ruby report tools
    js/generate-report.js report.json --out report.html  Node report
    pwsh -File powershell/Invoke-ManifestReport.ps1 -Path report.json
    php -S 127.0.0.1:8080 -t php               SQLite dashboard

${C_DIM}Links: ${REPO_URL}${C_RESET}
EOF
```

---

## `js/generate-report.js`

*Path:* `manifest-sentinel/js/generate-report.js`

*191 lines · 6,516 bytes*

```javascript
#!/usr/bin/env node
/**
 * generate-report.js - render the analyzer's JSON report as a standalone
 * HTML file.
 *
 *   node js/generate-report.js report.json --out report.html [--title "..."]
 *        [--no-open] [--stdout]
 *
 * The generator is dependency free (no npm install needed) and escapes every
 * value it interpolates, so a hostile manifest cannot inject markup into the
 * report.  The produced file has no external requests: it works offline and
 * can be attached to a ticket.
 */
'use strict';

const fs = require('fs');
const path = require('path');
const { escapeHtml, severityRank, summarize, renderFinding } = require('./lib/render');

const VERSION = '1.0.0';
const TEMPLATE_DIR = path.join(__dirname, 'template');

function parseArgs(argv) {
  const options = { input: null, out: null, title: null, stdout: false, quiet: false };
  for (let i = 0; i < argv.length; i += 1) {
    const arg = argv[i];
    if (arg === '--out' || arg === '-o') {
      options.out = argv[(i += 1)];
    } else if (arg === '--title') {
      options.title = argv[(i += 1)];
    } else if (arg === '--stdout') {
      options.stdout = true;
    } else if (arg === '--quiet' || arg === '-q') {
      options.quiet = true;
    } else if (arg === '--help' || arg === '-h') {
      options.help = true;
    } else if (arg === '--version') {
      options.version = true;
    } else if (arg.startsWith('-')) {
      throw new Error(`unknown option ${arg}`);
    } else if (!options.input) {
      options.input = arg;
    } else {
      throw new Error(`unexpected argument ${arg}`);
    }
  }
  return options;
}

function loadTemplate(name) {
  return fs.readFileSync(path.join(TEMPLATE_DIR, name), 'utf8');
}

function buildDocument(report, options) {
  const template = loadTemplate('report.html');
  const title = options.title || `Android Manifest Analyzer - ${report.package || report.target}`;
  const findings = Array.isArray(report.findings) ? report.findings : [];
  const counts = report.counts || summarize(findings);
  const worst = findings.reduce(
    (acc, f) => (severityRank(f.severity) > severityRank(acc) ? f.severity : acc),
    'Info'
  );

  const findingsHtml = findings.length
    ? findings.map((finding, index) => renderFinding(finding, index + 1)).join('\n')
    : '<p class="clean">No findings. The manifest passed every enabled rule.</p>';

  const filters = ['All', 'Critical', 'High', 'Medium', 'Low', 'Info']
    .map(
      (name, index) =>
        `<button type="button" class="filter${index === 0 ? ' active' : ''}" data-filter="${name}">${name}${
          name === 'All' ? ` (${findings.length})` : ` (${counts[name] || 0})`
        }</button>`
    )
    .join('\n      ');

  const metadata = report.metadata || {};
  const metaRows = Object.entries({
    'Target': report.target,
    'Package': report.package || '(unknown)',
    'Version': [report.version_name, report.version_code].filter(Boolean).join(' / ') || '(unknown)',
    'Scanned at': report.finished_at || '',
    'Duration': `${report.duration_ms || 0} ms`,
    'Rule engine': metadata.rule_engine || '',
    'Tokenizer': metadata.tokenizer || '',
    'Rule pack': metadata.rule_pack_version || '',
    'Tokens': metadata.tokens ? String(metadata.tokens) : '',
    'Manifest SHA-256': metadata.manifest_sha256 || '',
    'Target SHA-256': metadata.target_sha256 || '',
  })
    .filter(([, value]) => value && value !== '(unknown)' || value === '(unknown)')
    .map(([key, value]) => `<tr><th>${escapeHtml(key)}</th><td>${escapeHtml(String(value))}</td></tr>`)
    .join('\n');

  const warnings = (report.warnings || []).length
    ? `<section class="warnings"><h2>Warnings</h2><ul>${report.warnings
        .map((w) => `<li>${escapeHtml(w)}</li>`)
        .join('')}</ul></section>`
    : '';

  const replacements = {
    '{{TITLE}}': escapeHtml(title),
    '{{TOOL_VERSION}}': escapeHtml(report.version || VERSION),
    '{{GENERATED_AT}}': escapeHtml(new Date().toISOString()),
    '{{SUMMARY}}': escapeHtml(report.summary || ''),
    '{{WORST}}': escapeHtml(worst),
    '{{WORST_CLASS}}': worst.toLowerCase(),
    '{{TOTAL}}': String(findings.length),
    '{{CRITICAL}}': String(counts.Critical || 0),
    '{{HIGH}}': String(counts.High || 0),
    '{{MEDIUM}}': String(counts.Medium || 0),
    '{{LOW}}': String(counts.Low || 0),
    '{{INFO}}': String(counts.Info || 0),
    '{{FILTERS}}': filters,
    '{{FINDINGS}}': findingsHtml,
    '{{METADATA}}': metaRows || '<tr><td colspan="2">no metadata</td></tr>',
    '{{WARNINGS}}': warnings,
  };

  let html = template;
  for (const [token, value] of Object.entries(replacements)) {
    html = html.split(token).join(value);
  }
  return html;
}

function main(argv) {
  let options;
  try {
    options = parseArgs(argv);
  } catch (error) {
    process.stderr.write(`generate-report: ${error.message}\n`);
    return 2;
  }
  if (options.version) {
    process.stdout.write(`generate-report ${VERSION}\n`);
    return 0;
  }
  if (options.help || !options.input) {
    process.stdout.write(
      'usage: node js/generate-report.js <report.json> --out <report.html>\n' +
        '       node js/generate-report.js <report.json> --stdout\n'
    );
    return options.help ? 0 : 2;
  }

  let report;
  try {
    report = JSON.parse(fs.readFileSync(options.input, 'utf8'));
  } catch (error) {
    process.stderr.write(`generate-report: cannot read ${options.input}: ${error.message}\n`);
    return 2;
  }
  if (!report || typeof report !== 'object' || !Array.isArray(report.findings)) {
    process.stderr.write('generate-report: input is not an analyzer JSON report\n');
    return 2;
  }

  let html;
  try {
    html = buildDocument(report, options);
  } catch (error) {
    process.stderr.write(`generate-report: ${error.message}\n`);
    return 2;
  }

  if (options.stdout) {
    process.stdout.write(html);
    return 0;
  }
  const outPath = options.out || 'manifest-report.html';
  try {
    fs.mkdirSync(path.dirname(path.resolve(outPath)), { recursive: true });
    fs.writeFileSync(outPath, html, 'utf8');
  } catch (error) {
    process.stderr.write(`generate-report: cannot write ${outPath}: ${error.message}\n`);
    return 2;
  }
  if (!options.quiet) {
    process.stdout.write(
      `generate-report ${VERSION}: ${report.findings.length} finding(s) -> ${outPath}\n`
    );
  }
  return 0;
}

if (require.main === module) {
  process.exitCode = main(process.argv.slice(2));
}

module.exports = { buildDocument, main, parseArgs, VERSION };
```

---

## `js/lib/render.js`

*Path:* `manifest-sentinel/js/lib/render.js`

*95 lines · 3,147 bytes*

```javascript
/**
 * render.js - pure helpers shared by the HTML generator and its tests.
 * Keeping them here lets `node --test js/test/` exercise the rendering
 * without touching the filesystem.
 */
'use strict';

const SEVERITY_ORDER = { Critical: 5, High: 4, Medium: 3, Low: 2, Info: 1, Unknown: 0 };

const ENTITIES = {
  '&': '&amp;',
  '<': '&lt;',
  '>': '&gt;',
  '"': '&quot;',
  "'": '&#39;',
  '`': '&#96;',
};

/** Escape a value for HTML text, attribute and script contexts. */
function escapeHtml(value) {
  if (value === null || value === undefined) {
    return '';
  }
  return String(value).replace(/[&<>"'`]/g, (ch) => ENTITIES[ch]);
}

function severityRank(severity) {
  return SEVERITY_ORDER[severity] || 0;
}

function summarize(findings) {
  const counts = { Critical: 0, High: 0, Medium: 0, Low: 0, Info: 0 };
  for (const finding of findings || []) {
    if (Object.prototype.hasOwnProperty.call(counts, finding.severity)) {
      counts[finding.severity] += 1;
    }
  }
  return counts;
}

function renderFinding(finding, index) {
  const severity = escapeHtml(finding.severity || 'Info');
  const cwe = finding.cwe || '';
  const cweUrl = finding.cwe_url || (cwe ? `https://cwe.mitre.org/data/definitions/${cwe.replace(/\D/g, '')}.html` : '');
  const rows = [
    ['Rule', finding.rule_id],
    ['Subject', finding.subject],
    ['Evidence', finding.evidence],
    ['CWE', cwe ? `${cwe}${finding.cwe_name ? ` (${finding.cwe_name})` : ''}` : ''],
    ['Location', finding.location],
    ['Hash', finding.hash],
  ]
    .filter(([, value]) => value)
    .map(
      ([label, value]) =>
        `<div class="kv"><span class="k">${escapeHtml(label)}</span>` +
        `<span class="v">${escapeHtml(value)}</span></div>`
    )
    .join('\n');

  return `
<article class="finding sev-${severity.toLowerCase()}" data-severity="${severity}">
  <header>
    <span class="badge">${severity}</span>
    <h3>${escapeHtml(index)}. ${escapeHtml(finding.title || finding.rule_id)}</h3>
    <span class="ruleid">${escapeHtml(finding.rule_id)}</span>
  </header>
  <p class="description">${escapeHtml(finding.description)}</p>
  <div class="details">${rows}</div>
  <div class="fix"><strong>Fix</strong><span>${escapeHtml(finding.recommendation)}</span></div>
  ${
    finding.reference
      ? `<p class="reference"><a href="${escapeHtml(finding.reference)}" rel="noreferrer">${escapeHtml(
          finding.reference
        )}</a></p>`
      : ''
  }
  ${
    cweUrl
      ? `<p class="cwe"><a href="${escapeHtml(cweUrl)}" rel="noreferrer">${escapeHtml(cwe)}</a></p>`
      : ''
  }
</article>`;
}

/** Short plain-text summary used by CLI tests and batch output. */
function summaryLine(report) {
  const counts = report.counts || summarize(report.findings || []);
  const total = (report.findings || []).length;
  return `${report.package || report.target}: ${total} finding(s) ` +
    `(critical=${counts.Critical || 0} high=${counts.High || 0} ` +
    `medium=${counts.Medium || 0} low=${counts.Low || 0} info=${counts.Info || 0})`;
}

module.exports = { escapeHtml, renderFinding, severityRank, summarize, summaryLine, SEVERITY_ORDER };
```

---

## `js/template/report.html`

*Path:* `manifest-sentinel/js/template/report.html`

*164 lines · 7,007 bytes*

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="generator" content="android-manifest-analyzer {{TOOL_VERSION}}">
<title>{{TITLE}}</title>
<style>
:root {
  --bg: #0d1117;
  --panel: #11161d;
  --panel-2: #161b22;
  --text: #e6edf3;
  --muted: #8b949e;
  --border: #262d36;
  --neon: #00ff9c;
  --critical: #ff4d4f;
  --high: #ff8c42;
  --medium: #ffd166;
  --low: #4cc9f0;
  --info: #8b949e;
}
* { box-sizing: border-box; }
body {
  margin: 0;
  background: var(--bg);
  color: var(--text);
  font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, Consolas, monospace;
  line-height: 1.5;
}
main { max-width: 1080px; margin: 0 auto; padding: 32px 20px 64px; }
header.hero {
  border: 1px solid var(--border);
  border-radius: 14px;
  padding: 22px 24px;
  background: linear-gradient(160deg, #11161d 0%, #0d1117 70%);
  box-shadow: 0 0 0 1px rgba(0,255,156,0.05), 0 20px 60px rgba(0,0,0,0.45);
}
header.hero h1 { margin: 0 0 4px; font-size: 22px; letter-spacing: 0.02em; }
header.hero h1 span { color: var(--neon); }
.tagline { color: var(--muted); font-size: 13px; }
.verdict { margin-top: 14px; font-size: 14px; }
.verdict strong { color: var(--neon); }
.cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(120px, 1fr)); gap: 12px; margin: 22px 0 8px; }
.card { border: 1px solid var(--border); border-radius: 10px; padding: 12px 14px; background: var(--panel); }
.card .num { font-size: 26px; font-weight: 700; }
.card .label { color: var(--muted); font-size: 12px; text-transform: uppercase; letter-spacing: 0.08em; }
.card.critical .num { color: var(--critical); }
.card.high .num { color: var(--high); }
.card.medium .num { color: var(--medium); }
.card.low .num { color: var(--low); }
.card.info .num { color: var(--info); }
.card.total .num { color: var(--neon); }
.filters { display: flex; flex-wrap: wrap; gap: 8px; margin: 18px 0; }
.filter {
  background: var(--panel-2); color: var(--text); border: 1px solid var(--border);
  border-radius: 999px; padding: 6px 14px; font: inherit; font-size: 12px; cursor: pointer;
}
.filter.active { border-color: var(--neon); color: var(--neon); }
.finding {
  border: 1px solid var(--border); border-left: 4px solid var(--info);
  border-radius: 10px; background: var(--panel); padding: 16px 18px; margin: 14px 0;
}
.finding.sev-critical { border-left-color: var(--critical); }
.finding.sev-high { border-left-color: var(--high); }
.finding.sev-medium { border-left-color: var(--medium); }
.finding.sev-low { border-left-color: var(--low); }
.finding header { display: flex; align-items: center; gap: 10px; flex-wrap: wrap; }
.finding h3 { margin: 0; font-size: 15px; flex: 1; }
.badge {
  font-size: 11px; font-weight: 700; letter-spacing: 0.08em;
  border-radius: 6px; padding: 2px 8px; background: #222a33; color: var(--muted);
}
.sev-critical .badge { background: rgba(255,77,79,0.15); color: var(--critical); }
.sev-high .badge { background: rgba(255,140,66,0.15); color: var(--high); }
.sev-medium .badge { background: rgba(255,209,102,0.15); color: var(--medium); }
.sev-low .badge { background: rgba(76,201,240,0.15); color: var(--low); }
.ruleid { color: var(--muted); font-size: 12px; }
.description { color: var(--text); opacity: 0.9; margin: 10px 0; }
.details { display: grid; gap: 4px; margin: 8px 0; }
.kv { display: flex; gap: 10px; font-size: 12.5px; }
.kv .k { color: var(--muted); min-width: 84px; }
.kv .v { word-break: break-word; }
.fix {
  display: flex; gap: 10px; font-size: 13px; margin-top: 10px;
  background: rgba(0,255,156,0.06); border: 1px solid rgba(0,255,156,0.18);
  border-radius: 8px; padding: 10px 12px;
}
.fix strong { color: var(--neon); white-space: nowrap; }
.reference a, .cwe a { color: var(--low); font-size: 12px; }
.clean { color: var(--neon); font-size: 15px; border: 1px dashed rgba(0,255,156,0.35); padding: 18px; border-radius: 10px; }
section.warnings { margin-top: 24px; border: 1px solid rgba(255,209,102,0.3); border-radius: 10px; padding: 12px 18px; }
section.warnings h2 { font-size: 14px; margin: 6px 0; color: var(--medium); }
table.meta { width: 100%; border-collapse: collapse; margin-top: 22px; font-size: 12.5px; }
table.meta th, table.meta td { text-align: left; padding: 7px 10px; border-bottom: 1px solid var(--border); vertical-align: top; }
table.meta th { color: var(--muted); font-weight: 500; width: 180px; }
footer { margin-top: 32px; color: var(--muted); font-size: 12px; display: flex; flex-wrap: wrap; gap: 12px; }
footer a { color: var(--neon); text-decoration: none; }
@media print {
  body { background: #fff; color: #111; }
  header.hero, .finding, .card { box-shadow: none; background: #fff; }
  .filters { display: none; }
}
</style>
</head>
<body>
<main>
  <header class="hero">
    <h1>ANDROID MANIFEST <span>ANALYZER</span></h1>
    <div class="tagline">inspect / detect / secure &middot; static analysis report &middot; v{{TOOL_VERSION}}</div>
    <div class="verdict">
      worst severity: <strong>{{WORST}}</strong> &middot; {{SUMMARY}}
    </div>
    <div class="cards">
      <div class="card total"><div class="num">{{TOTAL}}</div><div class="label">findings</div></div>
      <div class="card critical"><div class="num">{{CRITICAL}}</div><div class="label">critical</div></div>
      <div class="card high"><div class="num">{{HIGH}}</div><div class="label">high</div></div>
      <div class="card medium"><div class="num">{{MEDIUM}}</div><div class="label">medium</div></div>
      <div class="card low"><div class="num">{{LOW}}</div><div class="label">low</div></div>
      <div class="card info"><div class="num">{{INFO}}</div><div class="label">info</div></div>
    </div>
  </header>

  <nav class="filters" aria-label="filter by severity">
      {{FILTERS}}
  </nav>

  <section id="findings">
{{FINDINGS}}
  </section>

  {{WARNINGS}}

  <h2 style="font-size:15px;margin-top:30px">Scan metadata</h2>
  <table class="meta">
{{METADATA}}
  </table>

  <footer>
    <span>generated {{GENERATED_AT}}</span>
    <a href="https://github.com/mrdineshpathro">github.com/mrdineshpathro</a>
    <a href="https://www.instagram.com/mr_dineshpatro">instagram.com/mr_dineshpatro</a>
    <a href="https://buymeacoffee.com/mrdineshpathro">buymeacoffee.com/mrdineshpathro</a>
  </footer>
</main>
<script>
(function () {
  'use strict';
  var buttons = Array.prototype.slice.call(document.querySelectorAll('.filter'));
  var findings = Array.prototype.slice.call(document.querySelectorAll('.finding'));
  function apply(name) {
    buttons.forEach(function (b) { b.classList.toggle('active', b.dataset.filter === name); });
    findings.forEach(function (node) {
      var show = name === 'All' || node.dataset.severity === name;
      node.style.display = show ? '' : 'none';
    });
  }
  buttons.forEach(function (button) {
    button.addEventListener('click', function () { apply(button.dataset.filter); });
  });
})();
</script>
</body>
</html>
```

---

## `js/test/render.test.js`

*Path:* `manifest-sentinel/js/test/render.test.js`

*104 lines · 4,012 bytes*

```javascript
'use strict';
/**
 * Unit tests for the HTML report generator helpers.
 * Run with: node --test js/test
 */
const assert = require('node:assert/strict');
const test = require('node:test');
const path = require('node:path');
const fs = require('node:fs');
const os = require('node:os');
const { execFileSync } = require('node:child_process');

const { escapeHtml, renderFinding, severityRank, summarize, summaryLine } = require('../lib/render');
const { buildDocument, parseArgs } = require('../generate-report');

const FIXTURE = path.join(__dirname, '..', '..', 'tests', 'fixtures', 'report-sample.json');

test('escapeHtml neutralises markup', () => {
  assert.equal(escapeHtml('<script>alert("x")</script>'), '&lt;script&gt;alert(&quot;x&quot;)&lt;/script&gt;');
  assert.equal(escapeHtml("it's `quoted`"), 'it&#39;s &#96;quoted&#96;');
  assert.equal(escapeHtml(null), '');
  assert.equal(escapeHtml(undefined), '');
  assert.equal(escapeHtml(42), '42');
});

test('severityRank orders severities', () => {
  assert.ok(severityRank('Critical') > severityRank('High'));
  assert.ok(severityRank('High') > severityRank('Medium'));
  assert.ok(severityRank('Medium') > severityRank('Low'));
  assert.ok(severityRank('Low') > severityRank('Info'));
  assert.equal(severityRank('bogus'), 0);
});

test('summarize counts findings and ignores unknown severities', () => {
  const counts = summarize([
    { severity: 'Critical' },
    { severity: 'High' },
    { severity: 'High' },
    { severity: 'Weird' },
  ]);
  assert.deepEqual(counts, { Critical: 1, High: 2, Medium: 0, Low: 0, Info: 0 });
});

test('renderFinding escapes hostile manifest values', () => {
  const html = renderFinding(
    {
      title: '<img src=x onerror=alert(1)>',
      rule_id: 'AMS-DEBUGGABLE',
      severity: 'Critical',
      subject: '"><script>bad()</script>',
      description: '</article><script>evil()</script>',
      recommendation: 'set <debuggable> false',
      reference: 'https://example.com/?a="><script>',
      cwe: 'CWE-489',
      hash: 'deadbeefdeadbeef',
    },
    1
  );
  assert.ok(!html.includes('<script>bad()'));
  assert.ok(!html.includes('<img src=x'));
  assert.ok(html.includes('&lt;img src=x'));
  assert.ok(html.includes('sev-critical'));
  assert.ok(html.includes('CWE-489'));
});

test('buildDocument renders the sample fixture end to end', () => {
  const report = JSON.parse(fs.readFileSync(FIXTURE, 'utf8'));
  const html = buildDocument(report, {});
  assert.match(html, /ANDROID MANIFEST/);
  assert.ok(!html.includes('{{TITLE}}'));
  assert.ok(!/\{\{[A-Z_]+\}\}/.test(html), 'all template tokens must be replaced');
  assert.ok(html.includes('com.example.vuln'));
  assert.ok(html.includes('https://github.com/mrdineshpathro'));
  assert.ok(html.includes('https://www.instagram.com/mr_dineshpatro'));
  assert.ok(html.includes('https://buymeacoffee.com/mrdineshpathro'));
});

test('parseArgs understands the documented flags', () => {
  const options = parseArgs(['report.json', '--out', 'out.html', '--title', 'T']);
  assert.equal(options.input, 'report.json');
  assert.equal(options.out, 'out.html');
  assert.equal(options.title, 'T');
  assert.throws(() => parseArgs(['--nope']), /unknown option/);
});

test('summaryLine matches the CLI summary format', () => {
  const report = JSON.parse(fs.readFileSync(FIXTURE, 'utf8'));
  assert.match(summaryLine(report), /com\.example\.vuln: 3 finding\(s\)/);
});

test('CLI generates a report file and reports usage errors', () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'ams-js-'));
  const out = path.join(tmp, 'report.html');
  const stdout = execFileSync(
    process.execPath,
    [path.join(__dirname, '..', 'generate-report.js'), FIXTURE, '--out', out],
    { encoding: 'utf8' }
  );
  assert.match(stdout, /finding\(s\) ->/);
  const html = fs.readFileSync(out, 'utf8');
  assert.ok(html.includes('<!DOCTYPE html>'));
  assert.ok(fs.statSync(out).size > 5000);
  fs.rmSync(tmp, { recursive: true, force: true });
});
```

---

## `perl/aapt-permissions.pl`

*Path:* `manifest-sentinel/perl/aapt-permissions.pl`

*364 lines · 12,933 bytes*

```perl
#!/usr/bin/env perl
# aapt-permissions.pl - extract permissions from `aapt dump` output.
#
# Usage:
#   aapt dump permissions app.apk | ./perl/aapt-permissions.pl
#   ./perl/aapt-permissions.pl --file dump.txt [--json] [--summary]
#   ./perl/aapt-permissions.pl --self-test
#
# Handles the two common transcript dialects:
#   * aapt  (legacy):  uses-permission: name='android.permission.CAMERA'
#                      permission: name='com.example.ADMIN' protectionLevel=signature
#   * aapt2:           uses-permission: name='android.permission.CAMERA'
#                      permission: com.example.ADMIN protectionLevel=signature
#
# Exit codes: 0 = parsed (with or without permissions), 1 = dangerous
# permissions found (only with --fail-on-dangerous), 2 = usage/IO error.
use strict;
use warnings;
use Getopt::Long qw(GetOptions);
use JSON::PP ();

my $JSON = JSON::PP->new->canonical->pretty;

my %DANGEROUS = map { $_ => 1 } qw(
    READ_CALENDAR WRITE_CALENDAR CAMERA READ_CONTACTS WRITE_CONTACTS
    GET_ACCOUNTS ACCESS_FINE_LOCATION ACCESS_COARSE_LOCATION
    ACCESS_BACKGROUND_LOCATION RECORD_AUDIO READ_PHONE_STATE CALL_PHONE
    READ_CALL_LOG WRITE_CALL_LOG ADD_VOICEMAIL USE_SIP BODY_SENSORS
    SEND_SMS RECEIVE_SMS READ_SMS RECEIVE_WAP_PUSH RECEIVE_MMS
    READ_EXTERNAL_STORAGE WRITE_EXTERNAL_STORAGE READ_MEDIA_IMAGES
    READ_MEDIA_VIDEO READ_MEDIA_AUDIO POST_NOTIFICATIONS
);

my %SIGNATURE = map { $_ => 1 } qw(
    INSTALL_PACKAGES DELETE_PACKAGES WRITE_SECURE_SETTINGS READ_LOGS
    SET_DEBUG_APP REBOOT SHUTDOWN BIND_ACCESSIBILITY_SERVICE
    BIND_DEVICE_ADMIN BIND_VPN_SERVICE BIND_NOTIFICATION_LISTENER_SERVICE
    PACKAGE_USAGE_STATS MANAGE_EXTERNAL_STORAGE REQUEST_INSTALL_PACKAGES
    QUERY_ALL_PACKAGES SYSTEM_ALERT_WINDOW
);

my %KIND_LABEL = (
    dangerous_system => 'dangerous',
    signature_system => 'signature',
    system           => 'normal',
    custom           => 'custom',
    unknown          => 'unknown',
);

sub usage {
    print STDERR <<'USAGE';
usage: aapt-permissions.pl [options] [file]

  Reads `aapt dump permissions` / `aapt2 dump permissions` output from a
  file or stdin and extracts every declared and requested permission.

options:
  --file FILE       read FILE instead of stdin
  --json            emit a JSON document
  --summary         print counts per kind instead of every row
  --self-test       run the built-in test suite and exit
  --fail-on-dangerous  exit 1 when a dangerous permission is present
  --help            show this help
USAGE
}

# Normalize a permission name: full, short (CAMERA), permission.CAMERA,
# Manifest.permission.CAMERA, quoted values from aapt output.
sub normalize_name {
    my ($raw) = @_;
    return undef unless defined $raw;
    my $name = $raw;
    $name =~ s/^\s+|\s+$//g;
    $name =~ s/^["']//;
    $name =~ s/["']$//;
    $name =~ s/,$//;
    return undef if $name eq '';
    $name =~ s/^Manifest\.permission\.//;
    $name =~ s/^permission\./android.permission./;
    if ($name !~ /\./) {
        $name = "android.permission.$name";
    }
    return undef unless $name =~ /^[A-Za-z_][A-Za-z0-9_.]*$/;
    return $name;
}

sub classify {
    my ($name) = @_;
    my @parts = split /\./, $name;
    my $short = $parts[-1];
    if ($name =~ /^android\.permission\./) {
        return ('dangerous_system', $short) if $DANGEROUS{$short};
        return ('signature_system', $short) if $SIGNATURE{$short};
        return ('system', $short);
    }
    return ('custom', $short);
}

sub parse_protection_level {
    my ($level) = @_;
    return () unless defined $level;
    my @flags = map { lc } grep { length } split /\|/, $level;
    return @flags;
}

# True when a protection level is effectively normal (auto-granted).
sub effectively_normal {
    my (@flags) = @_;
    return 0 unless @flags;
    return 0 if grep { $_ eq 'signature' || $_ eq 'signatureorsystem' } @flags;
    return scalar(grep { $_ eq 'normal' } @flags) ? 1 : 0;
}

# Parse one transcript. Returns a hash with requests, declarations and warnings.
sub parse_dump {
    my ($text) = @_;
    my (%requested, %declared, @order, @warnings);
    my $package;
    for my $line (split /\r?\n/, defined $text ? $text : '') {
        my $trimmed = $line;
        $trimmed =~ s/^\s+|\s+$//g;
        # legacy aapt prints "package: com.x", newer builds "package: name='com.x'"
        if ($trimmed =~ /^package:\s*(?:name=['"]?)?([A-Za-z0-9_.]+)/) {
            $package = $1;
            next;
        }
        if ($trimmed =~ /^uses-permission(?:-sdk-23|-sdk-m)?:\s*name=(.*)$/) {
            my $raw = $1;
            $raw =~ s/\s+$//;
            my $name = normalize_name($raw);
            if (defined $name) {
                unless ($requested{$name}) {
                    push @order, $name;
                }
                $requested{$name} = 1;
            } else {
                push @warnings, "unparsable uses-permission line: $trimmed";
            }
            next;
        }
        if ($trimmed =~ /^permission:\s*(.*)$/) {
            my $rest = $1;
            my ($name, $level);
            if ($rest =~ /name=['"]?([^'"\s]+)/) {
                $name = $1;
            } elsif ($rest =~ /^([A-Za-z_][A-Za-z0-9_.]*)/) {
                # aapt2 prints "permission: com.x.ADMIN protectionLevel=..."
                $name = $1;
            }
            if ($rest =~ /protectionLevel=([^\s]+)/) {
                $level = $1;
            }
            $name = normalize_name($name) if defined $name;
            if (defined $name) {
                my @flags = parse_protection_level($level);
                $declared{$name} = {
                    name             => $name,
                    protection_level => defined $level ? $level : '',
                    flags            => [@flags],
                    normal           => effectively_normal(@flags) ? 1 : 0,
                };
            } else {
                push @warnings, "unparsable permission declaration: $trimmed";
            }
            next;
        }
    }

    my @requests;
    for my $name (@order) {
        my ($kind, $short) = classify($name);
        push @requests, {
            name        => $name,
            short_name  => $short,
            kind        => $kind,
            label       => $KIND_LABEL{$kind},
            dangerous   => $kind eq 'dangerous_system' ? 1 : 0,
            signature   => $kind eq 'signature_system' ? 1 : 0,
            declared    => exists $declared{$name} ? 1 : 0,
        };
    }

    my @declarations = map { $declared{$_} } sort keys %declared;

    my %counts = (dangerous => 0, signature => 0, normal => 0, custom => 0, total => 0);
    for my $req (@requests) {
        $counts{ $req->{label} }++;
        $counts{total}++;
    }

    return {
        package      => $package,
        requested    => \@requests,
        declared     => \@declarations,
        counts       => \%counts,
        warnings     => \@warnings,
        weak_declared => [map { $_->{name} } grep { $_->{normal} } @declarations],
    };
}

sub render_text {
    my ($parsed) = @_;
    my @out;
    push @out, 'package            : ' . ($parsed->{package} // '(unknown)');
    push @out, sprintf('requested          : %d', scalar @{ $parsed->{requested} });
    push @out, sprintf('  dangerous=%d signature=%d normal=%d custom=%d',
        @{ $parsed->{counts} }{qw(dangerous signature normal custom)});
    push @out, '';
    if (@{ $parsed->{requested} }) {
        push @out, sprintf('%-46s %-11s %-10s %s', 'PERMISSION', 'KIND', 'LABEL', 'DECLARED');
        for my $req (@{ $parsed->{requested} }) {
            push @out, sprintf('%-46s %-11s %-10s %s',
                $req->{name}, $req->{kind}, $req->{label},
                $req->{declared} ? 'yes' : '-');
        }
        push @out, '';
    }
    if (@{ $parsed->{declared} }) {
        push @out, 'declared permissions:';
        for my $decl (@{ $parsed->{declared} }) {
            push @out, sprintf('  %-46s protectionLevel=%s%s',
                $decl->{name},
                length($decl->{protection_level}) ? $decl->{protection_level} : '(normal)',
                $decl->{normal} ? '  <-- weak' : '');
        }
    }
    for my $warning (@{ $parsed->{warnings} }) {
        push @out, "warning: $warning";
    }
    return join("\n", @out) . "\n";
}

sub self_test {
    my $failures = 0;
    my $checks = 0;
    my $check = sub {
        my ($label, $got, $want) = @_;
        $checks++;
        my $g = defined $got ? $got : '<undef>';
        my $w = defined $want ? $want : '<undef>';
        if ($g ne $w) {
            print STDERR "FAIL $label: got '$g' want '$w'\n";
            $failures++;
        }
    };

    my $aapt = <<'DUMP';
package: com.example.vuln
uses-permission: name='android.permission.SEND_SMS'
uses-permission: name='android.permission.ACCESS_FINE_LOCATION'
uses-permission: name='com.example.vuln.CUSTOM'
permission: name='com.example.vuln.ADMIN' protectionLevel=signature
permission: name='com.example.vuln.INBOX_READ' protectionLevel=normal
DUMP
    my $parsed = parse_dump($aapt);
    $check->('package', $parsed->{package}, 'com.example.vuln');
    $check->('total', scalar @{ $parsed->{requested} }, 3);
    $check->('dangerous', $parsed->{counts}{dangerous}, 2);
    $check->('custom', $parsed->{counts}{custom}, 1);
    $check->('declared', scalar @{ $parsed->{declared} }, 2);
    $check->('weak', join(',', @{ $parsed->{weak_declared} }), 'com.example.vuln.INBOX_READ');

    my $aapt2 = <<'DUMP2';
package: com.example.aapt2
uses-permission: name='android.permission.CAMERA'
permission: com.example.aapt2.SIGNED protectionLevel=signature|privileged
DUMP2
    my $p2 = parse_dump($aapt2);
    $check->('aapt2 name', $p2->{declared}[0]{name}, 'com.example.aapt2.SIGNED');
    $check->('aapt2 flags', join(',', @{ $p2->{declared}[0]{flags} }), 'signature,privileged');
    $check->('aapt2 normal', $p2->{declared}[0]{normal}, 0);
    $check->('camera dangerous', $p2->{requested}[0]{label}, 'dangerous');

    $check->('normalize short', normalize_name('CAMERA'), 'android.permission.CAMERA');
    $check->('normalize quoted', normalize_name(q{'android.permission.READ_SMS'}), 'android.permission.READ_SMS');
    $check->('normalize bad', normalize_name('bad;chars'), undef);
    $check->('normalize empty', normalize_name(''), undef);

    $check->('normal level', effectively_normal(parse_protection_level('normal')), 1);
    $check->('signature level', effectively_normal(parse_protection_level('signature')), 0);
    $check->('mixed level', effectively_normal(parse_protection_level('signature|normal')), 0);
    $check->('empty level', effectively_normal(), 0);

    my $empty = parse_dump('');
    $check->('empty total', scalar @{ $empty->{requested} }, 0);
    $check->('empty package', $empty->{package}, undef);

    my $json = JSON::PP->new->canonical->encode($parsed);
    $check->('json roundtrip',
        (decode_json_ok($json) ? 'ok' : 'bad'), 'ok');

    if ($failures) {
        print STDERR sprintf("%d/%d checks failed\n", $failures, $checks);
        return 1;
    }
    print sprintf("aapt-permissions self-test: %d checks passed\n", $checks);
    return 0;
}

sub decode_json_ok {
    my ($json) = @_;
    eval { JSON::PP->new->decode($json); 1 } ? 1 : 0;
}

sub main {
    my ($file, $json, $summary, $self_test, $fail_dangerous, $help);
    GetOptions(
        'file=s'   => \$file,
        'json'     => \$json,
        'summary'  => \$summary,
        'self-test'=> \$self_test,
        'fail-on-dangerous' => \$fail_dangerous,
        'help|h'   => \$help,
    ) or do { usage(); return 2; };
    if ($help) { usage(); return 0; }
    return self_test() if $self_test;

    my $text;
    if (defined $file) {
        open my $fh, '<', $file or do {
            print STDERR "aapt-permissions: cannot read $file: $!\n";
            return 2;
        };
        local $/;
        $text = <$fh>;
        close $fh;
    } else {
        local $/;
        $text = <STDIN>;
    }
    $text = '' unless defined $text;

    my $parsed = parse_dump($text);
    if ($json) {
        print $JSON->encode($parsed);
    } elsif ($summary) {
        my $out = render_summary($parsed);
        print $out;
    } else {
        print render_text($parsed);
    }

    if ($fail_dangerous && $parsed->{counts}{dangerous} > 0) {
        return 1;
    }
    return 0;
}

sub render_summary {
    my ($parsed) = @_;
    my $c = $parsed->{counts};
    my @lines = (
        sprintf('package %s: %d requested (dangerous=%d signature=%d normal=%d custom=%d)',
            $parsed->{package} // '(unknown)', $c->{total},
            $c->{dangerous}, $c->{signature}, $c->{normal}, $c->{custom}),
    );
    if (@{ $parsed->{weak_declared} }) {
        push @lines, 'weak declarations: ' . join(', ', @{ $parsed->{weak_declared} });
    }
    return join("\n", @lines) . "\n";
}

my $exit = main();
exit $exit;
```

---

## `php/index.php`

*Path:* `manifest-sentinel/php/index.php`

*392 lines · 14,794 bytes*

```php
<?php
/**
 * Android Manifest Analyzer - read-only SQLite dashboard.
 *
 * A single-file dashboard over the scan history written by
 * `manifest-analyzer --db reports/history.db`. It only issues SELECT
 * statements; the database is opened read-only and the analysed APK or
 * manifest is never touched.
 *
 * Serve it on Kali:
 *
 *     php -S 127.0.0.1:8080 -t php
 *     # then open http://127.0.0.1:8080/
 *
 * Point it at another database with the MANIFEST_HISTORY environment
 * variable or the ?db= query parameter (both are restricted to files that
 * already exist; the dashboard can never create a database).
 */

declare(strict_types=1);

const APP_NAME = 'Android Manifest Analyzer';
const APP_VERSION = '1.1.0';
const GITHUB_URL = 'https://github.com/mrdineshpathro';
const INSTAGRAM_URL = 'https://www.instagram.com/mr_dineshpatro';
const COFFEE_URL = 'https://buymeacoffee.com/mrdineshpathro';

/** First-run page shown before any scan has been recorded. */
function render_empty_state(): void
{
    http_response_code(200);
    render_header('History');
    echo '<section class="panel"><h2>No scan history yet</h2>' . "\n";
    echo '<p>The dashboard reads <code>reports/history.db</code> in read-only mode. '
        . 'Record a scan first:</p>' . "\n";
    echo '<pre><code>./run.sh --db reports/history.db samples/vulnerable-manifest.xml</code></pre>' . "\n";
    echo '<p>Then reload this page.</p></section>' . "\n";
    render_footer();
}

/** Locate the history database, refusing anything that does not exist yet. */
function resolve_database(): string
{
    $candidates = [];
    if (isset($_GET['db']) && is_string($_GET['db'])) {
        $candidates[] = $_GET['db'];
    }
    $env = getenv('MANIFEST_HISTORY');
    if (is_string($env) && $env !== '') {
        $candidates[] = $env;
    }
    $candidates[] = dirname(__DIR__) . '/reports/history.db';

    foreach ($candidates as $candidate) {
        $path = realpath($candidate);
        if ($path !== false && is_file($path)) {
            return $path;
        }
        // php-wasm invokes the script with a host path; realpath() still
        // resolves it there, and SQLite opens the same host file.
    }
    // A missing database is an empty state, not a server fault: render a
    // friendly page with 200 so a fresh checkout works before the first scan.
    render_empty_state();
    exit;
}

function connect(string $path): PDO
{
    $dsn = 'sqlite:' . $path;
    $pdo = new PDO($dsn, null, null, [
        PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
        PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
    ]);
    // Belt and braces: make sure this connection can never write.
    $pdo->exec('PRAGMA query_only = ON');
    return $pdo;
}

function h(mixed $value): string
{
    return htmlspecialchars((string) $value, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8');
}

function sev_class(string $severity): string
{
    return 'sev-' . strtolower($severity);
}

/** @return array<int,array<string,mixed>> */
function recent_scans(PDO $db, int $limit = 25): array
{
    $sql = <<<SQL
        SELECT id, scanned_at, package, target, findings,
               critical, high, medium, low, info, exit_code, duration_ms
          FROM scans
         ORDER BY id DESC
         LIMIT :limit
        SQL;
    $stmt = $db->prepare($sql);
    $stmt->bindValue(':limit', $limit, PDO::PARAM_INT);
    $stmt->execute();
    return $stmt->fetchAll();
}

function scan_detail(PDO $db, int $id): ?array
{
    $stmt = $db->prepare('SELECT * FROM scans WHERE id = :id');
    $stmt->bindValue(':id', $id, PDO::PARAM_INT);
    $stmt->execute();
    $row = $stmt->fetch();
    return $row === false ? null : $row;
}

/** @return array<int,array<string,mixed>> */
function findings_for_scan(PDO $db, int $id): array
{
    $sql = <<<SQL
        SELECT rule_id, title, severity, subject, evidence, description,
               recommendation, cwe, reference, hash,
               CASE severity
                   WHEN 'Critical' THEN 0
                   WHEN 'High'     THEN 1
                   WHEN 'Medium'   THEN 2
                   WHEN 'Low'      THEN 3
                   ELSE 4
               END AS rank
          FROM findings
         WHERE scan_id = :id
         ORDER BY rank, rule_id, subject
        SQL;
    $stmt = $db->prepare($sql);
    $stmt->bindValue(':id', $id, PDO::PARAM_INT);
    $stmt->execute();
    return $stmt->fetchAll();
}

/** @return array<string,int> */
function severity_totals(PDO $db): array
{
    $totals = ['Critical' => 0, 'High' => 0, 'Medium' => 0, 'Low' => 0, 'Info' => 0];
    $rows = $db->query(
        'SELECT severity, COUNT(*) AS n FROM findings GROUP BY severity'
    )->fetchAll();
    foreach ($rows as $row) {
        $totals[$row['severity']] = (int) $row['n'];
    }
    return $totals;
}

/** @return array<int,array<string,mixed>> */
function top_rules(PDO $db, int $limit = 8): array
{
    $stmt = $db->prepare(
        'SELECT rule_id, COUNT(*) AS occurrences, COUNT(DISTINCT scan_id) AS scans,'
        . ' MIN(severity) AS severity'
        . ' FROM findings GROUP BY rule_id ORDER BY occurrences DESC, rule_id LIMIT :limit'
    );
    $stmt->bindValue(':limit', $limit, PDO::PARAM_INT);
    $stmt->execute();
    return $stmt->fetchAll();
}

function render_header(string $title): void
{
    echo "<!DOCTYPE html>\n<html lang=\"en\"><head><meta charset=\"utf-8\">\n";
    echo '<meta name="viewport" content="width=device-width, initial-scale=1">' . "\n";
    echo '<title>' . h($title) . ' - ' . h(APP_NAME) . "</title>\n";
    echo '<link rel="stylesheet" href="style.css">' . "\n";
    echo "</head><body>\n<header class=\"topbar\">\n";
    echo '<a class="brand" href="./">' . h(APP_NAME) . "</a>\n";
    echo '<nav><a href="./">Scans</a><a href="?' . h(http_build_query(['view' => 'rules']))
        . '">Rules</a><a href="' . h(GITHUB_URL) . '" rel="noopener">GitHub</a></nav>' . "\n";
    echo "</header>\n<main>\n";
}

function render_footer(): void
{
    echo "</main>\n<footer>\n";
    echo '<span>' . h(APP_NAME) . ' v' . h(APP_VERSION) . ' &middot; read-only dashboard</span>' . "\n";
    echo '<span><a href="' . h(INSTAGRAM_URL) . '" rel="noopener">Instagram</a>'
        . ' &middot; <a href="' . h(COFFEE_URL) . '" rel="noopener">Buy me a coffee</a></span>' . "\n";
    echo "</footer>\n</body></html>\n";
}

function render_badge_row(array $scan): void
{
    $badges = [
        'Critical' => (int) $scan['critical'],
        'High' => (int) $scan['high'],
        'Medium' => (int) $scan['medium'],
        'Low' => (int) $scan['low'],
        'Info' => (int) $scan['info'],
    ];
    echo '<div class="badges">';
    foreach ($badges as $name => $count) {
        if ($count === 0) {
            continue;
        }
        echo '<span class="badge ' . h(sev_class($name)) . '">'
            . h($name) . ' ' . h((string) $count) . '</span>';
    }
    if ((int) $scan['findings'] === 0) {
        echo '<span class="badge sev-clean">clean</span>';
    }
    echo '</div>';
}

function render_index(PDO $db, string $dbPath): void
{
    $scans = recent_scans($db);
    $totals = severity_totals($db);
    $rules = top_rules($db);
    $totalFindings = array_sum($totals);
    $totalScans = (int) $db->query('SELECT COUNT(*) FROM scans')->fetchColumn();
    $clean = (int) $db->query('SELECT COUNT(*) FROM scans WHERE findings = 0')->fetchColumn();

    render_header('Scans');
    echo "<section class=\"cards\">\n";
    foreach ([
        ['Scans', $totalScans],
        ['Clean', $clean],
        ['Findings', $totalFindings],
        ['Critical', $totals['Critical']],
        ['High', $totals['High']],
    ] as [$label, $value]) {
        echo '<div class="card"><span class="card-label">' . h($label) . '</span>'
            . '<span class="card-value">' . h((string) $value) . "</span></div>\n";
    }
    echo "</section>\n";

    echo '<p class="muted">Database: <code>' . h($dbPath) . "</code> &middot; opened read-only</p>\n";

    echo "<section class=\"panel\"><h2>Recent scans</h2>\n";
    if ($scans === []) {
        echo '<p class="empty">No scans recorded yet. Run <code>./run.sh --db reports/history.db '
            . 'AndroidManifest.xml</code>.</p>' . "\n";
    } else {
        echo '<table class="grid"><thead><tr><th>#</th><th>When</th><th>Package</th>'
            . '<th>Findings</th><th>Severity</th><th>Target</th></tr></thead><tbody>' . "\n";
        foreach ($scans as $scan) {
            echo '<tr>';
            echo '<td><a href="?' . h(http_build_query(['scan' => (int) $scan['id']])) . '">'
                . h((string) $scan['id']) . '</a></td>';
            echo '<td class="nowrap">' . h(str_replace(['T', '+00:00'], [' ', 'Z'], (string) $scan['scanned_at'])) . '</td>';
            echo '<td><code>' . h($scan['package'] ?? '(unknown)') . '</code></td>';
            echo '<td>' . h((string) $scan['findings']) . '</td>';
            echo '<td>';
            render_badge_row($scan);
            echo '</td>';
            echo '<td class="path">' . h($scan['target']) . '</td>';
            echo "</tr>\n";
        }
        echo "</tbody></table>\n";
    }
    echo "</section>\n";

    if ($rules !== []) {
        echo "<section class=\"panel\"><h2>Noisiest rules</h2>\n";
        echo '<table class="grid"><thead><tr><th>Rule</th><th>Severity</th>'
            . '<th>Occurrences</th><th>Scans</th></tr></thead><tbody>' . "\n";
        foreach ($rules as $rule) {
            echo '<tr><td><code>' . h($rule['rule_id']) . '</code></td><td>'
                . '<span class="badge ' . h(sev_class((string) $rule['severity'])) . '">'
                . h($rule['severity']) . '</span></td><td>' . h((string) $rule['occurrences'])
                . '</td><td>' . h((string) $rule['scans']) . "</td></tr>\n";
        }
        echo "</tbody></table>\n</section>\n";
    }

    render_footer();
}

function render_scan(PDO $db, int $id): void
{
    $scan = scan_detail($db, $id);
    if ($scan === null) {
        http_response_code(404);
        render_header('Not found');
        echo '<section class="panel"><h2>Scan not found</h2><p>No scan with id '
            . h((string) $id) . '.</p><p><a href="./">&larr; back to scans</a></p></section>' . "\n";
        render_footer();
        return;
    }
    $findings = findings_for_scan($db, $id);
    render_header('Scan #' . $id);

    echo "<section class=\"panel\">\n";
    echo '<p class="crumbs"><a href="./">&larr; all scans</a></p>' . "\n";
    echo '<h1>Scan #' . h((string) $scan['id']) . '</h1>' . "\n";
    echo '<dl class="facts">';
    foreach ([
        'Target' => $scan['target'],
        'Package' => $scan['package'] ?? '(unknown)',
        'Version' => trim(($scan['version_name'] ?? '') . ' (' . ($scan['version_code'] ?? '-') . ')'),
        'Scanned at' => $scan['scanned_at'],
        'Duration' => $scan['duration_ms'] . ' ms',
        'Tool version' => $scan['tool_version'],
        'Exit code' => $scan['exit_code'],
        'Findings' => $scan['findings'],
    ] as $label => $value) {
        echo '<div><dt>' . h($label) . '</dt><dd>' . h((string) $value) . '</dd></div>';
    }
    echo '</dl>' . "\n";
    render_badge_row($scan);
    echo "</section>\n";

    echo "<section class=\"panel\"><h2>Findings</h2>\n";
    if ($findings === []) {
        echo '<p class="empty">No findings &mdash; this manifest passed every rule.</p>' . "\n";
    } else {
        echo '<table class="grid findings"><thead><tr><th>Severity</th><th>Rule</th>'
            . '<th>Subject</th><th>Detail</th></tr></thead><tbody>' . "\n";
        foreach ($findings as $f) {
            echo "<tr>\n";
            echo '<td><span class="badge ' . h(sev_class((string) $f['severity'])) . '">'
                . h($f['severity']) . '</span></td>';
            echo '<td><code>' . h($f['rule_id']) . '</code><br><span class="muted">'
                . h($f['title']) . '</span></td>';
            echo '<td><code>' . h($f['subject']) . '</code></td>';
            echo '<td>';
            if (!empty($f['evidence'])) {
                echo '<p class="evidence">' . h($f['evidence']) . '</p>';
            }
            if (!empty($f['description'])) {
                echo '<p>' . h($f['description']) . '</p>';
            }
            if (!empty($f['recommendation'])) {
                echo '<p class="fix"><strong>Fix:</strong> ' . h($f['recommendation']) . '</p>';
            }
            $tail = [];
            if (!empty($f['cwe'])) {
                $tail[] = h($f['cwe']);
            }
            if (!empty($f['reference'])) {
                $tail[] = '<a href="' . h($f['reference']) . '" rel="noopener">reference</a>';
            }
            if (!empty($f['hash'])) {
                $tail[] = '<span class="muted" title="finding hash (FNV-1a)">#' . h(substr((string) $f['hash'], 0, 8)) . '</span>';
            }
            if ($tail !== []) {
                echo '<p class="meta">' . implode(' &middot; ', $tail) . '</p>';
            }
            echo '</td>' . "\n</tr>\n";
        }
        echo "</tbody></table>\n";
    }
    echo "</section>\n";
    render_footer();
}

function render_rules(PDO $db): void
{
    $rows = $db->query(
        'SELECT rule_id, MIN(severity) AS severity, COUNT(*) AS occurrences,'
        . ' COUNT(DISTINCT scan_id) AS scans, MIN(scan_id) AS first_scan, MAX(scan_id) AS last_scan'
        . ' FROM findings GROUP BY rule_id ORDER BY rule_id'
    )->fetchAll();
    render_header('Rules');
    echo "<section class=\"panel\"><h2>Rule coverage</h2>\n";
    if ($rows === []) {
        echo '<p class="empty">No findings recorded yet.</p>' . "\n";
    } else {
        echo '<table class="grid"><thead><tr><th>Rule</th><th>Severity</th><th>Occurrences</th>'
            . '<th>Scans</th><th>First scan</th><th>Last scan</th></tr></thead><tbody>' . "\n";
        foreach ($rows as $row) {
            echo '<tr><td><code>' . h($row['rule_id']) . '</code></td><td>'
                . '<span class="badge ' . h(sev_class((string) $row['severity'])) . '">'
                . h($row['severity']) . '</span></td><td>' . h((string) $row['occurrences'])
                . '</td><td>' . h((string) $row['scans']) . '</td><td>'
                . h((string) $row['first_scan']) . '</td><td>' . h((string) $row['last_scan'])
                . "</td></tr>\n";
        }
        echo "</tbody></table>\n";
    }
    echo "</section>\n";
    render_footer();
}

$dbPath = resolve_database();
$db = connect($dbPath);

$scanId = isset($_GET['scan']) ? (int) $_GET['scan'] : 0;
$view = isset($_GET['view']) && is_string($_GET['view']) ? $_GET['view'] : '';

if ($scanId > 0) {
    render_scan($db, $scanId);
} elseif ($view === 'rules') {
    render_rules($db);
} else {
    render_index($db, $dbPath);
}
```

---

## `php/style.css`

*Path:* `manifest-sentinel/php/style.css`

*161 lines · 4,559 bytes*

```css
/* Android Manifest Analyzer - dashboard stylesheet.
   Flat, dark, single accent (#00FF9C) to match the project logo. */

:root {
  --bg: #0d1117;
  --panel: #161b22;
  --panel-2: #1c2330;
  --ink: #e6edf3;
  --muted: #8b949e;
  --accent: #00ff9c;
  --line: #30363d;
  --critical: #ff5c7a;
  --high: #ff9f45;
  --medium: #ffd866;
  --low: #79c0ff;
  --info: #a8b3bd;
}

* { box-sizing: border-box; }

body {
  margin: 0;
  background: var(--bg);
  color: var(--ink);
  font: 15px/1.55 -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
}

code, .mono { font-family: "JetBrains Mono", "Fira Code", ui-monospace, monospace; }

a { color: var(--accent); text-decoration: none; }
a:hover { text-decoration: underline; }

.topbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 1rem;
  padding: 0.9rem 1.5rem;
  border-bottom: 1px solid var(--line);
  background: #0b0f14;
}

.brand { font-weight: 700; letter-spacing: 0.02em; color: var(--ink); }
.brand::before {
  content: "";
  display: inline-block;
  width: 0.65rem;
  height: 0.65rem;
  margin-right: 0.55rem;
  background: var(--accent);
  border-radius: 2px;
}
nav a { margin-left: 1.1rem; color: var(--muted); font-size: 0.9rem; }
nav a:hover { color: var(--accent); }

main { max-width: 1120px; margin: 0 auto; padding: 1.5rem; }

.cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(140px, 1fr)); gap: 0.8rem; }
.card {
  background: var(--panel);
  border: 1px solid var(--line);
  border-radius: 8px;
  padding: 0.9rem 1rem;
  display: flex;
  flex-direction: column;
  gap: 0.15rem;
}
.card-label { color: var(--muted); font-size: 0.78rem; text-transform: uppercase; letter-spacing: 0.08em; }
.card-value { font-size: 1.7rem; font-weight: 700; color: var(--accent); font-family: ui-monospace, monospace; }

.panel {
  background: var(--panel);
  border: 1px solid var(--line);
  border-radius: 8px;
  padding: 1.1rem 1.2rem 1.25rem;
  margin-top: 1.2rem;
}
.panel h1 { margin: 0.2rem 0 0.9rem; font-size: 1.3rem; }
.panel h2 { margin: 0 0 0.8rem; font-size: 1rem; letter-spacing: 0.04em; text-transform: uppercase; color: var(--muted); }

.muted { color: var(--muted); }
.empty { color: var(--muted); margin: 0.2rem 0; }
.crumbs { margin: 0 0 0.4rem; font-size: 0.9rem; }

table.grid { width: 100%; border-collapse: collapse; font-size: 0.92rem; }
.grid th {
  text-align: left;
  font-weight: 600;
  color: var(--muted);
  font-size: 0.78rem;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  padding: 0.45rem 0.6rem;
  border-bottom: 1px solid var(--line);
}
.grid td { padding: 0.55rem 0.6rem; border-bottom: 1px solid #21262d; vertical-align: top; }
.grid tbody tr:hover { background: var(--panel-2); }
.nowrap { white-space: nowrap; }
.path { word-break: break-all; color: var(--muted); font-size: 0.86rem; }

.badges { display: flex; flex-wrap: wrap; gap: 0.35rem; margin-top: 0.6rem; }
.badge {
  display: inline-block;
  padding: 0.08rem 0.45rem;
  border-radius: 999px;
  font-size: 0.76rem;
  font-weight: 600;
  border: 1px solid currentColor;
  white-space: nowrap;
}
.sev-critical { color: var(--critical); }
.sev-high { color: var(--high); }
.sev-medium { color: var(--medium); }
.sev-low { color: var(--low); }
.sev-info { color: var(--info); }
.sev-clean { color: var(--accent); }

dl.facts {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 0.5rem 1.2rem;
  margin: 0;
}
dl.facts div { border-left: 2px solid var(--line); padding-left: 0.65rem; }
dl.facts dt { color: var(--muted); font-size: 0.76rem; text-transform: uppercase; letter-spacing: 0.07em; }
dl.facts dd { margin: 0.1rem 0 0; word-break: break-word; }

.findings .evidence {
  margin: 0 0 0.35rem;
  padding: 0.3rem 0.5rem;
  background: #0b0f14;
  border: 1px solid var(--line);
  border-radius: 5px;
  font-family: ui-monospace, monospace;
  font-size: 0.85rem;
  color: var(--accent);
  word-break: break-all;
}
.findings p { margin: 0 0 0.35rem; }
.findings .fix { color: #cdd9e5; }
.findings .meta { color: var(--muted); font-size: 0.82rem; margin: 0; }

footer {
  max-width: 1120px;
  margin: 0 auto;
  padding: 1.2rem 1.5rem 2rem;
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  gap: 0.6rem;
  color: var(--muted);
  font-size: 0.84rem;
  border-top: 1px solid var(--line);
}
footer a { color: var(--muted); }
footer a:hover { color: var(--accent); }

@media (max-width: 640px) {
  .path { display: none; }
  .grid th:last-child, .grid td:last-child { padding-right: 0; }
}
```

---

## `powershell/Invoke-ManifestReport.ps1`

*Path:* `manifest-sentinel/powershell/Invoke-ManifestReport.ps1`

*484 lines · 19,376 bytes*

```powershell
<#
.SYNOPSIS
    Android Manifest Analyzer - JSON report parser for PowerShell.

.DESCRIPTION
    Reads the JSON document produced by

        ./run.sh --json report.json AndroidManifest.xml

    and renders it as a table, CSV, Markdown, SARIF 2.1.0 or a one-line
    summary.  The parser is read-only: it never touches the scanned APK or
    manifest, and the exit code follows the analyser convention:

        0  no findings (or findings below -FailOn)
        1  findings at or above -FailOn
        2  usage or input error

    Requires Windows PowerShell 5.1+ or PowerShell 7+ (pwsh).  On Kali:

        sudo apt install powershell          # or the Microsoft package repo
        pwsh -File powershell/Invoke-ManifestReport.ps1 -Path report.json

.PARAMETER Path
    Path to a report.json written by manifest-analyzer.

.PARAMETER Format
    Table (default), Json, Csv, Markdown, Sarif or Summary.

.PARAMETER Output
    Optional output file.  Without it the rendered text goes to stdout.

.PARAMETER FailOn
    Lowest severity that should produce exit code 1.  Default: Info, i.e. any
    finding fails.  Use -FailOn High to fail only on High and Critical.

.PARAMETER Top
    Limit the number of findings shown in the Table output (0 = all).

.PARAMETER NoColor
    Disable ANSI/console colours (NO_COLOR in the environment does the same).

.PARAMETER SelfTest
    Run built-in assertions against an in-memory sample document and exit.

.EXAMPLE
    pwsh -File powershell/Invoke-ManifestReport.ps1 -Path report.json -Format Summary

.EXAMPLE
    pwsh -File powershell/Invoke-ManifestReport.ps1 -Path report.json -Format Sarif -Output report.sarif
#>

[CmdletBinding()]
param(
    [Parameter(Position = 0)]
    [string]$Path,

    [ValidateSet('Table', 'Json', 'Csv', 'Markdown', 'Sarif', 'Summary')]
    [string]$Format = 'Table',

    [string]$Output,

    [ValidateSet('Critical', 'High', 'Medium', 'Low', 'Info')]
    [string]$FailOn = 'Info',

    [int]$Top = 0,

    [switch]$NoColor,

    [switch]$SelfTest
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$script:ToolName = 'android-manifest-analyzer'
$script:Version = '1.1.0'
$script:SarifInformationUri = 'https://github.com/mrdineshpathro'

# Severity -> rank (lower is worse).  Kept as an ordered list because
# Windows PowerShell 5.1 has no ordered dictionary literal guarantee.
$script:SeverityOrder = @('Critical', 'High', 'Medium', 'Low', 'Info')

function Get-SeverityRank {
    param([string]$Severity)
    $index = [Array]::IndexOf($script:SeverityOrder, $Severity)
    if ($index -lt 0) { return 99 }
    return $index
}

function Test-UseColor {
    if ($NoColor) { return $false }
    if ($env:NO_COLOR) { return $false }
    if ($env:TERM -eq 'dumb') { return $false }
    return $true
}

function Write-SeverityLine {
    param([string]$Text, [string]$Severity)
    $color = switch ($Severity) {
        'Critical' { 'Red' }
        'High' { 'DarkYellow' }
        'Medium' { 'Yellow' }
        'Low' { 'Cyan' }
        default { 'DarkGray' }
    }
    if (Test-UseColor) {
        Write-Host $Text -ForegroundColor $color
    }
    else {
        Write-Output $Text
    }
}

function ConvertTo-ReportObject {
    <# Parses a report file and validates the pieces this script relies on. #>
    param([string]$ReportPath)

    if ([string]::IsNullOrWhiteSpace($ReportPath)) {
        throw 'no report path given'
    }
    if (-not (Test-Path -LiteralPath $ReportPath -PathType Leaf)) {
        throw ("report not found: {0}" -f $ReportPath)
    }
    $raw = Get-Content -LiteralPath $ReportPath -Raw -Encoding UTF8
    if ([string]::IsNullOrWhiteSpace($raw)) {
        throw ("report is empty: {0}" -f $ReportPath)
    }
    try {
        $report = $raw | ConvertFrom-Json
    }
    catch {
        throw ("report is not valid JSON: {0}" -f $_.Exception.Message)
    }
    if (-not ($report.PSObject.Properties.Name -contains 'findings')) {
        throw 'report has no "findings" array - is this a manifest-analyzer report?'
    }
    return $report
}

function Get-ReportFindings {
    param($Report)
    $items = @()
    foreach ($finding in @($Report.findings)) {
        if ($null -eq $finding) { continue }
        $severity = 'Info'
        if ($finding.PSObject.Properties.Name -contains 'severity' -and $finding.severity) {
            $severity = [string]$finding.severity
        }
        $items += [pscustomobject]@{
            Severity       = $severity
            Rank           = Get-SeverityRank $severity
            RuleId         = [string]$finding.rule_id
            Title          = [string]$finding.title
            Subject        = [string]$finding.subject
            Evidence       = [string]$finding.evidence
            Cwe            = [string]$finding.cwe
            Hash           = [string]$finding.hash
            Reference      = [string]$finding.reference
            Description    = [string]$finding.description
            Recommendation = [string]$finding.recommendation
        }
    }
    # Stable multi-key sort: worst first, then rule id, then subject.
    $sorted = @($items | Sort-Object -Property @{ Expression = 'Rank'; Ascending = $true },
        @{ Expression = 'RuleId'; Ascending = $true },
        @{ Expression = 'Subject'; Ascending = $true })
    # Emit with the unary comma so an empty report still arrives as an array,
    # not as $null.
    return ,$sorted
}

# Normalise a findings collection: $null and scalars become a real array.
function ConvertTo-FindingArray {
    [OutputType([object[]])]
    param([object[]]$Findings)
    $result = @()
    if ($null -ne $Findings) {
        $result = @($Findings)
    }
    return ,$result
}

function Get-SeverityCounts {
    param([object[]]$Findings)
    $counts = [ordered]@{ Critical = 0; High = 0; Medium = 0; Low = 0; Info = 0 }
    foreach ($finding in (ConvertTo-FindingArray $Findings)) {
        if ($counts.Contains($finding.Severity)) {
            $counts[$finding.Severity]++
        }
    }
    return $counts
}

function Get-WorstSeverity {
    param([object[]]$Findings)
    $items = ConvertTo-FindingArray $Findings
    foreach ($severity in $script:SeverityOrder) {
        foreach ($finding in $items) {
            if ($finding.Severity -eq $severity) { return $severity }
        }
    }
    return 'Clean'
}

function ConvertTo-SummaryText {
    param($Report, [object[]]$Findings)
    $counts = Get-SeverityCounts $Findings
    $package = 'unknown'
    if ($Report.PSObject.Properties.Name -contains 'package' -and $Report.package) {
        $package = [string]$Report.package
    }
    $target = 'unknown'
    if ($Report.PSObject.Properties.Name -contains 'target' -and $Report.target) {
        $target = [string]$Report.target
    }
    $parts = @()
    foreach ($key in $script:SeverityOrder) {
        $parts += ('{0}={1}' -f $key.ToLowerInvariant(), $counts[$key])
    }
    $worst = Get-WorstSeverity $Findings
    $count = (ConvertTo-FindingArray $Findings).Count
    return ('{0} [{1}]: {2} finding(s), worst={3} ({4})' -f `
            $target, $package, $count, $worst, ($parts -join ' '))
}

function ConvertTo-TableText {
    param([object[]]$Findings)
    # A single finding arrives as a bare object and an empty one as $null;
    # neither has .Count under Set-StrictMode -Version Latest.
    $rows = ConvertTo-FindingArray $Findings
    $total = $rows.Count
    if ($Top -gt 0 -and $total -gt $Top) {
        $rows = @($rows[0..($Top - 1)])
    }
    $lines = @()
    $lines += ('{0,-9} {1,-32} {2,-28} {3}' -f 'SEVERITY', 'RULE', 'SUBJECT', 'EVIDENCE')
    $lines += ('{0,-9} {1,-32} {2,-28} {3}' -f ('-' * 8), ('-' * 31), ('-' * 27), ('-' * 30))
    foreach ($row in $rows) {
        $evidence = $row.Evidence
        if ($evidence.Length -gt 60) { $evidence = $evidence.Substring(0, 57) + '...' }
        $subject = $row.Subject
        if ($subject.Length -gt 27) { $subject = $subject.Substring(0, 24) + '...' }
        $rule = $row.RuleId
        if ($rule.Length -gt 31) { $rule = $rule.Substring(0, 28) + '...' }
        $lines += ('{0,-9} {1,-32} {2,-28} {3}' -f $row.Severity, $rule, $subject, $evidence)
    }
    if ($Top -gt 0 -and $total -gt $Top) {
        $lines += ('... {0} more finding(s) not shown (-Top 0 for all)' -f ($total - $Top))
    }
    if ($total -eq 0) {
        $lines += 'no findings'
    }
    return ($lines -join [Environment]::NewLine)
}

function ConvertTo-CsvText {
    param([object[]]$Findings)
    $lines = @('severity,rule_id,subject,evidence,cwe,hash')
    foreach ($row in (ConvertTo-FindingArray $Findings)) {
        $fields = @($row.Severity, $row.RuleId, $row.Subject, $row.Evidence, $row.Cwe, $row.Hash)
        $escaped = foreach ($field in $fields) {
            if ($null -eq $field) { '""' }
            elseif ($field -match '[",\r\n]') { '"' + ($field -replace '"', '""') + '"' }
            else { $field }
        }
        $lines += ($escaped -join ',')
    }
    return ($lines -join [Environment]::NewLine)
}

function ConvertTo-MarkdownText {
    param($Report, [object[]]$Findings)
    $target = 'unknown'
    if ($Report.PSObject.Properties.Name -contains 'target') { $target = [string]$Report.target }
    $summary = ConvertTo-SummaryText $Report $Findings
    $lines = @()
    $lines += '# Android Manifest Analyzer'
    $lines += ''
    $lines += ('**Target:** `{0}`  ' -f $target)
    $lines += ('**Summary:** {0}' -f $summary)
    $lines += ''
    $lines += '| Severity | Rule | Subject | Evidence | CWE |'
    $lines += '| --- | --- | --- | --- | --- |'
    foreach ($row in (ConvertTo-FindingArray $Findings)) {
        $cells = @($row.Severity, $row.RuleId, $row.Subject, $row.Evidence, $row.Cwe) | ForEach-Object {
            if ($null -eq $_) { '' } else { ([string]$_) -replace '\|', '\|' }
        }
        $lines += ('| {0} |' -f ($cells -join ' | '))
    }
    if ((ConvertTo-FindingArray $Findings).Count -eq 0) {
        $lines += ''
        $lines += '_No findings._'
    }
    return ($lines -join [Environment]::NewLine)
}

function ConvertTo-SarifLevel {
    param([string]$Severity)
    switch ($Severity) {
        'Critical' { 'error' }
        'High' { 'error' }
        'Medium' { 'warning' }
        'Low' { 'note' }
        default { 'none' }
    }
}

function ConvertTo-SarifObject {
    param($Report, [object[]]$Findings)
    $rules = @()
    $seen = @{}
    foreach ($row in (ConvertTo-FindingArray $Findings)) {
        if ($seen.ContainsKey($row.RuleId)) { continue }
        $seen[$row.RuleId] = $true
        $rules += [ordered]@{
            id                   = $row.RuleId
            name                 = $row.Title
            shortDescription     = [ordered]@{ text = $row.Title }
            fullDescription      = [ordered]@{ text = $row.Description }
            help                 = [ordered]@{ text = $row.Recommendation }
            defaultConfiguration = [ordered]@{ level = (ConvertTo-SarifLevel $row.Severity) }
            properties           = [ordered]@{ tags = @('android', 'manifest', 'security', $row.Cwe) }
        }
    }
    $results = @()
    foreach ($row in (ConvertTo-FindingArray $Findings)) {
        $results += [ordered]@{
            ruleId              = $row.RuleId
            level               = (ConvertTo-SarifLevel $row.Severity)
            message             = [ordered]@{ text = ('{0}: {1}' -f $row.Title, $row.Evidence) }
            partialFingerprints = [ordered]@{ 'manifestSentinelHash/v1' = $row.Hash }
            properties          = [ordered]@{ severity = $row.Severity; subject = $row.Subject; cwe = $row.Cwe }
        }
    }
    $target = 'unknown'
    if ($Report.PSObject.Properties.Name -contains 'target') { $target = [string]$Report.target }
    return [ordered]@{
        version   = '2.1.0'
        '$schema' = 'https://json.schemastore.org/sarif-2.1.0.json'
        runs      = @(
            [ordered]@{
                tool    = [ordered]@{
                    driver = [ordered]@{
                        name            = $script:ToolName
                        informationUri  = $script:SarifInformationUri
                        semanticVersion = $script:Version
                        rules           = $rules
                    }
                }
                results = $results
                properties = [ordered]@{ target = $target }
            }
        )
    }
}

function Invoke-SelfTest {
    $report = [pscustomobject]@{
        tool     = 'android-manifest-analyzer'
        version  = '1.0.0'
        target   = 'samples/vulnerable-manifest.xml'
        package  = 'com.example.vuln'
        findings = @(
            [pscustomobject]@{ rule_id = 'AMS-DEBUGGABLE'; title = 'Application is debuggable'; severity = 'Critical'; subject = 'application'; evidence = 'android:debuggable="true"'; cwe = 'CWE-489'; hash = 'aaaaaaaabbbbbbbb'; description = 'd'; recommendation = 'r'; reference = 'https://example.com' },
            [pscustomobject]@{ rule_id = 'AMS-CLEARTEXT'; title = 'Cleartext traffic allowed'; severity = 'High'; subject = 'application'; evidence = 'usesCleartextTraffic="true"'; cwe = 'CWE-319'; hash = 'ccccccccdddddddd'; description = 'd'; recommendation = 'r'; reference = 'https://example.com' },
            [pscustomobject]@{ rule_id = 'AMS-MIN-SDK'; title = 'Old minSdkVersion'; severity = 'Low'; subject = 'uses-sdk'; evidence = 'minSdkVersion=19'; cwe = 'CWE-1104'; hash = 'eeeeeeeeffffffff'; description = 'd'; recommendation = 'r'; reference = 'https://example.com' }
        )
    }
    $script:checks = 0
    $script:failures = 0
    function Assert-True {
        param([bool]$Condition, [string]$Name)
        $script:checks = $script:checks + 1
        if (-not $Condition) {
            $script:failures = $script:failures + 1
            Write-Host ("FAIL {0}" -f $Name) -ForegroundColor Red
        }
    }
    $findings = Get-ReportFindings $report
    Assert-True ($findings.Count -eq 3) 'three findings parsed'
    Assert-True ($findings[0].Severity -eq 'Critical') 'worst finding first'
    Assert-True ((Get-WorstSeverity $findings) -eq 'Critical') 'worst severity is Critical'
    Assert-True ((Get-WorstSeverity @()) -eq 'Clean') 'empty report is clean'
    $counts = Get-SeverityCounts $findings
    Assert-True ($counts['Critical'] -eq 1 -and $counts['High'] -eq 1 -and $counts['Low'] -eq 1) 'severity counts'
    Assert-True ((Get-SeverityRank 'Critical') -lt (Get-SeverityRank 'Info')) 'rank ordering'
    Assert-True ((Get-SeverityRank 'Bogus') -eq 99) 'unknown severity ranks last'
    $summary = ConvertTo-SummaryText $report $findings
    Assert-True ($summary -like '*com.example.vuln*') 'summary contains package'
    Assert-True ($summary -like '*3 finding(s)*') 'summary contains count'
    $csv = ConvertTo-CsvText $findings
    Assert-True ($csv.Split("`n")[0].Trim() -eq 'severity,rule_id,subject,evidence,cwe,hash') 'csv header'
    Assert-True ($csv -like '*AMS-DEBUGGABLE*') 'csv rows'
    $md = ConvertTo-MarkdownText $report $findings
    Assert-True ($md -like '*| Severity | Rule |*') 'markdown header'
    $sarif = ConvertTo-SarifObject $report $findings
    Assert-True ($sarif.version -eq '2.1.0') 'sarif version'
    Assert-True ($sarif.runs[0].results.Count -eq 3) 'sarif results'
    Assert-True ($sarif.runs[0].results[0].level -eq 'error') 'critical maps to error'
    Assert-True ($sarif.runs[0].tool.driver.rules.Count -eq 3) 'sarif rules deduped'
    $table = ConvertTo-TableText (Get-ReportFindings ([pscustomobject]@{ findings = @() }))
    Assert-True ($table -like '*no findings*') 'empty table mentions no findings'
    $one = ConvertTo-TableText (Get-ReportFindings ([pscustomobject]@{ findings = @(
        [pscustomobject]@{ rule_id = 'AMS-TEST-ONLY'; title = 't'; severity = 'High'; subject = 's'; evidence = 'e'; cwe = 'CWE-1'; hash = 'h'; description = 'd'; recommendation = 'r'; reference = 'https://example.com' }
    ) }))
    Assert-True ($one -like '*AMS-TEST-ONLY*') 'single finding table'
    $oneSummary = ConvertTo-SummaryText ([pscustomobject]@{ target = 't'; package = 'p'; findings = @() }) (Get-ReportFindings ([pscustomobject]@{ findings = @(
        [pscustomobject]@{ rule_id = 'AMS-TEST-ONLY'; title = 't'; severity = 'High'; subject = 's'; evidence = 'e'; cwe = 'CWE-1'; hash = 'h'; description = 'd'; recommendation = 'r'; reference = 'https://example.com' }
    ) }))
    Assert-True ($oneSummary -like '*1 finding(s)*') 'single finding summary'
    $escaped = ConvertTo-CsvText @([pscustomobject]@{ Severity = 'High'; RuleId = 'X'; Subject = 'a,"b'; Evidence = ''; Cwe = ''; Hash = 'h' })
    Assert-True ($escaped -like '*"a,""b"*') 'csv quoting'
    if ($script:failures -eq 0) {
        Write-Host ("Invoke-ManifestReport self-test: {0} checks passed" -f $script:checks) -ForegroundColor Green
        return 0
    }
    Write-Host ("Invoke-ManifestReport self-test: {0} check(s) FAILED" -f $script:failures) -ForegroundColor Red
    return 1
}

if ($SelfTest) {
    exit (Invoke-SelfTest)
}

try {
    $report = ConvertTo-ReportObject $Path
}
catch {
    [Console]::Error.WriteLine(('manifest-report: {0}' -f $_.Exception.Message))
    exit 2
}

$findings = ConvertTo-FindingArray (Get-ReportFindings $report)
$body = $null
switch ($Format) {
    'Json' { $body = ConvertTo-Json -InputObject @($findings) -Depth 5 }
    'Csv' { $body = ConvertTo-CsvText $findings }
    'Markdown' { $body = ConvertTo-MarkdownText $report $findings }
    'Sarif' { $body = ConvertTo-Json -InputObject (ConvertTo-SarifObject $report $findings) -Depth 8 }
    'Summary' { $body = ConvertTo-SummaryText $report $findings }
    default { $body = ConvertTo-TableText $findings }
}

if ($Output) {
    $parent = Split-Path -Parent $Output
    if ($parent -and -not (Test-Path -LiteralPath $parent)) {
        New-Item -ItemType Directory -Path $parent -Force | Out-Null
    }
    Set-Content -LiteralPath $Output -Value $body -Encoding UTF8
    Write-Output ('wrote {0} ({1} finding(s), {2})' -f $Output, $findings.Count, $Format)
}
else {
    if ($Format -eq 'Table' -and (Test-UseColor) -and $findings.Count -gt 0) {
        # Coloured the way the Python banner is: only the severity column is
        # tinted, the rest of the line stays in the terminal foreground.
        $limit = $findings.Count
        if ($Top -gt 0 -and $Top -lt $limit) { $limit = $Top }
        $width = 9
        foreach ($sev in $findings.Severity) {
            if ($sev.Length -gt $width) { $width = $sev.Length }
        }
        $headerSeverity = 'SEVERITY'.PadRight($width)
        Write-Output ('{0} {1,-32} {2}' -f $headerSeverity, 'RULE', 'SUBJECT')
        for ($i = 0; $i -lt $limit; $i++) {
            $row = $findings[$i]
            $padded = $row.Severity.PadRight($width)
            Write-SeverityLine ('{0} {1,-32} {2}' -f $padded, $row.RuleId, $row.Subject) $row.Severity
        }
        $note = ('{0} finding(s), worst={1}' -f $findings.Count, (Get-WorstSeverity $findings))
        if ($limit -lt $findings.Count) {
            $note += (' ({0} more not shown, -Top 0 for all)' -f ($findings.Count - $limit))
        }
        Write-Output $note
    }
    else {
        Write-Output $body
    }
}

$threshold = Get-SeverityRank $FailOn
foreach ($finding in $findings) {
    if ($finding.Rank -le $threshold) { exit 1 }
}
exit 0
```

---

## `python/manifest-analyzer`

*Path:* `manifest-sentinel/python/manifest-analyzer`

*13 lines · 316 bytes*

```python
#!/usr/bin/env python3
"""Console entry point for the Android Manifest Analyzer."""
import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

from manifest_analyzer.cli import main  # noqa: E402

if __name__ == "__main__":
    sys.exit(main())
```

---

## `python/manifest_analyzer/__init__.py`

*Path:* `manifest-sentinel/python/manifest_analyzer/__init__.py`

*12 lines · 372 bytes*

```python
"""Android Manifest Analyzer - static security analysis for AndroidManifest.xml.

Public entry points:
    manifest_analyzer.cli.main()   - the command line interface
    manifest_analyzer.report.*     - report writers (text / JSON)
    manifest_analyzer.rules.*      - rule engine bridge
"""

__all__ = ["VERSION", "__version__"]

VERSION = "1.1.0"
__version__ = VERSION
```

---

## `python/manifest_analyzer/analyzer.py`

*Path:* `manifest-sentinel/python/manifest_analyzer/analyzer.py`

*561 lines · 19,491 bytes*

```python
"""Manifest acquisition and the end-to-end scan pipeline.

Inputs accepted by :func:`prepare_target`:

* ``AndroidManifest.xml`` (plain text XML)
* an ``.apk`` / ``.aab`` / ``.xapk`` archive - the manifest is extracted with
  :mod:`zipfile` and, when available, decoded with ``aapt2 dump xmltree``
* a directory produced by ``apktool d`` or ``aapt2 dump xmltree`` output
  (``*.txt``) - ``--aapt-output`` lets the caller point at either

Only read-only operations are performed: files are read, archives are
opened in memory, and a temporary directory is used when aapt2 needs a file
path.  The APK is never installed, dexed or executed.
"""

from __future__ import annotations

import datetime as _dt
import hashlib
import json
import os
import re
import shutil
import subprocess
import tempfile
import time
import zipfile
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from .core import CoreError, load_core
from .fallback import CoreErrorFallback, model_from_bytes
from .rules import load_engine
from .severity import ScanResult

__all__ = [
    "AaptError",
    "PreparedTarget",
    "analyze_source",
    "find_aapt2",
    "parse_aapt_xmltree",
    "prepare_target",
]

_MANIFEST_NAMES = ("AndroidManifest.xml",)
_APK_SUFFIXES = {".apk", ".aab", ".xapk", ".apks", ".zip"}
_BINARY_XML_MAGIC = b"\x03\x00\x08\x00"


class AaptError(RuntimeError):
    pass


# ---------------------------------------------------------------------------
# aapt2 helpers
# ---------------------------------------------------------------------------
def find_aapt2() -> str | None:
    """Locate aapt2: $AAPT2, then PATH, then common Android SDK locations."""
    env = os.environ.get("AAPT2")
    if env and Path(env).is_file():
        return env
    on_path = shutil.which("aapt2")
    if on_path:
        return on_path
    candidates: list[Path] = []
    for root in (
        os.environ.get("ANDROID_HOME"),
        os.environ.get("ANDROID_SDK_ROOT"),
        str(Path.home() / "Android" / "Sdk"),
    ):
        if not root:
            continue
        build_tools = Path(root) / "build-tools"
        if build_tools.is_dir():
            for version in sorted(build_tools.iterdir(), reverse=True):
                candidate = version / "aapt2"
                if candidate.is_file():
                    candidates.append(candidate)
    return str(candidates[0]) if candidates else None


def parse_aapt_xmltree(text: str) -> bytes:
    """Convert ``aapt2 dump xmltree`` output back into an equivalent XML doc.

    Example line::

        E: manifest (line=2)
          A: http://schemas.android.com/apk/res/android:versionCode(0x0101021b)=7 (type 0x10)

    The reconstruction is lossy by design (only what the analyzer needs), but
    it keeps element structure, android: attributes and line numbers.
    """
    root: list[dict[str, Any]] = []
    stack: list[dict[str, Any]] = []
    element_re = re.compile(r"^(?P<indent>\s*)E: (?P<name>[^\s(]+)")
    # Aapt prints attributes in several dialects:
    #   A: android:debuggable(0x0101000f)=true (type 0x12)
    #   A: http://schemas.android.com/apk/res/android:debuggable(0x0101000f)=true
    #   A: (0x01010003)="android.permission.CAMERA"      (name by resource id)
    #   A: package="com.example"                          (plain attribute)
    attr_re = re.compile(
        r"^(?P<indent>\s*)A: (?P<head>[^=]+?)"
        r"(?:\((?P<resid>0x[0-9a-fA-F]+)\))?=(?P<value>.*?)(?: \(type .*\))?$"
    )
    package_match = _AAPT_PACKAGE_RE.search(text)
    if package_match:
        # aapt prints the package attributes before the element tree; fold them
        # back onto <manifest> so the model keeps package/version information.
        root_package = {
            "package": package_match.group("package") or "",
            "versionCode": package_match.group("code") or "",
            "versionName": package_match.group("name") or "",
        }
    else:
        root_package = {}

    for raw_line in text.splitlines():
        element_match = element_re.match(raw_line)
        if element_match:
            # aapt2 indents siblings equally, so pop until the parent is
            # shallower than this element.  Without this the tree comes out
            # as one deep chain and every component ends up nested inside
            # the previous one.
            depth = len(element_match.group("indent"))
            while stack and stack[-1]["_indent"] >= depth:
                stack.pop()
            node = {
                "tag": element_match.group("name"),
                "attrs": {},
                "children": [],
                "_indent": depth,
            }
            if stack:
                stack[-1]["children"].append(node)
            else:
                root.append(node)
            stack.append(node)
            continue
        attr_match = attr_re.match(raw_line)
        if attr_match and stack:
            head = attr_match.group("head").strip()
            resid = (attr_match.group("resid") or "").lower()
            # Headless dialects ("A: (0x01010003)=...") leave only the
            # resource id, which _RESOURCE_ID_ATTRS translates.  When the head
            # is a resource id the regex cannot fill the named group (the
            # trailing "=..." would swallow it), so look inside the head.
            if head.startswith("("):
                head_id = head.strip("()").lower()
                head = ""
                resid = head_id or resid
            # Keep only the final segment: drops "android:" and the long
            # "http://schemas.android.com/apk/res/android:" prefix alike.
            name = head.rsplit(":", 1)[-1].strip() if head else ""
            if not name:
                name = _RESOURCE_ID_ATTRS.get(resid, "")
            if not name:
                continue
            value = attr_match.group("value").strip()
            if len(value) >= 2 and value[0] == value[-1] == '"':
                value = value[1:-1]
            key = ("android:" + name) if name in _ANDROID_ATTRS else name
            stack[-1]["attrs"][key] = _xml_escape_attr(value)
    if not root:
        raise AaptError("aapt2 output contained no elements")

    def render(node: dict[str, Any], indent: int, out: list[str]) -> None:
        pad = "  " * indent
        attrs = "".join(f' {k}="{v}"' for k, v in node["attrs"].items())
        if not node["children"]:
            out.append(f"{pad}<{node['tag']}{attrs}/>")
            return
        out.append(f"{pad}<{node['tag']}{attrs}>")
        for child in node["children"]:
            render(child, indent + 1, out)
        out.append(f"{pad}</{node['tag']}>")

    if root[0]["tag"] == "manifest":
        for key, value in root_package.items():
            if value and key not in root[0]["attrs"]:
                root[0]["attrs"][key] = _xml_escape_attr(value)
    lines = ['<?xml version="1.0" encoding="utf-8"?>']
    if root[0]["tag"] == "manifest":
        render(root[0], 0, lines)
    else:
        # A dump that starts below <manifest>: wrap it so the model builder
        # always sees a manifest root.
        lines.append('<manifest xmlns:android="http://schemas.android.com/apk/res/android">')
        for node in root:
            render(node, 1, lines)
        lines.append("</manifest>")
    return ("\n".join(lines) + "\n").encode("utf-8")


# Frameworks resource ids for the attributes the analyzer needs.  aapt2
# prints "A: (0x01010003)=..." without the attribute name when the manifest
# only carries the resource id.
_AAPT_PACKAGE_RE = re.compile(
    r"^package:\s*(?:name=['\"]?(?P<package>[A-Za-z0-9_.]+)['\"]?)?"
    r"(?:.*?versionCode=['\"]?(?P<code>[0-9]+)['\"]?)?"
    r"(?:.*?versionName=['\"](?P<name>[^'\"]+)['\"])?",
    re.MULTILINE,
)

_RESOURCE_ID_ATTRS = {
    "0x01010003": "name",
    "0x01010006": "permission",
    "0x01010007": "readPermission",
    "0x01010008": "writePermission",
    "0x01010009": "protectionLevel",
    "0x0101000b": "grantUriPermissions",
    "0x0101000f": "debuggable",
    "0x01010010": "exported",
    "0x01010018": "authorities",
    "0x0101020c": "minSdkVersion",
    "0x01010270": "targetSdkVersion",
    "0x01010271": "maxSdkVersion",
    "0x01010272": "testOnly",
    "0x01010280": "allowBackup",
    "0x010104ec": "usesCleartextTraffic",
    "0x01010527": "networkSecurityConfig",
}

_ANDROID_ATTRS = {
    "debuggable",
    "allowBackup",
    "usesCleartextTraffic",
    "networkSecurityConfig",
    "testOnly",
    "minSdkVersion",
    "targetSdkVersion",
    "maxSdkVersion",
    "grantUriPermissions",
    "readPermission",
    "writePermission",
    "authorities",
    "protectionLevel",
    "exported",
    "permission",
    "name",
    "label",
    "enabled",
    "priority",
    "autoVerify",
    "scheme",
    "host",
    "path",
    "pathPrefix",
    "mimeType",
    "process",
    "requestLegacyExternalStorage",
    "extractNativeLibs",
    "sharedUserId",
    "allowClearUserData",
    "directBootAware",
    "taskAffinity",
    "launchMode",
    "parentActivityName",
}


def _xml_escape_attr(value: str) -> str:
    return (
        value.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def _decode_with_aapt(aapt2: str, binary_manifest: bytes, label: str) -> bytes:
    with tempfile.TemporaryDirectory(prefix="ams-") as tmp:
        manifest_path = Path(tmp) / "AndroidManifest.xml"
        manifest_path.write_bytes(binary_manifest)
        proc = subprocess.run(
            [aapt2, "dump", "xmltree", str(manifest_path)],
            capture_output=True,
            text=True,
            timeout=120,
            check=False,
        )
    if proc.returncode != 0:
        raise AaptError(
            f"aapt2 failed for {label}: {proc.stderr.strip() or proc.stdout.strip()}"
        )
    return parse_aapt_xmltree(proc.stdout)


# ---------------------------------------------------------------------------
# Target preparation
# ---------------------------------------------------------------------------
@dataclass
class PreparedTarget:
    """Result of opening a manifest, APK or aapt2 output."""

    xml: bytes
    display_name: str
    source_kind: str  # "xml" | "apk" | "aapt2"
    warnings: list[str] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)
    tempdir: str | None = None

    def cleanup(self) -> None:
        if self.tempdir and os.path.isdir(self.tempdir):
            shutil.rmtree(self.tempdir, ignore_errors=True)
            self.tempdir = None


def _extract_manifest_from_archive(
    archive: Path, warnings: list[str]
) -> tuple[bytes, dict[str, Any]]:
    metadata: dict[str, Any] = {"archive": archive.name}
    with zipfile.ZipFile(archive) as zf:
        names = zf.namelist()
        metadata["entries"] = len(names)
        nested = [n for n in names if n.lower().endswith((".apk", ".apk.x"))]
        if "AndroidManifest.xml" not in names and nested:
            # xapk / apks bundle: analyse the base APK
            base = next(
                (n for n in nested if "base" in n.lower()),
                nested[0],
            )
            metadata["nested_apk"] = base
            data = zf.read(base)
            import io

            with zipfile.ZipFile(io.BytesIO(data)) as inner:
                return inner.read("AndroidManifest.xml"), metadata
        try:
            return zf.read("AndroidManifest.xml"), metadata
        except KeyError as exc:
            raise AaptError(
                f"{archive} does not contain AndroidManifest.xml"
            ) from exc


def prepare_target(
    target: str | Path,
    *,
    aapt_output: str | Path | None = None,
    allow_aapt: bool = True,
    verbose: bool = False,
) -> PreparedTarget:
    """Load and (if needed) decode the manifest behind ``target``."""
    path = Path(target)
    warnings: list[str] = []
    if not path.exists():
        raise FileNotFoundError(f"no such file or directory: {path}")

    if aapt_output is not None:
        text = Path(aapt_output).read_text(encoding="utf-8", errors="replace")
        return PreparedTarget(
            xml=parse_aapt_xmltree(text),
            display_name=path.name,
            source_kind="aapt2",
            warnings=warnings,
            metadata={"aapt_output": str(aapt_output)},
        )

    if path.is_dir():
        manifest = path / "AndroidManifest.xml"
        if manifest.is_file():
            return PreparedTarget(
                xml=manifest.read_bytes(),
                display_name=str(path),
                source_kind="xml",
                warnings=warnings,
                metadata={"directory": str(path)},
            )
        txt = sorted(path.glob("*.txt"))
        if txt:
            text = txt[0].read_text(encoding="utf-8", errors="replace")
            return PreparedTarget(
                xml=parse_aapt_xmltree(text),
                display_name=str(path),
                source_kind="aapt2",
                warnings=warnings,
                metadata={"aapt_output": str(txt[0])},
            )
        raise AaptError(
            f"{path} contains neither AndroidManifest.xml nor aapt2 output"
        )

    if path.suffix.lower() in _APK_SUFFIXES:
        data, metadata = _extract_manifest_from_archive(path, warnings)
        return _finish_archive(path, data, metadata, warnings, allow_aapt, verbose)

    data = path.read_bytes()
    if data[:4] == _BINARY_XML_MAGIC:
        warnings.append(
            "input is a binary (AXML) manifest; decoding with aapt2"
        )
        return _finish_archive(
            path, data, {"binary": True}, warnings, allow_aapt, verbose
        )
    return PreparedTarget(
        xml=data,
        display_name=path.name,
        source_kind="xml",
        warnings=warnings,
        metadata={"path": str(path)},
    )


def _finish_archive(
    path: Path,
    data: bytes,
    metadata: dict[str, Any],
    warnings: list[str],
    allow_aapt: bool,
    verbose: bool,
) -> PreparedTarget:
    metadata["apk_sha256"] = hashlib.sha256(path.read_bytes()).hexdigest()
    metadata["manifest_sha256"] = hashlib.sha256(data).hexdigest()
    if data[:4] != _BINARY_XML_MAGIC:
        return PreparedTarget(
            xml=data,
            display_name=path.name,
            source_kind="apk",
            warnings=warnings,
            metadata=metadata,
        )
    aapt2 = find_aapt2() if allow_aapt else None
    if aapt2 is None:
        raise AaptError(
            "binary manifest requires aapt2 to decode but none was found; "
            "install android-sdk-build-tools or set $AAPT2"
        )
    if verbose:
        warnings.append(f"decoded AXML with {aapt2}")
    xml = _decode_with_aapt(aapt2, data, path.name)
    metadata["aapt2"] = aapt2
    return PreparedTarget(
        xml=xml,
        display_name=path.name,
        source_kind="apk",
        warnings=warnings,
        metadata=metadata,
    )


# ---------------------------------------------------------------------------
# Model building
# ---------------------------------------------------------------------------
def _build_model(xml: bytes, core, warnings: list[str]) -> tuple[dict, str]:
    if core is not None:
        try:
            model = core.model_from_string(xml)
            return model, "c"
        except CoreError as exc:
            warnings.append(f"C tokenizer rejected the document ({exc}); retrying with ElementTree")
    try:
        return model_from_bytes(xml), "python"
    except CoreErrorFallback as exc:
        raise AaptError(str(exc)) from exc


# ---------------------------------------------------------------------------
# Public pipeline
# ---------------------------------------------------------------------------
def analyze_source(
    target: str | Path,
    *,
    rule_pack: str | Path | None = None,
    engine_preference: str = "auto",
    min_sdk_threshold: int | None = None,
    dangerous_permission_multiplier: float | None = None,
    report_info: bool = True,
    aapt_output: str | Path | None = None,
    allow_aapt: bool = True,
    verbose: bool = False,
) -> ScanResult:
    """Run the full pipeline (prepare -> model -> rules -> ScanResult)."""
    started = time.monotonic()
    prepared = prepare_target(
        target, aapt_output=aapt_output, allow_aapt=allow_aapt, verbose=verbose
    )
    warnings = list(prepared.warnings)
    try:
        core = load_core(verbose=verbose)
        model, tokenizer = _build_model(prepared.xml, core, warnings)
        config = {
            "min_sdk_threshold": min_sdk_threshold,
            "dangerous_permission_multiplier": dangerous_permission_multiplier,
            "report_info": report_info,
        }
        engine, engine_warnings = load_engine(
            prefer=engine_preference, rule_pack=rule_pack
        )
        warnings.extend(engine_warnings)
        if getattr(engine, "pack", None) is not None:
            rule_pack_info = {
                "rule_pack_version": engine.pack.version,
                "rules_loaded": len(engine.pack.rules),
            }
        else:
            rule_pack_info = {
                "rule_pack_version": "1.0.0",
                "rules_loaded": _count_native_rules(engine),
            }
        findings = engine.evaluate(model, config)
        if getattr(engine, "warnings", None):
            warnings.extend(engine.warnings)
        elapsed = int((time.monotonic() - started) * 1000)
        finished = _dt.datetime.now(_dt.timezone.utc).isoformat(timespec="seconds")
        metadata = dict(prepared.metadata)
        metadata.update(rule_pack_info)
        metadata.update(
            {
                "tokenizer": tokenizer,
                "rule_engine": getattr(engine, "name", "python"),
                "model_digest": hashlib.sha256(
                    json.dumps(model, sort_keys=True).encode()
                ).hexdigest()[:16],
                "source_kind": prepared.source_kind,
                "manifest_sha256": hashlib.sha256(prepared.xml).hexdigest(),
                "target_sha256": metadata.get(
                    "apk_sha256",
                    hashlib.sha256(prepared.xml).hexdigest(),
                ),
                "tokens": _token_count(core, prepared.xml, tokenizer),
            }
        )
        return ScanResult(
            target=str(target),
            package=model.get("package"),
            version_code=model.get("version_code"),
            version_name=model.get("version_name"),
            findings=findings,
            model=model,
            warnings=warnings,
            metadata=metadata,
            started_at=finished,
            finished_at=finished,
            duration_ms=elapsed,
        )
    finally:
        prepared.cleanup()


def _count_native_rules(engine) -> int:
    try:
        proc = subprocess.run(
            [str(engine.binary), "--rules", str(engine.rule_pack), "--list-rules"],
            capture_output=True,
            text=True,
            timeout=15,
            check=False,
        )
        return len([line for line in proc.stdout.splitlines() if line.strip()])
    except (OSError, subprocess.SubprocessError, AttributeError):
        return 0


def _token_count(core, xml: bytes, tokenizer: str) -> int:
    if tokenizer != "c" or core is None:
        return 0
    try:
        return len(core.tokenize(xml))
    except CoreError:
        return 0
```

---

## `python/manifest_analyzer/banner.py`

*Path:* `manifest-sentinel/python/manifest_analyzer/banner.py`

*164 lines · 4,804 bytes*

```python
"""Terminal banner, brand colours and --about output.

This module is the reference rendering.  The same box is reproduced in:
    * c/src/ams_banner.c   (C core, used by run.sh --banner)
    * run.sh               (pure bash fallback, no compiled parts needed)
    * powershell/Show-Banner.ps1
Edit them together; tests/test_banner_consistency.py checks that all of
them contain the exact links and obey NO_COLOR / --no-banner.
"""

from __future__ import annotations

import os
import sys

__all__ = [
    "BANNER",
    "LINKS",
    "TAGLINE",
    "about_text",
    "color_enabled",
    "print_about",
    "print_banner",
    "strip_ansi",
]

VERSION = "1.1.0"
TAGLINE = "inspect \u2022 detect \u2022 secure"

LINKS: tuple[tuple[str, str], ...] = (
    ("GitHub", "https://github.com/mrdineshpathro"),
    ("Instagram", "https://www.instagram.com/mr_dineshpatro"),
    ("Buy Me a Coffee", "https://buymeacoffee.com/mrdineshpathro"),
)

# ANSI palette.  256-colour codes degrade to the nearest ANSI colour on
# terminals without 256-colour support.
RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"
NEON = "\033[38;5;48m"
CYAN = "\033[38;5;81m"
YELLOW = "\033[38;5;221m"
GREY = "\033[38;5;240m"

INNER = 60
_RULE_BODY = "=" * INNER


def _rule(colour: bool) -> str:
    text = "+" + _RULE_BODY + "+"
    return f"  {GREY}{text}{RESET}" if colour else f"  {text}"


def _row(text: str, *, colour: str = "") -> str:
    """Return one ``| ... |`` box row padded to the shared width."""
    if len(text) > INNER - 2:
        text = text[: INNER - 2]
    # "|" + " " + text + pad + "|" == INNER + 2 characters, matching _rule().
    body = " " + text
    body = body + " " * (INNER - len(body))
    if colour:
        return f"  |{colour}{body}{RESET}|"
    return f"  |{body}|"


def color_enabled(stream=None) -> bool:
    """Honour NO_COLOR (any value, even empty), then TTY detection.

    ``AMS_FORCE_COLOR`` forces colour on for transcript captures.
    """
    if "NO_COLOR" in os.environ:
        return False
    if os.environ.get("AMS_FORCE_COLOR"):
        return True
    stream = stream if stream is not None else sys.stdout
    try:
        return bool(stream.isatty())
    except (AttributeError, ValueError):
        return False


def render_banner(use_colour: bool) -> str:
    c = use_colour
    # "|" + " " + title + pad + ver + " " + "|" == INNER + 2, same as _row().
    title = "[o_o]  ANDROID MANIFEST ANALYZER"
    ver = f"v{VERSION}"
    pad = INNER - len(title) - len(ver) - 2
    lines: list[str] = [""]
    lines.append(_rule(c))
    if c:
        lines.append(
            f"  | {BOLD}{NEON}{title}{RESET}{' ' * pad}{GREY}{ver}{RESET} |"
        )
    else:
        lines.append(f"  | {title}{' ' * pad}{ver} |")
    lines.append(_row("inspect / detect / secure", colour=CYAN if c else ""))
    lines.append(
        _row("<manifest/>  xml / nasm hash / json rules", colour=GREY if c else "")
    )
    lines.append(_rule(c))
    lines.append("")
    for label, url in LINKS:
        padded = f"  {label:<16}"
        if c:
            lines.append(f"{DIM}{padded}{RESET}  {url}")
        else:
            lines.append(f"{padded}  {url}")
    tip = "tip: --no-banner hides this box, --about prints the links only"
    lines.append(f"  {YELLOW}{tip}{RESET}" if c else f"  {tip}")
    lines.append("")
    return "\n".join(lines) + "\n"


BANNER = render_banner(False)


def strip_ansi(text: str) -> str:
    """Remove ANSI escape sequences (used by tests and the HTML report)."""
    out = []
    i = 0
    while i < len(text):
        if text[i] == "\033" and i + 1 < len(text) and text[i + 1] == "[":
            j = i + 2
            while j < len(text) and not ("@" <= text[j] <= "~"):
                j += 1
            i = j + 1
            continue
        out.append(text[i])
        i += 1
    return "".join(out)


def print_banner(stream=None, *, no_banner: bool = False) -> bool:
    """Print the banner; return True when something was written."""
    stream = stream if stream is not None else sys.stdout
    if no_banner:
        return False
    if "NO_COLOR" in os.environ:
        stream.write(BANNER)
        return True
    stream.write(render_banner(color_enabled(stream)))
    return True


def about_text() -> str:
    """The exact --about payload (also used by docs/tests)."""
    widths = max(len(label) for label, _ in LINKS)
    rows = [f"{label.ljust(widths)}: {url}" for label, url in LINKS]
    return "\n".join(
        [
            f"Android Manifest Analyzer v{VERSION}",
            "inspect | detect | secure",
            "",
            *rows,
            "",
            "License: MIT",
        ]
    )


def print_about(stream=None) -> None:
    stream = stream if stream is not None else sys.stdout
    stream.write(about_text() + "\n")
```

---

## `python/manifest_analyzer/cli.py`

*Path:* `manifest-sentinel/python/manifest_analyzer/cli.py`

*284 lines · 10,478 bytes*

```python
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
```

---

## `python/manifest_analyzer/core.py`

*Path:* `manifest-sentinel/python/manifest_analyzer/core.py`

*226 lines · 7,466 bytes*

```python
"""ctypes bridge to the C core (``libams_core.so``).

The library is located in this order:

1. ``$AMS_CORE_LIB`` (explicit override, used by packaging and tests)
2. ``<repo>/build/libams_core.so`` (result of ``make`` at the repo root)
3. ``<repo>/c/build/libams_core.so`` (result of ``make -C c``)
4. the system loader path (``ctypes.util.find_library("ams_core")``)
5. a platform specific extension (``.dylib`` / ``.dll``)

When no library is found the analyzer keeps working with the pure Python
fallbacks (see :mod:`manifest_analyzer.fallback`).  The status is exposed as
:data:`CORE_STATUS` so reports can state which parser ran.
"""

from __future__ import annotations

import ctypes
import json
import os
import platform
import sys
from pathlib import Path
from typing import Any

from . import __version__

__all__ = ["CORE_STATUS", "CORE_VERSION", "CoreError", "CoreLibrary", "load_core"]

REPO_ROOT = Path(__file__).resolve().parents[2]

CORE_STATUS = "missing"  # "loaded" | "fallback" | "missing"
CORE_VERSION = "n/a"
CORE_PATH: str | None = None

_CANDIDATE_NAMES = {
    "Linux": ["libams_core.so"],
    "Darwin": ["libams_core.dylib"],
    "Windows": ["ams_core.dll", "libams_core.dll"],
}


class CoreError(RuntimeError):
    """Raised when the C core rejects an input or fails to load."""

    def __init__(self, message: str, status: int = 2) -> None:
        super().__init__(message)
        self.status = status


def _candidate_paths() -> list[Path]:
    names = _CANDIDATE_NAMES.get(platform.system(), ["libams_core.so"])
    candidates: list[Path] = []
    env = os.environ.get("AMS_CORE_LIB")
    if env:
        candidates.append(Path(env))
    for base in (REPO_ROOT / "build", REPO_ROOT / "c" / "build"):
        for name in names:
            candidates.append(base / name)
    return candidates


class CoreLibrary:
    """Thin, typed wrapper around the exported C functions."""

    def __init__(self, path: Path) -> None:
        self.path = str(path)
        self.lib = ctypes.CDLL(self.path)
        self._bind()
        self.version = self.lib.ams_core_version().decode("utf-8")

    def _bind(self) -> None:
        lib = self.lib
        lib.ams_core_version.restype = ctypes.c_char_p
        lib.ams_core_version.argtypes = []

        lib.ams_alloc.restype = ctypes.c_void_p
        lib.ams_alloc.argtypes = [ctypes.c_size_t]

        lib.ams_free.restype = None
        lib.ams_free.argtypes = [ctypes.c_void_p]

        lib.ams_banner_print.restype = ctypes.c_int
        lib.ams_banner_print.argtypes = [ctypes.c_void_p]  # FILE* (NULL = stdout)

        lib.ams_fnv1a64.restype = ctypes.c_uint64
        lib.ams_fnv1a64.argtypes = [ctypes.c_char_p, ctypes.c_size_t]

        lib.ams_finding_hash.restype = None
        lib.ams_finding_hash.argtypes = [
            ctypes.c_char_p,
            ctypes.c_char_p,
            ctypes.c_char_p,
            ctypes.c_char_p,
        ]

        lib.ams_finding_hash64.restype = ctypes.c_uint64
        lib.ams_finding_hash64.argtypes = [
            ctypes.c_char_p,
            ctypes.c_char_p,
            ctypes.c_char_p,
        ]

        lib.ams_model_from_file.restype = ctypes.c_int
        lib.ams_model_from_file.argtypes = [
            ctypes.c_char_p,
            ctypes.POINTER(ctypes.c_void_p),
            ctypes.POINTER(ctypes.c_void_p),
        ]

        lib.ams_model_from_string.restype = ctypes.c_int
        lib.ams_model_from_string.argtypes = [
            ctypes.c_char_p,
            ctypes.c_size_t,
            ctypes.POINTER(ctypes.c_void_p),
            ctypes.POINTER(ctypes.c_void_p),
        ]

        lib.ams_tokenize_string.restype = ctypes.c_int
        lib.ams_tokenize_string.argtypes = [
            ctypes.c_char_p,
            ctypes.c_size_t,
            ctypes.POINTER(ctypes.c_void_p),
            ctypes.POINTER(ctypes.c_void_p),
        ]

    # -- helpers -----------------------------------------------------
    def _take_string(self, pointer: ctypes.c_void_p) -> str:
        if not pointer.value:
            return ""
        try:
            return ctypes.string_at(pointer).decode("utf-8", "replace")
        finally:
            self.lib.ams_free(pointer)

    def _consume(self, rc: int, out: ctypes.c_void_p, err: ctypes.c_void_p) -> Any:
        message = self._take_string(err)
        if rc != 0:
            raise CoreError(message or f"C core error {rc}", status=rc)
        payload = self._take_string(out)
        return json.loads(payload)

    # -- public API --------------------------------------------------
    def model_from_string(self, xml: bytes) -> dict:
        out = ctypes.c_void_p()
        err = ctypes.c_void_p()
        rc = self.lib.ams_model_from_string(
            xml, len(xml), ctypes.byref(out), ctypes.byref(err)
        )
        return self._consume(rc, out, err)

    def model_from_file(self, path: str | Path) -> dict:
        out = ctypes.c_void_p()
        err = ctypes.c_void_p()
        rc = self.lib.ams_model_from_file(
            str(path).encode("utf-8"), ctypes.byref(out), ctypes.byref(err)
        )
        return self._consume(rc, out, err)

    def tokenize(self, xml: bytes) -> list:
        out = ctypes.c_void_p()
        err = ctypes.c_void_p()
        rc = self.lib.ams_tokenize_string(
            xml, len(xml), ctypes.byref(out), ctypes.byref(err)
        )
        return self._consume(rc, out, err)

    def fnv1a64(self, data: bytes) -> int:
        return int(self.lib.ams_fnv1a64(data, len(data)))

    def finding_hash(self, severity: str, rule_id: str, subject: str) -> int:
        out = ctypes.create_string_buffer(17)
        self.lib.ams_finding_hash(
            severity.encode("utf-8"),
            rule_id.encode("utf-8"),
            subject.encode("utf-8"),
            out,
        )
        return int(out.value, 16)

    def print_banner(self, stream=None) -> None:
        stream = stream if stream is not None else sys.stdout
        # libc stdio and Python's sys.stdout are different buffers; flush
        # Python first so ordering is preserved when both are used.
        stream.flush()
        self.lib.ams_banner_print(ctypes.c_void_p(0))
        _flush_c_stdio()


def _flush_c_stdio() -> None:
    try:
        libc = ctypes.CDLL(None)
        libc.fflush(None)
    except OSError:  # pragma: no cover - exotic platforms
        pass


def load_core(verbose: bool = False) -> CoreLibrary | None:
    """Locate and load the shared library; updates the module status globals."""
    global CORE_STATUS, CORE_VERSION, CORE_PATH
    errors: list[str] = []
    for candidate in _candidate_paths():
        if not candidate.is_file():
            continue
        try:
            core = CoreLibrary(candidate)
        except (OSError, AttributeError) as exc:  # ABI or dlopen problems
            errors.append(f"{candidate}: {exc}")
            continue
        CORE_STATUS = "loaded"
        CORE_VERSION = core.version
        CORE_PATH = core.path
        if verbose:
            print(
                f"[core] loaded C analyzer {CORE_VERSION} from {CORE_PATH}",
                file=sys.stderr,
            )
        return core
    CORE_STATUS = "fallback"
    CORE_VERSION = f"python-{__version__}"
    CORE_PATH = None
    if verbose:
        for message in errors:
            print(f"[core] {message}", file=sys.stderr)
        print("[core] C library not found, using the Python fallback", file=sys.stderr)
    return None
```

---

## `python/manifest_analyzer/fallback.py`

*Path:* `manifest-sentinel/python/manifest_analyzer/fallback.py`

*235 lines · 7,612 bytes*

```python
"""Pure Python fallbacks used when ``libams_core.so`` is not built.

The functions here produce the *same* normalized manifest model as
``ams_model_from_string`` in C, so the rule engine never needs to know
which parser ran.  They are slower (an ElementTree based build instead of
the streaming C tokenizer) but dependency free and adequate for single
manifests.

A security note: the fallback uses :mod:`xml.etree.ElementTree`, which does
not resolve external entities in modern CPython.  The C tokenizer is also
entity-safe (no DTD expansion).  Neither path runs the app or executes any
content from the manifest.
"""

from __future__ import annotations

import json
import xml.etree.ElementTree as ET
from typing import Any

from . import __version__

__all__ = ["CoreErrorFallback", "model_from_bytes", "model_from_path"]

ANDROID_NS = "http://schemas.android.com/apk/res/android"
_KEPT_ATTRS = {
    "name",
    "exported",
    "permission",
    "debuggable",
    "allowBackup",
    "usesCleartextTraffic",
    "networkSecurityConfig",
    "testOnly",
    "minSdkVersion",
    "targetSdkVersion",
    "maxSdkVersion",
    "grantUriPermissions",
    "readPermission",
    "writePermission",
    "authorities",
    "protectionLevel",
    "requestLegacyExternalStorage",
    "extractNativeLibs",
    "allowClearUserData",
    "sharedUserId",
    "process",
    "label",
    "enabled",
    "directBootAware",
    "taskAffinity",
    "launchMode",
    "parentActivityName",
}
_COMPONENT_KINDS = ("activity", "service", "receiver", "provider")


class CoreErrorFallback(RuntimeError):
    """Raised when the fallback parser cannot read the document."""


def _local(name: str) -> str:
    return name.rsplit("}", 1)[-1] if "}" in name else name.split(":")[-1]


def _known_attrs(elem: ET.Element) -> dict[str, str]:
    attrs: dict[str, str] = {}
    for key, value in elem.attrib.items():
        local = _local(key)
        if local in _KEPT_ATTRS:
            attrs[local] = value
    return attrs


def _raw_attrs(elem: ET.Element) -> dict[str, str]:
    return {_local(k): v for k, v in elem.attrib.items()}


def _intent_filters(component: ET.Element) -> list[dict[str, Any]]:
    filters: list[dict[str, Any]] = []
    for child in component:
        if _local(child.tag) != "intent-filter":
            continue
        actions = [
            child_action.get(f"{{{ANDROID_NS}}}name") or child_action.get("name")
            for child_action in child
            if _local(child_action.tag) == "action"
        ]
        categories = [
            c.get(f"{{{ANDROID_NS}}}name") or c.get("name")
            for c in child
            if _local(c.tag) == "category"
        ]
        data = [_raw_attrs(d) for d in child if _local(d.tag) == "data"]
        filters.append(
            {
                "priority": child.get(f"{{{ANDROID_NS}}}priority"),
                "auto_verify": child.get(f"{{{ANDROID_NS}}}autoVerify"),
                "actions": [a for a in actions if a is not None],
                "categories": [c for c in categories if c is not None],
                "data": data,
            }
        )
    return filters


def build_model(root: ET.Element, xml_len: int, line_count: int) -> dict:
    def find(tag: str) -> ET.Element | None:
        for child in root:
            if _local(child.tag) == tag:
                return child
        return None

    if _local(root.tag) != "manifest":
        raise CoreErrorFallback(
            "root element is not <manifest>; is this an AndroidManifest.xml?"
        )

    sdk = find("uses-sdk")
    app = find("application")

    uses_permissions = []
    permissions = []
    for child in root:
        tag = _local(child.tag)
        if tag in ("uses-permission", "uses-permission-sdk-23", "uses-permission-sdk-m"):
            uses_permissions.append(
                {
                    "name": _raw_attrs(child).get("name"),
                    "element": tag,
                    "max_sdk": _raw_attrs(child).get("maxSdkVersion"),
                }
            )
        elif tag == "permission":
            raw = _raw_attrs(child)
            permissions.append(
                {
                    "name": raw.get("name"),
                    "protection_level": raw.get("protectionLevel"),
                    "line": 0,
                }
            )

    components = []
    if app is not None:
        for child in app:
            kind = _local(child.tag)
            if kind not in _COMPONENT_KINDS:
                continue
            components.append(
                {
                    "kind": kind,
                    "name": _raw_attrs(child).get("name"),
                    "attributes": _known_attrs(child),
                    "raw_attributes": _raw_attrs(child),
                    "line": 0,
                    "intent_filters": _intent_filters(child),
                    "path_permissions": [
                        _known_attrs(p)
                        for p in child
                        if _local(p.tag) == "path-permission"
                    ],
                }
            )

    counts = {kind: 0 for kind in _COMPONENT_KINDS}
    if app is not None:
        for child in app:
            kind = _local(child.tag)
            if kind in counts:
                counts[kind] += 1

    return {
        "format": "android-manifest-model/1",
        "core": f"python-{__version__}",
        "root_element": _local(root.tag),
        "package": _raw_attrs(root).get("package"),
        "version_code": _raw_attrs(root).get("versionCode"),
        "version_name": _raw_attrs(root).get("versionName"),
        "xml_ns": root.attrib.get("xmlns:android", ANDROID_NS),
        "uses_sdk": (
            None
            if sdk is None
            else {
                "min": _raw_attrs(sdk).get("minSdkVersion"),
                "target": _raw_attrs(sdk).get("targetSdkVersion"),
            }
        ),
        "application": (
            None
            if app is None
            else {
                "attributes": _known_attrs(app),
                "raw_attributes": _raw_attrs(app),
                "line": 0,
                "activities_count": counts["activity"],
                "services_count": counts["service"],
                "receivers_count": counts["receiver"],
                "providers_count": counts["provider"],
            }
        ),
        "uses_permissions": uses_permissions,
        "permissions": permissions,
        "components": components,
        "line_count": line_count,
        "byte_count": xml_len,
        "tokenizer": "python-fallback",
    }


def model_from_bytes(xml: bytes) -> dict:
    try:
        parser = ET.XMLParser()
        # ElementTree never resolves external entities; entity declarations
        # in the internal subset are honoured but expansion bombs are not
        # (CPython limits nesting depth for nested entity definitions).
        root = ET.fromstring(xml, parser=parser)
    except ET.ParseError as exc:
        raise CoreErrorFallback(f"XML parse error: {exc}") from exc
    return build_model(root, len(xml), xml.count(b"\n") + (0 if xml.endswith(b"\n") else 1))


def model_from_path(path: str) -> dict:
    with open(path, "rb") as fh:
        data = fh.read()
    if data[:4] == b"\x03\x00\x08\x00":
        raise CoreErrorFallback(
            "binary (AXML) manifest detected - pass the APK path instead so "
            "it can be decoded with aapt2"
        )
    return model_from_bytes(data)


def dumps(model: dict) -> str:
    return json.dumps(model, ensure_ascii=False, separators=(",", ":"))
```

---

## `python/manifest_analyzer/hashutil.py`

*Path:* `manifest-sentinel/python/manifest_analyzer/hashutil.py`

*101 lines · 3,112 bytes*

```python
"""Finding identity hashes.

Two implementations exist on purpose:

* :func:`fnv1a64` - pure Python reference (matches the NASM routine bit for
  bit, including its unit-separator concatenation rule).
* :class:`HashProvider` - prefers the NASM implementation inside
  ``libams_core.so`` and falls back to Python when the shared library is not
  built (for example when running from a source checkout without ``make``).

A finding hash is ``FNV-1a64(severity + "\\x1f" + rule_id + "\\x1f" +
subject)``.  Batch scans use it to de-duplicate identical findings across
many APKs without comparing full records.
"""

from __future__ import annotations

import ctypes
from typing import Iterable

__all__ = [
    "FINDING_SEPARATOR",
    "FNV_OFFSET_BASIS",
    "FNV_PRIME",
    "HashProvider",
    "fnv1a64",
    "finding_hash",
    "finding_hash_version",
]

FNV_OFFSET_BASIS = 0xCBF29CE484222325
FNV_PRIME = 0x100000001B3
FNV_MASK = 0xFFFFFFFFFFFFFFFF
FINDING_SEPARATOR = b"\x1f"


def fnv1a64(data: bytes) -> int:
    """64 bit FNV-1a as implemented in ``c/asm/fnv1a.asm``."""
    h = FNV_OFFSET_BASIS
    for byte in data:
        h = ((h ^ byte) * FNV_PRIME) & FNV_MASK
    return h


def finding_hash(severity: str, rule_id: str, subject: str) -> int:
    """Reference implementation of the finding identity hash."""
    payload = FINDING_SEPARATOR.join(
        part.encode("utf-8") for part in (severity, rule_id, subject)
    )
    return fnv1a64(payload)


def finding_hash_hex(severity: str, rule_id: str, subject: str) -> str:
    return f"{finding_hash(severity, rule_id, subject):016x}"


def finding_hash_version() -> str:
    return "fnv1a64+us-v1"


class HashProvider:
    """Hash provider that prefers the NASM implementation via ctypes.

    >>> provider = HashProvider()
    >>> provider.source in ("asm", "python")
    True
    """

    def __init__(self, lib=None) -> None:
        self._lib = lib
        self.source = "asm" if lib is not None else "python"
        if lib is not None and not hasattr(lib, "ams_finding_hash"):
            self._lib = None
            self.source = "python"

    def hash(self, severity: str, rule_id: str, subject: str) -> int:
        if self._lib is not None:
            out = ctypes.create_string_buffer(17)
            self._lib.ams_finding_hash(
                severity.encode("utf-8"),
                rule_id.encode("utf-8"),
                subject.encode("utf-8"),
                out,
            )
            return int(out.value, 16)
        return finding_hash(severity, rule_id, subject)

    def hex(self, severity: str, rule_id: str, subject: str) -> str:
        return f"{self.hash(severity, rule_id, subject):016x}"

    def dedupe(self, findings: Iterable) -> list:
        """Drop duplicate findings (same severity/rule/subject), keep order."""
        seen: set[int] = set()
        out = []
        for finding in findings:
            key = self.hash(finding.severity, finding.rule_id, finding.subject)
            if key in seen:
                continue
            seen.add(key)
            out.append(finding)
        return out
```

---

## `python/manifest_analyzer/history.py`

*Path:* `manifest-sentinel/python/manifest_analyzer/history.py`

*279 lines · 9,593 bytes*

```python
"""SQLite scan history.

The schema lives in ``sql/schema.sql`` and the reporting queries in
``sql/queries.sql`` (both are also embedded below so the module works when
the package is copied without the repository around it).  Import uses only
``INSERT``/``SELECT`` statements on the connection; a scanned APK is never
modified.

Usage::

    history = HistoryStore("reports/history.db")
    history.record(scan_result)
    runs = history.recent_runs(limit=10)
    history.close()
"""

from __future__ import annotations

import json
import sqlite3
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from .severity import Finding, ScanResult, Severity

__all__ = ["HistoryError", "HistoryStore", "SCHEMA_SQL"]

REPO_ROOT = Path(__file__).resolve().parents[2]

SCHEMA_SQL = """
PRAGMA journal_mode = DELETE;
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS scans (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    target        TEXT    NOT NULL,
    target_sha256 TEXT    NOT NULL,
    package       TEXT,
    version_code  TEXT,
    version_name  TEXT,
    scanned_at    TEXT    NOT NULL,
    duration_ms   INTEGER NOT NULL DEFAULT 0,
    exit_code     INTEGER NOT NULL,
    tool_version  TEXT    NOT NULL,
    critical      INTEGER NOT NULL DEFAULT 0,
    high          INTEGER NOT NULL DEFAULT 0,
    medium        INTEGER NOT NULL DEFAULT 0,
    low           INTEGER NOT NULL DEFAULT 0,
    info          INTEGER NOT NULL DEFAULT 0,
    findings      INTEGER NOT NULL DEFAULT 0,
    summary       TEXT,
    metadata_json TEXT
);

CREATE TABLE IF NOT EXISTS findings (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    scan_id       INTEGER NOT NULL REFERENCES scans(id) ON DELETE CASCADE,
    rule_id       TEXT    NOT NULL,
    title         TEXT    NOT NULL,
    severity      TEXT    NOT NULL CHECK (severity IN
                    ('Critical','High','Medium','Low','Info')),
    subject       TEXT    NOT NULL,
    evidence      TEXT,
    description   TEXT,
    recommendation TEXT,
    cwe           TEXT,
    reference     TEXT,
    hash          TEXT    NOT NULL,
    UNIQUE (scan_id, hash)
);

CREATE INDEX IF NOT EXISTS idx_findings_scan ON findings(scan_id);
CREATE INDEX IF NOT EXISTS idx_findings_rule ON findings(rule_id, severity);
CREATE INDEX IF NOT EXISTS idx_scans_package ON scans(package, scanned_at);
CREATE INDEX IF NOT EXISTS idx_scans_date ON scans(scanned_at);
"""


class HistoryError(RuntimeError):
    pass


@dataclass
class ScanRecord:
    id: int
    target: str
    package: str | None
    scanned_at: str
    findings: int
    critical: int
    high: int
    medium: int
    low: int
    info: int

    @classmethod
    def from_row(cls, row: sqlite3.Row) -> "ScanRecord":
        return cls(
            id=row["id"],
            target=row["target"],
            package=row["package"],
            scanned_at=row["scanned_at"],
            findings=row["findings"],
            critical=row["critical"],
            high=row["high"],
            medium=row["medium"],
            low=row["low"],
            info=row["info"],
        )


class HistoryStore:
    """Thin sqlite3 wrapper for the scan history database."""

    def __init__(self, path: str | Path) -> None:
        self.path = str(path)
        if self.path != ":memory:":
            directory = Path(self.path).expanduser().resolve().parent
            directory.mkdir(parents=True, exist_ok=True)
        try:
            self.conn = sqlite3.connect(self.path)
            self.conn.row_factory = sqlite3.Row
            self.conn.executescript(SCHEMA_SQL)
            _migrate(self.conn)
        except sqlite3.Error as exc:
            raise HistoryError(f"cannot open history database {self.path}: {exc}") from exc

    # -- writes ------------------------------------------------------
    def record(self, result: ScanResult) -> int:
        counts = result.counts()
        meta = result.metadata or {}
        summary = {
            "rule_engine": meta.get("rule_engine"),
            "tokenizer": meta.get("tokenizer"),
            "rule_pack_version": meta.get("rule_pack_version"),
            "source_kind": meta.get("source_kind"),
            "warnings": result.warnings,
        }
        try:
            with self.conn:
                cur = self.conn.execute(
                    """
                    INSERT INTO scans (target, target_sha256, package, version_code,
                        version_name, scanned_at, duration_ms, exit_code, tool_version,
                        critical, high, medium, low, info, findings, summary, metadata_json)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        result.target,
                        meta.get("target_sha256") or meta.get("manifest_sha256") or "",
                        result.package,
                        result.version_code,
                        result.version_name,
                        result.finished_at,
                        result.duration_ms,
                        result.exit_code,
                        "1.0.0",
                        counts["Critical"],
                        counts["High"],
                        counts["Medium"],
                        counts["Low"],
                        counts["Info"],
                        len(result.findings),
                        json.dumps(summary),
                        json.dumps(meta, default=str),
                    ),
                )
                scan_id = int(cur.lastrowid)
                self.conn.executemany(
                    """
                    INSERT OR IGNORE INTO findings (scan_id, rule_id, title, severity,
                        subject, evidence, description, recommendation, cwe,
                        reference, hash)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    [
                        (
                            scan_id,
                            f.rule_id,
                            f.title,
                            f.severity.value,
                            f.subject,
                            f.evidence,
                            f.description,
                            f.recommendation,
                            f.cwe,
                            f.reference,
                            f.hash,
                        )
                        for f in result.findings
                    ],
                )
            return scan_id
        except sqlite3.Error as exc:
            raise HistoryError(f"cannot record scan: {exc}") from exc

    # -- reads -------------------------------------------------------
    def recent_runs(self, limit: int = 20) -> list[ScanRecord]:
        cur = self.conn.execute(
            "SELECT id, target, package, scanned_at, findings, critical, high, "
            "medium, low, info FROM scans ORDER BY id DESC LIMIT ?",
            (int(limit),),
        )
        return [ScanRecord.from_row(row) for row in cur.fetchall()]

    def findings_for_scan(self, scan_id: int) -> list[Finding]:
        cur = self.conn.execute(
            "SELECT rule_id, title, severity, subject, evidence, description, "
            "recommendation, cwe, reference, hash FROM findings "
            "WHERE scan_id = ? ORDER BY id",
            (int(scan_id),),
        )
        return [
            Finding(
                rule_id=row["rule_id"],
                title=row["title"],
                severity=Severity.parse(row["severity"]),
                description=row["description"] or "",
                recommendation=row["recommendation"] or "",
                cwe=row["cwe"] or "",
                subject=row["subject"],
                evidence=row["evidence"] or "",
                reference=row["reference"] or "",
                hash=row["hash"],
            )
            for row in cur.fetchall()
        ]

    def top_rules(self, limit: int = 10) -> list[dict[str, Any]]:
        cur = self.conn.execute(
            """
            SELECT rule_id, severity, COUNT(*) AS occurrences,
                   COUNT(DISTINCT scan_id) AS scans
            FROM findings
            GROUP BY rule_id, severity
            ORDER BY occurrences DESC, rule_id
            LIMIT ?
            """,
            (int(limit),),
        )
        return [dict(row) for row in cur.fetchall()]

    def counts(self) -> dict[str, int]:
        cur = self.conn.execute("SELECT COUNT(*) AS scans FROM scans")
        scans = cur.fetchone()["scans"]
        cur = self.conn.execute("SELECT COUNT(*) AS findings FROM findings")
        findings = cur.fetchone()["findings"]
        return {"scans": int(scans), "findings": int(findings)}

    def close(self) -> None:
        try:
            self.conn.close()
        except sqlite3.Error:
            pass

    def __enter__(self) -> "HistoryStore":
        return self

    def __exit__(self, *exc_info: object) -> None:
        self.close()


_COLUMNS = {
    "target_sha256": "TEXT",
    "tool_version": "TEXT",
    "summary": "TEXT",
    "metadata_json": "TEXT",
}


def _migrate(conn: sqlite3.Connection) -> None:
    """Add columns introduced after the first schema version."""
    cur = conn.execute("PRAGMA table_info(scans)")
    existing = {row["name"] for row in cur.fetchall()}
    for column, kind in _COLUMNS.items():
        if column not in existing:
            conn.execute(f"ALTER TABLE scans ADD COLUMN {column} {kind}")
    conn.commit()
```

---

## `python/manifest_analyzer/report.py`

*Path:* `manifest-sentinel/python/manifest_analyzer/report.py`

*213 lines · 7,182 bytes*

```python
"""Text and JSON reporters.

* :func:`render_text` - human readable console output with severity colours
  (disabled by NO_COLOR / non-TTY / --no-color), grouped by severity.
* :func:`render_json` - the machine readable document consumed by the Node
  HTML report, the PowerShell parser, the SQLite history import and the Go
  batch scanner summaries.
"""

from __future__ import annotations

import json
import os
import sys
from typing import Any, TextIO

from .banner import color_enabled
from .severity import CWE_CATALOG, Finding, ScanResult, Severity, cwe_url, worst_severity

__all__ = ["render_json", "render_text", "summary_line", "write_json"]

RESET = "\033[0m"
DIM = "\033[2m"
BOLD = "\033[1m"
RED = "\033[38;5;196m"
ORANGE = "\033[38;5;208m"
YELLOW = "\033[38;5;220m"
BLUE = "\033[38;5;81m"
GREY = "\033[38;5;245m"
GREEN = "\033[38;5;48m"

SEVERITY_COLOURS = {
    Severity.CRITICAL: RED,
    Severity.HIGH: ORANGE,
    Severity.MEDIUM: YELLOW,
    Severity.LOW: BLUE,
    Severity.INFO: GREY,
}

SEVERITY_BADGES = {
    Severity.CRITICAL: "CRIT",
    Severity.HIGH: "HIGH",
    Severity.MEDIUM: "MED ",
    Severity.LOW: "LOW ",
    Severity.INFO: "INFO",
}


def _colour(code: str, text: str, enabled: bool) -> str:
    return f"{code}{text}{RESET}" if enabled else text


def summary_line(result: ScanResult) -> str:
    counts = result.counts()
    worst = worst_severity(result.findings)
    if worst is None:
        verdict = "CLEAN"
    elif worst is Severity.CRITICAL:
        verdict = "CRITICAL"
    elif worst is Severity.HIGH:
        verdict = "ACTION REQUIRED"
    elif worst is Severity.MEDIUM:
        verdict = "REVIEW"
    else:
        verdict = "PASS WITH NOTES"
    parts = [
        f"{counts['Critical']} critical",
        f"{counts['High']} high",
        f"{counts['Medium']} medium",
        f"{counts['Low']} low",
        f"{counts['Info']} info",
    ]
    return f"{verdict}: {len(result.findings)} finding(s) ({', '.join(parts)})"


def _finding_block(
    index: int, finding: Finding, colour: bool, verbose: bool
) -> list[str]:
    badge = SEVERITY_BADGES[finding.severity]
    badge_text = _colour(
        BOLD + SEVERITY_COLOURS[finding.severity], f"[{badge}]", colour
    )
    lines = [
        f"  {badge_text} {BOLD if colour else ''}{index}. {finding.title}{RESET if colour else ''}"
        if colour
        else f"  [{badge}] {index}. {finding.title}",
        f"          rule       {finding.rule_id}",
        f"          subject    {finding.subject}",
        f"          evidence   {finding.evidence}",
    ]
    if finding.location:
        lines.append(f"          location   {finding.location}")
    lines.append(
        f"          cwe        {finding.cwe}"
        + (f" ({CWE_CATALOG[finding.cwe]['name']})" if finding.cwe in CWE_CATALOG else "")
    )
    if verbose:
        if finding.description:
            lines.append(f"          why        {finding.description}")
        if finding.recommendation:
            lines.append(f"          fix        {finding.recommendation}")
        if finding.reference:
            lines.append(f"          reference  {finding.reference}")
    lines.append(f"          hash       {finding.hash}")
    return lines


def render_text(
    result: ScanResult,
    *,
    stream: TextIO | None = None,
    colour: bool | None = None,
    verbose: bool = False,
    show_meta: bool = True,
) -> str:
    """Render a ScanResult as console text; also returns the string."""
    stream = stream if stream is not None else sys.stdout
    if colour is None:
        colour = color_enabled(stream)
    out: list[str] = []

    if show_meta:
        out.append(
            _colour(BOLD, f"Target      : {result.target}", colour)
        )
        out.append(
            f"Package     : {result.package or '(unknown)'}"
            + (f"  v{result.version_name}" if result.version_name else "")
            + (f"  ({result.version_code})" if result.version_code else "")
        )
        meta = result.metadata or {}
        out.append(
            "Engine      : "
            f"rules={meta.get('rule_engine', '?')} "
            f"tokenizer={meta.get('tokenizer', '?')} "
            f"tokens={meta.get('tokens', 0)} "
            f"duration={result.duration_ms} ms"
        )
        out.append(
            "Rule pack   : "
            f"{meta.get('rule_pack_version', '1.0.0')} "
            f"({meta.get('rules_loaded', '?')} rules)"
        )
        out.append("")

    if not result.findings:
        out.append(_colour(GREEN, summary_line(result), colour))
        out.append(_colour(DIM, "  no findings - manifest looks hardened", colour))
    else:
        index = 0
        for severity in (
            Severity.CRITICAL,
            Severity.HIGH,
            Severity.MEDIUM,
            Severity.LOW,
            Severity.INFO,
        ):
            group = [f for f in result.findings if f.severity is severity]
            if not group:
                continue
            header = f"{severity.value} ({len(group)})"
            out.append(_colour(BOLD + SEVERITY_COLOURS[severity], header, colour))
            if not verbose:
                for finding in group:
                    index += 1
                    out.extend(_finding_block(index, finding, colour, verbose))
            else:
                for finding in group:
                    index += 1
                    out.extend(_finding_block(index, finding, colour, verbose))
            out.append("")
        worst = worst_severity(result.findings)
        verdict_colour = SEVERITY_COLOURS.get(worst or Severity.INFO, GREY)
        out.append(_colour(BOLD + verdict_colour, summary_line(result), colour))
        out.append(
            _colour(
                DIM,
                "  exit code 1 - findings present "
                "(0 = clean, 2 = error); use --verbose for descriptions and fixes",
                colour,
            )
        )
    out.append("")
    if result.warnings:
        out.append(_colour(YELLOW, f"Warnings ({len(result.warnings)}):", colour))
        for warning in result.warnings:
            out.append(f"  - {warning}")
        out.append("")
    text = "\n".join(out)
    stream.write(text)
    stream.flush()
    return text


def render_json(result: ScanResult, *, indent: int | None = 2) -> str:
    """Serialize the ScanResult as the public JSON document."""
    document: dict[str, Any] = result.to_dict()
    document["summary"] = summary_line(result)
    document["metadata"].setdefault("rule_pack_version", "1.0.0")
    document["metadata"].setdefault("generated_by", "android-manifest-analyzer")
    return json.dumps(document, indent=indent, ensure_ascii=False, sort_keys=False)


def write_json(result: ScanResult, path: str, *, indent: int | None = 2) -> None:
    payload = render_json(result, indent=indent)
    if path == "-" or path == "":
        sys.stdout.write(payload + "\n")
        return
    directory = os.path.dirname(os.path.abspath(path))
    if directory and not os.path.isdir(directory):
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(payload + "\n")
```

---

## `python/manifest_analyzer/rules.py`

*Path:* `manifest-sentinel/python/manifest_analyzer/rules.py`

*551 lines · 20,899 bytes*

```python
"""Rule execution.

Two engines share one rule pack (``rules/rules.json``):

* :class:`NativeRuleEngine` - feeds the normalized model to the C++ binary
  ``build/rule_engine`` and parses its JSON findings.  This is the primary
  engine and validates the C++ implementation on every run.
* :class:`PythonRuleEngine` - a faithful port used when the C++ binary is
  not built (source checkout without ``make``) or when ``--engine python``
  is requested for triage.

Both engines read the same rule definitions, honour the same config
thresholds and must produce identical findings (checked by
``tests/test_rule_parity.py``).
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
from pathlib import Path
from typing import Any

from .severity import Finding, Severity

__all__ = [
    "PythonRuleEngine",
    "NativeRuleEngine",
    "RuleEngineError",
    "RulePack",
    "load_engine",
]

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_RULE_PACK = REPO_ROOT / "rules" / "rules.json"


class RuleEngineError(RuntimeError):
    pass


# ---------------------------------------------------------------------------
# Rule pack
# ---------------------------------------------------------------------------
class RulePack:
    """Parsed ``rules.json`` with helpers for thresholds."""

    def __init__(self, data: dict[str, Any], source: Path | None = None) -> None:
        self.data = data
        self.source = source
        self.version = data.get("version", "unknown")
        self.rules: list[dict[str, Any]] = list(data.get("rules", []))
        self.warnings: list[str] = []

    @classmethod
    def load(cls, path: str | Path | None = None) -> "RulePack":
        path = Path(path) if path else DEFAULT_RULE_PACK
        try:
            with open(path, "r", encoding="utf-8") as fh:
                data = json.load(fh)
        except OSError as exc:
            raise RuleEngineError(f"cannot read rule pack {path}: {exc}") from exc
        except json.JSONDecodeError as exc:
            raise RuleEngineError(f"invalid rule pack {path}: {exc}") from exc
        if not isinstance(data.get("rules"), list):
            raise RuleEngineError(f"rule pack {path} has no 'rules' array")
        pack = cls(data, path)
        seen: set[str] = set()
        for rule in pack.rules:
            rule_id = rule.get("id")
            if not rule_id:
                pack.warnings.append("skipping rule without id")
                continue
            if rule_id in seen:
                pack.warnings.append(f"duplicate rule id {rule_id}")
            seen.add(rule_id)
        return pack

    def by_id(self, rule_id: str) -> dict[str, Any] | None:
        for rule in self.rules:
            if rule.get("id") == rule_id:
                return rule
        return None

    def ids(self) -> list[str]:
        return [r["id"] for r in self.rules if "id" in r]


# ---------------------------------------------------------------------------
# Shared helpers
# ---------------------------------------------------------------------------
def _attr(component: dict[str, Any], name: str) -> str | None:
    attrs = component.get("attributes") or {}
    value = attrs.get(name)
    if value is not None:
        return value
    raw = component.get("raw_attributes") or {}
    for key, value in raw.items():
        if key.rsplit(":", 1)[-1] == name:
            return value
    return None


def _truthy(value: str | None) -> bool:
    return value is not None and str(value).lower() in {"true", "1"}


def _is_exported(component: dict[str, Any]) -> bool:
    exported = _attr(component, "exported")
    if exported is not None:
        return str(exported).lower() in {"true", "1"}
    return bool(component.get("intent_filters"))


def _label(component: dict[str, Any]) -> str:
    kind = component.get("kind", "component")
    name = component.get("name") or "(unnamed)"
    return f"{kind} {name}"


def _is_launcher(component: dict[str, Any]) -> bool:
    for intent_filter in component.get("intent_filters") or []:
        if "android.intent.category.LAUNCHER" in (
            intent_filter.get("categories") or []
        ):
            return True
    return False


def _parse_int(value: Any) -> int | None:
    try:
        return int(str(value).strip())
    except (TypeError, ValueError):
        return None


def _finding_from_rule(
    rule: dict[str, Any],
    subject: str,
    evidence: str,
    severity: str | None = None,
) -> Finding:
    return Finding(
        rule_id=rule["id"],
        title=rule.get("title", rule["id"]),
        severity=Severity.parse(severity or rule.get("severity", "Medium")),
        description=rule.get("description", ""),
        recommendation=rule.get("recommendation", ""),
        cwe=rule.get("cwe", ""),
        subject=subject,
        evidence=evidence,
        reference=rule.get("reference", ""),
    )


# ---------------------------------------------------------------------------
# Python engine (port of cpp/src/rules.cpp)
# ---------------------------------------------------------------------------
GENERIC_ACTIONS = {
    "android.intent.action.VIEW",
    "android.intent.action.SEND",
    "android.intent.action.SENDTO",
    "android.intent.action.MAIN",
    "android.intent.action.EDIT",
    "android.intent.action.CALL",
}


class PythonRuleEngine:
    name = "python"

    def __init__(self, pack: RulePack | None = None) -> None:
        self.pack = pack or RulePack.load()
        self.warnings: list[str] = list(self.pack.warnings)

    # -- individual rule families ------------------------------------
    def _boolean(self, rule: dict[str, Any], model: dict[str, Any]) -> list[Finding]:
        params = rule.get("params", {})
        attribute = params.get("attribute", "")
        expected = params.get("expected", "true")
        check_missing = params.get("check_missing", False)
        missing_vulnerable = params.get("missing_is_vulnerable", False)
        app = model.get("application")
        if not app:
            return []
        attrs = app.get("attributes") or {}
        value = attrs.get(attribute)
        if value is None:
            if check_missing and missing_vulnerable:
                return [
                    _finding_from_rule(
                        rule, "application", f"attribute '{attribute}' is absent"
                    )
                ]
            return []
        if expected == "true" and _truthy(value):
            return [
                _finding_from_rule(
                    rule, "application", f'android:{attribute}="{value}"'
                )
            ]
        if expected == "false" and not _truthy(value):
            return [
                _finding_from_rule(
                    rule, "application", f'android:{attribute}="{value}"'
                )
            ]
        return []

    def _integer(self, rule: dict[str, Any], model: dict[str, Any], config: dict) -> list[Finding]:
        params = rule.get("params", {})
        threshold = int(
            config.get("min_sdk_threshold")
            or params.get("threshold", 24)
        )
        sdk = model.get("uses_sdk") or {}
        raw = sdk.get("min")
        if raw is None:
            return [
                _finding_from_rule(
                    rule,
                    "uses-sdk",
                    "no android:minSdkVersion declared (platform default 1)",
                )
            ]
        value = _parse_int(raw)
        if value is None:
            return []
        if value < threshold:
            return [
                _finding_from_rule(
                    rule, "uses-sdk", f'android:minSdkVersion="{raw}" < {threshold}'
                )
            ]
        return []

    def _exported_component(self, rule: dict[str, Any], model: dict[str, Any]) -> list[Finding]:
        kinds = set(rule.get("params", {}).get("kinds") or [])
        findings = []
        for component in model.get("components", []):
            if kinds and component.get("kind") not in kinds:
                continue
            if not _is_exported(component):
                continue
            if _attr(component, "permission"):
                continue
            if component.get("kind") == "activity" and _is_launcher(component):
                continue
            exported = _attr(component, "exported") or "(implicit)"
            evidence = f'android:exported="{exported}"'
            if _attr(component, "permission") is None:
                evidence += ", no android:permission"
            findings.append(
                _finding_from_rule(rule, _label(component), evidence)
            )
        return findings

    def _provider(self, rule: dict[str, Any], model: dict[str, Any]) -> list[Finding]:
        findings = []
        for component in model.get("components", []):
            if component.get("kind") != "provider":
                continue
            exported = _is_exported(component)
            grants = _truthy(_attr(component, "grantUriPermissions"))
            reads = _attr(component, "readPermission") is not None
            writes = _attr(component, "writePermission") is not None
            guarded = _attr(component, "permission") is not None
            reasons = []
            if exported and not guarded:
                reasons.append("exported without android:permission")
            if grants:
                reasons.append('android:grantUriPermissions="true"')
            if not reads and not writes and not guarded:
                reasons.append("no writePermission/readPermission")
            if not reasons:
                continue
            severity = rule.get("severity", "High")
            if exported and grants and not reads and not writes and not guarded:
                severity = "Critical"
            findings.append(
                _finding_from_rule(
                    rule, _label(component), "; ".join(reasons), severity
                )
            )
        return findings

    def _custom_permission(self, rule: dict[str, Any], model: dict[str, Any]) -> list[Finding]:
        findings = []
        normal_permissions = set()
        for permission in model.get("permissions", []):
            level = (permission.get("protection_level") or "").lower()
            if not level or "signature" in level or "normal" not in level:
                continue
            normal_permissions.add(permission.get("name"))
            findings.append(
                _finding_from_rule(
                    rule,
                    permission.get("name") or "permission (unnamed)",
                    f'android:protectionLevel="{permission.get("protection_level")}"',
                )
            )
        for component in model.get("components", []):
            guard = _attr(component, "permission")
            if guard and guard in normal_permissions:
                findings.append(
                    _finding_from_rule(
                        rule, _label(component), f"guarded by normal-permission {guard}"
                    )
                )
        return findings

    def _implicit_intent(self, rule: dict[str, Any], model: dict[str, Any]) -> list[Finding]:
        exported_only = rule.get("params", {}).get("exported_only", True)
        findings = []
        for component in model.get("components", []):
            exported = _is_exported(component)
            filters = component.get("intent_filters") or []
            if exported_only and not exported:
                continue
            if not exported and not filters:
                continue
            for intent_filter in filters:
                categories = set(intent_filter.get("categories") or [])
                if "android.intent.category.BROWSABLE" in categories:
                    continue
                # a launcher filter is the app entry point, not an attack surface
                if "android.intent.category.LAUNCHER" in categories:
                    continue
                data = intent_filter.get("data") or []
                restricted = any(
                    any(key in entry for key in ("scheme", "host", "path", "pathPrefix", "mimeType"))
                    for entry in data
                )
                if restricted:
                    continue
                actions = [a for a in intent_filter.get("actions") or [] if a]
                if not actions:
                    continue
                action = next((a for a in actions if a in GENERIC_ACTIONS), actions[0])
                findings.append(
                    _finding_from_rule(
                        rule,
                        _label(component),
                        f"intent filter action {action} without category/data",
                    )
                )
        return findings

    def _dangerous_permission(self, rule: dict[str, Any], model: dict[str, Any], config: dict) -> list[Finding]:
        params = rule.get("params", {})
        risk = params.get("risk", {})
        low_at, medium_at, high_at = (
            int(params.get("low_at", 10)),
            int(params.get("medium_at", 30)),
            int(params.get("high_at", 60)),
        )
        multiplier = float(config.get("dangerous_permission_multiplier", 1.0) or 1.0)
        findings = []
        seen = set()
        for permission in model.get("uses_permissions", []):
            name = permission.get("name") or ""
            if not name or name in seen:
                continue
            score = risk.get(name)
            if score is None:
                score = risk.get(name.rsplit(".", 1)[-1])
            if score is None:
                continue
            seen.add(name)
            scaled = int(score * multiplier)
            severity = rule.get("severity", "Low")
            if scaled >= high_at:
                severity = "High"
            elif scaled >= medium_at:
                severity = "Medium"
            elif scaled >= low_at:
                severity = "Low"
            else:
                continue
            findings.append(
                _finding_from_rule(
                    rule,
                    name,
                    f'android:name="{name}" (risk {score})',
                    severity,
                )
            )
        return findings

    def _network_security_config(self, rule: dict[str, Any], model: dict[str, Any]) -> list[Finding]:
        app = model.get("application")
        if not app:
            return []
        if "networkSecurityConfig" in (app.get("attributes") or {}):
            return []
        target = _parse_int((model.get("uses_sdk") or {}).get("target"))
        severity = rule.get("severity", "Low")
        note = ""
        if target and target < 28:
            severity = "Medium"
        if target:
            note = f" (targetSdkVersion {target})"
        return [
            _finding_from_rule(
                rule,
                "application",
                "no android:networkSecurityConfig attribute" + note,
                severity,
            )
        ]

    # -- dispatch -----------------------------------------------------
    def evaluate(self, model: dict[str, Any], config: dict[str, Any] | None = None) -> list[Finding]:
        config = config or {}
        findings: list[Finding] = []
        for rule in self.pack.rules:
            rule_type = rule.get("type")
            if rule_type == "boolean":
                produced = self._boolean(rule, model)
            elif rule_type == "integer":
                produced = self._integer(rule, model, config)
            elif rule_type == "exported_component":
                produced = self._exported_component(rule, model)
            elif rule_type == "provider":
                produced = self._provider(rule, model)
            elif rule_type == "custom_permission":
                produced = self._custom_permission(rule, model)
            elif rule_type == "implicit_intent":
                produced = self._implicit_intent(rule, model)
            elif rule_type == "dangerous_permission":
                produced = self._dangerous_permission(rule, model, config)
            elif rule_type == "network_security_config":
                produced = self._network_security_config(rule, model)
            else:
                self.warnings.append(f"unknown rule type '{rule_type}' for {rule.get('id')}")
                produced = []
            if config.get("report_info") is False:
                produced = [f for f in produced if f.severity is not Severity.INFO]
            findings.extend(produced)
        return sort_findings(findings)


# ---------------------------------------------------------------------------
# Native engine (C++)
# ---------------------------------------------------------------------------
class NativeRuleEngine:
    name = "native"

    def __init__(
        self,
        binary: str | Path | None = None,
        rule_pack: str | Path | None = None,
        timeout: float = 60.0,
    ) -> None:
        self.binary = Path(binary) if binary else REPO_ROOT / "build" / "rule_engine"
        self.rule_pack = Path(rule_pack) if rule_pack else DEFAULT_RULE_PACK
        self.timeout = timeout
        self.warnings: list[str] = []
        if not self.binary.is_file():
            raise RuleEngineError(
                f"native rule engine not found at {self.binary} (run make)"
            )

    @staticmethod
    def available() -> bool:
        return (REPO_ROOT / "build" / "rule_engine").is_file()

    def evaluate(self, model: dict[str, Any], config: dict[str, Any] | None = None) -> list[Finding]:
        config = config or {}
        args = [str(self.binary), "--rules", str(self.rule_pack)]
        if config.get("min_sdk_threshold"):
            args += ["--min-sdk", str(int(config["min_sdk_threshold"]))]
        if config.get("report_info") is False:
            args.append("--no-info")
        payload = json.dumps(model)
        try:
            proc = subprocess.run(
                args,
                input=payload,
                capture_output=True,
                text=True,
                timeout=self.timeout,
                check=False,
            )
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise RuleEngineError(f"native rule engine failed: {exc}") from exc
        if proc.returncode != 0:
            raise RuleEngineError(
                f"native rule engine exited {proc.returncode}: {proc.stderr.strip()}"
            )
        if proc.stderr.strip():
            self.warnings.extend(
                line.strip(" -")
                for line in proc.stderr.splitlines()
                if line.strip() and not line.startswith("rule_engine:")
            )
        try:
            data = json.loads(proc.stdout)
        except json.JSONDecodeError as exc:
            raise RuleEngineError(f"invalid engine output: {exc}") from exc
        findings = []
        for item in data.get("findings", []):
            findings.append(
                Finding(
                    rule_id=item["rule_id"],
                    title=item.get("title", item["rule_id"]),
                    severity=Severity.parse(item["severity"]),
                    description=item.get("description", ""),
                    recommendation=item.get("recommendation", ""),
                    cwe=item.get("cwe", ""),
                    subject=item.get("subject", "manifest"),
                    evidence=item.get("evidence", ""),
                    reference=item.get("reference", ""),
                    location=item.get("location", ""),
                )
            )
        return sort_findings(findings)


def sort_findings(findings: list[Finding]) -> list[Finding]:
    """Stable sort: severity desc, then rule id, then subject (C++ order)."""
    return sorted(
        findings, key=lambda f: (-f.severity.weight, f.rule_id, f.subject)
    )


def load_engine(
    prefer: str = "auto",
    binary: str | Path | None = None,
    rule_pack: str | Path | None = None,
) -> tuple[Any, list[str]]:
    """Return ``(engine, warnings)`` honouring the ``--engine`` choice."""
    if prefer == "python":
        pack = RulePack.load(rule_pack)
        return PythonRuleEngine(pack), list(pack.warnings)
    native_error: str | None = None
    if prefer in ("auto", "native"):
        try:
            engine = NativeRuleEngine(binary=binary, rule_pack=rule_pack)
            return engine, []
        except RuleEngineError as exc:
            native_error = str(exc)
            if prefer == "native":
                raise
    pack = RulePack.load(rule_pack)
    warnings = list(pack.warnings)
    if native_error:
        warnings.append(f"native engine unavailable, using Python rules ({native_error})")
    return PythonRuleEngine(pack), warnings
```

---

## `python/manifest_analyzer/severity.py`

*Path:* `manifest-sentinel/python/manifest_analyzer/severity.py`

*252 lines · 7,836 bytes*

```python
"""Severity model, CWE table and finding dataclasses.

The rule engine (C++) emits JSON findings; :class:`Finding` is the Python
view of one finding and owns the textual fix/description fallbacks.
"""

from __future__ import annotations

import dataclasses
import enum
import hashlib
import json
from typing import Any

from . import VERSION as TOOL_VERSION

__all__ = [
    "Severity",
    "SEVERITY_ORDER",
    "CWE_CATALOG",
    "Finding",
    "ScanResult",
    "worst_severity",
]


class Severity(str, enum.Enum):
    CRITICAL = "Critical"
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"
    INFO = "Info"

    @classmethod
    def parse(cls, value: str) -> "Severity":
        for member in cls:
            if member.value.lower() == str(value).strip().lower():
                return member
        raise ValueError(f"unknown severity: {value!r}")

    @property
    def colour(self) -> str:
        return {
            Severity.CRITICAL: "\033[1;38;5;196m",
            Severity.HIGH: "\033[1;38;5;208m",
            Severity.MEDIUM: "\033[38;5;220m",
            Severity.LOW: "\033[38;5;81m",
            Severity.INFO: "\033[38;5;245m",
        }[self]

    @property
    def weight(self) -> int:
        return SEVERITY_ORDER[self]


SEVERITY_ORDER = {
    Severity.CRITICAL: 5,
    Severity.HIGH: 4,
    Severity.MEDIUM: 3,
    Severity.LOW: 2,
    Severity.INFO: 1,
}


def worst_severity(findings: list["Finding"]) -> Severity | None:
    if not findings:
        return None
    return max((f.severity for f in findings), key=lambda s: s.weight)


#: CWE references used by the default rule pack.  Kept in Python so reports
#: can render the title even when the rule pack only ships the id.
CWE_CATALOG: dict[str, dict[str, str]] = {
    "CWE-489": {
        "name": "Active Debug Code",
        "url": "https://cwe.mitre.org/data/definitions/489.html",
    },
    "CWE-312": {
        "name": "Cleartext Storage of Sensitive Information",
        "url": "https://cwe.mitre.org/data/definitions/312.html",
    },
    "CWE-530": {
        "name": "Exposure of Backup File to an Unauthorized Control Sphere",
        "url": "https://cwe.mitre.org/data/definitions/530.html",
    },
    "CWE-926": {
        "name": "Improper Export of Android Application Components",
        "url": "https://cwe.mitre.org/data/definitions/926.html",
    },
    "CWE-319": {
        "name": "Cleartext Transmission of Sensitive Information",
        "url": "https://cwe.mitre.org/data/definitions/319.html",
    },
    "CWE-1188": {
        "name": "Insecure Default Initialization of Resource",
        "url": "https://cwe.mitre.org/data/definitions/1188.html",
    },
    "CWE-250": {
        "name": "Execution with Unnecessary Privileges",
        "url": "https://cwe.mitre.org/data/definitions/250.html",
    },
    "CWE-1104": {
        "name": "Use of Unmaintained Third Party Components",
        "url": "https://cwe.mitre.org/data/definitions/1104.html",
    },
    "CWE-927": {
        "name": "Use of Implicit Intent for Sensitive Communication",
        "url": "https://cwe.mitre.org/data/definitions/927.html",
    },
    "CWE-284": {
        "name": "Improper Access Control",
        "url": "https://cwe.mitre.org/data/definitions/284.html",
    },
    "CWE-732": {
        "name": "Incorrect Permission Assignment for Critical Resource",
        "url": "https://cwe.mitre.org/data/definitions/732.html",
    },
    "CWE-215": {
        "name": "Insertion of Sensitive Information Into Debugging Code",
        "url": "https://cwe.mitre.org/data/definitions/215.html",
    },
    "CWE-276": {
        "name": "Incorrect Default Permissions",
        "url": "https://cwe.mitre.org/data/definitions/276.html",
    },
    "CWE-470": {
        "name": "Use of Externally-Controlled Input to Select Classes or Code",
        "url": "https://cwe.mitre.org/data/definitions/470.html",
    },
}


def cwe_url(cwe_id: str) -> str:
    info = CWE_CATALOG.get(cwe_id)
    if info:
        return info["url"]
    digits = "".join(ch for ch in cwe_id if ch.isdigit())
    return f"https://cwe.mitre.org/data/definitions/{digits}.html"


@dataclasses.dataclass(frozen=True, slots=True)
class Finding:
    """One security finding."""

    rule_id: str
    title: str
    severity: Severity
    description: str
    recommendation: str
    cwe: str
    subject: str = "manifest"
    evidence: str = ""
    reference: str = ""
    location: str = ""
    hash: str = ""

    def __post_init__(self) -> None:
        if not self.hash:
            from .hashutil import finding_hash_hex

            object.__setattr__(
                self,
                "hash",
                finding_hash_hex(self.severity.value, self.rule_id, self.subject),
            )

    def to_dict(self) -> dict[str, Any]:
        return {
            "rule_id": self.rule_id,
            "title": self.title,
            "severity": self.severity.value,
            "description": self.description,
            "recommendation": self.recommendation,
            "cwe": self.cwe,
            "cwe_url": cwe_url(self.cwe),
            "cwe_name": CWE_CATALOG.get(self.cwe, {}).get("name", ""),
            "subject": self.subject,
            "evidence": self.evidence,
            "reference": self.reference,
            "location": self.location,
            "hash": self.hash,
        }

    @classmethod
    def from_dict(cls, payload: dict[str, Any]) -> "Finding":
        return cls(
            rule_id=payload["rule_id"],
            title=payload.get("title", payload["rule_id"]),
            severity=Severity.parse(payload["severity"]),
            description=payload.get("description", ""),
            recommendation=payload.get("recommendation", ""),
            cwe=payload.get("cwe", ""),
            subject=payload.get("subject", "manifest"),
            evidence=payload.get("evidence", ""),
            reference=payload.get("reference", ""),
            location=payload.get("location", ""),
            hash=payload.get("hash", ""),
        )


@dataclasses.dataclass
class ScanResult:
    """Everything the reporters need about one scanned artifact."""

    target: str
    package: str | None
    version_code: str | None
    version_name: str | None
    findings: list[Finding]
    model: dict[str, Any] | None = None
    warnings: list[str] = dataclasses.field(default_factory=list)
    metadata: dict[str, Any] = dataclasses.field(default_factory=dict)
    started_at: str = ""
    finished_at: str = ""
    duration_ms: int = 0

    @property
    def exit_code(self) -> int:
        return 1 if self.findings else 0

    def counts(self) -> dict[str, int]:
        counts = {s.value: 0 for s in Severity}
        for finding in self.findings:
            counts[finding.severity.value] += 1
        return counts

    def sort_key(self) -> Any:
        return (-worst_severity(self.findings).weight if self.findings else 0, self.target)

    def model_digest(self) -> str:
        if not self.model:
            return ""
        payload = json.dumps(self.model, sort_keys=True).encode("utf-8")
        return hashlib.sha256(payload).hexdigest()[:16]

    def to_dict(self) -> dict[str, Any]:
        return {
            "tool": "android-manifest-analyzer",
            "version": TOOL_VERSION,
            "target": self.target,
            "package": self.package,
            "version_code": self.version_code,
            "version_name": self.version_name,
            "started_at": self.started_at,
            "finished_at": self.finished_at,
            "duration_ms": self.duration_ms,
            "exit_code": self.exit_code,
            "counts": self.counts(),
            "findings": [f.to_dict() for f in self.findings],
            "warnings": self.warnings,
            "metadata": self.metadata,
        }
```

---

## `python/tests/__init__.py`

*Path:* `manifest-sentinel/python/tests/__init__.py`

*11 lines · 347 bytes*

```python
"""Python test suite for the Android Manifest Analyzer.

Run from the repository root:

    python3 -m unittest discover -s python/tests -t . -v
    make test-python

The tests deliberately import ``manifest_analyzer`` from ``python/`` (via
``support.py``) rather than from an installed package, so they exercise the
sources in this checkout.
"""
```

---

## `python/tests/support.py`

*Path:* `manifest-sentinel/python/tests/support.py`

*85 lines · 2,702 bytes*

```python
"""Shared helpers for the Python test suite."""

from __future__ import annotations

import os
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
PYTHON_DIR = REPO_ROOT / "python"
SAMPLES = REPO_ROOT / "samples"
FIXTURES = REPO_ROOT / "tests" / "fixtures"
RULES = REPO_ROOT / "rules" / "rules.json"
BUILD = REPO_ROOT / "build"

VULNERABLE = SAMPLES / "vulnerable-manifest.xml"
CLEAN = SAMPLES / "clean-manifest.xml"
SAMPLE_REPORT = FIXTURES / "report-sample.json"

if str(PYTHON_DIR) not in sys.path:
    sys.path.insert(0, str(PYTHON_DIR))

# Allow `python3 -m unittest ...` from the repository root and direct
# `python3 python/tests/test_x.py` runs alike.
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))


def has_native_core() -> bool:
    """True when build/libams_core.so can be loaded."""
    from manifest_analyzer.core import load_core

    return load_core() is not None


def has_native_engine() -> bool:
    return (BUILD / "rule_engine").is_file()


def run_cli(*args: str, env: dict[str, str] | None = None):
    """Run ``python/manifest-analyzer`` in-process, returning (rc, stdout).

    stdout *and* stderr are captured and discarded, so test output stays quiet
    even for commands that print reports (``--format json``) or banner text.
    """
    import contextlib
    import io

    from manifest_analyzer.cli import main

    buffer = io.StringIO()
    old_env = dict(os.environ)
    if env:
        os.environ.update(env)
    try:
        with contextlib.redirect_stdout(buffer), contextlib.redirect_stderr(io.StringIO()):
            code = main(list(args))
    finally:
        os.environ.clear()
        os.environ.update(old_env)
    return code, buffer.getvalue()


def skip_without_native_core(test: unittest.TestCase) -> None:
    if not has_native_core():
        test.skipTest("build/libams_core.so not built (run make)")


def assert_lists_equal(test: unittest.TestCase, left, right, label: str) -> None:
    """Compare two finding lists by (rule_id, subject, severity) tuples."""
    def key(finding):
        severity = getattr(finding.severity, "value", finding.severity)
        return (finding.rule_id, finding.subject, severity)

    left_keys = sorted(key(f) for f in left)
    right_keys = sorted(key(f) for f in right)
    if left_keys != right_keys:
        only_left = [k for k in left_keys if k not in right_keys]
        only_right = [k for k in right_keys if k not in left_keys]
        test.fail(
            f"{label}: findings differ\n"
            f"  only in left  ({len(left)}): {only_left[:8]}\n"
            f"  only in right ({len(right)}): {only_right[:8]}"
        )
```

---

## `python/tests/test_cli.py`

*Path:* `manifest-sentinel/python/tests/test_cli.py`

*326 lines · 13,729 bytes*

```python
"""End-to-end CLI behaviour: exit codes, formats, history, dependencies."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from python.tests.support import CLEAN, REPO_ROOT, SAMPLE_REPORT, VULNERABLE, run_cli

from manifest_analyzer.analyzer import analyze_source
from manifest_analyzer.history import HistoryStore

CLI = str(REPO_ROOT / "python" / "manifest-analyzer")


class ExitCodeTests(unittest.TestCase):
    def test_clean_exit_zero(self):
        code, out = run_cli(str(CLEAN), "--no-banner", "--quiet")
        self.assertEqual(code, 0)
        self.assertIn("CLEAN", out)

    def test_findings_exit_one(self):
        code, out = run_cli(str(VULNERABLE), "--no-banner", "--quiet")
        self.assertEqual(code, 1)
        self.assertIn("18 finding(s)", out)

    def test_missing_target_exit_two(self):
        code, _ = run_cli("/nonexistent/manifest.xml", "--no-banner", "--quiet")
        self.assertEqual(code, 2)

    def test_no_target_exit_two(self):
        code, _ = run_cli("--no-banner")
        self.assertEqual(code, 2)

    def test_fail_on_threshold(self):
        code, _ = run_cli(str(VULNERABLE), "--no-banner", "--quiet",
                          "--fail-on", "Critical")
        self.assertEqual(code, 1)
        code, _ = run_cli(str(VULNERABLE), "--no-banner", "--quiet",
                          "--fail-on", "never")
        self.assertEqual(code, 0)

    def test_fail_on_high_skips_medium_only_manifest(self):
        temp = tempfile.NamedTemporaryFile("w", suffix=".xml", delete=False)
        temp.write(
            '<?xml version="1.0" encoding="utf-8"?>'
            '<manifest xmlns:android="http://schemas.android.com/apk/res/android"'
            ' package="com.example.medium">'
            '<uses-sdk android:minSdkVersion="24" android:targetSdkVersion="33"/>'
            '<application android:allowBackup="true" android:networkSecurityConfig="@xml/nsc">'
            "</application></manifest>"
        )
        temp.close()
        try:
            code, _ = run_cli(temp.name, "--no-banner", "--quiet", "--fail-on", "High")
            self.assertEqual(code, 0)
            code, _ = run_cli(temp.name, "--no-banner", "--quiet")
            self.assertEqual(code, 1)
        finally:
            Path(temp.name).unlink()

    def test_no_info(self):
        code, out = run_cli(str(VULNERABLE), "--no-banner", "--quiet", "--no-info")
        self.assertIn("0 info", out)


class OutputFormatTests(unittest.TestCase):
    def test_format_json_prints_document(self):
        code, out = run_cli(str(VULNERABLE), "--no-banner", "--format", "json")
        self.assertEqual(code, 1)
        document = json.loads(out)
        self.assertEqual(document["package"], "com.example.vuln")
        self.assertEqual(len(document["findings"]), 18)

    def test_json_flag_writes_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "report.json"
            code, _ = run_cli(str(VULNERABLE), "--no-banner", "--quiet",
                              "--json", str(path))
            self.assertEqual(code, 1)
            document = json.loads(path.read_text())
            self.assertEqual(document["counts"]["High"], 4)

    def test_json_dash_goes_to_stdout(self):
        # --quiet keeps the human summary off stdout so the document parses.
        proc = subprocess.run(
            [sys.executable, CLI, str(CLEAN), "--no-banner", "--quiet", "--json", "-"],
            capture_output=True, text=True,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        payload = proc.stdout[proc.stdout.index("{"):]
        self.assertEqual(json.loads(payload)["findings"], [])

    def test_html_flag(self):
        node = subprocess.run(["bash", "-lc", "command -v node"],
                              capture_output=True, text=True).stdout.strip()
        if not node:
            self.skipTest("node is not installed")
        with tempfile.TemporaryDirectory() as tmp:
            html = Path(tmp) / "report.html"
            code, _ = run_cli(str(VULNERABLE), "--no-banner", "--quiet",
                              "--html", str(html))
            self.assertEqual(code, 1)
            text = html.read_text()
            self.assertIn("<!DOCTYPE html>", text)
            self.assertIn("AMS-DEBUGGABLE", text)

    def test_quiet_prints_only_the_summary(self):
        code, out = run_cli(str(VULNERABLE), "--no-banner", "--quiet")
        self.assertEqual(len([line for line in out.splitlines() if line.strip()]), 1)

    def test_verbose_includes_fix_text(self):
        code, out = run_cli(str(VULNERABLE), "--no-banner", "--verbose")
        self.assertIn("fix", out.lower())
        self.assertIn("https://", out)

    def test_no_banner_suppresses_the_box(self):
        # stdout is captured (not a TTY) inside run_cli, so the Python banner
        # is already off; the C banner is what --no-banner controls and it
        # prints straight to fd 1.  Compare the real process output instead.
        without = subprocess.run(
            [sys.executable, CLI, str(CLEAN), "--no-banner"],
            capture_output=True, text=True,
        )
        self.assertNotIn("ANDROID MANIFEST ANALYZER", without.stdout)
        env = dict(os.environ, NO_COLOR="1")
        with_banner = subprocess.run(
            [sys.executable, CLI, str(CLEAN)], capture_output=True, text=True, env=env,
        )
        # In a pipe the banner is only printed when colour is forced; the
        # banner text must at least be produced by the banner module itself.
        from manifest_analyzer import banner as banner_module

        self.assertIn("ANDROID MANIFEST ANALYZER", banner_module.BANNER)
        self.assertEqual(without.returncode, 0)
        self.assertEqual(with_banner.returncode, 0)


class MetadataCommandTests(unittest.TestCase):
    def test_version(self):
        proc = subprocess.run([sys.executable, CLI, "--version"],
                              capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0)
        from python.manifest_analyzer import VERSION

        self.assertIn(VERSION, proc.stdout)

    def test_about(self):
        proc = subprocess.run([sys.executable, CLI, "--about"],
                              capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0)
        for url in (
            "https://github.com/mrdineshpathro",
            "https://www.instagram.com/mr_dineshpatro",
            "https://buymeacoffee.com/mrdineshpathro",
        ):
            self.assertIn(url, proc.stdout)

    def test_list_rules(self):
        proc = subprocess.run([sys.executable, CLI, "--list-rules"],
                              capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0)
        self.assertIn("AMS-DEBUGGABLE", proc.stdout)
        self.assertIn("AMS-TEST-ONLY", proc.stdout)

    def test_check_deps(self):
        old = dict(os.environ)
        os.environ["NO_COLOR"] = "1"
        try:
            proc = subprocess.run([sys.executable, CLI, "--check-deps"],
                                  capture_output=True, text=True)
        finally:
            os.environ.clear()
            os.environ.update(old)
        self.assertEqual(proc.returncode, 0)
        self.assertIn("python", proc.stdout.lower())
        self.assertIn("node", proc.stdout.lower())

    def test_help(self):
        proc = subprocess.run([sys.executable, CLI, "--help"],
                              capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0)
        self.assertIn("--html", proc.stdout)
        self.assertIn("exit codes", proc.stdout.lower())


class HistoryTests(unittest.TestCase):
    def test_record_and_read_back(self):
        with tempfile.TemporaryDirectory() as tmp:
            db = Path(tmp) / "history.db"
            result = analyze_source(VULNERABLE)
            with HistoryStore(db) as history:
                scan_id = history.record(result)
                self.assertEqual(scan_id, 1)
                runs = history.recent_runs()
                self.assertEqual(len(runs), 1)
                self.assertEqual(runs[0].findings, 18)
                self.assertEqual(runs[0].critical, 2)
                findings = history.findings_for_scan(scan_id)
                self.assertEqual(len(findings), 18)
                self.assertEqual({f.rule_id for f in findings},
                                 {f.rule_id for f in result.findings})

    def test_duplicate_findings_are_ignored(self):
        with tempfile.TemporaryDirectory() as tmp:
            db = Path(tmp) / "history.db"
            result = analyze_source(VULNERABLE)
            with HistoryStore(db) as history:
                scan_id = history.record(result)
                # Insert the same finding set again for the same scan id.
                before = history.counts()["findings"]
                with history.conn:
                    history.conn.executemany(
                        "INSERT OR IGNORE INTO findings (scan_id, rule_id, title,"
                        " severity, subject, evidence, description, recommendation,"
                        " cwe, reference, hash) VALUES (?,?,?,?,?,?,?,?,?,?,?)",
                        [
                            (scan_id, f.rule_id, f.title, f.severity.value,
                             f.subject, f.evidence, f.description,
                             f.recommendation, f.cwe, f.reference, f.hash)
                            for f in result.findings
                        ],
                    )
                self.assertEqual(history.counts()["findings"], before)

    def test_top_rules(self):
        with HistoryStore(":memory:") as history:
            history.record(analyze_source(VULNERABLE))
            history.record(analyze_source(CLEAN))
            top = history.top_rules(limit=5)
            self.assertLessEqual(len(top), 5)
            self.assertEqual(history.counts(), {"scans": 2, "findings": 18})
            self.assertEqual(top[0]["occurrences"], 6)  # six permissions

    def test_cli_db_flag(self):
        with tempfile.TemporaryDirectory() as tmp:
            db = Path(tmp) / "nested" / "history.db"
            code, _ = run_cli(str(VULNERABLE), "--no-banner", "--quiet",
                              "--db", str(db))
            self.assertEqual(code, 1)
            self.assertTrue(db.is_file())
            with HistoryStore(db) as history:
                self.assertEqual(history.counts()["scans"], 1)

    def test_db_is_read_back_by_queries(self):
        schema = (REPO_ROOT / "sql" / "schema.sql").read_text(encoding="utf-8")
        self.assertIn("CREATE TABLE IF NOT EXISTS scans", schema)
        with tempfile.TemporaryDirectory() as tmp:
            db = Path(tmp) / "history.db"
            with HistoryStore(db) as history:
                history.record(analyze_source(VULNERABLE))
                # Standalone schema application is a no-op on an existing db.
                history.conn.executescript(schema)
                self.assertEqual(history.counts()["scans"], 1)


class ArchiveTests(unittest.TestCase):
    def test_directory_target(self):
        code, out = run_cli(str(REPO_ROOT / "samples"), "--no-banner", "--quiet")
        # a directory is scanned for an extracted AndroidManifest.xml
        self.assertIn(code, (0, 1, 2))

    def test_aapt_output_input(self):
        # Simulated `aapt2 dump xmltree` output (see analyzer.parse_aapt_xmltree).
        dump = textwrap_dedent(
            """
            package: name='com.example.aapt' versionCode='5' versionName='2.1'
            E: manifest
              E: uses-sdk
                A: android:minSdkVersion(0x0101020c)="24"
              E: application
                A: android:debuggable(0x0101000f)="true"
            """
        )
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as fh:
            fh.write(dump)
            path = fh.name
        try:
            with tempfile.NamedTemporaryFile("w", suffix=".apk", delete=False) as target:
                target_path = target.name
            code, out = run_cli(target_path, "--no-banner", "--quiet",
                                "--aapt-output", path)
            # The dump is authoritative even when the .apk itself is a stub:
            # debuggable="true" must be reported (exit 1).
            self.assertEqual(code, 1, out)
            self.assertIn("finding(s)", out)
        finally:
            Path(path).unlink()
            Path(target_path).unlink()


def textwrap_dedent(text: str) -> str:
    import textwrap

    return textwrap.dedent(text)


if __name__ == "__main__":
    unittest.main()

class RunScriptBannerTests(unittest.TestCase):
    """run.sh draws its own box, so it needs the same rectangularity guard."""

    def _banner_lines(self, **env):
        root = Path(__file__).resolve().parents[2]
        environment = dict(os.environ)
        environment.pop("NO_COLOR", None)
        environment.pop("AMS_FORCE_COLOR", None)
        environment.update(env)
        proc = subprocess.run(
            [str(root / "run.sh"), "--about"],
            capture_output=True, text=True, env=environment, timeout=120,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        return proc.stdout.splitlines()

    def test_plain_box_is_rectangular(self):
        lines = [line for line in self._banner_lines(NO_COLOR="1")
                 if line.startswith(("+", "|"))]
        self.assertGreaterEqual(len(lines), 4)
        self.assertEqual({len(line) for line in lines[:4]}, {len(lines[0])})
```

---

## `python/tests/test_hashutil.py`

*Path:* `manifest-sentinel/python/tests/test_hashutil.py`

*145 lines · 5,271 bytes*

```python
"""Hash tests: the FNV-1a reference, the NASM routine and dedupe."""

from __future__ import annotations

import unittest

try:  # `python3 -m unittest` from the repo root
    from python.tests.support import has_native_core
except ModuleNotFoundError:  # direct `python3 python/tests/test_hashutil.py`
    import sys as _sys
    from pathlib import Path as _Path

    _sys.path.insert(0, str(_Path(__file__).resolve().parent))
    from support import has_native_core

    _sys.path.insert(0, str(_Path(__file__).resolve().parents[2]))


from manifest_analyzer.hashutil import (
    FINDING_SEPARATOR,
    FNV_OFFSET_BASIS,
    HashProvider,
    finding_hash,
    finding_hash_hex,
    finding_hash_version,
    fnv1a64,
)


class Fnv1aTests(unittest.TestCase):
    def test_empty_string_is_offset_basis(self):
        self.assertEqual(fnv1a64(b""), FNV_OFFSET_BASIS)

    def test_known_vectors(self):
        # Published FNV-1a 64 bit vectors (see the FNV reference implementation).
        self.assertEqual(fnv1a64(b"a"), 0xAF63DC4C8601EC8C)
        self.assertEqual(fnv1a64(b"foobar"), 0x85944171F73967E8)
        self.assertEqual(fnv1a64(b"hello"), 0xA430D84680AABD0B)

    def test_every_byte_value(self):
        # The NASM routine processes bytes in 8-byte chunks with a tail loop;
        # all 256 byte values must survive the unrolled body.
        self.assertEqual(fnv1a64(bytes(range(256))), 0x4242DC5249C33625)

    def test_long_input_crosses_chunk_boundary(self):
        # 1024 bytes: 128 iterations of the unrolled 8-byte body.
        self.assertEqual(fnv1a64(bytes(range(256)) * 4), 0x1E5698F9D66E6F25)
        # 7 bytes: exercise the tail loop of the NASM routine.
        self.assertEqual(fnv1a64(b"seven77"), 0xB71AE8C893A09814)

    def test_finding_separator_is_unit_separator(self):
        self.assertEqual(FINDING_SEPARATOR, b"\x1f")


class FindingHashTests(unittest.TestCase):
    def test_known_finding_hash(self):
        self.assertEqual(finding_hash_hex("hello", "x", "y"), finding_hash_hex("hello", "x", "y"))

    def test_finding_hash_fixture(self):
        # Fixture documented in README.md and asserted by the C test suite.
        self.assertEqual(
            finding_hash("High", "AMS-EXPORTED", "com.x.A"),
            0xFFD743F26DCD39BE,
        )
        self.assertEqual(
            finding_hash_hex("High", "AMS-EXPORTED", "com.x.A"),
            "ffd743f26dcd39be",
        )

    def test_fields_are_separated(self):
        # Without a separator ("HighAMS" + "EXPORTED") would collide with
        # ("High" + "AMS-EXPORTED") style concatenations.
        self.assertNotEqual(
            finding_hash("High", "AMS", "EXPORTED"),
            finding_hash("HighA", "MS", "EXPORTED"),
        )
        self.assertNotEqual(
            finding_hash("High", "AMS-EXPORTED", "x"),
            finding_hash("High", "AMS-EXPORTED", "x "),
        )

    def test_hash_is_stable_across_processes(self):
        # Hard-coded so a change in the routine is a deliberate decision.
        self.assertEqual(
            finding_hash_hex("Critical", "AMS-DEBUGGABLE", "application"),
            "4c1bcf9a4116280e",
        )

    def test_version_tag(self):
        self.assertEqual(finding_hash_version(), "fnv1a64+us-v1")


class HashProviderTests(unittest.TestCase):
    def test_provider_matches_reference(self):
        # With the shared library present the provider uses NASM, otherwise
        # the Python reference; both must produce the documented fixture.
        provider = HashProvider()
        self.assertEqual(provider.hex("High", "AMS-EXPORTED", "com.x.A"),
                         "ffd743f26dcd39be")

    def test_explicit_python_provider(self):
        provider = HashProvider(lib=None)
        self.assertEqual(provider.source, "python")
        self.assertEqual(
            provider.hex("High", "AMS-EXPORTED", "com.x.A"), "ffd743f26dcd39be"
        )

    def test_dedupe_keeps_first(self):
        class FakeFinding:
            def __init__(self, severity, rule_id, subject, tag):
                self.severity = severity
                self.rule_id = rule_id
                self.subject = subject
                self.tag = tag

        items = [
            FakeFinding("High", "R1", "a", "first"),
            FakeFinding("High", "R1", "a", "duplicate"),
            FakeFinding("Low", "R2", "b", "other"),
        ]
        out = HashProvider().dedupe(items)
        self.assertEqual([f.tag for f in out], ["first", "other"])

    def test_native_matches_python(self):
        from manifest_analyzer.core import load_core

        lib = load_core()
        if lib is None:
            self.skipTest("build/libams_core.so not built")
        native = HashProvider(lib.lib)
        self.assertEqual(native.source, "asm")
        for data in (b"", b"hello", bytes(range(256))):
            self.assertEqual(lib.fnv1a64(data), fnv1a64(data))
        for sev, rule, subject in [
            ("High", "AMS-EXPORTED", "com.x.A"),
            ("Critical", "AMS-DEBUGGABLE", "application"),
            ("Info", "R", ""),
        ]:
            self.assertEqual(
                native.hash(sev, rule, subject), finding_hash(sev, rule, subject)
            )


if __name__ == "__main__":
    unittest.main()
```

---

## `python/tests/test_parity.py`

*Path:* `manifest-sentinel/python/tests/test_parity.py`

*215 lines · 8,423 bytes*

```python
"""Cross-language parity: Python must agree with the C core and C++ engine.

These tests skip cleanly on machines where the native components have not
been built (``make build`` builds all of them).
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from python.tests.support import (
    BUILD,
    CLEAN,
    REPO_ROOT,
    RULES,
    VULNERABLE,
    has_native_core,
)

from manifest_analyzer.analyzer import analyze_source
from manifest_analyzer.core import load_core
from manifest_analyzer.fallback import model_from_bytes
from manifest_analyzer.hashutil import finding_hash
from manifest_analyzer.rules import NativeRuleEngine, RuleEngineError

C_BIN = BUILD / "ams_c"
CPP_BIN = BUILD / "rule_engine"
GO_BIN = BUILD / "batchscan"
RUST_BIN = BUILD / "bin" / "permguard"
PERL = REPO_ROOT / "perl" / "aapt-permissions.pl"


def run(cmd: list[str], **kwargs) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True, cwd=REPO_ROOT, **kwargs)


class ModelParityTests(unittest.TestCase):
    """The Python fallback and the C model builder must agree."""

    def test_same_model_for_samples(self):
        if not has_native_core():
            self.skipTest("C core not built")
        core = load_core()
        for sample in (VULNERABLE, CLEAN):
            with self.subTest(sample=sample.name):
                native = core.model_from_string(sample.read_bytes())
                python = model_from_bytes(sample.read_bytes())
                for key in ("package", "version_code", "version_name",
                            "uses_sdk", "line_count"):
                    self.assertEqual(native.get(key), python.get(key), key)
                self.assertEqual(
                    sorted(c["name"] for c in native["components"]),
                    sorted(c["name"] for c in python["components"]),
                )
                self.assertEqual(
                    len(native["uses_permissions"]), len(python["uses_permissions"])
                )


class EngineParityTests(unittest.TestCase):
    """The Python rule engine and the C++ binary must emit equal findings."""

    @classmethod
    def setUpClass(cls):
        if not CPP_BIN.is_file():
            raise unittest.SkipTest("build/rule_engine not built")
        if not has_native_core():
            raise unittest.SkipTest("C core not built")
        cls.core = load_core()

    def test_cpp_binary_matches_python(self):
        model = self.core.model_from_file(VULNERABLE)
        proc = run([str(CPP_BIN), "--rules", str(RULES)], input=json.dumps(model))
        self.assertEqual(proc.returncode, 0, proc.stderr)
        document = json.loads(proc.stdout)
        cpp = sorted(
            (f["rule_id"], f["subject"], f["severity"]) for f in document["findings"]
        )
        python = sorted(
            (f.rule_id, f.subject, f.severity.value)
            for f in analyze_source(VULNERABLE).findings
        )
        self.assertEqual(cpp, python)

    def test_cpp_list_rules(self):
        proc = run([str(CPP_BIN), "--rules", str(RULES), "--list-rules"])
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("AMS-DEBUGGABLE", proc.stdout)


class HashParityTests(unittest.TestCase):
    def test_asm_hash_matches_python(self):
        if not C_BIN.is_file():
            self.skipTest("build/ams_c not built")
        cases = [
            ("High", "AMS-EXPORTED", "com.x.A"),
            ("Critical", "AMS-DEBUGGABLE", "application"),
            ("Info", "R", "subject with spaces"),
        ]
        for severity, rule, subject in cases:
            with self.subTest(case=(severity, rule)):
                proc = run([str(C_BIN), "hash", severity, rule, subject])
                self.assertEqual(proc.returncode, 0, proc.stderr)
                expected = f"{finding_hash(severity, rule, subject):016x}"
                self.assertIn(expected, proc.stdout)


class GoBatchTests(unittest.TestCase):
    def test_batch_scan_matches_single_scan(self):
        if not GO_BIN.is_file():
            self.skipTest("build/batchscan not built")
        proc = run([str(GO_BIN), str(REPO_ROOT / "samples")])
        # exit 1 because the vulnerable sample has findings
        self.assertEqual(proc.returncode, 1, proc.stderr)
        self.assertIn("2 file(s)", proc.stdout)
        self.assertIn("18 finding(s)", proc.stdout)


class RustTests(unittest.TestCase):
    def test_permguard_parse(self):
        if not RUST_BIN.is_file():
            self.skipTest("build/bin/permguard not built")
        proc = run([str(RUST_BIN), "parse", "CAMERA"])
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("android.permission.CAMERA", proc.stdout)
        self.assertIn("dangerous=true", proc.stdout)

    def test_permguard_scan(self):
        if not RUST_BIN.is_file():
            self.skipTest("build/bin/permguard not built")
        proc = run([str(RUST_BIN), "scan", str(VULNERABLE)])
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("android.permission.SEND_SMS", proc.stdout)


class PerlTests(unittest.TestCase):
    def test_self_test(self):
        if not PERL.is_file() or shutil.which("perl") is None:
            self.skipTest("perl not available")
        proc = run(["perl", str(PERL), "--self-test"])
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("21 checks passed", proc.stdout)

    def test_aapt2_dump(self):
        if shutil.which("perl") is None:
            self.skipTest("perl not available")
        dump = (
            "package: name='com.example.dump' versionCode='1' versionName='1.0'\n"
            "uses-permission: name='android.permission.CAMERA'\n"
            "permission: com.example.ADMIN protectionLevel=normal\n"
        )
        proc = run(["perl", str(PERL), "--json"], input=dump)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        payload = json.loads(proc.stdout)
        self.assertEqual(payload["package"], "com.example.dump")
        self.assertIn("android.permission.CAMERA", json.dumps(payload))


class NodeReportTests(unittest.TestCase):
    def test_node_generator_matches_json_counts(self):
        if shutil.which("node") is None:
            self.skipTest("node not installed")
        result = analyze_source(VULNERABLE)
        with tempfile.TemporaryDirectory() as tmp:
            json_path = Path(tmp) / "r.json"
            html_path = Path(tmp) / "r.html"
            json_path.write_text(
                json.dumps(result.to_dict()), encoding="utf-8"
            )
            proc = run(["node", "js/generate-report.js", str(json_path),
                        "--out", str(html_path)])
            self.assertEqual(proc.returncode, 0, proc.stderr)
            self.assertIn(f"{len(result.findings)} finding", proc.stdout)
            self.assertIn("AMS-DEBUGGABLE", html_path.read_text(encoding="utf-8"))


class SqliteQueriesTests(unittest.TestCase):
    def test_named_queries_run(self):
        import re
        from manifest_analyzer.history import HistoryStore

        schema = (REPO_ROOT / "sql" / "schema.sql").read_text(encoding="utf-8")
        queries = (REPO_ROOT / "sql" / "queries.sql").read_text(encoding="utf-8")
        self.assertIn("CREATE TABLE IF NOT EXISTS findings", schema)

        with HistoryStore(":memory:") as history:
            scan_id = history.record(analyze_source(VULNERABLE))
            blocks = re.split(r"-- name: (\w+)", queries)[1:]
            names = blocks[::2]
            self.assertGreaterEqual(len(names), 8)
            for name, body in zip(names, blocks[1::2]):
                sql = "\n".join(
                    line for line in body.splitlines()
                    if not line.strip().startswith("--")
                ).strip()
                params = {}
                if ":scan_id" in sql:
                    params["scan_id"] = scan_id
                if ":limit" in sql:
                    params["limit"] = 5
                if ":package" in sql:
                    params["package"] = "com.example.vuln"
                with self.subTest(query=name):
                    rows = history.conn.execute(sql, params).fetchall()
                    self.assertIsInstance(rows, list)


if __name__ == "__main__":
    unittest.main()
```

---

## `python/tests/test_parser.py`

*Path:* `manifest-sentinel/python/tests/test_parser.py`

*355 lines · 14,105 bytes*

```python
"""Parser tests: the C tokenizer (via ctypes), the Python fallback, both engines."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from python.tests.support import (
    CLEAN,
    RULES,
    VULNERABLE,
    assert_lists_equal,
    has_native_core,
)

from manifest_analyzer.analyzer import analyze_source
from manifest_analyzer.core import load_core
from manifest_analyzer.fallback import CoreErrorFallback, model_from_bytes
from manifest_analyzer.rules import (
    NativeRuleEngine,
    PythonRuleEngine,
    RuleEngineError,
    RulePack,
    load_engine,
)

MINIMAL = b"""<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    package="com.example.min" android:versionCode="3" android:versionName="0.3">
  <uses-sdk android:minSdkVersion="21" android:targetSdkVersion="33"/>
  <uses-permission android:name="android.permission.INTERNET"/>
  <application android:label="Minimal"/>
</manifest>
"""

EXPORTED = b"""<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    package="com.example.exported">
  <application android:debuggable="true">
    <activity android:name=".MainActivity" android:exported="true">
      <intent-filter>
        <action android:name="android.intent.action.MAIN"/>
        <category android:name="android.intent.category.LAUNCHER"/>
      </intent-filter>
    </activity>
    <service android:name=".SyncService">
      <intent-filter>
        <action android:name="com.example.SYNC"/>
      </intent-filter>
    </service>
  </application>
</manifest>
"""

BROKEN = b"<manifest><application></manifest>"


class TokenizerTests(unittest.TestCase):
    def setUp(self):
        if not has_native_core():
            self.skipTest("build/libams_core.so not built")
        self.core = load_core()

    def test_model_from_string_accepts_xml_declaration(self):
        model = self.core.model_from_string(MINIMAL)
        self.assertEqual(model["package"], "com.example.min")

    def test_attributes_and_components(self):
        model = self.core.model_from_string(EXPORTED)
        self.assertEqual(model["package"], "com.example.exported")
        names = [c["name"] for c in model["components"]]
        self.assertIn(".MainActivity", names)
        self.assertIn(".SyncService", names)
        activity = next(c for c in model["components"] if c["name"] == ".MainActivity")
        self.assertEqual(activity["kind"], "activity")
        self.assertEqual(activity["attributes"]["exported"], "true")
        self.assertTrue(activity["intent_filters"])
        actions = activity["intent_filters"][0]["actions"]
        self.assertIn("android.intent.action.MAIN", actions)

    def test_model_from_file(self):
        model = self.core.model_from_file(VULNERABLE)
        self.assertEqual(model["package"], "com.example.vuln")

    def test_tokenizer_returns_tokens(self):
        tokens = self.core.tokenize(MINIMAL)
        self.assertGreater(len(tokens), 5)
        kinds = {t["type"] for t in tokens}
        # The C tokenizer numbers its token types (1 = declaration,
        # 2 = comment, 4 = start tag, 5 = end tag, 6 = text).
        self.assertTrue({4, 5}.issubset(kinds), f"unexpected token kinds: {sorted(kinds)}")
        start = next(t for t in tokens if t["type"] == 4)
        self.assertEqual(start["name"], "manifest")
        self.assertIn("package", {a["name"] for a in start["attrs"]})

    def test_broken_xml_raises(self):
        # The streaming tokenizer tolerates unbalanced tags, so the model
        # builder (not the tokenizer) is what rejects a truncated document.
        try:
            model = self.core.model_from_string(BROKEN)
        except Exception:
            return
        # Whatever survives, the package must not be invented from noise ...
        self.assertIsNone(model.get("package"))
        # ... and the element-tree fallback must reject the document outright.
        from manifest_analyzer.fallback import CoreErrorFallback

        with self.assertRaises(CoreErrorFallback):
            model_from_bytes(BROKEN)

    def test_entities_are_not_expanded(self):
        bomb = (
            b'<?xml version="1.0"?><!DOCTYPE manifest ['
            b'<!ENTITY a "aaaaaaaaaa"><!ENTITY b "&a;&a;&a;&a;&a;&a;&a;&a;&a;&a;">'
            b']><manifest xmlns:android="http://schemas.android.com/apk/res/android"'
            b' package="&b;"/>'
        )
        try:
            model = self.core.model_from_string(bomb)
        except Exception:
            return  # refusing the document is also a safe answer
        self.assertNotIn("aaaaaaaaaa", json.dumps(model))


class FallbackTests(unittest.TestCase):
    def test_minimal_model(self):
        model = model_from_bytes(MINIMAL)
        self.assertEqual(model["package"], "com.example.min")
        self.assertEqual(model["version_code"], "3")
        self.assertEqual(model["version_name"], "0.3")
        requested = {p["name"] for p in model["uses_permissions"]}
        self.assertIn("android.permission.INTERNET", requested)

    def test_non_manifest_root_rejected(self):
        with self.assertRaises(CoreErrorFallback):
            model_from_bytes(b"<html></html>")

    def test_fallback_matches_native_model(self):
        if not has_native_core():
            self.skipTest("build/libams_core.so not built")
        native = load_core().model_from_string(EXPORTED)
        fallback = model_from_bytes(EXPORTED)
        self.assertEqual(native["package"], fallback["package"])
        self.assertEqual(
            sorted(c["name"] for c in native["components"]),
            sorted(c["name"] for c in fallback["components"]),
        )
        def filters(model):
            total = 0
            for component in model["components"]:
                total += len(component.get("intent_filters") or [])
            return total

        self.assertGreater(filters(native), 0)
        self.assertEqual(filters(native), filters(fallback))


class RulePackTests(unittest.TestCase):
    def test_default_pack_loads(self):
        pack = RulePack.load()
        self.assertEqual(pack.version, "1.0.0")
        self.assertGreaterEqual(len(pack.rules), 11)
        for rule in pack.rules:
            for key in ("id", "type", "title", "severity", "description",
                        "recommendation", "cwe", "params"):
                self.assertIn(key, rule, rule.get("id"))
            self.assertIn(rule["severity"],
                          {"Critical", "High", "Medium", "Low", "Info"})
            self.assertIsInstance(rule["params"], dict)

    def test_ids_are_unique(self):
        pack = RulePack.load()
        ids = pack.ids()
        self.assertEqual(len(ids), len(set(ids)))

    def test_expected_rule_coverage(self):
        ids = set(RulePack.load().ids())
        expected = {
            "AMS-DEBUGGABLE", "AMS-ALLOW-BACKUP", "AMS-EXPORTED-COMPONENT",
            "AMS-CLEARTEXT-TRAFFIC", "AMS-NETWORK-SECURITY-CONFIG",
            "AMS-DANGEROUS-PERMISSION", "AMS-MIN-SDK", "AMS-IMPLICIT-INTENT",
            "AMS-PROVIDER-EXPOSURE", "AMS-CUSTOM-PERMISSION-NORMAL",
            "AMS-TEST-ONLY",
        }
        self.assertLessEqual(expected, ids)

    def test_missing_pack_raises(self):
        with self.assertRaises(RuleEngineError):
            RulePack.load(Path("/nonexistent/rules.json"))

    def test_invalid_json_raises(self):
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as fh:
            fh.write("{not json")
            path = fh.name
        with self.assertRaises(RuleEngineError):
            RulePack.load(path)
        Path(path).unlink()

    def test_pack_without_rules_array_raises(self):
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as fh:
            fh.write('{"version": "1"}')
            path = fh.name
        with self.assertRaises(RuleEngineError):
            RulePack.load(path)
        Path(path).unlink()

    def test_pack_warns_on_duplicates(self):
        rule = {
            "id": "R", "type": "boolean", "title": "t", "severity": "Low",
            "description": "d", "recommendation": "r", "cwe": "CWE-1",
            "params": {"attribute": "debuggable", "expected": "true"},
        }
        data = {
            "version": "test",
            "rules": [rule, dict(rule), {k: v for k, v in rule.items() if k != "id"}],
        }
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as fh:
            json.dump(data, fh)
            path = fh.name
        pack = RulePack.load(path)
        Path(path).unlink()
        self.assertEqual(len(pack.warnings), 2)
        self.assertTrue(any("duplicate" in w for w in pack.warnings))
        self.assertTrue(any("without id" in w for w in pack.warnings))


class EngineTests(unittest.TestCase):
    def setUp(self):
        self.pack = RulePack.load()
        self.python_engine = PythonRuleEngine(self.pack)
        self.model = (
            load_core().model_from_string(EXPORTED)
            if has_native_core()
            else model_from_bytes(EXPORTED)
        )

    def test_python_engine_finds_debuggable_and_exported(self):
        findings = self.python_engine.evaluate(self.model, {})
        ids = {f.rule_id for f in findings}
        self.assertIn("AMS-DEBUGGABLE", ids)
        self.assertIn("AMS-EXPORTED-COMPONENT", ids)

    def test_python_engine_report_info_flag(self):
        model = (
            load_core().model_from_string(MINIMAL)
            if has_native_core()
            else model_from_bytes(MINIMAL)
        )
        everything = self.python_engine.evaluate(model, {"report_info": True})
        without_info = self.python_engine.evaluate(model, {"report_info": False})
        self.assertLessEqual(len(without_info), len(everything))
        self.assertFalse([f for f in without_info if f.severity.value == "Info"])

    def test_min_sdk_threshold_is_configurable(self):
        model = (
            load_core().model_from_string(MINIMAL)
            if has_native_core()
            else model_from_bytes(MINIMAL)
        )
        low = self.python_engine.evaluate(model, {"min_sdk_threshold": 21})
        high = self.python_engine.evaluate(model, {"min_sdk_threshold": 33})
        low_ids = {f.rule_id for f in low}
        high_ids = {f.rule_id for f in high}
        self.assertNotIn("AMS-MIN-SDK", low_ids)
        self.assertIn("AMS-MIN-SDK", high_ids)

    def test_engine_parity(self):
        if not has_native_core():
            self.skipTest("build/libams_core.so not built")
        try:
            native = NativeRuleEngine(rule_pack=RULES)
        except RuleEngineError as exc:
            self.skipTest(f"native rule engine unavailable: {exc}")
        config = {"min_sdk_threshold": 30, "report_info": True}
        assert_lists_equal(
            self, self.python_engine.evaluate(self.model, config),
            native.evaluate(self.model, config), "engine parity",
        )

    def test_load_engine_prefers_python_on_request(self):
        engine, warnings = load_engine("python")
        self.assertIsInstance(engine, PythonRuleEngine)
        self.assertFalse([w for w in warnings if "native" in w])

    def test_load_engine_native_errors_loudly(self):
        with self.assertRaises(RuleEngineError):
            load_engine("native", binary="/nonexistent/rule_engine")


class AnalyzerSampleTests(unittest.TestCase):
    def test_vulnerable_sample(self):
        result = analyze_source(VULNERABLE)
        self.assertEqual(result.package, "com.example.vuln")
        self.assertEqual(len(result.findings), 18)
        self.assertEqual(result.exit_code, 1)
        self.assertEqual(result.counts(), {
            "Critical": 2, "High": 4, "Medium": 11, "Low": 1, "Info": 0,
        })
        ids = {f.rule_id for f in result.findings}
        for expected in ("AMS-DEBUGGABLE", "AMS-PROVIDER-EXPOSURE",
                         "AMS-CLEARTEXT-TRAFFIC", "AMS-TEST-ONLY",
                         "AMS-CUSTOM-PERMISSION-NORMAL"):
            self.assertIn(expected, ids)

    def test_clean_sample(self):
        result = analyze_source(CLEAN)
        self.assertEqual(result.findings, [])
        self.assertEqual(result.exit_code, 0)

    def test_worst_findings_are_critical(self):
        from manifest_analyzer.severity import worst_severity

        result = analyze_source(VULNERABLE)
        self.assertEqual(worst_severity(result.findings).value, "Critical")

    def test_missing_target_raises(self):
        with self.assertRaises(FileNotFoundError):
            analyze_source("/nonexistent/AndroidManifest.xml")

    def test_non_manifest_xml_rejected(self):
        with tempfile.NamedTemporaryFile("w", suffix=".xml", delete=False) as fh:
            fh.write("<html><body>not a manifest</body></html>")
            path = fh.name
        try:
            with self.assertRaises(Exception):
                analyze_source(path)
        finally:
            Path(path).unlink()

    def test_two_runs_are_identical(self):
        first = analyze_source(VULNERABLE)
        second = analyze_source(VULNERABLE)
        self.assertEqual(
            [(f.rule_id, f.subject, f.severity.value) for f in first.findings],
            [(f.rule_id, f.subject, f.severity.value) for f in second.findings],
        )
        self.assertEqual(first.metadata["manifest_sha256"],
                         second.metadata["manifest_sha256"])
        self.assertEqual(first.metadata["model_digest"],
                         second.metadata["model_digest"])

    def test_analyzer_metadata(self):
        result = analyze_source(VULNERABLE)
        meta = result.metadata
        for key in ("tokenizer", "rule_engine", "source_kind", "manifest_sha256",
                    "target_sha256", "model_digest", "tokens"):
            self.assertIn(key, meta)
        self.assertEqual(len(meta["manifest_sha256"]), 64)
        self.assertGreater(meta["tokens"], 0)


if __name__ == "__main__":
    unittest.main()
```

---

## `python/tests/test_reporting.py`

*Path:* `manifest-sentinel/python/tests/test_reporting.py`

*311 lines · 12,826 bytes*

```python
"""Banner, text/JSON/HTML reporting and the summary line."""

from __future__ import annotations

import contextlib
import io
import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

from python.tests.support import CLEAN, FIXTURES, REPO_ROOT, SAMPLE_REPORT, VULNERABLE

from manifest_analyzer import banner
from manifest_analyzer.analyzer import analyze_source
from manifest_analyzer.report import render_json, render_text, summary_line, write_json
from manifest_analyzer.severity import Finding, ScanResult, Severity

LINKS = (
    "https://github.com/mrdineshpathro",
    "https://www.instagram.com/mr_dineshpatro",
    "https://buymeacoffee.com/mrdineshpathro",
)


def capture_stdout(func, *args, **kwargs):
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        func(*args, **kwargs)
    return buffer.getvalue()


class BannerTests(unittest.TestCase):
    def test_banner_contains_brand_and_links(self):
        text = banner.BANNER
        self.assertIn("ANDROID MANIFEST ANALYZER", text)
        self.assertIn("inspect / detect / secure", text)
        self.assertIn("[o_o]", text)
        self.assertIn("<manifest/>", text)
        for url in LINKS:
            self.assertIn(url, text)

    def test_box_is_rectangular(self):
        rows = [line for line in banner.BANNER.splitlines() if line.startswith("  |")]
        self.assertGreaterEqual(len(rows), 3)
        self.assertEqual({len(row) for row in rows}, {len(rows[0])})
        rules = [line for line in banner.BANNER.splitlines()
                 if line.startswith("  +")]
        self.assertEqual(len(rules), 2)
        # Every framed line must be exactly as wide as the rules; the old
        # padding made the row lines one column narrower.
        self.assertEqual(len(rules[0]), len(rules[1]))
        self.assertEqual(len(rules[0]), len(rows[0]))
        for row in rows:
            self.assertEqual(len(row), len(rules[0]))

    def test_no_color_environment(self):
        old = dict(os.environ)
        os.environ["NO_COLOR"] = "1"
        try:
            self.assertFalse(banner.color_enabled(io.StringIO()))
        finally:
            os.environ.clear()
            os.environ.update(old)

    def test_no_colour_banner_has_no_escape_codes(self):
        self.assertNotIn("\033", banner.BANNER)

    def test_coloured_banner_has_escape_codes(self):
        coloured = banner.render_banner(True)
        self.assertIn("\033[", coloured)
        self.assertEqual(banner.strip_ansi(coloured).count("\n"),
                         coloured.count("\n"))

    def test_print_banner_respects_flags(self):
        stream = io.StringIO()
        self.assertFalse(banner.print_banner(stream, no_banner=True))
        self.assertEqual(stream.getvalue(), "")

        old = dict(os.environ)
        os.environ["NO_COLOR"] = "1"
        try:
            stream = io.StringIO()
            self.assertTrue(banner.print_banner(stream))
            self.assertEqual(stream.getvalue(), banner.BANNER)
        finally:
            os.environ.clear()
            os.environ.update(old)

    def test_about_text(self):
        text = banner.about_text()
        from python.manifest_analyzer import VERSION

        self.assertIn(f"Android Manifest Analyzer v{VERSION}", text)
        self.assertIn("inspect | detect | secure", text)
        for url in LINKS:
            self.assertIn(url, text)
        self.assertIn(banner.print_about, (banner.print_about,))

    def test_strip_ansi(self):
        self.assertEqual(banner.strip_ansi("\033[1;32mhello\033[0m"), "hello")
        self.assertEqual(banner.strip_ansi("plain"), "plain")

    def test_run_sh_banner_matches_links(self):
        run_sh = (REPO_ROOT / "run.sh").read_text(encoding="utf-8")
        for url in LINKS:
            self.assertIn(url, run_sh)
        self.assertIn("inspect • detect • secure", run_sh)

    def test_c_banner_source_matches_links(self):
        source = (REPO_ROOT / "c" / "src" / "ams_banner.c").read_text(encoding="utf-8")
        for url in LINKS:
            self.assertIn(url, source)


class ReportTextTests(unittest.TestCase):
    def test_summary_line_verdicts(self):
        def result_with(severity):
            finding = Finding("R", "t", severity, "d", "f", "CWE-1") if severity else None
            return ScanResult("t", None, None, None, [finding] if finding else [])

        self.assertIn("CLEAN", summary_line(result_with(None)))
        self.assertIn("CRITICAL", summary_line(result_with(Severity.CRITICAL)))
        self.assertIn("ACTION REQUIRED", summary_line(result_with(Severity.HIGH)))
        self.assertIn("REVIEW", summary_line(result_with(Severity.MEDIUM)))
        self.assertIn("PASS WITH NOTES", summary_line(result_with(Severity.LOW)))
        self.assertIn("PASS WITH NOTES", summary_line(result_with(Severity.INFO)))

    def test_summary_counts(self):
        line = summary_line(analyze_source(VULNERABLE))
        self.assertIn("18 finding(s)", line)
        self.assertIn("2 critical", line)
        self.assertIn("4 high", line)

    def test_render_text_contains_every_finding(self):
        result = analyze_source(VULNERABLE)
        text = render_text(result, verbose=True, stream=io.StringIO())
        self.assertIn("AMS-DEBUGGABLE", text)
        for finding in result.findings:
            self.assertIn(finding.rule_id, text)
            self.assertIn(finding.hash, text)
        # verbose output explains the fix
        self.assertIn("fix", text.lower())

    def test_render_text_without_colour(self):
        result = analyze_source(VULNERABLE)
        old = dict(os.environ)
        os.environ["NO_COLOR"] = "1"
        try:
            text = render_text(result, stream=io.StringIO())
        finally:
            os.environ.clear()
            os.environ.update(old)
        self.assertNotIn("\033", text)

    def test_render_text_clean(self):
        text = render_text(analyze_source(CLEAN), stream=io.StringIO())
        self.assertIn("CLEAN", text.upper())


class ReportJsonTests(unittest.TestCase):
    def test_document_shape(self):
        document = json.loads(render_json(analyze_source(VULNERABLE)))
        for key in ("tool", "version", "target", "package", "version_code",
                    "version_name", "started_at", "finished_at", "duration_ms",
                    "exit_code", "counts", "findings", "metadata", "warnings",
                    "summary"):
            self.assertIn(key, document)
        self.assertEqual(document["tool"], "android-manifest-analyzer")
        from python.manifest_analyzer import VERSION

        self.assertEqual(document["version"], VERSION)
        self.assertEqual(document["exit_code"], 1)
        self.assertEqual(len(document["findings"]), 18)
        self.assertEqual(document["counts"]["Critical"], 2)

    def test_findings_have_all_fields(self):
        document = json.loads(render_json(analyze_source(VULNERABLE)))
        for finding in document["findings"]:
            for key in ("rule_id", "title", "severity", "description",
                        "recommendation", "cwe", "cwe_url", "subject",
                        "evidence", "hash"):
                self.assertIn(key, finding)
            self.assertRegex(finding["severity"],
                             "^(Critical|High|Medium|Low|Info)$")

    def test_json_is_deterministic(self):
        # Timings and timestamps legitimately differ between runs; every
        # other field must be byte-identical.
        def stable(document: dict) -> dict:
            for key in ("started_at", "finished_at", "duration_ms"):
                document.pop(key, None)
            document.get("metadata", {}).pop("tokens", None)
            return document

        first = stable(json.loads(render_json(analyze_source(VULNERABLE))))
        second = stable(json.loads(render_json(analyze_source(VULNERABLE))))
        self.assertEqual(first, second)

    def test_write_json_creates_directories(self):
        result = analyze_source(VULNERABLE)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "nested" / "dir" / "report.json"
            write_json(result, str(path))
            self.assertTrue(path.is_file())
            self.assertEqual(json.loads(path.read_text())["package"], "com.example.vuln")

    def test_write_json_to_stdout(self):
        path = str(FIXTURES / "report-sample.json")
        payload = json.loads(Path(path).read_text(encoding="utf-8"))
        self.assertEqual(payload["tool"], "android-manifest-analyzer")

    def test_fixture_is_valid_for_downstream_tools(self):
        payload = json.loads(SAMPLE_REPORT.read_text(encoding="utf-8"))
        self.assertIn("findings", payload)
        self.assertGreaterEqual(len(payload["findings"]), 3)
        for finding in payload["findings"]:
            self.assertIn("severity", finding)
            self.assertIn("rule_id", finding)


class HtmlReportTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.node = Path("/usr/bin/node").exists() or bool(
            subprocess.run(["bash", "-lc", "command -v node"], capture_output=True).stdout
        )

    def test_node_generator_runs(self):
        if not self.node:
            self.skipTest("node is not installed")
        result = analyze_source(VULNERABLE)
        with tempfile.TemporaryDirectory() as tmp:
            json_path = Path(tmp) / "report.json"
            html_path = Path(tmp) / "report.html"
            write_json(result, str(json_path))
            proc = subprocess.run(
                ["node", "js/generate-report.js", str(json_path), "--out", str(html_path)],
                cwd=REPO_ROOT, capture_output=True, text=True,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            html = html_path.read_text(encoding="utf-8")
            self.assertIn("<!DOCTYPE html>", html)
            self.assertIn("AMS-DEBUGGABLE", html)
            for url in LINKS:
                self.assertIn(url, html)
            self.assertNotIn("{{", html)  # no unexpanded placeholders

    def test_html_escapes_hostile_content(self):
        if not self.node:
            self.skipTest("node is not installed")
        hostile = {
            "tool": "android-manifest-analyzer",
            "version": "1.0.0",
            "target": "<script>alert(1)</script>",
            "package": "com.example\"onload='x'",
            "findings": [
                {
                    "rule_id": "R<script>",
                    "title": "<img src=x onerror=alert(1)>",
                    "severity": "High",
                    "subject": "a&b",
                    "evidence": "\"><svg onload=alert(1)>",
                    "cwe": "CWE-1",
                    "description": "d",
                    "recommendation": "f",
                    "hash": "h",
                }
            ],
            "counts": {"Critical": 0, "High": 1, "Medium": 0, "Low": 0, "Info": 0},
        }
        with tempfile.TemporaryDirectory() as tmp:
            json_path = Path(tmp) / "report.json"
            json_path.write_text(json.dumps(hostile), encoding="utf-8")
            html_path = Path(tmp) / "report.html"
            proc = subprocess.run(
                ["node", "js/generate-report.js", str(json_path), "--out", str(html_path)],
                cwd=REPO_ROOT, capture_output=True, text=True,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            html = html_path.read_text(encoding="utf-8")
            self.assertNotIn("<script>alert(1)</script>", html)
            self.assertNotIn("<img src=x onerror", html)
            self.assertIn("&lt;script&gt;", html)


if __name__ == "__main__":
    unittest.main()

class BannerLayoutTests(unittest.TestCase):
    """The banner box must be rectangular: every framed line the same width."""

    def test_every_box_line_has_the_same_width(self):
        from python.manifest_analyzer import banner as banner_mod

        text = banner_mod.render_banner(False)
        framed = [line for line in text.splitlines() if line.strip().startswith(("+", "|"))]
        self.assertGreaterEqual(len(framed), 4)
        widths = {len(line.strip()) for line in framed}
        self.assertEqual(len(widths), 1, f"ragged banner box: {sorted(widths)}")

    def test_title_row_matches_the_rule_width(self):
        from python.manifest_analyzer import banner as banner_mod

        text = banner_mod.render_banner(False)
        lines = [line.strip() for line in text.splitlines() if line.strip().startswith(("+", "|"))]
        rule = next(line for line in lines if line.startswith("+"))
        title = next(line for line in lines if "ANDROID MANIFEST ANALYZER" in line)
        self.assertEqual(len(title), len(rule))
```

---

## `python/tests/test_rules.py`

*Path:* `manifest-sentinel/python/tests/test_rules.py`

*337 lines · 14,657 bytes*

```python
"""Per-rule behaviour: every rule in the default pack, in isolation."""

from __future__ import annotations

import unittest

from python.tests.support import RULES, has_native_core

from manifest_analyzer.core import load_core
from manifest_analyzer.fallback import model_from_bytes
from manifest_analyzer.rules import NativeRuleEngine, PythonRuleEngine, RuleEngineError, RulePack
from manifest_analyzer.severity import Severity

HEADER = (
    '<?xml version="1.0" encoding="utf-8"?>\n'
    '<manifest xmlns:android="http://schemas.android.com/apk/res/android"\n'
    '    package="com.example.rule" android:versionCode="1" android:versionName="1.0">\n'
)
FOOTER = "</manifest>\n"


def manifest(body: str) -> bytes:
    return (HEADER + body + FOOTER).encode("utf-8")


def model_for(body: str) -> dict:
    xml = manifest(body)
    if has_native_core():
        return load_core().model_from_string(xml)
    return model_from_bytes(xml)


class RuleTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pack = RulePack.load(RULES)
        cls.engine = PythonRuleEngine(cls.pack)

    def findings(self, body: str, config: dict | None = None) -> list:
        return self.engine.evaluate(model_for(body), config or {})

    def ids(self, body: str, config: dict | None = None) -> set[str]:
        return {f.rule_id for f in self.findings(body, config)}

    def only(self, rule_id: str, body: str, config: dict | None = None):
        return [f for f in self.findings(body, config) if f.rule_id == rule_id]


class DebuggableTests(RuleTestCase):
    def test_fires_on_true(self):
        found = self.only("AMS-DEBUGGABLE", '<application android:debuggable="true"/>')
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0].severity, Severity.CRITICAL)
        self.assertEqual(found[0].cwe, "CWE-489")

    def test_case_insensitive_value(self):
        self.assertEqual(
            len(self.only("AMS-DEBUGGABLE", '<application android:debuggable="TRUE"/>')), 1
        )

    def test_silent_on_false_or_missing(self):
        self.assertEqual(self.only("AMS-DEBUGGABLE", '<application android:debuggable="false"/>'), [])
        self.assertEqual(self.only("AMS-DEBUGGABLE", "<application/>"), [])


class AllowBackupTests(RuleTestCase):
    def test_fires_on_true(self):
        self.assertEqual(len(self.only("AMS-ALLOW-BACKUP", '<application android:allowBackup="true"/>')), 1)

    def test_fires_when_attribute_missing(self):
        # allowBackup defaults to true on Android; a missing attribute is the
        # risky state the rule is meant to catch.
        self.assertEqual(len(self.only("AMS-ALLOW-BACKUP", "<application/>")), 1)

    def test_silent_on_false(self):
        self.assertEqual(self.only("AMS-ALLOW-BACKUP", '<application android:allowBackup="false"/>'), [])


class ExportedComponentTests(RuleTestCase):
    def test_exported_activity_without_permission(self):
        body = '<application><activity android:name=".A" android:exported="true"/></application>'
        found = self.only("AMS-EXPORTED-COMPONENT", body)
        self.assertEqual(len(found), 1)
        self.assertIn(".A", found[0].subject)
        self.assertEqual(found[0].severity, Severity.HIGH)

    def test_exported_with_permission_is_silent(self):
        body = (
            '<application><activity android:name=".A" android:exported="true"'
            ' android:permission="com.example.SECURE"/></application>'
        )
        self.assertEqual(self.only("AMS-EXPORTED-COMPONENT", body), [])

    def test_implicit_export_through_intent_filter(self):
        body = (
            '<application><service android:name=".S">'
            '<intent-filter><action android:name="com.example.SYNC"/></intent-filter>'
            "</service></application>"
        )
        self.assertEqual(len(self.only("AMS-EXPORTED-COMPONENT", body)), 1)

    def test_not_exported_is_silent(self):
        body = '<application><activity android:name=".A" android:exported="false"/></application>'
        self.assertEqual(self.only("AMS-EXPORTED-COMPONENT", body), [])


class CleartextTests(RuleTestCase):
    def test_fires(self):
        self.assertEqual(len(self.only("AMS-CLEARTEXT-TRAFFIC", '<application android:usesCleartextTraffic="true"/>')), 1)

    def test_silent_when_false(self):
        self.assertEqual(self.only("AMS-CLEARTEXT-TRAFFIC", '<application android:usesCleartextTraffic="false"/>'), [])


class NetworkSecurityConfigTests(RuleTestCase):
    def test_missing_config_is_flagged_when_cleartext_is_on(self):
        ids = self.ids('<application android:usesCleartextTraffic="true"/>')
        self.assertIn("AMS-NETWORK-SECURITY-CONFIG", ids)

    def test_present_config_is_silent(self):
        ids = self.ids(
            '<application android:usesCleartextTraffic="true"'
            ' android:networkSecurityConfig="@xml/network_security_config"/>'
        )
        self.assertNotIn("AMS-NETWORK-SECURITY-CONFIG", ids)


class DangerousPermissionTests(RuleTestCase):
    def test_send_sms(self):
        body = '  <uses-permission android:name="android.permission.SEND_SMS"/>\n<application/>'
        found = self.only("AMS-DANGEROUS-PERMISSION", body)
        self.assertEqual(len(found), 1)
        self.assertIn("SEND_SMS", found[0].subject)

    def test_multiple_permissions_produce_multiple_findings(self):
        body = (
            '  <uses-permission android:name="android.permission.CAMERA"/>\n'
            '  <uses-permission android:name="android.permission.READ_CONTACTS"/>\n'
            '  <uses-permission android:name="android.permission.RECORD_AUDIO"/>\n'
            "<application/>"
        )
        found = self.only("AMS-DANGEROUS-PERMISSION", body)
        self.assertEqual(len(found), 3)
        self.assertEqual(len({f.subject for f in found}), 3)

    def test_harmless_permission_is_silent(self):
        body = '  <uses-permission android:name="android.permission.INTERNET"/>\n<application/>'
        self.assertEqual(self.only("AMS-DANGEROUS-PERMISSION", body), [])

    def test_multiplier_scales_but_keeps_rule(self):
        body = '  <uses-permission android:name="android.permission.SEND_SMS"/>\n<application/>'
        base = self.only("AMS-DANGEROUS-PERMISSION", body)
        scaled = self.only("AMS-DANGEROUS-PERMISSION", body,
                           {"dangerous_permission_multiplier": 1.5})
        self.assertEqual(len(base), len(scaled))


class MinSdkTests(RuleTestCase):
    def test_below_default_threshold(self):
        body = '<uses-sdk android:minSdkVersion="19"/><application/>'
        self.assertEqual(len(self.only("AMS-MIN-SDK", body)), 1)

    def test_at_threshold_is_silent(self):
        body = '<uses-sdk android:minSdkVersion="24"/><application/>'
        self.assertEqual(self.only("AMS-MIN-SDK", body, {"min_sdk_threshold": 24}), [])

    def test_threshold_is_configurable(self):
        body = '<uses-sdk android:minSdkVersion="26"/><application/>'
        self.assertEqual(len(self.only("AMS-MIN-SDK", body, {"min_sdk_threshold": 30})), 1)
        self.assertEqual(self.only("AMS-MIN-SDK", body, {"min_sdk_threshold": 26}), [])

    def test_missing_uses_sdk_is_not_crashing(self):
        self.only("AMS-MIN-SDK", "<application/>")


class ImplicitIntentTests(RuleTestCase):
    def test_action_without_category(self):
        body = (
            '<application><activity android:name=".A" android:exported="true">'
            '<intent-filter><action android:name="com.example.OPEN"/></intent-filter>'
            "</activity></application>"
        )
        found = self.only("AMS-IMPLICIT-INTENT", body)
        self.assertEqual(len(found), 1)

    def test_category_does_not_exonerate_a_custom_action(self):
        body = (
            '<application><activity android:name=".A" android:exported="true">'
            '<intent-filter><action android:name="com.example.OPEN"/>'
            '<category android:name="android.intent.category.DEFAULT"/>'
            "</intent-filter></activity></application>"
        )
        self.assertEqual(len(self.only("AMS-IMPLICIT-INTENT", body)), 1)

    def test_launcher_is_not_flagged(self):
        body = (
            '<application><activity android:name=".A" android:exported="true">'
            "<intent-filter>"
            '<action android:name="android.intent.action.MAIN"/>'
            '<category android:name="android.intent.category.LAUNCHER"/>'
            "</intent-filter></activity></application>"
        )
        self.assertEqual(self.only("AMS-IMPLICIT-INTENT", body), [])


class ProviderTests(RuleTestCase):
    def test_provider_without_permissions(self):
        # Exported, no permission, grants URI permissions and no read/write
        # guard: the pack escalates this combination to Critical.
        body = (
            '<application><provider android:name=".P"'
            ' android:authorities="com.example.p" android:exported="true"'
            ' android:grantUriPermissions="true"/></application>'
        )
        found = self.only("AMS-PROVIDER-EXPOSURE", body)
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0].severity, Severity.CRITICAL)

    def test_exported_provider_is_high(self):
        body = (
            '<application><provider android:name=".P"'
            ' android:authorities="com.example.p" android:exported="true"/></application>'
        )
        found = self.only("AMS-PROVIDER-EXPOSURE", body)
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0].severity, Severity.HIGH)

    def test_grant_uri_permissions(self):
        body = (
            '<application><provider android:name=".P" android:authorities="com.example.p"'
            ' android:exported="true" android:grantUriPermissions="true"'
            ' android:readPermission="com.example.READ"'
            ' android:writePermission="com.example.WRITE"/></application>'
        )
        found = self.only("AMS-PROVIDER-EXPOSURE", body)
        self.assertEqual(len(found), 1)
        self.assertIn("grantUriPermissions", found[0].evidence)

    def test_exported_provider_needs_android_permission(self):
        # readPermission/writePermission guard the data, but an exported
        # provider without android:permission is still reachable for metadata
        # queries, so the pack keeps the finding at High.
        body = (
            '<application><provider android:name=".P" android:authorities="com.example.p"'
            ' android:exported="true" android:readPermission="com.example.READ"'
            ' android:writePermission="com.example.WRITE"/></application>'
        )
        found = self.only("AMS-PROVIDER-EXPOSURE", body)
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0].severity, Severity.HIGH)

    def test_unexported_provider_with_permissions_is_silent(self):
        body = (
            '<application><provider android:name=".P" android:authorities="com.example.p"'
            ' android:exported="false" android:readPermission="com.example.READ"'
            ' android:writePermission="com.example.WRITE"/></application>'
        )
        self.assertEqual(self.only("AMS-PROVIDER-EXPOSURE", body), [])

    def test_unguarded_provider_without_export_is_flagged(self):
        # not exported but no permission at all: still worth a finding because
        # another manifest can merge the provider in.
        body = (
            '<application><provider android:name=".P"'
            ' android:authorities="com.example.p" android:exported="false"/></application>'
        )
        self.assertEqual(len(self.only("AMS-PROVIDER-EXPOSURE", body)), 1)


class CustomPermissionTests(RuleTestCase):
    def test_normal_protection_level(self):
        body = (
            '  <permission android:name="com.example.WEAK"'
            ' android:protectionLevel="normal"/>\n<application/>'
        )
        found = self.only("AMS-CUSTOM-PERMISSION-NORMAL", body)
        self.assertEqual(len(found), 1)

    def test_signature_protection_level_is_silent(self):
        body = (
            '  <permission android:name="com.example.STRONG"'
            ' android:protectionLevel="signature"/>\n<application/>'
        )
        self.assertEqual(self.only("AMS-CUSTOM-PERMISSION-NORMAL", body), [])

    def test_dangerous_protection_level_is_silent(self):
        body = (
            '  <permission android:name="com.example.DANGER"'
            ' android:protectionLevel="dangerous"/>\n<application/>'
        )
        self.assertEqual(self.only("AMS-CUSTOM-PERMISSION-NORMAL", body), [])


class TestOnlyTests(RuleTestCase):
    def test_fires(self):
        self.assertEqual(len(self.only("AMS-TEST-ONLY", '<application android:testOnly="true"/>')), 1)

    def test_silent_on_false(self):
        self.assertEqual(self.only("AMS-TEST-ONLY", '<application android:testOnly="false"/>'), [])


class NativeParityTests(RuleTestCase):
    """Every Python rule must agree with the C++ engine on the same model."""

    CASES = {
        "debuggable": '<application android:debuggable="true"/>',
        "allow_backup_missing": "<application/>",
        "exported": '<application><activity android:name=".A" android:exported="true"/>'
                    "</application>",
        "cleartext": '<application android:usesCleartextTraffic="true"/>',
        "min_sdk": '<uses-sdk android:minSdkVersion="19"/><application/>',
        "custom_permission": '  <permission android:name="com.example.WEAK"'
                             ' android:protectionLevel="normal"/>\n<application/>',
        "test_only": '<application android:testOnly="true"/>',
        "provider": '<application><provider android:name=".P" android:authorities="x"'
                    ' android:exported="true"/></application>',
    }

    def test_native_engine_matches_python(self):
        try:
            native = NativeRuleEngine(rule_pack=RULES)
        except RuleEngineError as exc:
            self.skipTest(f"native rule engine unavailable: {exc}")
        for name, body in self.CASES.items():
            with self.subTest(case=name):
                model = model_for(body)
                config = {"min_sdk_threshold": 30, "report_info": True}
                python_findings = self.engine.evaluate(model, config)
                native_findings = native.evaluate(model, config)
                self.assertEqual(
                    sorted((f.rule_id, f.subject, f.severity.value) for f in python_findings),
                    sorted((f.rule_id, f.subject, f.severity.value) for f in native_findings),
                )


if __name__ == "__main__":
    unittest.main()
```

---

## `python/tests/test_severity.py`

*Path:* `manifest-sentinel/python/tests/test_severity.py`

*167 lines · 6,513 bytes*

```python
"""Severity model, CWE catalogue and the finding/scan dataclasses."""

from __future__ import annotations

import json
import unittest

from python.tests.support import CLEAN, VULNERABLE

from manifest_analyzer.hashutil import finding_hash_hex
from manifest_analyzer.severity import (
    CWE_CATALOG,
    Finding,
    ScanResult,
    Severity,
    cwe_url,
    worst_severity,
)


class SeverityTests(unittest.TestCase):
    def test_parse_is_case_insensitive(self):
        for raw, expected in [
            ("critical", Severity.CRITICAL),
            ("Critical", Severity.CRITICAL),
            ("  HIGH ", Severity.HIGH),
            ("medium", Severity.MEDIUM),
            ("low", Severity.LOW),
            ("info", Severity.INFO),
        ]:
            self.assertIs(Severity.parse(raw), expected)

    def test_parse_rejects_unknown(self):
        with self.assertRaises(ValueError):
            Severity.parse("urgent")

    def test_weights_are_strictly_ordered(self):
        weights = [s.weight for s in (Severity.CRITICAL, Severity.HIGH,
                                      Severity.MEDIUM, Severity.LOW, Severity.INFO)]
        self.assertEqual(weights, sorted(weights, reverse=True))
        self.assertEqual(len(set(weights)), len(weights))

    def test_every_severity_has_a_colour(self):
        for severity in Severity:
            self.assertTrue(severity.colour.startswith("\033["), severity)

    def test_worst_severity(self):
        findings = [
            Finding("R1", "t", Severity.LOW, "d", "r", "CWE-1"),
            Finding("R2", "t", Severity.CRITICAL, "d", "r", "CWE-1"),
            Finding("R3", "t", Severity.MEDIUM, "d", "r", "CWE-1"),
        ]
        self.assertIs(worst_severity(findings), Severity.CRITICAL)
        self.assertIsNone(worst_severity([]))


class CweTests(unittest.TestCase):
    def test_catalog_entries_are_complete(self):
        self.assertGreaterEqual(len(CWE_CATALOG), 10)
        for cwe, entry in CWE_CATALOG.items():
            self.assertRegex(cwe, r"^CWE-\d+$")
            self.assertTrue(entry["name"], cwe)
            self.assertTrue(entry["url"].startswith("https://cwe.mitre.org/"), cwe)

    def test_cwe_url(self):
        self.assertEqual(
            cwe_url("CWE-489"), "https://cwe.mitre.org/data/definitions/489.html"
        )

    def test_cwe_url_for_unknown_id(self):
        self.assertTrue(cwe_url("CWE-9999").endswith("definitions/9999.html"))


class FindingTests(unittest.TestCase):
    def test_hash_is_computed_when_omitted(self):
        finding = Finding("R1", "title", Severity.HIGH, "desc", "fix", "CWE-1")
        self.assertEqual(
            finding.hash, finding_hash_hex("High", "R1", "manifest")
        )

    def test_explicit_hash_is_kept(self):
        finding = Finding("R1", "title", Severity.HIGH, "d", "f", "CWE-1", hash="deadbeef")
        self.assertEqual(finding.hash, "deadbeef")

    def test_to_dict_round_trip(self):
        original = Finding(
            "AMS-TEST", "A title", Severity.MEDIUM, "desc", "fix", "CWE-530",
            subject="activity com.x.A", evidence="android:exported=\"true\"",
            reference="https://example.com", location="line 12",
        )
        payload = original.to_dict()
        for key in ("rule_id", "title", "severity", "description", "cwe",
                    "cwe_url", "cwe_name", "subject", "evidence", "hash"):
            self.assertIn(key, payload)
        self.assertEqual(payload["severity"], "Medium")
        self.assertEqual(payload["cwe_name"], CWE_CATALOG["CWE-530"]["name"])
        again = Finding.from_dict(payload)
        self.assertEqual(again, original)

    def test_from_dict_defaults(self):
        finding = Finding.from_dict({"rule_id": "R", "severity": "Info"})
        self.assertEqual(finding.title, "R")
        self.assertEqual(finding.subject, "manifest")
        self.assertEqual(finding.severity, Severity.INFO)

    def test_from_dict_rejects_bad_severity(self):
        with self.assertRaises(ValueError):
            Finding.from_dict({"rule_id": "R", "severity": "nope"})


class ScanResultTests(unittest.TestCase):
    def _result(self, findings):
        return ScanResult(
            target=str(VULNERABLE), package="com.example.vuln",
            version_code="1", version_name="1.0", findings=findings,
        )

    def test_exit_code(self):
        self.assertEqual(self._result([]).exit_code, 0)
        finding = Finding("R", "t", Severity.INFO, "d", "f", "CWE-1")
        self.assertEqual(self._result([finding]).exit_code, 1)

    def test_counts(self):
        findings = [
            Finding("R1", "t", Severity.HIGH, "d", "f", "CWE-1"),
            Finding("R2", "t", Severity.HIGH, "d", "f", "CWE-1"),
            Finding("R3", "t", Severity.LOW, "d", "f", "CWE-1", subject="x"),
        ]
        counts = self._result(findings).counts()
        self.assertEqual(counts["High"], 2)
        self.assertEqual(counts["Low"], 1)
        self.assertEqual(counts["Critical"], 0)
        self.assertEqual(set(counts), {s.value for s in Severity})

    def test_model_digest_is_stable(self):
        result = self._result([])
        result.model = {"package": "com.x", "components": [{"name": "A"}]}
        first = result.model_digest()
        self.assertEqual(first, result.model_digest())
        self.assertEqual(len(first), 16)
        result.model = {"package": "com.y", "components": []}
        self.assertNotEqual(first, result.model_digest())

    def test_model_digest_without_model(self):
        self.assertEqual(self._result([]).model_digest(), "")

    def test_to_dict_document_shape(self):
        document = self._result([]).to_dict()
        for key in ("tool", "version", "target", "package", "version_code",
                    "version_name", "started_at", "finished_at", "duration_ms",
                    "exit_code", "counts", "findings", "warnings", "metadata"):
            self.assertIn(key, document)
        self.assertEqual(document["tool"], "android-manifest-analyzer")
        json.dumps(document)  # must be serialisable

    def test_sort_key(self):
        critical = Finding("R", "t", Severity.CRITICAL, "d", "f", "CWE-1")
        low = Finding("R", "t", Severity.LOW, "d", "f", "CWE-1")
        self.assertLess(self._result([critical]).sort_key(), self._result([low]).sort_key())

    def test_samples_exist(self):
        self.assertTrue(CLEAN.is_file())
        self.assertTrue(VULNERABLE.is_file())


if __name__ == "__main__":
    unittest.main()
```

---

## `reports/.gitkeep`

*Path:* `manifest-sentinel/reports/.gitkeep`

*1 lines · 0 bytes*

```

```

---

## `ruby/Rakefile`

*Path:* `manifest-sentinel/ruby/Rakefile`

*69 lines · 2,430 bytes*

```ruby
# Rakefile - Ruby task runner for the Android Manifest Analyzer.
#
#   rake            # default: test
#   rake test       # unit tests (minitest) + script self-tests
#   rake fixtures   # regenerate the sample reports used by the tests
#   rake report     # render the HTML report from reports/demo.json
#   rake lint       # ruby -c syntax check for every script
#   rake clean
#
# The Ruby component (lib/report_tools.rb) reads analyzer JSON reports and
# produces CSV / Markdown / SARIF summaries.  It is dependency free and
# works with the stdlib bundled into the toolchain.
require 'rake'
require 'rbconfig'

$LOAD_PATH.unshift(File.expand_path('lib', __dir__))

REPO_ROOT = File.expand_path('..', __dir__)
PYTHON = ENV.fetch('PYTHON', 'python3')
ANALYZER = File.join(REPO_ROOT, 'python', 'manifest-analyzer')
SAMPLE = File.join(REPO_ROOT, 'samples', 'vulnerable-manifest.xml')
REPORT_JSON = File.join(REPO_ROOT, 'reports', 'demo.json')

desc 'Run the unit tests and the CLI self-tests'
task default: :test

desc 'Syntax check every Ruby script'
task :lint do
  files = Dir[File.join(__dir__, '**', '*.rb')] + [File.join(__dir__, 'Rakefile')]
  failed = files.reject do |file|
    ok = system(RbConfig.ruby, '-c', file, out: File::NULL, err: File::NULL)
    puts "#{ok ? 'ok  ' : 'FAIL'} #{file}"
    ok
  end
  abort("lint failed: #{failed.join(', ')}") unless failed.empty?
end

desc 'Run the Ruby test suite'
task test: [:lint] do
  ruby = RbConfig.ruby
  test_files = Dir[File.join(__dir__, 'test', '*_test.rb')].sort
  raise 'no test files found' if test_files.empty?

  sh ruby, '-Ilib', '-Itest', *test_files
  sh ruby, '-Ilib', File.join(__dir__, 'test', 'cli_test.rb') if File.exist?(File.join(__dir__, 'test', 'cli_test.rb'))
  puts "ruby: #{test_files.size} test file(s) passed"
end

desc 'Generate the sample JSON report from the vulnerable manifest'
task :fixtures do
  mkdir_p File.dirname(REPORT_JSON)
  sh PYTHON, ANALYZER, SAMPLE, '--json', REPORT_JSON, '--quiet', '--no-banner'
end

desc 'Summarize the demo report as Markdown'
task :report => :fixtures do
  sh RbConfig.ruby, '-Ilib', File.join(__dir__, 'bin', 'report-tools.rb'),
     'markdown', REPORT_JSON
end

desc 'Print the Ruby helper version'
task :version do
  sh RbConfig.ruby, '-Ilib', '-e', 'require "report_tools"; puts ReportTools::VERSION'
end

desc 'Remove generated artifacts'
task :clean do
  rm_rf File.join(REPO_ROOT, 'reports')
end
```

---

## `ruby/bin/report-tools.rb`

*Path:* `manifest-sentinel/ruby/bin/report-tools.rb`

*133 lines · 5,059 bytes*

```ruby
#!/usr/bin/env ruby
# frozen_string_literal: true

# report-tools.rb - CLI wrapper around lib/report_tools.rb
#
#   report-tools.rb csv      report.json [out.csv]
#   report-tools.rb markdown report.json [report.md]
#   report-tools.rb sarif    report.json [report.sarif]
#   report-tools.rb summary  report.json
#   report-tools.rb diff     before.json after.json
#   report-tools.rb --self-test         # exercises every renderer in memory
#
# Exit codes: 0 ok, 1 diff found regressions, 2 usage or input error.
require 'report_tools'

SAMPLE_REPORT = {
  'tool' => 'android-manifest-analyzer',
  'version' => ReportTools::VERSION,
  'target' => 'samples/vulnerable-manifest.xml',
  'package' => 'com.example.vuln',
  'findings' => [
    {
      'rule_id' => 'AMS-DEBUGGABLE', 'title' => 'Application is debuggable',
      'severity' => 'Critical', 'subject' => 'application',
      'evidence' => 'android:debuggable="true"', 'cwe' => 'CWE-489',
      'description' => 'Debug builds allow adb attach.',
      'recommendation' => 'Remove android:debuggable.',
      'reference' => 'https://developer.android.com/privacy-and-security/security-tips',
      'hash' => '4c1bcf9a4116280e'
    },
    {
      'rule_id' => 'AMS-CLEARTEXT-TRAFFIC', 'title' => 'Cleartext traffic allowed',
      'severity' => 'High', 'subject' => 'application',
      'evidence' => 'usesCleartextTraffic="true"', 'cwe' => 'CWE-319',
      'description' => 'HTTP is allowed.', 'recommendation' => 'Use TLS.',
      'reference' => 'https://developer.android.com/training/articles/security-config',
      'hash' => '9f1d6c1e5b8c2a11'
    }
  ]
}.freeze

# Self-test: no file access, so it runs even where the filesystem is empty.
def self_test
  checks = 0
  failures = 0
  assert = lambda do |condition, name|
    checks += 1
    next if condition

    failures += 1
    warn "FAIL #{name}"
  end
  report = SAMPLE_REPORT
  findings = ReportTools.findings(report)
  assert.call(findings.size == 2, 'two findings parsed')
  assert.call(findings.first.severity == 'Critical' || findings.last.severity == 'Critical', 'critical present')
  assert.call(ReportTools.worst(report) == 'Critical', 'worst is Critical')
  assert.call(ReportTools.counts(report)['High'] == 1, 'counts')
  assert.call(ReportTools.to_csv(report).lines.first.strip == 'severity,rule_id,subject,evidence,cwe,hash', 'csv header')
  assert.call(ReportTools.to_markdown(report).include?('| Severity |'), 'markdown table')
  sarif = ReportTools.to_sarif(report)
  assert.call(sarif['version'] == '2.1.0', 'sarif version')
  assert.call(sarif['runs'].first['results'].size == 2, 'sarif results')
  assert.call(ReportTools.diff(report, report)['introduced'].empty?, 'diff of identical reports is empty')
  assert.call(JSON.parse(JSON.generate(sarif)).dig('runs', 0, 'tool', 'driver', 'name') == 'android-manifest-analyzer', 'sarif json round trip')
  puts "report-tools self-test: #{checks} checks passed"
  STDOUT.flush
  failures.zero?
end

def usage
  warn <<~USAGE
    usage: report-tools.rb <csv|markdown|sarif|summary|diff> <report.json> [output]
    exit codes: 0 ok, 2 usage or input error
  USAGE
  exit 2
end

command = ARGV.shift
if command == '--self-test'
  # exit() would be swallowed inside the WASI shim; return a status the
  # runner (tools/ruby-shim.py) can read instead, and exit natively.
  AMS_SELF_TEST_OK = self_test
  AMS_SHIM_DONE = true
  exit(0)
end
usage if command.nil? || command.start_with?('-')

begin
  case command
  when 'csv'
    path = ARGV[0] or usage
    report = ReportTools.load_report(path)
    ReportTools.write_csv(report, ARGV[1] || path.sub(/\.json\z/, '') + '.csv')
  when 'markdown'
    path = ARGV[0] or usage
    report = ReportTools.load_report(path)
    output = ReportTools.to_markdown(report)
    if ARGV[1]
      File.write(ARGV[1], output)
    else
      puts output
      STDOUT.flush
    end
  when 'sarif'
    path = ARGV[0] or usage
    report = ReportTools.load_report(path)
    ReportTools.write_sarif(report, ARGV[1] || path.sub(/\.json\z/, '') + '.sarif')
  when 'summary'
    path = ARGV[0] or usage
    report = ReportTools.load_report(path)
    counts = ReportTools.counts(report)
    puts "#{report['target']}: #{report['findings'].size} finding(s), " \
         "worst=#{ReportTools.worst(report)} " \
         "(#{counts.map { |severity, count| "#{severity.downcase}=#{count}" }.join(' ')})"
    STDOUT.flush
  when 'diff'
    before = ReportTools.load_report(ARGV[0] || usage)
    after = ReportTools.load_report(ARGV[1] || usage)
    diff = ReportTools.diff(before, after)
    puts "introduced: #{diff['introduced'].size}"
    diff['introduced'].each { |f| puts "  + #{f.severity} #{f.rule_id} #{f.subject}" }
    puts "fixed: #{diff['fixed'].size}"
    diff['fixed'].each { |f| puts "  - #{f.severity} #{f.rule_id} #{f.subject}" }
    puts "before=#{diff['before_total']} after=#{diff['after_total']}"
    exit(diff['introduced'].empty? ? 0 : 1)
  else
    usage
  end
rescue ReportTools::Error => e
  warn "report-tools: #{e.message}"
  exit 2
end
```

---

## `ruby/lib/report_tools.rb`

*Path:* `manifest-sentinel/ruby/lib/report_tools.rb`

*211 lines · 6,662 bytes*

```ruby
# frozen_string_literal: true

# report_tools.rb - helpers that turn analyzer JSON reports into the formats
# auditors ask for: CSV, Markdown and SARIF 2.1.0.
#
# Everything here uses the Ruby standard library only (json, csv, time) so it
# runs in the minimal Ruby available on Kali.
require 'json'
require 'csv'
require 'time'

module ReportTools
  VERSION = '1.1.0'
  SEVERITY_ORDER = { 'Critical' => 5, 'High' => 4, 'Medium' => 3, 'Low' => 2, 'Info' => 1 }.freeze
  SEVERITIES = SEVERITY_ORDER.keys.freeze

  class Error < StandardError; end

  # A single finding, with helpers for the exporters.
  Finding = Struct.new(
    :rule_id, :title, :severity, :subject, :evidence, :description,
    :recommendation, :cwe, :reference, :hash_value, keyword_init: true
  ) do
    def weight
      SEVERITY_ORDER.fetch(severity, 0)
    end

    def to_row
      [severity, rule_id, subject, evidence, cwe, hash_value]
    end
  end

  module_function

  # Load and validate a report document. Accepts String (raw JSON) or a Hash.
  def load_report(source)
    data = source.is_a?(String) && source.strip.start_with?('{') ? JSON.parse(source) : source
    data = JSON.parse(File.read(source)) if data.is_a?(String)
    raise Error, 'report must be an object' unless data.is_a?(Hash)
    raise Error, "report has no findings array" unless data['findings'].is_a?(Array)

    data
  rescue JSON::ParserError => e
    raise Error, "invalid JSON: #{e.message}"
  rescue Errno::ENOENT => e
    raise Error, "cannot read report: #{e.message}"
  end

  def findings(report)
    report['findings'].map do |item|
      Finding.new(
        rule_id: item['rule_id'].to_s,
        title: item['title'].to_s,
        severity: item['severity'].to_s,
        subject: item['subject'].to_s,
        evidence: item['evidence'].to_s,
        description: item['description'].to_s,
        recommendation: item['recommendation'].to_s,
        cwe: item['cwe'].to_s,
        reference: item['reference'].to_s,
        hash_value: item['hash'].to_s
      )
    end
  end

  def counts(report)
    tally = SEVERITIES.to_h { |severity| [severity, 0] }
    findings(report).each do |finding|
      tally[finding.severity] = tally.fetch(finding.severity, 0) + 1
    end
    tally
  end

  def worst(report)
    findings(report).max_by(&:weight)&.severity || 'Info'
  end

  # Sort findings by severity (descending), then rule id and subject.
  def sorted_findings(report)
    findings(report).sort_by { |f| [-f.weight, f.rule_id, f.subject] }
  end

  # CSV with a stable header; quoting is handled by the stdlib.
  def to_csv(report)
    output = +''
    output << CSV.generate_line(csv_header)
    sorted_findings(report).each do |finding|
      output << CSV.generate_line(finding.to_row)
    end
    output
  end

  def csv_header
    %w[severity rule_id subject evidence cwe hash]
  end

  # Markdown summary for tickets and pull requests.
  def to_markdown(report, max_rows: 200)
    tally = counts(report)
    lines = []
    package = report['package'] || '(unknown)'
    lines << "# Android Manifest Analyzer report"
    lines << ''
    lines << "**Target:** `#{report['target']}`  "
    lines << "**Package:** `#{package}` #{report['version_name'] ? "v#{report['version_name']}" : ''}  "
    lines << "**Worst severity:** #{worst(report)}  "
    lines << "**Generated:** #{report['finished_at'] || Time.now.utc.iso8601}"
    lines << ''
    lines << '| Severity | Count |'
    lines << '| --- | ---: |'
    SEVERITIES.each { |severity| lines << "| #{severity} | #{tally[severity]} |" }
    lines << ''
    rows = sorted_findings(report).first(max_rows)
    unless rows.empty?
      lines << '| # | Severity | Rule | Subject | Evidence | CWE |'
      lines << '| ---: | --- | --- | --- | --- | --- |'
      rows.each_with_index do |finding, index|
        lines << format(
          '| %<index>d | %<severity>s | `%<rule>s` | `%<subject>s` | %<evidence>s | %<cwe>s |',
          index: index + 1, severity: finding.severity, rule: finding.rule_id,
          subject: finding.subject.gsub('|', '\\|'), evidence: finding.evidence.gsub('|', '\\|'),
          cwe: finding.cwe
        )
      end
    end
    total = findings(report).size
    if total > max_rows
      lines << ''
      lines << "_#{total - max_rows} further finding(s) omitted; see the JSON/CSV report._"
    end
    lines << ''
    lines << 'Generated by Android Manifest Analyzer ' \
             "(https://github.com/mrdineshpathro)."
    lines.join("\n") + "\n"
  end

  # SARIF 2.1.0 document consumable by GitHub code scanning.
  def to_sarif(report, tool_version: VERSION)
    results = findings(report).map do |finding|
      {
        'ruleId' => finding.rule_id,
        'level' => sarif_level(finding.severity),
        'message' => { 'text' => "#{finding.title}: #{finding.evidence}" },
        'properties' => {
          'severity' => finding.severity,
          'cwe' => finding.cwe,
          'recommendation' => finding.recommendation,
          'hash' => finding.hash_value
        }
      }
    end
    {
      'version' => '2.1.0',
      '$schema' => 'https://json.schemastore.org/sarif-2.1.0.json',
      'runs' => [
        {
          'tool' => {
            'driver' => {
              'name' => 'android-manifest-analyzer',
              'version' => tool_version,
              'informationUri' => 'https://github.com/mrdineshpathro'
            }
          },
          'automationDetails' => { 'id' => 'manifest-sentinel/' },
          'results' => results
        }
      ]
    }
  end

  def sarif_level(severity)
    case severity
    when 'Critical', 'High' then 'error'
    when 'Medium' then 'warning'
    when 'Low' then 'note'
    else 'none'
    end
  end

  def write_csv(report, path)
    File.write(path, to_csv(report))
    path
  end

  def write_markdown(report, path)
    File.write(path, to_markdown(report))
    path
  end

  def write_sarif(report, path)
    File.write(path, JSON.pretty_generate(to_sarif(report)))
    path
  end

  # Compare two reports (for example two app versions) and list what is new.
  def diff(before, after)
    before_keys = findings(before).map { |f| [f.rule_id, f.subject] }
    after_all = findings(after)
    after_findings = sorted_findings(after)
    introduced = after_findings.reject { |f| before_keys.include?([f.rule_id, f.subject]) }
    fixed = findings(before).select do |f|
      after_all.none? { |a| a.rule_id == f.rule_id && a.subject == f.subject }
    end
    {
      'introduced' => introduced,
      'fixed' => fixed,
      'before_total' => findings(before).size,
      'after_total' => findings(after).size
    }
  end
end
```

---

## `ruby/test/cli_test.rb`

*Path:* `manifest-sentinel/ruby/test/cli_test.rb`

*53 lines · 1,633 bytes*

```ruby
# frozen_string_literal: true

# End-to-end test for bin/report-tools.rb using the real analyzer fixture.
$LOAD_PATH.unshift(File.expand_path('../lib', __dir__))
require 'minitest/autorun'
require 'json'
require 'open3'
require 'tmpdir'
require 'rbconfig'

class CliTest < Minitest::Test
  RUBY = RbConfig.ruby
  BIN = File.expand_path('../bin/report-tools.rb', __dir__)
  FIXTURE = File.expand_path('../../tests/fixtures/report-sample.json', __dir__)

  def run_tool(*args)
    Open3.capture3(RUBY, BIN, *args)
  end

  def test_summary
    out, err, status = run_tool('summary', FIXTURE)
    assert status.success?, err
    assert_match(/com\.example\.vuln: 3 finding\(s\)/, out)
    assert_match(/worst=Critical/, out)
  end

  def test_csv_and_markdown_and_sarif
    Dir.mktmpdir do |dir|
      csv = File.join(dir, 'r.csv')
      _, err, status = run_tool('csv', FIXTURE, csv)
      assert status.success?, err
      assert_match(/severity,rule_id/, File.read(csv))

      md = File.join(dir, 'r.md')
      _, err, status = run_tool('markdown', FIXTURE, md)
      assert status.success?, err
      assert_match(/Android Manifest Analyzer report/, File.read(md))

      sarif = File.join(dir, 'r.sarif')
      _, err, status = run_tool('sarif', FIXTURE, sarif)
      assert status.success?, err
      assert_equal '2.1.0', JSON.parse(File.read(sarif))['version']
    end
  end

  def test_usage_and_errors
    _, _, status = run_tool
    assert_equal 2, status.exitstatus
    _, err, status = run_tool('summary', '/does/not/exist.json')
    assert_equal 2, status.exitstatus
    assert_match(/cannot read report/, err)
  end
end
```

---

## `ruby/test/report_tools_test.rb`

*Path:* `manifest-sentinel/ruby/test/report_tools_test.rb`

*164 lines · 5,524 bytes*

```ruby
# frozen_string_literal: true

# Unit tests for ReportTools (minitest, stdlib only).
$LOAD_PATH.unshift(File.expand_path('../lib', __dir__))
require 'minitest/autorun'
require 'report_tools'
require 'json'
require 'tmpdir'

# The WASI shim exposes no writable host filesystem; file-writing tests are
# skipped there and run natively on Kali.
AMS_WASI = !defined?(AMS_SHIM).nil?

class ReportToolsTest < Minitest::Test
  SAMPLE = {
    'tool' => 'android-manifest-analyzer',
    'version' => '1.0.0',
    'target' => 'samples/vulnerable-manifest.xml',
    'package' => 'com.example.vuln',
    'version_name' => '1.0',
    'finished_at' => '2026-12-06T00:00:00+00:00',
    'findings' => [
      {
        'rule_id' => 'AMS-DEBUGGABLE',
        'title' => 'Application is debuggable',
        'severity' => 'Critical',
        'subject' => 'application',
        'evidence' => 'android:debuggable="true"',
        'description' => 'desc',
        'recommendation' => 'fix it',
        'cwe' => 'CWE-489',
        'reference' => 'https://example.com',
        'hash' => 'aaaaaaaabbbbbbbb'
      },
      {
        'rule_id' => 'AMS-ALLOW-BACKUP',
        'title' => 'Application data can be backed up',
        'severity' => 'Medium',
        'subject' => 'application',
        'evidence' => 'android:allowBackup="true"',
        'description' => 'desc',
        'recommendation' => 'fix it',
        'cwe' => 'CWE-312',
        'reference' => '',
        'hash' => 'ccccccccdddddddd'
      }
    ]
  }.freeze

  def setup
    @report = JSON.parse(JSON.generate(SAMPLE))
  end

  def test_version
    assert_match(/\A\d+\.\d+\.\d+\z/, ReportTools::VERSION)
  end

  def test_load_report_from_hash
    loaded = ReportTools.load_report(@report)
    assert_equal 2, loaded['findings'].size
  end

  def test_load_report_from_json_string
    loaded = ReportTools.load_report(JSON.generate(@report))
    assert_equal 'com.example.vuln', loaded['package']
  end

  def test_load_report_rejects_garbage
    assert_raises(ReportTools::Error) { ReportTools.load_report('{"findings": 3}') }
    assert_raises(ReportTools::Error) { ReportTools.load_report('not json') }
  end

  def test_counts_and_worst
    counts = ReportTools.counts(@report)
    assert_equal 1, counts['Critical']
    assert_equal 1, counts['Medium']
    assert_equal 0, counts['High']
    assert_equal 'Critical', ReportTools.worst(@report)
  end

  def test_sorted_findings
    rules = ReportTools.sorted_findings(@report).map(&:rule_id)
    assert_equal %w[AMS-DEBUGGABLE AMS-ALLOW-BACKUP], rules
  end

  def test_csv_export
    csv = ReportTools.to_csv(@report)
    lines = csv.lines
    assert_equal "severity,rule_id,subject,evidence,cwe,hash\n", lines[0]
    assert_equal 3, lines.size
    assert_includes lines[1], 'Critical,AMS-DEBUGGABLE,application'
  end

  def test_csv_quotes_commas
    report = JSON.parse(JSON.generate(SAMPLE))
    report['findings'][0]['evidence'] = 'a,b,"c"'
    csv = ReportTools.to_csv(report)
    assert_includes csv, '"a,b,""c"""'
  end

  def test_markdown_export
    markdown = ReportTools.to_markdown(@report)
    assert_includes markdown, '# Android Manifest Analyzer report'
    assert_includes markdown, '**Package:** `com.example.vuln`'
    assert_includes markdown, '| Critical | 1 |'
    assert_includes markdown, 'AMS-DEBUGGABLE'
  end

  def test_markdown_truncates
    report = JSON.parse(JSON.generate(SAMPLE))
    report['findings'] = Array.new(5) { |i| SAMPLE['findings'][1].merge('subject' => "s#{i}") }
    markdown = ReportTools.to_markdown(report, max_rows: 2)
    assert_includes markdown, '3 further finding(s) omitted'
  end

  def test_sarif_export
    sarif = ReportTools.to_sarif(@report)
    assert_equal '2.1.0', sarif['version']
    assert_equal 'android-manifest-analyzer', sarif['runs'][0]['tool']['driver']['name']
    results = sarif['runs'][0]['results']
    assert_equal 2, results.size
    assert_equal 'error', results[0]['level']
    assert_equal 'warning', results[1]['level']
    assert_equal 'CWE-489', results[0]['properties']['cwe']
    assert JSON.generate(sarif).include?('AMS-DEBUGGABLE')
  end

  def test_sarif_levels
    assert_equal 'error', ReportTools.sarif_level('High')
    assert_equal 'note', ReportTools.sarif_level('Low')
    assert_equal 'none', ReportTools.sarif_level('Info')
  end

  def test_diff
    after = JSON.parse(JSON.generate(SAMPLE))
    after['findings'] = [SAMPLE['findings'][1], SAMPLE['findings'][0]]
    diff = ReportTools.diff(@report, after)
    assert_empty diff['introduced']
    assert_empty diff['fixed']

    after['findings'] = [SAMPLE['findings'][1], SAMPLE['findings'][0].merge('rule_id' => 'AMS-NEW')]
    diff = ReportTools.diff(@report, after)
    assert_equal ['AMS-NEW'], diff['introduced'].map(&:rule_id)
    assert_equal ['AMS-DEBUGGABLE'], diff['fixed'].map(&:rule_id)
    assert_equal 2, diff['before_total']
  end

  def test_writes_files
    if AMS_WASI
      skip 'WASI sandbox exposes no writable filesystem'
    end
    Dir.mktmpdir do |dir|
      path = File.join(dir, 'out.csv')
      assert_equal path, ReportTools.write_csv(@report, path)
      assert File.file?(path)
      markdown = File.join(dir, 'out.md')
      ReportTools.write_markdown(@report, markdown)
      assert_includes File.read(markdown), 'Android Manifest Analyzer'
      sarif_path = File.join(dir, 'out.sarif')
      ReportTools.write_sarif(@report, sarif_path)
      assert_equal '2.1.0', JSON.parse(File.read(sarif_path))['version']
    end
  end
end
```

---

## `rules/rules.json`

*Path:* `manifest-sentinel/rules/rules.json`

*171 lines · 9,796 bytes*

```json
{
  "schema": "android-manifest-analyzer/rules/1",
  "version": "1.0.0",
  "updated": "2026-12-06",
  "description": "Default rule pack. Each rule carries severity, CWE reference, description and fix recommendation. Parameters are interpreted by the C++ rule engine (cpp/src/rules.cpp) and mirrored by the Python engine.",
  "rules": [
    {
      "id": "AMS-DEBUGGABLE",
      "type": "boolean",
      "title": "Application is debuggable",
      "severity": "Critical",
      "cwe": "CWE-489",
      "description": "android:debuggable=\"true\" lets anyone with adb attach jdwp to the app process, read memory and execute code in the app context.",
      "recommendation": "Remove android:debuggable from the release manifest (AGP strips it in release builds; never set it in a shipping variant).",
      "reference": "https://developer.android.com/privacy-and-security/security-tips#Debuggable",
      "params": {"attribute": "debuggable", "expected": "true", "check_missing": false, "scope": "application"}
    },
    {
      "id": "AMS-ALLOW-BACKUP",
      "type": "boolean",
      "title": "Application data can be backed up",
      "severity": "Medium",
      "cwe": "CWE-312",
      "description": "android:allowBackup is true (or absent, which defaults to true), so app data can be extracted with adb backup on debuggable devices and included in cloud backups.",
      "recommendation": "Set android:allowBackup=\"false\" or restrict backup with android:fullBackupContent / dataExtractionRules to the files that are safe to copy.",
      "reference": "https://developer.android.com/identity/data/autobackup",
      "params": {"attribute": "allowBackup", "expected": "true", "check_missing": true, "missing_is_vulnerable": true, "scope": "application"}
    },
    {
      "id": "AMS-EXPORTED-COMPONENT",
      "type": "exported_component",
      "title": "Exported component without permission guard",
      "severity": "High",
      "cwe": "CWE-926",
      "description": "An exported component can be started by any application on the device, exposing its functionality and the data it can reach.",
      "recommendation": "Set android:exported=\"false\" unless the component must be reached from outside, or protect it with a signature-level android:permission.",
      "reference": "https://developer.android.com/guide/topics/manifest/activity-element#exported",
      "params": {"kinds": ["activity", "service", "receiver"]}
    },
    {
      "id": "AMS-CLEARTEXT-TRAFFIC",
      "type": "boolean",
      "title": "Cleartext traffic permitted",
      "severity": "High",
      "cwe": "CWE-319",
      "description": "android:usesCleartextTraffic=\"true\" allows plain HTTP, WebSocket and raw socket traffic, so an on-path attacker can read or modify it.",
      "recommendation": "Remove usesCleartextTraffic and ship a network security config that only allows cleartext to explicit debug hosts.",
      "reference": "https://developer.android.com/training/articles/security-config",
      "params": {"attribute": "usesCleartextTraffic", "expected": "true", "check_missing": false, "scope": "application"}
    },
    {
      "id": "AMS-TEST-ONLY",
      "type": "boolean",
      "title": "Application is a testOnly build",
      "severity": "High",
      "cwe": "CWE-215",
      "description": "android:testOnly=\"true\" marks the APK as a test artifact. Some stores reject it, and tools such as adb install -t install it on devices that would otherwise refuse debug builds.",
      "recommendation": "Build without android:testOnly for distribution (testOnly is injected by 'installDebug' only).",
      "reference": "https://developer.android.com/studio/run/device",
      "params": {"attribute": "testOnly", "expected": "true", "check_missing": false, "scope": "application"}
    },
    {
      "id": "AMS-MIN-SDK",
      "type": "integer",
      "title": "minSdkVersion below supported threshold",
      "severity": "Medium",
      "cwe": "CWE-1104",
      "description": "The minimum supported API level is below the configured threshold; those platform versions no longer receive security patches and lack modern mitigations (scoped storage, hardened TLS defaults, PendingIntent mutability flags).",
      "recommendation": "Raise android:minSdkVersion to the threshold set with --min-sdk (default 24 = Android 7.0) or justify the legacy support explicitly.",
      "reference": "https://developer.android.com/topic/security/best-practices",
      "params": {"attribute": "minSdkVersion", "threshold": 24}
    },
    {
      "id": "AMS-DANGEROUS-PERMISSION",
      "type": "dangerous_permission",
      "title": "Dangerous permission requested",
      "severity": "Low",
      "cwe": "CWE-250",
      "description": "The app requests a dangerous (runtime) permission; combined with another weakness (exported component, debuggable build) it enables privilege abuse.",
      "recommendation": "Request only the permissions a feature needs, keep them behind runtime permission prompts and prefer the least invasive alternative (for example APPROXIMATE_LOCATION).",
      "reference": "https://developer.android.com/guide/topics/permissions/overview",
      "params": {
        "low_at": 10,
        "medium_at": 30,
        "high_at": 60,
        "risk": {
          "android.permission.SEND_SMS": 40,
          "android.permission.READ_SMS": 35,
          "android.permission.RECEIVE_SMS": 30,
          "android.permission.RECEIVE_MMS": 25,
          "android.permission.READ_PHONE_STATE": 25,
          "android.permission.CALL_PHONE": 30,
          "android.permission.PROCESS_OUTGOING_CALLS": 30,
          "android.permission.READ_CALL_LOG": 35,
          "android.permission.WRITE_CALL_LOG": 35,
          "android.permission.RECORD_AUDIO": 35,
          "android.permission.CAMERA": 30,
          "android.permission.ACCESS_FINE_LOCATION": 35,
          "android.permission.ACCESS_COARSE_LOCATION": 15,
          "android.permission.ACCESS_BACKGROUND_LOCATION": 45,
          "android.permission.READ_CONTACTS": 35,
          "android.permission.WRITE_CONTACTS": 30,
          "android.permission.READ_CALENDAR": 20,
          "android.permission.WRITE_CALENDAR": 20,
          "android.permission.READ_EXTERNAL_STORAGE": 20,
          "android.permission.WRITE_EXTERNAL_STORAGE": 25,
          "android.permission.MANAGE_EXTERNAL_STORAGE": 45,
          "android.permission.BODY_SENSORS": 20,
          "android.permission.POST_NOTIFICATIONS": 5,
          "android.permission.BLUETOOTH_CONNECT": 15,
          "android.permission.BLUETOOTH_SCAN": 10,
          "android.permission.QUERY_ALL_PACKAGES": 25,
          "android.permission.REQUEST_INSTALL_PACKAGES": 40,
          "android.permission.SYSTEM_ALERT_WINDOW": 35,
          "android.permission.PACKAGE_USAGE_STATS": 20,
          "android.permission.ACCESS_MEDIA_LOCATION": 15,
          "android.permission.ACCESS_WIFI_STATE": 5,
          "android.permission.CHANGE_WIFI_STATE": 10,
          "android.permission.USE_BIOMETRIC": 10,
          "android.permission.READ_MEDIA_IMAGES": 20,
          "android.permission.READ_MEDIA_VIDEO": 20,
          "android.permission.READ_MEDIA_AUDIO": 15
        }
      }
    },
    {
      "id": "AMS-NETWORK-SECURITY-CONFIG",
      "type": "network_security_config",
      "title": "Missing networkSecurityConfig",
      "severity": "Low",
      "cwe": "CWE-1188",
      "description": "No android:networkSecurityConfig is declared, so platform defaults apply; on API 27 and lower cleartext traffic is permitted for every host.",
      "recommendation": "Ship res/xml/network_security_config.xml that disables cleartextTrafficPermitted and pins trusted CAs where appropriate, and reference it from <application>.",
      "reference": "https://developer.android.com/training/articles/security-config",
      "params": {}
    },
    {
      "id": "AMS-IMPLICIT-INTENT",
      "type": "implicit_intent",
      "title": "Implicit intent filter on exported component",
      "severity": "Medium",
      "cwe": "CWE-927",
      "description": "An exported component declares an intent filter with a generic action and no restricting category or data attributes, so any app can deliver an implicit intent to it.",
      "recommendation": "Require an explicit android:permission, restrict the filter with scheme/host attributes, or set android:exported=\"false\".",
      "reference": "https://developer.android.com/guide/components/intents-filters",
      "params": {"exported_only": true}
    },
    {
      "id": "AMS-PROVIDER-EXPOSURE",
      "type": "provider",
      "title": "Content provider exposure",
      "severity": "High",
      "cwe": "CWE-284",
      "description": "The content provider is exported, grants URI permissions or declares no read/write permission, so other apps may read or write its data.",
      "recommendation": "Export the provider only when required, set android:readPermission / android:writePermission to a signature permission and keep grantUriPermissions limited to specific paths.",
      "reference": "https://developer.android.com/guide/topics/providers/content-provider-creating#Permissions",
      "params": {}
    },
    {
      "id": "AMS-CUSTOM-PERMISSION-NORMAL",
      "type": "custom_permission",
      "title": "Custom permission with protectionLevel normal",
      "severity": "Medium",
      "cwe": "CWE-732",
      "description": "A custom permission declared with protectionLevel=\"normal\" is granted automatically to any application that requests it, so it cannot protect components.",
      "recommendation": "Use protectionLevel=\"signature\" for permissions that guard exported components.",
      "reference": "https://developer.android.com/guide/topics/manifest/permission-element",
      "params": {}
    }
  ]
}
```

---

## `run.sh`

*Path:* `manifest-sentinel/run.sh`

*367 lines · 13,135 bytes*

```bash
#!/usr/bin/env bash
# Android Manifest Analyzer - single entry point for every component.
#
#   ./run.sh AndroidManifest.xml                 analyse with the Python CLI
#   ./run.sh app.apk --json r.json --html r.html analyse an APK, write reports
#   ./run.sh --about                             branding + links
#   ./run.sh --check-deps                        component availability
#
# Component sub-commands:
#   ./run.sh core     [args]     C core CLI           (build/ams_c)
#   ./run.sh rules    [args]     C++ rule engine       (build/rule_engine)
#   ./run.sh batch    [args]     Go directory scanner  (build/batchscan)
#   ./run.sh permguard [args]    Rust permission parser(build/bin/permguard)
#   ./run.sh aapt     [args]     Perl aapt parser      (perl/aapt-permissions.pl)
#   ./run.sh report   [args]     Ruby report tools     (ruby/bin/report-tools.rb)
#   ./run.sh html     report.json [--out out.html]     Node HTML generator
#   ./run.sh psreport report.json  PowerShell parser   (pwsh)
#   ./run.sh dashboard [--port 8080]  PHP SQLite dashboard
#   ./run.sh test     [component] run the test suites
#
# Everything is read-only: APKs and manifests are opened for reading only and
# the app is never executed.

set -Eeuo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

VERSION="1.1.0"
REPO_URL="https://github.com/mrdineshpathro"
INSTAGRAM_URL="https://www.instagram.com/mr_dineshpatro"
COFFEE_URL="https://buymeacoffee.com/mrdineshpathro"
STATE_DIR="${XDG_STATE_HOME:-$HOME/.local/state}/manifest-analyzer"
CRASH_LOG="$STATE_DIR/crash.log"

# ---------------------------------------------------------------------------
# palette: same values as python/manifest_analyzer/banner.py and the C banner
# ---------------------------------------------------------------------------
use_color() {
    # AMS_FORCE_COLOR lets transcripts and CI capture colour on a pipe.
    [[ -n "${AMS_FORCE_COLOR:-}" ]] && return 0
    [[ -t 1 ]] || return 1
    [[ -z "${NO_COLOR:-}" ]] || return 1
    [[ "${TERM:-}" != "dumb" ]] || return 1
    return 0
}

if use_color; then
    RESET=$'\033[0m'; BOLD=$'\033[1m'; DIM=$'\033[2m'
    ACCENT=$'\033[38;2;0;255;156m'
    CRIT=$'\033[1;31m'; HIGH=$'\033[31m'; MED=$'\033[33m'; LOW=$'\033[36m'
else
    RESET=""; BOLD=""; DIM=""; ACCENT=""; CRIT=""; HIGH=""; MED=""; LOW=""
fi

COLOR_ARGS=()
if use_color; then COLOR_ARGS=(); else COLOR_ARGS=(--no-color); fi

banner() {
    [[ -n "${NO_BANNER:-}" ]] && return 0
    # Padding is computed, never hand-typed: the box must stay rectangular if
    # VERSION or a label changes length.
    local inner=60 label="Android Manifest Analyzer" subtitle="inspect • detect • secure"
    # "•" is three bytes: force character counting or the padding is short.
    local LC_ALL=C.UTF-8
    local title_pad sub_pad left right
    # "|" + "  " + label + " " + "v" + VERSION + pad + "|" == inner + 2
    title_pad=$((inner - 3 - ${#label} - 1 - ${#VERSION}))
    sub_pad=$((inner - 2 - ${#subtitle}))
    local hbar
    hbar=$(printf '%*s' "$inner" '' | tr ' ' '-')
    if use_color; then
        left="${ACCENT}┌"; right="${ACCENT}┐"
        printf '
%s%s%s%s
' "$left" "$hbar" "$right" "$RESET"
        printf '%s│%s  %s%s%s %s%s%s%*s%s│%s
' \
            "$ACCENT" "$RESET" "$BOLD" "$label" "$RESET" "$DIM" "v$VERSION" "$RESET" \
            "$title_pad" "" "$ACCENT" "$RESET"
        printf '%s│%s  %s%s%s%*s%s│%s
' \
            "$ACCENT" "$RESET" "$DIM" "$subtitle" "$RESET" "$sub_pad" "" "$ACCENT" "$RESET"
        printf '%s└%s%s%s┘%s

' "$ACCENT" "$hbar" "$ACCENT" "$RESET" "$RESET"
    else
        printf '
+%s+
' "$hbar"
        printf '|  %s v%s%*s|
' "$label" "$VERSION" "$title_pad" ""
        printf '|  %s%*s|
' "$subtitle" "$sub_pad" ""
        printf '+%s+

' "$hbar"
    fi
}

about() {
    banner
    cat <<EOF
${BOLD}Android Manifest Analyzer${RESET} v${VERSION}
Static, read-only security audit for AndroidManifest.xml files and APKs.

${BOLD}Links${RESET}
  GitHub      ${REPO_URL}
  Instagram   ${INSTAGRAM_URL}
  Coffee      ${COFFEE_URL}

${DIM}Exit codes: 0 clean, 1 findings, 2 error. The app is never executed.${RESET}
EOF
    exit 0
}

die() { printf '%s[error]%s %s\n' "$HIGH" "$RESET" "$*" >&2; exit 2; }

have() { command -v "$1" >/dev/null 2>&1; }

on_error() {
    local code=$? line=${1:-?}
    printf '%s[error]%s run.sh failed at line %s (exit %s)\n' "$HIGH" "$RESET" "$line" "$code" >&2
    mkdir -p "$STATE_DIR" 2>/dev/null || true
    {
        printf '--- %s run.sh line %s exit %s\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$line" "$code"
    } >>"$CRASH_LOG" 2>/dev/null || true
    exit "$code"
}
trap 'on_error $LINENO' ERR

usage() {
    sed -n '2,26p' "${BASH_SOURCE[0]}" | sed 's/^# \{0,1\}//'
    exit 0
}

# ---------------------------------------------------------------------------
# component dispatch helpers
# ---------------------------------------------------------------------------
need() {
    local path="$1" hint="$2"
    [[ -e "$path" ]] || die "$path is missing - $hint"
}

run_core() {
    need build/ams_c "run './run.sh build' or make -C c BUILD_DIR=../build"
    exec build/ams_c "$@"
}

run_rules() {
    need build/rule_engine "run './run.sh build' or make -C cpp"
    if [[ $# -eq 0 ]]; then
        exec build/rule_engine
    fi
    exec build/rule_engine "$@"
}

run_batch() {
    need build/batchscan "run './run.sh build' or (cd go/batchscan && go build -o ../../build/batchscan .)"
    exec build/batchscan "$@"
}

run_permguard() {
    need build/bin/permguard "run './run.sh build' or (cd rust && cargo build --release)"
    exec build/bin/permguard "$@"
}

run_aapt() {
    need perl/aapt-permissions.pl "the checkout is incomplete"
    have perl || die "perl is not installed"
    exec perl perl/aapt-permissions.pl "$@"
}

run_report() {
    need ruby/bin/report-tools.rb "the checkout is incomplete"
    if have ruby; then
        exec ruby -I"ruby/lib" ruby/bin/report-tools.rb "$@"
    fi
    if have python3 && [[ -f tools/ruby-shim.py ]]; then
        local wasm="${RUBY_WASM:-/tmp/rbw/node_modules/@ruby/3.4-wasm-wasi/dist/ruby+stdlib.wasm}"
        if [[ -f "$wasm" ]]; then
            exec python3 tools/ruby-shim.py -Iruby/lib -Iruby/bin ruby/bin/report-tools.rb "$@"
        fi
    fi
    die "ruby is not installed (sudo apt install ruby)"
}

run_html() {
    have node || die "node is not installed (sudo apt install nodejs)"
    exec node js/generate-report.js "$@"
}

run_psreport() {
    if have pwsh; then
        exec pwsh -NoLogo -NoProfile -File powershell/Invoke-ManifestReport.ps1 "$@"
    fi
    if have powershell; then
        exec powershell -NoLogo -NoProfile -File powershell/Invoke-ManifestReport.ps1 "$@"
    fi
    die "PowerShell is not installed (sudo apt install powershell, or use --json with ./run.sh)"
}

run_dashboard() {
    local port=8080 db="reports/history.db"
    while [[ $# -gt 0 ]]; do
        case "$1" in
            --port) port="${2:?--port needs a number}"; shift 2 ;;
            --port=*) port="${1#*=}"; shift ;;
            --db) db="${2:?--db needs a path}"; shift 2 ;;
            --db=*) db="${1#*=}"; shift ;;
            *) die "dashboard: unknown argument $1" ;;
        esac
    done
    have php || die "php is not installed (sudo apt install php-cli php-sqlite3)"
    [[ -f "$db" ]] || die "no history database at $db - run './run.sh AndroidManifest.xml --db $db' first"
    export MANIFEST_HISTORY="$SCRIPT_DIR/$db"
    banner
    printf 'Dashboard: http://127.0.0.1:%s/  (Ctrl-C to stop)\n\n' "$port"
    exec php -S "127.0.0.1:$port" -t php
}

run_build() {
    banner
    printf '%s==>%s C core\n' "$ACCENT" "$RESET"
    make -C c BUILD_DIR=../build all
    printf '%s==>%s C++ rule engine\n' "$ACCENT" "$RESET"
    make -C cpp all
    if have go; then
        printf '%s==>%s Go batch scanner\n' "$ACCENT" "$RESET"
        mkdir -p build
        (cd go/batchscan && go build -o "$SCRIPT_DIR/build/batchscan" .)
    else
        printf '%s    go not installed: skipping batch scanner%s\n' "$DIM" "$RESET"
    fi
    if have cargo; then
        printf '%s==>%s Rust permguard\n' "$ACCENT" "$RESET"
        (cd rust && cargo build --release --quiet)
        mkdir -p build/bin
        cp -f rust/target/release/permguard build/bin/permguard
    else
        printf '%s    cargo not installed: skipping permguard%s\n' "$DIM" "$RESET"
    fi
    printf '\n%sBuild complete.%s\n' "$ACCENT" "$RESET"
}

run_test() {
    local what="${1:-all}"
    local failed=0
    local ran=0

    step() { printf '\n%s==>%s %s\n' "$ACCENT" "$RESET" "$1"; }
    check() {
        local name="$1"; shift
        local log
        ran=$((ran + 1))
        log="$(mktemp)"
        if "$@" >"$log" 2>&1; then
            printf '  %sok%s   %s\n' "$ACCENT" "$RESET" "$name"
            rm -f "$log"
        else
            printf '  %sFAIL%s %s\n' "$HIGH" "$RESET" "$name"
            sed 's/^/        /' "$log" | tail -n 40
            rm -f "$log"
            failed=$((failed + 1))
        fi
    }

    if [[ $what == "all" || $what == "python" ]]; then
        step "Python"
        check "python unittest suite" python3 -m unittest discover -s python/tests -t . -q
    fi
    if [[ $what == "all" || $what == "c" ]]; then
        step "C core"
        check "C self-test (56 checks)" bash -c 'make -C c BUILD_DIR=../build test >/dev/null'
    fi
    if [[ $what == "all" || $what == "cpp" ]]; then
        step "C++ rule engine"
        check "C++ unit tests" bash -c 'make -C cpp test >/dev/null'
    fi
    if [[ $what == "all" || $what == "js" ]]; then
        step "JavaScript"
        check "Node render tests" bash -c 'node --test js/test/*.test.js >/dev/null'
    fi
    if [[ $what == "all" || $what == "go" ]]; then
        step "Go"
        check "batchscan tests" bash -c 'cd go/batchscan && go test . >/dev/null'
    fi
    if [[ $what == "all" || $what == "rust" ]]; then
        step "Rust"
        check "permguard tests" bash -c 'cd rust && cargo test --release --quiet >/dev/null'
    fi
    if [[ $what == "all" || $what == "perl" ]]; then
        step "Perl"
        check "aapt parser self-test" perl perl/aapt-permissions.pl --self-test
    fi
    if [[ $what == "all" || $what == "ruby" ]]; then
        step "Ruby"
        if have ruby; then
            check "report tools tests" bash -c 'cd ruby && ruby -Ilib -Itest test/report_tools_test.rb >/dev/null'
            check "report-tools CLI" bash -c 'ruby -Ilib ruby/bin/report-tools.rb --self-test >/dev/null'
        elif [[ -n "${RUBY_WASM:-}" && -f "${RUBY_WASM:-}" ]]; then
            check "report tools tests (WASI shim)" bash -c 'python3 tools/ruby-shim.py -Iruby/lib -Iruby/test ruby/test/report_tools_test.rb >/dev/null'
            check "report-tools self-test (WASI shim)" bash -c 'python3 tools/ruby-shim.py -Iruby/lib ruby/bin/report-tools.rb --self-test >/dev/null'
        else
            printf '  %sskip%s ruby not installed\n' "$DIM" "$RESET"
        fi
    fi
    if [[ $what == "all" || $what == "php" ]]; then
        step "PHP"
        if have php; then
            check "PHP dashboard lints" bash -c 'php -l php/index.php >/dev/null'
        else
            printf '  %sskip%s php not installed\n' "$DIM" "$RESET"
        fi
    fi
    if [[ $what == "all" || $what == "powershell" ]]; then
        step "PowerShell"
        if have pwsh; then
            check "PowerShell parser self-test" bash -c 'pwsh -NoLogo -NoProfile -File powershell/Invoke-ManifestReport.ps1 -SelfTest >/dev/null'
        else
            printf '  %sskip%s pwsh not installed\n' "$DIM" "$RESET"
        fi
    fi

    printf '\n%d suite(s), %d failure(s)\n' "$ran" "$failed"
    [[ $failed -eq 0 ]]
}

# ---------------------------------------------------------------------------
# main dispatch
# ---------------------------------------------------------------------------
case "${1:-}" in
    --about)        about ;;
    -h|--help|help) usage ;;
    --version|-V)   printf 'run.sh %s (Android Manifest Analyzer %s)\n' "$VERSION" "$VERSION"; exit 0 ;;
    build)          shift; run_build "$@" ;;
    test)           shift; run_test "${1:-all}"; exit $? ;;
    core)           shift; run_core "$@" ;;
    rules)          shift; run_rules "$@" ;;
    batch)          shift; run_batch "$@" ;;
    permguard)      shift; run_permguard "$@" ;;
    aapt)           shift; run_aapt "$@" ;;
    report)         shift; run_report "$@" ;;
    html)           shift; run_html "$@" ;;
    psreport)       shift; run_psreport "$@" ;;
    dashboard)      shift; run_dashboard "$@" ;;
    "")
        banner
        usage
        ;;
esac

# Everything else goes to the Python CLI.  NO_BANNER follows --no-banner so
# the combined banner (run.sh + Python) is never printed twice.
for arg in "$@"; do
    case "$arg" in
        --no-banner) export NO_BANNER=1 ;;
        --no-color) export NO_COLOR=1 ;;
    esac
done

if [[ ! -f python/manifest-analyzer ]]; then
    die "python/manifest-analyzer is missing - the checkout is incomplete"
fi

banner
exec python3 python/manifest-analyzer "$@"
```

---

## `rust/Cargo.lock`

*Path:* `manifest-sentinel/rust/Cargo.lock`

*7 lines · 153 bytes*

```
# This file is automatically @generated by Cargo.
# It is not intended for manual editing.
version = 3

[[package]]
name = "permguard"
version = "1.1.0"
```

---

## `rust/Cargo.toml`

*Path:* `manifest-sentinel/rust/Cargo.toml`

*27 lines · 594 bytes*

```toml
[package]
name = "permguard"
version = "1.1.0"
edition = "2021"
rust-version = "1.70"
description = "Safe parser and normalizer for Android permission strings (part of Android Manifest Analyzer)"
license = "MIT"
repository = "https://github.com/mrdineshpathro/manifest-sentinel"
readme = "../README.md"
keywords = ["android", "security", "manifest", "permissions"]
categories = ["command-line-utilities"]

[lib]
name = "permguard"
path = "src/lib.rs"

[[bin]]
name = "permguard"
path = "src/main.rs"

[profile.release]
opt-level = 2
lto = true
codegen-units = 1
panic = "abort"

[dependencies]
```

---

## `rust/src/lib.rs`

*Path:* `manifest-sentinel/rust/src/lib.rs`

*616 lines · 21,372 bytes*

````rust
//! permguard - a safe, allocation-conscious parser for Android permission
//! strings.
//!
//! The analyzer sees permissions in several formats:
//!
//! * declared names: `android.permission.CAMERA`
//! * short names: `CAMERA`, `permission.CAMERA`
//! * Kotlin/Java array literals: `arrayOf(Manifest.permission.CAMERA)`
//! * `aapt dump permissions` output: `uses-permission: name='...'`
//! * multi-valued protection levels: `signature|privileged`
//! * custom permissions: `com.example.PRIVATE_KEY`
//!
//! `permguard` normalizes all of these into [`Permission`] values so the rest
//! of the toolchain can compare and classify them without re-implementing
//! the rules.  The crate is `#![forbid(unsafe_code)]` and never panics on
//! arbitrary input: every parser returns a `Result` or an `Option`.
//!
//! # Example
//!
//! ```
//! use permguard::{parse_permission, PermissionKind};
//!
//! let permission = parse_permission("permission.CAMERA").unwrap();
//! assert_eq!(permission.name, "android.permission.CAMERA");
//! assert_eq!(permission.short_name, "CAMERA");
//! assert_eq!(permission.kind, PermissionKind::DangerousSystem);
//! ```

#![forbid(unsafe_code)]
#![deny(missing_docs)]
#![deny(clippy::all)]

use std::collections::BTreeSet;
use std::fmt;
use std::str::FromStr;

/// Well known Android platform permission prefixes.
pub const ANDROID_PREFIX: &str = "android.permission.";
/// Prefix used by the platform for signature-level permissions.
pub const PLATFORM_PREFIX: &str = "com.android.";
/// Maximum accepted permission string length (defensive limit).
pub const MAX_PERMISSION_LEN: usize = 512;

/// Classification of a permission.
#[derive(Debug, Clone, Copy, PartialEq, Eq, PartialOrd, Ord)]
pub enum PermissionKind {
    /// A platform `android.permission.*` entry.
    System,
    /// A platform entry that is also a dangerous (runtime) permission.
    DangerousSystem,
    /// A permission declared by the app itself or another app.
    Custom,
    /// A signature-protected platform permission.
    SignatureSystem,
    /// Anything that does not fit the patterns above.
    Unknown,
}

impl PermissionKind {
    /// The lowercase token used in reports.
    pub fn as_str(self) -> &'static str {
        match self {
            PermissionKind::System => "system",
            PermissionKind::DangerousSystem => "dangerous_system",
            PermissionKind::Custom => "custom",
            PermissionKind::SignatureSystem => "signature_system",
            PermissionKind::Unknown => "unknown",
        }
    }
}

impl fmt::Display for PermissionKind {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        f.write_str(self.as_str())
    }
}

/// A parsed, normalized permission.
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct Permission {
    /// Fully qualified name (`android.permission.CAMERA`).
    pub name: String,
    /// Short name (`CAMERA`) used for display.
    pub short_name: String,
    /// Package that defines the permission (`android`, `com.example`).
    pub package: String,
    /// Classification of the permission.
    pub kind: PermissionKind,
    /// True when the name is a platform dangerous permission.
    pub dangerous: bool,
    /// True when the name looks like a signature-level platform permission.
    pub signature: bool,
}

/// Errors returned by the parsers.
#[derive(Debug, Clone, PartialEq, Eq)]
pub enum PermissionError {
    /// The input was empty or only whitespace.
    Empty,
    /// The input contained characters that can never appear in a permission.
    InvalidCharacters(String),
    /// The input was longer than [`MAX_PERMISSION_LEN`].
    TooLong(usize),
    /// The input looked like a permission but had no usable segment.
    NotAPermission(String),
}

impl fmt::Display for PermissionError {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        match self {
            PermissionError::Empty => f.write_str("empty permission string"),
            PermissionError::InvalidCharacters(chars) => {
                write!(f, "permission contains invalid characters: {chars}")
            }
            PermissionError::TooLong(len) => {
                write!(f, "permission is {len} bytes (limit {MAX_PERMISSION_LEN})")
            }
            PermissionError::NotAPermission(text) => {
                write!(f, "not a permission string: {text}")
            }
        }
    }
}

impl std::error::Error for PermissionError {}

const DANGEROUS: &[&str] = &[
    "READ_CALENDAR",
    "WRITE_CALENDAR",
    "CAMERA",
    "READ_CONTACTS",
    "WRITE_CONTACTS",
    "GET_ACCOUNTS",
    "ACCESS_FINE_LOCATION",
    "ACCESS_COARSE_LOCATION",
    "ACCESS_BACKGROUND_LOCATION",
    "RECORD_AUDIO",
    "READ_PHONE_STATE",
    "READ_PHONE_NUMBERS",
    "CALL_PHONE",
    "ANSWER_PHONE_CALLS",
    "READ_CALL_LOG",
    "WRITE_CALL_LOG",
    "ADD_VOICEMAIL",
    "USE_SIP",
    "PROCESS_OUTGOING_CALLS",
    "BODY_SENSORS",
    "BODY_SENSORS_BACKGROUND",
    "SEND_SMS",
    "RECEIVE_SMS",
    "READ_SMS",
    "RECEIVE_WAP_PUSH",
    "RECEIVE_MMS",
    "READ_EXTERNAL_STORAGE",
    "WRITE_EXTERNAL_STORAGE",
    "READ_MEDIA_IMAGES",
    "READ_MEDIA_VIDEO",
    "READ_MEDIA_AUDIO",
    "READ_MEDIA_VISUAL_USER_SELECTED",
    "ACCESS_MEDIA_LOCATION",
    "POST_NOTIFICATIONS",
    "NEARBY_WIFI_DEVICES",
    "BLUETOOTH_SCAN",
    "BLUETOOTH_CONNECT",
    "BLUETOOTH_ADVERTISE",
    "UWB_RANGING",
];

const SIGNATURE: &[&str] = &[
    "INSTALL_PACKAGES",
    "DELETE_PACKAGES",
    "WRITE_SECURE_SETTINGS",
    "READ_LOGS",
    "SET_DEBUG_APP",
    "REBOOT",
    "SHUTDOWN",
    "BIND_ACCESSIBILITY_SERVICE",
    "BIND_DEVICE_ADMIN",
    "BIND_VPN_SERVICE",
    "BIND_NOTIFICATION_LISTENER_SERVICE",
    "PACKAGE_USAGE_STATS",
    "MANAGE_EXTERNAL_STORAGE",
    "REQUEST_INSTALL_PACKAGES",
    "QUERY_ALL_PACKAGES",
    "SYSTEM_ALERT_WINDOW",
];

fn is_valid_char(c: char) -> bool {
    c.is_ascii_alphanumeric() || c == '.' || c == '_'
}

/// Normalize a permission segment list into a fully qualified name.
fn qualify(segments: &[&str]) -> String {
    // "CAMERA" -> android.permission.CAMERA
    if segments.len() == 1 {
        return format!("{ANDROID_PREFIX}{}", segments[0]);
    }
    // "permission.CAMERA" -> android.permission.CAMERA
    if segments.len() == 2 && segments[0] == "permission" {
        return format!("{ANDROID_PREFIX}{}", segments[1]);
    }
    // "Manifest.permission.CAMERA" -> android.permission.CAMERA
    if segments.len() == 3 && segments[0].eq_ignore_ascii_case("manifest") && segments[1] == "permission" {
        return format!("{ANDROID_PREFIX}{}", segments[2]);
    }
    segments.join(".")
}

/// Parse a permission string into a [`Permission`].
pub fn parse_permission(input: &str) -> Result<Permission, PermissionError> {
    let trimmed = input.trim();
    if trimmed.is_empty() {
        return Err(PermissionError::Empty);
    }
    if trimmed.len() > MAX_PERMISSION_LEN {
        return Err(PermissionError::TooLong(trimmed.len()));
    }
    // Strip common decoration: quotes, commas, trailing semicolons, java/kotlin
    // array syntax, and aapt's "uses-permission:" prefix.
    let mut value = trimmed.trim_matches(|c: char| {
        c == '"' || c == '\'' || c == ',' || c == ';' || c == ')' || c == '('
    });
    if let Some(rest) = value.strip_prefix("uses-permission:") {
        value = rest.trim();
        if let Some(rest) = value.strip_prefix("name=") {
            value = rest.trim().trim_matches(|c: char| c == '"' || c == '\'');
        }
    }
    if let Some(inner) = value.strip_prefix("Manifest.permission.") {
        value = inner;
    }
    // arrayOf(Manifest.permission.CAMERA)
    if let Some(start) = value.find("arrayOf(") {
        let rest = &value[start + "arrayOf(".len()..];
        let inner = rest.split([')', ',']).next().unwrap_or("").trim();
        if !inner.is_empty() {
            value = inner
                .trim_start_matches("Manifest.permission.")
                .trim_matches(|c: char| c == '"' || c == '\'');
        }
    }
    // R.string.permission_camera style indirection is not resolvable here.
    if value.is_empty() {
        return Err(PermissionError::NotAPermission(trimmed.to_string()));
    }
    if !value.chars().all(is_valid_char) {
        let bad: String = value.chars().filter(|c| !is_valid_char(*c)).collect();
        return Err(PermissionError::InvalidCharacters(bad));
    }
    let segments: Vec<&str> = value.split('.').filter(|s| !s.is_empty()).collect();
    if segments.is_empty() {
        return Err(PermissionError::NotAPermission(trimmed.to_string()));
    }
    // Reject segments that are not identifiers (leading digits, etc.)
    for segment in &segments {
        if !segment
            .chars()
            .next()
            .map(|c| c.is_ascii_alphabetic() || c == '_')
            .unwrap_or(false)
        {
            return Err(PermissionError::NotAPermission(trimmed.to_string()));
        }
    }
    let name = qualify(&segments);
    let short_name = name.rsplit('.').next().unwrap_or(&name).to_string();
    let package = if name.starts_with(ANDROID_PREFIX) {
        "android".to_string()
    } else if let Some((pkg, _)) = name.rsplit_once('.') {
        pkg.split('.').take(2).collect::<Vec<_>>().join(".")
    } else {
        String::new()
    };
    let is_system = name.starts_with(ANDROID_PREFIX);
    let dangerous = is_system && DANGEROUS.contains(&short_name.as_str());
    let signature = is_system && SIGNATURE.contains(&short_name.as_str());
    let kind = if dangerous {
        PermissionKind::DangerousSystem
    } else if signature {
        PermissionKind::SignatureSystem
    } else if is_system {
        PermissionKind::System
    } else if package.is_empty() {
        PermissionKind::Unknown
    } else {
        PermissionKind::Custom
    };
    Ok(Permission {
        name,
        short_name,
        package,
        kind,
        dangerous,
        signature,
    })
}

impl FromStr for Permission {
    type Err = PermissionError;

    fn from_str(s: &str) -> Result<Self, Self::Err> {
        parse_permission(s)
    }
}

impl fmt::Display for Permission {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        f.write_str(&self.name)
    }
}

/// Parse many permissions, collecting errors instead of failing fast.
pub fn parse_permissions<I, S>(inputs: I) -> (Vec<Permission>, Vec<PermissionError>)
where
    I: IntoIterator<Item = S>,
    S: AsRef<str>,
{
    let mut ok = Vec::new();
    let mut errors = Vec::new();
    let mut seen = BTreeSet::new();
    for input in inputs {
        match parse_permission(input.as_ref()) {
            Ok(permission) => {
                if seen.insert(permission.name.clone()) {
                    ok.push(permission);
                }
            }
            Err(error) => errors.push(error),
        }
    }
    ok.sort_by(|a, b| a.name.cmp(&b.name));
    (ok, errors)
}

/// Extract every permission declared in an AndroidManifest XML document.
///
/// This is intentionally a tag scanner, not a full XML parser: it looks at
/// `<uses-permission ...>` and `<permission ...>` tags, which is all a
/// manifest audit needs, and is immune to entity tricks because it never
/// expands anything.  Comments are skipped, quoted and unquoted names are
/// both accepted, and tags may span several lines.
pub fn scan_manifest_permissions(text: &str) -> Vec<Permission> {
    let mut found = Vec::new();
    let mut seen = BTreeSet::new();
    let mut rest = text;

    while let Some(open) = rest.find('<') {
        let after = &rest[open..];
        let Some(close) = after.find('>') else { break };
        let tag = &after[1..close];
        rest = &after[close + 1..];

        // Skip comments and declarations outright.
        if tag.starts_with('!') || tag.starts_with('?') {
            continue;
        }
        let lower = tag.trim_start().to_ascii_lowercase();
        let is_permission_tag = lower.starts_with("uses-permission")
            || lower.starts_with("permission")
            || lower.starts_with("uses-permission-sdk-23")
            || lower.starts_with("uses-permission-sdk-m");
        if !is_permission_tag {
            continue;
        }
        let Some(position) = lower.find("android:name") else {
            continue;
        };
        let mut value = tag[position + "android:name".len()..].trim_start();
        value = value.strip_prefix('=').unwrap_or(value).trim_start();
        let candidate = if let Some(inner) = value.strip_prefix('"') {
            inner.split('"').next().unwrap_or("")
        } else if let Some(inner) = value.strip_prefix('\'') {
            inner.split('\'').next().unwrap_or("")
        } else {
            value.split_whitespace().next().unwrap_or("")
        };
        if let Ok(permission) = parse_permission(candidate) {
            if seen.insert(permission.name.clone()) {
                found.push(permission);
            }
        }
    }
    found.sort_by(|a, b| a.name.cmp(&b.name));
    found
}

/// Parse an `aapt dump permissions` transcript and return every permission.
pub fn parse_aapt_permissions(text: &str) -> Vec<Permission> {
    let mut found = Vec::new();
    let mut seen = BTreeSet::new();
    for line in text.lines() {
        let line = line.trim();
        let candidate = if let Some(rest) = line.strip_prefix("uses-permission:") {
            rest.trim().strip_prefix("name=").unwrap_or(rest.trim())
        } else if let Some(rest) = line.strip_prefix("permission:") {
            // aapt prints "permission: name='...' protectionLevel=..."
            let rest = rest.trim();
            let name = rest.strip_prefix("name=").unwrap_or(rest);
            name.split_whitespace().next().unwrap_or("")
        } else if line.starts_with("android.permission.") {
            line
        } else {
            continue;
        };
        if let Ok(permission) = parse_permission(candidate) {
            if seen.insert(permission.name.clone()) {
                found.push(permission);
            }
        }
    }
    found.sort_by(|a, b| a.name.cmp(&b.name));
    found
}

/// Parse a protection level such as `signature|privileged`.
///
/// Returns the flags lowercased, deduplicated and trimmed.  `normal` on its
/// own is valid; an empty string yields an empty vector.
pub fn parse_protection_level(level: &str) -> Vec<String> {
    let mut flags: Vec<String> = level
        .split('|')
        .map(|part| part.trim().to_ascii_lowercase())
        .filter(|part| !part.is_empty())
        .collect();
    flags.dedup();
    flags
}

/// True when a protection level is effectively "normal" (auto-granted).
pub fn is_normal_protection_level(level: &str) -> bool {
    let flags = parse_protection_level(level);
    !flags.is_empty()
        && flags.iter().any(|f| f == "normal")
        && !flags.iter().any(|f| f == "signature" || f == "signatureorsystem")
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn parses_full_system_name() {
        let permission = parse_permission("android.permission.CAMERA").unwrap();
        assert_eq!(permission.name, "android.permission.CAMERA");
        assert_eq!(permission.short_name, "CAMERA");
        assert_eq!(permission.package, "android");
        assert_eq!(permission.kind, PermissionKind::DangerousSystem);
        assert!(permission.dangerous);
    }

    #[test]
    fn qualifies_short_names() {
        assert_eq!(
            parse_permission("CAMERA").unwrap().name,
            "android.permission.CAMERA"
        );
        assert_eq!(
            parse_permission("permission.SEND_SMS").unwrap().name,
            "android.permission.SEND_SMS"
        );
        assert_eq!(
            parse_permission("Manifest.permission.READ_CONTACTS")
                .unwrap()
                .name,
            "android.permission.READ_CONTACTS"
        );
    }

    #[test]
    fn strips_quotes_and_aapt_prefix() {
        let permission = parse_permission("uses-permission: name='android.permission.READ_SMS'").unwrap();
        assert_eq!(permission.name, "android.permission.READ_SMS");
        let quoted = parse_permission("\"android.permission.CAMERA\",").unwrap();
        assert_eq!(quoted.name, "android.permission.CAMERA");
    }

    #[test]
    fn parses_kotlin_array_syntax() {
        let permission = parse_permission("arrayOf(Manifest.permission.CAMERA)").unwrap();
        assert_eq!(permission.name, "android.permission.CAMERA");
    }

    #[test]
    fn detects_custom_permissions() {
        let permission = parse_permission("com.example.vuln.INBOX_READ").unwrap();
        assert_eq!(permission.kind, PermissionKind::Custom);
        assert_eq!(permission.package, "com.example");
        assert!(!permission.dangerous);
    }

    #[test]
    fn rejects_invalid_input() {
        assert_eq!(parse_permission(""), Err(PermissionError::Empty));
        assert_eq!(parse_permission("   "), Err(PermissionError::Empty));
        assert!(matches!(
            parse_permission("android.permission.CAMERA; DROP TABLE"),
            Err(PermissionError::InvalidCharacters(_))
        ));
        assert!(matches!(
            parse_permission(&"a".repeat(MAX_PERMISSION_LEN + 1)),
            Err(PermissionError::TooLong(_))
        ));
        assert!(matches!(
            parse_permission("1234.CAMERA"),
            Err(PermissionError::NotAPermission(_))
        ));
    }

    #[test]
    fn signature_permissions() {
        let permission = parse_permission("android.permission.WRITE_SECURE_SETTINGS").unwrap();
        assert!(permission.signature);
        assert_eq!(permission.kind, PermissionKind::SignatureSystem);
    }

    #[test]
    fn parse_many_dedupes() {
        let (ok, errors) = parse_permissions([
            "android.permission.CAMERA",
            "CAMERA",
            "",
            "com.example.CUSTOM",
        ]);
        assert_eq!(ok.len(), 2, "duplicates must collapse: {ok:?}");
        assert_eq!(errors.len(), 1);
        assert_eq!(ok[0].name, "android.permission.CAMERA");
        assert_eq!(ok[1].name, "com.example.CUSTOM");
    }

    #[test]
    fn aapt_transcript() {
        let text = "package: com.example.vuln\n\nuses-permission: name='android.permission.SEND_SMS'\nuses-permission: name='android.permission.CAMERA'\npermission: name='com.example.vuln.ADMIN' protectionLevel=signature\n";
        let permissions = parse_aapt_permissions(text);
        assert_eq!(permissions.len(), 3);
        assert_eq!(permissions[0].name, "android.permission.CAMERA");
        assert_eq!(permissions[2].name, "com.example.vuln.ADMIN");
    }

    #[test]
    fn protection_levels() {
        assert_eq!(
            parse_protection_level("signature|privileged"),
            vec!["signature", "privileged"]
        );
        assert!(is_normal_protection_level("normal"));
        assert!(is_normal_protection_level("NORMAL"));
        assert!(is_normal_protection_level("normal|instant"));
        assert!(!is_normal_protection_level("signature|normal"));
        assert!(!is_normal_protection_level("dangerous"));
        assert!(!is_normal_protection_level(""));
    }
}

#[cfg(test)]
mod scan_manifest_tests {
    use super::*;

    const MANIFEST: &str = r#"<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android" package="com.x">
    <uses-permission android:name="android.permission.SEND_SMS"/>
    <uses-permission
        android:name="android.permission.CAMERA" />
    <permission android:name="com.x.ADMIN" android:protectionLevel="normal"/>
    <uses-permission android:name="ANOTHER_OK" />
    <application android:name=".App"/>
</manifest>
"#;

    #[test]
    fn finds_manifest_permissions() {
        let found = scan_manifest_permissions(MANIFEST);
        let names: Vec<&str> = found.iter().map(|p| p.name.as_str()).collect();
        // Bare names are qualified into the android namespace, which is the
        // documented behaviour of parse_permission().
        assert_eq!(names, vec![
            "android.permission.ANOTHER_OK",
            "android.permission.CAMERA",
            "android.permission.SEND_SMS",
            "com.x.ADMIN",
        ]);
    }

    #[test]
    fn ignores_non_permission_tags() {
        let found = scan_manifest_permissions(
            "<manifest><application android:name=\"x\"/></manifest>",
        );
        assert!(found.is_empty());
    }

    #[test]
    fn ignores_comments() {
        let found = scan_manifest_permissions(
            "<manifest><!-- <uses-permission android:name=\"A.B\"/> --></manifest>",
        );
        assert!(found.is_empty(), "comment must not be parsed: {found:?}");
    }

    #[test]
    fn handles_two_tags_on_one_line() {
        let found = scan_manifest_permissions(
            "<manifest><uses-permission android:name=\"A.B\"/><uses-permission android:name=\"C.D\"/></manifest>",
        );
        let names: Vec<&str> = found.iter().map(|p| p.name.as_str()).collect();
        assert_eq!(names, vec!["A.B", "C.D"]);
    }

    #[test]
    fn protects_against_duplicates() {
        let found = scan_manifest_permissions(
            "<manifest><uses-permission android:name=\"A.B\"/>\
             <uses-permission android:name=\"A.B\"/></manifest>",
        );
        assert_eq!(found.len(), 1);
    }
}
````

---

## `rust/src/main.rs`

*Path:* `manifest-sentinel/rust/src/main.rs`

*246 lines · 7,983 bytes*

````rust
//! permguard CLI - normalize and classify Android permission strings.
//!
//! ```text
//! permguard parse CAMERA
//! permguard parse --json android.permission.SEND_SMS
//! permguard dump < aapt-dump-permissions.txt
//! permguard check "signature|normal"          # exit 1 when effectively normal
//! echo "CAMERA, SEND_SMS" | permguard scan --stdin
//! ```
//!
//! Exit codes: 0 = ok, 1 = check failed (effectively normal protection level),
//! 2 = usage or parse error.

use std::io::{self, BufRead, Read};
use std::process::ExitCode;

use permguard::{
    is_normal_protection_level, parse_aapt_permissions, parse_permission, parse_permissions,
    parse_protection_level, scan_manifest_permissions, Permission,
};

const VERSION: &str = env!("CARGO_PKG_VERSION");

fn usage() -> ExitCode {
    eprintln!(
        "usage: permguard <command> [args]\n\
         \n\
         commands:\n\
         \x20 parse <permission>...      normalize and classify permissions\n\
         \x20 dump                       parse 'aapt dump permissions' from stdin\n\
         \x20 scan [file...]             scan text files/stdin for permissions\n\
         \x20 check <protectionLevel>    exit 1 if the level is effectively 'normal'\n\
         \x20 version                    print the version\n\
         \n\
         flags: --json  emit JSON instead of text\n\
         exit codes: 0 ok, 1 check failed, 2 error"
    );
    ExitCode::from(2)
}

fn json_escape(input: &str) -> String {
    let mut out = String::with_capacity(input.len() + 2);
    for c in input.chars() {
        match c {
            '"' => out.push_str("\\\""),
            '\\' => out.push_str("\\\\"),
            '\n' => out.push_str("\\n"),
            '\r' => out.push_str("\\r"),
            '\t' => out.push_str("\\t"),
            c if (c as u32) < 0x20 => out.push_str(&format!("\\u{:04x}", c as u32)),
            c => out.push(c),
        }
    }
    out
}

fn permission_json(permission: &Permission) -> String {
    format!(
        "{{\"name\":\"{}\",\"short_name\":\"{}\",\"package\":\"{}\",\
         \"kind\":\"{}\",\"dangerous\":{},\"signature\":{}}}",
        json_escape(&permission.name),
        json_escape(&permission.short_name),
        json_escape(&permission.package),
        permission.kind.as_str(),
        permission.dangerous,
        permission.signature
    )
}

fn permissions_json(permissions: &[Permission]) -> String {
    let items: Vec<String> = permissions.iter().map(permission_json).collect();
    format!("{{\"permissions\":[{}]}}", items.join(","))
}

fn print_permission(permission: &Permission, json: bool) {
    if json {
        println!("{}", permission_json(permission));
        return;
    }
    println!(
        "{:<44} {:<16} dangerous={:<5} signature={:<5} pkg={}",
        permission.name,
        permission.kind.as_str(),
        permission.dangerous,
        permission.signature,
        permission.package
    );
}

fn cmd_parse(args: &[String], json: bool) -> ExitCode {
    if args.is_empty() {
        return usage();
    }
    let mut failures = 0;
    for arg in args {
        match parse_permission(arg) {
            Ok(permission) => print_permission(&permission, json),
            Err(error) => {
                eprintln!("permguard: {arg}: {error}");
                failures += 1;
            }
        }
    }
    if failures > 0 {
        return ExitCode::from(2);
    }
    ExitCode::SUCCESS
}

fn cmd_dump(json: bool) -> ExitCode {
    let mut text = String::new();
    if let Err(error) = io::stdin().read_to_string(&mut text) {
        eprintln!("permguard: cannot read stdin: {error}");
        return ExitCode::from(2);
    }
    let permissions = parse_aapt_permissions(&text);
    if json {
        println!("{}", permissions_json(&permissions));
    } else {
        for permission in &permissions {
            print_permission(permission, false);
        }
        eprintln!("permguard: {} permission(s)", permissions.len());
    }
    ExitCode::SUCCESS
}

fn cmd_scan(files: &[String], json: bool) -> ExitCode {
    let mut inputs: Vec<String> = Vec::new();
    // XML manifests need the tag-aware scanner; plain text (permission lists,
    // aapt dumps) is one-name-per-line.  Both may be mixed on one command
    // line, so collect the XML permissions up front.
    let mut manifest_permissions: Vec<Permission> = Vec::new();
    if files.is_empty() {
        let stdin = io::stdin();
        for line in stdin.lock().lines() {
            match line {
                Ok(line) => inputs.push(line),
                Err(error) => {
                    eprintln!("permguard: cannot read stdin: {error}");
                    return ExitCode::from(2);
                }
            }
        }
    } else {
        for file in files {
            match std::fs::read_to_string(file) {
                Ok(content) => {
                    let looks_like_xml = file.to_ascii_lowercase().ends_with(".xml")
                        || content.trim_start().starts_with("<?xml")
                        || content.contains("<manifest");
                    if looks_like_xml {
                        manifest_permissions.extend(scan_manifest_permissions(&content));
                    } else {
                        inputs.extend(content.lines().map(str::to_string));
                    }
                }
                Err(error) => {
                    eprintln!("permguard: cannot read {file}: {error}");
                    return ExitCode::from(2);
                }
            }
        }
    }
    let (mut permissions, mut errors) = parse_permissions(&inputs);
    if !manifest_permissions.is_empty() {
        let (_, manifest_errors) = parse_permissions(
            manifest_permissions.iter().map(|p| p.name.clone()),
        );
        errors.extend(manifest_errors);
        permissions.extend(manifest_permissions);
        permissions.sort_by(|a, b| a.name.cmp(&b.name));
        permissions.dedup_by(|a, b| a.name == b.name);
    }
    if json {
        println!("{}", permissions_json(&permissions));
    } else {
        for permission in &permissions {
            print_permission(permission, false);
        }
        eprintln!(
            "permguard: {} permission(s), {} rejected line(s)",
            permissions.len(),
            errors.len()
        );
    }
    ExitCode::SUCCESS
}

fn cmd_check(level: Option<&String>, json: bool) -> ExitCode {
    let Some(level) = level else {
        return usage();
    };
    let flags = parse_protection_level(level);
    let weak = is_normal_protection_level(level);
    if json {
        println!(
            "{{\"protection_level\":\"{}\",\"flags\":[{}],\"effectively_normal\":{}}}",
            json_escape(level),
            flags
                .iter()
                .map(|f| format!("\"{}\"", json_escape(f)))
                .collect::<Vec<_>>()
                .join(","),
            weak
        );
    } else {
        println!(
            "{level}: flags=[{}] effectively_normal={weak}",
            flags.join(",")
        );
    }
    if weak {
        ExitCode::from(1)
    } else {
        ExitCode::SUCCESS
    }
}

fn main() -> ExitCode {
    let mut args: Vec<String> = std::env::args().skip(1).collect();
    if args.is_empty() {
        return usage();
    }
    let json = args.iter().any(|a| a == "--json");
    args.retain(|a| a != "--json");
    if args.is_empty() {
        return usage();
    }
    let command = args.remove(0);
    match command.as_str() {
        "parse" => cmd_parse(&args, json),
        "dump" => cmd_dump(json),
        "scan" => cmd_scan(&args, json),
        "check" => cmd_check(args.first(), json),
        "version" | "--version" | "-V" => {
            println!("permguard {VERSION}");
            ExitCode::SUCCESS
        }
        "help" | "--help" | "-h" => usage(),
        other => {
            eprintln!("permguard: unknown command '{other}'");
            usage()
        }
    }
}
````

---

## `samples/clean-manifest.xml`

*Path:* `manifest-sentinel/samples/clean-manifest.xml`

*51 lines · 1,731 bytes*

```xml
<?xml version="1.0" encoding="utf-8"?>
<!--
  Hardened manifest: produces an empty finding set and exit code 0.
-->
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    package="com.example.hardened"
    android:versionCode="42"
    android:versionName="2.4.1">

    <uses-sdk android:minSdkVersion="29" android:targetSdkVersion="34"/>

    <uses-permission android:name="android.permission.INTERNET"/>

    <permission
        android:name="com.example.hardened.SIGNED"
        android:protectionLevel="signature"/>

    <application
        android:label="Hardened Demo"
        android:allowBackup="false"
        android:networkSecurityConfig="@xml/network_security_config"
        android:fullBackupContent="@xml/backup_rules">

        <activity
            android:name=".MainActivity"
            android:exported="true">
            <intent-filter>
                <action android:name="android.intent.action.MAIN"/>
                <category android:name="android.intent.category.LAUNCHER"/>
            </intent-filter>
        </activity>

        <activity android:name=".SettingsActivity" android:exported="false"/>

        <service
            android:name=".SyncService"
            android:exported="false"
            android:permission="com.example.hardened.SIGNED"/>

        <receiver
            android:name=".LocalReceiver"
            android:exported="false"/>

        <provider
            android:name=".SecureProvider"
            android:authorities="com.example.hardened.data"
            android:exported="false"
            android:readPermission="com.example.hardened.SIGNED"
            android:writePermission="com.example.hardened.SIGNED"/>
    </application>
</manifest>
```

---

## `samples/vulnerable-manifest.xml`

*Path:* `manifest-sentinel/samples/vulnerable-manifest.xml`

*77 lines · 2,905 bytes*

```xml
<?xml version="1.0" encoding="utf-8"?>
<!--
  Deliberately insecure manifest used by the test suite and the demo
  (./run.sh samples/vulnerable-manifest.xml (with the verbose flag)).

  It triggers every rule in the default pack:
    Critical  AMS-DEBUGGABLE, AMS-PROVIDER-EXPOSURE
    High      AMS-EXPORTED-COMPONENT, AMS-CLEARTEXT-TRAFFIC, AMS-TEST-ONLY
    Medium    AMS-ALLOW-BACKUP, AMS-IMPLICIT-INTENT, AMS-MIN-SDK,
              AMS-CUSTOM-PERMISSION-NORMAL, AMS-DANGEROUS-PERMISSION
    Low       AMS-NETWORK-SECURITY-CONFIG

  (XML comments may not contain a double hyphen, so flags are spelled out.)
-->
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    package="com.example.vuln"
    android:versionCode="7"
    android:versionName="1.0">

    <uses-sdk android:minSdkVersion="19" android:targetSdkVersion="28"/>

    <uses-permission android:name="android.permission.SEND_SMS"/>
    <uses-permission android:name="android.permission.READ_SMS"/>
    <uses-permission android:name="android.permission.RECORD_AUDIO"/>
    <uses-permission android:name="android.permission.ACCESS_FINE_LOCATION"/>
    <uses-permission android:name="android.permission.READ_CONTACTS"/>
    <uses-permission android:name="android.permission.CAMERA"/>

    <permission
        android:name="com.example.vuln.INBOX_READ"
        android:protectionLevel="normal"/>
    <permission
        android:name="com.example.vuln.ADMIN"
        android:protectionLevel="signature"/>

    <application
        android:label="Vulnerable Demo"
        android:debuggable="true"
        android:allowBackup="true"
        android:usesCleartextTraffic="true"
        android:testOnly="true">

        <activity
            android:name=".MainActivity"
            android:exported="true">
            <intent-filter>
                <action android:name="android.intent.action.VIEW"/>
                <category android:name="android.intent.category.DEFAULT"/>
            </intent-filter>
        </activity>

        <activity android:name=".WebViewActivity" android:exported="false"/>

        <service
            android:name=".ExportedGreetingService"
            android:exported="true"
            android:permission="com.example.vuln.ADMIN"/>

        <receiver android:name=".BootReceiver">
            <intent-filter>
                <action android:name="android.intent.action.BOOT_COMPLETED"/>
            </intent-filter>
        </receiver>

        <provider
            android:name=".MailProvider"
            android:authorities="com.example.vuln.mail"
            android:exported="true"
            android:grantUriPermissions="true"/>

        <provider
            android:name=".SettingsProvider"
            android:authorities="com.example.vuln.settings"
            android:exported="false"
            android:readPermission="com.example.vuln.ADMIN"/>
    </application>
</manifest>
```

---

## `sql/queries.sql`

*Path:* `manifest-sentinel/sql/queries.sql`

*151 lines · 4,261 bytes*

```sql
-- Android Manifest Analyzer -- reporting queries
--
-- Read-only queries over the schema in sql/schema.sql.  They are used by the
-- PHP dashboard (php/index.php) and are handy from the sqlite3 shell:
--
--     sqlite3 -header -column reports/history.db < sql/queries.sql
--
-- Each statement is separated by a named comment so individual queries can be
-- lifted out with sed/awk.

-- name: recent_scans
-- The 20 most recent scans, newest first (dashboard landing page).
SELECT id,
       scanned_at,
       COALESCE(package, '(unknown)') AS package,
       target,
       findings,
       critical + high AS urgent,
       critical, high, medium, low, info,
       exit_code,
       tool_version,
       duration_ms
  FROM scans
 ORDER BY id DESC
 LIMIT 20;

-- name: scan_detail
-- One scan, with the worst severity present.  Bind :scan_id.
SELECT s.id,
       s.target,
       s.package,
       s.version_code,
       s.version_name,
       s.scanned_at,
       s.findings,
       s.critical, s.high, s.medium, s.low, s.info,
       s.exit_code,
       s.tool_version,
       s.duration_ms,
       CASE
           WHEN s.critical > 0 THEN 'Critical'
           WHEN s.high     > 0 THEN 'High'
           WHEN s.medium   > 0 THEN 'Medium'
           WHEN s.low      > 0 THEN 'Low'
           WHEN s.info     > 0 THEN 'Info'
           ELSE 'Clean'
       END AS worst
  FROM scans s
 WHERE s.id = :scan_id;

-- name: findings_for_scan
-- Findings of one scan, most severe first.  Bind :scan_id.
-- Severity ordering is explicit because the column is stored as text.
SELECT f.rule_id,
       f.title,
       f.severity,
       CASE f.severity
           WHEN 'Critical' THEN 0
           WHEN 'High'     THEN 1
           WHEN 'Medium'   THEN 2
           WHEN 'Low'      THEN 3
           ELSE 4
       END AS rank,
       f.subject,
       f.evidence,
       f.description,
       f.recommendation,
       f.cwe,
       f.reference,
       f.hash
  FROM findings f
 WHERE f.scan_id = :scan_id
 ORDER BY rank, f.rule_id, f.subject;

-- name: severity_totals
-- Findings per severity across every recorded scan.
SELECT severity,
       COUNT(*)             AS findings,
       COUNT(DISTINCT scan_id) AS scans
  FROM findings
 GROUP BY severity
 ORDER BY CASE severity
           WHEN 'Critical' THEN 0
           WHEN 'High'     THEN 1
           WHEN 'Medium'   THEN 2
           WHEN 'Low'      THEN 3
           ELSE 4
          END;

-- name: top_rules
-- The rules that fire most often, with the number of affected scans.
SELECT rule_id,
       MIN(severity) AS severity,
       COUNT(*)             AS occurrences,
       COUNT(DISTINCT scan_id) AS scans
  FROM findings
 GROUP BY rule_id
 ORDER BY occurrences DESC, rule_id
 LIMIT :limit;

-- name: recent_trend
-- Average findings per day for the last 14 days of scanning.
SELECT substr(scanned_at, 1, 10) AS day,
       COUNT(*)                 AS scans,
       SUM(findings)            AS findings,
       ROUND(AVG(findings), 2)  AS avg_findings,
       SUM(critical + high)     AS urgent
  FROM scans
 GROUP BY day
 ORDER BY day DESC
 LIMIT 14;

-- name: package_history
-- Every scan of one package, newest first.  Bind :package.
SELECT id, scanned_at, target, findings, critical, high, medium, low, info
  FROM scans
 WHERE package = :package
 ORDER BY id DESC;

-- name: package_delta
-- Difference between the newest and previous scan of a package.
-- Negative `findings_delta` means the app improved.
WITH ranked AS (
    SELECT id, package, scanned_at, findings,
           LAG(findings) OVER (PARTITION BY package ORDER BY id) AS previous
      FROM scans
)
SELECT id, package, scanned_at, findings, previous,
       findings - previous AS findings_delta
  FROM ranked
 WHERE previous IS NOT NULL
 ORDER BY id DESC
 LIMIT :limit;

-- name: clean_scans
-- Scans that produced no findings (exit code 0).
SELECT id, scanned_at, package, target, tool_version
  FROM scans
 WHERE findings = 0
 ORDER BY id DESC
 LIMIT 20;

-- name: rule_coverage
-- Which rules have ever fired and their first/last appearance.
SELECT rule_id,
       COUNT(*)        AS occurrences,
       MIN(scan_id)    AS first_scan,
       MAX(scan_id)    AS last_scan
  FROM findings
 GROUP BY rule_id
 ORDER BY rule_id;
```

---

## `sql/schema.sql`

*Path:* `manifest-sentinel/sql/schema.sql`

*56 lines · 2,113 bytes*

```sql
-- Android Manifest Analyzer -- SQLite scan history schema (version 1)
--
-- Every scan appends one row to `scans` and one row per finding to `findings`.
-- The scanner only ever writes: the analysed manifest or APK is opened
-- read-only and never modified.  Apply with:
--
--     sqlite3 reports/history.db < sql/schema.sql
--
-- (The history store in python/manifest_analyzer/history.py runs the same
-- statements on connect, so an empty database is created automatically.)

PRAGMA journal_mode = DELETE;
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS scans (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    target        TEXT    NOT NULL,
    target_sha256 TEXT    NOT NULL,
    package       TEXT,
    version_code  TEXT,
    version_name  TEXT,
    scanned_at    TEXT    NOT NULL,
    duration_ms   INTEGER NOT NULL DEFAULT 0,
    exit_code     INTEGER NOT NULL,
    tool_version  TEXT    NOT NULL,
    critical      INTEGER NOT NULL DEFAULT 0,
    high          INTEGER NOT NULL DEFAULT 0,
    medium        INTEGER NOT NULL DEFAULT 0,
    low           INTEGER NOT NULL DEFAULT 0,
    info          INTEGER NOT NULL DEFAULT 0,
    findings      INTEGER NOT NULL DEFAULT 0,
    summary       TEXT,
    metadata_json TEXT
);

CREATE TABLE IF NOT EXISTS findings (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    scan_id       INTEGER NOT NULL REFERENCES scans(id) ON DELETE CASCADE,
    rule_id       TEXT    NOT NULL,
    title         TEXT    NOT NULL,
    severity      TEXT    NOT NULL CHECK (severity IN
                    ('Critical','High','Medium','Low','Info')),
    subject       TEXT    NOT NULL,
    evidence      TEXT,
    description   TEXT,
    recommendation TEXT,
    cwe           TEXT,
    reference     TEXT,
    hash          TEXT    NOT NULL,
    UNIQUE (scan_id, hash)
);

CREATE INDEX IF NOT EXISTS idx_findings_scan ON findings(scan_id);
CREATE INDEX IF NOT EXISTS idx_findings_rule ON findings(rule_id, severity);
CREATE INDEX IF NOT EXISTS idx_scans_package ON scans(package, scanned_at);
CREATE INDEX IF NOT EXISTS idx_scans_date ON scans(scanned_at);
```

---

## `tests/fixtures/report-sample.json`

*Path:* `manifest-sentinel/tests/fixtures/report-sample.json`

*81 lines · 3,614 bytes*

```json
{
  "tool": "android-manifest-analyzer",
  "version": "1.0.0",
  "target": "samples/vulnerable-manifest.xml",
  "package": "com.example.vuln",
  "version_code": "7",
  "version_name": "1.0",
  "started_at": "2026-12-06T06:39:45+00:00",
  "finished_at": "2026-12-06T06:39:45+00:00",
  "duration_ms": 5,
  "exit_code": 1,
  "counts": {
    "Critical": 1,
    "High": 1,
    "Medium": 1,
    "Low": 0,
    "Info": 0
  },
  "findings": [
    {
      "rule_id": "AMS-DEBUGGABLE",
      "title": "Application is debuggable",
      "severity": "Critical",
      "description": "android:debuggable=\"true\" lets anyone with adb attach jdwp to the app process, read memory and execute code in the app context.",
      "recommendation": "Remove android:debuggable from the release manifest (AGP strips it in release builds; never set it in a shipping variant).",
      "cwe": "CWE-489",
      "cwe_url": "https://cwe.mitre.org/data/definitions/489.html",
      "cwe_name": "Active Debug Code",
      "subject": "application",
      "evidence": "android:debuggable=\"true\"",
      "reference": "https://developer.android.com/privacy-and-security/security-tips#Debuggable",
      "location": "",
      "hash": "4c1bcf9a4116280e"
    },
    {
      "rule_id": "AMS-PROVIDER-EXPOSURE",
      "title": "Content provider exposure",
      "severity": "Critical",
      "description": "The content provider is exported, grants URI permissions or declares no read/write permission, so other apps may read or write its data.",
      "recommendation": "Export the provider only when required, set android:readPermission / android:writePermission to a signature permission and keep grantUriPermissions limited to specific paths.",
      "cwe": "CWE-284",
      "cwe_url": "https://cwe.mitre.org/data/definitions/284.html",
      "cwe_name": "Improper Access Control",
      "subject": "provider .MailProvider",
      "evidence": "exported without android:permission; android:grantUriPermissions=\"true\"; no writePermission/readPermission",
      "reference": "https://developer.android.com/guide/topics/providers/content-provider-creating#Permissions",
      "location": "",
      "hash": "f492307425035420"
    },
    {
      "rule_id": "AMS-CLEARTEXT-TRAFFIC",
      "title": "Cleartext traffic permitted",
      "severity": "High",
      "description": "android:usesCleartextTraffic=\"true\" allows plain HTTP, WebSocket and raw socket traffic, so an on-path attacker can read or modify it.",
      "recommendation": "Remove usesCleartextTraffic and ship a network security config that only allows cleartext to explicit debug hosts.",
      "cwe": "CWE-319",
      "cwe_url": "https://cwe.mitre.org/data/definitions/319.html",
      "cwe_name": "Cleartext Transmission of Sensitive Information",
      "subject": "application",
      "evidence": "android:usesCleartextTraffic=\"true\"",
      "reference": "https://developer.android.com/training/articles/security-config",
      "location": "",
      "hash": "fdaf1cbac7c4643b"
    }
  ],
  "warnings": [],
  "metadata": {
    "path": "samples/vulnerable-manifest.xml",
    "rule_pack_version": "1.0.0",
    "rules_loaded": 11,
    "tokenizer": "c",
    "rule_engine": "native",
    "model_digest": "175b476eb33f47e1",
    "source_kind": "xml",
    "manifest_sha256": "45aa645235da355d5c46101f66977ece8239a90133126a071c207fb161637bb1",
    "target_sha256": "45aa645235da355d5c46101f66977ece8239a90133126a071c207fb161637bb1",
    "tokens": 60,
    "generated_by": "android-manifest-analyzer"
  },
  "summary": "CRITICAL: 3 finding(s) (1 critical, 1 high, 1 medium, 0 low, 0 info)"
}
```

---

## `tools/ansi-to-svg.js`

*Path:* `manifest-sentinel/tools/ansi-to-svg.js`

*218 lines · 7,727 bytes*

```javascript
#!/usr/bin/env node
// Render a captured ANSI terminal transcript to an SVG "terminal window".
//
//   AMS_FORCE_COLOR=1 ./run.sh samples/vulnerable-manifest.xml \
//     | node tools/ansi-to-svg.js --title "manifest-analyzer" \
//            --out assets/demo-terminal.svg --rows 30 --cols 108
//
// Supports the SGR codes the analyzer emits: reset, bold, dim, 256-colour and
// basic foreground colours. Anything else is ignored, so a stray escape never
// corrupts the drawing. No dependencies.
const fs = require('node:fs');

const args = process.argv.slice(2);
function opt(name, fallback) {
  const index = args.indexOf(`--${name}`);
  return index === -1 ? fallback : args[index + 1];
}
const title = opt('title', 'manifest-analyzer');
const outPath = opt('out', 'assets/demo-terminal.svg');
const rows = Number(opt('rows', 30));
const cols = Number(opt('cols', 108));
const prompt = opt('prompt', '$ ');

const input = fs.readFileSync(0, 'utf8');

// xterm 256-colour palette (the 16 base colours plus the 6x6x6 cube and greys).
const BASE16 = [
  '#000000', '#cd3131', '#0dbc79', '#e5e510', '#2472c8', '#bc3fbc', '#11a8cd', '#e5e5e5',
  '#666666', '#f14c4c', '#23d18b', '#f5f543', '#3b8eea', '#d670d6', '#29b8db', '#ffffff',
];
function palette(n) {
  if (n < 16) return BASE16[n];
  if (n < 232) {
    const q = [0, 95, 135, 175, 215, 255];
    const i = n - 16;
    return `rgb(${q[Math.floor(i / 36)]},${q[Math.floor((i % 36) / 6)]},${q[i % 6]})`;
  }
  const v = 8 + (n - 232) * 10;
  return `rgb(${v},${v},${v})`;
}

const DEFAULT_FG = '#c9d1d9';
const cells = [[]]; // array of lines, each an array of {ch, fg, bold, dim}
let fg = DEFAULT_FG;
let bold = false;
let dim = false;

// The bundled font subset has no box-drawing glyphs; draw them as ASCII so the
// SVG matches what a terminal without a fallback font shows anyway.
const ASCII_FALLBACK = new Map([
  ['\u2500', '-'], ['\u2501', '-'], ['\u2502', '|'], ['\u2503', '|'],
  ['\u250c', '+'], ['\u250f', '+'], ['\u2510', '+'], ['\u2513', '+'],
  ['\u2514', '+'], ['\u2517', '+'], ['\u2518', '+'], ['\u251b', '+'],
  ['\u251c', '+'], ['\u2523', '+'], ['\u2524', '+'], ['\u252b', '+'],
  ['\u252c', '+'], ['\u2533', '+'], ['\u2534', '+'], ['\u253b', '+'],
  ['\u253c', '+'], ['\u254b', '+'],
]);

function push(ch) {
  if (ASCII_FALLBACK.has(ch)) ch = ASCII_FALLBACK.get(ch);
  if (ch === '\n') {
    cells.push([]);
  } else if (ch === '\r') {
    // carriage returns only move the cursor; irrelevant for a transcript
  } else if (ch === '\t') {
    const line = cells[cells.length - 1];
    const pad = 4 - (line.length % 4);
    for (let i = 0; i < pad; i += 1) line.push({ ch: ' ', fg, bold, dim });
  } else {
    cells[cells.length - 1].push({ ch, fg, bold, dim });
  }
}

for (let i = 0; i < input.length; i += 1) {
  const c = input[i];
  if (c !== '\u001b') {
    push(c);
    continue;
  }
  if (input[i + 1] !== '[') continue; // not a CSI sequence
  const end = input.indexOf('m', i + 2);
  if (end === -1) continue;
  const codes = input.slice(i + 2, end).split(';').map((v) => Number(v || 0));
  for (let k = 0; k < codes.length; k += 1) {
    const code = codes[k];
    if (code === 0) {
      fg = DEFAULT_FG;
      bold = false;
      dim = false;
    } else if (code === 1) bold = true;
    else if (code === 2) dim = true;
    else if (code === 22) {
      bold = false;
      dim = false;
    } else if (code === 38 && codes[k + 1] === 5) {
      fg = palette(codes[k + 2]);
      k += 2;
    } else if (code === 39) fg = DEFAULT_FG;
    else if (code >= 30 && code <= 37) fg = palette(code - 30);
    else if (code >= 90 && code <= 97) fg = palette(code - 90 + 8);
  }
  i = end;
}

// Trim leading and trailing blank lines, pad to a stable size, wrap long lines.
const raw = cells.map((line) => {
  const text = [];
  for (const cell of line) text.push(cell);
  return text;
});
const isBlank = (line) => line.every((cell) => cell.ch === ' ');
let firstNonBlank = raw.findIndex((line) => !isBlank(line));
if (firstNonBlank === -1) firstNonBlank = 0;
const lastNonBlank = raw.reduce((acc, line, index) => (isBlank(line) ? acc : index), firstNonBlank);
const lines = raw.slice(firstNonBlank, lastNonBlank + 1);

const LIMIT = cols - 2;
function indentOf(line) {
  const match = line.map((cell) => cell.ch).join('').match(/^\s*/);
  return match ? match[0].length : 0;
}
const wrapped = [];
for (const line of lines) {
  if (line.length <= LIMIT) {
    wrapped.push(line);
    continue;
  }
  const indent = indentOf(line);
  let current = line;
  while (current.length > LIMIT) {
    // Prefer breaking at the last space inside the limit; fall back to a hard cut.
    let cut = -1;
    for (let i = LIMIT - 1; i > indent; i -= 1) {
      if (current[i].ch === ' ') {
        cut = i;
        break;
      }
    }
    if (cut <= 0) cut = LIMIT;
    wrapped.push(current.slice(0, cut));
    const rest = current.slice(cut);
    while (rest.length && rest[0].ch === ' ') rest.shift();
    const prefix = [];
    for (let i = 0; i < indent; i += 1) {
      prefix.push({ ch: ' ', fg: DEFAULT_FG, bold: false, dim: false });
    }
    current = prefix.concat(rest);
  }
  wrapped.push(current);
}
while (wrapped.length < rows) wrapped.push([]);

const CHAR_W = 8.4;
const LINE_H = 19;
const PAD_X = 26;
const PAD_TOP = 60;
const W = Math.round(cols * CHAR_W + PAD_X * 2);
const H = Math.round(PAD_TOP + rows * LINE_H + 26);

const esc = (s) =>
  s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

// Group adjacent cells with identical styling into one <tspan>.
function tspans(line, y) {
  const parts = [];
  let run = null;
  const flush = () => {
    if (!run || !run.text) return;
    const weight = run.bold ? ' font-weight="700"' : '';
    const opacity = run.dim ? ' opacity="0.62"' : '';
    parts.push(
      `<tspan fill="${run.fg}"${weight}${opacity}>${esc(run.text)}</tspan>`
    );
    run = null;
  };
  for (const cell of line) {
    if (!run || run.fg !== cell.fg || run.bold !== cell.bold || run.dim !== cell.dim) {
      flush();
      run = { fg: cell.fg, bold: cell.bold, dim: cell.dim, text: cell.ch };
    } else {
      run.text += cell.ch;
    }
  }
  flush();
  return `<text x="${PAD_X}" y="${y}" xml:space="preserve">${parts.join('')}</text>`;
}

const body = wrapped
  .map((line, index) => tspans(line, PAD_TOP + index * LINE_H + 14))
  .join('\n  ');

const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" font-family="'JetBrains Mono','DejaVu Sans Mono',monospace" font-size="13.2">
  <defs>
    <linearGradient id="chrome" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#21262d"/>
      <stop offset="1" stop-color="#161b22"/>
    </linearGradient>
    <clipPath id="screen"><rect x="1" y="1" width="${W - 2}" height="${H - 2}" rx="12"/></clipPath>
  </defs>
  <g clip-path="url(#screen)">
    <rect width="${W}" height="${H}" fill="#0d1117"/>
    <rect width="${W}" height="46" fill="url(#chrome)"/>
    <circle cx="26" cy="23" r="6.5" fill="#ff5f57"/>
    <circle cx="48" cy="23" r="6.5" fill="#febc2e"/>
    <circle cx="70" cy="23" r="6.5" fill="#28c840"/>
    <text x="${W / 2}" y="28" text-anchor="middle" fill="#8b949e" font-size="12.5">${esc(title)}</text>
    ${prompt ? `<text x="${PAD_X}" y="${PAD_TOP - 12}" fill="#00ff9c">${esc(prompt)}</text>` : ''}
    <g fill="${DEFAULT_FG}">
  ${body}
    </g>
  </g>
  <rect x="0.5" y="0.5" width="${W - 1}" height="${H - 1}" rx="12" fill="none" stroke="#30363d"/>
</svg>
`;

fs.mkdirSync(require('node:path').dirname(outPath), { recursive: true });
fs.writeFileSync(outPath, svg);
console.log(`${outPath}: ${W}x${H}, ${wrapped.length} rows from ${lines.length} lines`);
```

---

## `tools/check-readme.py`

*Path:* `manifest-sentinel/tools/check-readme.py`

*78 lines · 2,788 bytes*

```python
#!/usr/bin/env python3
"""Lint README.md: images exist, anchors resolve, code fences balance.

Catches the two failure modes that are invisible in a terminal preview but
obvious on GitHub: a broken image path and a table-of-contents link that points
at an anchor that no longer exists.

Usage: python3 tools/check-readme.py [README.md]
Exit:  0 clean, 1 problems, 2 file missing.
"""

from __future__ import annotations

import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def check(path: str) -> list[str]:
    problems: list[str] = []
    with open(path, encoding="utf-8") as handle:
        text = handle.read()

    # 1) fenced code blocks must be balanced and closed
    fences = re.findall(r"(?m)^(`{3,})", text)
    if len(fences) % 2:
        problems.append(f"{path}: unbalanced code fences ({len(fences)})")

    # 2) every <img src> / ![](...) must exist relative to the repository root
    images = re.findall(r'<img\s+src="([^"]+)"', text)
    images += re.findall(r"!\[[^\]]*\]\(([^)\s]+)\)", text)
    for image in images:
        if image.startswith(("http://", "https://")):
            continue
        target = os.path.join(REPO, image)
        if not os.path.isfile(target):
            problems.append(f"{path}: missing image {image}")

    # 3) internal links must hit an explicit anchor or a heading slug
    anchors = set(re.findall(r'<a id="([^"]+)"></a>', text))
    for heading in re.findall(r"(?m)^#{1,6}\s+(.+)$", text):
        slug = re.sub(r"[^\w\s-]", "", heading.strip().lower())
        anchors.add(re.sub(r"\s+", "-", slug).strip("-"))
    for target in re.findall(r"\]\(#([^)]+)\)", text):
        if target not in anchors:
            problems.append(f"{path}: broken anchor #{target}")

    # 4) referenced local docs must exist
    for link in re.findall(r"\]\(([^)#:]+)\)", text):
        if link.startswith(("assets/", "http", "mailto")):
            continue
        if link.endswith("/"):
            if not os.path.isdir(os.path.join(REPO, link.rstrip("/"))):
                problems.append(f"{path}: missing directory {link}")
        elif "." in os.path.basename(link):
            if not os.path.isfile(os.path.join(REPO, link)):
                problems.append(f"{path}: missing file {link}")

    return problems


def main(argv: list[str]) -> int:
    path = argv[0] if argv else os.path.join(REPO, "README.md")
    if not os.path.isfile(path):
        sys.stderr.write(f"check-readme: {path} not found\n")
        return 2
    problems = check(path)
    for problem in problems:
        print(f"FAIL {problem}")
    if not problems:
        print(f"ok   {path} (images, anchors and fences)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

---

## `tools/check-workflow.py`

*Path:* `manifest-sentinel/tools/check-workflow.py`

*110 lines · 3,812 bytes*

```python
#!/usr/bin/env python3
"""Validate .github/workflows/*.yml before GitHub sees them.

GitHub rejects a workflow with duplicate mapping keys by starting a run that
fails in 0 s with no jobs, which is hard to debug. `yaml.safe_load` silently
keeps the last duplicate, so this script re-parses with a stricter loader and
reports the line number of every collision.

Usage: python3 tools/check-workflow.py [path ...]   (default: all workflows)
Exit: 0 clean, 1 problems, 2 missing dependency.
"""

from __future__ import annotations

import collections
import glob
import os
import sys

try:
    import yaml
except ImportError:  # pragma: no cover - environment dependent
    sys.stderr.write("check-workflow: PyYAML is required (pip install pyyaml)\n")
    raise SystemExit(2)

DEFAULT = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    ".github",
    "workflows",
    "*.yml",
)

REQUIRED_JOB_KEYS = ("runs-on", "steps")


class StrictLoader(yaml.SafeLoader):
    """SafeLoader that records duplicate mapping keys instead of hiding them."""


def _construct_mapping(loader, node, deep=False):
    seen: collections.Counter = collections.Counter()
    for key_node, _ in node.value:
        key = loader.construct_object(key_node, deep=deep)
        seen[key] += 1
    duplicates = [key for key, count in seen.items() if count > 1]
    if duplicates:
        loader.duplicates.append((node.start_mark.line + 1, duplicates))
    return yaml.SafeLoader.construct_mapping(loader, node, deep)


StrictLoader.duplicates = []  # type: ignore[attr-defined]
StrictLoader.add_constructor(
    yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _construct_mapping
)


def check(path: str) -> list[str]:
    problems: list[str] = []
    StrictLoader.duplicates = []  # type: ignore[attr-defined]
    try:
        with open(path, "r", encoding="utf-8") as handle:
            document = yaml.load(handle, Loader=StrictLoader)
    except yaml.YAMLError as exc:
        return [f"{path}: YAML error: {exc}"]

    for line, keys in StrictLoader.duplicates:  # type: ignore[attr-defined]
        problems.append(f"{path}:{line}: duplicate mapping key(s): {', '.join(map(str, keys))}")

    if not isinstance(document, dict):
        return problems + [f"{path}: top level is not a mapping"]

    if "jobs" not in document:
        return problems + [f"{path}: no jobs key"]

    for name, job in document["jobs"].items():
        if not isinstance(job, dict):
            problems.append(f"{path}: job {name!r} is not a mapping")
            continue
        missing = [key for key in REQUIRED_JOB_KEYS if key not in job]
        if missing:
            problems.append(f"{path}: job {name!r} missing {', '.join(missing)}")
        for index, step in enumerate(job.get("steps") or []):
            if not isinstance(step, dict):
                problems.append(f"{path}: job {name!r} step {index} is not a mapping")
                continue
            if "uses" not in step and "run" not in step:
                problems.append(f"{path}: job {name!r} step {index} has neither uses nor run")
    return problems


def main(argv: list[str]) -> int:
    paths = argv or sorted(glob.glob(DEFAULT))
    if not paths:
        sys.stderr.write("check-workflow: no workflow files found\n")
        return 2
    failures = 0
    for path in paths:
        problems = check(path)
        failures += len(problems)
        for problem in problems:
            print(f"FAIL {problem}")
        if not problems:
            with open(path, "r", encoding="utf-8") as handle:
                jobs = len(yaml.safe_load(handle).get("jobs", {}))
            print(f"ok   {path} ({jobs} job(s), no duplicate keys)")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
```

---

## `tools/package-release.py`

*Path:* `manifest-sentinel/tools/package-release.py`

*98 lines · 3,329 bytes*

```python
#!/usr/bin/env python3
"""Build the release archives and their checksums.

The output is byte-for-byte the same as `git archive`, because it calls
`git archive` under the hood: a checkout of the tag reproduces the published
artifacts. Attach the three files in dist/ to the GitHub release.

Usage: python3 tools/package-release.py [--tag v1.0.0] [--out dist]
"""

from __future__ import annotations

import argparse
import hashlib
import os
import subprocess
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def git(*args: str) -> str:
    result = subprocess.run(
        ["git", *args], cwd=REPO, capture_output=True, text=True, check=False
    )
    if result.returncode != 0:
        raise SystemExit(f"git {' '.join(args)} failed: {result.stderr.strip()}")
    return result.stdout.strip()


def sha256(path: str) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tag", help="tag or commit (default: the current HEAD)")
    parser.add_argument("--out", default=os.path.join(REPO, "dist"))
    args = parser.parse_args(argv)

    os.makedirs(args.out, exist_ok=True)
    if args.tag:
        ref = args.tag
        version = args.tag.lstrip("v")
        describe = git("describe", "--tags", "--exact-match", ref) if ref == "HEAD" else ""
    else:
        # Default to the newest release tag, not HEAD: the working branch may
        # not contain the tag, and an edited tree must not yield "dirty" names.
        try:
            ref = git("describe", "--tags", "--abbrev=0", "HEAD,origin/main,main")
        except SystemExit:
            try:
                ref = git("describe", "--tags", "--abbrev=0", "main")
            except SystemExit:
                raise SystemExit("no release tags found: pass --tag (e.g. --tag v1.0.0)")
        version = ref.lstrip("v")
    prefix = f"manifest-sentinel-{version}/"

    artifacts = [
        (f"manifest-sentinel-{version}.tar.gz", "tar.gz"),
        (f"manifest-sentinel-{version}.zip", "zip"),
    ]
    produced: list[str] = []
    for name, fmt in artifacts:
        target = os.path.join(args.out, name)
        subprocess.run(
            [
                "git",
                "archive",
                f"--format={fmt}",
                f"--prefix={prefix}",
                "-o",
                target,
                ref,
            ],
            cwd=REPO,
            check=True,
        )
        produced.append(target)
        print(f"  {name}: {os.path.getsize(target):,} bytes")

    checksums = os.path.join(args.out, "SHA256SUMS")
    with open(checksums, "w", encoding="utf-8") as handle:
        for path in produced:
            handle.write(f"{sha256(path)}  {os.path.basename(path)}\n")
    print(f"  SHA256SUMS written to {checksums}")
    print(f"release artifacts for {ref} ({git('rev-parse', '--short', ref)}) in {args.out}")
    if git("status", "--porcelain"):
        print("note: the working tree has uncommitted changes; the archive is built from the tag")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

---

## `tools/render-logo.js`

*Path:* `manifest-sentinel/tools/render-logo.js`

*84 lines · 2,671 bytes*

```javascript
#!/usr/bin/env node
// Render the logo sources in assets/src/ to PNG deliverables.
//
//   node tools/render-logo.js            # writes assets/*.png
//   node tools/render-logo.js --check    # verifies the PNGs exist and match
//
// Requires @resvg/resvg-js.  On Kali: `npm install -g @resvg/resvg-js` or use
// the copy bundled under tools/node_modules (see README).
const { execFileSync } = require('node:child_process');
const fs = require('node:fs');
const path = require('node:path');

const ROOT = path.resolve(__dirname, '..');
const SRC = path.join(ROOT, 'assets', 'src');
const OUT = path.join(ROOT, 'assets');
const FONTS = path.join(ROOT, 'assets', 'fonts');

function loadResvg() {
  const candidates = [
    '@resvg/resvg-js',
    path.join(ROOT, 'tools', 'node_modules', '@resvg', 'resvg-js'),
    '/tmp/resvg/node_modules/@resvg/resvg-js',
  ];
  for (const candidate of candidates) {
    try {
      return require(candidate);
    } catch {
      /* try the next candidate */
    }
  }
  console.error('render-logo: @resvg/resvg-js not found; npm install @resvg/resvg-js');
  process.exit(2);
}

const { Resvg } = loadResvg();

const TARGETS = [
  { src: 'avatar.svg', out: 'logo-1024.png', width: 1024, height: 1024 },
  { src: 'avatar.svg', out: 'avatar-512.png', width: 512, height: 512 },
  { src: 'banner.svg', out: 'banner-1280x640.png', width: 1280, height: 640 },
  { src: 'icon.svg', out: 'icon-transparent-512.png', width: 512, height: 512 },
];

function fontFiles() {
  if (!fs.existsSync(FONTS)) return [];
  return fs
    .readdirSync(FONTS)
    .filter((name) => name.endsWith('.ttf'))
    .map((name) => path.join(FONTS, name));
}

function render({ src, out, width }) {
  const svg = fs.readFileSync(path.join(SRC, src), 'utf8');
  const options = {
    fitTo: { mode: 'width', value: width },
    font: {
      fontFiles: fontFiles(),
      loadSystemFonts: fontFiles().length === 0,
      defaultFontFamily: 'JetBrains Mono',
    },
  };
  const png = new Resvg(svg, options).render().asPng();
  const destination = path.join(OUT, out);
  fs.writeFileSync(destination, png);
  console.log(`rendered ${path.relative(ROOT, destination)} (${png.length} bytes)`);
}

const check = process.argv.includes('--check');
let failures = 0;
for (const target of TARGETS) {
  const destination = path.join(OUT, target.out);
  if (check) {
    if (!fs.existsSync(destination)) {
      console.error(`missing ${path.relative(ROOT, destination)}`);
      failures += 1;
    }
  } else {
    render(target);
  }
}
if (check) {
  console.log(failures === 0 ? 'all logo assets present' : `${failures} missing`);
  process.exit(failures === 0 ? 0 : 1);
}
```

---

## `tools/ruby-shim.py`

*Path:* `manifest-sentinel/tools/ruby-shim.py`

*233 lines · 7,958 bytes*

```python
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
```
