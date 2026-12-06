"""Finding identity hashes.

Two implementations exist on purpose:

* :func:`fnv1a64` - pure Python reference (matches the NASM routine bit for
  bit, including its unit-separator concatenation rule).
* :class:`HashProvider` - prefers the NASM implementation inside
  ``libams_core.so`` and falls back to Python when the shared library is not
  built (for example when running from a source checkout without ``make``).

A finding hash is ``FNV-1a64(severity + "\\x1f" + rule_id + "\\x1f" +
subject)``.  Batch scans use it to de-duplicate identical findings across
many APKs without comparing full records.
"""

from __future__ import annotations

import ctypes
from typing import Iterable

__all__ = [
    "FINDING_SEPARATOR",
    "FNV_OFFSET_BASIS",
    "FNV_PRIME",
    "HashProvider",
    "fnv1a64",
    "finding_hash",
    "finding_hash_version",
]

FNV_OFFSET_BASIS = 0xCBF29CE484222325
FNV_PRIME = 0x100000001B3
FNV_MASK = 0xFFFFFFFFFFFFFFFF
FINDING_SEPARATOR = b"\x1f"


def fnv1a64(data: bytes) -> int:
    """64 bit FNV-1a as implemented in ``c/asm/fnv1a.asm``."""
    h = FNV_OFFSET_BASIS
    for byte in data:
        h = ((h ^ byte) * FNV_PRIME) & FNV_MASK
    return h


def finding_hash(severity: str, rule_id: str, subject: str) -> int:
    """Reference implementation of the finding identity hash."""
    payload = FINDING_SEPARATOR.join(
        part.encode("utf-8") for part in (severity, rule_id, subject)
    )
    return fnv1a64(payload)


def finding_hash_hex(severity: str, rule_id: str, subject: str) -> str:
    return f"{finding_hash(severity, rule_id, subject):016x}"


def finding_hash_version() -> str:
    return "fnv1a64+us-v1"


class HashProvider:
    """Hash provider that prefers the NASM implementation via ctypes.

    >>> provider = HashProvider()
    >>> provider.source in ("asm", "python")
    True
    """

    def __init__(self, lib=None) -> None:
        self._lib = lib
        self.source = "asm" if lib is not None else "python"
        if lib is not None and not hasattr(lib, "ams_finding_hash"):
            self._lib = None
            self.source = "python"

    def hash(self, severity: str, rule_id: str, subject: str) -> int:
        if self._lib is not None:
            out = ctypes.create_string_buffer(17)
            self._lib.ams_finding_hash(
                severity.encode("utf-8"),
                rule_id.encode("utf-8"),
                subject.encode("utf-8"),
                out,
            )
            return int(out.value, 16)
        return finding_hash(severity, rule_id, subject)

    def hex(self, severity: str, rule_id: str, subject: str) -> str:
        return f"{self.hash(severity, rule_id, subject):016x}"

    def dedupe(self, findings: Iterable) -> list:
        """Drop duplicate findings (same severity/rule/subject), keep order."""
        seen: set[int] = set()
        out = []
        for finding in findings:
            key = self.hash(finding.severity, finding.rule_id, finding.subject)
            if key in seen:
                continue
            seen.add(key)
            out.append(finding)
        return out
