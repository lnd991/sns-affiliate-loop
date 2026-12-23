---
layout: post
title: "Checklist for checking the IPv6 hop limit"
description: "This organizes the role of the IPv6 hop limit, how it differs from IPv4 TTL, how to read it in traceroute, symptoms caused by the value, how to decide whether to change it, and how to restore it."
category: network
translation_key: router-ipv6-hop-limit-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-hop-limit-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1052.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

When you use a VPN or remote connection while working from home, you may find that "the LAN works but the internet doesn't" or "only a specific server doesn't connect." One cause is the IPv6 hop limit. For path size, see [the checklist for checking IPv6 MTU/MSS](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mtu-checklist/); for the order of isolation, [the checklist before isolating home network trouble](/sns-affiliate-loop/en/2026/12/12/home-network-troubleshooting-checklist/); and to look at latency together, [the pre-checks for measuring and reading home network latency (ping values)](/sns-affiliate-loop/en/2026/12/12/home-network-latency-checklist/).

The hop limit is an 8-bit value in the IPv6 header. It decreases by one each time a packet passes a router, and the packet is discarded when it reaches 0. The router that discards it returns an ICMPv6 "Time Exceeded" (type 3) to the source, so packets don't keep circulating even if the path loops. The initial value set by a device is OS-specific: 64 is common on Linux and macOS, 128 on Windows. Routers can also tell devices the default via "Cur Hop Limit" in RA (router advertisement).

Its role is almost the same as IPv4's TTL (Time To Live). TTL was originally meant to represent seconds, but in practice it has worked as the maximum number of hops, so in IPv6 it was renamed the hop limit. What differs is the ICMP type used for notification (IPv4 uses Time Exceeded type 11, IPv6 type 3) and that IPv6 routers along the path don't fragment packets. It is a different value from MTU, so don't confuse the two.

traceroute (`tracert -6` on Windows, `traceroute -6` on Linux, `traceroute6` on macOS) is a tool that uses this mechanism. It sends packets with hop limits of 1, 2, 3… and draws the path one router at a time from the Time Exceeded each router returns. Each displayed line is a router on the path; the last line is the destination. `*` is a hop that doesn't respond, which can also appear when that router doesn't return ICMPv6 or is blocked along the way. Don't judge from `*` alone that the path is broken.

Symptoms caused by the value: if it is smaller than the number of hops on the path, you can reach close destinations but not distant ones. If the same router appears repeatedly, suspect a routing loop. If communication works fine but traceroute shows only `*`, ICMPv6 Time Exceeded may be blocked rather than the hop limit being at fault. Some protocols, such as neighbor discovery (NDP), validate with the assumption of hop limit 255, so an extremely small value can also affect address resolution on the LAN.

## Checks before you start

| Item to check | What to confirm |
| --- | --- |
| Current value | The device's initial value (64 on Linux/macOS, 128 on Windows, etc.) and the value the router advertises in RA |
| Scope of the symptom | Does only the internet fail while the LAN works, or only specific destinations? |
| Path length | Does the hop count in traceroute exceed the configured value? |
| Presence of loops | Does the same router address appear repeatedly? |
| ICMPv6 | Is Time Exceeded (type 3) blocked by a firewall? |
| Record before the change | Original value, where you changed it, how to roll back, whether a reboot or RA retransmission is needed |

## Checks after configuring

First record the current state. On Windows, `netsh interface ipv6 show global` shows some defaults, and you can infer the value at reception from the TTL shown in the response to `ping -6 <destination>`. On Linux, check with `sysctl net.ipv6.conf.all.hop_limit` (0 means use the OS default of 64) and the `hlim=` in `ping -6`; on macOS, with the output of `ping6` and `traceroute6`. Labels differ by environment, so read them by names such as Hop Limit, hlim and TTL.

Whether to change it is decided by the symptom and the path length. Internet paths usually stay within a few dozen hops, so 64 or 128 is almost never insufficient. Consider it only when there is evidence, such as traceroute showing a hop count clearly above the configured value, or extra hops piling up through VPNs or tunnels. Avoid changes like "set it to 255 just in case," which improve neither speed nor security. The value exists both in the device OS settings and in the router's RA advertisement, so change one place at a time.

To roll back, restore the recorded original value and, if needed, reboot devices or the router, or make RA retransmit. Devices may keep the advertised value for some time, so wait a little, then check three things: LAN communication, internet communication, and traceroute. If only `*` remains, check ICMPv6 handling rather than the hop limit.

## Summary

- The hop limit is an 8-bit value that decreases at each router; at 0 the packet is discarded and ICMPv6 Time Exceeded is returned. Its role is almost the same as IPv4 TTL
- traceroute draws the path by increasing the value. `*` means no response, and doesn't by itself mean the path is broken
- The initial value is rarely insufficient. Only change one place at a time when there is evidence, record the original value and rollback, and check LAN, internet and traceroute

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for promoting appropriate telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
