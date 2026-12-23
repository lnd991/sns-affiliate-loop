---
layout: post
title: "Checks before deciding WireGuard AllowedIPs"
description: "What AllowedIPs determines in WireGuard, its relationship with routes, full tunnel vs split, priority when ranges overlap, and recording settings and reverting, summarized as steps to check before you start writing."
category: network
translation_key: router-ipv6-wireguard-allowedips-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-wireguard-allowedips-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1148.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

When connecting to your home from outside or another site, AllowedIPs is the WireGuard setting that trips people up. It holds not just "the peer you want to reach" but "which traffic goes through the tunnel," so a mistake means either no connection, or unintended traffic entering the tunnel. [Split tunnel](/sns-affiliate-loop/en/2026/12/12/router-ipv6-wireguard-split-tunnel-checklist/) covers the approach, connecting from outside is covered in [the road warrior setup](/sns-affiliate-loop/en/2026/12/12/router-ipv6-wireguard-roadwarrior-checklist/), and the home-side addresses in [IP address planning](/sns-affiliate-loop/en/2026/12/12/home-network-ip-planning-checklist/).

AllowedIPs is a per-peer list of IP ranges with two roles. On send, it routes traffic whose destination falls in the range to that peer; on receive, it checks that the source of traffic from that peer is within the range. It acts as both routing table and admission gate. With `wg-quick`, the OS routes are generated from it too.

For a full tunnel write `0.0.0.0/0` and `::/0`; for only the home LAN, a range like `192.168.1.0/24`. If only IPv6 should pass, first check that IPv6 works on the line. If you specify a DNS server, include its address in AllowedIPs. Otherwise only name resolution goes outside, which becomes a cause of failures.

When ranges overlap across peers, the more specific range with the longer prefix wins. If `0.0.0.0/0` and `192.168.1.0/24` are written for different peers, the latter is chosen. Overlapping on purpose makes it unclear which path traffic takes, though, so design to avoid overlap first. On the server side, write the client's tunnel address as `/32` or `/128`; writing the same full range as the client breaks return traffic.

## Check items before starting

| Check item | What to confirm |
| --- | --- |
| Meaning of AllowedIPs | Does it combine routing and admission, and does it also become routes on the client side? |
| Full tunnel or split | Have you decided `0.0.0.0/0` and `::/0`, home LAN only, or IPv6 only? |
| Range overlap | Do home LAN, outside Wi-Fi and tethering ranges not overlap? Can you explain the priority if they do? |
| DNS ranges | Is the specified DNS address included in AllowedIPs? |
| Settings record | Have you kept the pre-change config file, `wg showconf` output, and admin screen export? |
| How to revert | Have you prepared the stop procedure, how to remove leftover routes, and a remote entry point? |

## Checking after configuration

Once connected, use `wg show` to see whether `allowed ips` is as intended, whether the handshake is refreshing, and whether transfer counters increase. Next check with `ip route` (Linux) or `route print` (Windows) that the written ranges point at the tunnel interface. `wg-quick strip` lets you reread the configuration before it is applied.

Verify per destination. For home devices, ping and the admin page; for IPv6, `ping -6` or `tracert -6`; for name resolution, specify the server explicitly as in `nslookup <device name> <DNS server>`. Check whether traffic goes through the tunnel on a site that shows your external IP.

To revert, `wg-quick down` removes the routes along with the tunnel. If you removed it manually with `ip link del`, routes may remain, so inspect with `ip route` and delete them. For router settings, check before changing whether a restart reverts them or you can restore from a backup.

## Summary

- AllowedIPs combines routing and admission, and becomes routes on the client side. Decide ranges from the purpose
- Full tunnel is `0.0.0.0/0` and `::/0`; split uses the actual LAN ranges. Also check that DNS falls inside
- Do not overlap ranges; be able to explain priority. Prepare a revert plan that includes routes

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the proper introduction and implementation of telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
