---
layout: post
title: "Checklist before starting to review router logs"
description: "Before you start looking at router logs, this guide organizes what kinds of logs remain, retention, time sync, external storage, what to look at, and who to consult."
category: network
translation_key: router-log-review-checklist
lang: en
permalink: /en/2026/12/12/router-log-review-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-751.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

A router is a clue for later confirming "when, which device, connected where" if something happens. Home routers, though, keep logs for only a short time and may lose them on reboot, so decide in advance what to look at and how to preserve it. First get the initial configuration in order with [Checking settings in the router admin screen](/sns-affiliate-loop/en/2026/12/12/router-admin-settings-checklist/), and read it together with [Checking your home network's security settings](/sns-affiliate-loop/en/2026/12/12/home-network-security-checklist/) and you will find it easier to decide what to watch.

## What to check before setup

Before you start looking at logs, check the following.

| Item | What to check |
| --- | --- |
| Log types | Which of connection history, events, traffic, and admin login history are kept |
| Retention and capacity | How many days or entries are kept, whether a reboot erases them, whether old ones are overwritten |
| Time sync | Whether timestamps are correct. Is automatic time setting on, and is it shown in Japan time? |
| External storage | Whether logs can be downloaded or sent via syslog, and whether you have decided the destination's capacity and protection |
| What to look at | The list of connected devices, external admin access, failed logins, traffic to unknown destinations |
| Who to consult | Have you noted contacts such as your provider, manufacturer support, or the police consultation desk? |

## Checking after setup

### Spotting suspicious connections

Look for combinations of records such as:

- A device name or MAC address you do not recognize in the connected device list
- Admin login failures repeated in a short time
- Connection records to the admin screen or unopened ports from outside (the WAN side)
- Traffic to unknown destinations continuing at hours when you are not using anything

Do not judge by a single record; consider that a smartphone, printer, or a visitor's device may have changed. Turning devices off one at a time and checking whether they disappear from the list makes it easier to identify the owner.

### How to preserve records

When you find a suspicious record, preserve it before making changes. Take a screenshot or export the screen, and add the date, model name, and firmware version. Logs contain SSIDs, MAC addresses, and global IP addresses, so do not publish them; keep several generations in a password-protected folder. For camera records, the [Wi-Fi security camera pre-installation checklist](/sns-affiliate-loop/en/2026/12/12/wifi-security-camera-checklist/) is also useful.

### Order of response

1. Check whether the clock is off
2. Identify the devices in the list by MAC address
3. Change the admin password and update the firmware
4. Disable external admin access and unnecessary port openings
5. If there is a device you cannot account for, change the Wi-Fi password and reset if needed

Resetting erases the logs, so preserve records and observe for a while before considering it.

### Who to consult

If suspicious records continue after your review, consult your provider, the manufacturer, or the police cybercrime consultation desk. When consulting, a chronological summary of the logs you saved and the actions you took makes the conversation faster.

## Summary

- Before starting, check log types, retention, time sync, external storage, what to look at, and who to consult
- Use overlapping signs such as unknown devices, failed logins, and external connections as clues, and identify the time and device first
- Save records before changes, change passwords and update, and if it is not resolved, contact your provider or a consultation desk

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the proper introduction and implementation of telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
