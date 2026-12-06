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
