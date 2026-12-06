"""Manifest acquisition and the end-to-end scan pipeline.

Inputs accepted by :func:`prepare_target`:

* ``AndroidManifest.xml`` (plain text XML)
* an ``.apk`` / ``.aab`` / ``.xapk`` archive - the manifest is extracted with
  :mod:`zipfile` and, when available, decoded with ``aapt2 dump xmltree``
* a directory produced by ``apktool d`` or ``aapt2 dump xmltree`` output
  (``*.txt``) - ``--aapt-output`` lets the caller point at either

Only read-only operations are performed: files are read, archives are
opened in memory, and a temporary directory is used when aapt2 needs a file
path.  The APK is never installed, dexed or executed.
"""

from __future__ import annotations

import datetime as _dt
import hashlib
import json
import os
import re
import shutil
import subprocess
import tempfile
import time
import zipfile
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from .core import CoreError, load_core
from .fallback import CoreErrorFallback, model_from_bytes
from .rules import load_engine
from .severity import ScanResult

__all__ = [
    "AaptError",
    "PreparedTarget",
    "analyze_source",
    "find_aapt2",
    "parse_aapt_xmltree",
    "prepare_target",
]

_MANIFEST_NAMES = ("AndroidManifest.xml",)
_APK_SUFFIXES = {".apk", ".aab", ".xapk", ".apks", ".zip"}
_BINARY_XML_MAGIC = b"\x03\x00\x08\x00"


class AaptError(RuntimeError):
    pass


# ---------------------------------------------------------------------------
# aapt2 helpers
# ---------------------------------------------------------------------------
def find_aapt2() -> str | None:
    """Locate aapt2: $AAPT2, then PATH, then common Android SDK locations."""
    env = os.environ.get("AAPT2")
    if env and Path(env).is_file():
        return env
    on_path = shutil.which("aapt2")
    if on_path:
        return on_path
    candidates: list[Path] = []
    for root in (
        os.environ.get("ANDROID_HOME"),
        os.environ.get("ANDROID_SDK_ROOT"),
        str(Path.home() / "Android" / "Sdk"),
    ):
        if not root:
            continue
        build_tools = Path(root) / "build-tools"
        if build_tools.is_dir():
            for version in sorted(build_tools.iterdir(), reverse=True):
                candidate = version / "aapt2"
                if candidate.is_file():
                    candidates.append(candidate)
    return str(candidates[0]) if candidates else None


def parse_aapt_xmltree(text: str) -> bytes:
    """Convert ``aapt2 dump xmltree`` output back into an equivalent XML doc.

    Example line::

        E: manifest (line=2)
          A: http://schemas.android.com/apk/res/android:versionCode(0x0101021b)=7 (type 0x10)

    The reconstruction is lossy by design (only what the analyzer needs), but
    it keeps element structure, android: attributes and line numbers.
    """
    root: list[dict[str, Any]] = []
    stack: list[dict[str, Any]] = []
    element_re = re.compile(r"^(?P<indent>\s*)E: (?P<name>[^\s(]+)")
    # Aapt prints attributes in several dialects:
    #   A: android:debuggable(0x0101000f)=true (type 0x12)
    #   A: http://schemas.android.com/apk/res/android:debuggable(0x0101000f)=true
    #   A: (0x01010003)="android.permission.CAMERA"      (name by resource id)
    #   A: package="com.example"                          (plain attribute)
    attr_re = re.compile(
        r"^(?P<indent>\s*)A: (?P<head>[^=]+?)"
        r"(?:\((?P<resid>0x[0-9a-fA-F]+)\))?=(?P<value>.*?)(?: \(type .*\))?$"
    )
    package_match = _AAPT_PACKAGE_RE.search(text)
    if package_match:
        # aapt prints the package attributes before the element tree; fold them
        # back onto <manifest> so the model keeps package/version information.
        root_package = {
            "package": package_match.group("package") or "",
            "versionCode": package_match.group("code") or "",
            "versionName": package_match.group("name") or "",
        }
    else:
        root_package = {}

    for raw_line in text.splitlines():
        element_match = element_re.match(raw_line)
        if element_match:
            # aapt2 indents siblings equally, so pop until the parent is
            # shallower than this element.  Without this the tree comes out
            # as one deep chain and every component ends up nested inside
            # the previous one.
            depth = len(element_match.group("indent"))
            while stack and stack[-1]["_indent"] >= depth:
                stack.pop()
            node = {
                "tag": element_match.group("name"),
                "attrs": {},
                "children": [],
                "_indent": depth,
            }
            if stack:
                stack[-1]["children"].append(node)
            else:
                root.append(node)
            stack.append(node)
            continue
        attr_match = attr_re.match(raw_line)
        if attr_match and stack:
            head = attr_match.group("head").strip()
            resid = (attr_match.group("resid") or "").lower()
            # Headless dialects ("A: (0x01010003)=...") leave only the
            # resource id, which _RESOURCE_ID_ATTRS translates.  When the head
            # is a resource id the regex cannot fill the named group (the
            # trailing "=..." would swallow it), so look inside the head.
            if head.startswith("("):
                head_id = head.strip("()").lower()
                head = ""
                resid = head_id or resid
            # Keep only the final segment: drops "android:" and the long
            # "http://schemas.android.com/apk/res/android:" prefix alike.
            name = head.rsplit(":", 1)[-1].strip() if head else ""
            if not name:
                name = _RESOURCE_ID_ATTRS.get(resid, "")
            if not name:
                continue
            value = attr_match.group("value").strip()
            if len(value) >= 2 and value[0] == value[-1] == '"':
                value = value[1:-1]
            key = ("android:" + name) if name in _ANDROID_ATTRS else name
            stack[-1]["attrs"][key] = _xml_escape_attr(value)
    if not root:
        raise AaptError("aapt2 output contained no elements")

    def render(node: dict[str, Any], indent: int, out: list[str]) -> None:
        pad = "  " * indent
        attrs = "".join(f' {k}="{v}"' for k, v in node["attrs"].items())
        if not node["children"]:
            out.append(f"{pad}<{node['tag']}{attrs}/>")
            return
        out.append(f"{pad}<{node['tag']}{attrs}>")
        for child in node["children"]:
            render(child, indent + 1, out)
        out.append(f"{pad}</{node['tag']}>")

    if root[0]["tag"] == "manifest":
        for key, value in root_package.items():
            if value and key not in root[0]["attrs"]:
                root[0]["attrs"][key] = _xml_escape_attr(value)
    lines = ['<?xml version="1.0" encoding="utf-8"?>']
    if root[0]["tag"] == "manifest":
        render(root[0], 0, lines)
    else:
        # A dump that starts below <manifest>: wrap it so the model builder
        # always sees a manifest root.
        lines.append('<manifest xmlns:android="http://schemas.android.com/apk/res/android">')
        for node in root:
            render(node, 1, lines)
        lines.append("</manifest>")
    return ("\n".join(lines) + "\n").encode("utf-8")


# Frameworks resource ids for the attributes the analyzer needs.  aapt2
# prints "A: (0x01010003)=..." without the attribute name when the manifest
# only carries the resource id.
_AAPT_PACKAGE_RE = re.compile(
    r"^package:\s*(?:name=['\"]?(?P<package>[A-Za-z0-9_.]+)['\"]?)?"
    r"(?:.*?versionCode=['\"]?(?P<code>[0-9]+)['\"]?)?"
    r"(?:.*?versionName=['\"](?P<name>[^'\"]+)['\"])?",
    re.MULTILINE,
)

_RESOURCE_ID_ATTRS = {
    "0x01010003": "name",
    "0x01010006": "permission",
    "0x01010007": "readPermission",
    "0x01010008": "writePermission",
    "0x01010009": "protectionLevel",
    "0x0101000b": "grantUriPermissions",
    "0x0101000f": "debuggable",
    "0x01010010": "exported",
    "0x01010018": "authorities",
    "0x0101020c": "minSdkVersion",
    "0x01010270": "targetSdkVersion",
    "0x01010271": "maxSdkVersion",
    "0x01010272": "testOnly",
    "0x01010280": "allowBackup",
    "0x010104ec": "usesCleartextTraffic",
    "0x01010527": "networkSecurityConfig",
}

_ANDROID_ATTRS = {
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
    "exported",
    "permission",
    "name",
    "label",
    "enabled",
    "priority",
    "autoVerify",
    "scheme",
    "host",
    "path",
    "pathPrefix",
    "mimeType",
    "process",
    "requestLegacyExternalStorage",
    "extractNativeLibs",
    "sharedUserId",
    "allowClearUserData",
    "directBootAware",
    "taskAffinity",
    "launchMode",
    "parentActivityName",
}


def _xml_escape_attr(value: str) -> str:
    return (
        value.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def _decode_with_aapt(aapt2: str, binary_manifest: bytes, label: str) -> bytes:
    with tempfile.TemporaryDirectory(prefix="ams-") as tmp:
        manifest_path = Path(tmp) / "AndroidManifest.xml"
        manifest_path.write_bytes(binary_manifest)
        proc = subprocess.run(
            [aapt2, "dump", "xmltree", str(manifest_path)],
            capture_output=True,
            text=True,
            timeout=120,
            check=False,
        )
    if proc.returncode != 0:
        raise AaptError(
            f"aapt2 failed for {label}: {proc.stderr.strip() or proc.stdout.strip()}"
        )
    return parse_aapt_xmltree(proc.stdout)


# ---------------------------------------------------------------------------
# Target preparation
# ---------------------------------------------------------------------------
@dataclass
class PreparedTarget:
    """Result of opening a manifest, APK or aapt2 output."""

    xml: bytes
    display_name: str
    source_kind: str  # "xml" | "apk" | "aapt2"
    warnings: list[str] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)
    tempdir: str | None = None

    def cleanup(self) -> None:
        if self.tempdir and os.path.isdir(self.tempdir):
            shutil.rmtree(self.tempdir, ignore_errors=True)
            self.tempdir = None


def _extract_manifest_from_archive(
    archive: Path, warnings: list[str]
) -> tuple[bytes, dict[str, Any]]:
    metadata: dict[str, Any] = {"archive": archive.name}
    with zipfile.ZipFile(archive) as zf:
        names = zf.namelist()
        metadata["entries"] = len(names)
        nested = [n for n in names if n.lower().endswith((".apk", ".apk.x"))]
        if "AndroidManifest.xml" not in names and nested:
            # xapk / apks bundle: analyse the base APK
            base = next(
                (n for n in nested if "base" in n.lower()),
                nested[0],
            )
            metadata["nested_apk"] = base
            data = zf.read(base)
            import io

            with zipfile.ZipFile(io.BytesIO(data)) as inner:
                return inner.read("AndroidManifest.xml"), metadata
        try:
            return zf.read("AndroidManifest.xml"), metadata
        except KeyError as exc:
            raise AaptError(
                f"{archive} does not contain AndroidManifest.xml"
            ) from exc


def prepare_target(
    target: str | Path,
    *,
    aapt_output: str | Path | None = None,
    allow_aapt: bool = True,
    verbose: bool = False,
) -> PreparedTarget:
    """Load and (if needed) decode the manifest behind ``target``."""
    path = Path(target)
    warnings: list[str] = []
    if not path.exists():
        raise FileNotFoundError(f"no such file or directory: {path}")

    if aapt_output is not None:
        text = Path(aapt_output).read_text(encoding="utf-8", errors="replace")
        return PreparedTarget(
            xml=parse_aapt_xmltree(text),
            display_name=path.name,
            source_kind="aapt2",
            warnings=warnings,
            metadata={"aapt_output": str(aapt_output)},
        )

    if path.is_dir():
        manifest = path / "AndroidManifest.xml"
        if manifest.is_file():
            return PreparedTarget(
                xml=manifest.read_bytes(),
                display_name=str(path),
                source_kind="xml",
                warnings=warnings,
                metadata={"directory": str(path)},
            )
        txt = sorted(path.glob("*.txt"))
        if txt:
            text = txt[0].read_text(encoding="utf-8", errors="replace")
            return PreparedTarget(
                xml=parse_aapt_xmltree(text),
                display_name=str(path),
                source_kind="aapt2",
                warnings=warnings,
                metadata={"aapt_output": str(txt[0])},
            )
        raise AaptError(
            f"{path} contains neither AndroidManifest.xml nor aapt2 output"
        )

    if path.suffix.lower() in _APK_SUFFIXES:
        data, metadata = _extract_manifest_from_archive(path, warnings)
        return _finish_archive(path, data, metadata, warnings, allow_aapt, verbose)

    data = path.read_bytes()
    if data[:4] == _BINARY_XML_MAGIC:
        warnings.append(
            "input is a binary (AXML) manifest; decoding with aapt2"
        )
        return _finish_archive(
            path, data, {"binary": True}, warnings, allow_aapt, verbose
        )
    return PreparedTarget(
        xml=data,
        display_name=path.name,
        source_kind="xml",
        warnings=warnings,
        metadata={"path": str(path)},
    )


def _finish_archive(
    path: Path,
    data: bytes,
    metadata: dict[str, Any],
    warnings: list[str],
    allow_aapt: bool,
    verbose: bool,
) -> PreparedTarget:
    metadata["apk_sha256"] = hashlib.sha256(path.read_bytes()).hexdigest()
    metadata["manifest_sha256"] = hashlib.sha256(data).hexdigest()
    if data[:4] != _BINARY_XML_MAGIC:
        return PreparedTarget(
            xml=data,
            display_name=path.name,
            source_kind="apk",
            warnings=warnings,
            metadata=metadata,
        )
    aapt2 = find_aapt2() if allow_aapt else None
    if aapt2 is None:
        raise AaptError(
            "binary manifest requires aapt2 to decode but none was found; "
            "install android-sdk-build-tools or set $AAPT2"
        )
    if verbose:
        warnings.append(f"decoded AXML with {aapt2}")
    xml = _decode_with_aapt(aapt2, data, path.name)
    metadata["aapt2"] = aapt2
    return PreparedTarget(
        xml=xml,
        display_name=path.name,
        source_kind="apk",
        warnings=warnings,
        metadata=metadata,
    )


# ---------------------------------------------------------------------------
# Model building
# ---------------------------------------------------------------------------
def _build_model(xml: bytes, core, warnings: list[str]) -> tuple[dict, str]:
    if core is not None:
        try:
            model = core.model_from_string(xml)
            return model, "c"
        except CoreError as exc:
            warnings.append(f"C tokenizer rejected the document ({exc}); retrying with ElementTree")
    try:
        return model_from_bytes(xml), "python"
    except CoreErrorFallback as exc:
        raise AaptError(str(exc)) from exc


# ---------------------------------------------------------------------------
# Public pipeline
# ---------------------------------------------------------------------------
def analyze_source(
    target: str | Path,
    *,
    rule_pack: str | Path | None = None,
    engine_preference: str = "auto",
    min_sdk_threshold: int | None = None,
    dangerous_permission_multiplier: float | None = None,
    report_info: bool = True,
    aapt_output: str | Path | None = None,
    allow_aapt: bool = True,
    verbose: bool = False,
) -> ScanResult:
    """Run the full pipeline (prepare -> model -> rules -> ScanResult)."""
    started = time.monotonic()
    prepared = prepare_target(
        target, aapt_output=aapt_output, allow_aapt=allow_aapt, verbose=verbose
    )
    warnings = list(prepared.warnings)
    try:
        core = load_core(verbose=verbose)
        model, tokenizer = _build_model(prepared.xml, core, warnings)
        config = {
            "min_sdk_threshold": min_sdk_threshold,
            "dangerous_permission_multiplier": dangerous_permission_multiplier,
            "report_info": report_info,
        }
        engine, engine_warnings = load_engine(
            prefer=engine_preference, rule_pack=rule_pack
        )
        warnings.extend(engine_warnings)
        if getattr(engine, "pack", None) is not None:
            rule_pack_info = {
                "rule_pack_version": engine.pack.version,
                "rules_loaded": len(engine.pack.rules),
            }
        else:
            rule_pack_info = {
                "rule_pack_version": "1.0.0",
                "rules_loaded": _count_native_rules(engine),
            }
        findings = engine.evaluate(model, config)
        if getattr(engine, "warnings", None):
            warnings.extend(engine.warnings)
        elapsed = int((time.monotonic() - started) * 1000)
        finished = _dt.datetime.now(_dt.timezone.utc).isoformat(timespec="seconds")
        metadata = dict(prepared.metadata)
        metadata.update(rule_pack_info)
        metadata.update(
            {
                "tokenizer": tokenizer,
                "rule_engine": getattr(engine, "name", "python"),
                "model_digest": hashlib.sha256(
                    json.dumps(model, sort_keys=True).encode()
                ).hexdigest()[:16],
                "source_kind": prepared.source_kind,
                "manifest_sha256": hashlib.sha256(prepared.xml).hexdigest(),
                "target_sha256": metadata.get(
                    "apk_sha256",
                    hashlib.sha256(prepared.xml).hexdigest(),
                ),
                "tokens": _token_count(core, prepared.xml, tokenizer),
            }
        )
        return ScanResult(
            target=str(target),
            package=model.get("package"),
            version_code=model.get("version_code"),
            version_name=model.get("version_name"),
            findings=findings,
            model=model,
            warnings=warnings,
            metadata=metadata,
            started_at=finished,
            finished_at=finished,
            duration_ms=elapsed,
        )
    finally:
        prepared.cleanup()


def _count_native_rules(engine) -> int:
    try:
        proc = subprocess.run(
            [str(engine.binary), "--rules", str(engine.rule_pack), "--list-rules"],
            capture_output=True,
            text=True,
            timeout=15,
            check=False,
        )
        return len([line for line in proc.stdout.splitlines() if line.strip()])
    except (OSError, subprocess.SubprocessError, AttributeError):
        return 0


def _token_count(core, xml: bytes, tokenizer: str) -> int:
    if tokenizer != "c" or core is None:
        return 0
    try:
        return len(core.tokenize(xml))
    except CoreError:
        return 0
