---
layout: post
title: "Checklist for verifying path MTU discovery over WireGuard"
description: "When only large traffic stops through a WireGuard tunnel: where PMTUD and ICMPv6 Packet Too Big are being cut off, measuring the boundary with don't-fragment ping, the difference from MSS clamping, and how to revert."
category: network
translation_key: router-ipv6-wireguard-mtu-discovery-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-wireguard-mtu-discovery-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1185.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

WireGuard encrypts the inner packet and sends it wrapped in an outer IP packet. When the wrapped packet exceeds the path MTU, communication stops there. In IPv6, routers along the path do not fragment, so PMTUD (Path MTU Discovery) and ICMPv6 "Packet Too Big," which announce the path's minimum MTU, play important roles. The tunnel MTU value itself is covered in the [WireGuard MTU checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-wireguard-mtu-checklist/), IPv6 MTU and MSS as a whole in the [IPv6 MTU and MSS checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mtu-checklist/), and troubleshooting in the [home network troubleshooting checklist](/sns-affiliate-loop/en/2026/12/12/home-network-troubleshooting-checklist/).

With PMTUD, the sender starts with large packets, and a router that cannot forward returns ICMPv6 Packet Too Big (type 2). The notification contains the MTU that can pass, and the sender reduces its size accordingly. In a tunnel, a notification generated on the outer path must reach the WireGuard endpoint, and the endpoint must relay it to the inner sender. If ICMPv6 is blocked outside, or the notification from the endpoint to the inside does not arrive, only large packets vanish and retransmissions repeat.

MTU-caused symptoms are characteristic. `wg show` shows a refreshing handshake, small pings pass and DNS resolves, yet web pages stall mid-load, TLS connections hang, SSH freezes after login, and only large files fail. It can also be that MSS clamping makes TCP work while only UDP-based QUIC (HTTP/3) is broken. Do not overlook that apps stall even when ping works.

## Check items

| Check item | What to confirm |
| --- | --- |
| Outer path MTU | Whether the line is below 1500, such as PPPoE (1492) or mobile |
| Overhead and inner MTU | Whether the inner limit is the outer value minus 80 bytes (40 + 8 + 32) for IPv6 |
| ICMPv6 passage | Whether Packet Too Big (type 2) is blocked on either the outer or inner side |
| Ping boundary | Whether you can measure the largest passing size with don't-fragment ping |
| Scope of MSS clamping | Whether you understand it only affects TCP, and test UDP traffic too |
| Record and how to revert | Whether the original MTU, where it is set, whether a restart is needed, and the revert steps are noted |

## Checking after configuration

First record the current state. On Linux see the MTU with `ip link show wg0` and the handshake and transfer amounts with `wg show`. On Windows, `netsh interface ipv6 show subinterfaces` lists the MTU per interface.

Find the size boundary with don't-fragment pings. Linux: `ping -6 -M do -s 1300 <peer>`, Windows: `ping -6 -l 1300 -f <peer>`, macOS: `ping6 -D -s 1300 <peer>`. `-s` and `-l` are the data portion, so the actual packet is the data size plus the 40 IPv6 header bytes and 8 ICMPv6 bytes. Start at 1200, increase by 100, and record the boundary where it stops passing. If 1300 passes and 1400 does not, the inner MTU is between them. `tracepath -6 <peer>` also shows the path's minimum MTU.

MSS clamping rewrites the MSS in the TCP SYN and only affects TCP. Since WireGuard is UDP, clamping does not rescue QUIC or ICMPv6 notifications. Get the MTU and ICMPv6 passage right first, and use clamping as an aid. Even if clamping makes the symptoms disappear, the MTU problem may only be hidden.

To revert, restore the noted original value, restart, and check both small and large traffic and handshake refresh. On Linux restore with something like `ip link set wg0 mtu 1420`, and if you added an MTU line to the wg-quick config file, fix that line too. When working remotely you might lose the connection, so prepare a local entry point or a setting that reverts on restart before changing.

Related articles you can also check: [the checklist for checking DNS leaks when connected via WireGuard](/sns-affiliate-loop/en/2026/12/12/router-ipv6-wireguard-dns-leak-checklist/), and [how to check the WireGuard handshake](/sns-affiliate-loop/en/2026/12/12/router-ipv6-wireguard-handshake-checklist/).

## Summary

- Since IPv6 routers do not fragment, check whether Packet Too Big (type 2) reaches the endpoint from outside, and the inner sender from the endpoint
- Measure the largest passing size with don't-fragment ping, add 40 + 8 bytes to the data size, and compare with the MTU
- MSS clamping only affects TCP. Change one place at a time, record the original values and how to revert, and after reverting verify both kinds of traffic

## References

- IETF "RFC 8200: Internet Protocol, Version 6 (IPv6) Specification": [Page](https://www.rfc-editor.org/rfc/rfc8200.txt) (checked: 2026-12-12)
- IETF "RFC 8899: Packetization Layer Path MTU Discovery for Datagram Transports": [Page](https://www.rfc-editor.org/rfc/rfc8899.txt) (checked: 2026-12-12)
- WireGuard "WireGuard - Fast, Modern, Secure VPN Tunnel": [Page](https://www.wireguard.com/) (checked: 2026-12-12)
