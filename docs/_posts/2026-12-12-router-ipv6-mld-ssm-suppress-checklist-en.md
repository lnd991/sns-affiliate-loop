---
layout: post
title: "Checklist for verifying how MLDv2 report suppression works in SSM"
description: "What report suppression means, why MLDv2 generally does not do it, randomization of response delays, how the same group is handled when received on multiple interfaces, check steps, and how to revert settings."
category: network
translation_key: router-ipv6-mld-ssm-suppress-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-mld-ssm-suppress-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50124-router-ipv6-mld-ssm-suppress-checklist.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

When two hosts receive the same (S,G) but you only see one report, suspect report suppression. However, MLDv2 and SSM handle this differently from MLDv1. For the basics, see [the IPv6 MLD checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-checklist/); for an overview of suppression, see [the IPv6 MLD report suppression checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-report-suppression-checklist/).

## What is report suppression

An MLDv1 host, on receiving a Query, waits a random delay per group and sends its report when the delay expires. If another host sends a report for the same group while it waits, it cancels its own transmission. This is report suppression: the router only needs to know "is there at least one?", so reports on the link are consolidated. In MLDv2, host-side suppression was abolished (RFC 3810 Appendix A.2). The query's S flag is a control for routers, not host suppression (RFC 3810 5.1.7).

## Why MLDv2 generally does not do it

RFC 3810 Appendix A.2 cites the possibility of tracking per-host state, suppression not working across bridges, a simpler state machine, and the ability to pack multiple records. In SSM, hosts join by specifying sources as in INCLUDE(S), and even for the same G different hosts want different sources, so suppression loses information. RFC 4604 2.2.1 forbids SSM-capable hosts from suppressing their own reports with MLDv1 reports (because an attacker could disrupt SSM delivery).

## Delay and randomization

Even without suppression, hosts do not send immediately. They compute the maximum response delay from the Query's Maximum Response Code (MRC) and wait randomly within that range. General Queries are based on QRI (default 10 seconds), and group/source-specific Queries on LLQI (default 1 second). For unsolicited reports at join time, after the first transmission hosts retransmit Robustness Variable − 1 times (default 1) at a random interval of 0–1 seconds.

## Receiving the same G on multiple interfaces

An MLDv2 host acts as a listener on every interface that receives multicast (RFC 3810 Section 2). This holds even when multiple interfaces connect to the same link. State is managed per interface, and one interface's report never suppresses another's transmission. Joining the same (S,G) over both Wi-Fi and Ethernet produces reports on each link.

## How to check

Before changing anything, record the target interface, G, S, the application, the MLD version and the switch settings.

| Check item | What to look at |
| --- | --- |
| Record type | Record type and sources in Listener Reports (type 143) |
| MRC and S flag | Maximum Response Code, number of sources, S flag in Queries (type 130) |
| MLDv1 mixed in | Whether MLDv1 reports (131) or Done (132) appear |
| Multiple hosts joining | Whether reports from both appear when two hosts join the same (S,G) |
| Switch forwarding | Whether both ports appear in the group table |

1. In Wireshark, follow `icmpv6.type == 143` and read the record type and sources
2. With `icmpv6.type == 130`, look at the MRC, number of sources and S flag. Also check for v1 host reports (131) or Done (132) (`icmpv6.type == 131` / `132`)
3. Have two hosts join the same (S,G) and compare both reports. If only one appears, suspect the join method or snooping rather than suppression
4. Check host joins with `netsh interface ipv6 show joins` or `ip -6 maddr show`
5. See whether both ports appear in the switch's group table, and play the video too

## How to revert

Record the MLD version, snooping and suppression-related settings, target VLAN and join state before changing anything. If a problem appears, revert one change at a time and note the date/time and values. After restarting and reconnecting the host, recheck IPv6 address acquisition, joined groups and video playback. Checking in Wireshark that reports are back to normal gives extra confidence.

## Summary

- Report suppression is an MLDv1 mechanism; MLDv2 does not suppress on the host side
- In SSM the sources differ per host, so suppression loses information; SSM-capable hosts are forbidden from suppressing with v1 reports
- Even without suppression, responses are randomly delayed within MRC/LLQI
- Suppression is per interface; when one report is missing, also check the join method, version and snooping separately

## References

- IETF "RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6": [Page](https://datatracker.ietf.org/doc/rfc3810/) (checked: 2026-12-13)
- IETF "RFC 4604: Using IGMPv3 and MLDv2 for Source-Specific Multicast": [Page](https://datatracker.ietf.org/doc/rfc4604/) (checked: 2026-12-13)
- IETF "RFC 4607: Source-Specific Multicast for IP": [Page](https://datatracker.ietf.org/doc/rfc4607/) (checked: 2026-12-13)
