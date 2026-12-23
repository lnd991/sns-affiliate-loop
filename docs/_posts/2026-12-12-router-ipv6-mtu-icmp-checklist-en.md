---
layout: post
title: "Checklist for verifying the relationship between IPv6 MTU and ICMPv6"
description: "When adjusting MTU in IPv6: why ICMPv6 Packet Too Big is necessary, what happens if it is blocked, what the minimum MTU of 1280 means, measuring the boundary with ping, rules to allow, and how to revert."
category: network
translation_key: router-ipv6-mtu-icmp-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-mtu-icmp-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1339.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

In IPv6, routers along the path do not fragment packets. A router that drops an oversized packet is supposed to notify the sender with ICMPv6 "Packet Too Big" (type 2). If this notification does not arrive, the sender keeps sending the same size and communication stalls. [The IPv6 MTU and MSS checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mtu-checklist/) covers the basics of MTU and MSS, [the MTU black hole checks](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mtu-blackhole-checklist/) cover stalled traffic, and [the checklist before changing the IPv6 ICMPv6 filter](/sns-affiliate-loop/en/2026/12/12/router-ipv6-icmp-filter-checklist/) covers which ICMPv6 to allow overall.

## Relationship between MTU and ICMPv6

MTU is the maximum size of one IP packet, including the 40-byte IPv6 header. Since routers do not fragment, packets larger than the smallest MTU on the path (the path MTU) do not pass. PMTUD (Path MTU Discovery), which finds the path MTU, depends on the Packet Too Big returned by a router that cannot forward. The notification carries the MTU value "you may shrink to this size next," and the sender reduces its size accordingly. ICMPv6 is not just for diagnostics; it is the mechanism that determines MTU.

## What happens if it is blocked

Blocking Packet Too Big means small traffic passes but only large traffic fails. Even though ping works and name resolution succeeds, web pages stall mid-load, TLS connections hang, SSH freezes after login, and only large attachments fail to send. ICMPv6 error notifications may be rate-limited, so failures can look intermittent. The same applies when a NAT or stateful firewall drops errors related to existing connections as if they were new inbound traffic.

## What the minimum MTU of 1280 means

IPv6 assumes every link has an MTU of at least 1280 bytes. Even when PMTUD is unavailable, 1280 must be deliverable. If the MTU in a Packet Too Big is below 1280, it is smaller than IPv6's minimum, so shrinking further is not the way to solve it. In terms of ping data size, 1280 − 40 − 8 = 1232 bytes corresponds to the minimum packet including the IPv6 and ICMPv6 headers.

## Measuring the boundary with ping

Find the largest size that passes with a don't-fragment ping. Windows: `ping -6 -f -l 1400 <peer>`, Linux: `ping -6 -M do -s 1400 <peer>`, macOS: `ping6 -D -s 1400 <peer>`. `-l` and `-s` are the data portion, so the actual packet is the data size + 40 + 8. The upper limit is about 1452 for MTU 1500, 1444 for PPPoE 1492, and 1372 for WireGuard 1420. Increase from 1200 and record the boundary where it stops passing, then compare with `tracepath -6 <peer>`. If even 1280 (data 1232) does not pass, suspect the link or address configuration before MTU.

## Rules to allow

Decide the exact policy according to RFC 4890.

| Type | Number | Handling |
| --- | --- | --- |
| Packet Too Big | 2 | Allow in both directions without dropping. Rate limiting is acceptable |
| Neighbor Discovery (ND) | 133–136 | Allow within the link |
| Echo Request / Reply | 128/129 | Only as far as needed for diagnostics. Do not open it to the outside without limits |
| Destination Unreachable / Time Exceeded | 1/3 | To convey the reason for failure, allow responses related to the corresponding traffic |

The basic stance is to keep new outbound traffic blocked while allowing responses and related errors.

## How to revert

Record the MTU, MSS clamping and firewall rules before changes. To revert, restore the original values, restart, and check small traffic, large traffic, name resolution and web display. When working remotely the connection may drop, so prepare a local entry point or a setting that reverts on restart before making changes. If it seems fixed but recurs, another device or tunnel MTU is the cause.

## Check items before starting

| Check item | What to confirm |
| --- | --- |
| Path MTU | Whether the don't-fragment ping boundary matches the `tracepath` value |
| Packet Too Big | Whether type 2 is blocked on both hosts and routers |
| Minimum MTU | Whether 1280 (data 1232) passes, and whether a value below 1280 is being forced |
| Scope of symptoms | Whether only large traffic stops while small traffic passes, and whether it is intermittent |
| Mapping errors to existing traffic | Whether a NAT or firewall drops related errors |
| Record before changes | Original MTU, MSS and rules, how to revert, whether a restart is needed |

## Summary

- Since IPv6 routers do not fragment, the path MTU reaches the sender via ICMPv6 Packet Too Big. ICMPv6 is the core mechanism of MTU adjustment
- Blocking type 2 stops only large traffic while small traffic passes. NAT and stateful firewalls can cause the same symptom
- The minimum MTU is 1280 (1232 as ping data). Measure the boundary with don't-fragment pings, allow type 2 and ND, change one place at a time, and record the original values and how to revert

## References

- IETF "RFC 8200: Internet Protocol, Version 6 (IPv6) Specification": [Page](https://www.rfc-editor.org/rfc/rfc8200.txt) (checked: 2026-12-13)
- IETF "RFC 8201: Path MTU Discovery for IP version 6": [Page](https://www.rfc-editor.org/rfc/rfc8201.txt) (checked: 2026-12-13)
- IETF "RFC 4443: Internet Control Message Protocol (ICMPv6) for the Internet Protocol Version 6 (IPv6) Specification": [Page](https://www.rfc-editor.org/rfc/rfc4443.txt) (checked: 2026-12-13)
- IETF "RFC 4890: Recommendations for Filtering ICMPv6 Messages in Firewalls": [Page](https://www.rfc-editor.org/rfc/rfc4890.txt) (checked: 2026-12-13)
- IETF "RFC 8899: Packetization Layer Path MTU Discovery for Datagram Transports": [Page](https://www.rfc-editor.org/rfc/rfc8899.txt) (checked: 2026-12-13)
