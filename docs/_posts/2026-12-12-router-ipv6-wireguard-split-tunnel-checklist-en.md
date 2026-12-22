---
layout: post
title: "What to check before configuring a WireGuard split tunnel"
description: "Before configuring a WireGuard split tunnel that sends only your home LAN through the tunnel, this guide covers the purpose, designing AllowedIPs, DNS handling, how to verify, and how to revert."
category: network
translation_key: router-ipv6-wireguard-split-tunnel-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-wireguard-split-tunnel-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1124.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When you want to reach the home NAS or printer from outside but keep the internet on your normal connection, a split tunnel that sends only the destinations you need is the right fit. In WireGuard, you decide this routing with AllowedIPs. The IPv6 entrance is covered in [What to check before using WireGuard over IPv6](/sns-affiliate-loop/en/2026/12/12/router-ipv6-wireguard-checklist/), home-side address design in [What to check before designing your home network's IP addresses](/sns-affiliate-loop/en/2026/12/12/home-network-ip-planning-checklist/), and name resolution in [What to check before changing a router's IPv6 DNS settings](/sns-affiliate-loop/en/2026/12/12/router-ipv6-dns-checklist/).

AllowedIPs is the list of "which destinations go into the tunnel", and at the same time the condition for "which peer you may communicate with". If only the home LAN should go through, write the actual range such as `192.168.1.0/24`; if the internet too, add `0.0.0.0/0` and `::/0`. You can also split it so that only IPv6 goes through the tunnel and IPv4 is used directly. When ranges overlap across peers, the more specific range (longer prefix) wins.

With DNS, if you leave it out of the tunnel you cannot resolve home device names, and if you put it in, all name resolution goes to that server. Many clients cannot route DNS per domain, so one option is to list a public DNS as well, or to specify home names by IP address.

## What to check before setup

| Item | What to check |
| --- | --- |
| Purpose and range | List the devices you want to reach (NAS, printer, admin screens), and decide whether the internet should go through too |
| AllowedIPs | Write your home LAN range accurately, and for full tunneling decide whether to include `0.0.0.0/0` and `::/0` |
| Address overlap | Check that your home LAN does not overlap the Wi-Fi or tethering range at the place you connect from |
| DNS handling | Decide whether to set the home DNS address or keep public DNS, and confirm the address you set is included in AllowedIPs |
| Endpoint reachability | Check the IPv6 address and port of the listening side, the UDP allowance, and the return path (forwarding or NAT) |
| Reverting | Save the settings before changes, and prepare how to stop the tunnel, restore DNS, and get back in if you cannot revert remotely |

## Checking after setup

Once connected, if you have a command environment run `wg show` to see whether the latest handshake is updated and the transfer counters increase. Next, check the routes. On Linux use `ip route`, on Windows use `route print` to see whether the route to the home LAN points at the tunnel interface, and check the actual path with `tracert` (Windows) or `traceroute`.

Also check whether home devices are reachable by ping or their admin screen. For the internet, check on a site that shows your external IP; if it shows your home line's address, all traffic is going through the tunnel. For DNS, specifying the server explicitly, like `nslookup home-device-name 192.168.1.1`, helps isolate why a lookup fails. With IPv6, if you include `::/0` but there is no exit, you end up with no connectivity, so check IPv4 and IPv6 separately.

To revert, disable the tunnel and set DNS back to automatic. When working remotely, a change on the server side can lock you out, so make changes only after preparing a setting that returns on reboot or a local way in.

## Summary

- AllowedIPs serves both as destination routing and as permission to communicate. For only the home LAN write a concrete range; for full tunneling choose `0.0.0.0/0` and `::/0` deliberately
- With DNS, leaving it out means home names cannot resolve, and putting it in sends all name resolution there. Check whether it is inside AllowedIPs and whether things recover when you turn it off
- After setup, verify with `wg show`, routes, ping, and `nslookup`, and prepare the pre-change settings and a remote rollback path

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the proper introduction and implementation of telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
