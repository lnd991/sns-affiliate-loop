---
layout: post
title: "Checklist for verifying MLDv2 source-specific queries and SSM response conditions"
description: "This checklist covers when source-specific queries (Multicast Address and Source Specific Query) are sent, how they differ from general queries, the conditions under which SSM hosts respond with INCLUDE/EXCLUDE, how to check in Wireshark and on hosts and routers, and points to note when reverting settings."
category: network
translation_key: router-ipv6-mld-ssm-source-specific-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-mld-ssm-source-specific-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50073-router-ipv6-mld-ssm-source-specific-checklist.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When SSM (source-specific multicast) video stops, or playback continues but the router's (S,G) disappears, responses to source-specific queries may be involved. The querier sends this query to check "is there still a host that wants to receive this source?", and a missing response is often caused by a mismatch between the query's source and the host's receiving source. Reading this together with [the MLDv2 SSM checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-checklist/), [the checklist for reading SSM when an MLDv2 query arrives](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-query-checklist/), and [the MLDv2 SSM source specification checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-source-checklist/) will help connect the pieces.

## What is a source-specific query

MLDv2 queries are ICMPv6 type 130 and fall into three kinds depending on the combination of Multicast Address and Number of Sources (N) (RFC 3810). The source-specific query is the "Multicast Address and Source Specific Query": Multicast Address holds the group G, Number of Sources holds 1 or more, and the source addresses follow.

- The destination is G (ff02::1 for a general query), hop limit 1, source is a link-local address, with Router Alert. Hosts discard queries whose source is not link-local, whose hop limit is not 1, or which lack Router Alert (a destination addressed to an address assigned to the interface is accepted)
- It is sent when the querier receives a State Change Report, for example when a host stops receiving a particular source (fast leave / fast blocking). Only general queries are sent periodically; source-specific queries are retransmitted as needed
- Queries are sent Robustness Variable times (default 2): after the first, they are retransmitted Robustness Variable − 1 times (default 1). The first has S flag 0 and retransmissions have S flag 1. The S flag is 1 bit that suppresses timer updates on the router side, and does not rewrite the host's source list

## Difference from general queries

| Item | General query | Source-specific query |
| --- | --- | --- |
| Multicast Address | 0 | G |
| Number of Sources | 0 | 1 or more (up to 89 with Ethernet MTU 1500) |
| Destination | ff02::1 | G |
| When sent | Periodically (default 125-second interval) | In response to a State Change Report (with retransmission) |
| Purpose | Update the state of all groups | Check whether a host still wants to receive (S,G) |
| Response | Current state of all groups | Only matching sources, as current-state records |

A group-specific query (G specified, N=0) asks per group, and the response includes that group's filter mode and source list. When you want to check a specific source, use a source-specific query.

## Conditions for responding in SSM (relationship with INCLUDE/EXCLUDE)

A host keeps a filter mode and a source list per "interface + group". Let B be the set of sources in the query and A the host's list; responses to source-specific queries follow these rules (RFC 3810 6.3).

- **No state**: if there is no receiving state for G, no response
- **INCLUDE(A)**: return the intersection of A and B (A∩B) as a MODE_IS_INCLUDE current-state record. If the intersection is empty, no response
- **EXCLUDE(A)**: return B minus A (B−A). If empty, no response
- **SSM range (ff3x::/32)**: hosts SHOULD NOT send EXCLUDE, and routers SHOULD ignore EXCLUDE records (RFC 4604). In practice this means judging by INCLUDE(A)∩B

Responses are not sent immediately; they wait randomly within the maximum response delay determined by the Maximum Response Code. When source-specific queries for the same G continue, the source lists can be merged into a single response. Also, if a response to a general query is scheduled sooner, no additional response is scheduled. What looks like no response may be the result of this consolidation.

## How to check

Before changing anything, record G, S, the target interface, the application in use, the MLD version, the SSM range, the PIM mode, QRV and the Robustness Variable, the Maximum Response Code, and the date/time.

1. In Wireshark, follow `icmpv6.type == 130` and read the Multicast Address, Number of Sources, each source, the S flag, the Maximum Response Code and QRV
2. With `icmpv6.type == 143`, look at the record type and source list, and check whether the MODE_IS_INCLUDE sources are the intersection with the query
3. Compare whether `ipv6.src` and `ipv6.dst` of data packets match the (S,G) in the reports
4. On hosts, check joins with Windows `netsh interface ipv6 show joins` or Linux `ip -6 maddr show` (supplement source details with captures or `/proc/net/igmp6`)
5. On the router, use commands equivalent to `show ipv6 mld groups detail`, `show ipv6 mroute`, `show ipv6 pim` and `show ipv6 rpf <S>` to see the (S,G) and the route to S (varies by model)
6. Actually play the video, and measure the query and response when you stop one application, and the time until the join information disappears

The IPv6 source address of the MLD message itself (usually link-local) and the source list carried in queries and reports are different things. Do not confuse the two in Wireshark.

## How to revert

Record the values and date/time before changes, and revert one change at a time. If a mismatched S is the cause, fix the application-side join target (S,G) before the router. If you raised the Robustness Variable, return it to the default of 2, then restore the MLD version and PIM mode. If MLDv1 devices are mixed in and the system is in compatibility mode, consider isolating or disabling those devices rather than lowering settings.

After saving, restart the device, reconnect the host, and recheck IPv6 address acquisition, `ping -6 ff02::1%<interface>`, joined groups and video playback. Capturing again and checking that the source-specific query gets back sources in the intersection helps prevent recurrence.

## Summary

- A source-specific query is type 130 with G and a list of sources, destined to G, sent as a response to a State Change Report
- General queries update all groups; source-specific queries confirm interest per (S,G)
- INCLUDE(A) returns A∩B and EXCLUDE(A) returns B−A; if empty, no response. In the SSM range, not sending EXCLUDE is recommended
- Responses are MODE_IS_INCLUDE current-state records, and delays and consolidation can make it look like no response
- The S flag controls router-side timers and is separate from the host's source list
- Record the values before changes, revert one at a time, then recheck playback

## References

- IETF "RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6": [Page](https://datatracker.ietf.org/doc/rfc3810/) (checked: 2026-12-13)
- IETF "RFC 4604: Using IGMPv3 and MLDv2 for Source-Specific Multicast": [Page](https://datatracker.ietf.org/doc/rfc4604/) (checked: 2026-12-13)
- IETF "RFC 4607: Source-Specific Multicast for IP": [Page](https://datatracker.ietf.org/doc/rfc4607/) (checked: 2026-12-13)
- IETF "RFC 4541: Considerations for IGMP and MLD Snooping Switches": [Page](https://datatracker.ietf.org/doc/rfc4541/) (checked: 2026-12-13)
