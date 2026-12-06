#!/usr/bin/env python3
"""Build the release archives and their checksums.

The output is byte-for-byte the same as `git archive`, because it calls
`git archive` under the hood: a checkout of the tag reproduces the published
artifacts. Attach the three files in dist/ to the GitHub release.

Usage: python3 tools/package-release.py [--tag v1.0.0] [--out dist]
"""

from __future__ import annotations

import argparse
import hashlib
import os
import subprocess
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def git(*args: str) -> str:
    result = subprocess.run(
        ["git", *args], cwd=REPO, capture_output=True, text=True, check=False
    )
    if result.returncode != 0:
        raise SystemExit(f"git {' '.join(args)} failed: {result.stderr.strip()}")
    return result.stdout.strip()


def sha256(path: str) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tag", help="tag or commit (default: the current HEAD)")
    parser.add_argument("--out", default=os.path.join(REPO, "dist"))
    args = parser.parse_args(argv)

    os.makedirs(args.out, exist_ok=True)
    if args.tag:
        ref = args.tag
        version = args.tag.lstrip("v")
        describe = git("describe", "--tags", "--exact-match", ref) if ref == "HEAD" else ""
    else:
        # Default to the newest release tag, not HEAD: the working branch may
        # not contain the tag, and an edited tree must not yield "dirty" names.
        # Component tags live alongside release tags (permguard-v1.1.0,
        # php-dashboard-v1.1.0, ...), so `git describe` alone can pick the wrong
        # one. Restrict the match to `v<major>.<minor>.<patch>`.
        try:
            ref = git(
                "describe", "--tags", "--abbrev=0",
                "--match", "v[0-9]*.[0-9]*.[0-9]*",
                "HEAD,origin/main,main",
            )
        except SystemExit:
            try:
                ref = git(
                    "describe", "--tags", "--abbrev=0",
                    "--match", "v[0-9]*.[0-9]*.[0-9]*", "main",
                )
            except SystemExit:
                raise SystemExit("no release tags found: pass --tag (e.g. --tag v1.0.0)")
        version = ref.lstrip("v")
    prefix = f"manifest-sentinel-{version}/"

    artifacts = [
        (f"manifest-sentinel-{version}.tar.gz", "tar.gz"),
        (f"manifest-sentinel-{version}.zip", "zip"),
    ]
    produced: list[str] = []
    for name, fmt in artifacts:
        target = os.path.join(args.out, name)
        subprocess.run(
            [
                "git",
                "archive",
                f"--format={fmt}",
                f"--prefix={prefix}",
                "-o",
                target,
                ref,
            ],
            cwd=REPO,
            check=True,
        )
        produced.append(target)
        print(f"  {name}: {os.path.getsize(target):,} bytes")

    checksums = os.path.join(args.out, "SHA256SUMS")
    with open(checksums, "w", encoding="utf-8") as handle:
        for path in produced:
            handle.write(f"{sha256(path)}  {os.path.basename(path)}\n")
    print(f"  SHA256SUMS written to {checksums}")
    print(f"release artifacts for {ref} ({git('rev-parse', '--short', ref)}) in {args.out}")
    if git("status", "--porcelain"):
        print("note: the working tree has uncommitted changes; the archive is built from the tag")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
