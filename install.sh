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
