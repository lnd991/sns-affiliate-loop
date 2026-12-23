---
layout: post
title: "Checklist for checking IPsec transport mode over IPv6"
description: "When using IPsec transport mode over IPv6, this organizes in order the difference between AH and ESP, the relationship between IKEv2, policies and SAs, which ICMPv6 to allow, check commands, and how to roll back."
category: network
translation_key: router-ipv6-ipsec-transport-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-ipsec-transport-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1371.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Transport mode is a scheme that protects communication between two devices (host to host): the original IPv6 header remains, and an AH or ESP header is inserted before upper-layer protocols such as TCP, UDP and ICMPv6. Tunnel mode, which wraps the whole packet in a new header, is what site-to-site VPNs use. For general preparation before configuring, see [checks before using IPsec over IPv6](/sns-affiliate-loop/en/2026/12/12/router-ipv6-ipsec-checklist/); for narrowing ICMPv6, [checks before changing the IPv6 ICMP filter](/sns-affiliate-loop/en/2026/12/12/router-ipv6-icmp-filter-checklist/); and for whole-home policy, [the checklist to confirm before introducing home network security settings](/sns-affiliate-loop/en/2026/12/12/home-network-security-checklist/).

## The difference between AH and ESP

| Item | AH (protocol number 51) | ESP (protocol number 50) |
| --- | --- | --- |
| What it protects | Authentication and integrity. No encryption | Encryption. Can be combined with authentication |
| Scope | Besides the payload, the immutable parts of the IPv6 header are authenticated | Mainly the payload (in transport mode, the upper-layer protocol and below) |
| Compatibility with NAT | It authenticates including addresses, so it doesn't get along with NAT traversal | Can sometimes traverse with NAT-T (UDP 4500) |
| When it fits | Limited uses prioritizing tamper detection only | Ordinary encrypted communication |

When in doubt, make ESP the default, and consider AH only when the agreement with the peer and the need are clear. Some setups use both at once, but that doubles processing, so check first whether you really need it.

## The relationship between IKEv2, policies and SAs

- IKEv2 is the control communication that performs key exchange and creates SAs. It uses UDP 500, and behind NAT also UDP 4500.
- A policy (SPD) decides "which communication to protect" by source and destination address, upper protocol, port and direction.
- An SA (SAD) holds the actually established keys, SPI and algorithms.

Even if traffic matches a policy, it isn't protected without an SA; conversely, even with an SA, traffic outside the policy conditions (for example, ICMPv6 not included) is not covered. Treat "negotiation succeeded" and "the intended communication was protected" as different things, and check both.

## ICMPv6 to allow

If you block ICMPv6, communication won't work even before name resolution. At minimum, check the following types.

- Neighbor solicitation/advertisement (135/136), router solicitation/advertisement (133/134): needed for address resolution and routing information
- Packet Too Big (2): needed for path MTU discovery. Blocking it can hang connections with large packets
- Destination Unreachable (1), Time Exceeded (3): notification of failure reasons
- Echo request/reply (128/129): for checking operation

If the policy's default action is "discard traffic that doesn't match," decide whether ICMPv6 is protected or bypassed. Leaving this vague produces the symptom "only the peer that should connect gets cut off."

## Check commands

- Linux: `ip -6 xfrm state` and `ip -6 xfrm policy` show SAs and policies; watch whether the byte counters increase. Check reachability with `ping -6`, and whether AH/ESP is visible with `tcpdump` or Wireshark.
- Windows: `Get-NetIPsecRule`, `Get-NetIPsecMainModeSA`, `Get-NetIPsecQuickModeSA` show settings and SAs. For reachability, use something that can specify IPv6 explicitly, such as `ping -6`.
- Router: screen names differ by model, but read the IKE/SA state, send/receive counters, and policy direction (outbound/inbound) the same way.

If counters increase in only one direction, suspect the peer's policy or route, or a missing firewall allowance.

## How to roll back

- Save the settings before the change, and prepare a way to connect directly to the unit rather than relying only on remote access. An IPsec misconfiguration can cut off access to the admin screen itself.
- Example on Linux: `ip -6 xfrm policy flush`, `ip -6 xfrm state flush`. This deletes all IPv6 IPsec, so check that nothing else uses it before running.
- Example on Windows: `Remove-NetIPsecRule` (or `Set-NetIPsecRule -Enabled No`).
- Router: restore the saved settings or return to the state before configuring and reboot.
- After rolling back, use the same commands to check that NDP works, `ping -6` succeeds, and the policy and SA are gone.

## Summary

- In transport mode the original IPv6 header remains, and AH or ESP is inserted before the upper-layer protocol
- If encryption is the goal, use ESP by default; choose AH only after checking NAT compatibility and necessity
- Check both policy and SA, and don't block ICMPv6 (NDP, Packet Too Big, Echo)
- Keep settings and a way to operate locally before the change, and check the state with the same commands after rolling back

## References

- RFC 8200 "Internet Protocol, Version 6 (IPv6) Specification": [Page](https://www.rfc-editor.org/rfc/rfc8200) (checked: 2026-12-13)
- RFC 4301 "Security Architecture for the Internet Protocol": [Page](https://www.rfc-editor.org/rfc/rfc4301) (checked: 2026-12-13)
- RFC 4302 "IP Authentication Header": [Page](https://www.rfc-editor.org/rfc/rfc4302) (checked: 2026-12-13)
- RFC 4303 "IP Encapsulating Security Payload (ESP)": [Page](https://www.rfc-editor.org/rfc/rfc4303) (checked: 2026-12-13)
- RFC 7296 "Internet Key Exchange Protocol Version 2 (IKEv2)": [Page](https://www.rfc-editor.org/rfc/rfc7296) (checked: 2026-12-13)
- RFC 4443 "ICMPv6 for IPv6 Specification": [Page](https://www.rfc-editor.org/rfc/rfc4443) (checked: 2026-12-13)
