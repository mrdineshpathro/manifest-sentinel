"""Severity model, CWE table and finding dataclasses.

The rule engine (C++) emits JSON findings; :class:`Finding` is the Python
view of one finding and owns the textual fix/description fallbacks.
"""

from __future__ import annotations

import dataclasses
import enum
import hashlib
import json
from typing import Any

from . import VERSION as TOOL_VERSION

__all__ = [
    "Severity",
    "SEVERITY_ORDER",
    "CWE_CATALOG",
    "Finding",
    "ScanResult",
    "worst_severity",
]


class Severity(str, enum.Enum):
    CRITICAL = "Critical"
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"
    INFO = "Info"

    @classmethod
    def parse(cls, value: str) -> "Severity":
        for member in cls:
            if member.value.lower() == str(value).strip().lower():
                return member
        raise ValueError(f"unknown severity: {value!r}")

    @property
    def colour(self) -> str:
        return {
            Severity.CRITICAL: "\033[1;38;5;196m",
            Severity.HIGH: "\033[1;38;5;208m",
            Severity.MEDIUM: "\033[38;5;220m",
            Severity.LOW: "\033[38;5;81m",
            Severity.INFO: "\033[38;5;245m",
        }[self]

    @property
    def weight(self) -> int:
        return SEVERITY_ORDER[self]


SEVERITY_ORDER = {
    Severity.CRITICAL: 5,
    Severity.HIGH: 4,
    Severity.MEDIUM: 3,
    Severity.LOW: 2,
    Severity.INFO: 1,
}


def worst_severity(findings: list["Finding"]) -> Severity | None:
    if not findings:
        return None
    return max((f.severity for f in findings), key=lambda s: s.weight)


#: CWE references used by the default rule pack.  Kept in Python so reports
#: can render the title even when the rule pack only ships the id.
CWE_CATALOG: dict[str, dict[str, str]] = {
    "CWE-489": {
        "name": "Active Debug Code",
        "url": "https://cwe.mitre.org/data/definitions/489.html",
    },
    "CWE-312": {
        "name": "Cleartext Storage of Sensitive Information",
        "url": "https://cwe.mitre.org/data/definitions/312.html",
    },
    "CWE-530": {
        "name": "Exposure of Backup File to an Unauthorized Control Sphere",
        "url": "https://cwe.mitre.org/data/definitions/530.html",
    },
    "CWE-926": {
        "name": "Improper Export of Android Application Components",
        "url": "https://cwe.mitre.org/data/definitions/926.html",
    },
    "CWE-319": {
        "name": "Cleartext Transmission of Sensitive Information",
        "url": "https://cwe.mitre.org/data/definitions/319.html",
    },
    "CWE-1188": {
        "name": "Insecure Default Initialization of Resource",
        "url": "https://cwe.mitre.org/data/definitions/1188.html",
    },
    "CWE-250": {
        "name": "Execution with Unnecessary Privileges",
        "url": "https://cwe.mitre.org/data/definitions/250.html",
    },
    "CWE-1104": {
        "name": "Use of Unmaintained Third Party Components",
        "url": "https://cwe.mitre.org/data/definitions/1104.html",
    },
    "CWE-927": {
        "name": "Use of Implicit Intent for Sensitive Communication",
        "url": "https://cwe.mitre.org/data/definitions/927.html",
    },
    "CWE-284": {
        "name": "Improper Access Control",
        "url": "https://cwe.mitre.org/data/definitions/284.html",
    },
    "CWE-732": {
        "name": "Incorrect Permission Assignment for Critical Resource",
        "url": "https://cwe.mitre.org/data/definitions/732.html",
    },
    "CWE-215": {
        "name": "Insertion of Sensitive Information Into Debugging Code",
        "url": "https://cwe.mitre.org/data/definitions/215.html",
    },
    "CWE-276": {
        "name": "Incorrect Default Permissions",
        "url": "https://cwe.mitre.org/data/definitions/276.html",
    },
    "CWE-470": {
        "name": "Use of Externally-Controlled Input to Select Classes or Code",
        "url": "https://cwe.mitre.org/data/definitions/470.html",
    },
}


def cwe_url(cwe_id: str) -> str:
    info = CWE_CATALOG.get(cwe_id)
    if info:
        return info["url"]
    digits = "".join(ch for ch in cwe_id if ch.isdigit())
    return f"https://cwe.mitre.org/data/definitions/{digits}.html"


@dataclasses.dataclass(frozen=True, slots=True)
class Finding:
    """One security finding."""

    rule_id: str
    title: str
    severity: Severity
    description: str
    recommendation: str
    cwe: str
    subject: str = "manifest"
    evidence: str = ""
    reference: str = ""
    location: str = ""
    hash: str = ""

    def __post_init__(self) -> None:
        if not self.hash:
            from .hashutil import finding_hash_hex

            object.__setattr__(
                self,
                "hash",
                finding_hash_hex(self.severity.value, self.rule_id, self.subject),
            )

    def to_dict(self) -> dict[str, Any]:
        return {
            "rule_id": self.rule_id,
            "title": self.title,
            "severity": self.severity.value,
            "description": self.description,
            "recommendation": self.recommendation,
            "cwe": self.cwe,
            "cwe_url": cwe_url(self.cwe),
            "cwe_name": CWE_CATALOG.get(self.cwe, {}).get("name", ""),
            "subject": self.subject,
            "evidence": self.evidence,
            "reference": self.reference,
            "location": self.location,
            "hash": self.hash,
        }

    @classmethod
    def from_dict(cls, payload: dict[str, Any]) -> "Finding":
        return cls(
            rule_id=payload["rule_id"],
            title=payload.get("title", payload["rule_id"]),
            severity=Severity.parse(payload["severity"]),
            description=payload.get("description", ""),
            recommendation=payload.get("recommendation", ""),
            cwe=payload.get("cwe", ""),
            subject=payload.get("subject", "manifest"),
            evidence=payload.get("evidence", ""),
            reference=payload.get("reference", ""),
            location=payload.get("location", ""),
            hash=payload.get("hash", ""),
        )


@dataclasses.dataclass
class ScanResult:
    """Everything the reporters need about one scanned artifact."""

    target: str
    package: str | None
    version_code: str | None
    version_name: str | None
    findings: list[Finding]
    model: dict[str, Any] | None = None
    warnings: list[str] = dataclasses.field(default_factory=list)
    metadata: dict[str, Any] = dataclasses.field(default_factory=dict)
    started_at: str = ""
    finished_at: str = ""
    duration_ms: int = 0

    @property
    def exit_code(self) -> int:
        return 1 if self.findings else 0

    def counts(self) -> dict[str, int]:
        counts = {s.value: 0 for s in Severity}
        for finding in self.findings:
            counts[finding.severity.value] += 1
        return counts

    def sort_key(self) -> Any:
        return (-worst_severity(self.findings).weight if self.findings else 0, self.target)

    def model_digest(self) -> str:
        if not self.model:
            return ""
        payload = json.dumps(self.model, sort_keys=True).encode("utf-8")
        return hashlib.sha256(payload).hexdigest()[:16]

    def to_dict(self) -> dict[str, Any]:
        return {
            "tool": "android-manifest-analyzer",
            "version": TOOL_VERSION,
            "target": self.target,
            "package": self.package,
            "version_code": self.version_code,
            "version_name": self.version_name,
            "started_at": self.started_at,
            "finished_at": self.finished_at,
            "duration_ms": self.duration_ms,
            "exit_code": self.exit_code,
            "counts": self.counts(),
            "findings": [f.to_dict() for f in self.findings],
            "warnings": self.warnings,
            "metadata": self.metadata,
        }
