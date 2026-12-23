---
layout: post
title: "Checklist for checking IPv6 MLDv2 queries (Listener Query)"
description: "For MLDv2 Listener Queries: this organizes general vs. specific queries, source-specific queries, what the S flag means, how to check in Wireshark and on devices, and how to restore."
category: network
translation_key: router-ipv6-mld-listener-query-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-mld-listener-query-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-9024.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

In IPv6 multicast, the router (querier) asks "who is receiving which group," and devices answer with reports. That query is the MLDv2 Listener Query (ICMPv6 type 130), and there are general queries asking everyone and specific queries targeting a group or source. Here we organize query types, source specification, the S flag, how to check, and how to restore. For basic terms, read [the checklist for checking IPv6 MLD](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-checklist/); for the querying role, [the checklist for checking the IPv6 MLD querier](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-querier-checklist/); for response time, [the checklist for checking the IPv6 MLD maximum response time](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-max-response-checklist/); for retransmission count, [the checklist for checking the IPv6 MLD robustness variable](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-robustness-checklist/); and for version determination, [the checklist for checking the IPv6 MLD version](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-version-checklist/).

## Items to check

| Item to check | What to confirm |
| --- | --- |
| Query type | General, address-specific, or source-specific? |
| Fields | Multicast Address, Number of Sources, S flag, QRV, QQIC, Maximum Response Code |
| Version | Are MLDv1 (24 octets) and MLDv2 (28 octets or more) mixed? |
| Source and header | Is the source link-local, and are Hop Limit 1 and Router Alert present? |
| Record before the change and rollback | Have you recorded setting values and observations, and can you recheck the main functions after reverting? |

## What is a Listener Query

An MLDv2 Listener Query is an ICMPv6 type 130 message sent by a multicast router (querier) to learn about receivers on the link. The IPv6 header has Hop Limit 1, the source is a link-local address, and it carries a Router Alert option. Queries that don't meet these conditions are discarded by receivers. When a device receives a query, it doesn't answer immediately; it waits a random time within the maximum response delay derived from the Maximum Response Code, then returns an MLDv2 report (type 143).

## General vs. specific queries

Queries fall into three kinds by field combination.

- General query: Multicast Address set to 0 and Number of Sources to 0. Sent periodically to refresh the join state of the whole link
- Multicast-address-specific query: the target group in Multicast Address, with Number of Sources 0
- Multicast-address-and-source-specific query: the target group in Multicast Address, and sources listed in Source Address

General queries are sent to all nodes (ff02::1), specific queries to the target group. Specific queries are sent only after receiving a device's state change report, and do not react to current state reports. They are used for "fast leave," checking whether the last receiver has left: by default they are retransmitted at the last listener query interval (LLQI, 1 second), a number of times equal to the robustness variable minus one (default 1), for two transmissions in total.

## Source specification and Number of Sources

In source-specific queries, the interest in particular sources is queried by Number of Sources (N) and the following N source addresses. N is limited by the link MTU, at most about 89 on Ethernet with MTU 1500. Devices respond by matching their own state against the query. For example, if a query for source B arrives at a device in INCLUDE(A), it returns the intersection of A and B; for EXCLUDE(A), B minus A; and if the result is empty, it doesn't respond. This matters especially for source-specific multicast (SSM).

## The S flag (Suppress Router-Side Processing)

The S flag is one bit that means suppressing router-side timer updates. The first specific query has S=0, and routers that send or receive it lower the target timer to the last listener query time (LLQT). Retransmissions from the second onward have S=1 and don't lower the timer. This is so that after the querier receives a report midway and obtains the correct value, non-querier routers stay in sync without the timer being lowered twice. The S flag doesn't suppress querier election or host-side processing. Queries also include QRV, which conveys the robustness variable, and QQIC, which conveys the query interval.

## How to check

1. Record the router's MLD settings and target interfaces before changing anything
2. In Wireshark, follow `icmpv6.type == 130` and read Multicast Address, Number of Sources, S flag, QRV, QQIC and Maximum Response Code
3. Tell the version by query length. 24 octets is MLDv1, 28 octets or more is MLDv2
4. Confirm the source is link-local, with Hop Limit 1 and Router Alert
5. On devices, look at joined groups with `netsh interface ipv6 show joins` on Windows or `ip -6 maddr show` on Linux
6. Measure the time from stopping video until join information disappears, and compare it with LLQT

## How to roll back

Record the values before the change (querier settings, robustness variable, LLQI) and the observed query contents with date and time. If a problem appears, revert one thing at a time, save, reboot, and reconnect devices. Confirm that IPv6 address acquisition, ping, video and device discovery are back, and measure again the time until join information disappears.

## Summary

- A Listener Query is ICMPv6 type 130, by which the querier asks receivers
- General queries go to all nodes, specific queries to a group, and sources can also be specified
- The S flag suppresses router timer updates, but not querier election or host processing
- Tell MLDv1 from MLDv2 by 24 versus 28 or more octets
- Record values before the change, and after reverting recheck the main functions and leave time

## References

- IETF "RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6": [Page](https://datatracker.ietf.org/doc/rfc3810/) (checked: 2026-12-13)
- IETF "RFC 2710: Multicast Listener Discovery (MLD) for IPv6": [Page](https://datatracker.ietf.org/doc/rfc2710/) (checked: 2026-12-13)
- IETF "RFC 4541: Considerations for IGMP and MLD Snooping Switches": [Page](https://datatracker.ietf.org/doc/rfc4541/) (checked: 2026-12-13)
