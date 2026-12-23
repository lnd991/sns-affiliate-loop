---
layout: post
title: "Checklist for checking the IPv6 MLD robustness variable"
description: "This organizes what the MLD robustness variable means and its default, how to think about it on lossy lines, its relationship with the query interval, the effects of changing it, how to check, and how to restore."
category: network
translation_key: router-ipv6-mld-robustness-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-mld-robustness-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1443.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

In IPv6 multicast, losing just one join or leave message can stop video midway or, conversely, keep unneeded delivery going. The "robustness variable" decides how many times such messages are retransmitted. Here we organize its meaning and default, how to think about it on lossy lines, its relationship with the query interval, the effects of changing it, how to check, and how to roll back. For basic terms, see [the checklist for checking IPv6 MLD](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-checklist/); for the querying role, [the checklist for checking the IPv6 MLD querier](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-querier-checklist/); and for isolating loss causes, [Wi-Fi interference checks](/sns-affiliate-loop/en/2026/12/12/wifi-interference-check-checklist/).

## Items to check

| Item to check | What to confirm |
| --- | --- |
| Isolating the symptom | Is the video glitching or device discovery failing because of MLD loss, or because of interference or insufficient bandwidth? |
| Current values | Did you read "MLD Robustness Variable," "QRV" and similar on the router or devices before the change? |
| Where to configure | Querier (router) side or device side, which interface or VLAN? |
| Query interval | Are you not changing it at the same time? If you do, did you record both values? |
| Rollback | Have you recorded original values and procedure, and can you check the main functions after reverting? |

## What is the robustness variable

In MLD, join/leave messages (state change reports) and the query confirming the last receiver are not sent just once. Assuming loss, the same content is sent several times, and the robustness variable (RV) decides how many. RFC 3810 explains it as "tolerating RV-1 packet losses," and the default is 2. So by default one lost packet is covered by retransmission, but if two are lost in a row, join information may become inconsistent. 0 is forbidden and 1 is not recommended.

## Defaults and related timers

| Item | Default | Meaning |
| --- | --- | --- |
| Robustness variable (RV) | 2 | Basis for retransmission count and wait time |
| Query interval (QI) | 125 s | Interval of general queries |
| Query response interval (QRI) | 10 s | Maximum time over which devices spread their responses |
| Multicast address listening interval (MALI) | RV×QI+QRI (260 s by default) | From the last report until join information disappears |

MALI is the time until the router decides receivers are gone. Raising RV extends it proportionally. The same formula is used for the wait in compatibility mode when an MLDv1 querier is present. Also, the number of queries at startup and the number sent to the last receiver equal RV.

## Thinking on lossy lines

- RV=2 tolerates "one loss." On lines with bursty loss, raising it to about 3 makes sense
- MLD is a control mechanism; it doesn't fix missing video itself
- On Wi-Fi, multicast is sent at low speed without retransmission, and the access point may convert it to unicast. Look at interference and AP settings first
- QRV is 3 bits, maximum 7. Sending 8 or more transmits 0, and receivers treat it as the default 2 (or a static configured value)
- On stable wired links, keep 2. Set 1 only when you have confirmed there is almost no loss

RFC 6636 suggests 2 for resource-constrained or lossy wireless links and 1 for reliable high-capacity wireless links. Raising the number doesn't always improve things; look at the symptom together with the nature of the line.

## Relationship with the query interval

MALI is RV×QI+QRI, so RV and QI multiply together. With QI at 125 s, raising RV from 2 to 3 extends 260 s to 385 s. Raising QI at the same time stretches the wait further. Conversely, shortening QI makes leaves take effect faster but increases query and response traffic. Record clearly whether you changed only one or both.

## Effects of changing

- Raising: more resistant to loss, but leaves take longer to take effect and more retransmissions and specific queries flow
- Lowering: faster leaves, but a single loss more easily wipes out join information
- Periodic general queries aren't retransmitted, so raising RV doesn't increase steady-state traffic
- QRV is carried by the querier in queries, and other routers follow it. Devices act on their own configured values

## How to check

1. Look at the current value in the router admin screen, or on Linux with `sysctl net.ipv6.conf.<interface>.mld_qrv` (default 2).
2. In Wireshark, follow `icmpv6.type == 130` and see whether the QRV field matches the configured value.
3. Stop video or other reception, and measure the time until join information disappears from `ip -6 maddr show` or the switch group list. It takes up to 260 seconds by default.
4. Try video, printer discovery and meeting apps one by one.

## How to roll back

Record the values before the change, target interfaces or VLANs, and the date. If a problem appears, revert changes one at a time, starting by putting RV back to 2. If you also changed QI, revert both. Save, reboot the devices, reconnect devices, and then recheck IPv6 address acquisition, `ping -6 ff02::1%<interface>` and the main functions.

## Summary

- The robustness variable decides MLD's retransmission count and wait time, with default 2 tolerating "one loss"
- MALI is RV×QI+QRI, and raising it delays how fast leaves take effect
- On lossy lines consider about 3, but MLD is control traffic and doesn't fix missing video
- QRV is at most 7, and 8 or more is sent as 0
- Record values before the change, revert one at a time, and recheck the main functions

## References

- IETF "RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6": [Page](https://datatracker.ietf.org/doc/rfc3810/) (checked: 2026-12-13)
- IETF "RFC 6636: Tuning the Behavior of the Internet Group Management Protocol (IGMP) and Multicast Listener Discovery (MLD) for Routers in Mobile and Wireless Networks": [Page](https://datatracker.ietf.org/doc/rfc6636/) (checked: 2026-12-13)
- Linux Kernel "IP Sysctl": [Page](https://www.kernel.org/doc/html/latest/networking/ip-sysctl.html) (checked: 2026-12-13)
