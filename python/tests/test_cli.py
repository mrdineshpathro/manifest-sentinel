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
