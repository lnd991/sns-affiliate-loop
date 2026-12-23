---
layout: post
title: "Checklist before using your router's bandwidth monitor"
description: "Before looking at traffic in your router's bandwidth monitor: how to read the displayed items and units, separating other devices, measurement conditions, keeping records, and privacy considerations."
category: network
translation_key: router-bandwidth-monitor-checklist
lang: en
permalink: /en/2026/12/12/router-bandwidth-monitor-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-815.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/dp/B0CDWRJ32Q/?tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When working from home and feeling that "the connection is slow" or "there is too much traffic", looking at the bandwidth monitor (traffic display) in your router's admin screen gives clues about which devices use how much. But the numbers on screen don't all mean the same thing, and comparing them directly with your plan's speed invites misunderstanding. Reading [Home network speed test checklist](/sns-affiliate-loop/en/2026/12/12/home-network-speed-test-checklist/) for how to measure the whole line, the [router log review checklist](/sns-affiliate-loop/en/2026/12/12/router-log-review-checklist/) if you want to keep history, and the [Wi-Fi QoS (priority settings) checks](/sns-affiliate-loop/en/2026/12/12/wifi-qos-setting-checklist/) if you want to prioritize specific traffic helps you organize your purpose.

## Checks before you start

Before you start looking, write the following six items in a note.

| Item | What to check |
| --- | --- |
| What you are looking for | Have you decided which: finding the cause of slowness, understanding traffic volume, or family usage? |
| Displayed items | Which are shown: instantaneous speed, totals over a period, per-device breakdown? |
| Units | Have you confirmed whether it is Mbps (bits) or MB/s (bytes), and whether traffic is MB or GB? |
| Isolating the cause | Are you distinguishing between WAN (line side) and LAN/Wi-Fi (inside the home) figures? |
| Measurement conditions | Will you compare at the same time of day with the same devices, and can you stop other traffic? |
| Records and privacy | Have you decided what to keep and where, and how to handle screen sharing and screenshots? |

### What you are looking for

With only "it feels slow", you can't judge from the numbers. Write one sentence: is it meetings dropping, slow file transfers, or worry about your plan's data allowance? The purpose changes whether you look at instantaneous speed or monthly totals.

### Displayed items and units

The router screen shows both the speed flowing right now and accumulated traffic. Speed is often in Mbps or KB/s and traffic in MB or GB; bits (b) and bytes (B) are different things. One byte is eight bits, so 100 Mbps is roughly 12.5 MB per second by simple calculation. Comparing numbers without aligning units misreads an eightfold difference.

### Isolating other devices

Look not just at totals but at whether there is a per-device breakdown. Many devices communicate constantly: cloud sync, OS updates, video streaming, game consoles. Wired and Wi-Fi devices also take different paths, so think separately about whether the WAN side is busy or only the wireless section inside the home. Turning devices off or disconnecting them one at a time and watching the numbers makes it easier to identify the owner.

### Measurement conditions

Compare at the same time of day, on the same device, with the same displayed items. Measuring during video playback or a backup mixes in with normal values. When changing a setting, change only one at a time and record before and after under the same conditions.

### Records and privacy

Record, one line at a time: date and time, the device name, whether WAN or Wi-Fi, the value and unit shown, and services used at the same time. Device names, MAC addresses and usage history are information that can reveal your daily hours and the services you use. Don't share the admin password, check for anything visible before sending screenshots outside, and delete records you no longer need. If family devices are included, talk about what you will keep.

## Checks after setup

Once you start recording numbers, verify the reasons for increases and decreases one by one. If it rises only at certain times, suspect family use, automatic updates or Wi-Fi signal conditions. If the WAN side is always low, your plan details or line congestion are also possibilities. History may be lost when the router restarts or settings change, so export it before changes if needed. The numbers are only an estimate; a plan's "up to 1 Gbps" is a technical upper limit, not the effective or minimum speed.

## Summary

- Decide the purpose before looking. Don't mix speed with traffic, or bits with bytes
- Separate WAN from Wi-Fi and per-device breakdowns, and compare under equal conditions
- Keep only the records you need, and decide with the family how device names and history are handled

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the Appropriate Introduction and Implementation of Telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
