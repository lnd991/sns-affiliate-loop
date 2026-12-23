---
layout: post
title: "Checklist before distributing DNS via IPv6 RA"
description: "The idea of RDNSS and DNSSL carried in IPv6 router advertisements (RA), the conditions under which hosts accept them, coexistence with DHCPv6, and how to check and revert after configuration."
category: network
translation_key: router-ipv6-ra-dns-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-ra-dns-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1260.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

In IPv6, DNS server information can also be carried and distributed in router advertisements (RA). Putting DNS in the same advertisement as the address and gateway aligns name resolution settings without per-host configuration, but unintended values spreading make isolation harder. For RA basics see [the RA checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-radvd-checklist/), for DNS overall [the IPv6 DNS checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-dns-checklist/), for address autoconfiguration [the SLAAC checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-slaac-checklist/), and for DHCPv6-side settings [the DHCPv6 checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-dhcpv6-checklist/).

## Check items before starting

| Check item | What to confirm |
| --- | --- |
| Role of RDNSS and DNSSL | They distribute the DNS server addresses and lifetime, and the search domain list, respectively. Which to distribute |
| Values to distribute | Provider DNS or your own DNS. The blast radius if it points to ad blocking or internal name resolution |
| Conditions for hosts to accept | Whether the OS supports it, whether manual settings or a VPN override it, and whether IoT devices or printers ignore it |
| Coexistence with DHCPv6 | Current M and O flags, whether DNS is distributed via DHCPv6, and whether conflicting values overlap |
| Current values and where settings live | WAN-side acquired values, LAN-side distributed values, RDNSS/DNSSL enabled or disabled, and lifetime |
| How to revert | Original values, steps to turn off RDNSS/DNSSL, steps to restore DHCPv6 DNS distribution, host restart |

RDNSS (Recursive DNS Server) is the pair of recursive DNS server address and lifetime carried in RA. DNSSL (DNS Search List) distributes search domains like example.lan and determines the domain appended when you type a short name. Both are RA extension options, and whether the values are provider DNS or your own (ad blocking or internal name resolution) changes the scope of impact.

Hosts accept them when they accept RA, the OS supports this extension, and manual DNS settings or a VPN are not taking precedence. Support differs by OS and generation, and appliances, IoT devices and old printers may ignore it. Do not stop after testing major PCs and smartphones; list the devices you actually use.

For coexistence with DHCPv6, check the RA M flag (get addresses via DHCPv6) and O flag (get other information via DHCPv6), and whether DNS is distributed on the DHCPv6 side. If different DNS servers are distributed from both RDNSS and DHCPv6, hosts pick one, so the intended server is not necessarily used. Settle on one, or distribute the same values.

For current values and where settings live, record separately the DNS acquired on WAN, the DNS distributed on LAN, whether RDNSS/DNSSL are enabled, and the lifetimes. Admin screen item names differ by model, scattered under "RA," "IPv6 DNS," "RDNSS" and similar.

For how to revert, note the original values, steps to turn off RDNSS/DNSSL, steps to restore DHCPv6 DNS distribution, and steps to temporarily disable IPv6. After the change, old information remains on hosts for the rest of its lifetime, so also reconnect Wi-Fi or restart hosts.

## Checking after configuration

1. Check the RDNSS/DNSSL values and lifetimes, and the O flag, in the admin screen.
2. See the DNS actually used by hosts with `netsh interface ipv6 show dnsservers` and `ipconfig /all` on Windows, `scutil --dns` on macOS, and `resolvectl status` on Linux.
3. On Linux, check the RA contents with `rdisc6` or `radvdump` and compare the advertised values with what hosts show.
4. Try name resolution on the devices you use: PC, smartphone, printer, TV, etc.
5. Isolate whether only IPv6 fails or IPv4 fails too.
6. On problems, restore the original and check communication after restart.

## Summary

- RDNSS is an RA extension distributing DNS servers, DNSSL search domains. Because they have lifetimes, they remain on hosts even after you stop advertising
- Whether hosts accept them depends on OS and device. When using DHCPv6 too, decide which distributed DNS is used
- Record pre-change values and revert steps, and check the DNS actually used on each host

## References

- IETF "RFC 8106: IPv6 Router Advertisement Options for DNS Configuration": [Page](https://datatracker.ietf.org/doc/html/rfc8106) (checked: 2026-12-13)
- IETF "RFC 4861: Neighbor Discovery for IP version 6 (IPv6)": [Page](https://datatracker.ietf.org/doc/html/rfc4861) (checked: 2026-12-13)
