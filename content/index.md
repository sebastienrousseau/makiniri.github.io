---
name: "Makiniri"
short_name: "Makiniri"
title: "Makiniri: a scrolling window manager for macOS"
description: "Makiniri tiles your Mac's windows in a scrolling strip, one column per window, and puts every window back when you stop. Free software for Apple silicon."
author: "Sebastien Rousseau"
date: "2026-12-17"
language: "en-GB"
layout: "index"
og_card: "home"
permalink: "https://makiniri.com/"
eyebrow: "Free software for macOS"
headline: "Your windows, side by side, in one scrolling strip."
lead: "Makiniri lays your windows out as columns on a strip that scrolls to keep the one you are using in view. Stop, and every window goes back where it was."

---

## What Makiniri does

Makiniri puts the standard windows on each of your displays in a
scrolling strip: one column per window, side by side. The focused column
stays in view, and the strip scrolls as you move along it, so a new
window never squeezes the others. The idea comes from
[niri](https://github.com/YaLTeR/niri), a scrolling tiling compositor for
Linux; Makiniri brings it to the Mac.

- **One column per window.** New windows open to the right of the one you
  are using. Clicking a window focuses its column.
- **Keys you can learn in a minute.** Option-Command with the arrows
  moves the focus along the strip; add Shift to move the column itself.
  [See every key](/keys/).
- **Workspaces and displays.** Each display has its own strip and its own
  workspaces, stacked top to bottom.
- **Always reversible.** Stop Tiling, Option-Command-Q, quitting and any
  error put every window back where it was.

## Built to stay out of the way

Makiniri keeps System Integrity Protection on, calls no private macOS
interface, makes no network request and never reads window titles. It is
a single menu-bar app, written in Swift with its layout decided by a
small Rust core, and it runs no third-party code.

## Where it stands

Makiniri 0.0.1 is an alpha, and there is no download yet: you build it
from source. [Get started](/getting-started/) shows how, and the
[FAQ](/faq/) lists what it does not do yet.
