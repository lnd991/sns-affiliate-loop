---
layout: post
title: "Before replacing your router — isolating the cause and preparing to carry over settings"
description: "When your router isn't working well, this organizes in order whether replacement is really needed, the support period, a copy of the settings, and checks after the swap."
category: network
translation_key: router-replacement
lang: en
permalink: /en/2026/12/15/router-replacement/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52099.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When you feel the router is slow or won't connect, replacing it is the first thing that comes to mind. But the cause is often the line, a device, or the placement, so isolating it first reduces the "it wasn't fixed" after buying. Once you decide a replacement is needed, prepare a copy of the settings and the procedure.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="For router replacement, proceed in the order of isolating the symptom, checking support, saving settings, and checking after the swap">
<defs><marker id="arr-router-replacement" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Isolate the symptom</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-replacement)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Check support</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-replacement)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Save settings</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-replacement)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Check after the swap</text>
</svg>
<figcaption>Isolate before deciding to replace; after deciding, prepare the settings copy and post-swap checks.</figcaption>
</figure>

## Before buying, isolate whether the cause is the router

First, compare the same device connected by wired LAN versus Wi-Fi. If it is slow even wired, the line, your plan, or time-of-day congestion are candidates; if only Wi-Fi is slow, you can narrow it to the radio or the device side. TP-Link explains that numbers like "300Mbps" on the product package are the maximum link speed between the router and the device, not the internet speed. NTT East Japan also explains that optical lines are best-effort, and actual throughput is affected by devices, the connection environment, and congestion. Isolating under consistent measurement conditions is summarized in [What to check when Wi-Fi speed is slow](/sns-affiliate-loop/en/2026/12/15/wifi-slow-speed/).

## Check the support period and update status

If it doesn't improve after isolating, or the device is old, check the manufacturer's support status. The Ministry of Internal Affairs and Communications' guide for households lists as measures using a Wi-Fi router whose support has not ended, keeping firmware up to date, and checking settings regularly. Support periods differ by maker and model, so note the model number and check each company's support page (e.g. [Buffalo's FAQ](https://www.buffalo.jp/support/faq/)). If it is a model that no longer receives security updates, replacing it is a decision for safety rather than speed. For how to review settings, see [The order for reviewing Wi-Fi settings](/sns-affiliate-loop/en/2026/12/15/router-settings-review/) as well.

## Confirm who owns the device

Whether the router/ONU is rented from the line operator or is a router you bought yourself changes who to contact first. For rented equipment, consult the provider before replacing it. If another router is connected behind a router you bought yourself (double router), simply reorganizing the setup can sometimes improve things.

## What to note down before swapping

| What to note | Where to check | When it is used |
| --- | --- | --- |
| SSID and password | Router admin screen, sticker on the bottom | Reconnecting devices |
| Admin screen login info | Manual, sticker on the body | Setting up the new device |
| Provider connection ID and password | Contract documents, email | Reconfiguring the internet connection |
| Static IP, port forwarding, VPN settings | Admin screen | Connecting work servers and devices |
| List of connected devices | Admin screen | Checks after the swap |
| Settings backup file | Admin screen (supported models only) | Restoring settings |

If your model can export settings, save the file as well. Support depends on the model, so confirm in the manufacturer's documentation. How to choose a new model is summarized in [The checklist before replacing your home Wi-Fi router](/sns-affiliate-loop/en/2026/12/12/router-selection-checklist/).

## Swap procedure and handling the old device

Do the swap at a time when stopping work is acceptable. Keep the old router at hand until the new device is stable, and label what is connected to each cable. Making the SSID and password the same makes it easier for devices to reconnect automatically, but if you are carrying over a weak password, change it on this occasion, and in that case plan to update each device. After the swap, check wired and wireless connections device by device, and use it for a few days to record whether there are nighttime disconnections. Initialize the old device before disposing of it, and for rental equipment follow the provider's return procedure.

## Summary

- Before replacing, isolate the cause by changing wired vs wireless, devices, and time of day
- The displayed speed is link speed; actual throughput varies with the environment and line congestion
- Check the support period and firmware update status by model number
- Note the SSID, connection info, static IP, port forwarding and so on before the swap
- Keep the old device until the new one is stable, and check device by device after the swap

Also worth reading: [Before replacing a mobile router device — checking the contract, battery, and settings handover](/sns-affiliate-loop/en/2026/12/15/mobile-router-replacement/)

## References

- Ministry of Internal Affairs and Communications "Safe Use of Wireless LAN (Wi-Fi) (Ensuring Security)": [Page](https://www.soumu.go.jp/main_sosiki/cybersecurity/wi-fi/) (checked: 2026-12-15)
- NTT East Japan "Tips for improving communication speed": [Page](https://web113.ntt-east.co.jp/selfcheck/internet/speed.html) (checked: 2026-12-15)
- TP-Link "About router speeds": [Page](https://www.tp-link.com/jp/support/faq/690/) (checked: 2026-12-15)
- Buffalo "FAQ": [Page](https://www.buffalo.jp/support/faq/) (checked: 2026-12-15)
