---
layout: post
title: "Checklist for checking IPv6 MLD fast leave"
description: "For MLD snooping fast leave: this organizes its relationship with the last listener query, how behavior changes when enabled or disabled, how to tell when video cuts out, how to check, and how to restore."
category: network
translation_key: router-ipv6-mld-fast-leave-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-mld-fast-leave-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-9054.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

IPv6 multicast video or meetings sometimes cut out right after changing channels or when another device stops watching. One cause is "MLD Snooping Fast Leave" on switches and access points. To grasp how it works and its side effects, it helps to read [the checklist before enabling IPv6 MLD snooping](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-snooping-checklist/), [the checklist for checking IPv6 MLDv2 queries (Listener Query)](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-listener-query-checklist/), and [the checklist for checking IPv6 MLD](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-checklist/) for the basic terms.

## What is fast leave

Fast leave is a setting that removes a port from a group immediately when a leave message arrives from a device. The target is Done (ICMPv6 type 132) for MLDv1, or a state change report with no remaining reception interest (type 143) for MLDv2. Ordinary snooping checks "is anyone really still watching" before removing, but fast leave skips that check and removes at once. Device makers label it "Immediate Leave," "Fast Leave" and so on.

## Relationship with the last listener query

A switch that receives a leave normally sends a specific query to the target group (last listener query). If there is no response, it sends it the number of times given by the robustness variable (default 2) at the last listener query interval (LLQI, default 1 second), for a total wait of about 2 seconds. Fast leave is a setting that skips this query and wait entirely.

A similar but different knob is shortening LLQI. Shortening LLQI keeps the query but reduces only the wait. It is easier to distinguish them as: fast leave "doesn't check," LLQI shortening "checks but faster."

## How behavior changes when enabled or disabled

| Setting | Behavior after a leave | When it fits | Caution |
| --- | --- | --- | --- |
| Disabled | Sends a specific query, and removes in about 2 seconds if there is no response | Multiple appliances on one port: hub, AP, another switch | Switching is a little slower and the old stream tends to linger |
| Enabled | Removes immediately after the leave | Only one device on the port (e.g., an STB connected directly) | If other viewers are on the same port, they are removed too |

Fast leave assumes "one device per port." In a layout where multiple devices are behind one port, one device's leave stops reception for all the others.

## When video cuts out

If video freezes or stops, suspect the following in order.

- Multiple viewing devices behind a Wi-Fi access point, hub or another switch, where one device stopping stops everyone
- Wireless multicast-to-unicast conversion or an MLD proxy treating multiple clients as one port
- Rapid channel switching, where a join doesn't arrive right after the leave and video doesn't return until the next query
- MLDv1 report suppression, where remaining viewers don't respond and get removed
- Conversely, with fast leave disabled and a long LLQI, the old stream keeps flowing after switching and squeezes bandwidth

If "stopping one device stops the other," fast leave's collateral removal is the quickest thing to suspect.

## How to check

1. Look for items like "MLD Snooping Fast Leave" or "Immediate Leave" in the admin screen, and record the per-VLAN and per-port values plus the default.
2. Watch the same video on two devices on the same port (or under the same AP), stop one, and see whether the other stops.
3. In Wireshark, follow `icmpv6.type == 130 || icmpv6.type == 132 || icmpv6.type == 143` and check whether a specific query to the group (Multicast Address other than 0) appears right after the leave. If not, fast leave is probably in effect.
4. In the switch's group list, see whether the entry disappears immediately after the leave or remains for about 2 seconds.
5. On devices, check joined groups with `netsh interface ipv6 show joins` on Windows or `ip -6 maddr show` on Linux.
6. Try video, meetings, device discovery and IPv6 ping across the board.

## How to roll back

Record the values before the change (VLAN, port, default) and the results you observed, with date and time. If a problem appears, revert one thing at a time, save, reboot, and reconnect devices. Confirm that IPv6 address acquisition, ping, video and device discovery are back, and measure again the time until join information disappears after a leave. If you touched LLQI, reverting it separately from fast leave makes isolation easier.

## Summary

- Fast leave removes a port immediately after a leave, skipping the last listener query
- Shortening LLQI "keeps the check," while fast leave "skips the check": different roles
- In layouts with multiple devices per port, enabling it can stop video for the others as collateral
- Confirm whether it is enabled with two simultaneous viewers and a specific query in Wireshark
- Record values before the change, and after reverting recheck video and the leave time

## References

- IETF "RFC 4541: Considerations for IGMP and MLD Snooping Switches": [Page](https://datatracker.ietf.org/doc/rfc4541/) (checked: 2026-12-13)
- IETF "RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6": [Page](https://datatracker.ietf.org/doc/rfc3810/) (checked: 2026-12-13)
- IETF "RFC 2710: Multicast Listener Discovery (MLD) for IPv6": [Page](https://datatracker.ietf.org/doc/rfc2710/) (checked: 2026-12-13)
