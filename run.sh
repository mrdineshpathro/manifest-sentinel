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

VERSION="1.0.0"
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
