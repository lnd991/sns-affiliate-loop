---
layout: post
title: "Checklist for verifying MALI and LLQI timers in MLDv2 SSM"
description: "The meaning of MALI and LLQI, which determine state lifetime in MLDv2 SSM, their defaults, the relationship with QRV, the conditions that refresh the timers, what expires, and how to check and revert."
category: network
translation_key: router-ipv6-mld-ssm-timer-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-mld-ssm-timer-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50086-router-ipv6-mld-ssm-timer-checklist.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

Symptoms such as the previous video lingering after switching channels in SSM, or (S,G) taking a long time to disappear after you stop watching, look different depending on which of the two MLDv2 timers is in effect. Reading this together with [the MLDv2 SSM checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-checklist/) for the basics, [the MLDv2 SSM (S,G) state checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-state-checklist/) for how state is created and removed, and [the MLDv2 Robustness Variable and SSM state retention checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-robustness-checklist/) for details on the Robustness Variable will help connect the pieces.

## What are MALI and LLQI

MLDv2 routers and switches keep separate timers per group (multicast address) and per source.

- **MALI (Multicast Address Listening Interval)**: how long group-level state is retained. It is extended each time a report from a receiver arrives, and when it expires the whole group state disappears.
- **LLQI (Last Listener Query Interval)**: the retransmission interval for the specific queries (group-specific and source-specific) that check whether the last receiver has left. The total wait is LLQI multiplied by the Robustness Variable (RV), called the Last Listener Query Time (LLQT).

MALI looks at "is anyone still listening?" over the long term, while LLQI confirms "has everyone left now?" in a short time.

## Defaults

| Item | Formula | Default |
| --- | --- | --- |
| Robustness Variable (RV) | — | 2 |
| Query Interval (QI) | — | 125 seconds |
| Query Response Interval (QRI) | — | 10 seconds |
| MALI | RV×QI+QRI | 260 seconds |
| LLQI | — | 1 second |
| Source timer (LLQT) | RV×LLQI | 2 seconds |

Even for the same "timer expiry," 2 seconds and 260 seconds differ by two orders of magnitude. Measuring the time until something disappears almost always identifies which one is in effect.

## Relationship with QRV

Queries carry the QRV (Querier's Robustness Variable) in 3 bits to convey the querier's RV. Values are 0–7, where 0 means "unspecified" and the receiver uses its own value, such as the default 2. Values of 8 or more cannot be expressed and are sent as 0. Both MALI and LLQT are proportional to RV, so raising QRV lengthens both timers and delays how quickly a leave is reflected.

QRV is meant for synchronization among queriers, and whether hosts use it depends on the implementation. To confirm that the configured RV is actually in effect, compare the QRV in captures with the measured time until disappearance. QI travels as QQIC, and QRI and LLQI as Maximum Response Codes, in the same query.

## How the timers are refreshed

- On receiving a report addressed to the group (current-state or state-change alike), the group timer is reset to MALI
- Sending a specific query sets the source timer for the target sources to LLQT
- When the S flag of a specific query is 1, the corresponding reports do not refresh the router-side timer (so retransmissions do not extend it twice)
- If another receiver exists for the same group, its responses keep the state alive even if one of your reports is lost

## What expires

| Timer that expires | What disappears |
| --- | --- |
| Group timer (MALI) | All receiver state for that group (including the source list). The forwarding entry is removed too |
| Source timer (LLQT) | Only that (S,G). It remains if the group still has other sources or receivers |

In SSM INCLUDE, when the router receives a block report removing a source from the list, it sends a source-specific query, and if there is no response it removes (S,G) after LLQT (default 2 seconds). If it still remains, suspect another receiver, snooping, or PIM hold times rather than the timer.

## How to check

1. Before changing anything, record the target interface, S, G, the current RV, QI and LLQI values, and the date/time
2. In Wireshark, follow `icmpv6.type == 130` and read QRV, QQIC and the Maximum Response Code. With `icmpv6.type == 143`, look at the report type and source list
3. Stop watching, and measure the time until the join information disappears, using the host's `ip -6 maddr show`, `/proc/net/igmp6`, or the router's equivalent of `show ipv6 mld groups detail`
4. If it is about 2 seconds, judge that the source timer is in effect; if about 260 seconds, the group timer
5. Try channel switching and leaving one at a time, and separate whether the problem is slow switching or a mid-stream stop

## How to revert

Record the RV, QI and LLQI before changes, along with the target interface. If a problem appears, revert one change at a time, save, restart, and reconnect the host. Recheck IPv6 address acquisition, `ping -6 ff02::1%<interface>`, joined groups, and playback and switching, and capture again to see whether QRV and (S,G) are back to normal.

## Summary

- MALI is per group; LLQI is the interval of the specific queries that confirm the last receiver
- Defaults are MALI 260 seconds (RV×QI+QRI), LLQI 1 second, and source timer 2 seconds (RV×LLQI)
- QRV is 0–7, where 0 means unspecified; raising it lengthens both timers
- Group timers are refreshed by reports, and source timers by specific queries
- Whether it takes 2 seconds or 260 seconds to disappear distinguishes which timer is involved

## References

- IETF "RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6": [Page](https://datatracker.ietf.org/doc/rfc3810/) (checked: 2026-12-13)
- IETF "RFC 4604: Using IGMPv3 and MLDv2 for Source-Specific Multicast": [Page](https://datatracker.ietf.org/doc/rfc4604/) (checked: 2026-12-13)
- IETF "RFC 4607: Source-Specific Multicast for IP": [Page](https://datatracker.ietf.org/doc/rfc4607/) (checked: 2026-12-13)
- IETF "RFC 6636: Tuning the Behavior of IGMP and MLD for Routers in Mobile and Wireless Networks": [Page](https://datatracker.ietf.org/doc/rfc6636/) (checked: 2026-12-13)
- Linux Kernel "IP Sysctl": [Page](https://www.kernel.org/doc/html/latest/networking/ip-sysctl.html) (checked: 2026-12-13)
