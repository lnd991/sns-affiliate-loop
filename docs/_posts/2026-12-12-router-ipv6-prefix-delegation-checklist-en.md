---
layout: post
title: "Checklist before configuring IPv6 prefix delegation (PD)"
description: "Items to check before using IPv6 prefix delegation: how it works, the requested length, distribution to downstream routers, affected devices, where settings live, and how to revert."
category: network
translation_key: router-ipv6-prefix-delegation-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-prefix-delegation-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-999.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

In IPv6, the provider assigns a block of addresses (a prefix) per line, and the router divides it among the networks in the home. This mechanism is called prefix delegation (PD). Changing PD can change every IPv6 address in the house at once, so deciding the purpose and how to revert beforehand is important. [The router IPv6 settings checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-settings-checklist/) covers IPv6 settings overall, [home network IP planning](/sns-affiliate-loop/en/2026/12/12/home-network-ip-planning-checklist/) covers address design inside the home, and [the IPv6 DNS settings checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-dns-checklist/) covers how DNS is distributed.

With PD, the router requests "give me a prefix of this length" on the WAN side, and the provider delegates an allowed range. The router splits the received prefix into /64 per LAN (normally) and distributes to hosts. The delegated length and reuse timing differ by contract and device, so check the provider's guidance and the router's display.

## Check items before starting

Before opening the settings screen, check the following in order.

| Check item | What to confirm |
| --- | --- |
| Mechanism and contract support | Whether the contract provides IPv6 (PD) and delegation can be received on the WAN side |
| Requested length | Whether the length delegated under the contract is enough for the number of /64s needed. Requesting too narrow a prefix can fail |
| Distribution to downstream routers | If using a second or later router in router mode, whether the model setup allows further delegation from upstream |
| Affected devices | Fixed IPv6 addresses, port forwarding, VPN, NAS, printers and other devices that break when the address changes |
| Where settings live | Where the WAN-side PD request length, LAN-side prefix assignment and RA enablement are |
| How to revert | Whether a copy of current values, pre-change screens and a post-restart restore procedure are ready |

The requested length is a narrower range as the number gets larger. Each LAN must be a /64, so first estimate whether you can secure one /64 per network. For example, if /56 is delegated you can take many /64s, but the actual value depends on the contract. If you request a prefix narrower than the contract range out of greed, the delegation itself can fail.

When downstream routers are stacked in "router mode," each requests PD, and if upstream does not honor it, only the downstream side loses IPv6. To avoid a double router, you can also set the downstream to bridge (AP) mode. The entry points for settings are around WAN "DHCPv6-PD" and "prefix request length," and LAN "prefix assignment" and "RA." Item names differ by model, so use the admin screen search or the manual.

## Checking after configuration

After changing and reconnecting, check that the delegated prefix appears on the WAN status screen. Then check that PCs and smartphones have /64 IPv6 addresses and can communicate via an IPv6-capable check site. If there are downstream routers, check that they also received their own /64. Devices using port forwarding or fixed addresses must be reconfigured for the new prefix. If speed or name resolution looks wrong, temporarily disable IPv6 to isolate whether the cause is PD or DNS.

## Summary

- Before configuring, check whether the contract supports PD, the number of /64s needed, the downstream router setup, affected devices, where settings live and how to revert
- Keep the requested length within the contract range, and assign so each LAN gets a /64
- After changing, review the WAN delegation result, host addresses, downstream assignments, and port forwarding or fixed addresses; on problems, disable IPv6 to isolate

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the proper introduction and implementation of telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
