---
layout: post
title: "Troubleshooting a slow connection while working from home"
description: "When your connection feels slow during remote work, this guide covers how to measure, comparing wired and wireless, restarting the router, the number of connected devices, and placement, in order, to narrow down the cause."
category: network
translation_key: home-network-slow-troubleshooting
lang: en
permalink: /en/2026/12/12/home-network-slow-troubleshooting/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-463.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=home%20network%20slow%20troubleshooting&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When you work from home, it's easy to be left not knowing whether "slow" problems like web meetings cutting out or uploads that never finish come from the line, Wi-Fi, or the PC. First, change one condition at a time and narrow down where the speed drops. This article contains affiliate advertising (product links).

### 1. Make "slow" specific

The speed needed differs by task. Web meetings and sending large files feel different even on the same connection. Note the following three points.

- When and doing what it is slow (time of day, task)
- Which device is slow (PC, smartphone, etc.)
- Wired or Wi-Fi

The "up to 1 Gbps" of fiber is the maximum in the technical standard and doesn't indicate actual throughput. NTT East also explains that this is a best-effort service with no guaranteed minimum speed. Compare numbers only against values measured under the same conditions.

### 2. Measure and compare on a wired connection

Connect the laptop to the router with a LAN cable and measure on the same site at the same time of day as Wi-Fi.

- Fast wired but slow only on Wi-Fi → suspect Wi-Fi (radio, settings, adapter)
- Slow even wired → suspect the line, router, or provider side

This single comparison greatly changes where you should look next. NTT East also recommends trying a wired connection when you suspect wireless LAN is the cause.

### 3. Align measurement conditions

- During measurement, stop video streaming, cloud sync, and large downloads
- Check that security software background processes or OS updates aren't running at the same time
- Repeat the same measurement at different times and look at averages and worst values
- Compare across several measurement sites, not just one result

### 4. Restart the router and check the firmware

Turn off the router, wait a few minutes, then turn it back on. If a restart improves things, temporary load or a connection inconsistency is suspected. Also check in the admin screen that the firmware is up to date. NTT East notes that old firmware can affect speed.

### 5. Look at the number of connected devices and simultaneous use

Count devices connected at once: smartphones, TVs, game consoles, IoT appliances. TP-Link lists, as things to check when measuring speed, the number of connected devices and the connection method (wired, 2.4 GHz, 5 GHz), and whether other devices are downloading or streaming. If needed, temporarily turn off unused devices and measure.

### 6. Check placement and radio interference

- Isn't the router behind a wall or metal shelf, or near the floor?
- Isn't it near a microwave, large appliance, or cordless phone?
- Isn't it near a window where the neighbors' Wi-Fi is strong?
- Do results differ between 2.4 GHz and 5 GHz?

TP-Link suggests changing the location near large appliances or public Wi-Fi, and gives examples of fixing 2.4 GHz to channels 1, 6, and 11 and 5 GHz to channels 36–44. Effects vary by environment, so measure before and after under the same conditions and decide.

### 7. Check the wiring and double routers

- Is the LAN cable Cat 5e or better, and does the PC's LAN port support 1000BASE-T? (If not, 100 Mbps is the limit.)
- Aren't the provider's equipment and your own router doubled up?

### 8. Consult your provider

If you have checked this far and it is still slow even wired, and restarts or different times don't improve it, contact your provider or line operator. At that point, having the following records makes the conversation faster.

- Contract line and plan, provider name, router/modem model numbers
- Measured date/time, measurement site, and results for both wired and Wi-Fi
- Devices connected at the same time, and what was in use during the measurement period
- Whether anything changed after restarts or firmware updates
- When it happens and how often, and which devices are affected

Rather than just "it's slow", if you can say whether it is slow wired, only at certain times, or only on certain devices, narrowing down the cause moves forward.

If it is slow even wired and doesn't improve after consulting your provider, reviewing the line contract itself is also an option. Home-router-type connections that need no installation work are also suited to moving or temporary use.

Also worth reading: [troubleshooting steps when you can't get an IP address](/sns-affiliate-loop/en/2026/12/15/iteration-162-network-ip-not-assigned/)

## References

- Ministry of Internal Affairs and Communications "Regarding quality measurement of internet connection services": [Page](https://www.soumu.go.jp/menu_seisaku/ictseisaku/quality_measurement/02kiban04_04000347.html) (checked: 2026-12-12)
- NTT East "Tips for improving communication speed": [Page](https://web113.ntt-east.co.jp/selfcheck/internet/speed.html) (checked: 2026-12-12)
- TP-Link "About router speed": [Page](https://www.tp-link.com/jp/support/faq/690/) (checked: 2026-12-12)
- TP-Link "What should I do when the router's Wi-Fi is unstable?": [Page](https://www.tp-link.com/jp/support/faq/722/) (checked: 2026-12-12)
