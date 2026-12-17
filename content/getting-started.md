---
name: "Makiniri"
short_name: "Makiniri"
title: "Get started: build and run Makiniri on your Mac"
description: "Build Makiniri from source on an Apple silicon Mac, allow Accessibility access, and start tiling your windows in a scrolling strip in a few minutes."
author: "Sebastien Rousseau"
date: "2026-12-17"
language: "en-GB"
layout: "page"
og_card: "getting-started"
permalink: "https://makiniri.com/getting-started/"
eyebrow: "Get started"
headline: "Build it, open it, start tiling"
lead: "There is no download yet: Makiniri 0.0.1 is an alpha you build from source. It takes a few minutes."
nav_start: true
---

## What you need

- An Apple silicon Mac. Makiniri targets macOS 26 and later and is tested
  on macOS 27. Intel Macs are not supported.
- Xcode 27.3 (Swift 6.4) and Rust 1.85 or later.

## Build it

```sh
git clone https://github.com/sebastienrousseau/makiniri
cd makiniri
SIGN=- make bundle
open build/Makiniri.app
```

`SIGN=-` gives the app an ad hoc signature; without it the build script
signs with the maintainer's certificate.

## Start tiling

The first time, a welcome window explains what Makiniri does and shows
the keys. Choose **Start Tiling** there or from the Makiniri icon in the
menu bar. macOS then asks you to allow Makiniri in Privacy & Security >
Accessibility; allow it, then choose Start Tiling again.

From then on Makiniri tiles as soon as it opens, until you choose Stop
Tiling or press Option-Command-Q. If tiling stops on its own, the menu
says why. The [keys](/keys/) page lists every shortcut.

## Stop at any time

Stop Tiling, Option-Command-Q and Quit Makiniri put every window back
where it was. If something goes wrong, **Rescue Windows** in the menu
brings back any window left more than half off screen.

## From a terminal

The same app works from a terminal, which then needs Accessibility
access itself:

```sh
build/Makiniri.app/Contents/MacOS/Makiniri --list   # what it would tile; changes nothing
build/Makiniri.app/Contents/MacOS/Makiniri --tile   # tile; Control-C puts every window back
```
