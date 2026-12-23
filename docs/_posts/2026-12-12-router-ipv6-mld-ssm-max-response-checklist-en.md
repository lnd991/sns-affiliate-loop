---
layout: post
title: "Checklist for checking the MLDv2 maximum response code and SSM responses"
description: "This organizes what the Max Response Code (MRC) in MLDv2 queries means and how it is computed, the LLQI used in SSM source-specific queries, its relationship with QRV, how responses are consolidated, checking steps in Wireshark, and how to restore settings."
category: network
translation_key: router-ipv6-mld-ssm-max-response-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-mld-ssm-max-response-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50098-router-ipv6-mld-ssm-max-response-checklist.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Symptoms like (S,G) remaining after you stopped SSM video can sometimes be explained by the relationship between the Max Response Code (MRC) in MLDv2 queries and device wait times. SSM basics are in [the checklist for checking MLDv2 SSM](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-checklist/), how to read queries in [the SSM check checklist for receiving MLDv2 queries](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-query-checklist/), and timers in [the checklist for checking MALI and LLQI timers in MLDv2 SSM](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-timer-checklist/); reading them together makes the connections clear.

## What is MRC

MRC is a 16-bit field near the start of an MLDv2 query (ICMPv6 type 130) that expresses the maximum time a device may wait before returning a report (type 143). The actual value is converted to a "Maximum Response Delay" in milliseconds. Devices just wait randomly within that range; MRC doesn't change the number of groups or sources, nor the SSM filter contents.

## Computing the maximum response delay from MRC

There are two conversions.

- Below 32768: the MRC value is the milliseconds as is (1000 means 1 second)
- 32768 or more: `(mant | 0x1000) << (exp+3)` milliseconds, where `exp = (MRC >> 12) & 0x7` and `mant = MRC & 0xFFF`

| MRC | Calculation | Maximum response delay |
| --- | --- | --- |
| 0x03E8 (1000) | Below 32768, so as is | 1 second |
| 0x8000 (32768) | exp=0, mant=0 | 32.768 seconds |
| 0x8001 (32769) | exp=0, mant=1 | 32.776 seconds |
| 0xFFFF (65535) | exp=7, mant=0xFFF | About 140 minutes |

The formula switches at 32768 (0x8000), but both sides equal 32.768 seconds at the boundary, so it is continuous. Above it the granularity becomes coarse: first 8 milliseconds, and near the maximum 1024 milliseconds. RFC 3810 recommends using the next smaller value for values that can't be represented.

## SSM responses and the maximum response delay

The MRC of a general query is made from QRI (default 10 seconds), and the MRC of group-specific and source-specific queries from LLQI (default 1 second). SSM apps join with INCLUDE(S), so for a source-specific query they respond only when the intersection of the query's sources and their own sources is non-empty. Shortening MRC speeds up leave detection but concentrates reports from multiple devices. RFC 3810 says the average report rate can be estimated as "number of responding devices ÷ maximum response delay."

## Relationship with QRV

The same query carries QRV, 3 bits conveying the querier's robustness variable. Values are 0-7; 0 means unspecified (receivers use the default 2 and so on), and 8 or more can't be represented and become 0. MRC itself doesn't change with QRV, but the total until a leave is decided by LLQT = RV × LLQI, and state retention by MALI = RV × QI + QRI, so raising QRV (RV) makes the decisions slower. Defaults are RV 2, QI 125 s, QRI 10 s, LLQI 1 s, so MALI is 260 s and LLQT is 2 s. For general queries, QRI must be smaller than QI.

## Response consolidation

Unlike MLDv1, MLDv2 has no "host suppression" that cancels your own response when you see another device's report. If multiple devices receive the same group, each returns a report. What gets consolidated is pending responses within one device: if a general query response is already scheduled, nothing is added; queries for the same group merge to whichever is earlier, the remaining time or the new wait; and consecutive source-specific queries add their source lists and are combined into one. Multiple records are packed into one report.

## How to check

Before changing, record the target interface, G, S, app used, MLD version, QRI/LLQI/RV, and date.

| Item to check | What to confirm |
| --- | --- |
| MRC and computed value | The query's MRC and Wireshark's maximum response delay |
| Query type | General, group-specific, or source-specific |
| QRV and QQIC | Within 0-7, and the size relation with QI |
| Response timing | Is the report within the maximum response delay of the query? |
| Response contents | The INCLUDE intersection and source list |
| Time until it disappears | About 2 seconds (LLQT) or about 260 seconds (MALI)? |

1. In Wireshark, follow `icmpv6.type == 130` and read MRC, QRV, QQIC and Number of Sources
2. Cross-check with `icmpv6.type == 143` reports, counting elapsed time from the query and the number of responses
3. Look at (S,G) with `ip -6 maddr show` or `netsh interface ipv6 show joins` on devices, and `show ipv6 mld groups detail` and similar on routers (depends on environment)
4. Stop video, measure the time until join information disappears, and isolate whether it is LLQT or MALI
5. Repeat the same steps for channel switching

## How to roll back

Record QRI, LLQI, RV and the target interface from before the change. If a problem appears, revert one at a time, moving back toward the defaults (QRI 10 s, LLQI 1 s, RV 2). Save, reboot, reconnect devices, and recheck IPv6 address acquisition, `ping -6 ff02::1%<interface>`, joined groups and video playback. Capturing again and checking MRC and (S,G) back to normal helps prevent recurrence.

## Summary

- MRC is the maximum wait before responding: below 32768 milliseconds, above that exponential
- SSM source-specific queries are made from LLQI (default 1 s), and devices respond only when the INCLUDE intersection is non-empty
- MRC doesn't change with QRV, but LLQT = RV × LLQI and MALI = RV × QI + QRI are proportional to RV
- MLDv2 has no host suppression; only pending responses within one device are consolidated
- Record values before the change, revert one at a time, and recheck joins and playback

## References

- IETF "RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6": [Page](https://datatracker.ietf.org/doc/rfc3810/) (checked: 2026-12-13)
- IETF "RFC 4604: Using IGMPv3 and MLDv2 for Source-Specific Multicast": [Page](https://datatracker.ietf.org/doc/rfc4604/) (checked: 2026-12-13)
