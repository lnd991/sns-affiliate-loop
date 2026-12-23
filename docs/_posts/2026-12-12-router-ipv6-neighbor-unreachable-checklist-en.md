---
layout: post
title: "Checklist for investigating IPv6 \"Neighbor Unreachable\""
description: "When IPv6 shows \"Neighbor Unreachable\": steps to check in order the NDP mechanism and cache, MAC address resolution, and the relationship with snooping and host isolation. Includes isolation commands and how to revert settings."
category: network
translation_key: router-ipv6-neighbor-unreachable-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-neighbor-unreachable-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1346.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

When IPv6 shows "Neighbor Unreachable," most often the destination's MAC address cannot be resolved, or the resolution response is being dropped along the way. [The IPv6 NDP cache checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-ndp-cache-checklist/) covers reading the cache, [the IPv6 MLD checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-checklist/) covers multicast, and [the checklist before isolating home network trouble](/sns-affiliate-loop/en/2026/12/12/home-network-troubleshooting-checklist/) covers overall home troubleshooting.

## What "Neighbor Unreachable" means

ICMPv6 "Address Unreachable" (Type 1, Code 3) is the message a host or router sends to say it could not resolve the link-layer address (MAC address) of the next hop. Unlike "Network Unreachable," which means there is no route, it indicates that the destination IPv6 address is known but the peer on the same link cannot be found.

NDP (Neighbor Discovery) performs router discovery (RS/RA), address resolution (NS/NA), duplicate address detection and redirection via ICMPv6. For address resolution it sends a Neighbor Solicitation (Type 135) to the solicited-node multicast address (ff02::1:ffXX:XXXX) and obtains the MAC address from the returned Neighbor Advertisement (Type 136). If this round trip does not succeed, you get "Neighbor Unreachable."

## Check items before investigating

| Check item | What to confirm |
| --- | --- |
| Where the error occurred | Was it a host ping, the router, or an app? Which IPv6 address is the destination? |
| Address and route | Link-local/global address, interface, on-link or default gateway |
| NDP cache | State (INCOMPLETE, FAILED, STALE, etc.), MAC address, interface |
| Same segment and isolation | Same SSID/VLAN, not crossing a repeater, host isolation, MLD snooping |
| Filters and devices | ICMPv6 Type 135/136, MAC address filters, device power and sleep |

## Checking the cache and MAC address

Display the neighbor table with `netsh interface ipv6 show neighbors` on Windows (or `Get-NetNeighbor -AddressFamily IPv6` in PowerShell), `ndp -an` on macOS, and `ip -6 neigh show` on Linux. On routers, look at "IPv6 neighbor table" or "NDP table" in the admin screen.

REACHABLE means recently confirmed, STALE needs re-confirmation, and DELAY and PROBE are in progress. INCOMPLETE means the MAC address is unresolved, and FAILED (on Linux, etc.) means no response was obtained; in both cases no Neighbor Advertisement came back. Also check whether the MAC address matches the device's label and whether it is on the right interface.

Pinging a link-local address needs a zone ID. Use `ping -6 fe80::1%12` on Windows, and on macOS or Linux append the interface number or name as in `ping6 fe80::1%en0`.

## Relationship with snooping and host isolation

- **MLD snooping**: NDP uses link-local multicast, so NS/NA may not arrive with settings that drop unknown multicast or on switches without a querier. RFC 4541 calls for forwarding important multicast, but implementations differ, so record the settings and compare temporarily.
- **Host isolation**: privacy separators, AP isolation and guest Wi-Fi block host-to-host traffic even on the same subnet. When the gateway is reachable but a printer, NAS or another PC is not, this is the prime suspect. Switch port isolation and private VLANs behave the same way.
- **ICMPv6 filters**: even if ping is allowed, blocking Type 135/136 makes NDP itself fail. On the LAN side they should basically be allowed.

## Order of isolation

1. Note the host, destination and time of the error.
2. Check addresses and interfaces with `ipconfig /all` (Windows), `ifconfig` (macOS) or `ip -6 addr` (Linux), and routes and gateways with `route print -6`, `netstat -rn -f inet6` or `ip -6 route`.
3. Ping the gateway. If that fails, suspect between the host and the AP/switch; if it succeeds and only the destination fails, suspect the destination or isolation.
4. Ping the same peer over IPv4 and compare whether only IPv6 fails.
5. In Wireshark filter `icmpv6.type == 135 || icmpv6.type == 136` and see whether the NS goes out and the NA comes back. If no NA, suspect in order the destination being down, filters, and isolation.
6. Also try wired vs Wi-Fi, another host, and another SSID.
7. Delete only the suspicious entries. On Windows use `netsh interface ipv6 delete neighbors <number> <address>`, on Linux `ip -6 neigh del <address> dev <interface>`.

## How to revert

Before changes, note the admin screen values, target SSIDs and VLANs, filter rules and date/time. Change one thing at a time and record the result. After checking, restore snooping and host isolation, and reset by reconnecting Wi-Fi or restarting the router/AP. Delete any static neighbor entries, and finally recheck address acquisition, ping to the gateway and destination, and Internet connectivity.

## Summary

- Neighbor Unreachable is ICMPv6 Type 1 Code 3, shown when MAC address resolution fails even if a route exists
- Check the neighbor table state, MAC address, interface, and the zone ID for link-local
- Snooping, host isolation and ICMPv6 135/136 filters silently drop NS/NA
- Isolate with NS/NA packets, IPv4 comparison and wired comparison, and revert changes one at a time

## References

- IETF "RFC 4861 Neighbor Discovery for IPv6": [Page](https://www.rfc-editor.org/rfc/rfc4861) (checked: 2026-12-13)
- IETF "RFC 4443 ICMPv6 for IPv6": [Page](https://www.rfc-editor.org/rfc/rfc4443) (checked: 2026-12-13)
- IETF "RFC 4541 IGMP and MLD Snooping Switches": [Page](https://www.rfc-editor.org/rfc/rfc4541) (checked: 2026-12-13)
- Microsoft "netsh": [Page](https://learn.microsoft.com/windows-server/administration/windows-commands/netsh) (checked: 2026-12-13)
- Microsoft "Get-NetNeighbor": [Page](https://learn.microsoft.com/powershell/module/nettcpip/get-netneighbor) (checked: 2026-12-13)
- man7 "ip-neighbour": [Page](https://man7.org/linux/man-pages/man8/ip-neighbour.8.html) (checked: 2026-12-13)
- Wireshark "Display Filter Reference: ICMPv6": [Page](https://www.wireshark.org/docs/dfref/i/icmpv6.html) (checked: 2026-12-13)
