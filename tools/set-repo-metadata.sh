#!/usr/bin/env bash
# Set the GitHub repository description, homepage and topics.
#
# These are repository *settings*, so the token used must have admin rights on
# the repo. A fine-grained integration token with only contents/issues access
# gets 403 "Resource not accessible by integration" — use a classic token with
# the `repo` scope (or `gh auth login` as the repo owner) instead.
#
#   ./tools/set-repo-metadata.sh                 # dry run: print what would change
#   ./tools/set-repo-metadata.sh --apply         # actually patch the repository
#   ./tools/set-repo-metadata.sh --apply --repo owner/name
#
# Exit codes: 0 ok, 1 API failure, 2 usage.
set -Eeuo pipefail

REPO="mrdineshpathro/manifest-sentinel"
APPLY=0

while [[ $# -gt 0 ]]; do
    case "$1" in
        --apply) APPLY=1; shift ;;
        --repo)  REPO="${2:?--repo needs owner/name}"; shift 2 ;;
        -h|--help) sed -n '2,12p' "${BASH_SOURCE[0]}" | sed 's/^# \{0,1\}//'; exit 0 ;;
        *) echo "unknown argument: $1" >&2; exit 2 ;;
    esac
done

command -v gh >/dev/null 2>&1 || { echo "gh is required" >&2; exit 2; }

# full copy, alternatives and the reasoning: docs/REPO-METADATA.md
DESCRIPTION="🛡️ Read-only security audit for AndroidManifest.xml files and APKs. 11 CWE-mapped rules, APK/aapt2 parsing, text/JSON/HTML/SARIF reports, SQLite history, CI-ready exit codes — Python, C, C++, Go, Rust, JS, Ruby, Perl, PHP."

HOMEPAGE="https://github.com/mrdineshpathro/manifest-sentinel/releases"

TOPICS=(
    android android-security androidmanifest apk static-analysis
    security-audit security-tools cwe sarif devsecops
    vulnerability-scanner mobile-security ci-cd cli python rust
    golang cybersecurity manifest-analyzer penetration-testing
)

echo "repository : $REPO"
echo "description: $DESCRIPTION"
echo "homepage   : $HOMEPAGE"
echo "topics     : ${TOPICS[*]}"
echo

if [[ $APPLY -eq 0 ]]; then
    echo "dry run — pass --apply to write these values"
    exit 0
fi

gh api -X PATCH "repos/$REPO" \
    -f description="$DESCRIPTION" \
    -f homepage="$HOMEPAGE" \
    --jq '"description -> \(.description)"' || {
        echo "failed to set description (needs admin on $REPO)" >&2
        exit 1
    }

# topics live on their own endpoint and are replaced wholesale
args=()
for topic in "${TOPICS[@]}"; do
    args+=(-f "names[]=$topic")
done
gh api -X PUT "repos/$REPO/topics" "${args[@]}" \
    --jq '"topics -> \(.names | join(", "))"' || {
        echo "failed to set topics" >&2
        exit 1
    }

echo
echo "done: https://github.com/$REPO"
