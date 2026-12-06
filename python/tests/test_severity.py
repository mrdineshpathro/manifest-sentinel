"""Severity model, CWE catalogue and the finding/scan dataclasses."""

from __future__ import annotations

import json
import unittest

from python.tests.support import CLEAN, VULNERABLE

from manifest_analyzer.hashutil import finding_hash_hex
from manifest_analyzer.severity import (
    CWE_CATALOG,
    Finding,
    ScanResult,
    Severity,
    cwe_url,
    worst_severity,
)


class SeverityTests(unittest.TestCase):
    def test_parse_is_case_insensitive(self):
        for raw, expected in [
            ("critical", Severity.CRITICAL),
            ("Critical", Severity.CRITICAL),
            ("  HIGH ", Severity.HIGH),
            ("medium", Severity.MEDIUM),
            ("low", Severity.LOW),
            ("info", Severity.INFO),
        ]:
            self.assertIs(Severity.parse(raw), expected)

    def test_parse_rejects_unknown(self):
        with self.assertRaises(ValueError):
            Severity.parse("urgent")

    def test_weights_are_strictly_ordered(self):
        weights = [s.weight for s in (Severity.CRITICAL, Severity.HIGH,
                                      Severity.MEDIUM, Severity.LOW, Severity.INFO)]
        self.assertEqual(weights, sorted(weights, reverse=True))
        self.assertEqual(len(set(weights)), len(weights))

    def test_every_severity_has_a_colour(self):
        for severity in Severity:
            self.assertTrue(severity.colour.startswith("\033["), severity)

    def test_worst_severity(self):
        findings = [
            Finding("R1", "t", Severity.LOW, "d", "r", "CWE-1"),
            Finding("R2", "t", Severity.CRITICAL, "d", "r", "CWE-1"),
            Finding("R3", "t", Severity.MEDIUM, "d", "r", "CWE-1"),
        ]
        self.assertIs(worst_severity(findings), Severity.CRITICAL)
        self.assertIsNone(worst_severity([]))


class CweTests(unittest.TestCase):
    def test_catalog_entries_are_complete(self):
        self.assertGreaterEqual(len(CWE_CATALOG), 10)
        for cwe, entry in CWE_CATALOG.items():
            self.assertRegex(cwe, r"^CWE-\d+$")
            self.assertTrue(entry["name"], cwe)
            self.assertTrue(entry["url"].startswith("https://cwe.mitre.org/"), cwe)

    def test_cwe_url(self):
        self.assertEqual(
            cwe_url("CWE-489"), "https://cwe.mitre.org/data/definitions/489.html"
        )

    def test_cwe_url_for_unknown_id(self):
        self.assertTrue(cwe_url("CWE-9999").endswith("definitions/9999.html"))


class FindingTests(unittest.TestCase):
    def test_hash_is_computed_when_omitted(self):
        finding = Finding("R1", "title", Severity.HIGH, "desc", "fix", "CWE-1")
        self.assertEqual(
            finding.hash, finding_hash_hex("High", "R1", "manifest")
        )

    def test_explicit_hash_is_kept(self):
        finding = Finding("R1", "title", Severity.HIGH, "d", "f", "CWE-1", hash="deadbeef")
        self.assertEqual(finding.hash, "deadbeef")

    def test_to_dict_round_trip(self):
        original = Finding(
            "AMS-TEST", "A title", Severity.MEDIUM, "desc", "fix", "CWE-530",
            subject="activity com.x.A", evidence="android:exported=\"true\"",
            reference="https://example.com", location="line 12",
        )
        payload = original.to_dict()
        for key in ("rule_id", "title", "severity", "description", "cwe",
                    "cwe_url", "cwe_name", "subject", "evidence", "hash"):
            self.assertIn(key, payload)
        self.assertEqual(payload["severity"], "Medium")
        self.assertEqual(payload["cwe_name"], CWE_CATALOG["CWE-530"]["name"])
        again = Finding.from_dict(payload)
        self.assertEqual(again, original)

    def test_from_dict_defaults(self):
        finding = Finding.from_dict({"rule_id": "R", "severity": "Info"})
        self.assertEqual(finding.title, "R")
        self.assertEqual(finding.subject, "manifest")
        self.assertEqual(finding.severity, Severity.INFO)

    def test_from_dict_rejects_bad_severity(self):
        with self.assertRaises(ValueError):
            Finding.from_dict({"rule_id": "R", "severity": "nope"})


class ScanResultTests(unittest.TestCase):
    def _result(self, findings):
        return ScanResult(
            target=str(VULNERABLE), package="com.example.vuln",
            version_code="1", version_name="1.0", findings=findings,
        )

    def test_exit_code(self):
        self.assertEqual(self._result([]).exit_code, 0)
        finding = Finding("R", "t", Severity.INFO, "d", "f", "CWE-1")
        self.assertEqual(self._result([finding]).exit_code, 1)

    def test_counts(self):
        findings = [
            Finding("R1", "t", Severity.HIGH, "d", "f", "CWE-1"),
            Finding("R2", "t", Severity.HIGH, "d", "f", "CWE-1"),
            Finding("R3", "t", Severity.LOW, "d", "f", "CWE-1", subject="x"),
        ]
        counts = self._result(findings).counts()
        self.assertEqual(counts["High"], 2)
        self.assertEqual(counts["Low"], 1)
        self.assertEqual(counts["Critical"], 0)
        self.assertEqual(set(counts), {s.value for s in Severity})

    def test_model_digest_is_stable(self):
        result = self._result([])
        result.model = {"package": "com.x", "components": [{"name": "A"}]}
        first = result.model_digest()
        self.assertEqual(first, result.model_digest())
        self.assertEqual(len(first), 16)
        result.model = {"package": "com.y", "components": []}
        self.assertNotEqual(first, result.model_digest())

    def test_model_digest_without_model(self):
        self.assertEqual(self._result([]).model_digest(), "")

    def test_to_dict_document_shape(self):
        document = self._result([]).to_dict()
        for key in ("tool", "version", "target", "package", "version_code",
                    "version_name", "started_at", "finished_at", "duration_ms",
                    "exit_code", "counts", "findings", "warnings", "metadata"):
            self.assertIn(key, document)
        self.assertEqual(document["tool"], "android-manifest-analyzer")
        json.dumps(document)  # must be serialisable

    def test_sort_key(self):
        critical = Finding("R", "t", Severity.CRITICAL, "d", "f", "CWE-1")
        low = Finding("R", "t", Severity.LOW, "d", "f", "CWE-1")
        self.assertLess(self._result([critical]).sort_key(), self._result([low]).sort_key())

    def test_samples_exist(self):
        self.assertTrue(CLEAN.is_file())
        self.assertTrue(VULNERABLE.is_file())


if __name__ == "__main__":
    unittest.main()
