---
layout: post
title: "When a laptop won't charge — isolate power, cable, temperature and settings in order"
description: "When a laptop won't charge or the battery level doesn't increase: check the power supply and adapter, cable and port, temperature, and OS settings and battery condition, in that order."
category: device
translation_key: iteration-148-device-laptop-not-charging
lang: en
permalink: /en/2026/12/15/iteration-148-device-laptop-not-charging/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51004.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=AC%E3%82%A2%E3%83%80%E3%83%97%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

"Plugged in, not charging," no light, no increase in battery level. Laptop charging trouble isn't necessarily battery wear. Splitting the check into power supply and adapter, cable and port, temperature, and OS settings narrows the cause before you buy a replacement. Save your work first.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="When not charging, check power, cable, temperature, settings in that order">
<defs><marker id="arr148" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. Power, adapter</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr148)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. Cable, port</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr148)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. Temperature</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr148)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. Settings, battery</text>
</svg>
<figcaption>Check from the top down and address the layer where the problem is found.</figcaption>
</figure>

## First, sort the symptoms

The place to look changes with the type of symptom.

| Symptom | Suspect | First thing to check |
| --- | --- | --- |
| Light off, not recognized | Power, adapter, cable | Verify power with another device, try the included adapter |
| Recognized but level doesn't rise | Temperature, charge limit, battery | Note body heat, charge limit, battery condition |
| Level goes up and down, stops midway | Port or cable contact | Cable, insertion direction, port dirt |
| Only certain locations won't charge | Power strip, wiring | Plug directly into the wall outlet and compare |

## Check the power supply and adapter

Plug another device into the same outlet to verify power, and if you're going through a power strip, plug directly into the wall. Use the included adapter for the laptop and check the model number. On USB-C-powered models, the charger and PC negotiate the power. As the USB-IF explains, the maximum 240W only works with a cable rated for it, so a matching shape isn't necessarily enough. Stop using an adapter that is unusually hot, deformed or smells.

## Try other cables and ports

USB Type-C plugs in either way, but the same shape doesn't mean the same power capability. Try in order: the included cable, a cable marked as supporting power delivery, and another device's cable. Don't poke dust in the port with a metal pin; remove it with a dry cloth or air. Some models have designated charging ports, so try all of them if there are several. For choosing a charger, [Checking a USB-C charger before you buy](/sns-affiliate-loop/en/2026/12/11/usb-charger-checklist/) is also useful.

## Suspect the temperature

While charging, both the laptop and adapter get warm, and heat builds up on a blanket or in a closed case. Apple says charging may pause at extreme temperatures and that environments above 35°C may harm battery capacity. It gives 16–22°C as comfortable room temperature and 10–35°C as the MacBook operating range. Ranges differ by maker, but avoiding places where heat builds up is a common basic. When it's hot, stop charging and let it cool to room temperature on a well-ventilated desk. General handling is organized in [Checking laptop battery care before you buy](/sns-affiliate-loop/en/2026/12/12/laptop-battery-care-checklist/).

## Record settings and battery condition

On Windows, `powercfg /batteryreport` outputs an HTML battery usage report, and `powercfg /energy` analyzes power efficiency and battery-life issues. The reports are useful material when consulting support. Also check whether the maker's utility has a low charge limit set. How to read the battery gauge is summarized in [Checklist for reading laptop battery level](/sns-affiliate-loop/en/2026/12/13/laptop-battery-gauge-checklist/). Update the OS, drivers and BIOS/UEFI following the maker's official site.

## When to stop and consult support

With these symptoms, don't keep charging; contact the maker's support.

- The bottom or palm rest is bulging, or the screen is hard to close
- A burnt smell, discoloration or smoke
- Too hot to touch with bare hands
- It powers off while charging or keeps restarting

When consulting, tell them the model number, adapter and cable, the conditions that trigger the symptom, what you've tried, and the `powercfg /batteryreport` results. Check the warranty period and repair desk on the official site and with your purchase documents.

## Summary

- When it won't charge, isolate in the order power/adapter → cable/port → temperature → settings/battery
- Even with the same-shape USB-C, charger and cable power capability isn't the same
- Charging may stop at extreme temperatures
- If there's bulging, a strange smell or abnormal heat, stop using it and consult support

Also worth reading: [when the monitor won't power on — checking the power cable and input source](/sns-affiliate-loop/en/2026/12/15/monitor-no-power/)

## References

- USB Implementers Forum "USB Charger (USB Power Delivery)": [Page](https://www.usb.org/usb-charger-pd) (checked: 2026-12-15)
- USB Implementers Forum "USB Type-C® Cable and Connector Specification": [Page](https://www.usb.org/usb-type-cr-cable-and-connector-specification) (checked: 2026-12-15)
- Microsoft Learn "Powercfg command-line options": [Page](https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/powercfg-command-line-options) (checked: 2026-12-15)
- Apple "Maximizing Battery Life and Lifespan": [Page](https://www.apple.com/batteries/maximizing-performance/) (checked: 2026-12-15)
