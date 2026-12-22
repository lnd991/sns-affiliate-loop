---
layout: post
title: "What to check when your router isn't reaching its speed"
description: "Numbers like \"1200\" on a router aren't always the internet speed. This summarizes the procedure for checking in the order of the difference between link speed and actual speed, wired bottlenecks, Wi-Fi settings, and double routers."
category: network
translation_key: router-slow-speed
lang: en
permalink: /en/2026/12/15/router-slow-speed/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52086.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

A router box says "1200" or "3000", yet a speed test doesn't reach that number. This isn't necessarily a failure. It's often because the displayed number and the actual internet speed are different things. Here we organize the order for checking when the router isn't delivering speed.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="When the router isn't delivering speed, check in the order of what the numbers mean, link speed, the wired limit, and Wi-Fi settings">
<defs><marker id="arrRouterSlowSpeed" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. What the numbers mean</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrRouterSlowSpeed)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Link speed</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrRouterSlowSpeed)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Wired limit</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrRouterSlowSpeed)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Wi-Fi settings</text>
</svg>
<figcaption>Not in order of speed; confirm what the numbers mean first, then narrow down where the actual limit is.</figcaption>
</figure>

## The router's "1200" is not the internet speed

TP-Link explains that "300Mbps" or "AC1200" on the package is the maximum link speed between the router and the computer, not the internet speed. The internet-side speed is determined by the ISP (provider) you are contracted with. Also, speed test displays are often in Mbps (megabits per second) while download screens are in MB/s (megabytes per second), and the two differ by a factor of 8. Align the units when comparing numbers.

## Link speed is limited by the slower side

For Wi-Fi link speed, both the router and the connecting device must support the same standard. TP-Link explains that getting 300Mbps on 802.11n requires both sides to support it, and if one is 11a or 11g, the maximum is 54Mbps. The same applies to ac and ax: even if you upgrade only the faster device, the slower side is the limit. Check the supported standards of your PC or smartphone too.

## Check the wired limit

NTT East Japan explains that to make the most of FLET'S Hikari speed, the PC's LAN port must support 1000BASE-T. If any of the router, hub, LAN cable, or LAN card is only 10BASE-T or 100BASE-TX, the maximum is 10Mbps or 100Mbps. Use a straight cable of category 5e or higher. Even 1000BASE-T speed is a theoretical value under the standard, different from actual processing speed.

| Where to check | What to look at | Common oversight |
| --- | --- | --- |
| Router LAN port | Is it 1000BASE-T? | Older models cap at 100Mbps |
| LAN cable | Category 5e or higher? | Old or thin cables |
| PC LAN port | Is it 1000BASE-T? | USB adapter is 100Mbps |
| Wi-Fi standard | Both router and device | Only one side is new |

## Review the Wi-Fi-side settings

TP-Link gives examples of trying channels 1, 6, and 11 with a 20MHz channel width for 2.4GHz, and channels 36–44 for 5GHz. Channels 52 and above are a band called DFS, which may stop transmitting to avoid radar. Smart connect (band steering) can also cause a device to connect to 2.4GHz even where 5GHz is available, making it unstable. Also check that you move the location away from large appliances and windows. Measurement methods are summarized in [the checklist before introducing speed measurement](/sns-affiliate-loop/en/2026/12/12/home-network-speed-test-checklist/).

## Check the double router and firmware

Also check whether the provider's device and your own router are doubled. TP-Link explains that if the provider's router can't be removed, you can put your own router in bridge mode and use it as a Wi-Fi access point. Outdated firmware can affect speed, and NTT East Japan also recommends updating it.

## If it is still slow, record it and consult

In the Ministry of Internal Affairs and Communications' materials, the measured value of a 1Gbps fixed line in a fiscal 2021 survey was on average about 20–30% of the standard maximum speed. It also varies by time of day: downstream peaked between 4 and 7 and was lowest between 20 and 24. A low number doesn't immediately mean a failure. Record the date and time, whether wired or Wi-Fi, the device, the measurement site, and the result before consulting. For the whole picture of isolating the cause, see [the procedure for isolating a slow line](/sns-affiliate-loop/en/2026/12/12/home-network-slow-troubleshooting/) as well.

## Summary

- Something like "AC1200" is the maximum link speed between the router and devices, not the internet speed
- Mbps and MB/s differ by 8x. Wi-Fi is limited by the slower of router and device
- For wired, check whether the LAN port, cable, or PC-side standard caps you at 100Mbps
- 2.4GHz on 1, 6, 11; 5GHz on 36–44; also check the double router and firmware
- Measured values may be about 20–30% of the maximum. Record the conditions before consulting

Also worth reading: [Four points to check before ordering a home optical line](/sns-affiliate-loop/en/2026/12/09/iteration-068-home-internet-line/)

## References

- TP-Link "About router speeds": [Page](https://www.tp-link.com/jp/support/faq/690/) (checked: 2026-12-15)
- TP-Link "What should I do when the router's Wi-Fi is unstable?": [Page](https://www.tp-link.com/jp/support/faq/722/) (checked: 2026-12-15)
- NTT East Japan "Tips for improving communication speed": [Page](https://web113.ntt-east.co.jp/selfcheck/internet/speed.html) (checked: 2026-12-15)
- Ministry of Internal Affairs and Communications "Regarding quality measurement of internet connection services": [Page](https://www.soumu.go.jp/menu_seisaku/ictseisaku/quality_measurement/02kiban04_04000347.html) (checked: 2026-12-15)
