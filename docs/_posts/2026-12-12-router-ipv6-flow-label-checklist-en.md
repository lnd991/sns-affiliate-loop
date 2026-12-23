---
layout: post
title: "Checklist for checking the IPv6 flow label"
description: "This organizes what the IPv6 flow label is for, why 0 is normally fine, how it is handled in QoS and multipath, how it looks in tcpdump, how to decide whether to change it, and how to restore it."
category: network
translation_key: router-ipv6-flow-label-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-flow-label-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1056.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/dp/B0CDWRJ32Q/?tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

The IPv6 header has a 20-bit field called the "flow label." The name makes it sound like it needs configuring, but for ordinary home use 0 is fine. Here we organize everything from confirming its role to deciding whether to change it and how to roll back. Before touching settings screens, read [the checks before introducing Wi-Fi QoS (priority settings)](/sns-affiliate-loop/en/2026/12/12/wifi-qos-setting-checklist/) and [the checklist for reviewing initial settings in the router admin screen](/sns-affiliate-loop/en/2026/12/12/router-admin-settings-checklist/), and review IPv6 settings overall with [the checklist before changing IPv6 settings on your router](/sns-affiliate-loop/en/2026/12/12/router-ipv6-settings-checklist/) to narrow down what you change.

The flow label is a marker that identifies packets belonging to the same flow as one group. The value is set by the sending device, and routers along the way must not rewrite it: it is end-to-end information. 0 means "no flow label," and is also a declaration that you don't expect special treatment.

Why 0 is fine: routers can identify flows without the label. Many devices hash the combination of source and destination addresses, port numbers and protocol number (the 5-tuple) to decide the path and queue per communication. Most apps also send 0 or let the OS set it automatically. Even if communication feels slow, the flow label is rarely the cause.

With QoS, it is important not to confuse the flow label with the traffic class (DSCP). Priority is mostly indicated by DSCP or router-side classification rules; the flow label only marks "the same flow." It matters only if the router is configured to prioritize by flow label, so simply changing it won't necessarily prioritize video meetings.

In multipath (ECMP), the flow label is sometimes used as hash material when spreading traffic across multiple paths. The advantage is that the same flow tends to ride the same path. However, it is hard to know whether the router actually uses the flow label in its hash, and changing the value won't necessarily give you the path you expect.

In tcpdump, display IPv6 packets with `-v` or `-vv` and you can see it in hex, like `flowlabel 0x...`. On Linux use `tcpdump -ni eth0 -vv ip6`, on macOS `tcpdump -ni en0 -vv ip6`. It may be omitted when it is 0, so if you can't see it, open the IPv6 header details in Wireshark.

Whether to change it is decided by "what specifically you want to improve." Normally no change is needed. Only when you want to verify something, or the router's spec sheet mentions classification by flow label, change one place at a time and compare. Changing it only in the hope of speed makes it impossible to tell whether a difference is measurement error or the effect of the setting.

If you want to experiment on Linux, use the sysctl related to automatic flow label assignment (such as `net.ipv6.auto_flowlabels`). The item names and meanings of values change with kernel versions, so check `man 7 ipv6` or the kernel documentation. Windows, macOS settings screens and home router admin screens generally have no item for changing the flow label individually.

## Checks before you start

| Item to check | What to confirm |
| --- | --- |
| Current value | Is the flow label 0 or non-zero on devices and the router? |
| How to display it | Can you see actual packets with tcpdump or Wireshark? |
| Purpose | Is there a concrete reason to change it, such as QoS or multipath? |
| Router support | Is there a setting to view the flow label in the admin screen or spec sheet? |
| Record before the change | Original values, config files, how to roll back, whether a reboot is needed |
| How to compare | Can you compare speed, latency, disconnects and specific app traffic before and after? |

## Checks after configuring

After changing, first confirm with tcpdump that the value changed, then perform the same operations in the same app as before and measure speed and latency. Use it for a few days and watch for disconnects or distorted audio. Results differ by time of day and destination, so compare under the same conditions.

To roll back, return the recorded original values to their original places and, if a reboot is needed, reboot and check again with tcpdump. If you only changed `sysctl` temporarily, a reboot restores it; if you wrote it to a config file, delete the line or set it back to the original value.

## Summary

- The flow label is a marker for the same flow, and 0 means "none." For ordinary home use, 0 is fine
- QoS priority is mostly decided by DSCP or router-side classification, and changing the flow label doesn't guarantee priority
- If you change it, narrow it to a single purpose, record the original value and rollback, and compare before and after with tcpdump and speed/latency measurements

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for promoting appropriate telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
