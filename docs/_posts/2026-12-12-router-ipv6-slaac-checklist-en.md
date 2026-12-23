---
layout: post
title: "Checklist before enabling SLAAC"
description: "The SLAAC mechanism and the RA A flag, privacy addresses, choosing between them and fixed addresses, where settings live, and how to revert."
category: network
translation_key: router-ipv6-slaac-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-slaac-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1045.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

SLAAC is the IPv6 mechanism by which hosts automatically build their own addresses from the prefix a router advertises. It connects without a distribution server, but if the advertisement and host settings do not line up, communication fails. Before touching anything, get the overall picture from [the router IPv6 settings checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-settings-checklist/), the current state from [the IPv6 connection checklist](/sns-affiliate-loop/en/2026/12/12/ipv6-connection-checklist/), and also look at [the DHCP reservation checks](/sns-affiliate-loop/en/2026/12/12/router-dhcp-reservation-checklist/) for fixed assignments.

## Check items before starting

| Check item | What to confirm |
| --- | --- |
| Purpose | Whether to connect hosts automatically, or give fixed addresses to a NAS or server |
| RA A flag | Whether the prefix A (Autonomous) flag is 1 or 0. If 0, SLAAC does not create addresses |
| M and O flags | Whether the M (addresses via DHCPv6) and O (extra information such as DNS) indications are set. They are different from A |
| Privacy addresses | Whether hosts are set to use temporary addresses. They change periodically, affecting access restrictions and logs |
| Choosing vs. fixed addresses | NAS, printers and servers use DHCPv6 reservations or static settings. PCs and smartphones can use SLAAC |
| Where settings live and how to revert | Whether to change the router's RA settings or the host's OS settings, and whether pre-change values and a backup were noted |

The A flag is part of RA prefix information and indicates "may hosts create their own addresses from this prefix?" L means on-link reachability, M means get addresses via DHCPv6, and O means get DNS and similar via DHCPv6; their meanings differ. Expecting SLAAC on the host side while A is 0 is a cause of missing addresses.

Privacy addresses avoid a fixed identifier derived from the MAC address and change after a period. Tracking is reduced, but changing addresses make access restrictions and log correlation harder. The setting location differs by OS, so decide which hosts you will use.

For devices that need fixed addresses, use DHCPv6 reservations or static host settings rather than SLAAC.

Settings split between the router's RA settings and the host's OS settings. Changing only one side gives unintended behavior, so decide first which to touch. Note the pre-change screens and config files, and reread the restore procedure.

## Checking after configuration

1. Display the address list on a host and see whether a SLAAC global address is present (Windows `ipconfig`, Linux `ip -6 addr`).
2. If a temporary address and a fixed address coexist, check which one is used for communication.
3. Receive the RA and see whether the prefix matches the router's settings.
4. Try communication via an IPv6 test page, and check both wired and Wi-Fi.
5. Review whether the IPv6 firewall is enabled and no unneeded ports are visible from outside.
6. On problems, restore the A/M/O flags, restart and verify communication.

Do not change multiple flags at once; trying one at a time makes the cause easier to isolate.

## Summary

- SLAAC depends on the RA prefix and A flag, so first check the combination of A, M and O flags
- Privacy addresses reduce tracking but change the address. Devices that need a fixed address should use DHCPv6 reservations or static settings
- Record pre-change values and a backup, and decide the post-change verification and revert steps before working

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the proper introduction and implementation of telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
