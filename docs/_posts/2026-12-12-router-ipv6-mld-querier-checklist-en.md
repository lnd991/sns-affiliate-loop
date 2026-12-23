---
layout: post
title: "Checklist for checking the IPv6 MLD querier"
description: "This organizes the MLD querier's role, whether the router or switch should serve it, election when there are several, combining it with snooping, how to check, and how to restore."
category: network
translation_key: router-ipv6-mld-querier-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-mld-querier-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1386.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

In IPv6 multicast, you need a device that periodically asks whether any devices still want to receive. That role is the MLD querier, and only in combination with a switch that has snooping enabled is join information maintained correctly. Here we organize the querier's role, whether the router or the switch serves it, election when there are several, its relationship with snooping, how to check, and how to restore. For basic terms, see [the checklist for checking IPv6 MLD](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-checklist/); for switch-side settings, [the checklist before enabling IPv6 MLD snooping](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-snooping-checklist/); and for IPv4-side thinking, [the checklist before enabling IGMP snooping](/sns-affiliate-loop/en/2026/12/12/router-igmp-snooping-checklist/).

## Items to check

| Item to check | What to confirm |
| --- | --- |
| Presence and bearer of the querier | Is the router or the switch sending queries? Is it duplicated? |
| Elected address | When there are multiple candidates, is the device with the smallest link-local address elected? |
| Use with snooping | In an environment with MLD snooping enabled, is the querier settled on one device? |
| Multicast router port | Is the router-side port registered correctly, and are device joins reaching it? |
| Record before the change and rollback | Have you recorded the current values, and can you check device reception after reverting? |

## What is the querier

The MLD querier is the role that asks on the same link (segment), "is any device still receiving this group?" Queries are ICMPv6 type 130 (Query), and devices respond with reports (131 for MLDv1, 143 for MLDv2). The querier sends general queries at fixed intervals, and groups with no responses expire out of the switch table. Without a querier, join information expires even while devices keep receiving, so video stops midway and device discovery becomes unstable.

## Router or switch: which serves it

Originally the router (layer 3 device) that forwards multicast serves as querier. At home this is an IPv6-capable router, but some models don't send MLD queries or have no setting for it. In that case, the switch's "MLD Snooping Querier" function can send them instead. Learn first which one is serving, and don't configure both on the same link.

## Querier election

When multiple querier candidates exist on the same link, MLD elects the device with the smallest IPv6 address as querier (RFC 3810). Devices that lose stop sending queries and redo the election periodically. On models where you can set an address for the switch querier, a value larger than the router's makes it lose the election and effectively stand by. Conversely, if the router's queries stop, the switch takes over.

## Combining with snooping

Snooping listens to device reports to narrow forwarding destinations, while the querier draws reports out. Enabling only one means the table isn't updated and it returns to flooding all ports, or join information expires and delivery stops. Also, the switch must recognize which port it receives queries from (the multicast router port). On models where you can specify it manually, explicitly setting the router-side port reduces misses.

## How to check

1. Check enabled/disabled and the configured address of the querier in the router and switch admin screens.
2. In Wireshark, follow `icmpv6.type == 130` and see which device is the source address of the query.
3. List joined groups on devices: `netsh interface ipv6 show joins` on Windows, `ip -6 maddr show` on Linux.
4. Check that neighbor discovery is alive with `ping -6 ff02::1%<interface>`.
5. Try video playback, printer discovery and meeting apps one by one, and see whether they appear in the participant list.

Queries flow about every 125 seconds by default, so observe not only right after a change but also after waiting a few minutes.

## How to roll back

Record enabled/disabled, the configured address and target VLAN of the querier before the change. If a problem appears, note the date, time and values, and revert changes one at a time. If you enabled the querier on the switch, disable that first and check whether the router-side setting is alive. After saving, reboot the devices and reconnect devices, then recheck both IPv6 address acquisition, ping, and video or device discovery.

## Summary

- The querier is the querying role that maintains join information; without it, delivery or device discovery can stop
- Originally the router serves it, and when it can't, the switch's querier function covers for it
- When there are several, the device with the smallest IPv6 address is elected and the others stand by
- Snooping and querier are separate settings, and multicast router port recognition is also needed
- Record values before the change, revert one at a time, and recheck the main functions

## References

- IETF "RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6": [Page](https://datatracker.ietf.org/doc/rfc3810/) (checked: 2026-12-13)
- IETF "RFC 2710: Multicast Listener Discovery (MLD) for IPv6": [Page](https://datatracker.ietf.org/doc/rfc2710/) (checked: 2026-12-13)
- IETF "RFC 4541: Considerations for IGMP and MLD Snooping Switches": [Page](https://datatracker.ietf.org/doc/rfc4541/) (checked: 2026-12-13)
