"""Rule execution.

Two engines share one rule pack (``rules/rules.json``):

* :class:`NativeRuleEngine` - feeds the normalized model to the C++ binary
  ``build/rule_engine`` and parses its JSON findings.  This is the primary
  engine and validates the C++ implementation on every run.
* :class:`PythonRuleEngine` - a faithful port used when the C++ binary is
  not built (source checkout without ``make``) or when ``--engine python``
  is requested for triage.

Both engines read the same rule definitions, honour the same config
thresholds and must produce identical findings (checked by
``tests/test_rule_parity.py``).
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
from pathlib import Path
from typing import Any

from .severity import Finding, Severity

__all__ = [
    "PythonRuleEngine",
    "NativeRuleEngine",
    "RuleEngineError",
    "RulePack",
    "load_engine",
]

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_RULE_PACK = REPO_ROOT / "rules" / "rules.json"


class RuleEngineError(RuntimeError):
    pass


# ---------------------------------------------------------------------------
# Rule pack
# ---------------------------------------------------------------------------
class RulePack:
    """Parsed ``rules.json`` with helpers for thresholds."""

    def __init__(self, data: dict[str, Any], source: Path | None = None) -> None:
        self.data = data
        self.source = source
        self.version = data.get("version", "unknown")
        self.rules: list[dict[str, Any]] = list(data.get("rules", []))
        self.warnings: list[str] = []

    @classmethod
    def load(cls, path: str | Path | None = None) -> "RulePack":
        path = Path(path) if path else DEFAULT_RULE_PACK
        try:
            with open(path, "r", encoding="utf-8") as fh:
                data = json.load(fh)
        except OSError as exc:
            raise RuleEngineError(f"cannot read rule pack {path}: {exc}") from exc
        except json.JSONDecodeError as exc:
            raise RuleEngineError(f"invalid rule pack {path}: {exc}") from exc
        if not isinstance(data.get("rules"), list):
            raise RuleEngineError(f"rule pack {path} has no 'rules' array")
        pack = cls(data, path)
        seen: set[str] = set()
        for rule in pack.rules:
            rule_id = rule.get("id")
            if not rule_id:
                pack.warnings.append("skipping rule without id")
                continue
            if rule_id in seen:
                pack.warnings.append(f"duplicate rule id {rule_id}")
            seen.add(rule_id)
        return pack

    def by_id(self, rule_id: str) -> dict[str, Any] | None:
        for rule in self.rules:
            if rule.get("id") == rule_id:
                return rule
        return None

    def ids(self) -> list[str]:
        return [r["id"] for r in self.rules if "id" in r]


# ---------------------------------------------------------------------------
# Shared helpers
# ---------------------------------------------------------------------------
def _attr(component: dict[str, Any], name: str) -> str | None:
    attrs = component.get("attributes") or {}
    value = attrs.get(name)
    if value is not None:
        return value
    raw = component.get("raw_attributes") or {}
    for key, value in raw.items():
        if key.rsplit(":", 1)[-1] == name:
            return value
    return None


def _truthy(value: str | None) -> bool:
    return value is not None and str(value).lower() in {"true", "1"}


def _is_exported(component: dict[str, Any]) -> bool:
    exported = _attr(component, "exported")
    if exported is not None:
        return str(exported).lower() in {"true", "1"}
    return bool(component.get("intent_filters"))


def _label(component: dict[str, Any]) -> str:
    kind = component.get("kind", "component")
    name = component.get("name") or "(unnamed)"
    return f"{kind} {name}"


def _is_launcher(component: dict[str, Any]) -> bool:
    for intent_filter in component.get("intent_filters") or []:
        if "android.intent.category.LAUNCHER" in (
            intent_filter.get("categories") or []
        ):
            return True
    return False


def _parse_int(value: Any) -> int | None:
    try:
        return int(str(value).strip())
    except (TypeError, ValueError):
        return None


def _finding_from_rule(
    rule: dict[str, Any],
    subject: str,
    evidence: str,
    severity: str | None = None,
) -> Finding:
    return Finding(
        rule_id=rule["id"],
        title=rule.get("title", rule["id"]),
        severity=Severity.parse(severity or rule.get("severity", "Medium")),
        description=rule.get("description", ""),
        recommendation=rule.get("recommendation", ""),
        cwe=rule.get("cwe", ""),
        subject=subject,
        evidence=evidence,
        reference=rule.get("reference", ""),
    )


# ---------------------------------------------------------------------------
# Python engine (port of cpp/src/rules.cpp)
# ---------------------------------------------------------------------------
GENERIC_ACTIONS = {
    "android.intent.action.VIEW",
    "android.intent.action.SEND",
    "android.intent.action.SENDTO",
    "android.intent.action.MAIN",
    "android.intent.action.EDIT",
    "android.intent.action.CALL",
}


class PythonRuleEngine:
    name = "python"

    def __init__(self, pack: RulePack | None = None) -> None:
        self.pack = pack or RulePack.load()
        self.warnings: list[str] = list(self.pack.warnings)

    # -- individual rule families ------------------------------------
    def _boolean(self, rule: dict[str, Any], model: dict[str, Any]) -> list[Finding]:
        params = rule.get("params", {})
        attribute = params.get("attribute", "")
        expected = params.get("expected", "true")
        check_missing = params.get("check_missing", False)
        missing_vulnerable = params.get("missing_is_vulnerable", False)
        app = model.get("application")
        if not app:
            return []
        attrs = app.get("attributes") or {}
        value = attrs.get(attribute)
        if value is None:
            if check_missing and missing_vulnerable:
                return [
                    _finding_from_rule(
                        rule, "application", f"attribute '{attribute}' is absent"
                    )
                ]
            return []
        if expected == "true" and _truthy(value):
            return [
                _finding_from_rule(
                    rule, "application", f'android:{attribute}="{value}"'
                )
            ]
        if expected == "false" and not _truthy(value):
            return [
                _finding_from_rule(
                    rule, "application", f'android:{attribute}="{value}"'
                )
            ]
        return []

    def _integer(self, rule: dict[str, Any], model: dict[str, Any], config: dict) -> list[Finding]:
        params = rule.get("params", {})
        threshold = int(
            config.get("min_sdk_threshold")
            or params.get("threshold", 24)
        )
        sdk = model.get("uses_sdk") or {}
        raw = sdk.get("min")
        if raw is None:
            return [
                _finding_from_rule(
                    rule,
                    "uses-sdk",
                    "no android:minSdkVersion declared (platform default 1)",
                )
            ]
        value = _parse_int(raw)
        if value is None:
            return []
        if value < threshold:
            return [
                _finding_from_rule(
                    rule, "uses-sdk", f'android:minSdkVersion="{raw}" < {threshold}'
                )
            ]
        return []

    def _exported_component(self, rule: dict[str, Any], model: dict[str, Any]) -> list[Finding]:
        kinds = set(rule.get("params", {}).get("kinds") or [])
        findings = []
        for component in model.get("components", []):
            if kinds and component.get("kind") not in kinds:
                continue
            if not _is_exported(component):
                continue
            if _attr(component, "permission"):
                continue
            if component.get("kind") == "activity" and _is_launcher(component):
                continue
            exported = _attr(component, "exported") or "(implicit)"
            evidence = f'android:exported="{exported}"'
            if _attr(component, "permission") is None:
                evidence += ", no android:permission"
            findings.append(
                _finding_from_rule(rule, _label(component), evidence)
            )
        return findings

    def _provider(self, rule: dict[str, Any], model: dict[str, Any]) -> list[Finding]:
        findings = []
        for component in model.get("components", []):
            if component.get("kind") != "provider":
                continue
            exported = _is_exported(component)
            grants = _truthy(_attr(component, "grantUriPermissions"))
            reads = _attr(component, "readPermission") is not None
            writes = _attr(component, "writePermission") is not None
            guarded = _attr(component, "permission") is not None
            reasons = []
            if exported and not guarded:
                reasons.append("exported without android:permission")
            if grants:
                reasons.append('android:grantUriPermissions="true"')
            if not reads and not writes and not guarded:
                reasons.append("no writePermission/readPermission")
            if not reasons:
                continue
            severity = rule.get("severity", "High")
            if exported and grants and not reads and not writes and not guarded:
                severity = "Critical"
            findings.append(
                _finding_from_rule(
                    rule, _label(component), "; ".join(reasons), severity
                )
            )
        return findings

    def _custom_permission(self, rule: dict[str, Any], model: dict[str, Any]) -> list[Finding]:
        findings = []
        normal_permissions = set()
        for permission in model.get("permissions", []):
            level = (permission.get("protection_level") or "").lower()
            if not level or "signature" in level or "normal" not in level:
                continue
            normal_permissions.add(permission.get("name"))
            findings.append(
                _finding_from_rule(
                    rule,
                    permission.get("name") or "permission (unnamed)",
                    f'android:protectionLevel="{permission.get("protection_level")}"',
                )
            )
        for component in model.get("components", []):
            guard = _attr(component, "permission")
            if guard and guard in normal_permissions:
                findings.append(
                    _finding_from_rule(
                        rule, _label(component), f"guarded by normal-permission {guard}"
                    )
                )
        return findings

    def _implicit_intent(self, rule: dict[str, Any], model: dict[str, Any]) -> list[Finding]:
        exported_only = rule.get("params", {}).get("exported_only", True)
        findings = []
        for component in model.get("components", []):
            exported = _is_exported(component)
            filters = component.get("intent_filters") or []
            if exported_only and not exported:
                continue
            if not exported and not filters:
                continue
            for intent_filter in filters:
                categories = set(intent_filter.get("categories") or [])
                if "android.intent.category.BROWSABLE" in categories:
                    continue
                # a launcher filter is the app entry point, not an attack surface
                if "android.intent.category.LAUNCHER" in categories:
                    continue
                data = intent_filter.get("data") or []
                restricted = any(
                    any(key in entry for key in ("scheme", "host", "path", "pathPrefix", "mimeType"))
                    for entry in data
                )
                if restricted:
                    continue
                actions = [a for a in intent_filter.get("actions") or [] if a]
                if not actions:
                    continue
                action = next((a for a in actions if a in GENERIC_ACTIONS), actions[0])
                findings.append(
                    _finding_from_rule(
                        rule,
                        _label(component),
                        f"intent filter action {action} without category/data",
                    )
                )
        return findings

    def _dangerous_permission(self, rule: dict[str, Any], model: dict[str, Any], config: dict) -> list[Finding]:
        params = rule.get("params", {})
        risk = params.get("risk", {})
        low_at, medium_at, high_at = (
            int(params.get("low_at", 10)),
            int(params.get("medium_at", 30)),
            int(params.get("high_at", 60)),
        )
        multiplier = float(config.get("dangerous_permission_multiplier", 1.0) or 1.0)
        findings = []
        seen = set()
        for permission in model.get("uses_permissions", []):
            name = permission.get("name") or ""
            if not name or name in seen:
                continue
            score = risk.get(name)
            if score is None:
                score = risk.get(name.rsplit(".", 1)[-1])
            if score is None:
                continue
            seen.add(name)
            scaled = int(score * multiplier)
            severity = rule.get("severity", "Low")
            if scaled >= high_at:
                severity = "High"
            elif scaled >= medium_at:
                severity = "Medium"
            elif scaled >= low_at:
                severity = "Low"
            else:
                continue
            findings.append(
                _finding_from_rule(
                    rule,
                    name,
                    f'android:name="{name}" (risk {score})',
                    severity,
                )
            )
        return findings

    def _network_security_config(self, rule: dict[str, Any], model: dict[str, Any]) -> list[Finding]:
        app = model.get("application")
        if not app:
            return []
        if "networkSecurityConfig" in (app.get("attributes") or {}):
            return []
        target = _parse_int((model.get("uses_sdk") or {}).get("target"))
        severity = rule.get("severity", "Low")
        note = ""
        if target and target < 28:
            severity = "Medium"
        if target:
            note = f" (targetSdkVersion {target})"
        return [
            _finding_from_rule(
                rule,
                "application",
                "no android:networkSecurityConfig attribute" + note,
                severity,
            )
        ]

    # -- dispatch -----------------------------------------------------
    def evaluate(self, model: dict[str, Any], config: dict[str, Any] | None = None) -> list[Finding]:
        config = config or {}
        findings: list[Finding] = []
        for rule in self.pack.rules:
            rule_type = rule.get("type")
            if rule_type == "boolean":
                produced = self._boolean(rule, model)
            elif rule_type == "integer":
                produced = self._integer(rule, model, config)
            elif rule_type == "exported_component":
                produced = self._exported_component(rule, model)
            elif rule_type == "provider":
                produced = self._provider(rule, model)
            elif rule_type == "custom_permission":
                produced = self._custom_permission(rule, model)
            elif rule_type == "implicit_intent":
                produced = self._implicit_intent(rule, model)
            elif rule_type == "dangerous_permission":
                produced = self._dangerous_permission(rule, model, config)
            elif rule_type == "network_security_config":
                produced = self._network_security_config(rule, model)
            else:
                self.warnings.append(f"unknown rule type '{rule_type}' for {rule.get('id')}")
                produced = []
            if config.get("report_info") is False:
                produced = [f for f in produced if f.severity is not Severity.INFO]
            findings.extend(produced)
        return sort_findings(findings)


# ---------------------------------------------------------------------------
# Native engine (C++)
# ---------------------------------------------------------------------------
class NativeRuleEngine:
    name = "native"

    def __init__(
        self,
        binary: str | Path | None = None,
        rule_pack: str | Path | None = None,
        timeout: float = 60.0,
    ) -> None:
        self.binary = Path(binary) if binary else REPO_ROOT / "build" / "rule_engine"
        self.rule_pack = Path(rule_pack) if rule_pack else DEFAULT_RULE_PACK
        self.timeout = timeout
        self.warnings: list[str] = []
        if not self.binary.is_file():
            raise RuleEngineError(
                f"native rule engine not found at {self.binary} (run make)"
            )

    @staticmethod
    def available() -> bool:
        return (REPO_ROOT / "build" / "rule_engine").is_file()

    def evaluate(self, model: dict[str, Any], config: dict[str, Any] | None = None) -> list[Finding]:
        config = config or {}
        args = [str(self.binary), "--rules", str(self.rule_pack)]
        if config.get("min_sdk_threshold"):
            args += ["--min-sdk", str(int(config["min_sdk_threshold"]))]
        if config.get("report_info") is False:
            args.append("--no-info")
        payload = json.dumps(model)
        try:
            proc = subprocess.run(
                args,
                input=payload,
                capture_output=True,
                text=True,
                timeout=self.timeout,
                check=False,
            )
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise RuleEngineError(f"native rule engine failed: {exc}") from exc
        if proc.returncode != 0:
            raise RuleEngineError(
                f"native rule engine exited {proc.returncode}: {proc.stderr.strip()}"
            )
        if proc.stderr.strip():
            self.warnings.extend(
                line.strip(" -")
                for line in proc.stderr.splitlines()
                if line.strip() and not line.startswith("rule_engine:")
            )
        try:
            data = json.loads(proc.stdout)
        except json.JSONDecodeError as exc:
            raise RuleEngineError(f"invalid engine output: {exc}") from exc
        findings = []
        for item in data.get("findings", []):
            findings.append(
                Finding(
                    rule_id=item["rule_id"],
                    title=item.get("title", item["rule_id"]),
                    severity=Severity.parse(item["severity"]),
                    description=item.get("description", ""),
                    recommendation=item.get("recommendation", ""),
                    cwe=item.get("cwe", ""),
                    subject=item.get("subject", "manifest"),
                    evidence=item.get("evidence", ""),
                    reference=item.get("reference", ""),
                    location=item.get("location", ""),
                )
            )
        return sort_findings(findings)


def sort_findings(findings: list[Finding]) -> list[Finding]:
    """Stable sort: severity desc, then rule id, then subject (C++ order)."""
    return sorted(
        findings, key=lambda f: (-f.severity.weight, f.rule_id, f.subject)
    )


def load_engine(
    prefer: str = "auto",
    binary: str | Path | None = None,
    rule_pack: str | Path | None = None,
) -> tuple[Any, list[str]]:
    """Return ``(engine, warnings)`` honouring the ``--engine`` choice."""
    if prefer == "python":
        pack = RulePack.load(rule_pack)
        return PythonRuleEngine(pack), list(pack.warnings)
    native_error: str | None = None
    if prefer in ("auto", "native"):
        try:
            engine = NativeRuleEngine(binary=binary, rule_pack=rule_pack)
            return engine, []
        except RuleEngineError as exc:
            native_error = str(exc)
            if prefer == "native":
                raise
    pack = RulePack.load(rule_pack)
    warnings = list(pack.warnings)
    if native_error:
        warnings.append(f"native engine unavailable, using Python rules ({native_error})")
    return PythonRuleEngine(pack), warnings
