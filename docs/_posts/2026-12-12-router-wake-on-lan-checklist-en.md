---
layout: post
title: "Checklist before using Wake-on-LAN"
description: "Before starting a PC remotely with Wake-on-LAN, this guide covers BIOS/UEFI and OS settings, how to find the MAC address, router pass-through settings, whether you are on the same network or starting from outside, security, and how to revert."
category: network
translation_key: router-wake-on-lan-checklist
lang: en
permalink: /en/2026/12/12/router-wake-on-lan-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-931.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Wake-on-LAN (WoL) is used when you want to start a desktop PC from a remote place or connect to a home NAS from outside. WoL sends a "magic packet" containing the MAC address of the device you want to start, and the device receives it and powers on. Conditions must be met on both the PC side and the network side, and it may not work with only one. For the router entrance check [initial settings in the admin screen](/sns-affiliate-loop/en/2026/12/12/router-admin-settings-checklist/), for fixing IPs [DHCP reservations](/sns-affiliate-loop/en/2026/12/12/router-dhcp-reservation-checklist/), and for how far to expose things [your home network's security settings](/sns-affiliate-loop/en/2026/12/12/home-network-security-checklist/) first to make the decision easier.

The magic packet consists of six bytes of `FF` followed by the MAC address repeated 16 times, usually sent over UDP port 9 (or 7). The sender only sends; nothing comes back to say it started. Check sending and starting separately.

## What to check before setup

| Item | What to check |
| --- | --- |
| PC support | Is there a Wake on LAN item in BIOS/UEFI? Is it wired LAN, or WoWLAN-capable? |
| MAC address | Have you noted the wired LAN adapter's MAC address with `ipconfig /all` or `getmac /v`? Do you assume a wired connection? |
| State to wake from | Whether you wake from sleep (S3), hibernation, or power off (S5). Is fast startup enabled? |
| Router side | Same network or from outside? If outside, port forwarding (UDP 9 etc.) or the built-in WoL feature? Is the IP fixed? |
| Range of waking | From another device at home, from outside, or via VPN? Do you really need it reachable from outside? |
| Security and reverting | Do you understand WoL has no authentication? Will you leave the forward open? Have you recorded the settings before changes? |

## Checking after setup

On the PC side, enable the item in BIOS/UEFI, and in Windows open the network adapter's properties in Device Manager. Under Advanced, enable "Wake on Magic Packet" and turn off pattern-match wake to avoid unintended starts. On the Power Management tab, also check the items that allow the device to wake the computer. If fast startup is enabled, power off is treated as hibernation and wake from S5 may not work, so turning it off once makes isolation easier. Item names differ by model and version, so adapt them.

Note the wired adapter's MAC address. You can check it under "Physical Address" in `ipconfig /all` or with `getmac /v`; note the difference between hyphen and colon separators, and match the sending tool's format.

Test from another device on the same LAN. Try sleep, hibernation, and power off separately, and record which states can be woken. On the same network, the packet usually reaches the broadcast address without port forwarding.

To wake from outside, point UDP 9 at the PC's fixed IP with router port forwarding. If the IP changes it will not arrive, so fix it with a DHCP reservation. WoL has no authentication, though, and once opened anyone can send a magic packet. Use a VPN if possible, and if the router has a WoL feature you can avoid opening a forward. Turn it off when not in use.

Prepare reverting steps for each place. If you record the original values for BIOS/UEFI, the adapter's advanced settings and power management, fast startup, port forwarding, and DHCP reservation in that order, you can restore them. Port forwards are easy to forget, so note the date opened and the purpose.

## Summary

- Organize the PC-side BIOS/UEFI and adapter settings, and the state you wake from, first
- Note the wired LAN MAC address in the right notation, and test on the same network before considering waking from outside
- For waking from outside, prefer a VPN or the router's built-in feature, and if you open a forward, prepare a fixed IP and the revert steps

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the proper introduction and implementation of telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
