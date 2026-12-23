---
layout: post
title: "Checklist for checking SSM when MLDv1 and MLDv2 coexist"
description: "When MLDv1 and MLDv2 are mixed on the same link, this organizes how SSM records change in compatibility mode, why SSM needs v2, how to check in Wireshark and on the router, and how to restore settings."
category: network
translation_key: router-ipv6-mld-ssm-query-version-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-mld-ssm-query-version-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50050-router-ipv6-mld-ssm-query-version-checklist.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

When SSM (source-specific multicast) video doesn't arrive, the cause may be "an MLDv1 device on the same link" rather than the app or the path. An MLDv2 host that receives an MLDv1 query enters compatibility mode and switches to reports that don't carry source lists. Here we cover the differences between the versions, how records are handled in compatibility mode, why SSM needs v2, and checking and rollback. For version basics, see [the checklist for checking the IPv6 MLD version](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-version-checklist/); for reading queries, [the checklist for checking SSM when you receive an MLDv2 query](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-query-checklist/); and for SSM basics, [the checklist for checking MLDv2 SSM](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-checklist/).

## What MLDv1 and MLDv2 can carry

| Item | MLDv1 | MLDv2 |
| --- | --- | --- |
| Specification | RFC 2710 | RFC 3810 |
| Report | Type 131 (group only) | Type 143 (a collection of records) |
| Source list | None | Yes |
| Leave | Type 132 (Done) | Expressed by records (no Done) |
| Filter mode | No such concept | INCLUDE/EXCLUDE |
| Report suppression | Suppressed upon hearing another device's report | Not suppressed |

An MLDv1 report is one line of information: "I want to receive this group." MLDv2 can put multiple "Multicast Address Records" in one report and carry a per-group mode and source list. SSM depends on this source list.

## What happens to records in compatibility mode

When an MLDv1 querier is on the same link, an MLDv2 host runs an "older version querier present" timer on that interface and enters compatibility mode. The timer is "robustness variable × query interval + query response interval," about 260 seconds by default (2×125 s+10 s).

- In compatibility mode it stops MLDv2 records (type 143) and sends type 131 reports, plus type 132 when the last receiver leaves.
- Type 131 has no source field, so even an INCLUDE(S) join is rounded to "receive group G."
- When the timer expires it returns to MLDv2 behavior and re-announces the current state with v2 records.

What happens after rounding depends on the router. In the SSM range (ff3x::/32), SSM-capable routers are recommended to ignore MLDv1 reports and not create forwarding state (RFC 4604). A router that doesn't support SSM treats it as receiving the whole group (ASM). The former stops playback, and the latter lets unintended sources flow across the network: different symptoms.

## Why SSM needs MLDv2

SSM specifies reception by the pair of source and group, (S,G). Only MLDv2 records, which have a source list, can express this "narrow to S only" information. MLDv1 has no such field at all, so however you interpret it, it can't become (S,G). Also, in the SSM range, EXCLUDE-family records (MODE_IS_EXCLUDE, CHANGE_TO_EXCLUDE) are ignored on the router side, and other records in the same report are processed (RFC 4604).

## Record types

MLDv2 report records have the following types.

| Value | Record | Meaning |
| --- | --- | --- |
| 1 | MODE_IS_INCLUDE | Current state. Receive only the sources in the list |
| 2 | MODE_IS_EXCLUDE | Current state. Receive everything except the list |
| 3 | CHANGE_TO_INCLUDE | Change mode to INCLUDE |
| 4 | CHANGE_TO_EXCLUDE | Change mode to EXCLUDE |
| 5 | ALLOW_NEW_SOURCES | Add sources |
| 6 | BLOCK_OLD_SOURCES | Remove sources |

In Wireshark, opening "Multicast Address Record" lets you read Record Type, Multicast Address and the Source Address list. SSM joins normally appear as MODE_IS_INCLUDE or ALLOW_NEW_SOURCES with S included.

## How to check

Before changing, record the target interface, G, S, MLD version settings, QRV, and the router's PIM mode.

1. In Wireshark, follow `icmpv6.type == 130` and look at query length (24 octets is MLDv1, 28 or more is MLDv2).
2. Filter reports with `icmpv6.type == 131 || icmpv6.type == 132 || icmpv6.type == 143`: if 131/132 stand out it's compatibility mode, and if 143 with record types appears it's v2.
3. In `icmpv6.type == 143` records, check whether Record Type and the source list match (S,G).
4. On devices, check joins with `netsh interface ipv6 show joins` on Windows or `ip -6 maddr show` on Linux (supplement sources with `/proc/net/igmp6` or captures).
5. On routers, check not just (*,G) but whether (S,G) exists, with `show ipv6 mld groups` and similar.
6. Play the video, and also measure the time until the join disappears after stopping.

On Linux you can temporarily pin the version with `net.ipv6.conf.<interface>.force_mld_version` (0 automatic, 1 or 2 to pin).

## How to roll back

Record the version settings, target VLANs/interfaces, the app's join target and the date from before the change. If a problem appears, revert one thing at a time: first the MLD version, then snooping and PIM settings, save, reboot the devices and reconnect devices. Finally recheck IPv6 address acquisition, joined groups, the presence of (S,G) and video playback, and checking in captures that type 143 records are back helps prevent recurrence.

## Summary

- MLDv1 reports are group-only, with no source list or records
- With a v1 querier, v2 hosts enter compatibility mode for about 260 seconds and send types 131/132
- SSM-capable routers ignore v1 reports in the SSM range, so playback can stop
- SSM (S,G) can only be expressed with MLDv2 records
- Check 131/132/143 and record types in captures, and revert changes one at a time

## References

- IETF "RFC 2710: Multicast Listener Discovery (MLD) for IPv6": [Page](https://datatracker.ietf.org/doc/rfc2710/) (checked: 2026-12-13)
- IETF "RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6": [Page](https://datatracker.ietf.org/doc/rfc3810/) (checked: 2026-12-13)
- IETF "RFC 4604: Using IGMPv3 and MLDv2 for Source-Specific Multicast": [Page](https://datatracker.ietf.org/doc/rfc4604/) (checked: 2026-12-13)
- IETF "RFC 4607: Source-Specific Multicast for IP": [Page](https://datatracker.ietf.org/doc/rfc4607/) (checked: 2026-12-13)
