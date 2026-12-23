---
layout: post
title: "Checklist for checking the mapping between MLDv2 SSM and multicast addresses"
description: "This organizes the IPv6 multicast address range used by SSM (ff3x::/32) and the allocation divisions within ff3x::/96, the mapping between source S and group G, reading source specification in MLDv2 reports, checking steps, and points to watch when restoring settings."
category: network
translation_key: router-ipv6-mld-ssm-mapping-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-mld-ssm-mapping-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50004.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

SSM (Source-Specific Multicast) is a scheme for receiving not just a multicast group G but the pair with source S, (S,G), as a channel. In IPv6, MLDv2 carries the source list, and what actually gets stuck is checking "is the address suitable for SSM?" and "is the S-to-G mapping as intended?" For SSM basic terms, see [the checklist for checking MLDv2 SSM](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-checklist/); for MLD overall, [the checklist for checking IPv6 MLD](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-checklist/); and for router-to-router forwarding, [IPv6 multicast routing checks](/sns-affiliate-loop/en/2026/12/12/router-ipv6-multicast-routing-checklist/); reading them together makes the connections clear.

## SSM address range and structure

What is reserved for SSM in IPv6 is `ff3x::/32` (RFC 4607). `x` is a symbol for the scope identifier, not a literal character: link-local is `ff32::/32`, site-local `ff35::/32`, and global `ff3e::/32`. A small scope can't cross routers, so check that you aren't using `ff32::` when you want to reach another segment.

An IPv6 multicast address consists of `FF` (8 bits) + 4 flag bits + 4 scope bits + 8 reserved bits + 8 prefix length bits + 64-bit network prefix + 32-bit group ID. SSM addresses must have flags `0011` (P=1, T=1), prefix length 0 and network prefix 0, so they are effectively identified by the group ID within `ff3x::/96`. Devices, however, treat the whole `ff3x::/32` as SSM for compatibility.

Inside `ff3x::/96` it is further divided.

| Range | Treatment |
| --- | --- |
| `ff3x::0000:0000` to `ff3x::3fff:ffff` | Invalid SSM addresses (P/T don't match). May be discarded |
| `ff3x::4000:0000` | Reserved (used to indicate an invalid value) |
| `ff3x::4000:0001` to `ff3x::7fff:ffff` | Range where IANA assigns uses |
| `ff3x::8000:0000` to `ff3x::ffff:ffff` | Range hosts can assign dynamically |

When a host decides addresses dynamically, randomizing the lower 31 bits is recommended. If multiple apps reuse the same group address, mix-ups on the receiving side become more likely.

## (S,G) mapping

An SSM channel is identified by the pair of unicast source address S and SSM group G. Even for the same G, a different S is a different channel. When checking, examine these separately.

- Is G inside `ff3x::/32`, and does the scope match the range you want to reach?
- Is S a unicast address, and is the route (RPF) correct from the router's point of view?
- Does the S the app specifies match the source address actually sending packets?
- When the device has multiple IPv6 addresses, does the source selection result agree with the S used at join time?

The link-layer multicast MAC address is derived from the destination IP address; S is not used. So frames reach other hosts receiving the same G, and the IP layer looks at S and discards them (RFC 4607). When "the switch receives it but the app doesn't," suspect this IP-layer filter and the S match.

## Handling source specification

MLDv2 reports keep a type and source list in a per-group "Multicast Address Record."

| Type | Name | Meaning |
| --- | --- | --- |
| 1 | MODE_IS_INCLUDE | Receive only the sources in the list |
| 2 | MODE_IS_EXCLUDE | Receive except the sources in the list |
| 3 | CHANGE_TO_INCLUDE | Change to INCLUDE mode |
| 4 | CHANGE_TO_EXCLUDE | Change to EXCLUDE mode |
| 5 | ALLOW_NEW_SOURCES | Additionally allow the sources in the list |
| 6 | BLOCK_OLD_SOURCES | Block the sources in the list |

SSM apps normally join with an INCLUDE containing only the target S. An empty INCLUDE list means "receive nothing" (leave), while an empty EXCLUDE list means "receive everything," so don't mix them up. Also, a join without a source for the SSM range (`(*,G)`) creates no forwarding state on the router, and MLDv1 reports are ignored in the SSM range (RFC 4607). Check whether the app joins via an API equivalent to `MCAST_JOIN_SOURCE_GROUP` (RFC 3678) too.

## How to check

Before changing, record the target interface, G, S, scope, MLD version and the router's SSM range settings. Then check in this order.

1. Look at joined groups on the device (`netsh interface ipv6 show joins` on Windows, `ip -6 maddr show` on Linux). This shows only groups, so supplement sources with the next step
2. In Wireshark, follow `icmpv6.type == 143` and read the Multicast Address Record type, Number of Sources and source addresses
3. If `icmpv6.type == 130` queries list sources, check Number of Sources too
4. On the router, use commands equivalent to `show ipv6 mld groups detail`, `show ipv6 mroute`, `show ipv6 pim` and the SSM range settings, and confirm the (S,G) entry exists and no `(*,G)` is created (differs by model)
5. On Linux, check the multicast route and the RPF route to S with `ip -6 mroute show` and `ip -6 route get <S>`
6. Actually play the video or stream and confirm both the join display and playback

When "ping works but playback doesn't," isolate in this order: G's scope, S match, RPF, and SSM range settings.

## How to roll back

If a problem appears, revert changes one at a time and note the date and setting values. If you pinned the MLD version, restore the recorded value, and also restore the PIM mode, SSM range and the app's join target (S,G), then save. Reboot the devices, reconnect devices, and recheck IPv6 address acquisition, joined groups and playback. On models that can export settings, taking one before the change makes isolation easier.

## Summary

- The IPv6 address range for SSM is `ff3x::/32`, where `x` is scope. Allocation happens within `ff3x::/96`
- `ff3x::/96` has invalid, reserved, IANA and dynamic divisions; check which one G falls into
- Channels are identified by (S,G); the same G with a different S is different. Make the app's S match the actual source
- MLDv2 reports express state with a type and source list, and empty INCLUDE and EXCLUDE mean the opposite
- Check in the order G's range and scope, S match, RPF, router (S,G) entries; record and revert changes one at a time

## References

- IETF "RFC 4607: Source-Specific Multicast for IP": [Page](https://datatracker.ietf.org/doc/rfc4607/) (checked: 2026-12-13)
- IETF "RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6": [Page](https://datatracker.ietf.org/doc/rfc3810/) (checked: 2026-12-13)
- IETF "RFC 3678: Socket Interface Extensions for Multicast Source Filters": [Page](https://datatracker.ietf.org/doc/rfc3678/) (checked: 2026-12-13)
- IETF "RFC 3306: Unicast-Prefix-based IPv6 Multicast Addresses": [Page](https://datatracker.ietf.org/doc/rfc3306/) (checked: 2026-12-13)
- IETF "RFC 3307: Allocation Guidelines for IPv6 Multicast Addresses": [Page](https://datatracker.ietf.org/doc/rfc3307/) (checked: 2026-12-13)
- IETF "RFC 4007: IPv6 Scoped Address Architecture": [Page](https://datatracker.ietf.org/doc/rfc4007/) (checked: 2026-12-13)
