---
layout: post
title: "Checklist for checking the MLD snooping forwarding table"
description: "This organizes how to read the MLD snooping forwarding table, port-to-group mapping, aging, why the table fills up, check commands, and cautions when clearing it."
category: network
translation_key: router-ipv6-mld-snooping-table-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-mld-snooping-table-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-9058.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When MLD snooping is enabled, the switch manages "which ports to forward to" per group in a table. Symptoms like video stopping midway or devices not being found can be isolated by looking at what is in this table. For the underlying mechanism, see [the checklist before enabling IPv6 MLD snooping](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-snooping-checklist/); for querier checks, [the checklist for checking the IPv6 MLD querier](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-querier-checklist/); and for the IPv4 side, [the checklist before enabling IGMP snooping](/sns-affiliate-loop/en/2026/12/12/router-igmp-snooping-checklist/).

## What is the forwarding table

The snooping forwarding table is the list of "group address and receiving ports" that a layer 2 switch keeps per VLAN. It is updated by MLD reports that devices send (type 131 for MLDv1, 143 for MLDv2) and expires after a fixed time.

There are three similar-looking lists, and confusing them sends you to the wrong place.

| List | Device that holds it | Role |
| --- | --- | --- |
| Snooping forwarding table | Layer 2 switch | Which ports to duplicate a group to |
| MLD group list | Router (layer 3) | Groups that have receivers on this segment |
| Multicast routing table | Router (layer 3) | Where a group's packets are received from and forwarded to |

When video stops, the first thing to look at is the switch-side forwarding table.

## Port-to-group mapping

The table maps in both directions: one group to multiple ports, one port to multiple groups.

| VLAN | Example group | Receiving ports | Type |
| --- | --- | --- | --- |
| 10 | ff3e::1:1 | Port 5, port 8 | Dynamic |
| 10 | ff02::fb | Port 2 | Dynamic |
| 10 | ff02::1 | All ports | Static/special case |

- "Dynamic" entries are created from device reports, and "static" ones are fixed by configuration. Static entries don't age.
- Ports connected to a router or querier are shown separately as "multicast router ports." Querier queries come in here, and reports are forwarded on the assumption that they head here.
- Destination MAC addresses start with `33:33:`, and the lower 32 bits of the group address are used as is. So different groups can share the same MAC, and the MAC address table alone can't distinguish them.

## Aging

- Join information is refreshed by reports, and without the querier's queries (type 130) it expires even while devices keep receiving.
- With an MLDv1 leave message (type 132), the switch confirms whether it is the last receiver and then deletes the entry early. MLDv2 expresses joins and leaves with state change reports (type 143).
- The initial aging time differs by model; a few hundred seconds is typical. Check the actual value in the admin screen or the manual.
- In setups with no querier or with queries blocked by an ICMPv6 filter, the table empties and is rebuilt every few minutes.

## Why the table fills up

- Many-group uses pile up: video delivery, channel switching, mDNS, smart appliances and so on.
- A missing or duplicate querier, or missed reports, leave unused entries behind.
- Leaves aren't processed, so entries for devices that stopped watching remain until they expire.
- The switch's table capacity is small, so new joins can't be registered and video stops. Keep an eye on whether the total entry count is near the limit.

## Check commands

Device and command names differ by model, so use `?` or help to read them in your environment.

1. Switch: with `show ipv6 mld snooping`-style commands, check overall enable/disable and per-VLAN settings; `show ipv6 mld snooping mrouter` for router ports; and `show ipv6 mld snooping address`-style commands for the group and port list (Cisco-family example).
2. Router: `show ipv6 mld groups` for group participants, `show ipv6 mroute` for the routing table.
3. Linux bridge: `bridge -6 mdb show` or `ip -6 mdb show`.
4. Devices: `netsh interface ipv6 show joins` on Windows, `ip -6 maddr show` on Linux.
5. Packets: in Wireshark, follow `icmpv6.type == 130 || icmpv6.type == 131 || icmpv6.type == 132 || icmpv6.type == 143`.

Checking from the top in the order of device joins, switch table and router group list narrows down which stage is failing.

## Cautions when clearing

Clearing the table removes dynamic entries temporarily. Until they are re-registered, they are either flooded to all ports as unknown groups or, depending on settings, discarded, and video may stop for a while.

- Do it at a time when few people are using the network, and record entry counts and ports before and after.
- Some models even lose the router port entry, so after clearing, recheck whether querier queries are arriving.
- Clearing is a way to isolate, not to identify the cause. If removed entries come back quickly, suspect the querier or report flow; if they don't, suspect device-side joins.
- If capacity shortage is suspected, check before clearing which groups or ports are growing the entry count.
- After clearing, reconnect devices and wait at least one query cycle before rechecking.

## Summary

- The forwarding table is a layer 2 list where the switch manages groups and receiving ports per VLAN
- Check the querier and report flow, and distinguish entries lost to aging from capacity shortage
- Clearing can temporarily stop delivery, so always pair it with records and rechecks

## References

- IETF "RFC 4541: Considerations for IGMP and MLD Snooping Switches": [Page](https://datatracker.ietf.org/doc/rfc4541/) (checked: 2026-12-13)
- IETF "RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6": [Page](https://datatracker.ietf.org/doc/rfc3810/) (checked: 2026-12-13)
- IETF "RFC 2710: Multicast Listener Discovery (MLD) for IPv6": [Page](https://datatracker.ietf.org/doc/rfc2710/) (checked: 2026-12-13)
