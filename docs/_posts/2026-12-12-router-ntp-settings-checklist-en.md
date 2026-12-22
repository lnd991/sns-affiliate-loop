---
layout: post
title: "Checklist before reviewing a router's time settings (NTP)"
description: "When a router's clock drifts, the order of logs and matching with devices fall apart. This guide organizes what to check: automatic sync, time zone, reference servers, the relationship to logs, and how to revert."
category: network
translation_key: router-ntp-settings-checklist
lang: en
permalink: /en/2026/12/12/router-ntp-settings-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-958.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

In remote work, there are times when you cross-check router logs, the connected device list, and online meeting or cloud operation history to confirm "what happened when". The router's clock is the reference then. First get the overall picture of the admin screen with [Checking settings in the router admin screen](/sns-affiliate-loop/en/2026/12/12/router-admin-settings-checklist/), and read it together with [Checklist before starting to review router logs](/sns-affiliate-loop/en/2026/12/12/router-log-review-checklist/) and [Checking your home network's security settings](/sns-affiliate-loop/en/2026/12/12/home-network-security-checklist/); it becomes easier to decide what to look at after fixing the time.

Drifting time is a problem because the order of logs swaps relative to actual events. For example, if the time you felt "it won't connect" is a few minutes off from the disconnect time in the router log, it is harder to narrow down the cause. PCs and smartphones often set their time automatically, so if only the router is off, the discrepancy stands out when you line up records from different devices. Features that depend on time, such as access restrictions and schedules, or checking certificate expiry, may also not work as expected when the drift is large.

Many routers sync automatically via NTP (a mechanism to set the time over the network), but settings sometimes remain such as sync stopped because the time was set manually, or the time zone not being Japan time. Before changing anything, check the following.

## What to check before setup

| Item | What to check |
| --- | --- |
| Current time display | How far the admin screen's clock is from the actual time, and whether it is shown in Japan time |
| Automatic sync | Whether automatic time setting (NTP) is on, whether manual settings stopped it, and the sync interval |
| Time zone | Whether Japan Standard Time (UTC+9) is selected, and whether daylight saving time is mistakenly enabled |
| Reference servers | The default NTP server name, whether you can change it, and whether the name resolves |
| Relationship to logs | Whether log timestamps use the same time setting, and whether you keep records before and after changes |
| Reverting | Whether you recorded the pre-change values, and whether you checked the export or reset procedure |

## Checking after setup

After changing settings, wait a few minutes and look again at whether the admin screen's clock matches the actual time. Also check that it is shown in Japan time and that the AM/PM and year are correct. Next, confirm that new logs are recorded with the correct time. It is reassuring to check that settings survive a reboot and that the time is not far off compared to your PC or smartphone. If syncing fails, review in order whether the reference name is correct and whether the line is connected, and revert one setting at a time.

## Summary

- Drifting time breaks the order of logs and matching with devices, so check the current time and display before changes
- Check automatic sync, time zone, and reference servers one at a time, and record the pre-change values before changing them
- After the change, check the clock display, new logs, and persistence after reboot, and restore the recorded values if there is a problem

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the proper introduction and implementation of telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
