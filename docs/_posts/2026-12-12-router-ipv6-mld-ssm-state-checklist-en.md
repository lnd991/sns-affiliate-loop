---
layout: post
title: "Checklist for verifying how (S,G) state is created and removed in MLDv2 SSM"
description: "Where SSM (S,G) state is created (host, switch, router, PIM), how it is created by reports, kept alive by queries and responses, and which timers remove it. This article also covers check commands and how to revert."
category: network
translation_key: router-ipv6-mld-ssm-state-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-mld-ssm-state-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50079-router-ipv6-mld-ssm-state-checklist.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

Symptoms such as SSM (Source-Specific Multicast) video suddenly stopping, or router forwarding continuing for a while after you stop watching, are easier to isolate once you know "at which layer (S,G) state is created and when it disappears." Reading this together with [the MLDv2 SSM checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-checklist/) for basic terms, [the MLDv2 SSM source specification checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-source-checklist/), and [the IPv6 multicast routing check](/sns-affiliate-loop/en/2026/12/12/router-ipv6-multicast-routing-checklist/) will help connect the pieces.

## What is "state"

(S,G) state does not live in one place; it exists separately at each layer.

| Layer | Unit of state | Main holder |
| --- | --- | --- |
| Host | Interface + G + source list (INCLUDE/EXCLUDE and timers) | PC, smartphone, STB |
| Snooping switch | G (and S on some models) + ports | L2 switch |
| Router MLD | Interface + G + source list | Querier |
| PIM | (S,G) or (*,G) forwarding entries | Multicast router |

MLD join state and PIM forwarding state are different things, each with its own timers. When something "remains after closing the application," look separately at which layer's state remains.

## Created by reports

State is created on the host when it joins, and is announced immediately in MLDv2 reports (ICMPv6 type 143). Routers receive the reports and build their listener lists, and switches learn ports by snooping. SSM centers on INCLUDE records; ALLOW_NEW_SOURCES and MODE_IS_INCLUDE add (S,G). In the SSM range, EXCLUDE is not used, and compliant routers ignore it (RFC 4604).

If multiple applications or hosts join the same G, their state is merged into one. Closing one does not remove (S,G) while another participant remains.

## Kept alive by queries

By default the querier sends a general query (type 130) about every 125 seconds, and hosts return reports within the response time. These responses refresh the router's group timer and keep the state alive. In other words, queries do not hold state directly; the flow is query → response → timer refresh.

For source-specific queries, S flag 0 refreshes the source timers and 1 does not. The S flag is 1 bit that suppresses processing on the router side; it does not rewrite the host's source list.

## Removed by timers

Once the last response stops, each layer's timer expiry removes the state. Typical defaults are as follows (they can be changed per device or configuration).

| Item | Typical default |
| --- | --- |
| Group Membership Interval (GMI) | 260 seconds (query interval 125 seconds × robustness 2 + response interval 10 seconds) |
| Source timer (LLQI) | About 2 seconds (LLQI 1 second × robustness) |
| Older-version querier detection | 260 seconds (receiving an MLDv1 query switches to compatibility mode) |
| PIM Join/Prune hold time | 210 seconds (RFC 7761 default) |
| Snooping group timer | Depends on the model (often equivalent to GMI) |

PIM (S,G) tends to persist while data is flowing, so forwarding may continue for a while even after the MLD join is gone. Conversely, even with a join in place, traffic is not forwarded if it fails the RPF check.

## Relationship with PIM

Once MLD confirms a receiver, the router sends a PIM (S,G) Join upstream. SSM does not need an RP and builds the tree along the route to the source (RPF). When the receiver leaves, a Prune is sent, and the state disappears after the Join/Prune hold time passes. Unlike MLD, the state is kept alive by traffic while data continues to flow.

## How to check

Before changing anything, record the target interface, S, G, the application, the MLD version, the SSM range, the PIM mode and the timer settings.

1. In Wireshark, follow `icmpv6.type == 143` and read the record type and source list
2. With `icmpv6.type == 130`, look at Number of Sources and the S flag in queries
3. On hosts, check joins with Linux `ip -6 maddr show` and Windows `netsh interface ipv6 show joins` (supplement source details with `/proc/net/igmp6` or captures)
4. On the switch, look at G and ports with something like `bridge mdb show`
5. On the router, use commands equivalent to `show ipv6 mld groups detail`, `show ipv6 mroute` and `show ipv6 pim` to see (S,G) and (*,G) (varies by model)
6. Measure the time from stopping playback until the entry disappears, and compare it with the default of about 260 seconds
7. Play for real and confirm both the join display and reception

## How to revert

Revert one change at a time, and note the date/time and setting values. First close tabs and background processes that use the same group and confirm the join disappears. Then restore the MLD version, SSM range, PIM mode and timers to the recorded values, save, and restart the device if needed.

After restarting, recheck IPv6 address acquisition, joined groups and video playback, and capture reports again to see whether the type and sources are as intended. On models that can export settings, exporting before changes makes isolation easier.

## Summary

- (S,G) state is managed separately by host, switch, MLD and PIM, each with its own timers
- State is created by reports at join time, and responses to queries refresh the router-side timer
- When responses stop, state disappears after GMI (default 260 seconds) and so on; PIM state disappears after the Join/Prune hold time
- The S flag in source-specific queries suppresses timer refresh; it does not rewrite the list
- Check in the order report → host → switch → router, and when reverting, stop the processes before restoring settings

## References

- IETF "RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6": [Page](https://datatracker.ietf.org/doc/rfc3810/) (checked: 2026-12-13)
- IETF "RFC 4604: Using Internet Group Management Protocol Version 3 (IGMPv3) and Multicast Listener Discovery Protocol Version 2 (MLDv2) for Source-Specific Multicast": [Page](https://datatracker.ietf.org/doc/rfc4604/) (checked: 2026-12-13)
- IETF "RFC 4607: Source-Specific Multicast for IP": [Page](https://datatracker.ietf.org/doc/rfc4607/) (checked: 2026-12-13)
- IETF "RFC 7761: Protocol Independent Multicast - Sparse Mode (PIM-SM)": [Page](https://datatracker.ietf.org/doc/rfc7761/) (checked: 2026-12-13)
- IETF "RFC 4541: Considerations for IGMP and MLD Snooping Switches": [Page](https://datatracker.ietf.org/doc/rfc4541/) (checked: 2026-12-13)
