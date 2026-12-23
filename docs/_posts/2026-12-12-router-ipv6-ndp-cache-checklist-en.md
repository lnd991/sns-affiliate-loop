---
layout: post
title: "Checklist for checking the IPv6 NDP cache"
description: "The role of IPv6 Neighbor Discovery (NDP) and its cache, display commands on Windows, macOS and Linux, how to spot stale entries, and the impact of clearing and how to recover."
category: network
translation_key: router-ipv6-ndp-cache-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-ndp-cache-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1048.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

IPv6 communication relies on Neighbor Discovery (NDP), which resolves the actual MAC address from a destination IPv6 address, and on a cache that remembers the results temporarily. When something cannot connect, or only a particular device is unreachable, looking at the cache gives clues about whether the cause is on the host or the router side. [The router IPv6 settings checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-settings-checklist/) covers IPv6 settings overall, [the IPv6 router advertisement (RA) checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-radvd-checklist/) covers RA handling, and [the checklist before isolating home network trouble](/sns-affiliate-loop/en/2026/12/12/home-network-troubleshooting-checklist/) covers troubleshooting.

NDP combines what IPv4 splits into ARP and router discovery. It performs router discovery (RS/RA), address resolution (NS/NA), duplicate address detection and route redirection via ICMPv6. The cache (neighbor table) lists IPv6 addresses, the corresponding MAC addresses, the interface in use, and the state since the last confirmed response.

## Check items before starting

| Check item | What to confirm |
| --- | --- |
| Role of the cache | A temporary table holding IPv6-to-MAC mappings, interfaces, state and remaining lifetime |
| Display commands | Windows: `netsh interface ipv6 show neighbors`; macOS: `ndp -an`; Linux: `ip -6 neigh show` |
| Entry states | The meaning of REACHABLE, STALE, DELAY, PROBE, INCOMPLETE and FAILED |
| Spotting stale entries | State, MAC address, interface, and whether the device is actually connected |
| Impact of clearing | A few seconds of delay for re-querying, brief interruption, and that settings do not change |
| How to recover | That entries re-register automatically, ping to the gateway, Wi-Fi reconnection, restart |

### Display commands

On Windows, run `netsh interface ipv6 show neighbors` as administrator, and use `netsh interface ipv6 show neighbors <number>` to narrow the interface. On macOS, `ndp -an` lists addresses, MAC addresses, state and remaining lifetime, and on Linux use `ip -6 neigh show` (`ip -6 neigh` also works). On a router, look for items like "IPv6 neighbor table" or "NDP table" in the admin screen.

### Spotting stale entries

REACHABLE means a recently confirmed entry, STALE means the value remains but needs re-confirmation, and DELAY and PROBE mean confirmation is in progress. INCOMPLETE means the address is known but the MAC address is unresolved, and FAILED means no response was obtained. An entry may be stale if its remaining lifetime is short, its MAC address differs from the device's display, or it is on an unused interface. Do not judge by time alone; cross-check with the device's power and connection, and the router-side table.

### Impact of clearing

Deleting entries does not change the IPv6 addresses or settings themselves. The next communication triggers a re-query, which can cause a few seconds of delay or a brief interruption. Clearing stale mappings can help when a device was replaced and its MAC address changed, or when the same address moved to another device. Conversely, if the cause is a cable, Wi-Fi or the line, clearing changes nothing.

## What to do after checking

1. Before checking, save the state, MAC address and interface in a screenshot or note.
2. Before deleting, verify with the router's table or LEDs that the target device is really connected.
3. Delete individually: on Windows `netsh interface ipv6 delete neighbors <interface number> <IPv6 address>`, on Linux `ip -6 neigh del <IPv6 address> dev <interface>`. Delete suspicious entries first rather than everything.
4. Some routers can clear their cache, but the impact is broad, so avoid times when the family is using the network.
5. After deleting, send `ping -6` to the gateway (Windows `ping -6 <address>`, macOS/Linux `ping6`) and let re-registration happen by reconnecting Wi-Fi or restarting.
6. Check communication; if it does not improve, record the original state before changing settings and go back to isolating.

Related articles you can also check: [the checklist for investigating IPv6 "Neighbor Unreachable"](/sns-affiliate-loop/en/2026/12/12/router-ipv6-neighbor-unreachable-checklist/).

## Summary

- The NDP cache is a temporary table of IPv6-to-MAC mappings with states, visible via commands and admin screens
- Spot stale entries not only by remaining lifetime but by state (STALE, FAILED, etc.), MAC address and actual connectivity
- Clearing changes no settings and causes only temporary delay from re-querying. Delete individually, let ping or reconnection re-register, and investigate other causes if it does not improve

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the proper introduction and implementation of telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
