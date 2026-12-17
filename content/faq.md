---
name: "Makiniri"
short_name: "Makiniri"
title: "Makiniri FAQ: scrolling tiling on macOS"
description: "Answers about Makiniri: how it differs from other Mac tiling apps, what it needs, whether it is safe to try, what it does not do yet, and its licence."
author: "Sebastien Rousseau"
date: "2026-12-17"
language: "en-GB"
layout: "page"
og_card: "faq"
permalink: "https://makiniri.com/faq/"
eyebrow: "FAQ"
headline: "Questions and answers"
lead: "What Makiniri is, what it needs, and what it does not do yet."
nav_faq: true
---

## What is a scrolling window manager?

Instead of dividing the screen into ever smaller tiles, a scrolling
window manager puts each window in a column on a strip wider than the
screen. Opening a window adds a column rather than shrinking the others,
and the strip scrolls to keep the window you are using in view.

## Is Makiniri related to niri?

Makiniri follows the layout of niri, a scrolling tiling compositor for
Linux, but it is an independent project with its own code, written for
macOS. It is not affiliated with niri.

## Do I need to turn off System Integrity Protection?

No. Makiniri works with System Integrity Protection on and calls no
private macOS interface. It uses the Accessibility access that macOS asks
you to grant.

## Is it safe to try?

Makiniri 0.0.1 is an alpha. Stop Tiling, Option-Command-Q, quitting and
any error put every window back where it was, and Rescue Windows brings
back a window left off screen. It is not yet meant for daily work.

## What does it not do yet?

It checks your windows twice a second, and an app that hangs can delay
each check by up to a quarter of a second. It forgets workspaces when a display is connected or
disconnected. Workspaces have no names, and there is no configuration
file: the keys and widths are fixed.

## Does it send anything over the network?

No. Makiniri makes no network request and never reads window titles.

## Can I download it?

Not yet. There is no release, Homebrew cask or download: you
[build it from source](/getting-started/).

## What licence is it under?

Makiniri is free software under the GNU General Public License, version
3 or later.
