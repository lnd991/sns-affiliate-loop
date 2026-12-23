---
layout: post
title: "Checklist for verifying the IPv6 MLD version (MLDv1/MLDv2)"
description: "The differences between MLDv1 and MLDv2 used for IPv6 multicast management, compatibility behavior and fallback in mixed environments, querier-host combinations, how to check the version, and how to revert."
category: network
translation_key: router-ipv6-mld-version-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-mld-version-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1398.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

MLD, which manages IPv6 multicast reception, has two versions: MLDv1 (RFC 2710) and MLDv2 (RFC 3810). Home devices often choose automatically and you rarely think about it, but if a router or switch admin screen has an "MLD Version" item, switching it can change video delivery or device discovery. Here we organize the differences, behavior in mixed environments, how to check, and how to revert. For basic terms see [the IPv6 MLD checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-checklist/), for querier settings [the IPv6 MLD querier checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-querier-checklist/), and for the switch side [the checklist before enabling IPv6 MLD snooping](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-snooping-checklist/).

## Differences between MLDv1 and MLDv2

| Item | MLDv1 | MLDv2 |
| --- | --- | --- |
| Specification | RFC 2710 | RFC 3810 |
| Query | ICMPv6 type 130 | Type 130 (same number, extended contents) |
| Report | Type 131 (Report) | Type 143 (Version 2 Report) |
| Leave | Type 132 (Done) | No Done (expressed as "exclude" within a Report) |
| Source specification | Not possible | Possible (supports SSM, receiving only specific sources) |
| Report suppression | Stops its own report on hearing another host's report | No suppression |

MLDv1 is a simple declaration of intent: "I want this group." MLDv2 can record per group "receive this source / do not," so it reduces wasted traffic even as more applications use the same group. MLDv2 is advantageous for delivery with fixed sources, such as streaming or surveillance cameras.

## Compatibility and fallback

Even when both versions are mixed on the same link, communication normally does not stop. The deciding factor is the version of the querier (the device that sends queries).

- An MLDv2 host that receives a query from an MLDv1 querier falls back to MLDv1 compatibility mode for a while and responds with type 131. This wait is computed as "Robustness Variable × Query Interval + Response Interval," about 260 seconds with defaults.
- An MLDv1 host interprets queries from an MLDv2 querier as MLDv1 format and responds.
- An MLDv2 querier works even with MLDv1 hosts present, but v2 features such as SSM cannot be used.

In short, switching everything to v1 means "it works but with fewer features," and even with everything on v2, a single old host keeps compatibility behavior for that host. It is easier to decide if you separate the purpose of changing the version into "isolating a problem" or "wanting a feature."

## Querier and host combinations

| Querier | Host | Approximate behavior |
| --- | --- | --- |
| MLDv2 | MLDv2 | Normal operation. SSM is available |
| MLDv2 | MLDv1 | v1 hosts join with v1 reports. v2-specific features are unavailable |
| MLDv1 | MLDv2 | v2 hosts go into compatibility mode. They act as v1 for about 260 seconds |
| MLDv1 | MLDv1 | The oldest combination. More susceptible to report suppression and Done-based leave |

## Check items

| Check item | What to confirm |
| --- | --- |
| Current version | Router/switch setting values and the type of reports hosts actually send |
| Presence of old hosts | Whether there are devices that only send v1, such as older smart appliances, printers or game consoles |
| Features you want | Whether you plan to use v2-required features such as SSM or video delivery |
| Features that must not break | Whether you listed features to test after the change, such as device discovery, printers or conferencing apps |
| How to revert | Whether you recorded the version settings before the change and the target interfaces/VLANs |

## How to check

1. In the admin screen, check the version (v1 / v2 / auto) in the MLD snooping or querier settings.
2. In Wireshark, follow `icmpv6.type == 130 || icmpv6.type == 131 || icmpv6.type == 132 || icmpv6.type == 143`. If 131 and 132 dominate, it is v1; if 143 dominates, v2.
3. Open a query packet and see whether it is v2 format (whether it has a source list field).
4. On hosts, list joined groups with Windows `netsh interface ipv6 show joins` or Linux `ip -6 maddr show`.
5. Try video playback, printer discovery and conferencing apps one at a time, and confirm they work as before the change.

On Linux, `net.ipv6.conf.<interface>.force_mld_version` can force a version: 0 is automatic, and 1 or 2 fixes it. Change it temporarily only for testing and revert after checking.

## How to revert

Record the version setting before the change (auto / v1 / v2), the target interfaces or VLANs, and the features you checked. If a problem appears, note the date/time and values and revert one change at a time. After saving, restart the device, reconnect the host, and recheck the three points: IPv6 address acquisition, joined groups and key features. Keeping Wireshark captures lets you compare whether report types returned to normal after reverting.

## Summary

- MLDv1 is a simple join declaration; MLDv2 can specify sources and suits SSM
- In mixed environments the querier's version decides; v2 hosts go into compatibility mode for about 260 seconds to match a v1 querier
- Before changing the version setting, sort out whether old hosts exist and which features you want
- Verify actual behavior with Wireshark report types (131, 132, 143) and the host's joined groups
- Record the values before changes, revert one at a time, and recheck key features

## References

- IETF "RFC 2710: Multicast Listener Discovery (MLD) for IPv6": [Page](https://datatracker.ietf.org/doc/rfc2710/) (checked: 2026-12-13)
- IETF "RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6": [Page](https://datatracker.ietf.org/doc/rfc3810/) (checked: 2026-12-13)
- IETF "RFC 4604: Using IGMPv3 and MLDv2 for Source-Specific Multicast": [Page](https://datatracker.ietf.org/doc/rfc4604/) (checked: 2026-12-13)
- IETF "RFC 4541: Considerations for IGMP and MLD Snooping Switches": [Page](https://datatracker.ietf.org/doc/rfc4541/) (checked: 2026-12-13)
