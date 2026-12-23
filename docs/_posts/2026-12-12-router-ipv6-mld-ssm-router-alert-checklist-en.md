---
layout: post
title: "Checklist for checking Router Alert in MLDv2 SSM"
description: "This covers what Router Alert on MLDv2 SSM queries and reports means, its relationship with hop limit 1, symptoms when it is dropped by a firewall or switch, checking in Wireshark, and how to restore settings."
category: network
translation_key: router-ipv6-mld-ssm-router-alert-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-mld-ssm-router-alert-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50163-router-ipv6-mld-ssm-router-alert-checklist.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When SSM (source-specific multicast) video suddenly stops, or a device has joined but doesn't appear in the router's list, you may look only at the hop limit or source address and overlook Router Alert. MLD overall is in [the IPv6 MLD check checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-checklist/), SSM basics in [the MLDv2 SSM check checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-checklist/), its relation to the hop limit in [the MLDv2 hop limit check checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-hop-limit-checklist/), and extension headers overall in [the IPv6 Hop-by-Hop check checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-hop-by-hop-checklist/).

## What is Router Alert

Router Alert is a kind of IPv6 Hop-by-Hop option. Its option type number is 5 and its length is 2; a value of 0 means "a Multicast Listener Discovery (MLD) message" (RFC 2711). If this option is present, routers examine the contents even of packets not addressed to them. Conversely, without it, routers have no need to analyze packets that aren't for them.

The rules are as follows.

- Only one Router Alert can be placed in a Hop-by-Hop header
- The Hop-by-Hop header comes immediately after the IPv6 base header
- The host at the final destination ignores Router Alert
- If a router doesn't know a value other than 0, that value is silently skipped

Note that this is different from Router Advertisement. Both abbreviate to "RA," so check the context when reading logs or settings.

## Handling in MLDv2

RFC 3810 specifies that all MLDv2 messages be sent with "a link-local source," "hop limit 1," and "Router Alert in a Hop-by-Hop header." Router Alert is needed so that routers see the contents of messages addressed to multicast addresses they aren't interested in themselves.

Receivers check, for both queries and reports, whether the source is a link-local address, the hop limit is 1, and Router Alert is present, and discard the packet if any is missing. Reports may use an unspecified source (::) when no link-local address exists yet, but queries must have a valid link-local source.

In SSM, reports (ICMPv6 type 143) contain records such as INCLUDE(S), and queries (type 130) may contain source lists. Whatever the type, the Router Alert and hop limit checks are common.

## Relationship with the hop limit

Hop limit 1 is a value that keeps a packet from leaving the link. Router Alert is an option that prompts routers to "look inside even if not the destination." The two have different roles, and MLD only works when both are present.

- With hop limit 1 but no Router Alert, it is discarded per the specification
- With Router Alert but a hop limit other than 1, it is discarded
- If the source isn't link-local, that is discarded too

Raising the hop limit to 64 or 128 to see what happens is counterproductive. It doesn't reach farther, and is dropped even on the same link.

## Handling in firewalls and switches

Because Router Alert lives in the Hop-by-Hop header, it is affected by settings that block IPv6 extension headers wholesale.

- Firewall: isn't it dropping Hop-by-Hop or ICMPv6 130/143? Rules like `ip6 nexthdr 0 drop` or `-m hbh -j DROP` in nftables or ip6tables stop it
- Switch: MLD snooping looks at ICMPv6 types and records at L2, so it doesn't need Router Alert itself. However, L3 features, ACLs, or IPv6 first-hop security settings that drop Hop-by-Hop do affect it
- Virtual environments: virtual switches, container networks, VPNs and tunnels may drop or rewrite extension headers
- Router: some models rate-limit processing of Router Alert packets (RFC 2711 security considerations)

Snooping switches forward at L2, so video may temporarily play even when messages don't reach the router, hiding the symptom. "It plays" doesn't necessarily mean "MLD is correct."

## How to check

Before changing, record the hop limit, presence and value of Router Alert, source, MLD version, joined groups and (S,G).

| Item to check | What to confirm |
| --- | --- |
| Presence of Router Alert | Is type 5, value 0 present in the Hop-by-Hop header? |
| Position of Router Alert | Is Hop-by-Hop immediately after the IPv6 base header? |
| Hop limit | Is it 1 for both queries and reports? |
| Source | Queries link-local; reports link-local or ::? |
| MLD type | 130 and 143, and the SSM record type (INCLUDE/EXCLUDE) |
| Path devices | Aren't firewalls, switches or virtual NICs dropping them? |
| Rollback | Have you recorded the settings and join state before the change? |

1. In Wireshark, follow `icmpv6.type == 130 || icmpv6.type == 143` and read the IPv6 Hop Limit and source
2. In the packet details, open "IPv6 Hop-by-Hop Option: Router Alert" and check that the value is 0 (MLD)
3. With tcpdump, use `tcpdump -i <interface> -n -vv 'ip6 protochain 58'` and check `router alert` and `hlim 1`
4. Device joins: on Windows `netsh interface ipv6 show joins`, on Linux `ip -6 maddr show dev <interface>`
5. On routers, see (S,G) with `show ipv6 mld groups detail`, `show ipv6 mroute`, `show ipv6 pim` and similar (differs by model)
6. Actually play the video and confirm both the join display and playback

If it stops even with Router Alert present, check in order whether the value is 0, whether Hop-by-Hop is first, and whether the firewall log shows drops.

## How to roll back

Revert changes one at a time and note the date and setting values. Delete added firewall rules with the same content, restore switch ACLs or extension header blocking, save, reboot the devices and reconnect devices.

After reverting, capture again and check Router Alert, hop limit 1, the join lists on device and router, and video playback. When you want to isolate whether snooping is the cause, some models have a setting to temporarily flood unknown multicast to all ports. If rate limiting is suspected, check the setting values before reverting.

## Summary

- Router Alert is a Hop-by-Hop option, with value 0 used for MLD
- MLDv2 is sent with a link-local source, hop limit 1, and Router Alert
- Receivers check all three and discard if any is missing
- If a firewall or switch drops Hop-by-Hop, video can stop
- Record values before the change, revert one at a time, then recheck

## References

- IETF "RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6": [Page](https://www.rfc-editor.org/rfc/rfc3810.txt) (checked: 2026-12-14)
- IETF "RFC 2711: IPv6 Router Alert Option": [Page](https://www.rfc-editor.org/rfc/rfc2711.txt) (checked: 2026-12-14)
- IETF "RFC 8200: Internet Protocol, Version 6 (IPv6) Specification": [Page](https://www.rfc-editor.org/rfc/rfc8200.txt) (checked: 2026-12-14)
- IETF "RFC 4604: Using IGMPv3 and MLDv2 for Source-Specific Multicast": [Page](https://www.rfc-editor.org/rfc/rfc4604.txt) (checked: 2026-12-14)
- IETF "RFC 4541: Considerations for IGMP and MLD Snooping Switches": [Page](https://www.rfc-editor.org/rfc/rfc4541.txt) (checked: 2026-12-14)
- IETF "RFC 9098: Operational Implications of IPv6 Packets with Extension Headers": [Page](https://www.rfc-editor.org/rfc/rfc9098.txt) (checked: 2026-12-14)
