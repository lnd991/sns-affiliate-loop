---
layout: post
title: "Checklist for checking changes in MLDv2 filter mode and source lists"
description: "This organizes what the MLDv2 filter mode (INCLUDE/EXCLUDE) means, how the source list consolidating multiple apps' joins is determined, how it maps to record types 1-6, how ALLOW/BLOCK mean the opposite depending on the current mode, checking steps, and how to roll back."
category: network
translation_key: router-ipv6-mld-ssm-filter-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-mld-ssm-filter-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50040-router-ipv6-mld-ssm-filter-checklist.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When SSM video won't play but a join is shown, check the filter mode and the source list together. Related: [MLDv2 SSM](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-checklist/), [source specification](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-source-checklist/) and [how EXCLUDE is handled](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-exclude-checklist/).

## What is filter mode

A host keeps a filter mode and source list per interface and group pair (RFC 3810). INCLUDE receives only the sources in the list (leave if empty), and EXCLUDE receives everything except the list (receive all if empty). Reports are the consolidated result of multiple sockets' specifications.

## How the source list changes

If even one EXCLUDE exists, the mode is EXCLUDE, and the list is "the intersection of the EXCLUDE lists" minus "the union of the INCLUDE lists." If all are INCLUDE, it takes the union. When INCLUDE(S) and EXCLUDE (empty) coexist, the result is EXCLUDE (empty), treated as receiving all sources including S.

## Mapping to record types

| Type | Record | Meaning |
| --- | --- | --- |
| 1 | MODE_IS_INCLUDE | The state is INCLUDE |
| 2 | MODE_IS_EXCLUDE | The state is EXCLUDE |
| 3 | CHANGE_TO_INCLUDE_MODE | Change to INCLUDE |
| 4 | CHANGE_TO_EXCLUDE_MODE | Change to EXCLUDE |
| 5 | ALLOW_NEW_SOURCES | Additionally allow sources |
| 6 | BLOCK_OLD_SOURCES | Block sources |

1 and 2 are the current state, 3 and 4 are mode changes, and 5 and 6 change only the list. On the router side, the effect of 5 and 6 is reversed by the current mode: with INCLUDE, ALLOW=add and BLOCK=remove; with EXCLUDE, ALLOW=remove from the exclusion list (can receive) and BLOCK=add to the exclusion list (block). In the SSM range (ff3x::/32), types 2 and 4 are ignored.

## How to check

Before changing, record the interface, S, G, app, MLD version, SSM range and PIM mode.

1. In Wireshark, read Record Type, Number of Sources and sources under `icmpv6.type == 143`
2. Compare the data's `ipv6.src` / `ipv6.dst` with the actual S and G, and play the video too
3. On devices, look with `netsh interface ipv6 show joins` or `ip -6 maddr show`
4. On routers, look at (S,G) and the mode with `show ipv6 mld groups detail` or `show ipv6 mroute` (differs by model)

## How to roll back

Revert one thing at a time and note the date and setting values. Quit the apps and tabs using the same group, confirm the state is back to INCLUDE(S), then restore the MLD version, SSM range and PIM mode and save. After reconnecting, recheck the join and video playback.

## Summary

- Filter mode is state per interface and group, and the meaning of an empty list is reversed between INCLUDE and EXCLUDE
- ALLOW/BLOCK have opposite effects depending on the current mode, so read them together with the mode

## References

- IETF "RFC 3810 (MLDv2)": [Page](https://datatracker.ietf.org/doc/rfc3810/) (checked: 2026-12-13)
- IETF "RFC 4604 (SSM)": [Page](https://datatracker.ietf.org/doc/rfc4604/) (checked: 2026-12-13)
