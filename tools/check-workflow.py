#!/usr/bin/env python3
"""Validate .github/workflows/*.yml before GitHub sees them.

GitHub rejects a workflow with duplicate mapping keys by starting a run that
fails in 0 s with no jobs, which is hard to debug. `yaml.safe_load` silently
keeps the last duplicate, so this script re-parses with a stricter loader and
reports the line number of every collision.

Usage: python3 tools/check-workflow.py [path ...]   (default: all workflows)
Exit: 0 clean, 1 problems, 2 missing dependency.
"""

from __future__ import annotations

import collections
import glob
import os
import sys

try:
    import yaml
except ImportError:  # pragma: no cover - environment dependent
    sys.stderr.write("check-workflow: PyYAML is required (pip install pyyaml)\n")
    raise SystemExit(2)

DEFAULT = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    ".github",
    "workflows",
    "*.yml",
)

REQUIRED_JOB_KEYS = ("runs-on", "steps")


class StrictLoader(yaml.SafeLoader):
    """SafeLoader that records duplicate mapping keys instead of hiding them."""


def _construct_mapping(loader, node, deep=False):
    seen: collections.Counter = collections.Counter()
    for key_node, _ in node.value:
        key = loader.construct_object(key_node, deep=deep)
        seen[key] += 1
    duplicates = [key for key, count in seen.items() if count > 1]
    if duplicates:
        loader.duplicates.append((node.start_mark.line + 1, duplicates))
    return yaml.SafeLoader.construct_mapping(loader, node, deep)


StrictLoader.duplicates = []  # type: ignore[attr-defined]
StrictLoader.add_constructor(
    yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _construct_mapping
)


def check(path: str) -> list[str]:
    problems: list[str] = []
    StrictLoader.duplicates = []  # type: ignore[attr-defined]
    try:
        with open(path, "r", encoding="utf-8") as handle:
            document = yaml.load(handle, Loader=StrictLoader)
    except yaml.YAMLError as exc:
        return [f"{path}: YAML error: {exc}"]

    for line, keys in StrictLoader.duplicates:  # type: ignore[attr-defined]
        problems.append(f"{path}:{line}: duplicate mapping key(s): {', '.join(map(str, keys))}")

    if not isinstance(document, dict):
        return problems + [f"{path}: top level is not a mapping"]

    if "jobs" not in document:
        return problems + [f"{path}: no jobs key"]

    for name, job in document["jobs"].items():
        if not isinstance(job, dict):
            problems.append(f"{path}: job {name!r} is not a mapping")
            continue
        missing = [key for key in REQUIRED_JOB_KEYS if key not in job]
        if missing:
            problems.append(f"{path}: job {name!r} missing {', '.join(missing)}")
        for index, step in enumerate(job.get("steps") or []):
            if not isinstance(step, dict):
                problems.append(f"{path}: job {name!r} step {index} is not a mapping")
                continue
            if "uses" not in step and "run" not in step:
                problems.append(f"{path}: job {name!r} step {index} has neither uses nor run")
    return problems


def main(argv: list[str]) -> int:
    paths = argv or sorted(glob.glob(DEFAULT))
    if not paths:
        sys.stderr.write("check-workflow: no workflow files found\n")
        return 2
    failures = 0
    for path in paths:
        problems = check(path)
        failures += len(problems)
        for problem in problems:
            print(f"FAIL {problem}")
        if not problems:
            with open(path, "r", encoding="utf-8") as handle:
                jobs = len(yaml.safe_load(handle).get("jobs", {}))
            print(f"ok   {path} ({jobs} job(s), no duplicate keys)")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
