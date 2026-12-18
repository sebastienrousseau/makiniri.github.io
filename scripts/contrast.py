#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Check that every text colour pair the site uses clears WCAG AAA (7:1).

The pairs are read from the light-dark() tokens in static/brand.css, plus
the fixed pairs on the navy banner, so changing a colour re-checks it.
"""
import re
import sys
from pathlib import Path

CSS = Path(__file__).resolve().parent.parent / "static" / "brand.css"
AAA = 7.0


def luminance(hex_colour):
    channels = [int(hex_colour[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    linear = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def ratio(a, b):
    high, low = sorted((luminance(a), luminance(b)), reverse=True)
    return (high + 0.05) / (low + 0.05)


def tokens(css):
    """Each light-dark() token as (light, dark)."""
    found = re.findall(r"(--[\w-]+):\s*light-dark\((#[0-9a-fA-F]{6}),\s*(#[0-9a-fA-F]{6})\)", css)
    return {name: (light.lower(), dark.lower()) for name, light, dark in found}


def pairs(tok):
    """(label, foreground, background) for every text pair in both themes."""
    out = []
    for theme, i in (("light", 0), ("dark", 1)):
        for fg in ("--foreground-color", "--muted", "--link-color", "--link-color-hover"):
            for bg in ("--background-color", "--cl-surface"):
                out.append((f"{theme} {fg} on {bg}", tok[fg][i], tok[bg][i]))
    navy = "#0b1220"
    for fg in ("#f5fbfb", "#d9e6ea", "#85ced1", "#e8f1f2"):
        out.append((f"banner {fg} on navy", fg, navy))
    out.append(("button navy on aqua", navy, "#85ced1"))
    out.append(("button navy on hover", navy, "#b9e4e6"))
    return out


def main():
    failed = 0
    for label, fg, bg in pairs(tokens(CSS.read_text(encoding="utf-8"))):
        value = ratio(fg, bg)
        mark = "ok  " if value >= AAA else "FAIL"
        failed += value < AAA
        print(f"{mark} {value:5.2f}:1  {label}")
    print(f"contrast: {'all pairs clear' if not failed else f'{failed} pair(s) under'} {AAA}:1")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
