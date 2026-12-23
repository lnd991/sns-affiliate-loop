---
layout: post
title: "Checklist for checking the hop limit of MLDv2 messages"
description: "This covers why MLDv2 queries and reports are sent with hop limit 1, its relationship with Router Alert, what happens when the value differs, how to check in captures, and how to restore settings."
category: network
translation_key: router-ipv6-mld-ssm-hop-limit-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-mld-ssm-hop-limit-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50146-router-ipv6-mld-ssm-hop-limit-checklist.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

Symptoms like multicast video suddenly stopping or devices not appearing in the router's join list can be caused by MLDv2 messages being sent with a hop limit other than 1. MLD overall is covered in [the IPv6 MLD check checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-checklist/), SSM reception in [MLDv2 SSM](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-checklist/), router-side forwarding in [IPv6 multicast routing](/sns-affiliate-loop/en/2026/12/12/router-ipv6-multicast-routing-checklist/), and hop limit basics in [the IPv6 hop limit check](/sns-affiliate-loop/en/2026/12/12/router-ipv6-hop-limit-checklist/).

## What is the hop limit

The hop limit is an 8-bit value in the IPv6 header. It decreases by one each time a router forwards a packet, and the packet is discarded if it is already 0 when received or becomes 0 after decrementing (RFC 8200). It corresponds to IPv4 TTL, but expresses the maximum number of hops rather than remaining time.

MLD destinations are link-local multicast addresses, so they never cross routers anyway. The hop limit is therefore not a value for reaching far away, but one for confining traffic within the link.

## MLD uses hop limit 1

RFC 3810 specifies that all MLDv2 messages be sent with a link-local source, hop limit 1, and the Router Alert option in a Hop-by-Hop header. Receivers check whether the source is a link-local address, the hop limit is 1, and Router Alert is present, and discard the packet if any is missing.

In other words, setting any other value doesn't make it "reach farther"; it gets dropped even on the same link.

## Query vs. report

- Query (ICMPv6 type 130): sent by the router (querier). To all nodes (ff02::1) or the target group. Contains the maximum response code, QRV, QQIC and a source list.
- Report (ICMPv6 type 143): sent by receiving devices. To all MLDv2 routers (ff02::16) or the target group. Contains per-group records (type, mode, sources).
- There are also MLDv1-compatible reports (131) and Done (132).

Queries say "respond with your current state," and reports convey "join state changes or the current state": only the direction differs. Both need hop limit 1 and Router Alert, and the checking approach is the same.

## Router Alert

Router Alert is a kind of Hop-by-Hop option that tells routers "examine the contents even if you are not the destination." MLD destinations are multicast addresses that the router itself isn't necessarily interested in. So hop limit 1 alone isn't enough: without Router Alert, routers may not process the message. Wireshark shows it as "IPv6 Hop-by-Hop Option: Router Alert."

## What happens with a wrong value

- 64 or 128, etc.: discarded by the receiver's checks. If queries are ignored, devices don't respond; if reports are ignored, router-side state expires. As a result, video or SSM reception stops.
- 0: discarded immediately after sending or by a router along the way, and ICMPv6 Time Exceeded may be returned.
- Snooping switches forward at L2, so playback may temporarily work even if the message doesn't reach the router, making the symptom easy to miss.

## How to check

Before changing, record the hop limit, presence of Router Alert, MLD version and joined groups.

| Item to check | What to confirm |
| --- | --- |
| Hop limit | Is it 1 for both queries and reports? |
| Router Alert | Is it present in the Hop-by-Hop header? |
| Source | Is it link-local (reports may use ::)? |
| Join state | Is the same group present on both the device and the router? |

1. In Wireshark, follow `icmpv6.type == 130 || icmpv6.type == 143` and read the IPv6 Hop Limit column and Router Alert
2. With tcpdump, `tcpdump -i <interface> -vv 'icmp6 and (ip6[40] == 130 or ip6[40] == 143)'` shows `hlim 1` and router alert
3. Device joins: on Windows `netsh interface ipv6 show joins`, on Linux `ip -6 maddr show dev <interface>`
4. On routers, check joins with `show ipv6 mld groups detail` and similar (differs by model)
5. If the value differs, suspect firewall or mangle HL/TTL rewriting, VPNs or tunnels, virtualization or container networking, NIC drivers, or security software

## How to roll back

Revert the rewriting mangle rule, tunnel setting, driver or security setting one at a time, save, and reboot the devices. After reconnecting, capture again and check hop limit 1, Router Alert, the join lists on device and router, and video playback. Checking link reachability with `ping -6 ff02::1%<interface>` also makes isolation easier.

Raising the hop limit to see what happens is counterproductive. MLD's correct value is 1, so revert the setting that caused the problem.

## Summary

- MLDv2 queries and reports are sent with a link-local source, hop limit 1, and Router Alert
- Receivers discard messages whose hop limit isn't 1. Raising it doesn't reach farther
- Router Alert is needed so routers examine the contents even for destinations they aren't interested in
- Wrong values mean joins aren't reflected, and video or SSM can stop
- Record the values before the change, revert the cause one setting at a time, and recheck

## References

- IETF "RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6": [Page](https://datatracker.ietf.org/doc/rfc3810/) (checked: 2026-12-13)
- IETF "RFC 8200: Internet Protocol, Version 6 (IPv6) Specification": [Page](https://datatracker.ietf.org/doc/rfc8200/) (checked: 2026-12-13)
- IETF "RFC 2711: IPv6 Router Alert Option": [Page](https://datatracker.ietf.org/doc/rfc2711/) (checked: 2026-12-13)
- IETF "RFC 4604: Using IGMPv3 and MLDv2 for Source-Specific Multicast": [Page](https://datatracker.ietf.org/doc/rfc4604/) (checked: 2026-12-13)
