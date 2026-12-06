"""Shared helpers for the Python test suite."""

from __future__ import annotations

import os
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
PYTHON_DIR = REPO_ROOT / "python"
SAMPLES = REPO_ROOT / "samples"
FIXTURES = REPO_ROOT / "tests" / "fixtures"
RULES = REPO_ROOT / "rules" / "rules.json"
BUILD = REPO_ROOT / "build"

VULNERABLE = SAMPLES / "vulnerable-manifest.xml"
CLEAN = SAMPLES / "clean-manifest.xml"
SAMPLE_REPORT = FIXTURES / "report-sample.json"

if str(PYTHON_DIR) not in sys.path:
    sys.path.insert(0, str(PYTHON_DIR))

# Allow `python3 -m unittest ...` from the repository root and direct
# `python3 python/tests/test_x.py` runs alike.
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))


def has_native_core() -> bool:
    """True when build/libams_core.so can be loaded."""
    from manifest_analyzer.core import load_core

    return load_core() is not None


def has_native_engine() -> bool:
    return (BUILD / "rule_engine").is_file()


def run_cli(*args: str, env: dict[str, str] | None = None):
    """Run ``python/manifest-analyzer`` in-process, returning (rc, stdout).

    stdout *and* stderr are captured and discarded, so test output stays quiet
    even for commands that print reports (``--format json``) or banner text.
    """
    import contextlib
    import io

    from manifest_analyzer.cli import main

    buffer = io.StringIO()
    old_env = dict(os.environ)
    if env:
        os.environ.update(env)
    try:
        with contextlib.redirect_stdout(buffer), contextlib.redirect_stderr(io.StringIO()):
            code = main(list(args))
    finally:
        os.environ.clear()
        os.environ.update(old_env)
    return code, buffer.getvalue()


def skip_without_native_core(test: unittest.TestCase) -> None:
    if not has_native_core():
        test.skipTest("build/libams_core.so not built (run make)")


def assert_lists_equal(test: unittest.TestCase, left, right, label: str) -> None:
    """Compare two finding lists by (rule_id, subject, severity) tuples."""
    def key(finding):
        severity = getattr(finding.severity, "value", finding.severity)
        return (finding.rule_id, finding.subject, severity)

    left_keys = sorted(key(f) for f in left)
    right_keys = sorted(key(f) for f in right)
    if left_keys != right_keys:
        only_left = [k for k in left_keys if k not in right_keys]
        only_right = [k for k in right_keys if k not in left_keys]
        test.fail(
            f"{label}: findings differ\n"
            f"  only in left  ({len(left)}): {only_left[:8]}\n"
            f"  only in right ({len(right)}): {only_right[:8]}"
        )
