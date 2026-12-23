---
layout: post
title: "Checklist before enabling IPv6 MLD snooping"
description: "This organizes how MLD snooping works and its role on switches, its relationship with the MLD querier, side effects of enabling it, how to check whether devices can receive multicast, and how to roll back."
category: network
translation_key: router-ipv6-mld-snooping-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-mld-snooping-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1379.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

Switches that handle IPv6 multicast have an item called "MLD Snooping." Enabling it reduces unneeded duplication, but missing a setting can stop even basic IPv6 communication. Before touching it, also read [the checklist for checking IPv6 MLD](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-checklist/), [the checklist before enabling IGMP snooping](/sns-affiliate-loop/en/2026/12/12/router-igmp-snooping-checklist/), and [the pre-review checks for Wi-Fi airtime](/sns-affiliate-loop/en/2026/12/12/wifi-airtime-fairness-checklist/) on the wireless side, so the purpose of the change is clear.

## What is snooping

Switches normally flood multicast with unknown destinations to all ports. Snooping is a function where the switch listens in on the MLD join/leave messages devices send and forwards only to the ports that want to receive. Destination MAC addresses start with `33:33:`, and the lower bits of the IPv6 group address are used as is.

## Its role on switches

- It keeps a join table per VLAN and narrows forwarding destinations per port
- Groups with no participants are either discarded or flooded to all ports, depending on settings
- It updates the table from reports sent by routers and devices, and expires entries after a fixed time

A switch only optimizes forwarding within the same segment; it has no role in delivering across groups.

## Relationship with the MLD querier

The querier is the device that periodically asks "do you still want to receive?," using ICMPv6 type 130. Without a querier, join information expires, video stops midway, and devices stop being found. If your router can serve as querier, prefer that; if not, check the switch-side querier settings. When multiple devices claim to be querier, normally the one with the smaller IPv6 address is chosen. Snooping and querier are separate settings, so check that only one of them isn't enabled.

## Side effects of enabling it

IPv6 uses multicast for neighbor discovery (NDP) and DHCPv6 too, so the impact is wider than with IPv4.

| Function that depends on it | Example groups involved |
| --- | --- |
| Neighbor discovery, router discovery | ff02::1 (all nodes), ff02::2 (all routers), solicited-node address |
| DHCPv6 | ff02::1:2, ff02::1:3 |
| Device discovery, name resolution | Local multicast such as mDNS |
| Video delivery, meetings | Group addresses per use |

With a setting that discards unknown groups, responses to solicited nodes don't arrive, and ping can fail even within the same segment. Over wireless segments, combination with multicast-to-unicast conversion can also stop delivery.

## Checking whether devices can receive multicast

1. See whether the device obtained an IPv6 address and whether ping to the gateway works.
2. List joined groups with `netsh interface ipv6 show joins` on Windows or `ip -6 maddr show` on Linux.
3. Try whether `ping -6 ff02::1%<interface>` gets a response.
4. In Wireshark, follow `icmpv6.type == 130 || icmpv6.type == 131 || icmpv6.type == 132 || icmpv6.type == 143` and see whether queries and reports flow.
5. Try video playback, printer and smart appliance discovery, and meeting apps one by one.
6. If the switch admin screen has a group list, see whether the viewing device appears as a participant.

Even if the list is empty, it updates after join messages, so reconnect the target device and look again.

## How to roll back

Record enabled/disabled, target VLANs and how unknown groups are handled before working. If a problem appears, note the date, time and setting values, and revert changes one at a time. After reverting, save, reboot the devices, reconnect devices, and then recheck both IPv6 address acquisition and the main functions. On models that can back up settings, save one before the change.

## Summary

- MLD snooping is a function where the switch listens for join requests and sends multicast only to the ports that need it
- Check for the presence and duplication of a querier, and configure it not to drop the groups NDP and DHCPv6 use
- Check devices' joined groups and the main functions, and record changes so they can be reverted one at a time

## References

- IETF "RFC 4541: Considerations for IGMP and MLD Snooping Switches": [Page](https://datatracker.ietf.org/doc/rfc4541/) (checked: 2026-12-13)
- IETF "RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6": [Page](https://datatracker.ietf.org/doc/rfc3810/) (checked: 2026-12-13)
- IETF "RFC 2710: Multicast Listener Discovery (MLD) for IPv6": [Page](https://datatracker.ietf.org/doc/rfc2710/) (checked: 2026-12-13)
