---
layout: post
title: "Checks when suspecting an MTU black hole in IPv6"
description: "For IPv6 MTU black holes, where small traffic passes but only large traffic stops: how to recognize the symptoms, when PMTUD and ICMPv6 are blocked, measuring the boundary with ping, how it differs from MSS clamping, firewall allowances, and how to revert."
category: network
translation_key: router-ipv6-mtu-blackhole-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-mtu-blackhole-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1263.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

In IPv6, routers along the path do not fragment packets; oversized packets are silently dropped. If the ICMPv6 "Packet Too Big" that should announce the drop does not arrive, the sender keeps sending the same size and communication stalls. This is an MTU black hole. [The IPv6 MTU and MSS checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mtu-checklist/) covers the basics of MTU and MSS, [the WireGuard path MTU discovery checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-wireguard-mtu-discovery-checklist/) covers problems inside tunnels, and [the checklist before changing the IPv6 ICMPv6 filter](/sns-affiliate-loop/en/2026/12/12/router-ipv6-icmp-filter-checklist/) covers which ICMPv6 to allow.

## Check items

| Check item | What to confirm |
| --- | --- |
| Symptoms | Does small traffic pass while only large traffic stops? Do web pages stall mid-load, TLS hang, SSH freeze after login, and similar symptoms overlap? |
| Path MTU | Measure the largest size that passes with a don't-fragment ping, and check that data size plus 40 + 8 bytes matches the path MTU |
| Packet Too Big | Whether ICMPv6 type 2 is blocked by a firewall or the host |
| MSS clamping | Even if clamping made the symptoms disappear, whether the path MTU and ICMPv6 problems remain |
| Firewall | Whether handling of neighbor discovery (133–136), type 2, and Echo (128/129) is consistent with RFC 4890 |
| How to revert | Whether you recorded the MTU, MSS and firewall settings before changes and can verify both small and large traffic after reverting |

## Telling the symptoms apart

A black hole shows up as "small traffic passes, only large traffic fails." Even though ping works and DNS resolves, web pages stall mid-load, TLS connections hang, SSH freezes after login, and only large files or mail attachments fail. The characteristic look is a site that "starts to open and then stops." If it only happens with a VPN or tunnel, encapsulation may have reduced the path MTU.

## When PMTUD and ICMPv6 are blocked

PMTUD (Path MTU Discovery) relies on the Packet Too Big (type 2) returned by a router that cannot forward a packet. If a firewall blocks this notification, the sender loses the means to learn the path is smaller. Common causes are blocking ICMPv6 wholesale, or rules that drop all inbound traffic from outside. The minimum IPv6 MTU is 1280, so Packet Too Big must be allowed through even though it can be larger than 1280. It is hard to tell whether it is not arriving or not being sent, so first check whether it is blocked.

## Measuring the boundary with ping

Find the largest size that passes with a don't-fragment ping. Windows: `ping -6 -l 1400 -f <peer>`, Linux: `ping -6 -M do -s 1400 <peer>`, macOS: `ping6 -D -s 1400 <peer>`. `-l` and `-s` refer to the data portion, so the actual packet is the data size plus 40 (IPv6 header) and 8 (ICMPv6). With MTU 1500 the limit is 1452; with PPPoE 1492 it is 1444. Increase from 1200 in steps of 20–50 and record the boundary where it stops passing. If 1452 passes and 1453 does not, the path is 1500; if it stops at 1444, the path is 1492 or less. `tracepath -6 <peer>` also shows the minimum MTU.

## Difference from MSS clamping

MSS clamping rewrites the MSS in the TCP SYN to make TCP segments smaller. It works for TCP, but not for UDP-based QUIC (HTTP/3) or ICMPv6 notifications. Even if clamping makes the symptoms disappear, that only hides them; the path MTU and ICMPv6 problems remain. Even as a stopgap, do not skip investigating the cause.

## What to allow in the firewall

Decide the exact policy according to RFC 4890. At minimum, allow neighbor discovery (types 133–136) and Packet Too Big (type 2) in both directions. Echo (128/129) is classified by RFC 4890 as traffic that should not be dropped, so allow it as far as needed for diagnostics; if you do not want it always open, limit it with rate limiting or similar. Check both the router and the host, and keep the basic stance of blocking new outbound traffic while allowing responses.

## How to revert

Record the MTU, MSS clamping rules and firewall settings before changes. To revert, restore the original values, restart, and check small and large traffic, name resolution and web display. For a tunnel, restore the inner MTU to the recorded value (for example, 1420 for WireGuard). When working remotely the connection may drop, so prepare a local entry point or a setting that reverts on restart before making changes. If it seems fixed but recurs, another device or the line MTU is still a cause.

## Summary

- If small traffic passes and only large traffic stops, suspect an MTU black hole where ICMPv6 Packet Too Big is not arriving
- Measure the boundary with a don't-fragment ping, add 40 + 8 bytes to the data size, and compare with the MTU
- MSS clamping only affects TCP. Change one place at a time, record the original values and how to revert, and after reverting verify both kinds of traffic

## References

- IETF "RFC 8200: Internet Protocol, Version 6 (IPv6) Specification": [Page](https://www.rfc-editor.org/rfc/rfc8200.txt) (checked: 2026-12-13)
- IETF "RFC 8201: Path MTU Discovery for IP version 6": [Page](https://www.rfc-editor.org/rfc/rfc8201.txt) (checked: 2026-12-13)
- IETF "RFC 8899: Packetization Layer Path MTU Discovery for Datagram Transports": [Page](https://www.rfc-editor.org/rfc/rfc8899.txt) (checked: 2026-12-13)
- IETF "RFC 4890: Recommendations for Filtering ICMPv6 Messages in Firewalls": [Page](https://www.rfc-editor.org/rfc/rfc4890.txt) (checked: 2026-12-13)
