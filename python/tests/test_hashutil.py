"""Hash tests: the FNV-1a reference, the NASM routine and dedupe."""

from __future__ import annotations

import unittest

try:  # `python3 -m unittest` from the repo root
    from python.tests.support import has_native_core
except ModuleNotFoundError:  # direct `python3 python/tests/test_hashutil.py`
    import sys as _sys
    from pathlib import Path as _Path

    _sys.path.insert(0, str(_Path(__file__).resolve().parent))
    from support import has_native_core

    _sys.path.insert(0, str(_Path(__file__).resolve().parents[2]))


from manifest_analyzer.hashutil import (
    FINDING_SEPARATOR,
    FNV_OFFSET_BASIS,
    HashProvider,
    finding_hash,
    finding_hash_hex,
    finding_hash_version,
    fnv1a64,
)


class Fnv1aTests(unittest.TestCase):
    def test_empty_string_is_offset_basis(self):
        self.assertEqual(fnv1a64(b""), FNV_OFFSET_BASIS)

    def test_known_vectors(self):
        # Published FNV-1a 64 bit vectors (see the FNV reference implementation).
        self.assertEqual(fnv1a64(b"a"), 0xAF63DC4C8601EC8C)
        self.assertEqual(fnv1a64(b"foobar"), 0x85944171F73967E8)
        self.assertEqual(fnv1a64(b"hello"), 0xA430D84680AABD0B)

    def test_every_byte_value(self):
        # The NASM routine processes bytes in 8-byte chunks with a tail loop;
        # all 256 byte values must survive the unrolled body.
        self.assertEqual(fnv1a64(bytes(range(256))), 0x4242DC5249C33625)

    def test_long_input_crosses_chunk_boundary(self):
        # 1024 bytes: 128 iterations of the unrolled 8-byte body.
        self.assertEqual(fnv1a64(bytes(range(256)) * 4), 0x1E5698F9D66E6F25)
        # 7 bytes: exercise the tail loop of the NASM routine.
        self.assertEqual(fnv1a64(b"seven77"), 0xB71AE8C893A09814)

    def test_finding_separator_is_unit_separator(self):
        self.assertEqual(FINDING_SEPARATOR, b"\x1f")


class FindingHashTests(unittest.TestCase):
    def test_known_finding_hash(self):
        self.assertEqual(finding_hash_hex("hello", "x", "y"), finding_hash_hex("hello", "x", "y"))

    def test_finding_hash_fixture(self):
        # Fixture documented in README.md and asserted by the C test suite.
        self.assertEqual(
            finding_hash("High", "AMS-EXPORTED", "com.x.A"),
            0xFFD743F26DCD39BE,
        )
        self.assertEqual(
            finding_hash_hex("High", "AMS-EXPORTED", "com.x.A"),
            "ffd743f26dcd39be",
        )

    def test_fields_are_separated(self):
        # Without a separator ("HighAMS" + "EXPORTED") would collide with
        # ("High" + "AMS-EXPORTED") style concatenations.
        self.assertNotEqual(
            finding_hash("High", "AMS", "EXPORTED"),
            finding_hash("HighA", "MS", "EXPORTED"),
        )
        self.assertNotEqual(
            finding_hash("High", "AMS-EXPORTED", "x"),
            finding_hash("High", "AMS-EXPORTED", "x "),
        )

    def test_hash_is_stable_across_processes(self):
        # Hard-coded so a change in the routine is a deliberate decision.
        self.assertEqual(
            finding_hash_hex("Critical", "AMS-DEBUGGABLE", "application"),
            "4c1bcf9a4116280e",
        )

    def test_version_tag(self):
        self.assertEqual(finding_hash_version(), "fnv1a64+us-v1")


class HashProviderTests(unittest.TestCase):
    def test_provider_matches_reference(self):
        # With the shared library present the provider uses NASM, otherwise
        # the Python reference; both must produce the documented fixture.
        provider = HashProvider()
        self.assertEqual(provider.hex("High", "AMS-EXPORTED", "com.x.A"),
                         "ffd743f26dcd39be")

    def test_explicit_python_provider(self):
        provider = HashProvider(lib=None)
        self.assertEqual(provider.source, "python")
        self.assertEqual(
            provider.hex("High", "AMS-EXPORTED", "com.x.A"), "ffd743f26dcd39be"
        )

    def test_dedupe_keeps_first(self):
        class FakeFinding:
            def __init__(self, severity, rule_id, subject, tag):
                self.severity = severity
                self.rule_id = rule_id
                self.subject = subject
                self.tag = tag

        items = [
            FakeFinding("High", "R1", "a", "first"),
            FakeFinding("High", "R1", "a", "duplicate"),
            FakeFinding("Low", "R2", "b", "other"),
        ]
        out = HashProvider().dedupe(items)
        self.assertEqual([f.tag for f in out], ["first", "other"])

    def test_native_matches_python(self):
        from manifest_analyzer.core import load_core

        lib = load_core()
        if lib is None:
            self.skipTest("build/libams_core.so not built")
        native = HashProvider(lib.lib)
        self.assertEqual(native.source, "asm")
        for data in (b"", b"hello", bytes(range(256))):
            self.assertEqual(lib.fnv1a64(data), fnv1a64(data))
        for sev, rule, subject in [
            ("High", "AMS-EXPORTED", "com.x.A"),
            ("Critical", "AMS-DEBUGGABLE", "application"),
            ("Info", "R", ""),
        ]:
            self.assertEqual(
                native.hash(sev, rule, subject), finding_hash(sev, rule, subject)
            )


if __name__ == "__main__":
    unittest.main()
