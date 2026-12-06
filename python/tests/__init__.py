"""Python test suite for the Android Manifest Analyzer.

Run from the repository root:

    python3 -m unittest discover -s python/tests -t . -v
    make test-python

The tests deliberately import ``manifest_analyzer`` from ``python/`` (via
``support.py``) rather than from an installed package, so they exercise the
sources in this checkout.
"""
