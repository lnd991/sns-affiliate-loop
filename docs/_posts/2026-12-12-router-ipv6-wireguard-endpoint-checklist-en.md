---
layout: post
title: "Checks before changing the WireGuard Endpoint"
description: "Notation rules for writing the WireGuard endpoint in IPv6, port numbers, combining with DDNS, handling dynamic addresses, and steps for connectivity checks and rollback."
category: network
translation_key: router-ipv6-wireguard-endpoint-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-wireguard-endpoint-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1151.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

The Endpoint determines what WireGuard connects to. In IPv6 the address contains colons, so when adding a port, enclose it in brackets as in `[2001:db8::1]:51820`. Basic check items are in [the WireGuard over IPv6 checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-wireguard-checklist/), allowances on the listening side in [the IPv6 firewall checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-firewall-checklist/), and connection relationships in [the home network diagram checks](/sns-affiliate-loop/en/2026/12/12/home-network-diagram-checklist/).

## Check items before starting

| Check item | What to confirm |
| --- | --- |
| IPv6 address notation | Is `::` used only once? Is it bracketed when a port is added? |
| Port number | Is the UDP number the same on both sides? Does it not collide with another service? |
| Combination with DDNS | Does the hostname return the current address in an AAAA record? What are the TTL and update interval? |
| Handling dynamic addresses | How the name is updated and how you notice when the address changes on restart |
| How to check connectivity | Which commands you use to see the handshake, ping and listening state |
| How to revert | Whether the pre-change config, old Endpoint and firewall allowances were noted |

`::` can abbreviate one run of zeros, once. Link-local addresses starting with `fe80::` do not cross routers, so they are unsuitable as an Endpoint. The port is UDP, and the listening side opens the same number. `51820` is just an example, not a fixed number; in IPv6 the basic approach is to allow that UDP in the firewall rather than doing port forwarding.

When specifying by hostname, check that the AAAA record points to the current address. Names with only an A record, or with multiple addresses, can lead to unintended endpoints. Decide who updates DDNS, and prepare a procedure to reconnect after updates.

## Checking after configuration

After changing, check the Endpoint and latest handshake with `wg show`. If they stay empty, suspect a wrong address or port, a missing allowance, or a mismatched public key. On Linux you can check UDP listening with `ss -ulpn`, on Windows with `netstat -ano`.

Next send `ping -6` (Windows) or `ping6` (macOS, Linux) to the address inside the tunnel. Global addresses fail if ICMP is blocked. When specifying by name, check the resolution with `nslookup -type=AAAA <hostname>` or `dig AAAA <hostname> +short`.

Restart the router and try whether it still connects after the address changes; if not, compare the DDNS update status with `wg show` and reload the configuration.

To revert, disconnect, restore the noted settings, and delete the firewall allowances you added. Also restore or delete the DDNS registration, and keep the old Endpoint value in your notes until you have verified the connection.

## Summary

- Write the Endpoint as `[IPv6 address]:port`, minding `::` and link-local addresses
- Use UDP on the same port on both sides; in IPv6 treat it as a firewall allowance
- For hostnames, check the AAAA record and who updates DDNS, and prepare reload and rollback after changes

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the proper introduction and implementation of telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
