---
layout: post
title: "Checklist for verifying MLDv2 SSM source specification"
description: "This checklist covers the meaning of the source list in MLDv2 reports and how to read INCLUDE/EXCLUDE, why joins stop matching when the source address changes, the relationship with the S flag, how to check in Wireshark and on hosts and routers, and points to note when reverting settings."
category: network
translation_key: router-ipv6-mld-ssm-source-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-mld-ssm-source-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50019-router-ipv6-mld-ssm-source-checklist.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

When video does not play with SSM (Source-Specific Multicast), the join to the group itself may be working while only the "specified source" is out of sync with the actual source. Here we focus on how to read the source specification and on checks for when the source address changes. Reading this together with [the MLDv2 SSM checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-checklist/), [the checklist for managing MLDv2 SSM channel (S,G) state](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-channel-checklist/), and [the IPv6 multicast routing check](/sns-affiliate-loop/en/2026/12/12/router-ipv6-multicast-routing-checklist/) will help connect the pieces.

## Check items

| Check item | What to confirm |
| --- | --- |
| Source list | Whether it is INCLUDE or EXCLUDE, and which sources are in it |
| When the source changes | Whether the host's address changed via DHCPv6 or SLAAC |
| S flag | Whether you understand that it is a 1-bit per-query flag, and that 0 updates the source timer |
| How to check | Whether Wireshark, the host and the router are looking at the same (S,G) |
| How to revert | Whether you recorded the values before changes and can confirm the join state after reverting |

## Meaning of the source list

A host keeps a filter mode and a source list per "interface + group" (RFC 3810). The list contains the source addresses of the multicast you want to receive. It is different from the source address in the IPv6 header of the MLD message itself (usually a link-local address), so do not confuse the two in Wireshark.

- **INCLUDE**: receive only the sources in the list. If empty, "receive nothing"
- **EXCLUDE**: receive everything except the sources in the list. If empty, "receive everything"

SSM uses INCLUDE, and in the SSM range (ff3x::/32) hosts do not use EXCLUDE, while routers ignore EXCLUDE records (RFC 4604). Besides the mode itself (such as MODE_IS_INCLUDE), reports carry source additions (ALLOW_NEW_SOURCES) and blocks (BLOCK_OLD_SOURCES). When multiple applications join the same group, the OS reports them merged into one list, so the list may remain even after one is closed.

## When the source address changes

The source S is not necessarily fixed. The following changes cause the S remembered by the application to diverge from the actual source.

- The server's prefix changes (prefix delegation renewal, line reconnection)
- The server restarts and starts sending from multiple addresses (global and link-local, IPv4 and IPv6 together)
- Delivery comes from another address due to failover or a CDN
- Going through a VPN or another interface makes the source an address different from the intended one

The sender also chooses which source address to use depending on the destination (RFC 6724). If the receiver keeps INCLUDEing the old S, the join is visible but data does not arrive. Conversely, the router's RPF check looks at whether there is a path by which S can actually be reached, so when S changes, the forwarding path changes too. When "ping works but playback does not," suspect a mismatch in S first.

## Relationship with the S flag

The S flag (Suppress Router-Side Processing) is a 1-bit per-query flag that suppresses timer updates on the router side. For source-specific queries, when the S flag is 0 the router updates the timer for each source included in the query, and when it is 1 it does not. It does not rewrite the host's source list. Do not interpret an S flag of 1 as "the source was suppressed"; check the list contents and the actual source separately.

## How to check

Before changing anything, record S, G, the target interface, the application in use, the MLD version, the SSM range and the PIM mode.

1. In Wireshark, follow `icmpv6.type == 143` and read the record type, Number of Sources and each source address
2. Look at `ipv6.src` and `ipv6.dst` of data packets and compare whether the actual S and G match what the report specifies
3. Check Number of Sources and the S flag in queries (`icmpv6.type == 130`)
4. On hosts, check joins with Windows `netsh interface ipv6 show joins` or Linux `ip -6 maddr show` (supplement source details with captures or `/proc/net/igmp6`)
5. On the router, use commands equivalent to `show ipv6 mld groups detail`, `show ipv6 mroute`, `show ipv6 pim` and `show ipv6 rpf <S>` to see the (S,G) and the route to S (varies by model)
6. Finally, play the actual video and confirm both the join display and the reception

## How to revert

Revert changes one at a time, and note the date/time and setting values. If the cause is a changed S, update the application-side join target (S,G) or configuration file first, rather than the router settings. After closing all tabs and background processes that use the same group and confirming the join disappears, restore the MLD version, SSM range and PIM mode to the recorded values.

After saving, restart the device and recheck IPv6 address acquisition, joined groups and video playback. Capturing reports again and checking that the source list contains only the intended S helps prevent the same symptom from recurring.

Related articles you can also check: [the MLDv2 SSM and MTU checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-mtu-checklist/), [the MLDv2 source-specific query and SSM response conditions checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-source-specific-checklist/), [the MLDv2 listener report under SSM checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-listener-checklist/), and [the MLDv2 report source address selection checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-address-selection-checklist/).

## Summary

- The source list is "the multicast sources you want to receive," separate from the source address of the MLD message itself
- SSM uses INCLUDE; EXCLUDE is ignored by routers too (RFC 4604)
- S changes with prefix changes, server restarts, CDNs and VPNs, and an INCLUDE of an old S stops receiving
- The S flag controls timers on the router side; it does not rewrite the source list
- For checks, compare S in reports with S in actual data; when reverting, fix the application's join target first

## References

- IETF "RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6": [Page](https://datatracker.ietf.org/doc/rfc3810/) (checked: 2026-12-13)
- IETF "RFC 4604: Using IGMPv3 and MLDv2 for Source-Specific Multicast": [Page](https://datatracker.ietf.org/doc/rfc4604/) (checked: 2026-12-13)
- IETF "RFC 4607: Source-Specific Multicast for IP": [Page](https://datatracker.ietf.org/doc/rfc4607/) (checked: 2026-12-13)
- IETF "RFC 6724: Default Address Selection for Internet Protocol Version 6 (IPv6)": [Page](https://datatracker.ietf.org/doc/rfc6724/) (checked: 2026-12-13)
