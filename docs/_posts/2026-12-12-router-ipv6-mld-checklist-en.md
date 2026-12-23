---
layout: post
title: "Checklist for checking IPv6 MLD"
description: "This organizes MLD's role in IPv6 multicast control and the impact of snooping, and covers pre-configuration checks, post-configuration checks, and how to roll back."
category: network
translation_key: router-ipv6-mld-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-mld-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1037.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

In IPv6, multicast is also used for address resolution, router discovery and DHCPv6 exchanges. MLD (Multicast Listener Discovery) is the mechanism by which devices tell routers and switches "I want to receive this group," and corresponds to IGMP in IPv4. Enabling MLD snooping makes switches forward multicast only to the necessary ports, but a misconfiguration can break IPv6 itself. For the IPv4-side thinking, see [IGMP snooping checks](/sns-affiliate-loop/en/2026/12/12/router-igmp-snooping-checklist/); for router advertisement settings, [IPv6 router advertisement checks](/sns-affiliate-loop/en/2026/12/12/router-ipv6-radvd-checklist/); and for wired device layout, [network switch selection](/sns-affiliate-loop/en/2026/12/12/network-switch-selection-checklist/).

In IPv6 neighbor discovery (NDP), ff02::1 (all nodes), ff02::2 (all routers), solicited-node addresses and so on are used constantly. If snooping misses these join reports, even devices on the same segment stop getting responses. On the other hand, without snooping a switch floods IPv6 multicast to all ports, wasting bandwidth and Wi-Fi airtime in environments with lots of video delivery or device discovery.

## Checks before you start

Before changing settings, check the following items in order.

| Item to check | What to confirm |
| --- | --- |
| Functions that must not stop with IPv6 | Have you listed multicast-dependent functions such as internet access, printer discovery, video delivery and online meetings? |
| Device support | Do the router, switch and access point admin screens have MLD snooping or IPv6 multicast items, and did you check firmware versions? |
| Where to configure | Per VLAN or whole device, at router, switch or access point. Have you decided where to enable it and not configured it twice? |
| Presence of a querier | Is it decided which device sends MLD queries? On a setup where the router can't, is the switch-side querier enabled? |
| Handling of unknown multicast | Are ff02::1, ff02::2, solicited-node addresses and DHCPv6-related groups configured not to be dropped? |
| Rollback | Have you recorded the before-change enabled/disabled state, target VLANs, unknown-group forwarding, and decided how to revert? |

The MLD querier is the role that periodically asks whether receivers still joined. Without it, join information expires, video stops midway, and devices stop being found. If the router can be the querier, enable that; if not, check the switch-side settings. Names and item locations differ by model, so read them against the admin screen help or manual.

## Checks after configuring

After saving, first check whether each device obtained an IPv6 address and whether ping to the router (gateway) works. Next, check joined groups. On Windows `netsh interface ipv6 show joins`, on Linux `ip -6 maddr show` lists the IPv6 multicast addresses a device is receiving. Whether `ping -6 ff02::1%<interface>` to all nodes gets a response is a good indication that neighbor discovery is alive.

Then try one by one the functions that must not stop: video playback, printer and smart appliance discovery, online meetings. If the switch or router admin screen has a group or receiver list, check whether the device you are watching appears as a participant. Displays update after join messages, so even if it looks empty, reconnect the target device and look again. In Wireshark, `icmpv6.type == 130 || icmpv6.type == 131 || icmpv6.type == 132 || icmpv6.type == 143` lets you follow MLD queries and reports.

If a problem appears, revert changes one at a time and note the date and setting values. To restore, put the recorded values back, save, reboot the device, reconnect devices, and then recheck both IPv6 address acquisition and the main functions. On models with a setting to flood unknown multicast to all ports, temporarily enabling it makes it easier to isolate whether snooping misses are the cause.

A related article you can check as well: [the checklist for checking IPv6 MLD proxy](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-proxy-checklist/), [the checklist for checking IPv6 MLD fast leave](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-fast-leave-checklist/), [the checklist for checking IPv6 MLD and duplicate address detection (DAD)](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-dad-checklist/), [the checklist for checking the differences between IPv4 over IPv6 methods](/sns-affiliate-loop/en/2026/12/13/ipv4-over-ipv6-method-checklist/), [the checklist for checking IPsec transport mode over IPv6](/sns-affiliate-loop/en/2026/12/12/router-ipv6-ipsec-transport-checklist/), and [the checklist for checking the MLD snooping forwarding table](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-snooping-table-checklist/).

## Summary

- IPv6 uses multicast even for neighbor discovery and DHCPv6, so treat MLD snooping even more carefully than in IPv4
- Decide in advance where to configure it, whether a querier exists, and how unknown multicast is handled, and list the functions that must not stop
- Change one thing at a time, check devices' joined groups and the main functions, and be able to restore recorded values

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for promoting appropriate telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
