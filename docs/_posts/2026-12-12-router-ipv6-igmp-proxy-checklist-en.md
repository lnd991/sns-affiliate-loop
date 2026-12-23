---
layout: post
title: "Checklist before configuring an IGMP/MLD proxy for IPv6"
description: "For an IGMP/MLD proxy that aggregates IPv6 multicast toward upstream: this organizes when you need one, how MLD works, verifying that it is enabled, isolating problems, and how to roll back."
category: network
translation_key: router-ipv6-igmp-proxy-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-igmp-proxy-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1256.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When you handle multicast for video delivery or device discovery over IPv6, the router admin screen may have items such as "IGMP proxy," "MLD proxy" or "multicast proxy." This function aggregates downstream receivers' join information and passes it upstream, and duplicates data arriving from upstream only to the downstream ports that need it. We organize what to look at before and after configuring it together with [the checklist for checking IPv6 MLD](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-checklist/), [the checklist before enabling IGMP snooping](/sns-affiliate-loop/en/2026/12/12/router-igmp-snooping-checklist/), and [home network troubleshooting](/sns-affiliate-loop/en/2026/12/12/home-network-troubleshooting-checklist/).

## What is multicast

Multicast is communication that delivers from one source to multiple receivers at the same time. Receivers announce "I want to receive this group" with IGMP in IPv4, and with MLD (Multicast Listener Discovery), part of ICMPv6, in IPv6. Ordinary web browsing is one-to-one unicast, but IPTV, in-home video transfer, and discovery of printers and smart appliances depend on multicast.

## When a proxy is needed

- You want to watch IPTV (building-wide or ISP delivery) through the router, but the upstream home line doesn't provide multicast routing
- You have VLANs or separate segments below the router and want to combine multiple downstream devices' joins into one upstream
- The router has no multicast routing such as PIM, and you want to forward using only IGMP/MLD information

Whereas snooping narrows forwarding destinations within an L2 switch, a proxy aggregates joins toward upstream at an L3 boundary. At home it may appear as an item to enable "when IPTV doesn't show."

## How MLD works

- MLD is an ICMPv6 message: type 130 is a query, 131 an MLDv1 report, 132 an MLDv1 leave, and 143 an MLDv2 report
- A querier (the one asking) periodically sends queries, and devices return their joins
- A proxy acts as the router side on downstream interfaces and as the host side on the upstream interface (RFC 4605)
- The basic setup is one upstream and multiple downstream. If the direction is wrong, nothing is forwarded
- To forward downstream, the proxy must be the querier on that link. Querier election is won by the smaller IP address, so address design matters too
- There is no mechanism to prevent upstream loops. Configuring proxies in both directions can create a loop

## Checks before you start

| Item to check | What to confirm |
| --- | --- |
| Purpose and functions that must not stop | Have you written out functions that depend on multicast, such as video delivery, device discovery and meetings? |
| Upstream support | Does the ISP or building line support multicast delivery? Did you check the modem or ONU settings too? |
| Device support | Does the router admin screen have IGMP/MLD proxy items, and did you check the firmware version? |
| Upstream/downstream direction | Have you decided which interfaces are upstream and which are downstream, and are they not reversed? |
| Duplicate queriers | Are devices other than the proxy also sending queries? Is there more than one querier? |
| Combination with snooping | If downstream switches use MLD snooping, did you check how unknown groups are handled? |
| Rollback | Have you recorded the before-change enabled/disabled state, target interfaces and MLD version, and decided on a restore procedure? |

## Verifying activation

After saving, first confirm that each device can get an IPv6 address and that ordinary web browsing works. Next, look at joined groups. On Windows use `netsh interface ipv6 show joins`, on Linux `ip -6 maddr show`, to list the IPv6 multicast addresses a device is receiving. On the router side, check the multicast routes and forwarding table (such as `ip -6 route`).

Then try video playback, printer and smart appliance discovery, and online meetings one by one. In Wireshark, `icmpv6.type == 130 || icmpv6.type == 131 || icmpv6.type == 132 || icmpv6.type == 143` lets you follow queries and reports. Displays update after join messages, so even if it looks empty, reconnect the target device and look again.

## Isolating problems

| Symptom | What to suspect |
| --- | --- |
| No video at all | Upstream doesn't support multicast, the proxy direction is wrong, or the IPv6 firewall blocks ICMPv6 130–143 |
| Stops partway | Missing or duplicate querier, MLDv1 and v2 mismatch, or multicast not reaching across the Wi-Fi segment |
| Only some devices can't receive | Snooping misses, device power-saving settings, or wireless multicast conversion |
| The whole network is heavy or unstable | A loop from duplicate proxy configuration, or unknown groups being forwarded to all ports |
| Other IPv6 communication broke too | Revert the proxy change once, and also suspect effects on RA or NDP, or ICMPv6 filter changes |

Changing one thing at a time and noting the date and setting values makes it easier to narrow down the cause.

## How to roll back

To restore, put the recorded values back, save, reboot the device, reconnect devices, and then recheck both IPv6 address acquisition and the main functions. On models that can export or back up settings, take one before changing anything. For work with wide impact, pick a time of day and tell the people you live with first.

## Summary

- A proxy is basically one upstream and multiple downstream; check the direction and duplicate queriers first
- Write out the functions that must not stop before the change, and after it test joined groups and main functions one by one
- Also suspect loops and ICMPv6 blocking; record the setting values so you can revert one at a time

## References

- IETF "RFC 4605: IGMP/MLD-Based Multicast Forwarding (IGMP/MLD Proxying)": [Page](https://datatracker.ietf.org/doc/rfc4605/) (checked: 2026-12-13)
- IETF "RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6": [Page](https://datatracker.ietf.org/doc/rfc3810/) (checked: 2026-12-13)
- IETF "RFC 4541: Considerations for IGMP and MLD Snooping Switches": [Page](https://datatracker.ietf.org/doc/rfc4541/) (checked: 2026-12-13)
