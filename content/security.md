---
name: "Makiniri"
short_name: "Makiniri"
title: "Security: how Makiniri handles your windows"
description: "How Makiniri protects your Mac: System Integrity Protection stays on, no private calls, no network, no window titles, and how to report a vulnerability."
author: "Sebastien Rousseau"
date: "2026-12-17"
language: "en-GB"
layout: "page"
og_card: "security"
permalink: "https://makiniri.com/security/"
eyebrow: "Security"
headline: "Security and reporting"
lead: "Makiniri needs Accessibility access to arrange your windows. Here is what it does with it, and how to report a problem."

---

## What Makiniri does and does not do

- It keeps System Integrity Protection on and calls no private macOS
  interface.
- It makes no network request.
- It never reads window titles.
- It runs no third-party code: the app depends on nothing outside Apple's
  frameworks and the Rust standard library.

## Report a vulnerability

Report security issues privately through GitHub's
[vulnerability reporting](https://github.com/sebastienrousseau/makiniri/security/advisories/new)
on the repository. Do not open a public issue.

You will receive an acknowledgement within 72 hours. A confirmed
vulnerability is fixed and released within 90 days, or sooner when the
fix is straightforward; if that cannot be met you are told why and given a
revised date.

## What counts

- Input delivered to a window other than the one Makiniri shows as
  focused.
- A window Makiniri moved that cannot be found or brought back.
- Window titles, contents or screenshots leaving the machine.
- A way for another local process to make Makiniri act without your
  request.
- A signed artefact that does not match its published source.

## Supported versions

Builds 0.0.1 to 0.0.6 are internal and not supported. The first public
release and every later one are supported until the next release ships.
