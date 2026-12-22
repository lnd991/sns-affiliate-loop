---
layout: post
title: "Wi-Fi roaming: what to check before configuring it"
description: "This article organizes how roaming works when a device switches between access points, how it differs from mesh, common causes of drops, how to look at channel overlap, and how to measure and revert settings."
category: network
translation_key: wifi-roaming-checklist
lang: en
permalink: /en/2026/12/12/wifi-roaming-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-820.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

When Wi-Fi drops every time you move rooms, or an online meeting pauses for a moment, suspect the behavior of "roaming", where the device switches between multiple access points (APs). Before touching settings, organize the coverage with [Checklist before placing mesh Wi-Fi satellites](/sns-affiliate-loop/en/2026/12/12/mesh-wifi-placement-checklist/); if you use an extender, see [What to check before buying a Wi-Fi extender](/sns-affiliate-loop/en/2026/12/12/wifi-extender-checklist/); and for per-band settings, read [Wi-Fi channel width: what to check before changing it](/sns-affiliate-loop/en/2026/12/12/wifi-channel-width-checklist/) as well.

In roaming, it is ultimately the device (smartphone or PC) that decides which AP to connect to. The AP can suggest "this one is closer", but whether to actually switch is left to the device's judgment. That is why a "sticky client" state occurs, where a device stays connected to a weak AP even when a strong one is nearby. IEEE 802.11k (providing information about neighboring APs), 802.11v (steering the switch), and 802.11r (shortening authentication during the switch) are mechanisms that help this decision, and support depends on both the equipment and the device.

Mesh is a configuration where the router and satellites are managed as one system, making it easier to control switching and unify SSIDs. On the other hand, multiple APs or extenders that merely share the same SSID look the same but do not coordinate with each other, so switching tends to be left to the device.

Disconnects do not have a single cause. Overlapping AP signals causing interference, channels overlapping with a neighboring AP, different encryption methods or passwords per AP, a mix of old devices, and other factors combine. Narrow down the cause to one before changing settings.

## What to check before setting it up

| Item | What to check |
| --- | --- |
| Purpose | Narrow to one: fewer drops, or more speed? |
| Current setup | Write down the number of APs, extenders and mesh units, SSIDs and locations |
| SSID and encryption | Are the SSID, password and encryption method the same on all APs? |
| Channel | Do the channels of adjacent APs overlap? |
| Device support | Do the connecting devices support 802.11k/v/r? |
| How to revert | Have you noted the admin login information and the settings before the change? |

Check channel overlap with a Wi-Fi analyzer app on your smartphone or the list in the admin screen. Using the same channel as a neighboring AP causes interference and makes it harder for the device to find a reason to switch. However, if AP signals do not overlap at all, the device cannot find a switch target. The basics are to avoid the same channel while keeping an appropriate overlap.

## After changing

Change only one thing at a time, and note the date and contents. Walk around the house while recording the connected AP name, signal strength (RSSI) and speed, and compare the same route before and after. Move while playing a meeting app or video, and identify the points where it drops. If enabling steering (802.11k/v) makes things worse, revert immediately; r can make some devices unable to connect, so try it last. If it does not improve, return the transmit power and minimum RSSI settings to the values you noted, and initialize and reconfigure if necessary. Initializing resets the SSID and password to defaults, so prepare the reconfiguration steps in advance.

## Summary

- Roaming is led by the device, so check both the AP-side guidance (802.11k/v/r) and device support
- Causes of drops combine several factors: signal overlap, channel duplication, encryption mismatch, old devices and so on
- Make changes one at a time, measure while walking, and revert to the settings you noted if things get worse

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for promoting the appropriate introduction and implementation of telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
