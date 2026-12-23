---
layout: post
title: "Checklist before using the IPv6 ND proxy"
description: "The role of the ND proxy, when to use it, its relationship with router advertisements (RA) and prefix delegation, supported devices, where settings live, and how to revert."
category: network
translation_key: router-ipv6-nd-proxy-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-nd-proxy-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1033.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

The IPv6 ND proxy (Neighbor Discovery proxy) is a feature to consider when you want home devices to use the address assigned from upstream as-is. When the ONT hands out only one prefix and prefix delegation (PD) is unavailable, it is an option for passing IPv6 without NAT. Because it is tightly coupled with RA and PD, first sort out what you are changing. For router advertisements see [the IPv6 RA checks](/sns-affiliate-loop/en/2026/12/12/router-ipv6-radvd-checklist/), for address distribution [the prefix delegation (PD) checks](/sns-affiliate-loop/en/2026/12/12/router-ipv6-prefix-delegation-checklist/), and for double routers [the bridge mode checks](/sns-affiliate-loop/en/2026/12/12/router-bridge-mode-checklist/).

The ND proxy bridges Neighbor Discovery (NS/NA) between interfaces so that LAN hosts can hold the upstream prefix and still resolve the gateway. Unlike a bridge, which passes whole frames, it relays only Neighbor Discovery. Because devices are directly visible on the upstream line, also check the upstream firewall and the terms of your contract.

Typical situations: the WAN side has only one /64 and PD cannot provide more prefixes for the LAN, or you want hosts to have global IPv6 addresses without NAT66. If PD is available, PD makes for a more straightforward setup. Enabling both on the same prefix can cause RA contents and routes to conflict and communication to become unstable.

## Check items before starting

Before opening the settings screen, note the following.

| Check item | What to confirm |
| --- | --- |
| Role of the ND proxy | Can you explain what it relays and how it differs from a bridge or NAT66? |
| When to use it | Is there only one WAN /64, is PD unavailable, or do you want to avoid NAT66? |
| Relationship with RA | Is the prefix advertised on the LAN the same as upstream, and is there no router advertising it twice? |
| Relationship with PD | Are you not using PD at the same time, and have you decided which is primary? |
| Supported devices | Does your model and firmware have an ND proxy item, and is it documented in the manual? |
| Where settings live and how to revert | A copy of current and default values, the steps to disable and restart, and how to renew on hosts |

Names differ by model, and some devices have no such item. Look for IPv6 settings and check the manual. Take screenshots before changes and note default values, prefixes and RA settings. Hosts may keep old addresses, so also decide the restart procedure after reverting.

## Checking after configuration

After enabling it, check that LAN hosts have IPv6 addresses from the upstream prefix and can reach the gateway. Display the address on the host, and see whether ping to the upstream router works and whether an IPv6-capable check site is reachable. Also check the WAN-side prefix and that there is no duplicate advertisement.

If it does not connect, disable the ND proxy, restart, and see whether it returns to normal. If not, also check RA and PD settings. If hosts keep old addresses, renew them by reconnecting or restarting before retrying.

## Summary

- The ND proxy is considered when you want LAN hosts to use the upstream prefix, but prefer PD when it is available
- Before configuring, check its role, when to use it, the relationship with RA and PD, supported devices, where settings live, and how to revert
- After configuring, check host addresses and connectivity; on problems, disable it, restart, and renew on hosts too

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the proper introduction and implementation of telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
