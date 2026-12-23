---
layout: post
title: "Checklist before introducing IPv6 NPTv6"
description: "The NPTv6 mechanism and how it differs from NAT66, advantages and limits of prefix translation, when it is needed, supported devices, and how to revert, organized as items to check before introducing it."
category: network
translation_key: router-ipv6-nptv6-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-nptv6-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1084.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

In IPv6, each host normally has a global address, so address translation like IPv4's is not needed in principle. However, when switching lines or using multiple ISPs, you may not want to renumber internal addresses to match the upstream prefix. A candidate for that is NPTv6 (Network Prefix Translation for IPv6), which translates only the IPv6 prefix. [The router IPv6 settings checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-settings-checklist/) covers the overall picture of IPv6 settings, [the prefix delegation (PD) checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-prefix-delegation-checklist/) covers receiving prefixes from upstream, and [the home network IP planning checks](/sns-affiliate-loop/en/2026/12/12/home-network-ip-planning-checklist/) cover address design inside the home.

NPTv6 is a scheme defined in RFC 6296 that rewrites only the prefix portion of the IPv6 address that goes upstream. With a typical /48, the interface ID (IID) identifying the host is preserved, but with /49 or longer (more than 48 bits) prefixes part of the IID is adjusted. Translation is one-to-one and keeps no per-connection state. It adjusts so checksums do not change, so there is no need to rewrite TCP or UDP headers.

## Check items before starting

Before opening the settings screen, check the following in order.

| Check item | What to confirm |
| --- | --- |
| Mechanism | Is it a scheme that translates only the prefix, one-to-one, and stateless? |
| Difference from NAT66 | Can you distinguish a stateful NAT with port translation from stateless NPTv6? |
| Advantages | Will internal addresses avoid renumbering when upstream changes, and are inbound connections needed? |
| Limits | Applications that embed addresses, IPsec AH, split DNS, and whether port multiplexing is possible |
| When it is needed | Is this a setup without PI addresses, for line switching or multihoming? |
| Supported devices and how to revert | Does your model support it, and do you have a copy of current values and a restore procedure? |

The term "NAT66" is often used as an umbrella for IPv6 address translation, and what it refers to differs by implementation. Conventional NAT, which is stateful, translates port numbers and multiplexes several hosts onto one address, is a different thing from stateless one-to-one NPTv6. Do not judge by the menu item name alone; check the manual to see which scheme it is.

The advantage of NPTv6 is that even when the upstream prefix changes, internal addresses, access controls and logging settings need not be redone. Being stateless, existing connections are less likely to drop on device restart, and it is easier to make redundant across multiple devices. Since it is one-to-one, not only outbound connections but inbound connections allowed by the firewall also work.

There are limits, though. It can be a poor fit for protocols that embed addresses inside application data, or for IPsec AH, which authenticates the IP header. Port-based multiplexing is not possible, and there is no "NAT-like concealment" that only lets traffic through when an outbound connection has been made. Because internal and external addresses differ, DNS may need to answer differently inside and outside (split DNS). Also, when the external prefix is /48, subnet number 0xFFFF cannot be used for translation.

NPTv6 is a candidate when you cannot have provider-independent (PI) addresses and want to keep internal addresses across line switching or multihoming. Conversely, if giving hosts direct global addresses is fine, a setup without translation is more compatible with applications. Check support in the router's spec list or admin menu. Names differ by model ("NPTv6," "prefix translation," "IPv6 NAT"), so it is important to read the description of the scheme itself.

## Checking after configuration

After configuring, access an external check site from an internal host and see whether the displayed address is the external prefix. Then try internal-to-internal communication, outbound name resolution, and inbound connections allowed by the firewall separately. If DNS is split inside and outside, check that AAAA records are correct both from inside and from outside. If a problem appears, temporarily disable NPTv6 to isolate the impact and confirm you can return to the pre-translation state. Keep the pre-change internal and external prefixes, DNS and firewall rules noted so you can revert.

Related articles you can also check: [the checklist before using the IPv6 ND proxy](/sns-affiliate-loop/en/2026/12/12/router-ipv6-nd-proxy-checklist/), and [the checks before introducing a PLC (powerline communication) adapter](/sns-affiliate-loop/en/2026/12/12/powerline-adapter-checklist/).

## Summary

- Before introducing it, distinguish whether the scheme is stateless NPTv6 or stateful NAT66, and confirm the advantages and limits
- Judge address-embedding apps, IPsec AH, split DNS and whether port multiplexing is possible against your own environment
- After configuring, check outbound, inbound and name resolution separately, and keep the pre-change values so you can revert

## References

- IETF "RFC 6296: IPv6-to-IPv6 Network Prefix Translation": [Page](https://www.rfc-editor.org/rfc/rfc6296.txt) (checked: 2026-12-12)
