#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-3.0-or-later
# Skeletonic's core CSS is committed as static/skeletonic.min.css, copied
# from the published npm package. This fetches that package again, checks
# it against the registry's integrity hash, and fails if the committed file
# differs from the one inside it. Bump VERSION to the latest release.
set -euo pipefail
VERSION="0.0.17"
PKG="@sebastienrousseau/skeletonic-stylus"
cd "$(dirname "$0")/.."
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
want="$(npm view "${PKG}@${VERSION}" dist.integrity 2>/dev/null)"
latest="$(npm view "${PKG}" version 2>/dev/null)"
( cd "$work" && npm pack "${PKG}@${VERSION}" --silent >/dev/null )
tarball="$(ls "$work"/*.tgz)"
got="sha512-$(openssl dgst -sha512 -binary "$tarball" | openssl base64 -A)"
[ "$got" = "$want" ] || { echo "skeletonic: tarball integrity $got, registry says $want"; exit 1; }
tar -xzf "$tarball" -C "$work" package/css/core/skeletonic.min.css
cmp -s "$work/package/css/core/skeletonic.min.css" static/skeletonic.min.css \
  || { echo "skeletonic: static/skeletonic.min.css is not ${PKG}@${VERSION}"; exit 1; }
[ "$latest" = "$VERSION" ] || { echo "skeletonic: ${VERSION} committed, ${latest} is the latest"; exit 1; }
echo "skeletonic: static/skeletonic.min.css is ${PKG}@${VERSION}, the latest"
