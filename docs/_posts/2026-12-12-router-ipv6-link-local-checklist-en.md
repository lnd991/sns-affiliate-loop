---
layout: post
title: "Checklist for checking IPv6 link-local addresses"
description: "This organizes what fe80::/10 link-local addresses mean, why a zone ID is needed, their role in RA and NDP, when they tend to change, and how to check with ping plus precautions."
category: network
translation_key: router-ipv6-link-local-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-link-local-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1364.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

IPv6 has "link-local addresses" that work only within the same line, without going out to the internet. Rows starting with `fe80::` fill the router admin screen and device address lists, which can be confusing when checking or configuring. Overall IPv6 settings are organized in [the checklist before changing IPv6 settings on your router](/sns-affiliate-loop/en/2026/12/12/router-ipv6-settings-checklist/), address autogeneration in [the checklist to confirm before enabling SLAAC](/sns-affiliate-loop/en/2026/12/12/router-ipv6-slaac-checklist/), and reading the neighbor cache in [the checklist for checking the IPv6 NDP cache](/sns-affiliate-loop/en/2026/12/12/router-ipv6-ndp-cache-checklist/).

## Items to check

| Item to check | What to confirm |
| --- | --- |
| Checking the address | Have you recorded your link-local address and zone ID with `ipconfig` (Windows) or `ip -6 addr` (macOS/Linux)? |
| Zone ID | Does the interface number or name match the address you copied? |
| RA and NDP | Do you understand how link-local is used in router advertisements and neighbor discovery? |
| ping target | Are you specifying addresses separately for each target: yourself, the router, all nodes? |
| When it changes | Has the address changed after a reboot or interface change? |

## What is fe80::/10

Link-local unicast addresses are `fe80::/10`, that is, addresses whose first 10 bits are `11111110 10`. The rest consists of 54 zero bits and a 64-bit interface identifier; in practice a per-device identifier follows `fe80::`. They are valid only within the same link (the LAN or Wi-Fi segment), and routers don't forward them to another link.

Even one device has a separate link-local address per interface: wired, Wi-Fi, VPN and so on. Even without a global address, one is normally assigned whenever IPv6 is enabled.

## Why a zone ID is needed

For an address like `fe80::1`, the peer you reach depends on which interface you send from. So you append a "zone ID (scope ID)" after `%`, as in `fe80::1%12`. Windows often uses an interface number like `%12`; macOS and Linux often use a name like `%en0` or `%eth0`.

The zone ID helps notation within the device; it is not carried in the packet to the peer. When specifying it in a URL in a browser, escape it as `%25` (for example `http://[fe80::1%2512]/`). A common stumble is that an address copied from the router screen lacks a zone ID, so ping or access fails.

## Their role in RA and NDP

The source of a router advertisement (RA) is a link-local address, and devices remember it as the default gateway. Router solicitation/advertisement (RS/RA), neighbor solicitation/advertisement (NS/NA) for address resolution, and duplicate address detection also use ICMPv6 within the link-local scope.

## When they change

A link-local address is basically stable as long as the same interface exists, but it changes in cases like these.

- Replacing a network adapter, updating drivers, or recreating an interface
- Wi-Fi MAC address randomization or changes to OS privacy-related settings
- Adding or removing VPNs or virtual adapters
- Reinstalling the OS or changing how the interface identifier is generated

Retention differs by OS and settings, so check the value with a command each time.

## Checking with ping

1. Check the address and zone ID on the device. On Windows `ipconfig`; on macOS/Linux `ip -6 addr` or `ifconfig`.
2. Find the zone ID number or name. On Windows `netsh interface ipv6 show interfaces`; on macOS/Linux `ip link` and so on.
3. Ping your own address. Use the link-local address you recorded in step 1: on Windows `ping -6 fe80::abcd:1234%12`; on macOS/Linux `ping6 fe80::abcd:1234%en0` (or `ping -6` depending on the environment).
4. Ping the router's link-local address (default gateway). You can find it with `netstat -rn` or `ip -6 route`.
5. Pinging all nodes (`ff02::1`) or all routers (`ff02::2`) helps you grasp which devices respond.

Even if ping to the router succeeds, the internet line or DNS is not necessarily fine. Isolate the problem together with [the checklist before isolating home network trouble](/sns-affiliate-loop/en/2026/12/12/home-network-troubleshooting-checklist/).

## Precautions

- Link-local addresses can't leave the link. Avoid fixing them as connection targets for NAS or printers; use global addresses or DHCPv6 reservations if needed.
- If the Windows firewall or similar blocks ICMPv6 ping, a device may exist even without a response.
- Ping to `ff02::1` makes every device respond, so interpret the results carefully.
- The router's link-local address can change by model or reconfiguration. Keep it together with the zone ID in your records.

## Summary

- Link-local addresses are `fe80::/10` addresses valid only within the same link. Each interface has its own
- The zone ID is notation that specifies an interface within the device; it is not carried in packets
- They are the foundation of RA and NDP, and reaching the router by ping doesn't prove internet connectivity
- Address changes depend on MAC addresses and adapter configuration. Check current values with commands and don't use them as fixed targets

## References

- RFC 4291 "IP Version 6 Addressing Architecture": [Page](https://www.rfc-editor.org/rfc/rfc4291) (checked: 2026-12-13)
- RFC 4007 "IPv6 Scoped Address Architecture": [Page](https://www.rfc-editor.org/rfc/rfc4007) (checked: 2026-12-13)
- RFC 4861 "Neighbor Discovery for IP version 6 (IPv6)": [Page](https://www.rfc-editor.org/rfc/rfc4861) (checked: 2026-12-13)
- RFC 6874 "Representing IPv6 Zone Identifiers in Address Literals and URIs": [Page](https://www.rfc-editor.org/rfc/rfc6874) (checked: 2026-12-13)
