---
layout: post
title: "Checking whether the router is at fault — isolating the line, the router and the device in order"
description: "When the internet will not connect, this organizes the checking steps that isolate, in order, an outage at the line provider, a problem with the router, and an issue on the device side."
category: network
translation_key: router-outage-check
lang: en
permalink: /en/2026/12/15/router-outage-check/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52076.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=router%20outage%20check&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When the internet suddenly stops working, you want to blame the router first. But if the line provider has an outage, restarting or replacing the router changes nothing. Conversely, if the router is the cause, waiting for outage information will not fix it. Start by separating "the line side" from "the device side". This article contains affiliate advertising (product links).

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="When checking whether the router is at fault, proceed in the order of recording the symptoms, the lights and admin screen, outage information for the line, comparing with a direct connection, then restarting and consulting">
<defs><marker id="arr-router-outage-check" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="73" y="82" text-anchor="middle" fill="#ffffff" font-size="14">1. Record symptoms</text>
<path d="M143 75H167" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-outage-check)"/>
<rect x="170" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="235" y="82" text-anchor="middle" fill="#ffffff" font-size="14">2. Lights &amp; screen</text>
<path d="M305 75H329" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-outage-check)"/>
<rect x="332" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="397" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. Line outage info</text>
<path d="M467 75H491" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-outage-check)"/>
<rect x="494" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="559" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. Compare direct</text>
<path d="M629 75H653" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-outage-check)"/>
<rect x="656" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="721" y="82" text-anchor="middle" fill="#ffffff" font-size="14">5. Restart &amp; consult</text>
</svg>
<figcaption>Ruling out the line side first, then suspecting the router and device, saves detours.</figcaption>
</figure>

## First, record the symptom in one sentence

Before isolating, note "since when, on which device, what cannot be done". Whether web pages will not open, whether it is only a specific app, and whether you are connected to Wi-Fi change where to suspect. If it is the same on another device, the impact is broad; if it is only one device, the device side is more likely. Also note the time.

## Check the state with the lights and admin screen

The lights on the unit are usually split into power, line side, LAN, Wi-Fi and so on. Colors and the meaning of steady or blinking lights differ by model, so do not judge a fault by appearance alone; compare with the manual. On the admin screen, check the line-side connection status, whether an IP address has been obtained, and the firmware version. How to read them is covered in detail in [the article on checking what router lights mean](/sns-affiliate-loop/en/2026/12/15/router-led-meanings/).

## Check the outage information from the line provider and ISP

NTT East publishes notices about failures, outages and disasters affecting its communication services on its official site. Check the outage information for your line provider and ISP for the same time period. If it is an area-wide outage or maintenance, touching the router will not solve it. Also look at the effect of power outages or construction.

| Symptom | Suspect first | How to check |
| --- | --- | --- |
| No connection on any device | Line side / router | Outage info, lights, restart |
| Only one device cannot connect | Device side | Try another device, the device's Wi-Fi settings |
| Wi-Fi shows but no communication | Router to line | Connection status on the admin screen |
| Only the speed is low | Line, signal, device | Compare with a direct connection, keep the test conditions the same |

## Narrow down the location by comparing with a direct connection

If possible, connect the PC directly to the ONU/modem rather than the router, and compare the same site via the router and directly. TP-Link also describes comparing downloads under the same conditions with and without the router. If it improves with a direct connection, the router is the suspect; if not, the line side or the PC side remains. If you are on wireless, also look at the difference from wired. For speed, [the article on what to check when the router is not delivering speed](/sns-affiliate-loop/en/2026/12/15/router-slow-speed/) is also helpful.

## Check the restart and wiring one at a time

For a restart, the basic approach is to turn off the ONU and router, wait a little, then turn the ONU back on and then the router. Be careful not to mix up the line-side and LAN-side ports for the cables. TP-Link also notes that speed can change after a restart. Do not repeat it over and over; check the result once each time. If no IP address is obtained after a restart, there may be no DHCP response. DHCP is a mechanism that lends out addresses for a set period, and without a response a device may keep using an old address until it expires (RFC 2131).

## Who to contact if it still does not work

If there is no outage on the line side, a direct connection does not improve it, and several devices show the same symptom, contact your ISP or line provider. If it works with a direct connection and only misbehaves through the router, the maker's support is the right place. Before contacting them, gather the model number, firmware version, time it occurred, light status and the steps you tried, and the explanation will be shorter. If disconnections or restarts happen often, also see [the article on frequent router reconnections and restarts](/sns-affiliate-loop/en/2026/12/15/router-reconnects/).

## Summary

- First separate "line side, router, device", and record the symptom and time
- Lights mean different things by model, so check the manual and admin screen
- Check the provider's outage information, then narrow the cause with a direct-connection comparison
- Restart once at a time and check the result; if it does not recover, consult with the model number and history

Also worth reading: [Checking whether it is a wired LAN fault: isolating cable, port and line in order](/sns-affiliate-loop/en/2026/12/15/wired-lan-outage-check/), [Checking whether it is a fiber line fault: isolating with the ONU lights and construction/failure information](/sns-affiliate-loop/en/2026/12/15/fiber-line-outage-check/), [VPN fault check: the order of isolation and items to record](/sns-affiliate-loop/en/2026/12/15/vpn-outage-check/), [Checking whether it is a repeater fault: isolating main router, repeater and line in order](/sns-affiliate-loop/en/2026/12/15/repeater-outage-check/), [ONU fault check: inspecting power, lights and cables in order](/sns-affiliate-loop/en/2026/12/15/onu-outage-check/), and [Mesh Wi-Fi device fault check: a procedure for separating a child unit being offline from a line outage](/sns-affiliate-loop/en/2026/12/15/mesh-device-outage-check/).

## References

- NTT East: Failures, outages and disasters: [Page](https://www.ntt-east.co.jp/info/trouble.html) (checked: 2026-12-15)
- TP-Link: About router speed: [Page](https://www.tp-link.com/jp/support/faq/690/) (checked: 2026-12-15)
- RFC 2131: Dynamic Host Configuration Protocol: [Page](https://www.rfc-editor.org/rfc/rfc2131) (checked: 2026-12-15)
