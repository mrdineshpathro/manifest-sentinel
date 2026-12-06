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
