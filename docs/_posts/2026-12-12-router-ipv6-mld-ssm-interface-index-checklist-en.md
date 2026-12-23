---
layout: post
title: "Checklist for checking the interface number (zone ID) in MLDv2 SSM"
description: "For the interface number (zone ID) used in MLDv2 SSM: this organizes Windows' %number vs. Linux's %name, why numbers change, symptoms of a wrong specification, per-OS checking, and how to restore."
category: network
translation_key: router-ipv6-mld-ssm-interface-index-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-mld-ssm-interface-index-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50156-router-ipv6-mld-ssm-interface-index-checklist.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When you specify the part after `%` in `fe80::1%12` or `fe80::1%eth0` for an SSM join or a ping check, you may wonder "what does this number point to?" and "why is it different on another device?" MLDv2 basics are in [the checklist for checking MLDv2 SSM](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-checklist/); ping cautions in [the notes on using ping for reachability checks with MLDv2 SSM](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-ssm-ping-checklist/); and link-local basics in [the checklist for checking IPv6 link-local addresses](/sns-affiliate-loop/en/2026/12/12/router-ipv6-link-local-checklist/); reading them together makes the connections clear.

## Specification and checking by OS

| OS | Zone ID specification | Checking the mapping | Checking joins |
| --- | --- | --- | --- |
| Windows | `%12` (interface number) | `netsh interface ipv6 show interfaces` | `netsh interface ipv6 show joins` |
| Linux | `%eth0` (interface name) | `ip -6 addr show` / `ip link show` | `ip -6 maddr show` |

## What is the interface number (zone ID)

A link-local address starting with `fe80::` can exist on multiple interfaces with the same address. The zone ID (scope ID) supplements "which interface's fe80::1." RFC 4007 specifies that scoped addresses such as link-local addresses need a zone. In sockets this is `sin6_scope_id`, and implementations put the interface number or name in it.

The zone ID is different from the multicast address scope value (the "2" in `ff32::`). What the value means is organized in [the checklist for checking multicast address scope in MLDv2 SSM](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-scope-checklist/).

## Windows' % number

Windows uses the numeric interface number (Idx) like `%12`.

- Check Idx and names with `netsh interface ipv6 show interfaces`
- In PowerShell, `Get-NetIPInterface -AddressFamily IPv6` or `Get-NetAdapter` also shows the mapping
- Examples: `ping -6 fe80::1%12`, `ping -6 -S fe80::1111 ff32::1234%12`
- `%` may be expanded in cmd or batch files. Use `%%` in batch, and quote it in PowerShell

## Linux's %name

On Linux it is common to specify by interface name like `%eth0`. Internally the kernel's ifindex is used.

- Check names and state with `ip -6 addr show` and `ip link show`
- `ping -6 -I eth0 ff32::1234`, or `ping -6 fe80::1%eth0`
- See joined groups on that interface with `ip -6 maddr show dev eth0`
- `/proc/net/if_inet6` lists ifindex, and `/proc/net/igmp6` lists MLD join information

## Why numbers change

Windows numbers differ per device and change as VPNs (Tailscale, WireGuard, OpenVPN and so on), Hyper-V or WSL virtual adapters, USB-Ethernet, docking stations and Bluetooth PAN come and go. Deleting and re-adding an adapter can also change the number. Linux names can also change when hardware is added or removed, or with udev settings. Pasting `%12` from another PC doesn't guarantee it points to the same interface.

## What happens if you specify the wrong one

- ping goes out from another interface, or you get "No route to host" or "Invalid argument"
- The SSM join goes out on an interface in an unintended VLAN and the router doesn't see (S,G)
- You capture another interface in Wireshark and wrongly conclude there are no MLD reports
- The source address and zone ID disagree and sending itself fails
- Video doesn't arrive, yet a join is visible on another interface, making the cause hard to see

## How to check

1. Identify the interface connected to the same L2 segment as the source, by name, MAC address and IPv6 address
2. On Windows, record the mapping with `netsh interface ipv6 show interfaces`; on Linux with `ip -6 addr show` and `ip link show`
3. See whether the join exists on that interface with `netsh interface ipv6 show joins` (Windows) or `ip -6 maddr show` (Linux)
4. Capture on the same interface in Wireshark and check `icmpv6.type == 143` and `icmpv6.type == 130`
5. Compare ping with and without a zone ID, and see whether the route and source change

## How to roll back

- Quit the test receiver app and confirm the join disappeared with `netsh interface ipv6 show joins` or `ip -6 maddr show`
- Revert temporarily added addresses, firewall allowances and test routes
- Don't hard-code `%12` in scripts; look up the number from the interface name at runtime, or use tools that accept names
- After adding or removing adapters, recheck whether numbers changed and compare with your records

## Summary

- The zone ID supplements "which interface" for a link-local address, and is different from the scope value
- Windows uses %number and Linux %name as a rule; check the mapping with OS commands
- Numbers change as VPNs and virtual adapters come and go, so don't reuse values from another device
- A wrong specification can make ping, joins and captures all point at another interface
- For checking, keep name, address, join and capture on the same interface

## References

- IETF "RFC 4007: IPv6 Scoped Address Architecture": [Page](https://datatracker.ietf.org/doc/rfc4007/) (checked: 2026-12-14)
- IETF "RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6": [Page](https://datatracker.ietf.org/doc/rfc3810/) (checked: 2026-12-14)
- IETF "RFC 3493: Basic Socket Interface Extensions for IPv6": [Page](https://datatracker.ietf.org/doc/rfc3493/) (checked: 2026-12-14)
- Linux man-pages "ip-link(8)": [Page](https://man7.org/linux/man-pages/man8/ip-link.8.html) (checked: 2026-12-14)
