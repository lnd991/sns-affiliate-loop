---
layout: post
title: "Checklist before configuring DHCPv6 on your router"
description: "A checklist for the role of DHCPv6, the difference between stateful and stateless, how it relates to the M/O flags in router advertisements, where to configure it, the devices it affects, and how to roll back."
category: network
translation_key: router-ipv6-dhcpv6-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-dhcpv6-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1041.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

When you hand out IPv6 addresses and DNS to devices, DHCPv6 is what works alongside router advertisements (RA). If you change settings without deciding which one hands out what, results will differ by device: some can't get an address, while on others only DNS fails to arrive. To sort out what to change, it also helps to read about [IPv6 router advertisement (RA) checks](/sns-affiliate-loop/en/2026/12/12/router-ipv6-radvd-checklist/), [IPv6 DNS configuration checks](/sns-affiliate-loop/en/2026/12/12/router-ipv6-dns-checklist/), and [home network IP address planning checks](/sns-affiliate-loop/en/2026/12/12/home-network-ip-planning-checklist/).

## Checks before you start

| Item to check | What to confirm |
| --- | --- |
| Role of DHCPv6 | The mechanism that hands out addresses, DNS, domain names and so on to devices. How it shares work with what RA hands out |
| Stateful or stateless | The current mode. Whether it also hands out addresses (stateful) or only DNS and other non-address information (stateless) |
| M/O flags in RA | The current values. Whether M=1 is meant to get addresses via DHCPv6 and O=1 to get other information |
| Address pool and lease time | The range handed out, whether there are duplicates or exhaustion, and the preferred/valid lifetime settings |
| Affected devices | How PCs, phones and IoT devices treat the M/O flags and SLAAC |
| Where to configure and how to roll back | LAN-side DHCPv6 and RA settings, the previous values, and how to disable IPv6 |

DHCPv6 is a mechanism that hands out IPv6 addresses, DNS servers, domain names and so on to devices. RA can also hand out prefixes, gateways and DNS, so unless you decide which one is responsible for what, you can end up handing things out twice or delivering only one of them. DHCPv6 differs from RA-only autoconfiguration (SLAAC) in that the server keeps the assignment state (leased addresses and their lifetimes).

With stateful DHCPv6, the server hands out the address itself and devices use it. An advertisement with the M flag (Managed) set to 1 signals the intent to get addresses this way. With stateless DHCPv6, devices compose their addresses themselves with SLAAC and receive only non-address information such as DNS; this is what the O flag (Other) indicates. When M=1 it is common to set O=1 as well, but whether a device actually follows this depends on its OS.

The M and O flags live in the RA, so they are RA settings rather than DHCPv6 server settings. Even with M=1, devices can't get an address if the DHCPv6 server isn't running, the pool is empty, or the server isn't configured to hand out addresses. The A flag is for auto-generating addresses with SLAAC, a separate mechanism from DHCPv6's IA_NA. Check both the flags and the server.

Affected devices include PCs, smartphones, tablets, game consoles, smart home appliances, printers, VPNs and virtual machines. How the M/O flags are treated differs by OS and generation, and some devices, such as Android, configure addresses only with SLAAC. List Wi-Fi and wired, work and personal, and server-like devices separately, and record how each obtains its address and DNS.

On most models, the settings live under LAN-side "IPv6 settings", "DHCPv6 server", "RA" and similar screens. The DHCPv6 mode (stateful/stateless/disabled), the pool range, DNS, lease time and the RA M/O flags may be on separate screens. Don't confuse this with WAN-side DHCPv6 (obtaining a delegated prefix); record the item names and current values screen by screen.

How to roll back is decided before the change. Record the original values, provider-recommended values, defaults, and how to temporarily disable IPv6, and change only one thing at a time. Even after rolling back, devices keep the old information for the remaining valid lifetime, so reconnect Wi-Fi or reboot, and on Windows also try `ipconfig /release6` and `/renew6`. Rebooting in the order of the ONT, router and devices makes it easier to isolate the cause.

## Checks after configuring

1. Recheck the DHCPv6 operating state, pool range and M/O flags in the admin screen.
2. On Windows use `ipconfig /all`; on macOS use `ifconfig` (addresses), `netstat -rn` (gateway) and `scutil --dns` (DNS); on Linux use `ip -6 addr`, `ip -6 route` and `resolvectl status` to look at addresses, gateway and DNS.
3. Try connecting over Wi-Fi and wired, on a PC and a phone, and with IoT devices.
4. For a device that can't connect, isolate whether it is IPv6 only or IPv4 fails too, and whether it can't get an address or only DNS fails.
5. If there is a problem, roll back and check connectivity after rebooting.

Related articles you can check as well: [the checklist before configuring stateless DHCPv6](/sns-affiliate-loop/en/2026/12/12/router-ipv6-dhcpv6-stateless-checklist/), [the checklist before configuring a DHCPv6 relay](/sns-affiliate-loop/en/2026/12/12/router-ipv6-relay-checklist/), and [the checklist before configuring static routes on the router](/sns-affiliate-loop/en/2026/12/12/router-static-route-checklist/).

## Summary

- DHCPv6 is the mechanism that hands out addresses and DNS. Decide how it shares work with RA, and clarify whether you use stateful (M flag) or stateless (O flag).
- The M/O flags are on the RA side; the pool range and lease time are on the DHCPv6 server side. Check both the flags and the server.
- Record the values before the change and the rollback procedure, and check devices separately over Wi-Fi and wired.

## References

- IETF "RFC 8415: Dynamic Host Configuration Protocol for IPv6 (DHCPv6)": [Page](https://datatracker.ietf.org/doc/html/rfc8415) (checked: 2026-12-12)
- IETF "RFC 4862: IPv6 Stateless Address Autoconfiguration": [Page](https://datatracker.ietf.org/doc/html/rfc4862) (checked: 2026-12-12)
