---
layout: post
title: "Checklist before configuring IPv6 multicast routing"
description: "Before forwarding multicast to another segment in IPv6: the difference between PIM-SM and SSM, the division of roles with MLD, RP configuration, when it is needed, how to check, and how to revert."
category: network
translation_key: router-ipv6-multicast-routing-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-multicast-routing-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1294.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

IPv6 multicast stays within the switch for link-local traffic like ff02::, with no need to cross routers. But when you want to deliver video across VLANs or subnets, or relay device discovery to a distant segment, you need multicast routing on the router. Here we organize items to check before and after configuration, together with [the IPv6 MLD checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-checklist/), [the IGMP/MLD proxy checks](/sns-affiliate-loop/en/2026/12/12/router-ipv6-igmp-proxy-checklist/), and [the IGMP snooping checks](/sns-affiliate-loop/en/2026/12/12/router-igmp-snooping-checklist/).

## PIM-SM and SSM concepts

PIM (Protocol Independent Multicast) is the protocol by which routers decide "which group's data flows where." Using the unicast routing table as its basis, it decides forwarding by whether the reverse path toward the source is correct (the RPF check).

- **PIM-SM (Any-Source Multicast)**: first builds a shared tree (*,G) toward the RP (Rendezvous Point) and delivers data to receivers. As receivers grow it may switch to the shortest-path tree (S,G). Because the RP is the "meeting place," its configuration and reachability matter.
- **PIM-SSM (Source-Specific Multicast)**: receives channels by the source and group address pair (S,G). No RP is needed, and in IPv6 ff3x::/32 is reserved for SSM. It assumes MLDv2, which lets receivers specify sources.

On small home LANs, PIM is usually unnecessary. Video and device discovery within one subnet are covered by MLD snooping and a querier. Consider PIM only when you need to carry multicast across routers and an IGMP/MLD proxy cannot meet the requirement.

## Division of roles with MLD

MLD is join signaling "between hosts and routers"; PIM is forwarding control "between routers." Their roles differ, and neither alone can cross segments.

| Role | Main function |
| --- | --- |
| MLD (ICMPv6 130–143) | Hosts say "I want this group," and routers learn the joins |
| MLD snooping | The L2 switch reads join information and forwards only to needed ports |
| PIM | Builds trees between routers and forwards across segments |
| RP (SM only) | The root of the shared tree. Its settings and reachability must be consistent on all routers |

MLD runs on downstream interfaces of the router, and PIM on interfaces connecting routers. Enabling PIM alone may not pick up host joins, so also check the downstream MLD querier.

## Check items before starting

| Check item | What to confirm |
| --- | --- |
| Whether crossing is really needed | If one subnet suffices, are snooping and a querier enough? |
| Features that must not break | Have you listed multicast-dependent features such as video delivery, device discovery or conferencing? |
| Device support | Do the router and switch have PIM (SM/SSM) items, and did you check the firmware version? |
| Mode choice | Start with ASM (SM), or use SSM, which can specify sources? |
| RP configuration | If using SM, is the RP address consistent on all routers, and did you decide the method (BSR, static RP, etc.)? |
| SSM range | If using SSM, did you check the group range and MLDv2 support? |
| How to revert | Did you record the pre-change state (PIM disabled, no RP) and decide a restore procedure? |

The RP must point to the same address and group range on all routers. A wrong or unreachable RP produces the confusing symptom where video does not appear but ping works.

## How to check after configuration

After saving, first confirm that ordinary IPv6 communication still works. Then check PIM neighbors, RP mapping and multicast routes on the router.

- Linux: check the RPF route with `ip -6 mroute show` and `ip -6 route get <source address>`
- Network devices: commands equivalent to `show ipv6 pim neighbor`, `show ipv6 pim rp mapping` and `show ipv6 mroute` (varies by model)
- Hosts: check joined groups with `netsh interface ipv6 show joins` (Windows) or `ip -6 maddr show` (Linux)
- Packets: filter `pim` in Wireshark and follow Hello, Join/Prune, Register and RP advertisements. Check MLDv2 reports with `icmpv6.type == 143`

Then actually try video playback and device discovery. If the display is empty, reconnect the target device and look again.

## How to revert

If a problem appears, revert one change at a time. Disable PIM on the interface, delete the RP configuration, save, restart the device, and then recheck both IPv6 address acquisition and key features. On models that can export settings, exporting before changes and noting the date/time and values makes isolation much easier. Schedule wide-impact work for a suitable time and tell the people you live with before doing it.

## Summary

- Within one subnet PIM is usually unnecessary; MLD, a querier and snooping are enough
- Think of the roles separately: PIM between routers, MLD between hosts and routers
- SM requires a consistent, reachable RP; SSM requires checking MLDv2 and the group range
- After configuration, check in the order neighbors, RP mapping, multicast routes, actual features, and keep recorded values so you can revert

## References

- IETF "RFC 7761: Protocol Independent Multicast - Sparse Mode (PIM-SM)": [Page](https://datatracker.ietf.org/doc/rfc7761/) (checked: 2026-12-13)
- IETF "RFC 4607: Source-Specific Multicast for IP": [Page](https://datatracker.ietf.org/doc/rfc4607/) (checked: 2026-12-13)
- IETF "RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6": [Page](https://datatracker.ietf.org/doc/rfc3810/) (checked: 2026-12-13)
