---
layout: post
title: "Checklist for checking the IPv6 MLD maximum response time (Max Response Code)"
description: "This organizes what the Max Response Code in MLD queries means and its defaults, how long devices wait, the effects of shortening or lengthening it, how to check in Wireshark and the router screen, and how to restore."
category: network
translation_key: router-ipv6-mld-max-response-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-mld-max-response-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-9011.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

MLD (Multicast Listener Discovery) queries have a field called Max Response Code, meaning "the maximum wait before responding." Devices read it and don't answer immediately; they return a report after a random wait. Changing this value changes how quickly leaves take effect and how concentrated the reports are. Here we organize the meaning and defaults, how devices wait, the effects of shortening or lengthening it, how to check, and how to revert. For basic terms, see [the checklist for checking IPv6 MLD](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-checklist/); for the querying role, [the checklist for checking the IPv6 MLD querier](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-querier-checklist/); and for its relation to retransmission count, [the checklist for checking the IPv6 MLD robustness variable](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-robustness-checklist/).

## Items to check

| Item to check | What to confirm |
| --- | --- |
| Isolating the symptom | Are you trying to fix slow leave, or reports bunching up and temporarily loading things? |
| Current values | The router's "Query Response Interval" and "Last Listener Query Interval," and the Max Response Code in captures |
| Query type | General queries are governed by QRI, address-specific ones by LLQI: different values |
| Relation to query interval | Is QRI smaller than the Query Interval (default 125 seconds)? MALI (RV×QI+QRI) changes too |
| MLD version | MLDv1-compatible queries use a linear millisecond value rather than the exponential form |
| Rollback | Have you recorded the original values and target interfaces, and can you check the main functions after reverting? |

## What is Max Response Code

Max Response Code is a 16-bit field near the start of a query (ICMPv6 type 130) that expresses "the maximum time you may wait before returning a response." In MLDv2 (RFC 3810), if the value is below 32768 it is the maximum response delay in milliseconds as is; if 32768 or more, it is computed as floating point: `(mant | 0x1000) << (exp+3)` milliseconds. Values of 32.768 seconds or more are expressed with the exponent, so the larger the value, the coarser the granularity (8 ms steps in the smaller range). MLDv1 (RFC 2710) queries don't use the exponential form and treat the same field as a linear millisecond value.

## Values in queries

The querier (usually the router) decides the values, and devices just follow them. General queries carry the Query Response Interval (QRI, default 10 seconds), and queries checking a specific address or source carry the Last Listener Query Interval (LLQI, default 1 second). QRI must be smaller than the Query Interval (QI, default 125 seconds), and the MALI (Multicast Address Listening Interval) for deciding a leave is RV×QI+QRI. In other words, shortening the Max Response Code shortens MALI by the same amount.

## Time devices wait

When a device receives the maximum response delay, it picks a random timer greater than 0 and no more than the maximum, and returns a report when it expires. This spreads responses so everyone doesn't answer at once, and the wait isn't necessarily exactly the maximum. In MLDv1, hearing another device's report first makes it cancel (suppress) its own response, so the more devices there are, the fewer reports actually go out.

## Effects of shortening or lengthening

- Shortening: detects the last receiver's leave faster and speeds up channel switching. On the other hand, reports concentrate in a short time and temporarily load the link and switches
- Lengthening: spreads reports over time and shrinks traffic peaks. On the other hand, leaves take effect more slowly and MALI grows
- For general queries it mainly affects "peak size"; for address-specific queries, "leave speed"
- Even if you shorten it extremely, the effect is limited if device processing or line speed can't keep up

RFC 3810 also explains that the average report rate can be estimated as "number of responding devices ÷ maximum response delay."

## How to check

1. Check the current values of "MLD Query Response Interval," "MLD Last Listener Query Interval" and similar in the router admin screen
2. In Wireshark, follow `icmpv6.type == 130`, and for each query read the Max Response Code and the computed Maximum Response Delay
3. For related device-side values on Linux, look at `sysctl net.ipv6.conf.<interface>.mld_qrv` and `mld_qi` (Max Response itself is a querier-side setting)
4. Stop video reception, measure the time until join information disappears from `ip -6 maddr show` or the switch list, and compare it with MALI

## How to roll back

Record QRI/LLQI, target interfaces or VLANs, and the date before the change. If a problem appears, revert changes one at a time, save, reboot the devices, and reconnect devices. Recheck IPv6 address acquisition, `ping -6 ff02::1%<interface>`, video, device discovery and meeting apps, and measure again the time until join information disappears.

## Summary

- Max Response Code is the "maximum wait before responding" in queries, and devices wait randomly within it
- General queries carry QRI (default 10 s) and address-specific ones LLQI (default 1 s)
- Shortening speeds up leaves but concentrates reports; lengthening spreads them out but delays leaves
- The larger the value, the coarser the granularity, and MALI = RV×QI+QRI moves with it
- Record values before the change, revert one at a time, and recheck the main functions

## References

- IETF "RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6": [Page](https://datatracker.ietf.org/doc/rfc3810/) (checked: 2026-12-13)
- IETF "RFC 2710: Multicast Listener Discovery (MLD) for IPv6": [Page](https://datatracker.ietf.org/doc/rfc2710/) (checked: 2026-12-13)
