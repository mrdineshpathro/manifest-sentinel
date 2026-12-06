#!/usr/bin/env python3
"""Lint README.md: images exist, anchors resolve, code fences balance.

Catches the two failure modes that are invisible in a terminal preview but
obvious on GitHub: a broken image path and a table-of-contents link that points
at an anchor that no longer exists.

Usage: python3 tools/check-readme.py [README.md]
Exit:  0 clean, 1 problems, 2 file missing.
"""

from __future__ import annotations

import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def check(path: str) -> list[str]:
    problems: list[str] = []
    with open(path, encoding="utf-8") as handle:
        text = handle.read()

    # 1) fenced code blocks must be balanced and closed
    fences = re.findall(r"(?m)^(`{3,})", text)
    if len(fences) % 2:
        problems.append(f"{path}: unbalanced code fences ({len(fences)})")

    # 2) every <img src> / ![](...) must exist relative to the repository root
    images = re.findall(r'<img\s+src="([^"]+)"', text)
    images += re.findall(r"!\[[^\]]*\]\(([^)\s]+)\)", text)
    for image in images:
        if image.startswith(("http://", "https://")):
            continue
        target = os.path.join(REPO, image)
        if not os.path.isfile(target):
            problems.append(f"{path}: missing image {image}")

    # 3) internal links must hit an explicit anchor or a heading slug
    anchors = set(re.findall(r'<a id="([^"]+)"></a>', text))
    for heading in re.findall(r"(?m)^#{1,6}\s+(.+)$", text):
        slug = re.sub(r"[^\w\s-]", "", heading.strip().lower())
        anchors.add(re.sub(r"\s+", "-", slug).strip("-"))
    for target in re.findall(r"\]\(#([^)]+)\)", text):
        if target not in anchors:
            problems.append(f"{path}: broken anchor #{target}")

    # 4) referenced local docs must exist
    for link in re.findall(r"\]\(([^)#:]+)\)", text):
        if link.startswith(("assets/", "http", "mailto")):
            continue
        if link.endswith("/"):
            if not os.path.isdir(os.path.join(REPO, link.rstrip("/"))):
                problems.append(f"{path}: missing directory {link}")
        elif "." in os.path.basename(link):
            if not os.path.isfile(os.path.join(REPO, link)):
                problems.append(f"{path}: missing file {link}")

    return problems


def main(argv: list[str]) -> int:
    path = argv[0] if argv else os.path.join(REPO, "README.md")
    if not os.path.isfile(path):
        sys.stderr.write(f"check-readme: {path} not found\n")
        return 2
    problems = check(path)
    for problem in problems:
        print(f"FAIL {problem}")
    if not problems:
        print(f"ok   {path} (images, anchors and fences)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
