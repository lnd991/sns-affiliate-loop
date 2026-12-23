---
layout: post
title: "Checks before accessing the whole home LAN via WireGuard"
description: "Before making the whole home LAN reachable via WireGuard: steps to check in order the LAN prefix, server-side AllowedIPs, IP forwarding, firewall, routes and how to revert."
category: network
translation_key: router-ipv6-wireguard-lan-access-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-wireguard-lan-access-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1164.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

When you want to use your home NAS, printer and the router's admin page all at once from outside, you allow access to the whole LAN. The cause of traffic not passing is not always on the client side: it arrives only when the server-side peer configuration, IP forwarding and firewall forwarding allowances are all in place. Destination routing is covered by [WireGuard split tunnel checks](/sns-affiliate-loop/en/2026/12/12/router-ipv6-wireguard-split-tunnel-checklist/), the concept of AllowedIPs by [WireGuard AllowedIPs checks](/sns-affiliate-loop/en/2026/12/12/router-ipv6-wireguard-allowedips-checklist/), and home-side address design by [home network IP planning](/sns-affiliate-loop/en/2026/12/12/home-network-ip-planning-checklist/).

Reaching the whole LAN needs both directions of routes. The client must "send LAN-bound traffic into the tunnel," the server must "forward traffic from the tunnel to the LAN," and LAN devices need "a route to send replies back to the server." Only then does it round-trip. If anything is missing you get symptoms like ping arriving but the admin page not opening, or only one direction working.

In IPv6, enabling forwarding can stop router advertisement (RA) reception, so in a setup receiving the prefix from upstream, also check how `accept_ra` is handled.

## Check items before starting

| Check item | What to confirm |
| --- | --- |
| LAN prefix | Confirm the actual range in the admin screen or `ip addr` (e.g. `192.168.1.0/24`; for IPv6 the ULA or GUA prefix), and that it does not overlap the outside Wi-Fi or tethering range |
| Server-side AllowedIPs | In the server's peer configuration, the client entry is basically the client's tunnel address (`/32` or `/128`). Writing the LAN range there can break return traffic |
| Client-side AllowedIPs | Write exactly the LAN range you want to pass; for a full tunnel, decide whether to include `0.0.0.0/0` and `::/0` |
| IP forwarding | Whether `net.ipv4.ip_forward` and `net.ipv6.conf.all.forwarding` are enabled. On router devices check the corresponding admin items |
| Firewall | Allow the WireGuard UDP port on WAN, and allow forwarding from the wg interface to the LAN. Decide whether NAT (Masquerade) is needed |
| Routes and how to revert | Whether the server's routing table has a route to the LAN, whether pre-change settings are saved, and whether you have an entry point if remote access is lost |

## Checking after configuration

Once connected, first use `wg show` to see whether the latest handshake refreshes and transfer amounts increase. Next check routes: with `ip route` on Linux or `route print` on Windows, confirm that the route to the LAN points at the tunnel interface.

Test reachability in both directions. Ping from the client to a LAN device, and ping from the LAN device to the client's tunnel address. Check IPv6 separately with `ping6` (or `ping -6`). When only one direction works, suspect the server's forwarding settings, the firewall's return allowance, or whether NAT is needed. If the admin page does not open while ping works, check the port number and destination address.

To revert, disable the tunnel and then restore the saved settings. When working remotely, changes on the server can lock you out, so schedule an automatic revert after a set time or prepare a local entry point before changing.

Related articles you can also check: [the checks before setting up a WireGuard server at home](/sns-affiliate-loop/en/2026/12/12/router-ipv6-wireguard-server-checklist/).

## Summary

- Whole-LAN access works only when the client's AllowedIPs, server-side peer config, IP forwarding and firewall forwarding allowance are all in place
- Put the client's tunnel address on the server side and the LAN range on the client side. In IPv6 also check RA and forwarding interference
- After configuration, verify with `wg show`, the routing table and pings in both directions, and prepare pre-change settings and a remote fallback

## References

- WireGuard "WireGuard - Fast, Modern, Secure VPN Tunnel": [Page](https://www.wireguard.com/) (checked: 2026-12-12)
- Linux Kernel Documentation "IP Sysctl": [Page](https://www.kernel.org/doc/html/latest/networking/ip-sysctl.html) (checked: 2026-12-12)
