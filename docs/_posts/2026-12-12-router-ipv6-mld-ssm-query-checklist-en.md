---
layout: post
title: "Checklist for checking SSM when you receive an MLDv2 query"
description: "From the difference between MLDv2 general, group-specific and source-specific queries and how to read QRV, to checking steps when sources don't match in SSM and points to watch when restoring settings."
category: network
translation_key: router-ipv6-mld-ssm-query-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-mld-ssm-query-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50046-router-ipv6-mld-ssm-query-checklist.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When SSM (source-specific multicast) video stops, or playback continues but the router's (S,G) disappears, the cause may be in responding to MLDv2 queries rather than in the data path. A query only asks "who is receiving," and doesn't directly convey whether it is SSM. Here we organize query types and how to read QRV, the rules for responding to source-specific queries, checking, and rollback. For SSM basics, see [the checklist for checking MLDv2 SSM](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-checklist/); for each query field, [the checklist for checking IPv6 MLDv2 queries (Listener Query)](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-listener-query-checklist/); for terms, [the checklist for checking IPv6 MLD](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-checklist/); and for forwarding, [IPv6 multicast routing checks](/sns-affiliate-loop/en/2026/12/12/router-ipv6-multicast-routing-checklist/); reading them together makes the connections clear.

## What is a query

An MLDv2 query (Listener Query) is an ICMPv6 type 130 message sent by the querier. It is sent with hop limit 1, a link-local source address, and Router Alert, and anything not meeting these is discarded by devices. Devices don't answer right away; they wait randomly within the maximum response delay derived from the maximum response code, then respond with an MLDv2 report (type 143). In the SSM context, the key point is whether the group and source list in the query match the (S,G) the device joined.

## General and group-specific queries

Queries fall into three kinds by field combination.

- **General query**: Multicast Address 0 and Number of Sources 0. Periodically asks about all groups (about every 125 seconds by default)
- **Group-specific query**: group G in Multicast Address, no sources. Asks whether any device still wants to receive G
- **Source-specific query**: lists source addresses in addition to G. Asks about interest per (S,G)

In SSM, a group-specific query only tells you "is there a device that wants G." Whether reception from a particular source S continues can only be checked with a source-specific query. In an environment where only general queries flow, understand that source information can only come from device reports.

## QRV and the robustness variable

Queries contain QRV (Querier's Robustness Variable), 3 bits conveying the querier's robustness variable. Values are 0-7; 0 means "unspecified," and receivers use the default 2 or their own configured value. 8 or more can't be expressed and is sent as 0. The robustness variable is the basis for report retransmissions and wait time: larger tolerates packet loss better, but extends the time until join information disappears (MALI = RV×QI+QRI, 260 seconds by default) and delays leaves.

QRV is a querier-side value, separate from a device's own setting. Some implementations take a non-zero QRV into their timers, and others use local settings. When checking, record the query's QRV, the device or router's configured value, QQIC (query interval) and maximum response code separately, so you know which one you changed.

## Handling source-specific queries

A host keeps a filter mode and source list per "interface + group" (RFC 3810). The rules for responding to a source-specific query are:

- **INCLUDE**: respond only when there is an intersection between your sources and the query's sources, and include that intersection in the report. If the intersection is empty, don't respond
- **EXCLUDE**: respond if the query's sources include something not in the exclusion list. However, the SSM range (ff3x::/32) doesn't use EXCLUDE, and routers ignore it too (RFC 4604)

SSM apps normally join with INCLUDE(S), so if the query's sources differ from the actual S, the intersection is empty and no response goes out. Then the (S,G) timer expires and forwarding stops while playback continues. Also, if an MLDv1 querier is on the same link, MLDv2 hosts fall into compatibility mode and stop carrying source lists, so SSM is effectively treated as ASM. Check the query length too (24 octets = MLDv1, 28 or more = MLDv2). The S flag is one bit that suppresses router-side timer updates and doesn't rewrite the host's source list.

## How to check

Before changing, record G, S, target interface, app used, MLD version, QRV and robustness variable, PIM mode, and SSM range.

| Item to check | What to confirm |
| --- | --- |
| Query type | General, group-specific or source-specific. The contents of the source list |
| QRV and QQIC | Do the query values match the device/router settings? |
| Presence of responses | Is the INCLUDE intersection not empty? |
| Version | Is an MLDv1 querier mixed in, forcing compatibility mode? |
| (S,G) | Do the report, the data and the router entry point at the same S and G? |
| Rollback | Have you recorded the values and date, and can you check playback after reverting? |

1. In Wireshark, follow `icmpv6.type == 130` and read Multicast Address, Number of Sources, source addresses, QRV, QQIC, S flag and octet length
2. With `icmpv6.type == 143`, look at report types and source lists and match them against the query's sources
3. Compare whether the data packets' `ipv6.src` and `ipv6.dst` match the report's (S,G)
4. On devices, check joins with `netsh interface ipv6 show joins` on Windows or `ip -6 maddr show` on Linux (supplement source details with captures or `/proc/net/igmp6`)
5. On routers, use commands equivalent to `show ipv6 mld groups`, `show ipv6 mroute`, `show ipv6 pim`, `show ipv6 rpf <S>` to see (S,G) and the route to S (differs by model)
6. Actually play the video, and also measure the time until join information disappears after stopping

## How to roll back

Record QRV, robustness variable, query interval, MLD version, PIM mode, target interface and date from before the change. If a problem appears, revert one change at a time: first put the robustness variable back to the default 2, then restore version and PIM settings. If S mismatch is the cause, fix the app-side join target (S,G) before the router. Save, reboot the devices, reconnect devices, and recheck IPv6 address acquisition, `ping -6 ff02::1%<interface>`, joined groups and video playback. Capturing again and checking that responses go out to source-specific queries helps prevent recurrence.

## Summary

- Queries are ICMPv6 type 130 and don't directly convey whether it is SSM
- Group-specific queries go as far as G; source-specific queries check (S,G)
- QRV is a querier-side value from 0-7, with 0 unspecified. Larger values extend wait times
- INCLUDE hosts respond only when there is an intersection with the query's sources
- A mixed-in MLDv1 querier breaks SSM through compatibility mode, so check the version too
- Record values before the change, revert one at a time, and recheck playback

## References

- IETF "RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6": [Page](https://datatracker.ietf.org/doc/rfc3810/) (checked: 2026-12-13)
- IETF "RFC 4604: Using IGMPv3 and MLDv2 for Source-Specific Multicast": [Page](https://datatracker.ietf.org/doc/rfc4604/) (checked: 2026-12-13)
- IETF "RFC 4607: Source-Specific Multicast for IP": [Page](https://datatracker.ietf.org/doc/rfc4607/) (checked: 2026-12-13)
- IETF "RFC 4541: Considerations for IGMP and MLD Snooping Switches": [Page](https://datatracker.ietf.org/doc/rfc4541/) (checked: 2026-12-13)
