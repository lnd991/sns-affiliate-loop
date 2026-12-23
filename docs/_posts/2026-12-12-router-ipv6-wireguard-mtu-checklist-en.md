---
layout: post
title: "Checklist before changing the WireGuard MTU"
description: "Because encapsulation shrinks the usable packet in WireGuard, when only large traffic stops, check in order the outer line MTU, overhead, the tunnel default and the relationship with MSS clamping."
category: network
translation_key: router-ipv6-wireguard-mtu-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-wireguard-mtu-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1132.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

WireGuard is a UDP VPN that encrypts and wraps packets, so the usable size inside the tunnel shrinks. When the wrapped packet exceeds the path MTU, the handshake and small pings may work while only web page loading or file transfers stall. Also see the [WireGuard over IPv6 checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-wireguard-checklist/), the [IPv6 MTU and MSS checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mtu-checklist/), and the [WireGuard split tunnel checks](/sns-affiliate-loop/en/2026/12/12/router-ipv6-wireguard-split-tunnel-checklist/).

Overhead is the sum of the outer IP header, the 8 UDP bytes and the 32 WireGuard bytes. With an IPv6 outer header it is about 80 (40 + 8 + 32); with IPv4 about 60 (20 + 8 + 32). If the outer MTU is 1500, the inside is about 1420 for IPv6 and 1440 for IPv4. The wg-quick default of 1420 assumes an outer MTU of 1500, so it can be too large on PPPoE (1492) or mobile lines where the outer MTU is smaller. Set the upper limit as the outer MTU minus the overhead.

The symptoms are characteristic. If `wg show` shows a refreshing handshake and small pings pass, yet SSH freezes after login, only large files fail, or TLS connections stall, suspect MTU. MSS clamping rewrites the TCP MSS and only affects TCP. WireGuard is UDP, so it cannot rescue QUIC and similar. Get the MTU right first, and treat clamping as an aid.

## Check items before starting

| Check item | What to confirm |
| --- | --- |
| Outer line MTU | Whether the home line is below 1500, such as PPPoE (1492) or mobile |
| Overhead | Whether you subtracted 80 bytes for IPv6 outer or 60 for IPv4 |
| Tunnel MTU | Whether the default (e.g. 1420) fits the line, and whether you can see the current value |
| MSS | Whether it is consistent with the MTU minus 60 for IPv6 or 40 for IPv4 |
| Scope of symptoms | Whether small pings pass and only large traffic stops |
| Record and how to revert | Whether the original values, where they are set, whether a restart is needed, and the revert steps are ready |

## Checking after configuration

First record the current state. On Linux see the MTU with `ip link show wg0` and the handshake and transfer amounts with `wg show`. On Windows, `netsh interface ipv6 show subinterfaces` lists them.

Test large traffic with a don't-fragment ping. Linux: `ping -6 -M do -s 1300 <peer>`, Windows: `ping -6 -l 1300 -f <peer>`, macOS: `ping6 -D -s 1300 <peer>`. `-s` and `-l` are the data portion, so when comparing add the 8 ICMPv6 bytes and 40 IPv6 header bytes. If 1300 passes and 1400 does not, find the boundary and lower the MTU a little. `tracepath -6 <peer>` also shows the path's minimum MTU.

Change only one place at a time, and do not lower it too much. Too small reduces speed. On Linux the MSS can be checked with `ss -i`; after adding clamping, also test that UDP traffic passes.

To revert, restore the recorded original MTU, restart, and check both small and large traffic and handshake refresh. When working remotely you might lose the connection, so prepare a local entry point or a setting that reverts on restart before changing.

Related articles you can also check: [the checklist before configuring WireGuard PersistentKeepalive](/sns-affiliate-loop/en/2026/12/12/router-ipv6-wireguard-keepalive-checklist/), and [the checklist for checking DNS leaks when connected via WireGuard](/sns-affiliate-loop/en/2026/12/12/router-ipv6-wireguard-dns-leak-checklist/).

## Summary

- The tunnel limit is the outer line MTU minus 80 bytes for IPv6 or 60 for IPv4. The default 1420 assumes an outer MTU of 1500
- If small pings pass and only large traffic stops, suspect MTU and find the boundary with don't-fragment pings and `tracepath`
- MSS clamping only affects TCP. Change one place at a time, record the original values and how to revert, and after reverting verify both kinds of traffic

## References

- WireGuard "WireGuard - Fast, Modern, Secure VPN Tunnel": [Page](https://www.wireguard.com/) (checked: 2026-12-12)
