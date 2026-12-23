---
layout: post
title: "Checklist for checking MLDv2 listener reports in SSM"
description: "This organizes the structure of MLDv2 Listener Reports (type 143) and how to read record types, what INCLUDE/EXCLUDE mean in SSM, how multiple sources are consolidated, checking steps in Wireshark, on devices and routers, and how to roll back."
category: network
translation_key: router-ipv6-mld-ssm-listener-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-mld-ssm-listener-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50060-router-ipv6-mld-ssm-listener-checklist.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When SSM video won't play, looking inside the MLDv2 Listener Report the device is sending can reveal the cause. If a join is shown but nothing arrives, a misreading of the record type or source list is the likely suspect. SSM basics are in [the checklist for checking MLDv2 SSM](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-checklist/), how filters consolidate in [changes in MLDv2 filter mode and source lists](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-filter-checklist/), and EXCLUDE handling in [why EXCLUDE mode is ignored](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-exclude-checklist/).

## What is a listener report

An MLDv2 Listener Report is an ICMPv6 type 143 message by which a device tells routers and snooping switches "I want to receive this group from this source" (RFC 3810). The IPv6 header has hop limit 1, a link-local source address, and Router Alert, with destination `ff02::16` representing all MLDv2-capable routers. Before a link-local address is obtained, `::` can be used as the source, but routers discard `::` reports.

Reports come in "current state records" that answer a query and "state change records" sent when join state changes. One message can hold multiple records, and the leading Nr of Mcast Address Records (M) gives the count.

## How to read records

Each record consists of Record Type, Aux Data Len, Number of Sources (N), Multicast Address, and N source addresses. MLDv2 doesn't use Aux Data, so Aux Data Len is 0.

| Type | Record name | Meaning |
| --- | --- | --- |
| 1 | MODE_IS_INCLUDE | The current mode is INCLUDE (not sent with an empty list) |
| 2 | MODE_IS_EXCLUDE | The current mode is EXCLUDE |
| 3 | CHANGE_TO_INCLUDE_MODE | Change to INCLUDE |
| 4 | CHANGE_TO_EXCLUDE_MODE | Change to EXCLUDE |
| 5 | ALLOW_NEW_SOURCES | Add sources (with EXCLUDE, remove from the exclusion list) |
| 6 | BLOCK_OLD_SOURCES | Block sources (with EXCLUDE, add to the exclusion list) |

1 and 2 are the current state, 3 and 4 mode changes, and 5 and 6 list-only changes. When an add and a block happen at the same time, records for the same group are split into two: one for ALLOW and one for BLOCK. Unknown types are ignored, but other records in the same report are processed.

## INCLUDE/EXCLUDE in SSM

A host keeps a filter mode and source list per interface and group. INCLUDE means "receive only the sources in the list," EXCLUDE "receive everything except the list," and the meaning of an empty list is reversed: INCLUDE is "receive nothing" and EXCLUDE is "receive everything."

SSM apps normally join with INCLUDE(S). The IPv6 SSM range is `ff3x::/32`, and SSM-capable routers SHOULD ignore MODE_IS_EXCLUDE (type 2) and CHANGE_TO_EXCLUDE_MODE (type 4) for this range (RFC 4604). Other records in the same report are always processed. Hosts also should not send these records in the SSM range. As a result of being ignored, the device shows a join but no forwarding state is created.

## Handling multiple sources

Number of Sources (N) is the number of sources in one record. When multiple apps join the same group, the OS consolidates per-socket state at the interface level. If all are INCLUDE, the source list is the union; if even one is EXCLUDE, it is the intersection minus the INCLUDE-side sources. That is why a list can remain even after closing one app.

When one record doesn't fit the link MTU, records other than EXCLUDE are split by source across multiple reports. For EXCLUDE records, only what fits is sent and the remaining sources are not reported (RFC 3810). On the router side, listeners across the link are consolidated: for INCLUDE(A) it keeps a timer per source in A and forwards. Sources in a report are unordered, so compare them as a set, not by order.

## How to check

Before changing, record the target interface, S, G, app used, MLD version, SSM range and PIM mode.

1. In Wireshark, follow `icmpv6.type == 143` and read M, Record Type, Number of Sources, Multicast Address and each source address
2. Check `ipv6.dst == ff02::16`, hop limit 1, and a link-local source
3. Match the data packets' `ipv6.src` / `ipv6.dst` against the report's source and group
4. On devices, check joins with `netsh interface ipv6 show joins` on Windows or `ip -6 maddr show` on Linux (supplement source details from captures or `/proc/net/igmp6`)
5. On routers, see (S,G) and the mode with commands equivalent to `show ipv6 mld groups detail`, `show ipv6 mroute`, `show ipv6 pim` (differs by model)
6. Finally, actually play the video and confirm both the join display and reception

## How to roll back

Revert changes one at a time and note the date and setting values. First quit every tab and background process using the same group, and confirm the report is back to INCLUDE(S). Then restore the MLD version, SSM range and PIM mode to the recorded values, save, and if needed reboot the devices and reconnect devices. Recheck IPv6 address acquisition, joined groups and video playback, and capturing reports again to see whether record type and source are as intended helps prevent recurrence.

A related article you can check as well: [the checklist for checking Router Alert in MLDv2 SSM](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-router-alert-checklist/), [the checklist for how MLDv2 report suppression works in SSM](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-suppress-checklist/), and [the checklist for checking MLDv2 message checksums](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-checksum-checklist/).

## Summary

- Listener reports are type 143, basically with destination `ff02::16`, hop limit 1, and a link-local source
- One message holds multiple records (M), and types 1-6 express current state, mode changes, and source adds/blocks
- In the SSM range (ff3x::/32), types 2 and 4 are ignored by routers, and other records are processed
- Multiple sources are consolidated across sockets, and split into multiple reports when they exceed the MTU
- Match reports, actual data, device and router (S,G), and stop apps before restoring settings

## References

- IETF "RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6": [Page](https://datatracker.ietf.org/doc/rfc3810/) (checked: 2026-12-13)
- IETF "RFC 4604: Using IGMPv3 and MLDv2 for Source-Specific Multicast": [Page](https://datatracker.ietf.org/doc/rfc4604/) (checked: 2026-12-13)
- IETF "RFC 3678: Socket Interface Extensions for Multicast Source Filters": [Page](https://datatracker.ietf.org/doc/rfc3678/) (checked: 2026-12-13)
