---
layout: post
title: "Cautions when using ping to test connectivity in MLDv2 SSM"
description: "Why ping is easy to misjudge as a connectivity test in MLDv2 SSM, how to specify the source, interface and zone ID, sending to ff3x::/32, checks when no reply comes back, and points to note when reverting settings."
category: network
translation_key: router-ipv6-mld-ssm-ssm-ping-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-mld-ssm-ssm-ping-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50135-router-ipv6-mld-ssm-ssm-ping-checklist.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When you use `ping` to verify SSM (Source-Specific Multicast), it is easy to jump to "a reply means it arrives" and "no reply means it is broken." But ping does not create the receiving application's (S,G) join, and ICMPv6 errors are rarely returned for multicast destinations, so ping is only a supplementary connectivity check. Reading this together with [the MLDv2 SSM checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-checklist/), [the IPv6 multicast routing check](/sns-affiliate-loop/en/2026/12/12/router-ipv6-multicast-routing-checklist/), and [the IPv6 MLD checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-checklist/) will help connect the pieces.

## ping is not an SSM reception check

`ping ff3x::1234` only sends an Echo Request to the group; it does not create (S,G) state on the receiving side.

- ping normally does not issue a join like a receiving application, so no MLD report is generated and snooping switches may drop it
- In RFC 4443, an Echo Reply to a multicast Echo Request is a SHOULD: some implementations reply and others do not, depending on implementation and settings. Even when they reply, multiple hosts may answer, producing `DUP!`
- ICMPv6 errors for multicast destinations are in principle not generated (except for Packet Too Big and Parameter Problem). Not getting "Destination unreachable" is not necessarily abnormal
- Replies come from the unicast address of the interface that received the request. If there is no route back to the sender, the reply does not arrive

## ping with a specified source

In SSM, S is the source that the receiver joined. When a host has multiple addresses such as link-local, global and temporary (privacy) addresses, the source ping chooses may not match S.

```text
# Linux (-I can specify either an interface name or a source address)
ping -6 -I eth0 ff32::1234
ping -6 -I fe80::1111%eth0 ff32::1234

# Windows (-S is the source address, %12 is the interface number)
ping -6 -S fe80::1111 ff32::1234%12
```

- How you specify the source differs by OS: Linux uses `-I` and Windows uses `-S`. Option meanings differ per OS, so the same letter does not always mean the same thing
- For a link-local destination, using a link-local source on the same interface is the reliable choice
- Specifying an unassigned address or one on another interface prevents sending

## Sending to ff3x::/32

The IPv6 SSM range is `ff3x::/32` (x is the scope). `ff32::/32` corresponds to link-local and `ff3e::/32` to global. `ff02::` (all nodes, etc.) is not for SSM.

- The scope determines reach. `ff32::` does not cross routers
- Global scope needs a PIM-SSM (S,G) route and RPF
- Even if ping works, it is not proof that SSM forwarding works

## Why no reply comes back

| Check item | Common cause |
| --- | --- |
| Join state | The receiving application has not joined (S,G) (no MLD report) |
| Switch | Dropped by MLD snooping |
| Router | No mroute, not PIM-SSM, or RPF failing |
| Source | S differs from the actual source |
| Specification | Wrong interface or zone ID |
| Filter | A firewall drops ICMPv6 Echo or MLD |
| Host | Configured not to respond to multicast Echo |
| Return path | Cannot get back to the reply destination (the source) |

## Specifying the interface

- Linux: `-I eth0`, or append a zone ID to the address as in `fe80::1%eth0` (`%eth0` alone cannot specify the interface)
- Windows: a numeric index such as `%12`. Check the Idx in `netsh interface ipv6 show interfaces`, or with PowerShell `Get-NetIPInterface -AddressFamily IPv6`
- macOS: `-I en0`
- Interface names and numbers vary by environment. Source specification differs by OS (Linux `-I`, Windows `-S`), so note that the same option letter can mean different things

## Locale and zone ID

- Zone ID numbers differ per host. Pasting `%12` from another PC may point to a different interface
- Indexes change as VPNs and adapters are added or removed
- In cmd, `%` is expanded. Use `%%` in batch files and quotes in PowerShell
- ping output changes with the language setting. Rather than grepping for the English "Reply from", judge by exit code or timeout (timeout is `-W` on Linux and `-w` on Windows). `-n` disables reverse lookup on Linux but specifies the number of sends on Windows, so note that meanings differ per OS

## How to check

Before changing anything, record the interface, S, G, the MLD version, the PIM mode, and any temporary firewall changes.

1. Send unicast pings to S and to the receiving host to confirm basic connectivity
2. Start the receiving application so it joins (S,G), and confirm the join with Wireshark `icmpv6.type == 143`, `ip -6 maddr show` and `netsh interface ipv6 show joins`
3. Use commands equivalent to `show ipv6 mroute`, `show ipv6 pim` and `show ipv6 rpf <S>` to see the (S,G) and the route to S
4. Send ping specifying the matching S and interface
5. Capture `icmpv6.type == 128 || icmpv6.type == 129` and `ipv6.dst` at both ends and check the actual S and G
6. Finally, confirm with actual multicast reception (video or a test send/receive)

## How to revert

Restore the temporarily opened firewall, the added addresses and the test joins.

- Stop the test receiver and confirm with `ip -6 maddr show` or similar that the join is gone
- Restore the MLD version, SSM range, PIM mode, hop limit and so on to the recorded values and save
- Restart the device and recheck IPv6 address acquisition, joined groups and actual reception
- Do not leave ICMPv6 or MLD open

## Summary

- ping does not create an (S,G) join, so it is not an SSM reception check
- A reply to multicast Echo is a SHOULD; no reply alone is not proof of a fault
- Match the source, interface and zone ID to S, and keep the `ff3x::/32` scope in mind
- When there is no reply, check the join, snooping, mroute, RPF, filters and return path separately
- Record the values before changes, always revert temporary changes, then recheck

## References

- IETF "RFC 4443: Internet Control Message Protocol (ICMPv6) for the Internet Protocol Version 6 (IPv6) Specification": [Page](https://datatracker.ietf.org/doc/rfc4443/) (checked: 2026-12-13)
- IETF "RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6": [Page](https://datatracker.ietf.org/doc/rfc3810/) (checked: 2026-12-13)
- IETF "RFC 4604: Using Internet Group Management Protocol Version 3 (IGMPv3) and Multicast Listener Discovery Protocol Version 2 (MLDv2) for Source-Specific Multicast": [Page](https://datatracker.ietf.org/doc/rfc4604/) (checked: 2026-12-13)
- IETF "RFC 4007: IPv6 Scoped Address Architecture": [Page](https://datatracker.ietf.org/doc/rfc4007/) (checked: 2026-12-13)
- IETF "RFC 6724: Default Address Selection for Internet Protocol Version 6 (IPv6)": [Page](https://datatracker.ietf.org/doc/rfc6724/) (checked: 2026-12-13)
