---
layout: post
title: "Checklist for checking the MLDv2 robustness variable and SSM state retention"
description: "This organizes what the MLDv2 robustness variable means and its default of 2, its relationship with QRV, retransmission intervals, how long SSM state is retained, cautions when changing it, checking steps, and how to roll back."
category: network
translation_key: router-ipv6-mld-ssm-robustness-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-mld-ssm-robustness-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50056-router-ipv6-mld-ssm-robustness-checklist.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Symptoms like the previous video lingering after switching SSM channels, or playback stopping after a single lost packet, can be related to the MLDv2 robustness variable (RV). RV is the basis for retransmission counts and also enters the timer formula for state retention, so it directly affects the lifetime of SSM (S,G) entries. For SSM basics, see [checking MLDv2 SSM](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-checklist/); for source-specific queries, [MLDv2 queries and SSM](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-query-checklist/); for RV alone, [checking the MLD robustness variable](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-robustness-checklist/); and for terms, [checking IPv6 MLD](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-checklist/); reading them together makes the connections clear.

## What is the robustness variable

MLDv2 doesn't send join/leave reports or specific queries just once; it sends them several times assuming loss. The basis for that count is RV. RFC 3810 explains it as "tolerating RV-1 packet losses," and the default is 2. By default one lost packet is covered by retransmission, but two in a row cause state mismatch. 0 is forbidden and 1 is not recommended.

## Defaults and related timers

| Item | Default | Meaning |
| --- | --- | --- |
| Robustness variable (RV) | 2 | Basis for retransmission count and wait time |
| Query interval (QI) | 125 s | Interval of periodic general queries |
| Query response interval (QRI) | 10 s | Maximum time over which devices spread responses |
| Multicast address listening interval (MALI) | RV×QI+QRI (260 s) | From when reports stop until state disappears |
| Last listener query interval (LLQI) | 1 s | Retransmission interval of specific queries |
| Last listener timeout | RV×LLQI (2 s) | Until state is dropped if there is no response |

Retransmission intervals are not uniform. Periodic general queries go once every 125 seconds and aren't retransmitted, but at startup RV queries are sent at QI/4 intervals, and group-specific and source-specific queries are sent RV times at 1-second intervals. Raising RV mainly affects the latter, while MALI is affected by multiplication with QI.

## Relationship with QRV

Queries carry QRV in 3 bits to convey the querier's RV. Values are 0-7; 0 means "unspecified," and receivers use the default 2 or their own configured value. 8 or more can't be expressed and is sent as 0. QRV is for synchronization between queriers, and which one devices use depends on the implementation. For responses to SSM source-specific queries, record QRV and the device's own RV separately.

## How long SSM state is retained

Routers and switches keep state and a timer per (S,G), refreshed each time a report arrives. When reports stop, it disappears after MALI (260 s by default), and if there is no response to the last listener query it is dropped after RV×LLQI (2 s by default).

- Raising RV: more resistant to loss, but (S,G) remains after a leave and the previous channel keeps flowing, making switching feel slow
- Lowering RV: faster leaves, but a single lost report makes (S,G) disappear and forwarding can stop even while playing
- Mixed-in MLDv1 querier: compatibility mode stops carrying source lists, and SSM is effectively treated as ASM

## Cautions when changing

- One change at a time. Changing RV and QI together makes it unclear which had an effect
- On stable wired links, keep 2. On lossy wireless, consider about 3, and use 1 only when you've confirmed there is almost no loss
- QRV is at most 7. Setting 8 or more sends 0
- Record whether it's the querier or device side, and the interface or VLAN
- Combining with fast leave or snooping changes the effect. MLD is control traffic and doesn't fix missing video itself

## How to check

1. Read the current values before changing: the router admin screen, or on Linux `sysctl net.ipv6.conf.<interface>.mld_qrv` (default 2), and record QI and LLQI too
2. In Wireshark, follow `icmpv6.type == 130` and read QRV, QQIC and the maximum response code. With `icmpv6.type == 143`, look at report types and source lists
3. Stop video and measure the time until join information disappears, via `ip -6 maddr show`, `/proc/net/igmp6` or the router's `show ipv6 mld groups` equivalent
4. Try SSM channel switching and leaving one at a time, and isolate whether slow switching or mid-playback stopping happens

## How to roll back

Record RV, QI, QRV, the target interface and the date from before the change. If a problem appears, revert one at a time: first RV to 2, then QI. Save, reboot, reconnect devices, and recheck IPv6 address acquisition, `ping -6 ff02::1%<interface>`, joined groups, playback and switching. Capturing again and checking QRV and (S,G) back to normal helps prevent recurrence.

## Summary

- The robustness variable is the basis for retransmissions and timers; default 2, 0 forbidden, 1 discouraged
- MALI is RV×QI+QRI (260 s by default); last-listener is RV×LLQI (2 s by default)
- Periodic general queries aren't retransmitted; retransmission applies at startup and to specific queries
- QRV is 0-7, with 0 unspecified and 8 or more sent as 0
- Raising RV delays SSM leaves; lowering it makes (S,G) vanish after one loss
- Record values before the change, revert one at a time, and recheck playback and switching

## References

- IETF "RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6": [Page](https://datatracker.ietf.org/doc/rfc3810/) (checked: 2026-12-13)
- IETF "RFC 4604: Using IGMPv3 and MLDv2 for Source-Specific Multicast": [Page](https://datatracker.ietf.org/doc/rfc4604/) (checked: 2026-12-13)
- IETF "RFC 4607: Source-Specific Multicast for IP": [Page](https://datatracker.ietf.org/doc/rfc4607/) (checked: 2026-12-13)
- IETF "RFC 6636: Tuning the Behavior of IGMP and MLD for Routers in Mobile and Wireless Networks": [Page](https://datatracker.ietf.org/doc/rfc6636/) (checked: 2026-12-13)
- Linux Kernel "IP Sysctl": [Page](https://www.kernel.org/doc/html/latest/networking/ip-sysctl.html) (checked: 2026-12-13)
