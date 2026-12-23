---
layout: post
title: "Checklist for checking the router's IPv6 router advertisements (RA)"
description: "A checklist for IPv6 router advertisements (RA): what they distribute to hosts, the meaning of the M and O flags, the prefix distribution scope, affected hosts, where settings live, and how to revert."
category: network
translation_key: router-ipv6-radvd-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-radvd-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1025.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

The centerpiece of IPv6 host autoconfiguration is the router advertisement (RA). Changing RA changes at once how smartphones, work PCs and IoT devices connect. For IPv6 settings overall see [the IPv6 settings check](/sns-affiliate-loop/en/2026/12/12/router-ipv6-settings-checklist/), for DNS [the DNS settings check](/sns-affiliate-loop/en/2026/12/12/router-ipv6-dns-checklist/), and for the upstream prefix [the prefix delegation check](/sns-affiliate-loop/en/2026/12/12/router-ipv6-prefix-delegation-checklist/).

## Check items before starting

| Check item | What to confirm |
| --- | --- |
| Role of RA | The information distributed (prefix, gateway, DNS, M/O flags) and lifetimes |
| M flag | Current value. If 1, is the intent to distribute addresses via DHCPv6? |
| O flag | Current value. If 1, is the intent to distribute DNS etc. via DHCPv6? |
| Prefix distribution | Prefix and length (normally /64), A and L flags, lifetimes |
| Affected hosts | How PCs, smartphones and IoT devices treat the M/O flags and SLAAC |
| Where settings live and how to revert | LAN-side RA and DHCPv6 settings, pre-change values, steps to disable IPv6 |

Routers send RAs periodically and also in response to host requests (Router Solicitation). The contents are the prefix for autoconfiguring addresses, the default gateway lifetime, DNS, and the M/O flags. Prefix information carries the A flag (allow autoconfiguration), the L flag (on-link), and valid and preferred lifetimes. An advertisement with Router Lifetime 0 means that router should not be used as the default gateway.

The M flag (Managed) signals getting addresses via DHCPv6, and the O flag (Other) signals getting non-address information such as DNS via DHCPv6. When M=1, O=1 is common, but hosts do not necessarily comply. Some OSes use SLAAC only and ignore the M flag (e.g. Android), so check per host.

Affected are PCs, smartphones, tablets, game consoles, smart appliances, VPNs and virtual machines. Since address generation and DNS handling differ by OS and generation, list them split by Wi-Fi/wired and work/personal. Recording addresses and DNS per host after the change speeds up isolation.

On most models the settings are under LAN-side items like "IPv6 settings," "RA" or "DHCPv6 server." Do not confuse them with WAN-side acquisition settings; on some models the distributed prefix changes in conjunction with passthrough or prefix delegation. Note the item names and current values screen by screen.

Decide how to revert before changing. Note the original values, provider-recommended values, defaults and steps to temporarily disable IPv6, and change one thing at a time. Even after reverting, hosts keep old information for the rest of its lifetime, so reconnect Wi-Fi or restart, and on Windows also try ipconfig /release6 and /renew6. Restarting in the order ONT, router, host makes isolation easier.

## Checking after configuration

1. Recheck the RA send status, M/O flags and distributed prefix in the admin screen.
2. Check address, gateway and DNS with ipconfig /all on Windows; ifconfig (address), netstat -rn (gateway) and scutil --dns (DNS) on macOS; ip -6 addr, ip -6 route and resolvectl status (or /etc/resolv.conf) on Linux.
3. Try connecting over Wi-Fi and wired, on PCs, smartphones and IoT devices.
4. For hosts that cannot connect, isolate whether it is IPv6 only or IPv4 fails too.
5. On problems, restore the original and check communication after restart.

## Summary

- RA distributes the prefix, gateway, DNS and M/O flags. M is DHCPv6 addresses and O other information, but whether hosts comply depends on the OS.
- Settings are mainly LAN-side RA and DHCPv6. Also watch interaction with WAN-side, passthrough and prefix delegation.
- Record pre-change values and revert steps, and check hosts separately over Wi-Fi and wired.

## References

- IETF "RFC 4861: Neighbor Discovery for IP version 6 (IPv6)": [Page](https://datatracker.ietf.org/doc/html/rfc4861) (checked: 2026-12-12)
- IETF "RFC 4862: IPv6 Stateless Address Autoconfiguration": [Page](https://datatracker.ietf.org/doc/html/rfc4862) (checked: 2026-12-12)
