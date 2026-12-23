---
layout: post
title: "IPv6 MTU and MSS check checklist"
description: "When only large traffic stops in IPv6, this checklist covers the meaning of MTU and MSS, how PMTUD works, check commands, cautions when changing values, and how to revert."
category: network
translation_key: router-ipv6-mtu-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-mtu-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1021.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

In IPv6, routers along the path do not fragment packets. Traffic larger than what the path can carry does not arrive unless the sender shrinks it, so PMTUD (Path MTU Discovery) matters. Before touching settings, also see [the checklist before changing router IPv6 settings](/sns-affiliate-loop/en/2026/12/12/router-ipv6-settings-checklist/), [the checklist before isolating home network trouble](/sns-affiliate-loop/en/2026/12/12/home-network-troubleshooting-checklist/), and [the guide to measuring and reading home network latency (ping values)](/sns-affiliate-loop/en/2026/12/12/home-network-latency-checklist/).

MTU (Maximum Transmission Unit) is the maximum size of one IP packet, including the IP header; 1500 is common on Ethernet. The IPv6 header is 40 bytes, so there is 20 bytes less room for data than with IPv4. MSS (Maximum Segment Size) is the upper limit on data TCP can carry in one segment; with MTU 1500, around 1440 (1500 minus 40 and 20) is the guideline.

With PMTUD, when a router along the path decides "this cannot pass," it returns ICMPv6 "Packet Too Big" to the sender, and the sender reduces the size. Because IPv6 routers do not fragment, communication stops if this notification does not arrive. Blocking all ICMPv6 in a firewall can remove exactly this notification. The symptoms are characteristic: small traffic like ping passes and DNS resolves, yet web pages stall mid-load, TLS connections hang, and only large files or mail attachments fail. If trouble occurs only with a VPN or tunnel, encapsulation may make the MTU even smaller. Also note that TCP MSS adjustment does not work for UDP-based QUIC (HTTP/3).

## Check items before starting

| Check item | What to confirm |
| --- | --- |
| Current MTU | Values on each interface of hosts and routers (1500, or smaller with PPPoE or a tunnel) |
| Minimum MTU on the path | Whether tracepath or similar can confirm the minimum along the path and the PMTUD result |
| MSS | Whether the MSS of TCP connections is reasonable given the MTU (around 1440 for MTU 1500) |
| ICMPv6 | Whether Packet Too Big (type 2) is blocked |
| Scope of symptoms | Whether only large traffic stops while small traffic passes, and whether UDP is affected too |
| Record before changes | Original values, screenshots, how to revert, whether a restart is needed |

## Checking after configuration

First record the current state. On Windows, `netsh interface ipv6 show subinterfaces` lists MTUs, and you can try sizes with `ping -6 -l 1400 example.com` to find what passes. On Linux, see the MTU with `ip link show`, and check the path without fragmentation using `ping -6 -M do -s 1400 example.com` and `tracepath -6 example.com`. On macOS, use `ifconfig` and `ping6 -D -s 1400 example.com`. `-l` and `-s` are the data size excluding headers, so map them to MTU as "data size + 40 (IPv6) + 8 (ICMP)." On Linux, MSS can be checked with `ss -i`.

Change only one place at a time. Even after lowering the router's MTU, hosts may keep old values, so check the host side too after changes. MSS clamping works for TCP but not UDP. Extremely small values increase the header proportion and reduce effective speed, so match the minimum confirmed on the path.

To revert, restore the recorded original values in the admin screen, restart if needed, and try both small and large traffic. If you changed ICMPv6, also confirm that Packet Too Big passes. If it seems fixed but recurs within days, another device or tunnel is still a cause.

Related articles you can also check: [the IPv6 policy table checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-policy-table-checklist/), [the IPv4/IPv6 dual stack pre-check checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-dual-stack-checklist/), [the checklist for IPv6 prefixes changing or not changing](/sns-affiliate-loop/en/2026/12/12/router-ipv6-prefix-stability-checklist/), [the ICMPv6 "Packet Too Big" checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-packet-too-big-checklist/), and [the fiber-optic installation and activation checklist](/sns-affiliate-loop/en/2026/12/12/fiber-optic-installation-checklist/).

## Summary

- MTU is the limit of one IP packet; MSS is the TCP data limit. With IPv6's 40-byte header, MSS is around 1440 even at MTU 1500
- When only large traffic stops, suspect blocked ICMPv6 Packet Too Big and verify with ping sizes and tracepath
- Change one place at a time, record the original values and how to revert, and after reverting verify both small and large traffic

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the proper introduction and implementation of telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
