---
layout: post
title: "Checklist before using 6to4"
description: "Before connecting IPv6 with 6to4: the 2002::/16 mechanism, why it depends on relays, situations to avoid, alternative tunnel methods, and how to revert."
category: network
translation_key: router-ipv6-6to4-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-6to4-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1278.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

6to4 is an early transition method for carrying IPv6 over an IPv4 line. These days native IPv6 is available on many lines, so check whether you have it first and use 6to4 only if you have a reason. For tunnels in general, see the [IPv6 tunnel connection checks](/sns-affiliate-loop/en/2026/12/12/router-ipv6-tunnel-checklist/); for leaving it to the upstream device, see [IPv6 passthrough checks](/sns-affiliate-loop/en/2026/12/12/router-ipv6-passthrough-checklist/); and for defending your home, see [Home network security checks](/sns-affiliate-loop/en/2026/12/12/home-network-security-checklist/).

## What 6to4 is

6to4 encapsulates IPv6 packets in IPv4 to carry them, and was defined in RFC 3056. It uses protocol number 41, lets 6to4 sites communicate with each other without configuration at both ends, and reaches native IPv6 through a relay router. It is a temporary transition means and requires your own dedicated global IPv4 address. Private addresses and shared CGNAT addresses don't satisfy that premise.

## How 2002::/16 works

The prefix for 6to4 is 2002::/16. The 32-bit IPv4 address is embedded after the fixed 16-bit part, giving 2002:V4ADDR::/48. For example, 192.0.2.1 becomes 2002:c000:0201::/48. You can read the IPv4 address out of the IPv6 address, and if the IPv4 address changes, the prefix changes too.

## Why it depends on relays

6to4 sites can talk directly to each other's IPv4 addresses, but talking to a native IPv6 peer requires a relay router that bridges both. The relay is operated by third parties, and the outbound and return paths can differ. The scheme of reaching the nearest relay via an anycast address (192.88.99.1) was defined in RFC 3068, but was deprecated in RFC 7526 due to high failure rates and similar issues, and new implementations are discouraged and should be disabled by default. Relay outages, quality drops and asymmetric routes are outside your control.

## Situations to avoid

- Lines where native IPv6 (such as IPoE) is available
- Uses where delay or disconnection is painful, such as meetings, VPN or games
- No public IPv4 address, or inside CGNAT or double NAT
- Environments that need stable communication for working from home
- Cases premised on a fixed connection or publishing a server

## Alternative tunnel methods

| Method | Characteristics |
| --- | --- |
| Native IPv6 | Provider IPoE or IPv6 option. Top priority |
| 6in4 (tunnel broker) | Fixed peer, uses a public IPv4 address |
| WireGuard / OpenVPN / IPsec | Carries IPv6 over a VPN, can be encrypted |
| Tailscale / ZeroTier | Mesh-style virtual network |
| IPv6 passthrough | When the upstream HGW terminates IPv6 |

## How to revert

Before changes, note the admin screen values with screenshots. Disable the router's "6to4" or "IPv6 tunnel" settings, and any device-side settings too. After restarting, check that IPv4 web browsing and email work, and that no device is left with an address starting with 2002::.

## Summary

- 6to4 is a temporary transition method that embeds an IPv4 address in 2002::/16, and needs your own dedicated global IPv4 address
- Communication to native IPv6 depends on relays, and the anycast relay was deprecated in RFC 7526
- Consider alternatives first, and if you use it, note the values before changes and how to revert

## References

- RFC 3056 "Connection of IPv6 Domains via IPv4 Clouds": [Page](https://www.rfc-editor.org/rfc/rfc3056) (checked: 2026-12-13)
- RFC 7526 "Deprecating the Anycast Prefix for 6to4 Relay Routers": [Page](https://www.rfc-editor.org/rfc/rfc7526) (checked: 2026-12-13)
