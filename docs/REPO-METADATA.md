# Repository metadata

Copy-paste values for the GitHub **About** panel. Apply them with
`./tools/set-repo-metadata.sh --apply` (needs a token with admin rights on the
repo — a contents-only integration token gets `403`).

## Description

The **About** field allows 350 characters. Pick by where it is shown:

### Short — one line (recommended, ~140 chars)

```
Read-only security audit for AndroidManifest.xml files and APKs — 11 CWE-mapped rules, SARIF/HTML reports, CI-ready exit codes.
```

### Medium (~230 chars)

```
Static, read-only security audit for AndroidManifest.xml and APKs. 11 CWE-mapped rules, APK/aapt2 parsing, text/JSON/HTML/SARIF output, SQLite scan history, CI-ready exit codes — one toolkit in 9 languages.
```

### With the emoji (~240 chars, matches the README)

```
🛡️ Read-only security audit for AndroidManifest.xml files and APKs. 11 CWE-mapped rules, APK/aapt2 parsing, text/JSON/HTML/SARIF reports, SQLite history, CI-ready exit codes — Python, C, C++, Go, Rust, JS, Ruby, Perl, PHP.
```

## Topics

GitHub allows 20. Paste this into **Settings → Topics** (comma-separated):

```
android, android-security, androidmanifest, apk, static-analysis, security-audit, security-tools, cwe, sarif, devsecops, vulnerability-scanner, mobile-security, ci-cd, cli, python, rust, golang, cybersecurity, manifest-analyzer, penetration-testing
```

### Why these

| Topic | Because |
|---|---|
| `android`, `androidmanifest`, `apk` | what it operates on — the highest-intent searches |
| `android-security`, `mobile-security` | the niche this tool actually serves |
| `static-analysis` | the technique; the term people browse for |
| `security-audit`, `security-tools` | category browsing |
| `cwe` | every finding carries a CWE reference |
| `sarif` | the format that plugs into GitHub code scanning |
| `devsecops`, `ci-cd` | the workflow it fits (non-zero exit on findings) |
| `vulnerability-scanner` | how it reads next to other scanners |
| `cli`, `manifest-analyzer` | how it is used and what it is |
| `python`, `rust`, `golang` | the languages driving the main entry points |
| `cybersecurity`, `penetration-testing` | broad reach, still honest |

### A tighter set, if you prefer focus

Twenty topics is the maximum, not a target. The eight that carry the most
signal:

```
android, android-security, androidmanifest, apk, static-analysis, security-audit, cwe, sarif
```

## Also worth setting

| Field | Value |
|---|---|
| Homepage | `https://github.com/mrdineshpathro/manifest-sentinel/releases` |
| Social preview | `assets/banner.png` — Settings → Social preview |
| Releases | `v1.1.0` is marked **Latest** |
| License | already detected as MIT |
