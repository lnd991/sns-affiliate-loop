---
layout: post
title: "Checklist before setting up MAC address filtering"
description: "This article organizes how MAC address filtering limits which devices can connect and where its limits lie, and summarizes six items to check before setting it up: registration effort, the impact of replacing devices, consideration for guests, and how to revert."
category: network
translation_key: wifi-mac-filter-checklist
lang: en
permalink: /en/2026/12/12/wifi-mac-filter-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-787.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

MAC address filtering is a function where the router looks at each device's identifier (MAC address) and limits which devices are allowed to connect. There are allow-list mode, which lets only registered devices through, and deny-list mode, which rejects only specified devices; at home, the common use is "register only the devices that may connect". However, every unregistered device is blocked, so organize the scope of impact before configuring. For protecting the whole home, see [the home network security pre-setup check](/sns-affiliate-loop/en/2026/12/12/home-network-security-checklist/); for separating a network for visitors, see [Checklist before setting up a guest Wi-Fi at home](/sns-affiliate-loop/en/2026/12/12/wifi-guest-network-checklist/); and for handling SSIDs, see [Checklist before hiding your Wi-Fi SSID](/sns-affiliate-loop/en/2026/12/12/wifi-hidden-ssid-checklist/) as well.

## What to check before setting it up

| Item | What to check |
| --- | --- |
| Mechanism | Allow list or deny list? Do you understand that the MAC address is a value the device claims, and can be spoofed? |
| Effort of entry | The number of devices to register, the steps to look up and enter MAC addresses, and whether you have a copy to prevent typos |
| Replacing devices | Have you decided the steps to re-register when you replace a phone, PC, printer or smart appliance? |
| Actual effect | Have you written down what it protects and what it does not, compared with encryption (WPA2/WPA3) and passwords? |
| Consideration for guests | Do you assume guests cannot connect? Will you prepare a separate guest SSID, or register them on the spot? |
| How to revert | Do you have a way to log in to the admin screen, steps to disable filtering again, and a copy of the registration list? |

In checking the mechanism, know that a MAC address is not unique to a device: it can be changed or spoofed in settings. Recent smartphones have a feature that randomizes the MAC address per network for privacy, so even the same device uses different values depending on the network it connects to. When a registered device cannot connect, also check the "Private Address" or "Random MAC" item in the device's Wi-Fi settings.

MAC addresses can be checked in the device's settings screen or the router's connected device list, but since you type in similar strings by hand, transcription mistakes are easy, so keep a copy.

Replacing devices is an easily overlooked impact. Even the same model has a different MAC address on a new device, so it cannot connect until you register it again. Smart appliances and printers are the easiest to overlook when a connection fails after replacement.

As for the actual effect, MAC filtering does not encrypt communication; it narrows the devices that can connect. The basics of protection are WPA2 or WPA3 encryption, a hard-to-guess password, and firmware updates, with filtering as a supplement.

Consideration for guests is also needed. In allow-list mode, a guest's device cannot connect at all until registered. Decide in advance whether to register each time or prepare a separate guest SSID.

For reverting, note the registration list before configuring, and keep a wired connection or another management route. If you get the allow list wrong, you may block your own access to the admin screen.

## After setting it up

Once configured, connect the devices you use every day one at a time, and confirm that allowed devices can connect and unallowed devices are blocked. Also try the replacement steps and how you will handle guests. If a device cannot connect, first check the MAC address value, and next suspect the random MAC setting on the device. If the problem persists, temporarily disable filtering and narrow it down against other causes such as password or signal.

## Summary

- Before configuring, check the mechanism (allow/deny), effort of entry, replacing devices, actual effect, consideration for guests and how to revert
- MAC addresses can be spoofed and are randomized on some devices, so prioritize encryption, passwords and updates
- After configuring, test connection device by device, and note the replacement steps and registration list so you can always revert

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for promoting the appropriate introduction and implementation of telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
