"""ctypes bridge to the C core (``libams_core.so``).

The library is located in this order:

1. ``$AMS_CORE_LIB`` (explicit override, used by packaging and tests)
2. ``<repo>/build/libams_core.so`` (result of ``make`` at the repo root)
3. ``<repo>/c/build/libams_core.so`` (result of ``make -C c``)
4. the system loader path (``ctypes.util.find_library("ams_core")``)
5. a platform specific extension (``.dylib`` / ``.dll``)

When no library is found the analyzer keeps working with the pure Python
fallbacks (see :mod:`manifest_analyzer.fallback`).  The status is exposed as
:data:`CORE_STATUS` so reports can state which parser ran.
"""

from __future__ import annotations

import ctypes
import json
import os
import platform
import sys
from pathlib import Path
from typing import Any

from . import __version__

__all__ = ["CORE_STATUS", "CORE_VERSION", "CoreError", "CoreLibrary", "load_core"]

REPO_ROOT = Path(__file__).resolve().parents[2]

CORE_STATUS = "missing"  # "loaded" | "fallback" | "missing"
CORE_VERSION = "n/a"
CORE_PATH: str | None = None

_CANDIDATE_NAMES = {
    "Linux": ["libams_core.so"],
    "Darwin": ["libams_core.dylib"],
    "Windows": ["ams_core.dll", "libams_core.dll"],
}


class CoreError(RuntimeError):
    """Raised when the C core rejects an input or fails to load."""

    def __init__(self, message: str, status: int = 2) -> None:
        super().__init__(message)
        self.status = status


def _candidate_paths() -> list[Path]:
    names = _CANDIDATE_NAMES.get(platform.system(), ["libams_core.so"])
    candidates: list[Path] = []
    env = os.environ.get("AMS_CORE_LIB")
    if env:
        candidates.append(Path(env))
    for base in (REPO_ROOT / "build", REPO_ROOT / "c" / "build"):
        for name in names:
            candidates.append(base / name)
    return candidates


class CoreLibrary:
    """Thin, typed wrapper around the exported C functions."""

    def __init__(self, path: Path) -> None:
        self.path = str(path)
        self.lib = ctypes.CDLL(self.path)
        self._bind()
        self.version = self.lib.ams_core_version().decode("utf-8")

    def _bind(self) -> None:
        lib = self.lib
        lib.ams_core_version.restype = ctypes.c_char_p
        lib.ams_core_version.argtypes = []

        lib.ams_alloc.restype = ctypes.c_void_p
        lib.ams_alloc.argtypes = [ctypes.c_size_t]

        lib.ams_free.restype = None
        lib.ams_free.argtypes = [ctypes.c_void_p]

        lib.ams_banner_print.restype = ctypes.c_int
        lib.ams_banner_print.argtypes = [ctypes.c_void_p]  # FILE* (NULL = stdout)

        lib.ams_fnv1a64.restype = ctypes.c_uint64
        lib.ams_fnv1a64.argtypes = [ctypes.c_char_p, ctypes.c_size_t]

        lib.ams_finding_hash.restype = None
        lib.ams_finding_hash.argtypes = [
            ctypes.c_char_p,
            ctypes.c_char_p,
            ctypes.c_char_p,
            ctypes.c_char_p,
        ]

        lib.ams_finding_hash64.restype = ctypes.c_uint64
        lib.ams_finding_hash64.argtypes = [
            ctypes.c_char_p,
            ctypes.c_char_p,
            ctypes.c_char_p,
        ]

        lib.ams_model_from_file.restype = ctypes.c_int
        lib.ams_model_from_file.argtypes = [
            ctypes.c_char_p,
            ctypes.POINTER(ctypes.c_void_p),
            ctypes.POINTER(ctypes.c_void_p),
        ]

        lib.ams_model_from_string.restype = ctypes.c_int
        lib.ams_model_from_string.argtypes = [
            ctypes.c_char_p,
            ctypes.c_size_t,
            ctypes.POINTER(ctypes.c_void_p),
            ctypes.POINTER(ctypes.c_void_p),
        ]

        lib.ams_tokenize_string.restype = ctypes.c_int
        lib.ams_tokenize_string.argtypes = [
            ctypes.c_char_p,
            ctypes.c_size_t,
            ctypes.POINTER(ctypes.c_void_p),
            ctypes.POINTER(ctypes.c_void_p),
        ]

    # -- helpers -----------------------------------------------------
    def _take_string(self, pointer: ctypes.c_void_p) -> str:
        if not pointer.value:
            return ""
        try:
            return ctypes.string_at(pointer).decode("utf-8", "replace")
        finally:
            self.lib.ams_free(pointer)

    def _consume(self, rc: int, out: ctypes.c_void_p, err: ctypes.c_void_p) -> Any:
        message = self._take_string(err)
        if rc != 0:
            raise CoreError(message or f"C core error {rc}", status=rc)
        payload = self._take_string(out)
        return json.loads(payload)

    # -- public API --------------------------------------------------
    def model_from_string(self, xml: bytes) -> dict:
        out = ctypes.c_void_p()
        err = ctypes.c_void_p()
        rc = self.lib.ams_model_from_string(
            xml, len(xml), ctypes.byref(out), ctypes.byref(err)
        )
        return self._consume(rc, out, err)

    def model_from_file(self, path: str | Path) -> dict:
        out = ctypes.c_void_p()
        err = ctypes.c_void_p()
        rc = self.lib.ams_model_from_file(
            str(path).encode("utf-8"), ctypes.byref(out), ctypes.byref(err)
        )
        return self._consume(rc, out, err)

    def tokenize(self, xml: bytes) -> list:
        out = ctypes.c_void_p()
        err = ctypes.c_void_p()
        rc = self.lib.ams_tokenize_string(
            xml, len(xml), ctypes.byref(out), ctypes.byref(err)
        )
        return self._consume(rc, out, err)

    def fnv1a64(self, data: bytes) -> int:
        return int(self.lib.ams_fnv1a64(data, len(data)))

    def finding_hash(self, severity: str, rule_id: str, subject: str) -> int:
        out = ctypes.create_string_buffer(17)
        self.lib.ams_finding_hash(
            severity.encode("utf-8"),
            rule_id.encode("utf-8"),
            subject.encode("utf-8"),
            out,
        )
        return int(out.value, 16)

    def print_banner(self, stream=None) -> None:
        stream = stream if stream is not None else sys.stdout
        # libc stdio and Python's sys.stdout are different buffers; flush
        # Python first so ordering is preserved when both are used.
        stream.flush()
        self.lib.ams_banner_print(ctypes.c_void_p(0))
        _flush_c_stdio()


def _flush_c_stdio() -> None:
    try:
        libc = ctypes.CDLL(None)
        libc.fflush(None)
    except OSError:  # pragma: no cover - exotic platforms
        pass


def load_core(verbose: bool = False) -> CoreLibrary | None:
    """Locate and load the shared library; updates the module status globals."""
    global CORE_STATUS, CORE_VERSION, CORE_PATH
    errors: list[str] = []
    for candidate in _candidate_paths():
        if not candidate.is_file():
            continue
        try:
            core = CoreLibrary(candidate)
        except (OSError, AttributeError) as exc:  # ABI or dlopen problems
            errors.append(f"{candidate}: {exc}")
            continue
        CORE_STATUS = "loaded"
        CORE_VERSION = core.version
        CORE_PATH = core.path
        if verbose:
            print(
                f"[core] loaded C analyzer {CORE_VERSION} from {CORE_PATH}",
                file=sys.stderr,
            )
        return core
    CORE_STATUS = "fallback"
    CORE_VERSION = f"python-{__version__}"
    CORE_PATH = None
    if verbose:
        for message in errors:
            print(f"[core] {message}", file=sys.stderr)
        print("[core] C library not found, using the Python fallback", file=sys.stderr)
    return None
