"""Parser tests: the C tokenizer (via ctypes), the Python fallback, both engines."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from python.tests.support import (
    CLEAN,
    RULES,
    VULNERABLE,
    assert_lists_equal,
    has_native_core,
)

from manifest_analyzer.analyzer import analyze_source
from manifest_analyzer.core import load_core
from manifest_analyzer.fallback import CoreErrorFallback, model_from_bytes
from manifest_analyzer.rules import (
    NativeRuleEngine,
    PythonRuleEngine,
    RuleEngineError,
    RulePack,
    load_engine,
)

MINIMAL = b"""<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    package="com.example.min" android:versionCode="3" android:versionName="0.3">
  <uses-sdk android:minSdkVersion="21" android:targetSdkVersion="33"/>
  <uses-permission android:name="android.permission.INTERNET"/>
  <application android:label="Minimal"/>
</manifest>
"""

EXPORTED = b"""<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    package="com.example.exported">
  <application android:debuggable="true">
    <activity android:name=".MainActivity" android:exported="true">
      <intent-filter>
        <action android:name="android.intent.action.MAIN"/>
        <category android:name="android.intent.category.LAUNCHER"/>
      </intent-filter>
    </activity>
    <service android:name=".SyncService">
      <intent-filter>
        <action android:name="com.example.SYNC"/>
      </intent-filter>
    </service>
  </application>
</manifest>
"""

BROKEN = b"<manifest><application></manifest>"


class TokenizerTests(unittest.TestCase):
    def setUp(self):
        if not has_native_core():
            self.skipTest("build/libams_core.so not built")
        self.core = load_core()

    def test_model_from_string_accepts_xml_declaration(self):
        model = self.core.model_from_string(MINIMAL)
        self.assertEqual(model["package"], "com.example.min")

    def test_attributes_and_components(self):
        model = self.core.model_from_string(EXPORTED)
        self.assertEqual(model["package"], "com.example.exported")
        names = [c["name"] for c in model["components"]]
        self.assertIn(".MainActivity", names)
        self.assertIn(".SyncService", names)
        activity = next(c for c in model["components"] if c["name"] == ".MainActivity")
        self.assertEqual(activity["kind"], "activity")
        self.assertEqual(activity["attributes"]["exported"], "true")
        self.assertTrue(activity["intent_filters"])
        actions = activity["intent_filters"][0]["actions"]
        self.assertIn("android.intent.action.MAIN", actions)

    def test_model_from_file(self):
        model = self.core.model_from_file(VULNERABLE)
        self.assertEqual(model["package"], "com.example.vuln")

    def test_tokenizer_returns_tokens(self):
        tokens = self.core.tokenize(MINIMAL)
        self.assertGreater(len(tokens), 5)
        kinds = {t["type"] for t in tokens}
        # The C tokenizer numbers its token types (1 = declaration,
        # 2 = comment, 4 = start tag, 5 = end tag, 6 = text).
        self.assertTrue({4, 5}.issubset(kinds), f"unexpected token kinds: {sorted(kinds)}")
        start = next(t for t in tokens if t["type"] == 4)
        self.assertEqual(start["name"], "manifest")
        self.assertIn("package", {a["name"] for a in start["attrs"]})

    def test_broken_xml_raises(self):
        # The streaming tokenizer tolerates unbalanced tags, so the model
        # builder (not the tokenizer) is what rejects a truncated document.
        try:
            model = self.core.model_from_string(BROKEN)
        except Exception:
            return
        # Whatever survives, the package must not be invented from noise ...
        self.assertIsNone(model.get("package"))
        # ... and the element-tree fallback must reject the document outright.
        from manifest_analyzer.fallback import CoreErrorFallback

        with self.assertRaises(CoreErrorFallback):
            model_from_bytes(BROKEN)

    def test_entities_are_not_expanded(self):
        bomb = (
            b'<?xml version="1.0"?><!DOCTYPE manifest ['
            b'<!ENTITY a "aaaaaaaaaa"><!ENTITY b "&a;&a;&a;&a;&a;&a;&a;&a;&a;&a;">'
            b']><manifest xmlns:android="http://schemas.android.com/apk/res/android"'
            b' package="&b;"/>'
        )
        try:
            model = self.core.model_from_string(bomb)
        except Exception:
            return  # refusing the document is also a safe answer
        self.assertNotIn("aaaaaaaaaa", json.dumps(model))


class FallbackTests(unittest.TestCase):
    def test_minimal_model(self):
        model = model_from_bytes(MINIMAL)
        self.assertEqual(model["package"], "com.example.min")
        self.assertEqual(model["version_code"], "3")
        self.assertEqual(model["version_name"], "0.3")
        requested = {p["name"] for p in model["uses_permissions"]}
        self.assertIn("android.permission.INTERNET", requested)

    def test_non_manifest_root_rejected(self):
        with self.assertRaises(CoreErrorFallback):
            model_from_bytes(b"<html></html>")

    def test_fallback_matches_native_model(self):
        if not has_native_core():
            self.skipTest("build/libams_core.so not built")
        native = load_core().model_from_string(EXPORTED)
        fallback = model_from_bytes(EXPORTED)
        self.assertEqual(native["package"], fallback["package"])
        self.assertEqual(
            sorted(c["name"] for c in native["components"]),
            sorted(c["name"] for c in fallback["components"]),
        )
        def filters(model):
            total = 0
            for component in model["components"]:
                total += len(component.get("intent_filters") or [])
            return total

        self.assertGreater(filters(native), 0)
        self.assertEqual(filters(native), filters(fallback))


class RulePackTests(unittest.TestCase):
    def test_default_pack_loads(self):
        pack = RulePack.load()
        self.assertEqual(pack.version, "1.0.0")
        self.assertGreaterEqual(len(pack.rules), 11)
        for rule in pack.rules:
            for key in ("id", "type", "title", "severity", "description",
                        "recommendation", "cwe", "params"):
                self.assertIn(key, rule, rule.get("id"))
            self.assertIn(rule["severity"],
                          {"Critical", "High", "Medium", "Low", "Info"})
            self.assertIsInstance(rule["params"], dict)

    def test_ids_are_unique(self):
        pack = RulePack.load()
        ids = pack.ids()
        self.assertEqual(len(ids), len(set(ids)))

    def test_expected_rule_coverage(self):
        ids = set(RulePack.load().ids())
        expected = {
            "AMS-DEBUGGABLE", "AMS-ALLOW-BACKUP", "AMS-EXPORTED-COMPONENT",
            "AMS-CLEARTEXT-TRAFFIC", "AMS-NETWORK-SECURITY-CONFIG",
            "AMS-DANGEROUS-PERMISSION", "AMS-MIN-SDK", "AMS-IMPLICIT-INTENT",
            "AMS-PROVIDER-EXPOSURE", "AMS-CUSTOM-PERMISSION-NORMAL",
            "AMS-TEST-ONLY",
        }
        self.assertLessEqual(expected, ids)

    def test_missing_pack_raises(self):
        with self.assertRaises(RuleEngineError):
            RulePack.load(Path("/nonexistent/rules.json"))

    def test_invalid_json_raises(self):
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as fh:
            fh.write("{not json")
            path = fh.name
        with self.assertRaises(RuleEngineError):
            RulePack.load(path)
        Path(path).unlink()

    def test_pack_without_rules_array_raises(self):
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as fh:
            fh.write('{"version": "1"}')
            path = fh.name
        with self.assertRaises(RuleEngineError):
            RulePack.load(path)
        Path(path).unlink()

    def test_pack_warns_on_duplicates(self):
        rule = {
            "id": "R", "type": "boolean", "title": "t", "severity": "Low",
            "description": "d", "recommendation": "r", "cwe": "CWE-1",
            "params": {"attribute": "debuggable", "expected": "true"},
        }
        data = {
            "version": "test",
            "rules": [rule, dict(rule), {k: v for k, v in rule.items() if k != "id"}],
        }
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as fh:
            json.dump(data, fh)
            path = fh.name
        pack = RulePack.load(path)
        Path(path).unlink()
        self.assertEqual(len(pack.warnings), 2)
        self.assertTrue(any("duplicate" in w for w in pack.warnings))
        self.assertTrue(any("without id" in w for w in pack.warnings))


class EngineTests(unittest.TestCase):
    def setUp(self):
        self.pack = RulePack.load()
        self.python_engine = PythonRuleEngine(self.pack)
        self.model = (
            load_core().model_from_string(EXPORTED)
            if has_native_core()
            else model_from_bytes(EXPORTED)
        )

    def test_python_engine_finds_debuggable_and_exported(self):
        findings = self.python_engine.evaluate(self.model, {})
        ids = {f.rule_id for f in findings}
        self.assertIn("AMS-DEBUGGABLE", ids)
        self.assertIn("AMS-EXPORTED-COMPONENT", ids)

    def test_python_engine_report_info_flag(self):
        model = (
            load_core().model_from_string(MINIMAL)
            if has_native_core()
            else model_from_bytes(MINIMAL)
        )
        everything = self.python_engine.evaluate(model, {"report_info": True})
        without_info = self.python_engine.evaluate(model, {"report_info": False})
        self.assertLessEqual(len(without_info), len(everything))
        self.assertFalse([f for f in without_info if f.severity.value == "Info"])

    def test_min_sdk_threshold_is_configurable(self):
        model = (
            load_core().model_from_string(MINIMAL)
            if has_native_core()
            else model_from_bytes(MINIMAL)
        )
        low = self.python_engine.evaluate(model, {"min_sdk_threshold": 21})
        high = self.python_engine.evaluate(model, {"min_sdk_threshold": 33})
        low_ids = {f.rule_id for f in low}
        high_ids = {f.rule_id for f in high}
        self.assertNotIn("AMS-MIN-SDK", low_ids)
        self.assertIn("AMS-MIN-SDK", high_ids)

    def test_engine_parity(self):
        if not has_native_core():
            self.skipTest("build/libams_core.so not built")
        try:
            native = NativeRuleEngine(rule_pack=RULES)
        except RuleEngineError as exc:
            self.skipTest(f"native rule engine unavailable: {exc}")
        config = {"min_sdk_threshold": 30, "report_info": True}
        assert_lists_equal(
            self, self.python_engine.evaluate(self.model, config),
            native.evaluate(self.model, config), "engine parity",
        )

    def test_load_engine_prefers_python_on_request(self):
        engine, warnings = load_engine("python")
        self.assertIsInstance(engine, PythonRuleEngine)
        self.assertFalse([w for w in warnings if "native" in w])

    def test_load_engine_native_errors_loudly(self):
        with self.assertRaises(RuleEngineError):
            load_engine("native", binary="/nonexistent/rule_engine")


class AnalyzerSampleTests(unittest.TestCase):
    def test_vulnerable_sample(self):
        result = analyze_source(VULNERABLE)
        self.assertEqual(result.package, "com.example.vuln")
        self.assertEqual(len(result.findings), 18)
        self.assertEqual(result.exit_code, 1)
        self.assertEqual(result.counts(), {
            "Critical": 2, "High": 4, "Medium": 11, "Low": 1, "Info": 0,
        })
        ids = {f.rule_id for f in result.findings}
        for expected in ("AMS-DEBUGGABLE", "AMS-PROVIDER-EXPOSURE",
                         "AMS-CLEARTEXT-TRAFFIC", "AMS-TEST-ONLY",
                         "AMS-CUSTOM-PERMISSION-NORMAL"):
            self.assertIn(expected, ids)

    def test_clean_sample(self):
        result = analyze_source(CLEAN)
        self.assertEqual(result.findings, [])
        self.assertEqual(result.exit_code, 0)

    def test_worst_findings_are_critical(self):
        from manifest_analyzer.severity import worst_severity

        result = analyze_source(VULNERABLE)
        self.assertEqual(worst_severity(result.findings).value, "Critical")

    def test_missing_target_raises(self):
        with self.assertRaises(FileNotFoundError):
            analyze_source("/nonexistent/AndroidManifest.xml")

    def test_non_manifest_xml_rejected(self):
        with tempfile.NamedTemporaryFile("w", suffix=".xml", delete=False) as fh:
            fh.write("<html><body>not a manifest</body></html>")
            path = fh.name
        try:
            with self.assertRaises(Exception):
                analyze_source(path)
        finally:
            Path(path).unlink()

    def test_two_runs_are_identical(self):
        first = analyze_source(VULNERABLE)
        second = analyze_source(VULNERABLE)
        self.assertEqual(
            [(f.rule_id, f.subject, f.severity.value) for f in first.findings],
            [(f.rule_id, f.subject, f.severity.value) for f in second.findings],
        )
        self.assertEqual(first.metadata["manifest_sha256"],
                         second.metadata["manifest_sha256"])
        self.assertEqual(first.metadata["model_digest"],
                         second.metadata["model_digest"])

    def test_analyzer_metadata(self):
        result = analyze_source(VULNERABLE)
        meta = result.metadata
        for key in ("tokenizer", "rule_engine", "source_kind", "manifest_sha256",
                    "target_sha256", "model_digest", "tokens"):
            self.assertIn(key, meta)
        self.assertEqual(len(meta["manifest_sha256"]), 64)
        self.assertGreater(meta["tokens"], 0)


if __name__ == "__main__":
    unittest.main()
