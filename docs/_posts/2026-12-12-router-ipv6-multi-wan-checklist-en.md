---
layout: post
title: "Checklist before configuring IPv6 multi-WAN (multiple lines)"
description: "Items to confirm before using two or more IPv6 lines: purpose, handling of per-line prefixes, route priority, failover conditions, where settings live, and how to revert."
category: network
translation_key: router-ipv6-multi-wan-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-multi-wan-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1088.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

With two lines, IPv4 can be handled relatively simply for load balancing or standby, but IPv6 is a bit different because a block of addresses (a prefix) is assigned per line. Before touching settings, read [the checklist before changing router IPv6 settings](/sns-affiliate-loop/en/2026/12/12/router-ipv6-settings-checklist/), [the checklist before configuring IPv6 prefix delegation (PD)](/sns-affiliate-loop/en/2026/12/12/router-ipv6-prefix-delegation-checklist/), and [the checks before creating a home network diagram](/sns-affiliate-loop/en/2026/12/12/home-network-diagram-checklist/), so that terms and the current setup are aligned.

In IPv6 multi-WAN, each line may deliver a different prefix. Hosts can receive addresses from both, so a mismatch such as "uplink on line A, downlink on line B" can cause stateful firewalls or VPNs to drop traffic. Drawing a single diagram before configuring, showing which prefix the router advertises to which LAN and which source address it uses to go out, makes decisions easier.

## Check items before starting

| Check item | What to confirm |
| --- | --- |
| Purpose | Why use a second line: speed, redundancy, separating specific services? If unclear, is single-line operation enough? |
| Prefix handling | Whether each line delivers a different prefix, whether both are advertised to the LAN, whether only one is used, or whether to delegate further to downstream routers |
| Route priority | Default route priority (metric), settings that split routes by source address, and whether traffic works when the return path differs |
| Failover | What detects a line failure (link down or reachability monitoring), time to switch, and whether old addresses remain after switching |
| Where settings live | Where per-WAN DHCPv6-PD, LAN-side RA, policy routes and health checks are in the admin screen |
| How to revert | A copy of current values, a settings backup, the steps to remove the second line and return to one, and how to verify afterwards |

Assume that each line delivers a separate prefix. If both are advertised on the same LAN, hosts choose a source depending on conditions and may go out on an unintended line. If you advertise only one, you need a flow that stops advertising the old one on switchover and moves to the new prefix. If hosts keep old addresses, they may keep using an unreachable path, so check how lifetimes are handled.

For route priority, check the metric values and policy routes that split paths by destination or application. If the source address and the exit line diverge, the return path may take another line and communication may fail. Also decide which line serves DNS.

Failover behaves differently depending on whether it detects a cable disconnection or periodically monitors reachability to the outside. Too fast and it flaps on temporary delay; too slow and work stops. Decide also that existing connections will drop on switchover, and how it behaves on failback.

Settings are often spread across separate screens: WAN-side DHCPv6-PD, LAN-side RA, policy routes, health checks. Item names differ by model, so look up the equivalent in the manual's glossary.

How to revert is the most important thing before starting. Save the current values, screenshots of the screens and a settings backup, and get to a state where you can remove just the second line and go back, before you begin.

## Checking after configuration

1. Check on the status screen that each WAN obtained a prefix.
2. Check the host's IPv6 addresses and the source actually used.
3. Try outbound connectivity and name resolution on both lines.
4. Unplug one cable and record the switch time and recovery.
5. Check that addresses from the old prefix do not remain after switching.
6. If there is a problem, remove the second line and confirm communication works on one.

Changing one thing at a time rather than several makes isolation easier.

Related articles you can also check: [the checklist before configuring IPv6 load balancing across multiple lines](/sns-affiliate-loop/en/2026/12/12/router-ipv6-load-balancing-checklist/), [the checklist before configuring IPv6 multicast DNS (mDNS)](/sns-affiliate-loop/en/2026/12/12/router-ipv6-multicast-dns-checklist/), and [the checklist before introducing IPv6 NPTv6](/sns-affiliate-loop/en/2026/12/12/router-ipv6-nptv6-checklist/).

## Summary

- Decide the purpose of the second line and whether to advertise both prefixes
- Check where each line's prefix is advertised, route priority and source, and switch conditions
- Record the values before changes and a backup, and check old addresses after switching and how to revert

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the proper introduction and implementation of telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
