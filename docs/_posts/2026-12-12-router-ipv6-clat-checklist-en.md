---
layout: post
title: "Checklist before setting up CLAT (464XLAT)"
description: "For CLAT (464XLAT), which lets IPv4-only apps through on an IPv6-only line: how it works, its relationship with NAT64 and DNS64, impact, supported devices, where to configure it, and how to revert."
category: network
translation_key: router-ipv6-clat-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-clat-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1076.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

On an IPv6-only line, CLAT (464XLAT) may operate for apps that speak only IPv4. The name sounds difficult, but if you separate the conversion roles, there aren't that many places to check. For IPv6 settings themselves, see [Checklist before changing router IPv6 settings](/sns-affiliate-loop/en/2026/12/12/router-ipv6-settings-checklist/); for name resolution, see [Checklist before changing router IPv6 DNS settings](/sns-affiliate-loop/en/2026/12/12/router-ipv6-dns-checklist/); and for isolating problems, see [Home network troubleshooting checklist](/sns-affiliate-loop/en/2026/12/12/home-network-troubleshooting-checklist/).

## Checks before you start

| Item | What to check |
| --- | --- |
| Understanding how it works | Is the division of roles right: CLAT converts on the device side, NAT64 (PLAT) on the line side? |
| Relationship with NAT64 and DNS64 | Which configuration do you need: NAT64 alone, DNS64 alone, or including CLAT? |
| Impact on IPv4-only apps | Do apps that specify IPv4 addresses directly, games, VPN or internal systems need to work? |
| Supported devices | Does the device OS support CLAT, and does the router support NAT64 or 464XLAT? |
| Where to configure | Device side, the router admin screen, or automatic from the provider? |
| How to revert | Have you noted the values before changes, DNS settings, backup and restore procedure? |

### How it works

464XLAT combines two conversions. CLAT on the device side receives traffic from apps that speak only IPv4 and repackages it into a form that can be carried over IPv6. NAT64 (PLAT) on the line side converts that to IPv4 and delivers it to the destination, and the return goes through the reverse. The app still sees IPv4 addresses, so the advantage is that app settings don't need changing.

### Relationship with NAT64 and DNS64

NAT64 is the converter at the IPv6/IPv4 boundary. DNS64 synthesizes AAAA records for domain names that only have IPv4 addresses, so apps can connect over IPv6. CLAT differs in that it can handle communication that specifies IPv4 addresses directly, without going through that name resolution. In other words, CLAT alone won't get traffic through without NAT64, and DNS64 alone can't handle apps that specify addresses directly.

### Impact on IPv4-only apps

Most vulnerable are apps that write IPv4 addresses directly, old games, VPNs, devices that assume port forwarding, and internal systems. With CLAT most work as-is, but things that listen for inbound connections or assume fixed IPs may not. Write out first "which apps would be affected", and check the essential ones first.

### Supported devices

Check whether the device OS has CLAT (some OSes such as Android support it by default) and whether the router supports NAT64/DNS64 or 464XLAT. If your provider supplies it, be careful not to configure it twice on your side. If the line already works over IPv4, you often don't need CLAT.

### Where to configure

Configuration may happen automatically on the device, in the NAT64/DNS64 items on the router admin screen, or on the provider side. Understand first where it is enabled, and don't enable the same function in two places.

### How to revert

Before working, note the values on the screens you change, screenshots, DNS settings, the router backup and the restart procedure. Change one setting at a time, and confirm both IPv4-only apps and ordinary web browsing work as before before moving on.

## Checks after setup

1. Try connecting from an IPv4-only app.
2. Use an IPv6 test page to see whether IPv6 communication itself passes.
3. Check on page display whether name resolution has slowed.
4. Measure speed and latency at different times of day and compare with before.
5. Review settings for any unnecessary ports visible from outside.
6. If there are problems, revert to the original values and confirm IPv4 communication works.

## Summary

- CLAT converts on the device side and NAT64 (PLAT) on the line side; IPv4-only apps get through only when both are in place
- DNS64 supplements name resolution, and CLAT is needed for communication that specifies addresses directly
- Note the values before changes, DNS and backup, and change one thing at a time while staying able to revert

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the Appropriate Introduction and Implementation of Telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
