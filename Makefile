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
