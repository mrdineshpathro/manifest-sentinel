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
