---
layout: post
title: "Checklist for checking an IPv6 MLD proxy"
description: "For an MLD proxy that relays IPv6 multicast joins upstream: this organizes how its role differs upstream and downstream, host-side and router-side settings, how it differs from an IGMP proxy, and how to verify and roll back."
category: network
translation_key: router-ipv6-mld-proxy-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-mld-proxy-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1392.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When you use multicast for IPv6 video delivery or device discovery, the router admin screen may show items like "MLD proxy" or "IGMP/MLD proxy." An MLD proxy aggregates downstream devices' joins to wanted groups and passes them upstream, and duplicates multicast arriving from upstream to the downstream interfaces that need it. We organize what to look at before and after configuring it together with [the checklist for checking IPv6 MLD](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-checklist/), [the checklist before configuring an IGMP/MLD proxy for IPv6](/sns-affiliate-loop/en/2026/12/12/router-ipv6-igmp-proxy-checklist/), and [the checklist before enabling MLD snooping](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-snooping-checklist/).

## What is an MLD proxy

MLD (Multicast Listener Discovery) is the ICMPv6 mechanism by which receivers announce group joins in IPv6. A proxy combines join information collected downstream into a single report to the upstream multicast router, and forwards data coming from upstream to the downstream interfaces that have joins. The concept is defined in RFC 4605 and is common to both IGMP and MLD.

Whereas snooping narrows forwarding destinations within an L2 switch, a proxy aggregates upstream joins at an L3 boundary. It is not a replacement for multicast routing such as PIM; it only relays join information and does limited forwarding.

## Upstream and downstream roles

| Interface | Proxy behavior | Main activity |
| --- | --- | --- |
| Upstream (WAN, toward the upper router) | Host side | Sends reports aggregating downstream joins, responds to queries, announces leaves |
| Downstream (LAN, toward devices) | Router side | Sends queries to learn participants, processes reports and leaves, duplicates data for joined groups |

RFC 4605 assumes one upstream and multiple downstream. If the direction is reversed, nothing is forwarded. Also, on downstream links the proxy normally acts as the querier, and if another device claims to be querier, join information may become unstable. Querier election generally favors the smaller IPv6 address.

## Host-side and router-side settings

Admin screen labels vary by model: "upstream/downstream," "WAN/LAN," "host/router," "proxy upstream interface" and so on. Check the following.

- Is the interface you designated as upstream the one that carries multicast?
- Is the one designated downstream on the LAN side where receiving devices are? All of them if there are several?
- Does the MLD version (v1/v2) match devices and upstream? Source-specific multicast (SSM) assumes MLDv2
- If IGMP proxy and MLD proxy are separate items, are you enabling only the MLD side for IPv6?
- Have you configured proxies in both directions on the same link? There is no loop prevention, so double configuration is a source of instability
- Is the downstream querier setting a separate item? Does it conflict with the snooping-side querier?

## Difference from an IGMP proxy

| Item | IGMP proxy | MLD proxy |
| --- | --- | --- |
| Target | IPv4 | IPv6 |
| Protocol | IGMPv1/v2/v3 | MLDv1/v2 (ICMPv6 130/131/132/143) |
| Group address | 224.0.0.0/4 | ff00::/8 |
| Main uses | IPv4 IPTV, device discovery | IPv6 IPTV, multicast delivery |

The concept of the role is the same RFC 4605, and many routers offer both together as "IGMP/MLD proxy." However, IPv6 has communication that uses link-local (ff02::/16) multicast, such as neighbor discovery (NDP) and DHCPv6. Link-local traffic doesn't cross the router, so it isn't a target of proxy forwarding. While there is less worry about directly breaking NDP than with snooping, the difference is that multicast app problems more often come from the proxy direction or MLD version mismatch.

## How to check

1. Before changing, record enabled/disabled, upstream/downstream assignment, MLD version and querier settings, and back up settings on models that can export them.
2. Check that devices obtain IPv6 addresses and that ping to the gateway works.
3. Check joined groups. Windows `netsh interface ipv6 show joins`, Linux `ip -6 maddr show`.
4. In Wireshark, follow `icmpv6.type == 130 || icmpv6.type == 131 || icmpv6.type == 132 || icmpv6.type == 143` and see whether queries go downstream and reports flow upstream.
5. If the router admin screen has a group list or forwarding table, check whether the viewing device appears as a participant.
6. Try video playback, printer and smart appliance discovery, and online meetings one by one.
7. If it doesn't work, suspect in order: upstream line multicast support, wrong direction, ICMPv6 130/131/132/143 being blocked, and MLDv1/v2 mismatch.

The joined group list updates after join messages, so even if it looks empty, reconnect the target device and look again.

## How to roll back

If a problem appears, revert changes one at a time and note the date and setting values. Restore the recorded values, save, reboot the router, reconnect devices, and then recheck both IPv6 address acquisition and the main functions. Trying whether the symptom disappears when you disable the proxy makes it easier to isolate whether the proxy is the cause. For work with wide impact, pick a time of day and tell the people you live with first.

## Summary

- An MLD proxy acts as a host upstream and a router downstream, relaying join information
- The basic setup is one upstream and multiple downstream; check the direction, MLD version and duplicate queriers first
- Test devices' joined groups and the main functions one by one, and record settings so you can roll back

## References

- IETF "RFC 4605: IGMP/MLD-Based Multicast Forwarding (IGMP/MLD Proxying)": [Page](https://datatracker.ietf.org/doc/rfc4605/) (checked: 2026-12-13)
- IETF "RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6": [Page](https://datatracker.ietf.org/doc/rfc3810/) (checked: 2026-12-13)
- IETF "RFC 2710: Multicast Listener Discovery (MLD) for IPv6": [Page](https://datatracker.ietf.org/doc/rfc2710/) (checked: 2026-12-13)
- IETF "RFC 4291: IP Version 6 Addressing Architecture": [Page](https://datatracker.ietf.org/doc/rfc4291/) (checked: 2026-12-13)
