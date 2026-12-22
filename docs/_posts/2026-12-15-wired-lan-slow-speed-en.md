---
layout: post
title: "What to check when wired LAN speed is low"
description: "When wired LAN is slow, here is how to isolate it in order: standardize the measurement conditions, then link speed, cable and port, PC settings, and the line's ceiling."
category: network
translation_key: wired-lan-slow-speed
lang: en
permalink: /en/2026/12/15/wired-lan-slow-speed/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52088.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FLAN%E3%82%B1%E3%83%BC%E3%83%96%E3%83%AB%2F"
affiliate_advertiser: "楽天市場"
---

Wired LAN tends to be more stable than wireless, but you may still feel "it's slow even though the cable is plugged in". If you replace equipment without separating whether the whole internet is slow or only the segment between PC and router is slow, you lose sight of the cause. First standardize how you measure, then check in order: link speed, cable, PC settings, and the line's ceiling.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="When wired LAN speed is low, check in the order: measure separately, link speed, cable and port, PC settings, line side">
<defs><marker id="arr-wired-lan-slow-speed" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="73" y="82" text-anchor="middle" fill="#ffffff" font-size="14">1. Measure separately</text>
<path d="M143 75H167" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wired-lan-slow-speed)"/>
<rect x="170" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="235" y="82" text-anchor="middle" fill="#ffffff" font-size="14">2. Link speed</text>
<path d="M305 75H329" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wired-lan-slow-speed)"/>
<rect x="332" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="397" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. Cable/port</text>
<path d="M467 75H491" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wired-lan-slow-speed)"/>
<rect x="494" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="559" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. PC settings</text>
<path d="M629 75H653" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wired-lan-slow-speed)"/>
<rect x="656" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="721" y="82" text-anchor="middle" fill="#ffffff" font-size="14">5. Line side</text>
</svg>
<figcaption>Work not from fastest to slowest, but by narrowing whether the upstream or downstream side is the bottleneck.</figcaption>
</figure>

## First measure separately to see where it's slow

Compare using the same speed test site, the same time of day and the same device. If wired is slower than wireless, suspect the PC-to-router segment or wired settings. If both wired and wireless are equally slow, the line, your plan or congestion are candidates. Watch the units too: speed tests show Mbps (megabits per second) while download displays show MB/s (megabytes per second), a factor of 8 apart (TP-Link).

## Check link speed

Next, check the adapter's link speed. On Windows, `Get-NetAdapter` in PowerShell shows adapter name, status and link speed. If it shows 100Mbps when it should be 1Gbps, the ceiling for that segment is 100Mbps before you even run a speed test.

According to TP-Link, wired speed depends on the performance of the router's LAN port, the LAN cable and the PC's Ethernet port. If the router has 100Mbps LAN ports, the link speed is 100Mbps too. You can also check link state in the router's admin screen or its LED indicators.

## Swap cable and port one at a time

When link speed is low, suspect the physical connection before settings. NTT East advises that speeds above 100Mbps require all of the following: 1000BASE-T support on the router, hub, LAN cable and LAN card, plus a straight-through cable of category 5e or higher. If any one is 10BASE-T or 100BASE-TX, the maximum is 10Mbps or 100Mbps.

- Is the connector clip broken, or is the cable pinched by a desk leg?
- Does it go through a wall outlet or hub? Remove that once and compare with a direct connection
- Try another LAN port on the router and compare
- If using a USB adapter, check that its model's specs support 1000BASE-T

1Gbps on 1000BASE-T is the theoretical value in the standard and differs from actual throughput (NTT East).

## Check settings on the PC

Advanced settings can be checked with `Get-NetAdapterAdvancedProperty`. This covers speed and duplex, power saving, offload and so on (Microsoft Learn). Leave speed and duplex on automatic (auto-negotiation) unless there is a special reason. If you fix them, match both ends. If the setting that turns off the adapter to save power is enabled, brief disconnects can occur, so disable it temporarily while isolating.

Change only one thing at a time and note the original value. Detailed steps are collected in [Reviewing wired LAN settings](/sns-affiliate-loop/en/2026/12/15/wired-lan-settings-review/). For drivers, check the PC maker's or chip maker's official support for the one matching your model.

## Look at the ceiling on the router, hub and line side

If the PC side is fine, check the router and line side. Numbers like "1200" on a router's box are the maximum link speed between router and device, not internet speed (TP-Link). Also check whether provider equipment and your own router are doubled up, and whether firmware is current. For organizing the router side, [What to check when router speed is low](/sns-affiliate-loop/en/2026/12/15/router-slow-speed/) is helpful.

The line is best-effort: a maximum of 1Gbps is the technical maximum of the standard, not an effective speed (NTT East). It varies with the day, time of day and congestion at the other end, so don't call it a fault from one measurement; record the conditions before contacting support.

## Standardize conditions when comparing

| Item | Keep the same | Example judgment |
| --- | --- | --- |
| Speed test site | Same site, same method | Numbers change when you switch sites |
| Device | Compare wired and wireless on the same PC | If only wired is slow, it's link or settings |
| Time | Measure in the same time window | If slow only at night, congestion is likely |
| Route | Compare via router and direct | If direct improves, it's the router side |

For measurement checklist items, see also [Pre-introduction checklist for speed testing](/sns-affiliate-loop/en/2026/12/12/home-network-speed-test-checklist/).

## Summary

- First compare wired vs wireless and via-router vs direct to see where it's slow
- Check link speed with `Get-NetAdapter`. If it's 100Mbps, that segment is capped there
- Check that the cable is category 5e or higher and every device supports 1000BASE-T
- Change PC settings one at a time and record the original value and result
- The line is best-effort. Measure under the same conditions and keep the date and numbers before asking for support

## References

- NTT East "Tips for improving communication speed": [Page](https://web113.ntt-east.co.jp/selfcheck/internet/speed.html) (checked: 2026-12-15)
- TP-Link "About router speed": [Page](https://www.tp-link.com/jp/support/faq/690/) (checked: 2026-12-15)
- Microsoft Learn "Get-NetAdapter": [Page](https://learn.microsoft.com/ja-jp/powershell/module/netadapter/get-netadapter) (checked: 2026-12-15)
- Microsoft Learn "Get-NetAdapterAdvancedProperty": [Page](https://learn.microsoft.com/ja-jp/powershell/module/netadapter/get-netadapteradvancedproperty) (checked: 2026-12-15)
