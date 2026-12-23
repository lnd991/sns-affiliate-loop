---
layout: post
title: "Checklist for checking querier election and SSM in MLDv2"
description: "This organizes the MLDv2 querier's role, election rules by link-local address, query transmission, how QRV is decided, cautions with multiple queriers or MLDv1 devices, checking, and how to roll back."
category: network
translation_key: router-ipv6-mld-ssm-querier-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-mld-ssm-querier-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50111-router-ipv6-mld-ssm-querier-checklist.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

When SSM video suddenly stops or (S,G) disappears, suspect whether the querier has settled on one device. Related: [MLDv2 SSM](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-checklist/) and [the MLDv2 query and SSM check](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-query-checklist/).

## What is the querier

The MLDv2 querier is the querying role, with only one elected per link. It checks participants with general queries and sends group-specific or source-specific queries when state changes. If the querier stops, timers aren't refreshed and SSM (S,G) entries disappear on expiry.

## Election rules

- Right after startup it considers itself querier and sends general queries repeatedly
- On receiving a query from a smaller IPv6 address, it becomes non-querier, sets an Other Querier Present timer, and stops sending
- It returns when the timer expires
- Comparison is by the lower 64 bits under FE80::/64 (RFC 3810)

If an MLDv1 router exists with a smaller address, hosts fall into compatibility mode and SSM is effectively treated as ASM (RFC 4604).

## Sending queries

General queries go out about every 125 seconds by default, with a maximum response time of 10 seconds. When a device leaves and so on, queries narrowed to a group or source are sent several times at short intervals.

## How QRV is decided

QRV is 3 bits (0-7) that conveys the querier's robustness variable.

- 8 or more can't be expressed and is sent as 0
- 0 is "unspecified": receivers use the default 2 or a static setting. Routers adopt the QRV of the most recent query as their RV
- Raising RV extends MALI (RV×query interval+maximum response time) and delays leaves

In SSM, delayed leaves leave unneeded (S,G) forwarding behind, so record configured values separately.

## Cautions with multiple queriers

If both the router and switch are enabled as querier, queries flow twice and the table becomes unstable. When using the switch side, disable the router side or set a larger address so it stands by.

## How to check

Before changing, record the target interface, G, S, who serves as querier, MLD version, QRV and QQIC.

1. Look at querier enabled/disabled and the configured address in the admin screen
2. In Wireshark, follow `icmpv6.type == 130` and read the source link-local address, QRV, QQIC and octet length
3. With `icmpv6.type == 143`, match report types and source lists against the queries
4. Check devices with `netsh interface ipv6 show joins` or `ip -6 maddr show`, and routers with `show ipv6 mld groups` (differs by model)
5. Play video, and also measure the time until join information disappears after stopping

## How to roll back

Record the querier settings, address, QRV, query interval, MLD version, target VLANs and date from before the change. If a problem appears, revert one thing at a time, save, and reboot. Reconnect devices and recheck `ping -6 ff02::1%<interface>`, joined groups and video playback.

## Summary

- The querier is one querying role per link; if it stops, SSM (S,G) entries expire
- QRV is 0-7, with 0 unspecified. Larger values extend MALI and delay leaves
- A mixed-in MLDv1 querier forces compatibility mode and loses SSM source information

## References

- IETF "RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6": [Page](https://datatracker.ietf.org/doc/rfc3810/) (checked: 2026-12-13)
- IETF "RFC 4604: Using IGMPv3 and MLDv2 for Source-Specific Multicast": [Page](https://datatracker.ietf.org/doc/rfc4604/) (checked: 2026-12-13)
