<!-- SPDX-License-Identifier: GPL-3.0-or-later -->

<p align="center">
  <img src="https://cloudcdn.pro/makiniri/v1/logos/makiniri.svg" alt="Makiniri logo" width="128" />
</p>

<h1 align="center">makiniri.com</h1>

<p align="center">
  The website for Makiniri, a scrolling window manager for macOS.
</p>

<p align="center">
  <a href="https://github.com/sebastienrousseau/makiniri.github.io/actions"><img src="https://img.shields.io/github/actions/workflow/status/sebastienrousseau/makiniri.github.io/ci.yml?style=for-the-badge&logo=github" alt="Build" /></a>
  <a href="https://static-site-generator.com/"><img src="https://img.shields.io/badge/SSG-0.0.77-66c2a5?style=for-the-badge&labelColor=555555&logo=rust" alt="Built with SSG 0.0.77" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-GPL--3.0--or--later-blue.svg?style=for-the-badge" alt="License: GPL-3.0-or-later" /></a>
</p>

---

## Overview

Seven pages and a 404, built with [SSG](https://static-site-generator.com/)
and the core of [Skeletonic](https://skeletonic.com), served by Cloudflare
Workers static assets. The site runs no script, sets no cookies and loads
nothing from any host but itself and cloudcdn.pro, where every image
lives. The palette is Pantone's Colour of the Year 2027, Aqua Splash, on
navy; every text colour pair clears WCAG AAA (7:1).

## Quick Start

```sh
mise install          # the ssg pinned in mise.toml
npm ci --ignore-scripts
make check            # build dist/, then every static check
```

`make build` runs ssg into `public/`, then `scripts/post-build.py` writes
the published site to `dist/`, which is committed. `make a11y` and
`make lighthouse` run axe-core and Lighthouse in Chrome against a local
server on port 8099 (`cd dist && python3 -m http.server 8099`).

## Images

The site serves no image itself. `scripts/brand-assets.py` renders the
logo, icons and one social card per page from `brand/makiniri.svg` into
`og/`, laid out as on cloudcdn.pro, where they are added by pull request
under `makiniri/v1/`. A published image is never replaced: new cards take
the next site version in their name.

## Deployment

`.github/workflows/deploy-cloudflare.yml` deploys `dist/`: a workers.dev
preview from `feat/**` branches and makiniri.com from `main`. It needs
the repository secrets `CLOUDFLARE_API_TOKEN` and `CLOUDFLARE_ACCOUNT_ID`.
`docs/WEBSITE-RUNBOOK.md` tracks the zone, the search consoles and the
live checks.

## License

GPL-3.0-or-later, like Makiniri. See [`LICENSE`](LICENSE).
`static/skeletonic.min.css` is Skeletonic 0.0.17, MIT or Apache-2.0.
