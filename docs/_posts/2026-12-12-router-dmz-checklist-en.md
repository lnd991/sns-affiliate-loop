---
layout: post
title: "Router DMZ settings checks before you enable one"
description: "Before using a router's DMZ (exposed host): the purpose, a fixed IP for the target device, what gets exposed, firmware, checking logs, and how to revert."
category: network
translation_key: router-dmz-checklist
lang: en
permalink: /en/2026/12/12/router-dmz-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-720.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

When you want to use your home NAS, VPN device or game console from outside while working from home, you may consider the router's DMZ (exposed host) setting. The DMZ exposes one specified device to the internet almost as-is. It is easier than port forwarding, which opens only the needed ports, but it exposes far more. First read [Home network security checks](/sns-affiliate-loop/en/2026/12/12/home-network-security-checklist/) and [Router admin settings checks](/sns-affiliate-loop/en/2026/12/12/router-admin-settings-checklist/), and decide whether you really need the DMZ.

This article separates what to decide before turning the setting on from what to check after. Screen names differ by model, so read them as they appear in your actual admin screen.

## Checks before you start

| Item | What to check |
| --- | --- |
| Purpose | Have you written out why you need to expose it, and can you explain why a VPN or limited port forwarding isn't enough? |
| Fixed IP for the target | Have you fixed the LAN-side IP of the device to be in the DMZ, and noted the mapping to device name and MAC address? |
| What is exposed | Assuming all ports are reachable from the internet, have you checked that device's admin password, unnecessary services and sharing settings? |
| Firmware | Are the router and target device firmware up to date, and is manufacturer support still available? |
| Logs | Have you decided where to view the admin connection log and the target device log, where to keep them, and how often to check? |
| How to revert | Have you exported and saved the settings before changes, and prepared steps to turn the DMZ off? |

Fix the target device's IP address before turning the DMZ on. If the IP changes, an unintended device gets exposed. Also set a hard-to-guess admin password on the exposed device and stop services you don't use. For update steps, see also the [router firmware update checks](/sns-affiliate-loop/en/2026/12/12/router-firmware-update-checklist/).

## Checks after setup

1. Confirm in the admin screen that the target device's IP address is fixed.
2. Turn the DMZ on and check that the right device is selected.
3. Try connecting from outside your home (e.g. a phone's mobile connection).
4. Look at the admin connection log and the target device log for unexpected access.
5. When done, turn the DMZ back off, and restore from the exported settings file if needed.

If you lose the connection after changing settings, get into the admin screen over a wired connection and revert to the previous settings. Changing one thing at a time makes the cause easier to isolate. It is safer not to leave the DMZ on all the time but to enable it only when you use it.

## Summary

- Before enabling, check the purpose, the target's fixed IP, what is exposed, firmware, logs and how to revert
- Harden the exposed device's password, stop unnecessary services, and fix its IP before turning the DMZ on
- Turn the DMZ off after use, and review logs and settings backups regularly

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the Appropriate Introduction and Implementation of Telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
