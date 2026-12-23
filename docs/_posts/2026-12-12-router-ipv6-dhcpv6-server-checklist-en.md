---
layout: post
title: "Checklist before changing DHCPv6 server settings"
description: "Before changing DHCPv6 server settings, this checks in order the relationship between the pool and the RA prefix, consistency with the M/O flags, lease time, per-DUID reservations, duplicate DNS distribution, and how to roll back."
category: network
translation_key: router-ipv6-dhcpv6-server-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-dhcpv6-server-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1314.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

DHCPv6 server settings are split across screens for the pool, RA flags, lease time, reservations and DNS distribution, so a change you intend in one place can end up contradicting another setting. The overall role of DHCPv6 is organized in [the checklist before configuring DHCPv6 on your router](/sns-affiliate-loop/en/2026/12/12/router-ipv6-dhcpv6-checklist/), fixed assignments in [the checks before configuring a DHCP reservation](/sns-affiliate-loop/en/2026/12/12/router-dhcp-reservation-checklist/), and DNS distribution via RA in [the checklist before handing out DNS with IPv6 RA](/sns-affiliate-loop/en/2026/12/12/router-ipv6-ra-dns-checklist/).

## Checks before you start

| Item to check | What to confirm |
| --- | --- |
| Prefix and pool | Is the LAN-side /64 advertised by RA on the same network as the DHCPv6 pool? |
| M/O flags in RA | Do the current values match the DHCPv6 mode (stateful/stateless/disabled)? |
| Lease time | Preferred/valid lifetime, T1/T2, and how they relate to the RA prefix lifetime |
| Reservations | Are they registered by DUID and IAID, and do they sit outside the dynamic pool? |
| DNS distribution | Are DHCPv6 and RA's RDNSS/DNSSL not handing out different values? |
| Rollback | Have you recorded the previous values, provider-recommended values, and how to disable IPv6? |

## Match the pool to the RA prefix

The addresses DHCPv6 hands out should, as a rule, be part of the same /64 as the LAN interface (the prefix advertised by RA). With a different /64, devices judge that they are not on the same link as the router and can't communicate unless there is a route. Even when you receive a /56 or /60 from your ISP via prefix delegation, assign one of those /64s to the LAN and fit the pool inside it. If the ISP changes the prefix, the old pool becomes invalid, so compare it against the value you receive.

Keep the router's own address and addresses reserved for reservations outside the pool. Within the same /64, SLAAC and DHCPv6 coexist and can't be fully separated, but collisions show up in duplicate address detection (DAD) logs.

## Match the M/O flags with the mode

The M flag signals in the RA the intent to get addresses via DHCPv6, and the O flag the intent to get other information such as DNS. If M=1 but the server can't hand out IA_NA, or O=1 but there is no DNS setting, devices may keep waiting or only name resolution fails. The A flag is for SLAAC, and since some devices, like Android, use only SLAAC, check device by device.

WAN-side DHCPv6 (prefix acquisition, IA_PD) and the LAN-side server are separate functions, so when touching the LAN side, record values screen by screen so you don't change WAN-side ones.

## Compare lease time with the RA valid lifetime

IA_NA has a preferred lifetime, a valid lifetime, T1 (when renewal starts) and T2 (when another server is sought). If the DHCPv6 valid lifetime is longer than the RA prefix valid lifetime, old addresses remain after the prefix changes. Longer is more stable but changes take longer to propagate; shorter means more renewal traffic. Leases already handed out keep their old expiry until the device renews.

## Think of reservations per DUID

IPv6 reservations generally identify a device by DUID (and IAID), not by MAC address. A DUID often contains the MAC address, but it changes when an OS is reinstalled or a virtual machine is cloned. Privacy temporary addresses are generated separately from reservations, so reservations are limited to stable addresses and taken from outside the dynamic pool.

## Keep DNS in one place

DHCPv6 can hand out DNS servers (option 23) and search domains (option 24). If RA's RDNSS/DNSSL hands out different values at the same time, there is no guarantee which one devices use. If you hand out both, use the same values or settle on one.

## How to roll back

Before changing anything, record the current values of the mode, pool, M/O/A flags, lease time, reservations and DNS screen by screen, and note the provider-recommended values and defaults too. Change one thing at a time, and if a problem appears, revert that one. Don't leave M=1 while stopping the server.

Reconnect devices over Wi-Fi or wired, and on Windows try `ipconfig /release6` and `/renew6`. Rebooting in the order of the ONT, router and devices makes it easier to isolate the cause.

## Checks after configuring

1. Recheck the DHCPv6 operating state, pool, M/O flags and lease list in the admin screen.
2. On Windows use `ipconfig /all` and `netsh interface ipv6 show dnsservers`, on macOS `scutil --dns`, on Linux `ip -6 addr` and `resolvectl status` to look at addresses and DNS. On Linux, `rdisc6` also lets you compare the RA flags and RDNSS.
3. Try a PC, smartphone, printer and IoT device, and isolate whether the address can't be obtained, only DNS fails, or IPv4 still works. If there is a problem, roll back and check connectivity after rebooting.

## Summary

- Fit the pool inside the /64 advertised by RA, and keep it in step with ISP prefix changes.
- The M/O flags are on the RA side; the mode and what is handed out are on the server side. Compare lease time with the RA valid lifetime.
- Keep reservations per DUID, outside the dynamic pool, and align DNS values between DHCPv6 and RDNSS/DNSSL. Record the values before the change and the rollback procedure.

## References

- IETF "RFC 8415: Dynamic Host Configuration Protocol for IPv6 (DHCPv6)": [Page](https://datatracker.ietf.org/doc/html/rfc8415) (checked: 2026-12-13)
- IETF "RFC 4861: Neighbor Discovery for IP version 6 (IPv6)": [Page](https://datatracker.ietf.org/doc/html/rfc4861) (checked: 2026-12-13)
- IETF "RFC 4862: IPv6 Stateless Address Autoconfiguration": [Page](https://datatracker.ietf.org/doc/html/rfc4862) (checked: 2026-12-13)
- IETF "RFC 8106: IPv6 Router Advertisement Options for DNS Configuration": [Page](https://datatracker.ietf.org/doc/html/rfc8106) (checked: 2026-12-13)
- IETF "RFC 8981: Temporary Address Extensions for Stateless Address Autoconfiguration in IPv6": [Page](https://datatracker.ietf.org/doc/html/rfc8981) (checked: 2026-12-13)
- IETF "RFC 3633: IPv6 Prefix Options for Dynamic Host Configuration Protocol (DHCP) version 6": [Page](https://datatracker.ietf.org/doc/html/rfc3633) (checked: 2026-12-13)
