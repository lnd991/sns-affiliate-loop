---
layout: post
title: "Pre-troubleshooting checklist for home network problems"
description: "When your home connection or Wi-Fi is acting up, before restarting or changing settings, this guide covers organizing symptoms, wired vs wireless, checking each device, restart order, records, and who to consult."
category: network
translation_key: home-network-troubleshooting-checklist
lang: en
permalink: /en/2026/12/12/home-network-troubleshooting-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-908.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=home%20network%20troubleshooting&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Problems during remote work such as web meetings cutting out, slow file transfers, or weak Wi-Fi in one room change how you handle them depending on whether the cause is the line, the router, or the device. Restarting repeatedly first can erase clues about the symptom. Writing out what is happening before narrowing down makes later judgment much easier. When you reach the measuring stage, see [the pre-measurement checklist for home network speed tests](/sns-affiliate-loop/en/2026/12/12/home-network-speed-test-checklist/); when considering a router restart, [the router restart decision and procedure checklist](/sns-affiliate-loop/en/2026/12/12/router-reboot-checklist/); and when only the 6 GHz band won't connect, [the Wi-Fi 6 GHz troubleshooting checklist](/sns-affiliate-loop/en/2026/12/12/wifi-6ghz-troubleshooting-checklist/). This article contains affiliate advertising (product links).

## Checks before you start

Before narrowing down, write the following six items in a note.

| What to check | What to confirm |
| --- | --- |
| Organizing symptoms | Have you written in one sentence when it started, with what operation, and how often it happens? |
| Wired vs wireless | Does connecting with a LAN cable improve it? On Wi-Fi, are you on 2.4, 5, or 6 GHz? |
| Scope of affected devices | Is it one device, all family devices, or only a particular app or site? |
| Checking each device | How far does the connection reach: ONU, router, repeater, device? |
| Restart order | Are you ready to restart in the order device, repeater, router, ONU, and is nothing updating? |
| Records and who to consult | Have you noted date/time, results, and changes, and whether to consult the provider or the manufacturer? |

### Organizing symptoms

Not just "slow" but "won't connect", "cuts out", "only a particular site won't open", "slow only in the morning": write concretely how it happens. If you know the operation that reproduces it and the time, it becomes easier to tell congestion from device trouble.

### Wired vs wireless comparison

Connect the same device to the router with a LAN cable and compare at a similar time. If wired is fine and only wireless is slow, suspect Wi-Fi; if both are the same, suspect the line or router. Wi-Fi coverage differs by band, so also record which band you are connected to.

### Scope of affected devices

If it is one device, its settings or drivers are candidates; if all devices, the router or line. If only particular devices like smart appliances disconnect, also check the connection limit.

### Checking each device

First look at the ONU lamps to see whether the line is coming in, then the router's internet and Wi-Fi lamps. If you use a repeater, also compare the symptom when connecting directly with the repeater removed. If you know which device the connection stops at, you can narrow the scope of investigation.

### Restart order

When turning things off, do it in the order device, repeater, router, ONU; when turning back on, start from the ONU in reverse and start the next one after the lamps settle. Never cut power during a firmware update, and if the admin screen has a restart function, prefer that.

### Records and who to consult

Keep one line each for date/time, symptom, wired or wireless, measurement results, and settings changed. If it doesn't improve, split the contact point depending on whether the line or the router is suspected, and consult with records attached; things move faster.

## Checks after narrowing down

After a restart or settings change, always check the symptom again under the same conditions. If it looks better but returns within days, the cause remains behind a temporary fix. Change only one setting at a time, and if things get worse, restore the noted value. If it still isn't fixed, consult your provider or the device manufacturer with your records.

## Summary

- Before narrowing down, write out the symptom, wired vs wireless difference, affected devices, and which device the connection stops at
- Restart in the order device to ONU, and turn back on from the ONU. Never cut power during an update
- Record date/time and changes, change one setting at a time, and consult with records when it doesn't improve

## References

- Consumer Affairs Agency "Fair Labeling Act and related rules": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for promoting appropriate telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
