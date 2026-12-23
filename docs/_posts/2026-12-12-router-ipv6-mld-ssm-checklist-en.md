---
layout: post
title: "Checklist for checking MLDv2 SSM (source-specific multicast)"
description: "This organizes how SSM works, INCLUDE/EXCLUDE modes, how to read source-specific queries and the S flag, checking steps in Wireshark, on devices and routers, and points to watch when restoring settings."
category: network
translation_key: router-ipv6-mld-ssm-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-mld-ssm-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-9031.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

SSM (Source-Specific Multicast) is a way of receiving not just "this group" but "this group from this source." As with IGMPv3 in IPv4, in IPv6 it is MLDv2 that carries the source specification. It is often used for video and internal delivery on home networks, and a misconfiguration produces the confusing state "can't play, but ping works." For basic terms, see [the checklist for checking IPv6 MLD](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-checklist/); for query details, [the checklist for checking IPv6 MLDv2 queries](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-listener-query-checklist/); and for router-to-router forwarding, read alongside [IPv6 multicast routing checks](/sns-affiliate-loop/en/2026/12/12/router-ipv6-multicast-routing-checklist/).

## What is SSM

SSM receives the pair of source address S and group address G, (S,G), as a "channel." Conventional ASM (Any-Source Multicast) joins a group regardless of who is sending and builds a tree through an RP (rendezvous point), whereas SSM knows the source from the start and doesn't need an RP. In IPv6, ff3x::/32 is reserved as the SSM group range, where x expresses scope (link-local scope falls within ff32::/32).

For SSM to work, all of these must be in place: devices can join specifying a source (MLDv2), switches can see that information (MLDv2 snooping), and if traffic crosses to another segment, routers can forward with PIM-SSM. If any one falls back to MLDv1 equivalent, devices are treated as joining the group with all sources, and it can't be narrowed as SSM intends.

## INCLUDE/EXCLUDE modes

An MLDv2 host keeps, per group, a "list of sources it wants to receive" and a mode.

- **INCLUDE**: receive only the sources in the list. An empty list means "receive nothing" (leave)
- **EXCLUDE**: receive all sources except those in the list. An empty list means "receive everything"

SSM apps normally join with an INCLUDE containing only the target source (for example INCLUDE(S)). Besides this state, reports contain records for mode changes (To_IN/To_EX) and source allow (Allow)/block (Block), readable in Wireshark as "Multicast Address Record" types. An empty EXCLUDE list receives all sources, so check you haven't ended up with unintentionally broad reception.

## Source-specific queries and the S flag

Besides queries that specify only a group, the querier may send source-specific queries listing sources: Number of Sources is 1 or more, followed by source addresses. The host compares this with its own mode and responds if, for INCLUDE, the intersection of its sources and the query's sources is non-empty, or for EXCLUDE, the query's sources removed from its set is non-empty.

The S flag (Suppress Router-Side Processing) is a bit in the query for suppressing router-side timer updates. It is 0 in the first specific query and becomes 1 on retransmissions. Note that it isn't a flag that stops host response processing or querier election, and don't blame it alone for SSM not working.

## How to check

Before changing, record the MLD version setting, PIM mode, the app's join target (S,G), and the target interface. Then check in the following order.

| Item to check | What to confirm |
| --- | --- |
| Device MLDv2 | Is the device on MLDv2, and can it send source-specific joins? |
| Group range | Is the group inside ff3x::/32? |
| App specification | Is it joining with a source specified (unspecified is treated as ASM)? |
| Snooping | Is the switch looking at MLDv2 report types? |
| Route and RPF | Is there a route to the source, and does the router's RPF check pass? |
| Rollback | Have you recorded the settings and join state before the change? |

1. In Wireshark, follow `icmpv6.type == 143` and read the record type (INCLUDE/EXCLUDE, Allow/Block) and source addresses
2. Look at queries with `icmpv6.type == 130`, and check Number of Sources and the S flag
3. On devices, check joined groups with `netsh interface ipv6 show joins` on Windows or `ip -6 maddr show` on Linux (supplement source details with Wireshark or `/proc/net/igmp6`)
4. On routers, look at (S,G) entries with commands equivalent to `show ipv6 mld groups`, `show ipv6 mroute`, `show ipv6 pim` (differs by model)
5. Actually play the video and confirm both the join display and playback

## How to roll back

If a problem appears, revert changes one at a time and note the date and setting values. If you pinned the MLD version, restore the recorded value; also restore the PIM mode and SSM range settings, save, reboot the devices and reconnect devices. Then recheck IPv6 address acquisition, joined groups and video playback. When you want to isolate whether snooping is the cause, some models have a setting to temporarily flood unknown multicast to all ports.

## Summary

- SSM receives with (S,G); in IPv6 the range is ff3x::/32 and no RP is needed
- Hosts keep an INCLUDE/EXCLUDE mode and source list, and the meaning of an empty list is reversed
- Source-specific queries and the S flag concern router-side control, not stopping host processing
- Check separately which of MLDv2, snooping, PIM-SSM and RPF is missing
- Record values before the change, revert one at a time, then recheck

## References

- IETF "RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6": [Page](https://datatracker.ietf.org/doc/rfc3810/) (checked: 2026-12-13)
- IETF "RFC 4607: Source-Specific Multicast for IP": [Page](https://datatracker.ietf.org/doc/rfc4607/) (checked: 2026-12-13)
- IETF "RFC 3678: Socket Interface Extensions for Multicast Source Filters": [Page](https://datatracker.ietf.org/doc/rfc3678/) (checked: 2026-12-13)
- IETF "RFC 3306: Unicast-Prefix-based IPv6 Multicast Addresses": [Page](https://datatracker.ietf.org/doc/rfc3306/) (checked: 2026-12-13)
