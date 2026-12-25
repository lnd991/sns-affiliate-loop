---
layout: post
title: "What to check when your optical line speed is low"
description: "An optical line's 'up to 1Gbps' is a technical specification, and measured speed can be far below it. This organizes the check procedure: standardize measurement conditions, then narrow down time of day, in-home limits and your contract."
category: network
translation_key: fiber-line-slow-speed
lang: en
permalink: /en/2026/12/15/fiber-line-slow-speed/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52090.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=fiber%20line%20slow%20speed&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

You switched to an optical line, yet videos stall and meeting screens look blurry. Before rushing to replace the router or devices, separate two things: "how much speed are you actually getting" and "where is it bottlenecked." Optical lines are best-effort services; the maximum speed and the measured value are not the same.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="When optical line speed is low, check in the order: measurement conditions, time of day, wired measurement, in-home limit, contract and consultation">
<defs><marker id="arr-fiber-line-slow-speed" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="80" y="82" text-anchor="middle" fill="#ffffff" font-size="14">1. Conditions</text>
<path d="M150 75H166" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-fiber-line-slow-speed)"/>
<rect x="168" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="238" y="82" text-anchor="middle" fill="#ffffff" font-size="14">2. Time of day</text>
<path d="M308 75H324" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-fiber-line-slow-speed)"/>
<rect x="326" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="396" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. Wired test</text>
<path d="M466 75H482" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-fiber-line-slow-speed)"/>
<rect x="484" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="554" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. In-home limit</text>
<path d="M624 75H640" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-fiber-line-slow-speed)"/>
<rect x="642" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="712" y="82" text-anchor="middle" fill="#ffffff" font-size="14">5. Contract, consult</text>
</svg>
<figcaption>Rather than chasing the fastest number, standardize how you measure first, then narrow whether the in-home side or the line is the bottleneck.</figcaption>
</figure>

## "Up to 1Gbps" is not the effective speed

NTT East explains that FLET'S Hikari Next is a best-effort service, and that "up to about 1Gbps" is the technical maximum, not an indication of effective speed. There is no guarantee of minimum speed, and actual speed can drop greatly due to the usage environment, the network, and congestion on the server at the other end. So a result of "less than half of what I signed up for" can be judged without assuming a fault.

## Standardize the measurement conditions

Measure with the same device, the same measurement site and the same time of day. NTT East's "Service Information Site" lets you check the speed from your device to the FLET'S network. During measurement, stop cloud sync, OS updates and video playback, and measure several times instead of deciding from one result, to see the range. Speed tests are often in Mbps (megabits per second), while download displays are often in MB/s (megabytes per second); TP-Link explains that there is an 8× difference between the two. Align the units of the numbers you compare.

## Measure at different times of day

In the Ministry of Internal Affairs and Communications' 2021 monitor survey, the average measured value of fixed broadband services with a maximum of 1Gbps was about 20–30% of the technical maximum. It also found that download speeds peaked between 4:00 and 7:00 and were lowest between 20:00 and 24:00. If it is slow only at night, congestion on the line or at the other end is a more likely candidate than an in-home fault. Measure under the same conditions in the morning and at night, on weekdays and holidays, and see whether the difference is large.

## Measure wired, and check the in-home limit

Suspecting the line from Wi-Fi results alone leads to the wrong cause. Connect directly with a LAN cable where possible. NTT East explains that if any of the router, hub, LAN cable or LAN card is only 10BASE-T or 100BASE-TX, the maximum becomes 10 or 100Mbps. As a guide, use a Category 5e or higher straight cable and a 1000BASE-T LAN port on the PC. If you use a USB adapter, check the product's specification too. Narrowing down is summarized in [What to check when wired LAN speed is low](/sns-affiliate-loop/en/2026/12/15/wired-lan-slow-speed/), and the wireless side in [What to check when Wi-Fi speed is low](/sns-affiliate-loop/en/2026/12/15/wifi-slow-speed/).

## Check the contract and device settings, record, and consult

If it is slow even measured wired inside the home, check the contract details and the line side. Review the plan's maximum speed, the provider settings, double routing, and firmware update status. NTT East also recommends updating. TP-Link explains that actual internet speed depends on the type of contract, connection method, router performance, line congestion and cable characteristics, and that NAT processing capacity differs by router model.

Since numbers can change from one measurement site to another, use the official measurement as the standard, and note the date, time, wired or wireless, device and result before contacting support.

## Narrow down by symptom

| Symptom | Suspected place | What to do next |
| --- | --- | --- |
| Slow only at night | Congestion on the line or at the other end | Measure at morning and night under the same conditions |
| Slow on only one device | The device, Wi-Fi | Compare wired or another device |
| Slow even wired | In-home equipment, cable | Check link speed and standard |
| Always slow | Contract, line | Check the plan, record and consult |

For measurement preparation, see [Pre-introduction checklist for speed measurement](/sns-affiliate-loop/en/2026/12/12/home-network-speed-test-checklist/).

## Summary

- Up to 1Gbps is a technical specification and best effort. Effective speed is not guaranteed
- Measure with the same device, site and time slot, and align units and background traffic
- If slow only at night, suspect congestion and compare morning and night
- Measure wired rather than Wi-Fi, and check whether equipment or cable caps at 100Mbps
- If still slow, check plan, settings and firmware, and record the conditions before consulting

## References

- NTT East "Points for Improving Communication Speed": [Page](https://web113.ntt-east.co.jp/selfcheck/internet/speed.html) (checked: 2026-12-15)
- NTT East "Service Information Site": [Page](https://flets.com/square/) (checked: 2026-12-15)
- Ministry of Internal Affairs and Communications "Regarding Measurement of the Quality of Internet Connection Services": [Page](https://www.soumu.go.jp/menu_seisaku/ictseisaku/quality_measurement/02kiban04_04000347.html) (checked: 2026-12-15)
- TP-Link "About Router Speed": [Page](https://www.tp-link.com/jp/support/faq/690/) (checked: 2026-12-15)
