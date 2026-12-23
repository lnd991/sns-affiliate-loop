---
layout: post
title: "Checklist before enabling IGMP snooping"
description: "Before enabling IGMP snooping on a home LAN that uses multicast: how it works, when you need it, where to configure it, the impact of enabling, checks afterward, and how to revert."
category: network
translation_key: router-igmp-snooping-checklist
lang: en
permalink: /en/2026/12/12/router-igmp-snooping-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-971.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

Multicast is communication that delivers from one sender to several devices at once, such as video streaming or device discovery. IGMP snooping is a feature where the switch listens for messages indicating who wants to receive and sends multicast only to the necessary ports. Enabling it blindly can actually make devices undiscoverable, so write out the scope of impact before changing anything. For entering the router settings screen, see [Router admin settings checks](/sns-affiliate-loop/en/2026/12/12/router-admin-settings-checklist/); for traffic priority, see the [Wi-Fi QoS settings checks](/sns-affiliate-loop/en/2026/12/12/wifi-qos-setting-checklist/); and for your wired device layout, see [Network switch selection](/sns-affiliate-loop/en/2026/12/12/network-switch-selection-checklist/).

Without snooping, multicast is often treated much like broadcast by switches and replicated to all ports. With many receivers that wastes bandwidth and adds Wi-Fi latency. When enabled, the switch watches the join/leave messages devices send and narrows the forwarding destinations. It tends to help in setups that constantly receive video or watch in several rooms at once, while other functions you don't usually notice also depend on multicast, such as printer discovery or smart home appliance control.

## Checks before you start

Before enabling it, check the following items in order.

| Item | What to check |
| --- | --- |
| What multicast is used for | Have you written out which uses rely on it (video streaming, NAS playback, device discovery) and which would hurt if they stopped? |
| Device support | Do the switch, router and access point admin screens have an IGMP snooping item, and did you check the firmware version? |
| Where to configure | Have you decided whether to enable it per switch VLAN, on the router, or on the access point, and are you not configuring it twice? |
| Querier presence | In a setup with no multicast router, have you decided who emits the IGMP querier? |
| Impact of enabling | Have you listed the functions likely to be affected: printer discovery, smart appliances, video playback, meeting apps? |
| How to revert | Have you recorded the enabled/disabled values before the change and how unknown multicast is handled, and decided the revert steps? |

The querier is the role that periodically asks whether receivers are still joined. Without it, membership information expires and video can stop midway. If the router can be the querier, enable that; if not, check the switch's querier setting.

## Checks after setup

After saving, first look at the group list in the admin screen to see whether the device you are watching with appears as a member. The display updates after a device sends a join message, so if it is empty right away, don't worry: reconnect the target device and check again.

Next, try one at a time the functions that would hurt if they stopped: video playback, printer and smart appliance discovery, online meetings. If a problem appears, isolate which multicast address that function uses and, if needed, exclude just that port from snooping. Change one thing at a time and note the date and values, and the cause becomes easier to narrow down.

To revert, restore the recorded values and save, reconnect the devices and check behavior again. On models with a setting to flood unknown multicast to all ports, enabling it temporarily can speed up isolation. Even after reverting, confirm both video and device discovery work before finishing.

## Summary

- Write out the uses that rely on multicast, and check whether this is a situation where all-port forwarding wastes bandwidth
- Decide where to configure it, and organize in advance the querier presence and the impact on functions that would hurt if they stopped
- Change one thing at a time, test the group list and key functions, and record the values so you can revert

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the Appropriate Introduction and Implementation of Telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
