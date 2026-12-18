#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Render every image the site serves from cloudcdn.pro into og/.

The site serves no image itself: the logo, icons and social cards live on
cloudcdn.pro under makiniri/v1/, and are added there by pull request. This
draws them from brand/makiniri.svg and the built pages, through headless
Chrome (as kyberlib's cards are; icons are scaled with macOS's sips), into og/ laid out as on cloudcdn.pro:

  og/logos/makiniri.svg          the mark
  og/icons/{32,180,192,512}x..png and og/favicon.ico
  og/images/og-<page>-<VERSION>.png, 1200x630, one per page

A published image is never replaced: a new card takes a new version.
Run after `make build`. Set CHROME to choose the browser.
"""

import html
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS, OUT = ROOT / "dist", ROOT / "og"
VERSION = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
MARK = (ROOT / "brand" / "makiniri.svg").read_text(encoding="utf-8")
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
ICONS = (32, 180, 192, 512)
CARD = """<!doctype html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;width:1200px;height:630px;background:#0b1220;color:#f5fbfb;
font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif}}
.card{{box-sizing:border-box;height:100%;padding:72px 80px;display:flex;flex-direction:column;border-top:12px solid #85ced1}}
.brand{{display:flex;align-items:center;gap:20px;font-size:36px;font-weight:700;color:#85ced1}}
.brand svg{{width:80px;height:80px}}
h1{{font-size:64px;line-height:1.1;margin:52px 0 24px;font-weight:700;letter-spacing:-0.02em;max-width:1040px}}
p{{font-size:30px;line-height:1.4;margin:0;color:#d9e6ea;max-width:1000px}}
.url{{margin-top:auto;font-size:26px;color:#a9b8c7}}
</style></head><body><div class="card">
<div class="brand">{mark}<span>Makiniri</span></div>
<h1>{title}</h1><p>{description}</p><div class="url">makiniri.com</div>
</div></body></html>"""
ICON = """<!doctype html><html><head><style>html,body{{margin:0;background:transparent}}
svg{{display:block;width:512px;height:512px}}</style></head><body>{mark}</body></html>"""


def shoot(page, target, size, scale, work):
    source = work / f"{target.stem}.html"
    source.write_text(page, encoding="utf-8")
    command = [
        CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
        f"--user-data-dir={work / 'profile'}", f"--window-size={size[0]},{size[1]}",
        f"--force-device-scale-factor={scale}", "--default-background-color=00000000",
        f"--screenshot={target}", source.as_uri(),
    ]
    subprocess.run(command, check=True, capture_output=True, timeout=60)
    if not target.is_file() or target.stat().st_size == 0:
        sys.exit(f"brand-assets: Chrome wrote no {target.name}")


def favicon(png, target):
    """An ICO holding one 32x32 PNG, as every current browser reads."""
    data = png.read_bytes()
    header = struct.pack("<HHH", 0, 1, 1)
    entry = struct.pack("<BBBBHHII", 32, 32, 0, 0, 1, 32, len(data), 6 + 16)
    target.write_bytes(header + entry + data)


def card(page):
    text = page.read_text(encoding="utf-8")
    title = re.search(r'<meta property="og:title" content="([^"]*)"', text)
    description = re.search(r'<meta name="description" content="([^"]*)"', text)
    slug = re.search(r'og-([a-z0-9-]+)-' + re.escape(VERSION) + r'\.png', text)
    if not (title and description and slug):
        sys.exit(f"brand-assets: {page} has no og:title, description or card name")
    body = CARD.format(mark=MARK, title=title.group(1), description=description.group(1))
    return slug.group(1), html.unescape(body)


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    for folder in ("logos", "icons", "images"):
        (OUT / folder).mkdir(parents=True)
    shutil.copy(ROOT / "brand" / "makiniri.svg", OUT / "logos" / "makiniri.svg")
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        full = work / "mark-512.png"
        shoot(ICON.format(mark=MARK), full, (512, 512), 1, work)
        for size in ICONS:
            target = OUT / "icons" / f"{size}x{size}.png"
            subprocess.run(["sips", "-z", str(size), str(size), str(full), "--out", str(target)],
                           check=True, capture_output=True)
        favicon(OUT / "icons" / "32x32.png", OUT / "favicon.ico")
        pages = sorted(DOCS.rglob("index.html"))
        for page in pages:
            slug, body = card(page)
            shoot(body, OUT / "images" / f"og-{slug}-{VERSION}.png", (1200, 630), 1, work)
    print(f"brand-assets: logo, {len(ICONS)} icons, favicon and {len(pages)} cards in og/")


if __name__ == "__main__":
    main()
