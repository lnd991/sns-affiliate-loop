---
layout: post
title: "Checklist before configuring stateless DHCPv6"
description: "This organizes the difference between stateless and stateful DHCPv6, how the work is shared with the RA M/O flags, when to hand out only DNS, and post-configuration checks and rollback."
category: network
translation_key: router-ipv6-dhcpv6-stateless-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-dhcpv6-stateless-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1289.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When you want to keep IPv6 addresses on autoconfiguration and hand out only DNS and search domains, stateless DHCPv6 is a candidate. Addresses come from SLAAC and the rest from DHCPv6, but if the RA M/O flags and the server-side settings don't mesh, some devices accept the information and others don't. Overall DHCPv6 items are covered in [the checklist before configuring DHCPv6 on your router](/sns-affiliate-loop/en/2026/12/12/router-ipv6-dhcpv6-checklist/); for handing out DNS via RA see [the checklist before handing out DNS with IPv6 RA](/sns-affiliate-loop/en/2026/12/12/router-ipv6-ra-dns-checklist/), and for address autoconfiguration [the checklist to confirm before enabling SLAAC](/sns-affiliate-loop/en/2026/12/12/router-ipv6-slaac-checklist/).

## The difference between stateless and stateful

| Item | Stateful | Stateless |
| --- | --- | --- |
| Address | Handed out by the server (IA_NA) | Composed by the device with SLAAC |
| Information handed out | Address, DNS, domain name, etc. | DNS, domain name, etc. |
| RA flags | M=1 (O=1 is common too) | M=0, O=1 |
| Main exchanges | Solicit/Advertise/Request/Reply | Information-request/Reply |
| Server state | Manages leases and expiry | No lease management needed |

Stateful means the server assigns addresses and manages their lifetimes. Stateless hands out no addresses and only returns settings in answer to device queries. The names are similar, but where devices get their addresses from is fundamentally different.

## The M/O flags and RA's roles

The M flag (Managed) signals in the RA the intent to "get addresses via DHCPv6", and the O flag (Other) the intent to "get other information such as DNS via DHCPv6". For stateless use, the basic combination is M=0, O=1, and A=1 for the prefix used by SLAAC.

If M=1 stays set while the DHCPv6 server can't hand out addresses, devices may wait for an address that never comes. Conversely, with O=0, devices that follow the flags won't ask for DNS. The flags only express intent, though: some OSes ignore them, and some devices (such as Android) rely on RA's RDNSS instead of DHCPv6.

## When to hand out only DNS

- You want to deliver information that RA's RDNSS alone can't, such as search domains (DNSSL)
- You want DNS to reach devices that ignore RDNSS
- You want to switch only the DNS values without changing address configuration

If all you need is DNS server information, RA's RDNSS is supported by more devices, including Android. It is easier to think of stateless DHCPv6 as a supplement that "hands out information other than RDNSS to devices that support DHCPv6." If RDNSS and DHCPv6 hand out different DNS servers at the same time, there is no guarantee which one devices pick. Use the same values or settle on one.

## Checks before you start

| Item to check | What to confirm |
| --- | --- |
| Current mode | Stateful, stateless or disabled. Is it handing out addresses? |
| M/O/A flags | Current values. Are they M=0, O=1, A=1? |
| DNS and domains to hand out | Do they duplicate RDNSS/DNSSL? Are they confused with WAN-side values? |
| Target devices | Can PCs, phones, printers, TVs and IoT devices handle DHCPv6 and RDNSS? |
| Where to configure | LAN-side DHCPv6 server and RA. Are they separate from WAN-side DHCPv6 (prefix acquisition)? |
| Rollback | Original values, how to revert the O flag, and device reconnection and reboot |

## Checks after configuring

1. Recheck in the admin screen that stateless DHCPv6 is enabled, the DNS being handed out, and O=1 with M=0.
2. Check that device addresses are made from the SLAAC prefix (on Windows `ipconfig /all`, on Linux `ip -6 addr`).
3. Check which DNS is actually used (on Windows `netsh interface ipv6 show dnsservers`, on macOS `scutil --dns`, on Linux `resolvectl status`).
4. On Linux, `rdisc6` shows the RA contents; check the M/O flags and whether RDNSS is present.
5. Capture packets and check that Reply comes back to Information-request (`tcpdump -ni any 'udp port 546 or 547'`).
6. Try name resolution on the devices you normally use, such as a PC, smartphone and printer, and isolate whether only IPv6 fails or IPv4 fails too.

## How to roll back

Before changing anything, record the original values of the DHCPv6 mode, the DNS being handed out, and the RA M/O/A flags. Change one thing at a time, and if a problem appears, revert that one. Set the O flag back to 0 or disable stateless DHCPv6, and restore the RDNSS settings if needed. Reconnect devices over Wi-Fi or wired, on Windows try `ipconfig /release6` and `/renew6`, reboot in the order of the ONT, router and devices, and check both IPv4 and IPv6 connectivity.

## Summary

- Stateless DHCPv6 hands out no addresses; it supplements SLAAC and delivers DNS and the like
- The M/O flags are on the RA side; the DNS values are on the DHCPv6 server side. Check the M=0, O=1, A=1 combination
- Some devices, like Android, don't use DHCPv6, so mind running it alongside RDNSS and avoid duplicate values
- Record the values before the change and the rollback procedure, and verify both with Information-request/Reply and on the device display

## References

- IETF "RFC 8415: Dynamic Host Configuration Protocol for IPv6 (DHCPv6)": [Page](https://datatracker.ietf.org/doc/html/rfc8415) (checked: 2026-12-13)
- IETF "RFC 4861: Neighbor Discovery for IP version 6 (IPv6)": [Page](https://datatracker.ietf.org/doc/html/rfc4861) (checked: 2026-12-13)
- IETF "RFC 8106: IPv6 Router Advertisement Options for DNS Configuration": [Page](https://datatracker.ietf.org/doc/html/rfc8106) (checked: 2026-12-13)
- IETF "RFC 4862: IPv6 Stateless Address Autoconfiguration": [Page](https://datatracker.ietf.org/doc/html/rfc4862) (checked: 2026-12-13)
