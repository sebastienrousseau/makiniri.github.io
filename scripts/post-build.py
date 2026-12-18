#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Turn ssg's output in public/ into the published site in dist/.

Everything the generator does not do, or does that this site must not
publish, happens here, so a rebuild never loses a fix. It is idempotent:
it starts from public/ and rewrites dist/ whole.

- Drops what the site does not publish: the search widget and its script
  (the site runs no script; ssg 0.0.77 has no setting to turn it off), the
  per-page copies of the sitemap, robots.txt, feed and manifest, the feeds
  themselves (the site has no articles), the agent API, the syntax
  highlighting stylesheet, and the build's own caches and reports.
- Sets og:description and twitter:description to the page's description
  (ssg derives them from the page text) and og:type to website.
- Adds FAQPage structured data to the FAQ page, from its own headings.
- Writes site.css (Skeletonic's core, then the brand layer), the sitemap,
  robots.txt, llms.txt, security.txt and the web app manifest.
"""

import html
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT, DOCS = ROOT / "public", ROOT / "dist"
BASE = "https://makiniri.com"
NOT_INDEXED = {"404"}
PER_PAGE = ("manifest.json", "robots.txt", "rss.xml", "sitemap.xml", "news-sitemap.xml")
DROP = (
    "_csp", ".meta", ".ssg-cache", ".ssg-plugin-cache.json", "api", "CNAME",
    "rss.xml", "atom.xml", "feed.json", "news-sitemap.xml", "search-index.json",
    "llms-full.txt", "humans.txt", "accessibility-report.json",
    "wcag-compliance.json", "quality-gate-report.json",
)
SECURITY_TXT = """Contact: https://github.com/sebastienrousseau/makiniri/security/advisories/new
Expires: 2027-12-01T00:00:00.000Z
Preferred-Languages: en
Canonical: https://makiniri.com/.well-known/security.txt
Policy: https://makiniri.com/security/
"""
LLMS_TXT = """# Makiniri

> Makiniri is a scrolling window manager for macOS: it tiles the windows on each display in a strip, one column per window, scrolling to keep the focused one in view, and puts every window back when it stops. Free software (GPL-3.0-or-later) for Apple silicon Macs; 0.0.1 is an alpha built from source.

## Pages
- Home: {base}/
- Features: {base}/features/
- Keys: {base}/keys/
- Get started: {base}/getting-started/
- FAQ: {base}/faq/
- Security: {base}/security/
- Privacy: {base}/privacy/

## Source
- https://github.com/sebastienrousseau/makiniri
"""
MANIFEST = {
    "name": "Makiniri",
    "short_name": "Makiniri",
    "description": "A scrolling window manager for macOS.",
    "start_url": "/",
    "display": "browser",
    "background_color": "#0b1220",
    "theme_color": "#0b1220",
    "icons": [
        {"src": f"https://cloudcdn.pro/makiniri/v1/icons/{n}x{n}.png", "sizes": f"{n}x{n}", "type": "image/png"}
        for n in (192, 512)
    ],
}
WIDGET = re.compile(r"\s*<!-- SSG Search Widget -->.*?</script>\s*</div>", re.S)
INJECTED_LINK = re.compile(
    r'<link[^>]*(?:href="/_csp/|href="/highlight\.[^"]*\.css"|type="application/(?:atom\+xml|feed\+json|rss\+xml)")[^>]*>'
)
TABLE_REGION = re.compile(r'<div( class="table-wrap ssg-table-scroll") role="region"( aria-label="[^"]*" tabindex="0")>(.*?)</table></div>', re.S)
DESCRIPTION = re.compile(r'<meta name="description" content="([^"]*)"')
SOCIAL = re.compile(r'(<meta (?:property="og|name="twitter):description" content=")[^"]*(")')


def tidy(tree):
    """Remove what the site does not publish."""
    for name in DROP:
        path = tree / name
        if path.is_dir():
            shutil.rmtree(path)
        elif path.exists():
            path.unlink()
    for page in tree.iterdir():
        for name in PER_PAGE if page.is_dir() else ():
            (page / name).unlink(missing_ok=True)
    for sheet in tree.glob("highlight*.css"):
        sheet.unlink()


def faq_jsonld(page):
    """FAQPage structured data from each h2 and the paragraphs under it."""
    body = page.split('<article class="section">', 1)[-1]
    entries = []
    for question, answer in re.findall(r"<h2[^>]*>(.*?)</h2>(.*?)(?=<h2|</article>)", body, re.S):
        text = html.unescape(re.sub(r"<[^>]+>|\s+", " ", answer)).split()
        entries.append({
            "@type": "Question",
            "name": html.unescape(re.sub(r"<[^>]+>", "", question)).strip(),
            "acceptedAnswer": {"@type": "Answer", "text": " ".join(text)},
        })
    data = {"@context": "https://schema.org", "@type": "FAQPage", "@id": f"{BASE}/faq/#faq", "mainEntity": entries}
    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>'


def native_regions(text):
    """ssg wraps each table in <div role="region">: use <section> instead.
    A code block can scroll sideways, so a keyboard must reach it too
    (axe: scrollable-region-focusable)."""
    text = re.sub(r"<pre(?![^>]*\btabindex=)", '<pre tabindex="0"', text)
    return TABLE_REGION.sub(r"<section\1\2>\3</table></section>", text)


def fix_page(text, is_faq):
    """Strip injected parts and set the social descriptions."""
    text = native_regions(WIDGET.sub("", text))
    text = INJECTED_LINK.sub("", text)
    text = text.replace("http://127.0.0.1:8000", BASE).replace("http://localhost:8000", BASE)
    text = text.replace('<meta property="og:type" content="article">', '<meta property="og:type" content="website">')
    found = DESCRIPTION.search(text)
    if found:
        text = SOCIAL.sub(lambda m: m.group(1) + found.group(1) + m.group(2), text)
    if is_faq and '"FAQPage"' not in text:
        text = text.replace("</head>", faq_jsonld(text) + "</head>", 1)
    return text.rstrip() + "\n"


def pages(tree):
    """Each page's index.html and its canonical URL."""
    for path in sorted(tree.rglob("index.html")):
        rel = path.parent.relative_to(tree).as_posix()
        yield path, f"{BASE}/" if rel == "." else f"{BASE}/{rel}/"


def write_discovery(tree, urls):
    """Sitemap, robots.txt, llms.txt, security.txt, manifest, site.css."""
    entries = "".join(f"  <url><loc>{u}</loc><lastmod>2026-12-17</lastmod></url>\n" for u in urls)
    (tree / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{entries}</urlset>\n',
        encoding="utf-8",
    )
    (tree / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n", encoding="utf-8")
    (tree / "llms.txt").write_text(LLMS_TXT.format(base=BASE), encoding="utf-8")
    (tree / ".well-known").mkdir(exist_ok=True)
    for path in (tree / "security.txt", tree / ".well-known" / "security.txt"):
        path.write_text(SECURITY_TXT, encoding="utf-8")
    (tree / "manifest.json").write_text(json.dumps(MANIFEST, indent=2) + "\n", encoding="utf-8")
    css = [(ROOT / "static" / name).read_text(encoding="utf-8").strip() for name in ("skeletonic.min.css", "brand.css")]
    (tree / "site.css").write_text("\n".join(css) + "\n", encoding="utf-8")


def main():
    if DOCS.exists():
        shutil.rmtree(DOCS)
    shutil.copytree(OUT, DOCS)
    tidy(DOCS)
    urls = []
    for path, url in pages(DOCS):
        rel = path.parent.relative_to(DOCS).as_posix()
        path.write_text(fix_page(path.read_text(encoding="utf-8"), rel == "faq"), encoding="utf-8")
        if rel not in NOT_INDEXED:
            urls.append(url)
    write_discovery(DOCS, urls)
    print(f"post-build: {len(urls)} pages in the sitemap, dist/ written")


if __name__ == "__main__":
    main()
