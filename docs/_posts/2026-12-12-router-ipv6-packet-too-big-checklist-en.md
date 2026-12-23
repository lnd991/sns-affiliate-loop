---
layout: post
title: "Checklist for checking ICMPv6 \"Packet Too Big\""
description: "When only large traffic stops in IPv6: what ICMPv6 Packet Too Big (type 2) conveys, its relationship with MTU, what happens when it does not arrive, firewall allowances, verifying with ping, and how to revert."
category: network
translation_key: router-ipv6-packet-too-big-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-packet-too-big-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1375.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

In IPv6, routers along the path do not fragment packets. A router that receives an unsendable-size packet notifies the sender with ICMPv6 "Packet Too Big" (type 2). [The IPv6 MTU and MSS checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mtu-checklist/) covers the basics of MTU and MSS, [the MTU-ICMPv6 relationship checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mtu-icmp-checklist/) covers how they interact, and [the ICMPv6 filter checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-icmp-filter-checklist/) covers reviewing filters overall.

## Meaning of the message

Packet Too Big is the notice "beyond here, only up to this size can pass." After the ICMPv6 header come a 32-bit MTU field (the maximum size you can send next) and part of the original packet that caused the problem. The sender reads the MTU value and reduces subsequent send sizes. The type is 2 and the code is normally 0. ICMPv6 error notifications may be rate-limited, so the same notification does not necessarily arrive every time.

## Relationship with MTU

MTU is the upper limit of one IP packet, including the 40-byte IPv6 header. The smallest link MTU on the path becomes the path MTU, and PMTUD (Path MTU Discovery) depends on Packet Too Big to find it. IPv6 assumes every link is at least 1280 bytes, so if the MTU in a notification is below 1280, shrinking further is not the solution.

## What happens when it does not arrive

Blocking Packet Too Big means small traffic passes but only large traffic fails. Even though ping works and name resolution succeeds, web pages stall mid-load, TLS connections hang, SSH freezes after login, and only large attachments fail to send. Failures look intermittent because of rate limiting on notifications, or because a NAT or stateful firewall drops errors related to existing connections as if they were new inbound traffic. This condition is called an MTU black hole.

## Firewall allowance

Decide the policy according to RFC 4890. Do not drop Packet Too Big (type 2) in either direction; rate limiting is acceptable. The basic stance is to keep new outbound traffic blocked while allowing responses and related errors. Blocking neighbor discovery (133–136) causes other outages, so review them at the same time.

## Verifying with ping

Find the largest size that passes with a don't-fragment ping. Windows: `ping -6 -f -l 1400 <peer>`, Linux: `ping -6 -M do -s 1400 <peer>`, macOS: `ping6 -D -s 1400 <peer>`. What you specify is the data size, so the actual packet is data + 40 (IPv6) + 8 (ICMPv6). The guideline is 1452 for MTU 1500, 1444 for PPPoE 1492, and 1372 for WireGuard 1420. Increase from 1200 and record the boundary where it stops passing, then compare with `tracepath -6 <peer>`. If even 1280 (data 1232) does not pass, suspect the link or address configuration before MTU.

To see the notification itself on a host or router, use `tcpdump -ni any 'icmp6 and ip6[40] == 2'` (on Windows, `icmp6.type == 2` with Npcap-equipped `tshark`) to check the source, destination and MTU value. Current MTU can be seen with `netsh interface ipv6 show subinterfaces` on Windows, `ip link show` on Linux, and `ifconfig` on macOS.

## How to revert

Record the MTU, MSS clamping and firewall rules before changes. To revert, restore the original values, restart, and check four points: small traffic, large traffic, name resolution and web display. When working remotely the connection may drop, so prepare a local entry point or a setting that reverts on restart before making changes. If it seems fixed but recurs, another device or tunnel MTU is the cause.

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

- Packet Too Big (type 2) is returned by a router that cannot forward, together with the MTU value, and this is how the IPv6 path MTU is determined
- Blocking it stops only large traffic while small traffic passes. NAT and stateful firewalls cause the same symptom
- Measure the boundary with don't-fragment pings, allow type 2 and ND, change one place at a time, record the original values and how to revert, and verify the four points

## References

- IETF "RFC 8200: Internet Protocol, Version 6 (IPv6) Specification": [Page](https://www.rfc-editor.org/rfc/rfc8200.txt) (checked: 2026-12-13)
- IETF "RFC 8201: Path MTU Discovery for IP version 6": [Page](https://www.rfc-editor.org/rfc/rfc8201.txt) (checked: 2026-12-13)
- IETF "RFC 4443: Internet Control Message Protocol (ICMPv6) for the Internet Protocol Version 6 (IPv6) Specification": [Page](https://www.rfc-editor.org/rfc/rfc4443.txt) (checked: 2026-12-13)
- IETF "RFC 4890: Recommendations for Filtering ICMPv6 Messages in Firewalls": [Page](https://www.rfc-editor.org/rfc/rfc4890.txt) (checked: 2026-12-13)
