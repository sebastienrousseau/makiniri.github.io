#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Check every built page in dist/ against WEBSITE-STANDARD.md section 4.

Per page: one h1; a title of 60 characters or fewer and a description of
110 to 160, each unique; a canonical URL in directory form that og:url
matches; valid JSON-LD; images with alt, width and height; no script
other than JSON-LD; no inline style; no internal link to index.html; no
asset from any host but this site and cloudcdn.pro. Across the site: the
404 page is noindex and out of the sitemap, and every sitemap entry is a
page that exists and is indexable.
"""

import json
import re
import sys
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "dist"
BASE = "https://makiniri.com"


def first(pattern, text):
    found = re.search(pattern, text, re.S)
    return found.group(1) if found else None


def head_problems(text, url):
    title = first(r"<title>(.*?)</title>", text) or ""
    description = first(r'<meta name="description" content="([^"]*)"', text) or ""
    problems = []
    if len(title) > 60:
        problems.append(f"title is {len(title)} characters (60 at most)")
    if not 110 <= len(description) <= 160:
        problems.append(f"description is {len(description)} characters (110 to 160)")
    if first(r'<link rel="canonical" href="([^"]*)"', text) != url:
        problems.append("canonical is not the page's directory URL")
    if first(r'<meta property="og:url" content="([^"]*)"', text) != url:
        problems.append("og:url differs from the canonical")
    return problems, title, description


def jsonld_problems(text):
    problems = []
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', text, re.S):
        try:
            json.loads(block)
        except ValueError as error:
            problems.append(f"JSON-LD does not parse: {error}")
    return problems


def body_problems(text):
    problems = []
    if text.count("<h1") != 1:
        problems.append(f"{text.count('<h1')} h1 elements (one expected)")
    if re.search(r"<script(?![^>]*application/ld\+json)", text):
        problems.append("a script other than JSON-LD")
    if re.search(r'\sstyle="', text):
        problems.append("an inline style attribute")
    if re.search(r'href="(?:/|https://makiniri\.com/)[^"]*index\.html"', text):
        problems.append("an internal link to index.html")
    for tag in re.findall(r"<img\b[^>]*>", text):
        if not all(f'{a}="' in tag for a in ("alt", "width", "height")) or 'alt=""' in tag:
            problems.append(f"image without alt, width or height: {tag[:80]}")
    for url in re.findall(r'(?:src|href|srcset)="(https?://[^"\s]+)', text):
        is_asset = re.search(r"\.(css|js|png|jpe?g|webp|avif|gif|svg|ico|woff2?)$", url)
        if is_asset and not url.startswith("https://cloudcdn.pro/"):
            problems.append(f"asset from another host: {url}")
    return problems


def sitemap_problems(indexable, noindex):
    listed = set(re.findall(r"<loc>([^<]+)</loc>", (DOCS / "sitemap.xml").read_text(encoding="utf-8")))
    problems = [f"sitemap lists {u}, which is not an indexable page" for u in sorted(listed - indexable)]
    problems += [f"sitemap misses {u}" for u in sorted(indexable - listed)]
    problems += [f"sitemap lists noindex page {u}" for u in sorted(listed & noindex)]
    return problems


def main():
    problems, titles, descriptions = [], {}, {}
    indexable, noindex = set(), set()
    for path in sorted(DOCS.rglob("index.html")):
        rel = path.parent.relative_to(DOCS).as_posix()
        url = f"{BASE}/" if rel == "." else f"{BASE}/{rel}/"
        text = path.read_text(encoding="utf-8")
        found, title, description = head_problems(text, url)
        found += jsonld_problems(text) + body_problems(text)
        is_noindex = '<meta name="robots" content="noindex, follow"' in text
        (noindex if is_noindex else indexable).add(url)
        if rel == "404" and not is_noindex:
            found.append("the 404 page is not noindex")
        titles.setdefault(title, []).append(url)
        descriptions.setdefault(description, []).append(url)
        problems += [f"{url}: {p}" for p in found]
    problems += [f"title used twice: {t}" for t, u in titles.items() if len(u) > 1]
    problems += [f"description used twice: {d[:50]}" for d, u in descriptions.items() if len(u) > 1]
    problems += sitemap_problems(indexable, noindex)
    for problem in problems:
        print(f"content: {problem}")
    print(f"content: {len(indexable) + len(noindex)} pages, {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
