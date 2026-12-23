---
layout: post
title: "Wi-Fi airtime fairness: what to check before reviewing it"
description: "Wi-Fi shares the airwaves, so uneven communication time (airtime) between devices can slow everything down. Here we organize how it differs from prioritization settings, the impact of device count, how to measure, and the steps for reviewing it."
category: network
translation_key: wifi-airtime-fairness-checklist
lang: en
permalink: /en/2026/12/12/wifi-airtime-fairness-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-949.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

When you are on a web meeting at home while a family member watches video, the audio may suddenly cut out. If things feel slow even though the line has capacity to spare, the cause may be that the Wi-Fi airwaves are shared among several devices. This article organizes the idea of airtime, the time a device uses the airwaves, and the items to check before changing settings. For narrowing down the cause, see [Wi-Fi interference check](/sns-affiliate-loop/en/2026/12/12/wifi-interference-check-checklist/); for how to take measurements, see [Pre-measurement checklist for home network speed tests](/sns-affiliate-loop/en/2026/12/12/home-network-speed-test-checklist/); and for how this differs from prioritization settings, see [Wi-Fi QoS (prioritization) pre-installation check](/sns-affiliate-loop/en/2026/12/12/wifi-qos-setting-checklist/). Reading them together makes it easier to narrow down which settings to change.

In wireless LAN, the router and client devices share the airwaves on the same channel and take turns transmitting while waiting for free time. That is why overall speed is determined not only by data volume but by the time the airwaves are occupied, that is, airtime. Weak-signal devices and devices with older standards take longer to send the same data, which increases waiting time for other devices. Airtime fairness is the idea of allocating airtime, rather than data volume, fairly among devices, and some models that support it have an item for it on the settings screen. The name and availability differ by model.

Prioritization (QoS) is queue adjustment that prioritizes specific traffic such as meetings or games. Airtime allocation concerns the foundation of which device uses the airwaves and for how long. Neither increases the speed of your contracted line.

## What to check before setting it up

| Item | What to check |
| --- | --- |
| Sharing mechanism | On the same channel, the router and devices take turns transmitting. Not everyone can transmit at once |
| Causes of slowdown | Separate distance, walls, interference, retransmission, older standards and background sync |
| Difference from prioritization | QoS prioritizes specific traffic. Airtime is the allocation of airtime among devices. Neither increases line speed |
| Number of devices | List how many always-connected phones, appliances and PCs there are, and know the hours when they are used at the same time |
| Measurement | In the same place and time window, measure wired and wireless, several times, and not just speed but latency (ping) |
| Review | Change settings one at a time and note the previous values. Recheck after adding devices |

More devices means more waiting, but the number alone does not decide it. Many always-connected appliances usually send only a little traffic. On the other hand, if a device is doing video streaming, cloud sync or OS updates at the same time, it occupies a large amount of airtime for a short period. Think about the number of devices separately from the hours when they communicate at the same time.

When measuring, look at latency and variation, not just peak speed. Meeting stability tends to show up in changes in latency. Stop other traffic during measurement and keep conditions the same: same device, same place, same time window. Measuring the wired connection as well makes it easier to tell whether the problem is in the Wi-Fi segment or on the line side.

## After changing settings

Once you switch airtime fairness, measure under the same conditions as before and compare how it feels when several devices are used at once. Check for side effects such as only the fast device becoming extremely slow, or an old device no longer connecting. If an item's meaning is unclear, check the manual, and do not change several at once.

Note the date and contents of the settings, and revert if things do not go well. Initializing also resets the SSID and password to their defaults, so prepare the reconfiguration steps beforehand. After adding devices or moving, repeat the same measurements and review.

As a related article, you can also check [Wi-Fi and device power-saving settings: what to check before reviewing them](/sns-affiliate-loop/en/2026/12/12/wifi-power-saving-checklist/).

## Summary

- Wi-Fi shares the airwaves, so overall speed drops due to uneven airtime (time used), not data volume
- Airtime allocation and QoS prioritization have different roles, and neither increases line speed
- Know the number of devices and the hours of simultaneous use, measure under the same conditions, then change settings one at a time with records so you can revert

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for promoting the appropriate introduction and implementation of telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
