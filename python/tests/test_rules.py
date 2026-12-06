"""Per-rule behaviour: every rule in the default pack, in isolation."""

from __future__ import annotations

import unittest

from python.tests.support import RULES, has_native_core

from manifest_analyzer.core import load_core
from manifest_analyzer.fallback import model_from_bytes
from manifest_analyzer.rules import NativeRuleEngine, PythonRuleEngine, RuleEngineError, RulePack
from manifest_analyzer.severity import Severity

HEADER = (
    '<?xml version="1.0" encoding="utf-8"?>\n'
    '<manifest xmlns:android="http://schemas.android.com/apk/res/android"\n'
    '    package="com.example.rule" android:versionCode="1" android:versionName="1.0">\n'
)
FOOTER = "</manifest>\n"


def manifest(body: str) -> bytes:
    return (HEADER + body + FOOTER).encode("utf-8")


def model_for(body: str) -> dict:
    xml = manifest(body)
    if has_native_core():
        return load_core().model_from_string(xml)
    return model_from_bytes(xml)


class RuleTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pack = RulePack.load(RULES)
        cls.engine = PythonRuleEngine(cls.pack)

    def findings(self, body: str, config: dict | None = None) -> list:
        return self.engine.evaluate(model_for(body), config or {})

    def ids(self, body: str, config: dict | None = None) -> set[str]:
        return {f.rule_id for f in self.findings(body, config)}

    def only(self, rule_id: str, body: str, config: dict | None = None):
        return [f for f in self.findings(body, config) if f.rule_id == rule_id]


class DebuggableTests(RuleTestCase):
    def test_fires_on_true(self):
        found = self.only("AMS-DEBUGGABLE", '<application android:debuggable="true"/>')
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0].severity, Severity.CRITICAL)
        self.assertEqual(found[0].cwe, "CWE-489")

    def test_case_insensitive_value(self):
        self.assertEqual(
            len(self.only("AMS-DEBUGGABLE", '<application android:debuggable="TRUE"/>')), 1
        )

    def test_silent_on_false_or_missing(self):
        self.assertEqual(self.only("AMS-DEBUGGABLE", '<application android:debuggable="false"/>'), [])
        self.assertEqual(self.only("AMS-DEBUGGABLE", "<application/>"), [])


class AllowBackupTests(RuleTestCase):
    def test_fires_on_true(self):
        self.assertEqual(len(self.only("AMS-ALLOW-BACKUP", '<application android:allowBackup="true"/>')), 1)

    def test_fires_when_attribute_missing(self):
        # allowBackup defaults to true on Android; a missing attribute is the
        # risky state the rule is meant to catch.
        self.assertEqual(len(self.only("AMS-ALLOW-BACKUP", "<application/>")), 1)

    def test_silent_on_false(self):
        self.assertEqual(self.only("AMS-ALLOW-BACKUP", '<application android:allowBackup="false"/>'), [])


class ExportedComponentTests(RuleTestCase):
    def test_exported_activity_without_permission(self):
        body = '<application><activity android:name=".A" android:exported="true"/></application>'
        found = self.only("AMS-EXPORTED-COMPONENT", body)
        self.assertEqual(len(found), 1)
        self.assertIn(".A", found[0].subject)
        self.assertEqual(found[0].severity, Severity.HIGH)

    def test_exported_with_permission_is_silent(self):
        body = (
            '<application><activity android:name=".A" android:exported="true"'
            ' android:permission="com.example.SECURE"/></application>'
        )
        self.assertEqual(self.only("AMS-EXPORTED-COMPONENT", body), [])

    def test_implicit_export_through_intent_filter(self):
        body = (
            '<application><service android:name=".S">'
            '<intent-filter><action android:name="com.example.SYNC"/></intent-filter>'
            "</service></application>"
        )
        self.assertEqual(len(self.only("AMS-EXPORTED-COMPONENT", body)), 1)

    def test_not_exported_is_silent(self):
        body = '<application><activity android:name=".A" android:exported="false"/></application>'
        self.assertEqual(self.only("AMS-EXPORTED-COMPONENT", body), [])


class CleartextTests(RuleTestCase):
    def test_fires(self):
        self.assertEqual(len(self.only("AMS-CLEARTEXT-TRAFFIC", '<application android:usesCleartextTraffic="true"/>')), 1)

    def test_silent_when_false(self):
        self.assertEqual(self.only("AMS-CLEARTEXT-TRAFFIC", '<application android:usesCleartextTraffic="false"/>'), [])


class NetworkSecurityConfigTests(RuleTestCase):
    def test_missing_config_is_flagged_when_cleartext_is_on(self):
        ids = self.ids('<application android:usesCleartextTraffic="true"/>')
        self.assertIn("AMS-NETWORK-SECURITY-CONFIG", ids)

    def test_present_config_is_silent(self):
        ids = self.ids(
            '<application android:usesCleartextTraffic="true"'
            ' android:networkSecurityConfig="@xml/network_security_config"/>'
        )
        self.assertNotIn("AMS-NETWORK-SECURITY-CONFIG", ids)


class DangerousPermissionTests(RuleTestCase):
    def test_send_sms(self):
        body = '  <uses-permission android:name="android.permission.SEND_SMS"/>\n<application/>'
        found = self.only("AMS-DANGEROUS-PERMISSION", body)
        self.assertEqual(len(found), 1)
        self.assertIn("SEND_SMS", found[0].subject)

    def test_multiple_permissions_produce_multiple_findings(self):
        body = (
            '  <uses-permission android:name="android.permission.CAMERA"/>\n'
            '  <uses-permission android:name="android.permission.READ_CONTACTS"/>\n'
            '  <uses-permission android:name="android.permission.RECORD_AUDIO"/>\n'
            "<application/>"
        )
        found = self.only("AMS-DANGEROUS-PERMISSION", body)
        self.assertEqual(len(found), 3)
        self.assertEqual(len({f.subject for f in found}), 3)

    def test_harmless_permission_is_silent(self):
        body = '  <uses-permission android:name="android.permission.INTERNET"/>\n<application/>'
        self.assertEqual(self.only("AMS-DANGEROUS-PERMISSION", body), [])

    def test_multiplier_scales_but_keeps_rule(self):
        body = '  <uses-permission android:name="android.permission.SEND_SMS"/>\n<application/>'
        base = self.only("AMS-DANGEROUS-PERMISSION", body)
        scaled = self.only("AMS-DANGEROUS-PERMISSION", body,
                           {"dangerous_permission_multiplier": 1.5})
        self.assertEqual(len(base), len(scaled))


class MinSdkTests(RuleTestCase):
    def test_below_default_threshold(self):
        body = '<uses-sdk android:minSdkVersion="19"/><application/>'
        self.assertEqual(len(self.only("AMS-MIN-SDK", body)), 1)

    def test_at_threshold_is_silent(self):
        body = '<uses-sdk android:minSdkVersion="24"/><application/>'
        self.assertEqual(self.only("AMS-MIN-SDK", body, {"min_sdk_threshold": 24}), [])

    def test_threshold_is_configurable(self):
        body = '<uses-sdk android:minSdkVersion="26"/><application/>'
        self.assertEqual(len(self.only("AMS-MIN-SDK", body, {"min_sdk_threshold": 30})), 1)
        self.assertEqual(self.only("AMS-MIN-SDK", body, {"min_sdk_threshold": 26}), [])

    def test_missing_uses_sdk_is_not_crashing(self):
        self.only("AMS-MIN-SDK", "<application/>")


class ImplicitIntentTests(RuleTestCase):
    def test_action_without_category(self):
        body = (
            '<application><activity android:name=".A" android:exported="true">'
            '<intent-filter><action android:name="com.example.OPEN"/></intent-filter>'
            "</activity></application>"
        )
        found = self.only("AMS-IMPLICIT-INTENT", body)
        self.assertEqual(len(found), 1)

    def test_category_does_not_exonerate_a_custom_action(self):
        body = (
            '<application><activity android:name=".A" android:exported="true">'
            '<intent-filter><action android:name="com.example.OPEN"/>'
            '<category android:name="android.intent.category.DEFAULT"/>'
            "</intent-filter></activity></application>"
        )
        self.assertEqual(len(self.only("AMS-IMPLICIT-INTENT", body)), 1)

    def test_launcher_is_not_flagged(self):
        body = (
            '<application><activity android:name=".A" android:exported="true">'
            "<intent-filter>"
            '<action android:name="android.intent.action.MAIN"/>'
            '<category android:name="android.intent.category.LAUNCHER"/>'
            "</intent-filter></activity></application>"
        )
        self.assertEqual(self.only("AMS-IMPLICIT-INTENT", body), [])


class ProviderTests(RuleTestCase):
    def test_provider_without_permissions(self):
        # Exported, no permission, grants URI permissions and no read/write
        # guard: the pack escalates this combination to Critical.
        body = (
            '<application><provider android:name=".P"'
            ' android:authorities="com.example.p" android:exported="true"'
            ' android:grantUriPermissions="true"/></application>'
        )
        found = self.only("AMS-PROVIDER-EXPOSURE", body)
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0].severity, Severity.CRITICAL)

    def test_exported_provider_is_high(self):
        body = (
            '<application><provider android:name=".P"'
            ' android:authorities="com.example.p" android:exported="true"/></application>'
        )
        found = self.only("AMS-PROVIDER-EXPOSURE", body)
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0].severity, Severity.HIGH)

    def test_grant_uri_permissions(self):
        body = (
            '<application><provider android:name=".P" android:authorities="com.example.p"'
            ' android:exported="true" android:grantUriPermissions="true"'
            ' android:readPermission="com.example.READ"'
            ' android:writePermission="com.example.WRITE"/></application>'
        )
        found = self.only("AMS-PROVIDER-EXPOSURE", body)
        self.assertEqual(len(found), 1)
        self.assertIn("grantUriPermissions", found[0].evidence)

    def test_exported_provider_needs_android_permission(self):
        # readPermission/writePermission guard the data, but an exported
        # provider without android:permission is still reachable for metadata
        # queries, so the pack keeps the finding at High.
        body = (
            '<application><provider android:name=".P" android:authorities="com.example.p"'
            ' android:exported="true" android:readPermission="com.example.READ"'
            ' android:writePermission="com.example.WRITE"/></application>'
        )
        found = self.only("AMS-PROVIDER-EXPOSURE", body)
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0].severity, Severity.HIGH)

    def test_unexported_provider_with_permissions_is_silent(self):
        body = (
            '<application><provider android:name=".P" android:authorities="com.example.p"'
            ' android:exported="false" android:readPermission="com.example.READ"'
            ' android:writePermission="com.example.WRITE"/></application>'
        )
        self.assertEqual(self.only("AMS-PROVIDER-EXPOSURE", body), [])

    def test_unguarded_provider_without_export_is_flagged(self):
        # not exported but no permission at all: still worth a finding because
        # another manifest can merge the provider in.
        body = (
            '<application><provider android:name=".P"'
            ' android:authorities="com.example.p" android:exported="false"/></application>'
        )
        self.assertEqual(len(self.only("AMS-PROVIDER-EXPOSURE", body)), 1)


class CustomPermissionTests(RuleTestCase):
    def test_normal_protection_level(self):
        body = (
            '  <permission android:name="com.example.WEAK"'
            ' android:protectionLevel="normal"/>\n<application/>'
        )
        found = self.only("AMS-CUSTOM-PERMISSION-NORMAL", body)
        self.assertEqual(len(found), 1)

    def test_signature_protection_level_is_silent(self):
        body = (
            '  <permission android:name="com.example.STRONG"'
            ' android:protectionLevel="signature"/>\n<application/>'
        )
        self.assertEqual(self.only("AMS-CUSTOM-PERMISSION-NORMAL", body), [])

    def test_dangerous_protection_level_is_silent(self):
        body = (
            '  <permission android:name="com.example.DANGER"'
            ' android:protectionLevel="dangerous"/>\n<application/>'
        )
        self.assertEqual(self.only("AMS-CUSTOM-PERMISSION-NORMAL", body), [])


class TestOnlyTests(RuleTestCase):
    def test_fires(self):
        self.assertEqual(len(self.only("AMS-TEST-ONLY", '<application android:testOnly="true"/>')), 1)

    def test_silent_on_false(self):
        self.assertEqual(self.only("AMS-TEST-ONLY", '<application android:testOnly="false"/>'), [])


class NativeParityTests(RuleTestCase):
    """Every Python rule must agree with the C++ engine on the same model."""

    CASES = {
        "debuggable": '<application android:debuggable="true"/>',
        "allow_backup_missing": "<application/>",
        "exported": '<application><activity android:name=".A" android:exported="true"/>'
                    "</application>",
        "cleartext": '<application android:usesCleartextTraffic="true"/>',
        "min_sdk": '<uses-sdk android:minSdkVersion="19"/><application/>',
        "custom_permission": '  <permission android:name="com.example.WEAK"'
                             ' android:protectionLevel="normal"/>\n<application/>',
        "test_only": '<application android:testOnly="true"/>',
        "provider": '<application><provider android:name=".P" android:authorities="x"'
                    ' android:exported="true"/></application>',
    }

    def test_native_engine_matches_python(self):
        try:
            native = NativeRuleEngine(rule_pack=RULES)
        except RuleEngineError as exc:
            self.skipTest(f"native rule engine unavailable: {exc}")
        for name, body in self.CASES.items():
            with self.subTest(case=name):
                model = model_for(body)
                config = {"min_sdk_threshold": 30, "report_info": True}
                python_findings = self.engine.evaluate(model, config)
                native_findings = native.evaluate(model, config)
                self.assertEqual(
                    sorted((f.rule_id, f.subject, f.severity.value) for f in python_findings),
                    sorted((f.rule_id, f.subject, f.severity.value) for f in native_findings),
                )


if __name__ == "__main__":
    unittest.main()
