---
layout: post
title: "Checking whether it's a Wi-Fi outage — isolating the wireless section, router and line in order"
description: "When the internet stops, this guide organizes the checks for isolating whether it's a Wi-Fi (wireless section) outage or a router or line problem."
category: network
translation_key: wifi-outage-check
lang: en
permalink: /en/2026/12/15/wifi-outage-check/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52077.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When the internet stops working, it feels like "Wi-Fi is broken," but the actual cause isn't necessarily the wireless section. The line may be down while Wi-Fi is fine, or the line may be alive while only the device can't connect wirelessly. First split the symptom into layers and check in order how far communication reaches.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="To check a Wi-Fi outage, proceed in the order of classifying symptoms, checking another device, signal and connection state, the router's wired side, and the line operator's outage information">
<defs><marker id="arr-wifi-outage-check" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="73" y="82" text-anchor="middle" fill="#ffffff" font-size="14">1. Sort symptoms</text>
<path d="M143 75H167" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wifi-outage-check)"/>
<rect x="170" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="235" y="82" text-anchor="middle" fill="#ffffff" font-size="14">2. Another device</text>
<path d="M305 75H329" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wifi-outage-check)"/>
<rect x="332" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="397" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. Signal &amp; connection</text>
<path d="M467 75H491" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wifi-outage-check)"/>
<rect x="494" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="559" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. Wired &amp; admin page</text>
<path d="M629 75H653" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wifi-outage-check)"/>
<rect x="656" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="721" y="82" text-anchor="middle" fill="#ffffff" font-size="14">5. Line outage info</text>
</svg>
<figcaption>Looking from the wireless section outward makes it harder to confuse a Wi-Fi problem with a line problem.</figcaption>
</figure>

## Split "can't connect" into three layers

First, note in one sentence what you can't do. The candidates are roughly three: the wireless section between the device and the router, the equipment from the router to the optical network unit (ONU or modem), and the line from the operator to the provider. Even for the same "can't connect," what you suspect changes depending on whether web pages won't open or the Wi-Fi SSID doesn't appear in the list.

| Symptom | Suspect first | How to check |
| --- | --- | --- |
| SSID not in the list | Wireless section / router | Move closer, try another band, look at the lamps |
| SSID appears but can't connect | Device settings / authentication | Enter the password, delete once and reconnect |
| Connected but no communication | Router to line | Try wired, IP address acquisition, outage info |
| Only one device can't connect | Device side | Compare whether another device behaves the same |

## Try another device and another band

See whether the same symptom appears on a smartphone or another PC. If every device fails, the suspect is outside the wireless section; if only one fails, that device's settings or reception are candidates. If moving closer to the router helps, suspect signal reach; if results differ between 2.4GHz and 5GHz, suspect per-band settings or congestion. If only the 5GHz SSID is invisible, check both the device's support and the router's settings. Details are gathered in [what to check when the 5GHz SSID is invisible](/sns-affiliate-loop/en/2026/12/15/wifi-5ghz-invisible/).

## Separate "can connect" from "can communicate"

Even when Wi-Fi shows as connected, you may not reach the internet. Check whether the device gets an IP address from the router. IP addresses are leased by DHCP for a fixed period, and without a response the device may wait with old settings (RFC 2131). Reconnecting or restarting the router may change this, but before repeating it many times, it's faster to check whether the same phenomenon happens over a wired connection.

## Router side or line side

If possible, connect to the router with a LAN cable and try opening the same site. If it opens over wired but only Wi-Fi fails, it's the wireless section; if wired fails too, the problem is more likely beyond the router. In the router's admin page, check the line-side connection status and IP address acquisition. Also check the lamps on the ONU, but colors and blinking mean different things by model, so compare with the manual. This isolation is covered in detail in [the procedure for checking whether the router is having an outage](/sns-affiliate-loop/en/2026/12/15/router-outage-check/).

## Check the line operator's outage information

NTT East and others publish information on failures, outages and disasters for communication services on their official sites. Check both your line operator's and your provider's outage information in the same time window. A regional outage or maintenance won't be solved by changing Wi-Fi settings. Also check for planned power outages or construction.

## If only Wi-Fi stays bad

If the line is normal and wired works but only Wi-Fi drops or is slow, candidates include radio interference, distance, the band of the access point, and the device's power-saving settings. If disconnections are frequent, refer to [isolating when Wi-Fi drops](/sns-affiliate-loop/en/2026/12/15/iteration-147-device-wifi-drops/), and don't change multiple settings at once; try one at a time and record the result.

## Summary

- First sort from the symptom which of "wireless section, router, line, device" it is
- Try another device and another band, and check whether it is one device or all
- Even when connected, look at IP address acquisition and wired communication to decide whether it's outside
- Check the line operator's and provider's outage info, and if it's only Wi-Fi, change interference and settings one at a time

## References

- Ministry of Internal Affairs and Communications "Safe use of wireless LAN (Wi-Fi) (ensuring security)": [Page](https://www.soumu.go.jp/main_sosiki/cybersecurity/wi-fi/) (checked: 2026-12-15)
- NTT East "Failures, outages and disasters": [Page](https://www.ntt-east.co.jp/info/trouble.html) (checked: 2026-12-15)
- TP-Link "About router speeds": [Page](https://www.tp-link.com/jp/support/faq/690/) (checked: 2026-12-15)
- RFC 2131 "Dynamic Host Configuration Protocol": [Page](https://www.rfc-editor.org/rfc/rfc2131) (checked: 2026-12-15)
