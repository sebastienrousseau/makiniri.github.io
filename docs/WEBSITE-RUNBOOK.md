<!-- SPDX-License-Identifier: GPL-3.0-or-later -->

# Makiniri Website Runbook

Domain: makiniri.com · Repository: sebastienrousseau/makiniri.github.io · Worker: makiniri
Last verified: 2026-12-17

## 1. Hosting and deploy
- [x] Workers named by product and type
  (2026-12-29: `makiniri` is now `makiniri-site` and `makiniri-preview` is now
  `makiniri-site-preview`; earlier entries use the old names.)
- [x] wrangler config: preview and env.production, route makiniri.com/* (`wrangler.jsonc`)
- [x] Missing paths answer 404 with the 404 page: `not_found_handling` is
      `none` and `worker/notFound.js` serves `/404/` with status 404, as on
      draftlib.com; html_handling auto-trailing-slash
- [x] Deploy workflow: dry run on pull requests, preview from `feat/**`, production from main
- [ ] Deploy token created by the owner and stored as `CLOUDFLARE_API_TOKEN`, with `CLOUDFLARE_ACCOUNT_ID`
- [x] GitHub Pages kept as fallback until one release has shipped. Not applicable: the site has never been on GitHub Pages.

## 2. Cloudflare zone
- [ ] DNSSEC on, DS at registrar, AD returned
- [ ] Apex and www proxied; verification records DNS-only
- [ ] SPF -all, DMARC reject, null MX, empty DKIM (or real mail records)
- [ ] CAA
- [ ] Full (strict), TLS >= 1.2, TLS 1.3, Always HTTPS, HTTPS rewrites
- [ ] HSTS 12 months, includeSubDomains, preload; preload list submitted
- [x] Redirect 1: retired paths. Not applicable: a new site has none.
- [ ] Redirect 2: www to apex, one hop, both schemes
- [ ] Redirect 3: /index.html to directory
- [ ] Redirect 4: trailing slash
- [ ] Security headers rule; CSP: `default-src 'self'; script-src 'none'; img-src 'self' https://cloudcdn.pro; style-src 'self'; base-uri 'none'; object-src 'none'; form-action 'none'; frame-ancestors 'none'`
- [ ] Cache rule for fingerprinted assets
- [ ] WAF managed rules and the scanner/method block rule
- [ ] Rate limit, log read after one week
- [ ] Bot Fight Mode off, no AI-crawler block, Email Obfuscation off
- [x] security.txt: Contact GitHub private reporting, Policy https://makiniri.com/security/, Expires 2027-12-01 (written by `scripts/post-build.py`)

## 3. Build
- [x] ssg at the latest release, pinned in mise: 0.0.77 (`scripts/check-ssg-pin.py`, 2026-12-17)
- [x] Post-build script idempotent; drops unpublished outputs (CI reruns it on its output and diffs)
- [x] No development host in the output (`grep -rl 'localhost\|127.0.0.1' dist` empty, 2026-12-17)

## 4. Pages and SEO
- [x] Canonical, og:url, hreflang, sitemap and links use /x/ (`scripts/check-content.py`)
- [x] Titles <= 60, descriptions 110 to 160, unique (`scripts/check-content.py`)
- [x] One h1 per page (`scripts/check-content.py`)
- [x] noindex on 404; not in the sitemap (`scripts/check-content.py`)
- [x] JSON-LD parses: WebSite, Person, SoftwareApplication, BreadcrumbList, WebPage, FAQPage on /faq/
- [x] llms.txt
- [ ] Every external link 200 (checked locally 2026-12-17; recheck at release)
- [ ] Image alt, width and height (checked); social cards live on cloudcdn.pro

## 5. Search consoles
- [ ] Google Search Console verified; sitemap submitted
- [ ] Bing Webmaster Tools verified; sitemap submitted
- [ ] Ahrefs Webmaster Tools verified; site audit run
- [ ] Fixed issues sent for validation after the release

## 6. Release
- [ ] feat/v0.0.1 pull request, preview checked, merged by the owner

## 7. Verification (live domain, after deploy)
- [ ] Every check in WEBSITE-STANDARD.md section 7 passes

## Log
- 2026-12-17: site built; `make check` passed; axe-core 0 violations on 8
  pages; Lighthouse desktop 100 for performance, accessibility and SEO on
  5 pages, best practices 96 only from the cloudcdn.pro images not yet
  published (console 404s).
