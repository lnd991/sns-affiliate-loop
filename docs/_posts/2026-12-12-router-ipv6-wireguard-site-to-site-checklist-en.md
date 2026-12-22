---
layout: post
title: "What to check before building a site-to-site WireGuard connection"
description: "Before connecting two sites with WireGuard, this guide covers the ranges you want to communicate, the roles of both ends, designing AllowedIPs, handling IPv6 prefixes, checking routes, and how to revert."
category: network
translation_key: router-ipv6-wireguard-site-to-site-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-wireguard-site-to-site-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1116.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Connecting the LANs of two sites, such as home and office, is called a site-to-site connection. Each site's router or always-on device becomes the WireGuard gateway and relays traffic between them. Unlike connecting from a single device, both sites need a design for "which ranges toward the other side go through the tunnel". The basics are in [What to check before using WireGuard over IPv6](/sns-affiliate-loop/en/2026/12/12/router-ipv6-wireguard-checklist/). If you use multiple lines, also read [What to check before using multiple IPv6 lines](/sns-affiliate-loop/en/2026/12/12/router-ipv6-multi-wan-checklist/), and if you want to organize address assignment first, [What to check before designing your home network's IP addresses](/sns-affiliate-loop/en/2026/12/12/home-network-ip-planning-checklist/).

The key point of site-to-site is not the tunnel itself but "which range goes where". If the LAN ranges of the two sites overlap, traffic cannot tell where to go and gets lost. First write out the IPv4 and IPv6 ranges of both sites and check for overlap.

## What to check before setup

| Item | What to check |
| --- | --- |
| Purpose and traffic ranges | List what you want to share (file shares, internal systems, surveillance cameras, etc.), and pass only the addresses and ports you need |
| Roles of both ends | Decide which side accepts, which can have a fixed address, and which can stay on; create keys separately at each site |
| Designing AllowedIPs | Write the other side's LAN range in each peer, and organize ranges and directions in a list |
| Handling IPv6 prefixes | Decide whether each site's prefix overlaps, whether it changes due to the provider, and whether to use a fixed ULA |
| Checking routes | Check the routing table, forwarding permission, and the ranges the firewall lets through |
| Reverting | Save the settings before changes, and prepare the worker, procedure, and contact method for when you cannot revert remotely |

In WireGuard, AllowedIPs means "the address ranges accepted from and sent to this peer". On site A's gateway, write site B's LAN range in the B-side peer; on site B, write A's range in the A-side peer. If you put only the tunnel address here, the gateways connect but traffic does not flow to the devices beyond. Conversely, `0.0.0.0/0` and `::/0` send even internet traffic into the tunnel, so avoid them for site-to-site.

With IPv6, each site usually receives a separate prefix from its provider. You write the other site's prefix statically in AllowedIPs, but if it changes on reconnection and the real address no longer matches, communication fails. If that worries you, one approach is to run the inside of the site on a fixed ULA and leave only internet-facing addressing to the provider prefix. Before deciding, check in the admin screen or contract documents when and why the prefix changes.

## Checking after setup

Once connected, check with `wg show` and similar that the handshake succeeded, and run `ping` from devices at both sites to the other side's equipment. For IPv6 use `ping6` or `ping -6`, and specify an address directly instead of a name to isolate name resolution effects. If there is no reply, go from the top: whether the other range is in the routing table, whether forwarding is enabled, and whether the firewall allows it through.

Once reachable, follow the path with `traceroute` and confirm it goes through the intended gateway. Compare with the VPN off to check that internet traffic is not being sucked into the tunnel. If small data passes but large data stalls, suspect the MTU. Finally, record how to review things when the prefix changes, and the procedure to revert the settings.

## Summary

- Write out both sites' address ranges first, confirm they do not overlap, and decide the ranges you want to pass
- Write the other side's LAN ranges in AllowedIPs, treat `0.0.0.0/0` and `::/0` with care, and prepare for IPv6 prefix changes with a ULA or a review procedure
- Check reachability, routes, and MTU in order, and always keep the pre-change settings and a way back

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the proper introduction and implementation of telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
