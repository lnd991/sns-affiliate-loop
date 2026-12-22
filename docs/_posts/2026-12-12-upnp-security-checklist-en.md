---
layout: post
title: "Checklist before changing UPnP security settings"
description: "Before turning UPnP off, this guide organizes what to check: what it is used for, which devices have ports open, the impact of turning it off, and how to revert."
category: network
translation_key: upnp-security-checklist
lang: en
permalink: /en/2026/12/12/upnp-security-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-755.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

UPnP is a mechanism that lets devices at home automatically ask the router to "open this port". It lets communication start without configuration, but it can also be hard to grasp what is open. For overall router safety settings see [What to check before securing your home network](/sns-affiliate-loop/en/2026/12/12/home-network-security-checklist/), and for basic admin settings [Checklist for checking initial settings in the router admin screen](/sns-affiliate-loop/en/2026/12/12/router-admin-settings-checklist/).

If a device you no longer use keeps a port open, it leaves an entrance that can be reached from outside. Before turning it off, write out who uses it and why, and if needed switch to opening ports individually. Screen names differ by model, so adapt them to your manual.

## What to check before setup

Check the following in order.

| Item | What to check |
| --- | --- |
| Purpose of using UPnP | Are there devices or apps that need it, and if not, is it OK to turn it off? |
| Current settings in the admin screen | Enabled or disabled, the menu name and location |
| Devices with ports open | Is there any unfamiliar entry in the device list? |
| Communication that breaks if stopped | Any of online gaming, remote access, device integration |
| Impact of turning it off | Features that stop working, and whether they can be configured individually |
| Reverting | Have you noted the values before the change and checked the procedure to restore them? |

## Checking after changing settings

After turning UPnP off, check whether the list is empty or contains only the expected devices. Try the communication you normally use one at a time, and if a feature stops, look up the required ports in the manual. Switching to port forwarding that opens only specific ports may let you avoid restoring UPnP. Because settings sometimes come back after a reboot, check the state after rebooting too, and keep the pre-change values.

## Summary

- Before changing, write out the devices and apps using UPnP and the ports they have open
- After turning it off, try the needed communication one at a time, and check alternative settings for anything that stopped
- Note the pre-change values, and check the settings after reboot and how to revert

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the proper introduction and implementation of telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
