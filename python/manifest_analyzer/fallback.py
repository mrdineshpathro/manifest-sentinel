"""Pure Python fallbacks used when ``libams_core.so`` is not built.

The functions here produce the *same* normalized manifest model as
``ams_model_from_string`` in C, so the rule engine never needs to know
which parser ran.  They are slower (an ElementTree based build instead of
the streaming C tokenizer) but dependency free and adequate for single
manifests.

A security note: the fallback uses :mod:`xml.etree.ElementTree`, which does
not resolve external entities in modern CPython.  The C tokenizer is also
entity-safe (no DTD expansion).  Neither path runs the app or executes any
content from the manifest.
"""

from __future__ import annotations

import json
import xml.etree.ElementTree as ET
from typing import Any

from . import __version__

__all__ = ["CoreErrorFallback", "model_from_bytes", "model_from_path"]

ANDROID_NS = "http://schemas.android.com/apk/res/android"
_KEPT_ATTRS = {
    "name",
    "exported",
    "permission",
    "debuggable",
    "allowBackup",
    "usesCleartextTraffic",
    "networkSecurityConfig",
    "testOnly",
    "minSdkVersion",
    "targetSdkVersion",
    "maxSdkVersion",
    "grantUriPermissions",
    "readPermission",
    "writePermission",
    "authorities",
    "protectionLevel",
    "requestLegacyExternalStorage",
    "extractNativeLibs",
    "allowClearUserData",
    "sharedUserId",
    "process",
    "label",
    "enabled",
    "directBootAware",
    "taskAffinity",
    "launchMode",
    "parentActivityName",
}
_COMPONENT_KINDS = ("activity", "service", "receiver", "provider")


class CoreErrorFallback(RuntimeError):
    """Raised when the fallback parser cannot read the document."""


def _local(name: str) -> str:
    return name.rsplit("}", 1)[-1] if "}" in name else name.split(":")[-1]


def _known_attrs(elem: ET.Element) -> dict[str, str]:
    attrs: dict[str, str] = {}
    for key, value in elem.attrib.items():
        local = _local(key)
        if local in _KEPT_ATTRS:
            attrs[local] = value
    return attrs


def _raw_attrs(elem: ET.Element) -> dict[str, str]:
    return {_local(k): v for k, v in elem.attrib.items()}


def _intent_filters(component: ET.Element) -> list[dict[str, Any]]:
    filters: list[dict[str, Any]] = []
    for child in component:
        if _local(child.tag) != "intent-filter":
            continue
        actions = [
            child_action.get(f"{{{ANDROID_NS}}}name") or child_action.get("name")
            for child_action in child
            if _local(child_action.tag) == "action"
        ]
        categories = [
            c.get(f"{{{ANDROID_NS}}}name") or c.get("name")
            for c in child
            if _local(c.tag) == "category"
        ]
        data = [_raw_attrs(d) for d in child if _local(d.tag) == "data"]
        filters.append(
            {
                "priority": child.get(f"{{{ANDROID_NS}}}priority"),
                "auto_verify": child.get(f"{{{ANDROID_NS}}}autoVerify"),
                "actions": [a for a in actions if a is not None],
                "categories": [c for c in categories if c is not None],
                "data": data,
            }
        )
    return filters


def build_model(root: ET.Element, xml_len: int, line_count: int) -> dict:
    def find(tag: str) -> ET.Element | None:
        for child in root:
            if _local(child.tag) == tag:
                return child
        return None

    if _local(root.tag) != "manifest":
        raise CoreErrorFallback(
            "root element is not <manifest>; is this an AndroidManifest.xml?"
        )

    sdk = find("uses-sdk")
    app = find("application")

    uses_permissions = []
    permissions = []
    for child in root:
        tag = _local(child.tag)
        if tag in ("uses-permission", "uses-permission-sdk-23", "uses-permission-sdk-m"):
            uses_permissions.append(
                {
                    "name": _raw_attrs(child).get("name"),
                    "element": tag,
                    "max_sdk": _raw_attrs(child).get("maxSdkVersion"),
                }
            )
        elif tag == "permission":
            raw = _raw_attrs(child)
            permissions.append(
                {
                    "name": raw.get("name"),
                    "protection_level": raw.get("protectionLevel"),
                    "line": 0,
                }
            )

    components = []
    if app is not None:
        for child in app:
            kind = _local(child.tag)
            if kind not in _COMPONENT_KINDS:
                continue
            components.append(
                {
                    "kind": kind,
                    "name": _raw_attrs(child).get("name"),
                    "attributes": _known_attrs(child),
                    "raw_attributes": _raw_attrs(child),
                    "line": 0,
                    "intent_filters": _intent_filters(child),
                    "path_permissions": [
                        _known_attrs(p)
                        for p in child
                        if _local(p.tag) == "path-permission"
                    ],
                }
            )

    counts = {kind: 0 for kind in _COMPONENT_KINDS}
    if app is not None:
        for child in app:
            kind = _local(child.tag)
            if kind in counts:
                counts[kind] += 1

    return {
        "format": "android-manifest-model/1",
        "core": f"python-{__version__}",
        "root_element": _local(root.tag),
        "package": _raw_attrs(root).get("package"),
        "version_code": _raw_attrs(root).get("versionCode"),
        "version_name": _raw_attrs(root).get("versionName"),
        "xml_ns": root.attrib.get("xmlns:android", ANDROID_NS),
        "uses_sdk": (
            None
            if sdk is None
            else {
                "min": _raw_attrs(sdk).get("minSdkVersion"),
                "target": _raw_attrs(sdk).get("targetSdkVersion"),
            }
        ),
        "application": (
            None
            if app is None
            else {
                "attributes": _known_attrs(app),
                "raw_attributes": _raw_attrs(app),
                "line": 0,
                "activities_count": counts["activity"],
                "services_count": counts["service"],
                "receivers_count": counts["receiver"],
                "providers_count": counts["provider"],
            }
        ),
        "uses_permissions": uses_permissions,
        "permissions": permissions,
        "components": components,
        "line_count": line_count,
        "byte_count": xml_len,
        "tokenizer": "python-fallback",
    }


def model_from_bytes(xml: bytes) -> dict:
    try:
        parser = ET.XMLParser()
        # ElementTree never resolves external entities; entity declarations
        # in the internal subset are honoured but expansion bombs are not
        # (CPython limits nesting depth for nested entity definitions).
        root = ET.fromstring(xml, parser=parser)
    except ET.ParseError as exc:
        raise CoreErrorFallback(f"XML parse error: {exc}") from exc
    return build_model(root, len(xml), xml.count(b"\n") + (0 if xml.endswith(b"\n") else 1))


def model_from_path(path: str) -> dict:
    with open(path, "rb") as fh:
        data = fh.read()
    if data[:4] == b"\x03\x00\x08\x00":
        raise CoreErrorFallback(
            "binary (AXML) manifest detected - pass the APK path instead so "
            "it can be decoded with aapt2"
        )
    return model_from_bytes(data)


def dumps(model: dict) -> str:
    return json.dumps(model, ensure_ascii=False, separators=(",", ":"))
