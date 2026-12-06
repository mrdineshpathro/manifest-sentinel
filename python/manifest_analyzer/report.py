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
