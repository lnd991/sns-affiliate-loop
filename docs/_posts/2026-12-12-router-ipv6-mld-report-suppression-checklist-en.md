---
layout: post
title: "Checklist for checking IPv6 MLD report suppression"
description: "This organizes how MLD report suppression works, when reports are suppressed, behavior when a querier is present, when you want to disable it, how to check, and how to restore."
category: network
translation_key: router-ipv6-mld-report-suppression-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-mld-report-suppression-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-9035.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

In IPv6 multicast, when several devices receive the same group, identical reports overlap on the link. MLDv1 has "report suppression," where a device that hears someone else's report cancels its own. Suppression reduces waste for routers, but it can be a poor fit for snooping or per-device tracking. Here we organize how it works, when it applies, behavior with a querier present, when you want it disabled, how to check, and how to roll back. For basic terms, see [the checklist for checking IPv6 MLD](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-checklist/); for the querying role, [the checklist for checking the IPv6 MLD querier](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-querier-checklist/); and for the switch side, [the checklist before enabling IPv6 MLD snooping](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-snooping-checklist/).

## Items to check

| Item to check | What to confirm |
| --- | --- |
| MLD version | Are the querier and devices MLDv1 or MLDv2? Suppression applies with v1 |
| Presence of snooping | Is suppression preventing ports from being recognized as joined? |
| Suppression setting | Do the switch or devices have an enable/disable item for suppression? |
| How participants appear | Do all devices receiving the same group appear in the table? |
| Record and rollback | Have you recorded the values before the change, and can you check reception after reverting? |

## What is report suppression

An MLDv1 device that receives a Query sets a random wait timer per group, and sends a report (ICMPv6 type 131) when it expires. If, while waiting, another device on the same link sends a report for the same group, it stops its timer and doesn't send. That is report suppression (RFC 2710). The router only needs to know "is there at least one receiver for this group," so reports across the link are consolidated. In MLDv2 (type 143), host-side suppression was abolished and each device sends its own state (RFC 3810 Appendix A.2).

## Conditions for suppression

- On the same interface and the same link (segment)
- About to receive the same multicast group
- Another device's report arrives while your report timer is running
- Operating as MLDv1 (querier is v1, or the device is in v1 compatibility mode)
- Done at leave time may also be omitted if the preceding report was suppressed (can be disabled depending on implementation; enabled by default in RFC 2710)

When an MLDv2 device shares a link with MLDv1 devices, it may suppress its report upon a v1 report (RFC 3810 8.2.2). Conversely, in a v2-only environment, suppression doesn't occur.

## Behavior when a querier is present

The querier sends a general Query about every 125 seconds by default, and devices spread their responses over up to 10 seconds. With an MLDv1 querier, devices run in v1 compatibility mode, so suppression applies. With an MLDv2 querier, devices respond with v2 and host-side suppression doesn't occur. Without a querier there are no periodic Queries, only the unsolicited reports at join time. Even if suppression reduces reports, routers can keep delivering as long as they know of one receiver, but snooping switches want to know per port, so devices on other ports may not make it into the table.

## When you want to disable suppression

- You use MLD snooping and devices receiving the same group are split across multiple ports
- You want to track per-device join status (fast leave, auditing, billing and so on)
- You want to isolate why delivery stops for only some devices
- Your layout has bridges or wireless segments (RFC 3810 explains that snooping switches may not forward MLD messages across segments)

If the switch admin screen has a "Report Suppression" item, consider disabling it only while you use snooping. On the device side, the basic approach is to stay on v2 rather than forcing v1.

## How to check

1. In Wireshark, follow `icmpv6.type == 130` and see whether Queries are v1 or v2 (v2 has QRV and QQIC fields).
2. Follow reports and Done with `icmpv6.type == 131 || icmpv6.type == 143 || icmpv6.type == 132`.
3. Prepare two devices receiving the same group and compare whether both send reports. If only one does, suppression is at work.
4. In the switch's group list, see whether both devices' ports appear as participants.
5. On devices, check joined groups with `netsh interface ipv6 show joins` on Windows or `ip -6 maddr show` on Linux.
6. Try actual reception one by one: video playback, meeting apps and so on.

## How to roll back

Record the snooping, suppression, querier, target VLANs and device MLD versions before the change. If a problem appears, note the date, time and values, and revert one change at a time. Save, reboot the devices, reconnect devices, and then recheck IPv6 address acquisition, `ping -6 ff02::1%<interface>`, reports in Wireshark, and reception in the main functions.

## Summary

- Report suppression reduces duplicate MLDv1 reports: a device stops sending when it hears another report for the same group
- MLDv2 abolished host-side suppression, which remains only in v1 compatibility
- The querier's version changes devices' operating mode
- It fits poorly with snooping and per-device tracking; disable it in settings if needed
- Record values before the change, revert one at a time, and recheck reception

## References

- IETF "RFC 2710: Multicast Listener Discovery (MLD) for IPv6": [Page](https://datatracker.ietf.org/doc/rfc2710/) (checked: 2026-12-13)
- IETF "RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6": [Page](https://datatracker.ietf.org/doc/rfc3810/) (checked: 2026-12-13)
- IETF "RFC 4541: Considerations for IGMP and MLD Snooping Switches": [Page](https://datatracker.ietf.org/doc/rfc4541/) (checked: 2026-12-13)
