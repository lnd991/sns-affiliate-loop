---
layout: post
title: "Why EXCLUDE mode is ignored in MLDv2 SSM, and a checklist"
description: "This organizes the difference between INCLUDE and EXCLUDE used in SSM reception, why EXCLUDE is ignored in the SSM range (ff3x::/32) and how RFCs treat it, how to switch to INCLUDE, checking steps in Wireshark, on devices and routers, and points to watch when restoring settings."
category: network
translation_key: router-ipv6-mld-ssm-exclude-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-mld-ssm-exclude-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50029-router-ipv6-mld-ssm-exclude-checklist.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When you are playing SSM video but packets don't arrive, the MLDv2 report the device sends may be in EXCLUDE mode. EXCLUDE carries the ASM meaning of "exclusion," and routers ignore it in the SSM range. Here, together with [the checklist for checking MLDv2 SSM](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-checklist/), [(S,G) channel management](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-channel-checklist/) and [IPv6 multicast routing checks](/sns-affiliate-loop/en/2026/12/12/router-ipv6-multicast-routing-checklist/), we focus on EXCLUDE.

## What is EXCLUDE mode

An MLDv2 host keeps a filter mode and a source list per interface and group.

- **INCLUDE**: receive only the sources in the list. An empty list means "receive nothing" (leave)
- **EXCLUDE**: receive all sources except those in the list. An empty list means "receive everything"

Since EXCLUDE is the "exclusion" expression, an ordinary join without specifying a source, `join(G)`, becomes EXCLUDE (empty). APIs can also create it explicitly, as in `IPv6MulticastListen(G, EXCLUDE(S))`. SSM apps normally join with `INCLUDE(S)`.

## Why EXCLUDE is ignored in the SSM range

SSM is a scheme for receiving by the pair of source S and group G, and in IPv6 ff3x::/32 is the SSM range (RFC 4604). EXCLUDE carries the ASM meaning "everything except specific sources," which doesn't fit the SSM idea.

In RFC 4604 Section 3.1, SSM-capable routers SHOULD ignore `MODE_IS_EXCLUDE` (type 2) and `CHANGE_TO_EXCLUDE_MODE` (type 4) for SSM destinations. It says they MAY log an error, and MUST process other records contained in the same report. Section 2.2.2 says SSM-capable hosts SHOULD NOT send these records either.

As a result of being ignored, forwarding state for the group is not created, or existing INCLUDE state doesn't change. That leaves you in the state "the device says it joined, but no video comes."

| Type | Record | Handling in the SSM range |
| --- | --- | --- |
| 1 | MODE_IS_INCLUDE | Processed |
| 2 | MODE_IS_EXCLUDE | Ignored (may be logged) |
| 3 | CHANGE_TO_INCLUDE_MODE | Processed |
| 4 | CHANGE_TO_EXCLUDE_MODE | Ignored |
| 5 | ALLOW_NEW_SOURCES | Processed |
| 6 | BLOCK_OLD_SOURCES | Processed |

## Switching to INCLUDE

- Check whether the app uses a source-specific API (`IPV6_JOIN_SOURCE_GROUP`, `MCAST_JOIN_SOURCE_GROUP`, `IPv6MulticastListen(G, INCLUDE(S))` and so on)
- See whether a join without a source remains for the same G on the same device. The OS consolidates per-socket state, so if INCLUDE(S) and EXCLUDE (empty) coexist, the consolidated result is EXCLUDE with S removed from the exclusion list. Closing one app doesn't help if another app or tab holds the same G
- Normal switching is done with a combination of `BLOCK(S1)` and `ALLOW(S2)`, or with `CHANGE_TO_INCLUDE(S2)`
- Check that host and router SSM range settings agree. If they differ, an MLDv1 query can drop you into compatibility mode and stop source-specific reports (RFC 4604 Section 2.2.3)

## How to check

Before changing, record the target interface, S, G, app in use, MLD version, SSM range, and PIM mode.

1. In Wireshark, follow `icmpv6.type == 143` (reports) and read the Multicast Address Record type and source list
2. With `icmpv6.type == 130` (queries), check whether it is an MLDv2 query (not MLDv1), Number of Sources, and the S flag
3. On devices, see joined groups with `netsh interface ipv6 show joins` on Windows or `ip -6 maddr show` on Linux. Supplement source filter details with Wireshark or `/proc/net/igmp6`
4. On routers, use commands equivalent to `show ipv6 mld groups detail`, `show ipv6 mroute`, `show ipv6 pim` to see (S,G) and the group's mode (differs by model)
5. Finally, actually play the video and confirm both reception and the reports

| Symptom | Where to look | Common cause |
| --- | --- | --- |
| Join is shown but no video arrives | Report type | It's EXCLUDE. SSM range mismatch |
| MODE_IS_EXCLUDE repeats | Apps, sockets | A join without a source remains |
| MLDv1 Done (type 132) appears | Query version | The router is MLDv1, or the ranges differ |
| No (S,G) on the router | mld groups, mroute | EXCLUDE was ignored. RPF failure |

## How to roll back

Record the values before the change and revert one change at a time. First quit every app, background tab and check script joined to the same group, and confirm in Wireshark that the state returns to INCLUDE(S). If you had changed the SSM range, a `CHANGE_TO_INCLUDE` may be sent.

Then restore the MLD version, SSM range and PIM mode to the recorded values, save, and reboot the devices if needed. After reconnecting devices, recheck IPv6 address acquisition, joined groups and video playback, and capture reports again to see whether type and source are as intended.

## Summary

- EXCLUDE means "everything except the list," and an empty list means receiving all sources
- In the SSM range (ff3x::/32), RFC 4604 has routers ignore types 2 and 4, and hosts shouldn't send them
- Even when ignored, other records in the same report are processed
- Switch to INCLUDE(S), and check that joins without a source or other apps don't remain
- To roll back, stop the apps first, restore settings, and capture reports again to confirm

## References

- IETF "RFC 4604: Using IGMPv3 and MLDv2 for Source-Specific Multicast": [Page](https://datatracker.ietf.org/doc/rfc4604/) (checked: 2026-12-13)
- IETF "RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6": [Page](https://datatracker.ietf.org/doc/rfc3810/) (checked: 2026-12-13)
- IETF "RFC 4607: Source-Specific Multicast for IP": [Page](https://datatracker.ietf.org/doc/rfc4607/) (checked: 2026-12-13)
- IETF "RFC 3678: Socket Interface Extensions for Multicast Source Filters": [Page](https://datatracker.ietf.org/doc/rfc3678/) (checked: 2026-12-13)
