---
layout: post
title: "Checklist before using NAT66 with IPv6"
description: "NAT66, which translates IPv6 addresses, differs from IPv4 NAT in both mechanism and impact. This article covers when it is needed, effects on reachability and privacy, supported devices, and how to revert."
category: network
translation_key: router-ipv6-nat66-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-nat66-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1080.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

IPv6 was designed around the premise that each device has its own address, so unlike IPv4 there are few situations where a router translates addresses. But when switching or combining lines, you may want to keep internal addresses and swap only the outside. NAT66 is a candidate for that. [The IPv6 settings checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-settings-checklist/) covers the full set of IPv6 settings, [the IPv6 firewall checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-firewall-checklist/) covers allow rules, and [the home network security checklist](/sns-affiliate-loop/en/2026/12/12/home-network-security-checklist/) covers overall safety settings.

NAT66 is a collective term for mechanisms that translate IPv6 addresses to IPv6 addresses. The representative NPTv6 (RFC 6296) replaces only the internal and external prefix portions and does not translate port numbers. It is a "stateless" scheme that keeps no connection state, adjusting so as not to break transport-layer checksums. IPv4 NAT44, by contrast, is a stateful translation that maps multiple hosts to one global address and port numbers. Where NAT44 compensates for address shortage, NPTv6 aims to re-map prefixes, and its side effects are not the same.

NAT66 tends to be needed when you want to keep internal addresses even after changing ISP, use multiple lines, or avoid reconfiguring hosts when the prefix changes. Conversely, if you only want to be less visible from outside, a default-deny firewall is often enough, and NAT66 can cost reachability for little benefit.

Easily overlooked impacts: protocols that embed addresses in their payload (SIP, FTP and others) break under translation, and connections initiated from outside do not arrive unless the firewall allows them. After translation each host still has a reachable address, so it does not necessarily "hide" as with NAT44. The host's temporary addresses (privacy extensions) work internally, but the translation logs retain the mapping. Supported devices are limited: home routers offer it under names like "IPv6 NAT," and NPTv6 has settings on OpenWrt, pfSense/OPNsense and others. Names and capabilities differ by model, so check the manual.

## Check items before starting

| Check item | What to confirm |
| --- | --- |
| Connection type and address assignment | Whether the prefix is dynamic or fixed, and what breaks if it changes |
| Record of the current setup | Whether you saved internal/external prefixes, host addresses and existing rules screen by screen |
| Need for NAT66 | Whether the purpose of line switching or combining is clear, and whether a firewall alone is insufficient |
| Choice of method | Stateless NPTv6 or stateful NAT66, and whether you are assuming port translation |
| Relationship with the firewall | Translation is not blocking. Can you keep inbound new connections blocked? |
| How to revert | Whether you prepared a settings backup, pre-translation values and a reset procedure |

## Checking after installation

After configuring, check the line-side prefix with an external check site and the internal prefix on a host. Then try the services you use one by one (web, mail, video conferencing), and verify inbound-initiated connections from another line. Also check that DNS reverse lookups and address-notifying services (dynamic DNS and so on) have not registered the old address.

If a problem appears, first temporarily remove the translation and repeat the same operation to isolate whether NAT66 is the cause. To revert, restore the saved settings, reset the host cache, and recheck. If it does not return to normal, reset the device and set the admin password again.

## Summary

- NAT66 has a different purpose from NAT44; NPTv6 statelessly translates only the prefix
- It is needed to keep internal addresses when switching or combining lines. For concealment alone, a firewall is often enough
- Translation is not blocking, so decide the default-deny policy and how to revert before configuring

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the proper introduction and implementation of telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
