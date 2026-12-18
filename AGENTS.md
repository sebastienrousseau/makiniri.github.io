<!-- SPDX-License-Identifier: GPL-3.0-or-later -->

# AGENTS.md

makiniri.com, the website for Makiniri. It follows `~/Code/AGENTS.md` and
`~/Code/WEBSITE-STANDARD.md`; this file adds what is specific here.

## Rules

1. Every claim on a page comes from the Makiniri repository (README,
   SECURITY.md, docs/POLICIES.md) or the code. No download, benchmark or
   compatibility claim the app repository does not make.
2. No script on any page: the CSP says `script-src 'none'`.
3. No image is served by this site. Images come from cloudcdn.pro only;
   new ones are rendered by `scripts/brand-assets.py` and added there by
   pull request, under a new versioned name.
4. Fixes to ssg's output go in `scripts/post-build.py`, never by hand in
   `dist/`, and the step stays idempotent (CI runs it twice).
5. Colours change only with `scripts/contrast.py` passing.

## Validate

`make check`, then `make a11y` and `make lighthouse` against a local
server on port 8099.

## Leave alone

`static/skeletonic.min.css` (checked against the npm package),
`LICENSE`, `dist/` (generated).
