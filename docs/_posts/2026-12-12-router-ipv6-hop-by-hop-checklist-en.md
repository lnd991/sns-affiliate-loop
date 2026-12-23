---
layout: post
title: "Checklist for checking IPv6 Hop-by-Hop options"
description: "This organizes the role of IPv6 Hop-by-Hop options, when Router Alert is required, jumbo payloads, what happens when they are blocked, and how to check and roll back."
category: network
translation_key: router-ipv6-hop-by-hop-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-hop-by-hop-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1363.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

Even on a home LAN, firewalls sometimes "block all at once" IPv6 extension headers. The one that comes first is the Hop-by-Hop option. It rarely appears in ordinary web browsing, but some mechanisms such as multicast depend on it. Before changing settings, also see [the checklist for checking the IPv6 hop limit](/sns-affiliate-loop/en/2026/12/12/router-ipv6-hop-limit-checklist/) for path considerations, [the checklist for checking IPv6 ICMP filtering](/sns-affiliate-loop/en/2026/12/12/router-ipv6-icmp-filter-checklist/) for ICMPv6 handling, and [the checklist for checking the IPv6 flow label](/sns-affiliate-loop/en/2026/12/12/router-ipv6-flow-label-checklist/) for another header field.

## Items to check

| Item to check | What to confirm |
| --- | --- |
| Presence of Hop-by-Hop | Is the firewall or device blocking extension headers all at once? Is there communication that needs Next Header value 0 to pass? |
| Router Alert | Does communication with Router Alert, such as MLD, pass? Does blocking it affect multicast joins? |
| Jumbo Payload | Is this an environment that handles packets over 65,575 bytes? Do you understand there is no use for it at normal MTU? |
| Impact of blocking | Does it stop multicast such as MLD, address autoconfiguration, the default route, or IPTV? |
| Check commands | Can you see actual traffic with tcpdump, Wireshark, `ip -6 maddr show`, logs or counters? |
| Rollback | Have you recorded the settings before the change, and can you check multicast and ordinary web browsing after reverting? |

### What is the Hop-by-Hop option?

IPv6 can place extension headers after the base header. Hop-by-Hop is indicated by Next Header value 0 and must always come immediately after the IPv6 header (RFC 8200). Other extension headers are processed only by the destination, but Hop-by-Hop is something each router along the path examines. However, RFC 8200 notes that for now only explicitly configured nodes need to process it. Its contents are TLV-format options, and for unknown types the top two bits decide whether to "skip," "discard," or "return an ICMPv6 Parameter Problem and discard."

### When Router Alert (RA) is required

Router Alert is a Hop-by-Hop option with type number 5 and length 2 that tells routers along the way to "look closely at the contents." Only one can be placed in a single Hop-by-Hop header (RFC 2711). Its best-known user is MLD (managing multicast reception). MLDv2 messages are sent with Hop Limit 1 and a Router Alert in the Hop-by-Hop header, and the receiver discards messages without Router Alert (RFC 3810). In other words, blocking Hop-by-Hop stops MLD. Checking MLD itself is covered in [the IPv6 MLD check checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-checklist/).

Note that Router Advertisement is a different mechanism using Hop Limit 255 and has nothing to do with the Hop-by-Hop header (RFC 4861). Check the context to see which one the abbreviation "RA" refers to.

### Jumbo payload

The Jumbo Payload option (type number 0xC2) is for sending packets over 65,535 bytes, which the 16-bit Payload Length can't express. When used, Payload Length is set to 0, and it is limited to environments where the link MTU exceeds 65,575 bytes (RFC 2675). Home lines have an MTU of roughly 1,500–9,000 bytes, so normally it has no use. This type has its top two bits set to 11, so nodes that don't understand it discard the packet.

### What happens when you block it

It has been measured that packets with extension headers are dropped at a certain rate even on the internet (RFC 7872). The operational reasons and impact are organized in RFC 9098. If your home firewall blocks them, MLD is affected first. In environments with switch MLD snooping enabled, if MLD doesn't arrive, multicast (including ff02::1, where router advertisements arrive) doesn't arrive either, which can affect address autoconfiguration and the default route. The same applies to multicast delivery such as IPTV. Web browsing and mail don't attach Hop-by-Hop, so they are barely affected. Blocking jumbo payloads only hurts special environments that handle packets over 65 KB.

### How to check

Seeing actual packets is the surest way. On Linux use `tcpdump -ni eth0 -vv 'ip6 protochain 0'`, on macOS `tcpdump -ni en0 -vv 'ip6[6] == 0'` (Hop-by-Hop is always first, so Next Header value 0 catches it). In Wireshark, use display filters `ipv6.nxt == 0` or `ipv6.hopopts`. Since few local communications attach Hop-by-Hop, capturing MLD when a device joins a multicast group is easy. `ip -6 maddr show` also shows membership. In router or firewall logs, look for discards for extension headers or hop-by-hop. On Linux, error counters in `nstat -6` or `/proc/net/snmp6` are also clues, but item names change with kernel versions, so compare increases one by one.

### How to roll back

To undo blocking, delete the rule you added. With ip6tables, for `ip6tables -A INPUT -m hbh -j DROP` use `ip6tables -D INPUT -m hbh -j DROP`; with nftables, delete the `ip6 nexthdr 0 drop` line. If you blocked "IPv6 extension headers" all at once in the router admin screen, restore that item and save/apply. Some settings disappear on reboot and others persist, so temporary rules may also revert on reboot. After reverting, check with `ip -6 maddr show` whether multicast groups re-register, with `ip -6 route` whether the default route returns, and with IPv6 traffic and the earlier tcpdump. If you see no change, wait a few minutes or bring the device interface down and up once.

## Summary

- Hop-by-Hop is the extension header right after the IPv6 header, and each router along the path processes it. For now only explicitly configured nodes need to process it
- Router Alert is required for MLD. Blocking it stops multicast registration and, depending on the environment, can affect receiving router advertisements
- Jumbo payload is for environments with an MTU over 65,575 bytes and is unnecessary at home. To undo blocking, delete the added rule and check MLD, the default route and connectivity

## References

- IETF "RFC 8200 IPv6 Specification": [RFC 8200](https://www.rfc-editor.org/rfc/rfc8200.txt) (checked: 2026-12-13)
- IETF "RFC 2675 IPv6 Jumbograms": [RFC 2675](https://www.rfc-editor.org/rfc/rfc2675.txt) (checked: 2026-12-13)
- IETF "RFC 2711 IPv6 Router Alert Option": [RFC 2711](https://www.rfc-editor.org/rfc/rfc2711.txt) (checked: 2026-12-13)
- IETF "RFC 3810 Multicast Listener Discovery Version 2 (MLDv2) for IPv6": [RFC 3810](https://www.rfc-editor.org/rfc/rfc3810.txt) (checked: 2026-12-13)
- IETF "RFC 4861 Neighbor Discovery for IP version 6 (IPv6)": [RFC 4861](https://www.rfc-editor.org/rfc/rfc4861.txt) (checked: 2026-12-13)
- IETF "RFC 7872 Observations on the Dropping of Packets with IPv6 Extension Headers in the Real World": [RFC 7872](https://www.rfc-editor.org/rfc/rfc7872.txt) (checked: 2026-12-13)
- IETF "RFC 9098 Operational Implications of IPv6 Packets with Extension Headers": [RFC 9098](https://www.rfc-editor.org/rfc/rfc9098.txt) (checked: 2026-12-13)
