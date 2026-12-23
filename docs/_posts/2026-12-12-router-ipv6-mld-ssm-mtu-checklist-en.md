---
layout: post
title: "Checklist for checking MLDv2 SSM and MTU"
description: "This organizes the rules for splitting MLDv2 reports when they exceed the MTU, the practical limit on the number of sources, how its role differs from the maximum response code, cautions in low-MTU environments, checking steps, and how to roll back."
category: network
translation_key: router-ipv6-mld-ssm-mtu-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-mld-ssm-mtu-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50092-router-ipv6-mld-ssm-mtu-checklist.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Symptoms like only some SSM sources being received or router (S,G) entries missing can be caused by MLDv2 messages not fitting the link MTU. Related: [MLDv2 SSM](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-checklist/), [MLDv2 queries and SSM](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-query-checklist/) and [IPv6 MTU/MSS](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mtu-checklist/).

## What is MTU (the range that affects MLD)

MTU is the maximum size one IP packet can carry on a link. IPv6 requires at least 1280 on every link, and Ethernet is commonly 1500 (RFC 8200). MLD is hop-limit-1 link-local communication, so what matters is the MTU of that link, not the whole path.

An MLDv2 report (ICMPv6 type 143) lays out records after 56 octets: IPv6 header 40, Hop-by-Hop 8, ICMPv6 header 8. One record is a 20-octet header (type, auxiliary data length, number of sources, group address) plus 16 octets per source. The guide for one record is `(MTU - 56 - 20) ÷ 16` sources: about 89 at MTU 1500, about 75 at 1280 (a calculated guide). For queries, RFC 3810 gives an example of 89 sources at MTU 1500.

## Report splitting

RFC 3810 specifies that when a record doesn't fit in one report, it is sent split across multiple reports (5.2.15). When one record itself is too large, records other than IS_EX and TO_EX are sent separately with the source list split into subsets, while IS_EX and TO_EX carry only what fits and report nothing for the rest.

SSM apps are normally INCLUDE, so they don't fall into the latter case, but if an ASM app is on the same device, EXCLUDE records are born and sources can silently go missing. The SSM range (ff3x::/32) also has a rule against using EXCLUDE (RFC 4604), so not mixing modes matters. Split reports are separate packets, so losing one leaves part of the router's state missing.

## Upper limit on sources

Number of Sources is 16 bits, theoretically up to 65535, but the real limit is much smaller and decided by MTU. RFC 3810 also allows implementations to impose limits on source lists, and subscribing to thousands at once splits reports into many, increasing loss and processing load.

## Relationship with the maximum response code

The query's maximum response code (MRC) is 16 bits expressing the maximum wait before responding: below 32768 a linear millisecond value, above that the exponential form `(mant | 0x1000) << (exp+3)` milliseconds. Devices wait randomly between 0 and the maximum response delay before returning a report.

MRC is a timing value; it doesn't change MTU or the limit on source count. Shortening it concentrates reports, and lengthening it spreads them but delays leaves. Queries themselves are subject to MTU, and a source-specific query may carry only some sources, so devices respond only when they have an intersection with their own sources. Lowering MRC doesn't bring back truncated records.

## Cautions when MTU is small

At an MTU as small as 1280, one record drops to about 75 sources, so the same subscription produces more reports. MTU tends to shrink with tunnels, PPPoE and VPNs, so check that the link using MLD isn't below 1280.

## How to check

Before changing, record the MTU, MLD version, S and G, app used, MRC and QRV.

| Item to check | What to confirm |
| --- | --- |
| MTU | The value on each device and router interface (nothing below 1280) |
| Report length | Is the frame length too close to the MTU? |
| Records | Sources per record, number of reports for the same group, omissions with EXCLUDE |
| MRC | The query's value, and whether reports are concentrated |

1. In Wireshark, follow `icmpv6.type == 143` and read frame length, record type and number of sources
2. With `icmpv6.type == 130`, check the query's MRC, number of sources and QRV
3. Look at (S,G) on devices with `netsh interface ipv6 show subinterfaces` or `ip link show`, and on routers with `show ipv6 mld groups detail` and similar (differs by model)
4. Actually play the video and confirm both the join display and playback

## How to roll back

If you changed MTU or MLD settings, restore the recorded values one at a time, save, and reboot the devices. After reconnecting, recheck IPv6 address acquisition, `ping -6 ff02::1%<interface>`, joined groups and video playback, and capture again to check for omissions.

A related article you can check as well: [the checklist for checking querier election and SSM in MLDv2](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-querier-checklist/), [the checklist for checking the maximum response code and SSM responses in MLDv2](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-max-response-checklist/), [the checklist for checking MLDv2 listener reports in SSM](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-listener-checklist/), [the checklist for checking the interface number (zone ID) in MLDv2 SSM](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-interface-index-checklist/), [the SSM check checklist when MLDv1 and MLDv2 coexist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-query-version-checklist/), and [the checklist for when ASM and SSM are mixed in MLDv2](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-asm-checklist/).

## Summary

- The practical source limit of a report is decided by MTU: about 89 per record at 1500, about 75 at 1280
- Records that don't fit are split, but IS_EX and TO_EX are truncated
- MRC is a timing value that spreads responses; it doesn't change MTU or the source limit
- Record values before the change, revert one at a time, and recheck joins and playback

## References

- IETF "RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6": [Page](https://datatracker.ietf.org/doc/rfc3810/) (checked: 2026-12-13)
- IETF "RFC 4604: Using IGMPv3 and MLDv2 for Source-Specific Multicast": [Page](https://datatracker.ietf.org/doc/rfc4604/) (checked: 2026-12-13)
- IETF "RFC 8200: Internet Protocol, Version 6 (IPv6) Specification": [Page](https://datatracker.ietf.org/doc/rfc8200/) (checked: 2026-12-13)
