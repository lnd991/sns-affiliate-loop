---
layout: post
title: "Checklist before using IPv6 anycast at home"
description: "How anycast differs from unicast and multicast, common examples, where it comes into play at home, commands to check it, and why you must not assign the same address to several devices."
category: network
translation_key: router-ipv6-anycast-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-anycast-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1298.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

IPv6 addresses have three uses: unicast, multicast and anycast. Anycast is the mechanism of assigning the same address to several devices and delivering to the one whose route is nearest; at home you come into contact with it indirectly through public DNS and CDNs. Here we organize the differences worth understanding before touching settings, and how to check them. [IPv6 multicast routing checks](/sns-affiliate-loop/en/2026/12/12/router-ipv6-multicast-routing-checklist/), [Router IPv6 settings checks](/sns-affiliate-loop/en/2026/12/12/router-ipv6-settings-checklist/) and [Home network troubleshooting checks](/sns-affiliate-loop/en/2026/12/12/home-network-troubleshooting-checklist/) are also worth a look.

## What anycast is

In RFC 4291, unicast is an identifier for "one interface", multicast delivers "to all of a set", and anycast delivers "to the one of a set that is nearest by route". Even if several devices claim the same address, only one receives the packet.

| Type | Reaches | Address example | Main uses |
| --- | --- | --- | --- |
| Unicast | One device | 2001:db8::10 | Ordinary devices and servers |
| Multicast | Everyone in the group | ff02::1 (all nodes) | Neighbor discovery, router advertisements |
| Anycast | The nearest one | Public DNS addresses | DNS, CDN, root servers |

Anycast is not a special address format; it is assigned out of the unicast space. It cannot be distinguished by appearance and only works when the device has an explicit setting for it (RFC 4291).

## Common examples

- **DNS**: Root servers and public resolvers advertise the same address around the world, and the nearest site responds (RFC 4786).
- **CDN**: Distribution servers hold the same address at many sites, and the nearby site answers.
- **Subnet router anycast**: The address with "prefix plus an interface ID of all zeros" on each subnet reaches one of the routers on that link. Routers are required to support it (RFC 4291).
- **6to4 relay**: The anycast 192.88.99.1 was used, but is now deprecated (RFC 7526).

## Where it comes into play at home

1. **Specifying public DNS over IPv6**: When you set a public resolver on a router or PC, the nearest site responds. Google Public DNS uses `2001:4860:4860::8888` and `2001:4860:4860::8844`; Cloudflare uses `2606:4700:4700::1111` and `2606:4700:4700::1001`.
2. **Video and web delivery**: You benefit from CDN anycast without being aware of it.
3. **Inside your home router**: Subnet router anycast exists automatically, but it is not something you configure in the admin screen.

## How to check

- **Watch the response**: `ping -6 2001:4860:4860::8888` (Windows), `ping6` (macOS/Linux). If public DNS responds, the IPv6 route and communication are alive.
- **Watch the route**: `tracert -6 2001:4860:4860::8888` or `traceroute6`. Which site is near you is decided by the route, so trying from another connection such as tethering lets you see the route change.
- **Query DNS directly**: `nslookup example.com 2001:4860:4860::8888`, `dig @2606:4700:4700::1111 example.com`.
- **Look at the settings**: On Windows, `Get-DnsClientServerAddress` or `route print -6`. In the router admin screen, check the IPv6 DNS and prefix.

However, you cannot conclude from a ping response which site answered. Check in the order: whether there is a response, and whether behavior changes when the route changes.

## Points to watch

- **Don't manually assign the same address to two home devices**: Without routing control, which one responds becomes unstable and communication tends to drop.
- **Don't use reserved addresses for ordinary devices**: The top 128 interface IDs in a subnet are reserved and must not be used for unicast (RFC 2526). Avoid prefix plus 0 as well.
- **Long connections can break**: When the route changes, the same connection may reach another site and fail (RFC 4786).
- **Hard to identify the node when troubleshooting**: Since it's hard to tell which site is answering, use identification means like NSID or hostname if available (RFC 4786).
- **Anycast is not encryption**: Confidentiality is secured by another mechanism such as DNS over HTTPS/TLS.
- **Don't rely on old transition technology**: The 6to4 anycast is deprecated (RFC 7526).

## Summary

- Anycast places the same address in several places and delivers to the one nearest by route
- It looks the same as unicast and needs explicit configuration and routing
- At home you benefit from it in the form of public DNS and CDNs
- Don't manually share the same address inside the home, and check in the order ping, route, DNS query

## References

- IETF "RFC 4291: IP Version 6 Addressing Architecture": [Page](https://datatracker.ietf.org/doc/rfc4291/) (checked: 2026-12-13)
- IETF "RFC 2526: Reserved IPv6 Subnet Anycast Addresses": [Page](https://datatracker.ietf.org/doc/rfc2526/) (checked: 2026-12-13)
- IETF "RFC 4786: Operation of Anycast Services": [Page](https://datatracker.ietf.org/doc/rfc4786/) (checked: 2026-12-13)
- IETF "RFC 7526: Deprecating the Anycast Prefix for 6to4 Relay Routers": [Page](https://datatracker.ietf.org/doc/rfc7526/) (checked: 2026-12-13)
- Google "Get Started with Google Public DNS": [Page](https://developers.google.com/speed/public-dns/docs/using) (checked: 2026-12-13)
- Cloudflare "IP addresses": [Page](https://developers.cloudflare.com/1.1.1.1/ip-addresses/) (checked: 2026-12-13)
