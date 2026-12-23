---
layout: post
title: "Checklist for verifying the multicast address scope in MLDv2 SSM"
description: "This checklist covers the meaning of the scope (the x in ff3x::/32) in an SSM group address, matching it with the interface and source address, confusion with the scope ID, and the steps for confirming MLDv2 joins and reverting settings."
category: network
translation_key: router-ipv6-mld-ssm-scope-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-mld-ssm-scope-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50138-router-ipv6-mld-ssm-scope-checklist.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When SSM video does not reach another segment, or conversely flows over a wider area than expected, the cause can be the "scope" of the group address. The scope is only one digit of the address, but routers do not forward across its boundary. Reading this together with [the MLDv2 SSM checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-checklist/), [the IPv6 multicast routing check](/sns-affiliate-loop/en/2026/12/12/router-ipv6-multicast-routing-checklist/), and [the IPv6 MLD checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-checklist/) will help connect the pieces.

## What is scope

IPv6 multicast addresses are in ff00::/8, and the second octet is "4 bits of flags + 4 bits of scope." In other words, the first hexadecimal digit after ff is the scope: "2" for ff32:: and "e" for ff3e::. Routers do not forward packets outside the range indicated by this value.

| Value | Name | Approximate reach |
| --- | --- | --- |
| 1 | interface-local | Within one interface of the same node |
| 2 | link-local | Same link (does not cross routers) |
| 3 | realm-local | Realm defined by the administrator |
| 4 | admin-local | Range defined by the administrator |
| 5 | site-local | Within a site |
| 8 | organization-local | Within an organization |
| e | global | Global (depending on policy) |

0 and f are reserved. MLD control traffic is also an example of scope: the query destination ff02::1 (all nodes) and the MLDv2 report destination ff02::16 (all MLDv2 routers) are both link-local. SSM join reports themselves stay within the link, and only data forwarding follows the group's scope.

## ff3x::/32 and other scopes

The address range for SSM is ff3x::/32, where x holds the scope (RFC 4607). Link-local is ff32::/32, site-local is ff35::/32, and global is ff3e::/32. Even with the same group ID, changing the scope changes the reach, so a use like "internal delivery on ff32::1234" assumes the same link only.

SSM addresses currently all fall within ff3x::/96: the first 96 bits are fixed, and only the lower 32 bits carry meaning. Of the lower 32 bits, 0x4000:0001–0x7fff:ffff are IANA-assigned, 0x8000:0000–0xffff:ffff are dynamically assigned by hosts, and 0x0000:0000–0x3fff:ffff are treated as invalid SSM addresses. Check not only the scope but whether the address falls in this range. Note that ff02::16 has "0" as its second digit, so it is not in the SSM range; it is simply a well-known group for control.

## Matching interface and scope

SSM joins are per interface (the Subscribe in RFC 4607 carries an interfaces specification). When a host has multiple NICs, even for the same group the NIC that joins and the NIC that sends and receives can be mismatched.

- Link-local (ff32::): the receiver must be on the same link as the source
- Site-local (ff35::): does not cross the site boundary
- Global (ff3e::): can cross if there is a route and PIM-SSM forwarding state

Another pitfall is the scope of the source address. In IPv6, the reach of a packet is limited by the scope of both the source and the destination (RFC 4007). If the source stays link-local fe80:: while the destination is global ff3e::, judging from the group alone that it "should be global" is a mistake.

## Difference from the scope ID

The scope ID (sin6_scope_id or zone ID) is an "interface number" indicating which interface a link-local address refers to, not the 4-bit scope value. The 12 in `ff32::1234%12` is the zone (interface) number and has nothing to do with the scope value "2". The Interface column of `netsh interface ipv6 show joins` and the device names in Linux's `ip -6 maddr show` correspond to this. Configuring scope_id to 2 because you want scope 2 is wrong.

## How to check

1. Read the second hexadecimal digit of the address and check that it matches the intended scope (2/5/e, etc.)
2. Check that the first 12 bits are ff3 and that the lower 32 bits fall in a valid SSM range
3. On the host, run `ip -6 maddr show` (Linux) or `netsh interface ipv6 show joins` (Windows) and see whether the group appears under the expected NIC
4. In Wireshark, follow `icmpv6.type == 143` (MLDv2 reports) and read the group address and sources in the Multicast Address Record
5. On the router, run commands equivalent to `show ipv6 mld groups`, `show ipv6 mroute` and `show ipv6 pim` and check the (S,G) and the incoming interface (varies by model)
6. Play from a host on another segment, and judge with separate expectations: ff32:: should normally not arrive, while ff3e:: should
7. Check the source address with `ip -6 addr show` or similar, and see whether a global group is being used when only a link-local address exists

## How to revert

Before changing anything, record the application's group address, the joining interface, the router's MLD version, the PIM-SSM range, and the scope-boundary filter settings. When reverting, change one thing at a time, restart the application, and rejoin. Confirm on the host that the old address's join is gone and that it rejoined with the new address, wait for the router's (S,G) entry to disappear (or clear it), and then recheck playback. If you temporarily added a scope-boundary filter, be sure to restore the original settings and confirm that reachability inside and outside the boundary is back. Note that leaving a global-scope group behind for testing can keep traffic flowing to unintended areas.

## Summary

- Scope is in the second octet of ff00::/8, the digit after ff; routers do not cross its boundary
- SSM is ff3x::/32, where x is the scope; for a valid SSM address, also check the lower 32-bit range
- The scope ID is an interface number, not a scope value
- The scope of the source address also narrows the reach
- Record the values before changes, revert one at a time, and recheck joins and playback

## References

- IETF "RFC 4607: Source-Specific Multicast for IP": [Page](https://datatracker.ietf.org/doc/rfc4607/) (checked: 2026-12-13)
- IETF "RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6": [Page](https://datatracker.ietf.org/doc/rfc3810/) (checked: 2026-12-13)
- IETF "RFC 4007: IPv6 Scoped Address Architecture": [Page](https://datatracker.ietf.org/doc/rfc4007/) (checked: 2026-12-13)
- IANA "IPv6 Multicast Address Space Registry": [Page](https://www.iana.org/assignments/ipv6-multicast-addresses) (checked: 2026-12-13)
