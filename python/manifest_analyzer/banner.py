"""Terminal banner, brand colours and --about output.

This module is the reference rendering.  The same box is reproduced in:
    * c/src/ams_banner.c   (C core, used by run.sh --banner)
    * run.sh               (pure bash fallback, no compiled parts needed)
    * powershell/Show-Banner.ps1
Edit them together; tests/test_banner_consistency.py checks that all of
them contain the exact links and obey NO_COLOR / --no-banner.
"""

from __future__ import annotations

import os
import sys

__all__ = [
    "BANNER",
    "LINKS",
    "TAGLINE",
    "about_text",
    "color_enabled",
    "print_about",
    "print_banner",
    "strip_ansi",
]

VERSION = "1.0.0"
TAGLINE = "inspect \u2022 detect \u2022 secure"

LINKS: tuple[tuple[str, str], ...] = (
    ("GitHub", "https://github.com/mrdineshpathro"),
    ("Instagram", "https://www.instagram.com/mr_dineshpatro"),
    ("Buy Me a Coffee", "https://buymeacoffee.com/mrdineshpathro"),
)

# ANSI palette.  256-colour codes degrade to the nearest ANSI colour on
# terminals without 256-colour support.
RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"
NEON = "\033[38;5;48m"
CYAN = "\033[38;5;81m"
YELLOW = "\033[38;5;221m"
GREY = "\033[38;5;240m"

INNER = 60
_RULE_BODY = "=" * INNER


def _rule(colour: bool) -> str:
    text = "+" + _RULE_BODY + "+"
    return f"  {GREY}{text}{RESET}" if colour else f"  {text}"


def _row(text: str, *, colour: str = "") -> str:
    """Return one ``| ... |`` box row padded to the shared width."""
    if len(text) > INNER - 2:
        text = text[: INNER - 2]
    # "|" + " " + text + pad + "|" == INNER + 2 characters, matching _rule().
    body = " " + text
    body = body + " " * (INNER - len(body))
    if colour:
        return f"  |{colour}{body}{RESET}|"
    return f"  |{body}|"


def color_enabled(stream=None) -> bool:
    """Honour NO_COLOR (any value, even empty), then TTY detection.

    ``AMS_FORCE_COLOR`` forces colour on for transcript captures.
    """
    if "NO_COLOR" in os.environ:
        return False
    if os.environ.get("AMS_FORCE_COLOR"):
        return True
    stream = stream if stream is not None else sys.stdout
    try:
        return bool(stream.isatty())
    except (AttributeError, ValueError):
        return False


def render_banner(use_colour: bool) -> str:
    c = use_colour
    # "|" + " " + title + pad + ver + " " + "|" == INNER + 2, same as _row().
    title = "[o_o]  ANDROID MANIFEST ANALYZER"
    ver = f"v{VERSION}"
    pad = INNER - len(title) - len(ver) - 2
    lines: list[str] = [""]
    lines.append(_rule(c))
    if c:
        lines.append(
            f"  | {BOLD}{NEON}{title}{RESET}{' ' * pad}{GREY}{ver}{RESET} |"
        )
    else:
        lines.append(f"  | {title}{' ' * pad}{ver} |")
    lines.append(_row("inspect / detect / secure", colour=CYAN if c else ""))
    lines.append(
        _row("<manifest/>  xml / nasm hash / json rules", colour=GREY if c else "")
    )
    lines.append(_rule(c))
    lines.append("")
    for label, url in LINKS:
        padded = f"  {label:<16}"
        if c:
            lines.append(f"{DIM}{padded}{RESET}  {url}")
        else:
            lines.append(f"{padded}  {url}")
    tip = "tip: --no-banner hides this box, --about prints the links only"
    lines.append(f"  {YELLOW}{tip}{RESET}" if c else f"  {tip}")
    lines.append("")
    return "\n".join(lines) + "\n"


BANNER = render_banner(False)


def strip_ansi(text: str) -> str:
    """Remove ANSI escape sequences (used by tests and the HTML report)."""
    out = []
    i = 0
    while i < len(text):
        if text[i] == "\033" and i + 1 < len(text) and text[i + 1] == "[":
            j = i + 2
            while j < len(text) and not ("@" <= text[j] <= "~"):
                j += 1
            i = j + 1
            continue
        out.append(text[i])
        i += 1
    return "".join(out)


def print_banner(stream=None, *, no_banner: bool = False) -> bool:
    """Print the banner; return True when something was written."""
    stream = stream if stream is not None else sys.stdout
    if no_banner:
        return False
    if "NO_COLOR" in os.environ:
        stream.write(BANNER)
        return True
    stream.write(render_banner(color_enabled(stream)))
    return True


def about_text() -> str:
    """The exact --about payload (also used by docs/tests)."""
    widths = max(len(label) for label, _ in LINKS)
    rows = [f"{label.ljust(widths)}: {url}" for label, url in LINKS]
    return "\n".join(
        [
            f"Android Manifest Analyzer v{VERSION}",
            "inspect | detect | secure",
            "",
            *rows,
            "",
            "License: MIT",
        ]
    )


def print_about(stream=None) -> None:
    stream = stream if stream is not None else sys.stdout
    stream.write(about_text() + "\n")
