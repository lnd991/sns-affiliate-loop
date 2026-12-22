---
layout: post
title: "What to check when Wi-Fi is slow — isolating from measurement conditions to device, signal and router"
description: "When Wi-Fi is slow, this guide covers keeping measurement conditions equal, comparing with wired, and isolating the cause in the order of signal and access point, device side, and router settings."
category: network
translation_key: wifi-slow-speed
lang: en
permalink: /en/2026/12/15/wifi-slow-speed/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52087.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

When Wi-Fi feels slow, replacing the router right away is not a smart move. Speed varies with where the bottleneck is: the line, the router, the radio, or the device, and you can't compare if the measurement conditions differ. Measure under equal conditions, compare with wired to narrow down the slow spot, and review settings.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="When Wi-Fi is slow, check measurement conditions, comparison with wired, signal and access point, and device and settings, in that order">
<defs><marker id="arr-wifi-slow-speed" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Equal conditions</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wifi-slow-speed)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Compare wired</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wifi-slow-speed)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Signal and target</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wifi-slow-speed)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Device and settings</text>
</svg>
<figcaption>Fix the conditions when comparing speed, and use the wired comparison to separate line side from Wi-Fi side first.</figcaption>
</figure>

## First, equalize how you measure

Measure on the same device, in the same place, at the same time of day. Stop large downloads, cloud sync and video playback during measurement, and don't decide from one result; take several and look at the spread. Watch the units too. Speed tests are often in Mbps (megabits per second) and download screens in MB/s (megabytes per second), so the same number means different things. If it varies extremely by time of day, [when Wi-Fi feels slow only at night](/sns-affiliate-loop/en/2026/12/15/wifi-slow-at-night/) summarizes how to isolate it.

## Compare with wired to separate slow spots

Next, connect the same device by wired LAN if possible, and compare on the same page or task. If it's slow even wired, the line, plan or time-of-day congestion are candidates; if only Wi-Fi is slow, you can narrow it to the radio or device side. This also helps decide who to contact. If you worry about the wired-side ceiling (LAN port or cable standard), [what to check when the router is slow](/sns-affiliate-loop/en/2026/12/15/router-slow-speed/) is also helpful.

## Look at how the signal reaches and the access point

Distance from the router, obstacles like walls or metal shelves, and nearby electronics affect signal quality. Microsoft says microwaves and 2.4GHz cordless phones can cause interference or blocking, and recommends moving closer to the access point and removing obstacles. Also check whether the device is on 2.4GHz or 5GHz. 2.4GHz reaches farther but is more congested; 5GHz is faster but weaker against distance and walls. If only a distant room is slow, first try the same task closer.

## Check the device state

Even on the same Wi-Fi, results can differ by device. Update the OS and Wi-Fi driver, and restart the device. Also check that a battery-saving setting isn't restricting communication. Microsoft explains that browser add-ons, resident programs and low disk space also affect speed. If another device is fast, suspect the device state rather than the line. Stopping background sync and updates before comparing makes it easier to spot what was having an effect.

## Review router settings and placement

Finally the router. Update the firmware and check whether the model is within its support period (the Ministry of Internal Affairs and Communications' home guide also mentions updates and regular checks). TP-Link gives examples like channels 1, 6 and 11 at 20MHz width for 2.4GHz, and channels 36–44 for 5GHz, and explains that 52 and above are in the DFS band and may stop transmitting to avoid radar. Sometimes Smart Connect (band steering) puts you on 2.4GHz even where 5GHz is usable, or you may have a double router. Place it away from large appliances and windows. Make one change at a time, and keep the previous settings before proceeding. Details are gathered in [the order for reviewing Wi-Fi settings](/sns-affiliate-loop/en/2026/12/15/wifi-settings-review/).

## Narrow it down from the symptoms

| Symptom | Suspect | Next |
| --- | --- | --- |
| Every device is slow | Line / time of day | Measure wired, try another time |
| Only one device is slow | Device state | Updates, restart, resident software |
| Only a distant room is slow | How the signal reaches | Move closer, check the band |
| Slow only at night | Congestion / sync | Compare with the same usage at the same time |

## Summary

- Measure on the same device, in the same place, at the same time, with the same units and number of runs
- Compare with wired to separate line side from Wi-Fi side first
- Check distance, obstacles, electronics and the connected band
- Device updates, resident software and power-saving settings also affect speed
- For the router, check firmware, channel and double routing in order, one change at a time

## References

- Microsoft Support "Why is my Internet connection so slow?": [Page](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/why-is-my-internet-connection-so-slow) (checked: 2026-12-15)
- Apple Support "Recommended settings for Wi-Fi routers and access points": [Page](https://support.apple.com/en-us/102766) (checked: 2026-12-15)
- TP-Link "What should I do when the router's Wi-Fi is unstable?": [Page](https://www.tp-link.com/jp/support/faq/722/) (checked: 2026-12-15)
- Ministry of Internal Affairs and Communications "Safe use of wireless LAN (Wi-Fi) (ensuring security)": [Page](https://www.soumu.go.jp/main_sosiki/cybersecurity/wi-fi/) (checked: 2026-12-15)
