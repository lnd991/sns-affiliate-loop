---
layout: post
title: "When a USB device is not recognized — isolating from the port and cable in order"
description: "When a USB device is not recognized, this organizes the steps in order: checking another port and removing the hub, swapping the cable, checking the state in Device Manager, and isolating on another PC."
category: device
translation_key: usb-device-not-recognized
lang: en
permalink: /en/2026/12/15/usb-device-not-recognized/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-56024.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB-C%20hub&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When a USB device does not respond after you plug it in, it is often not the device's fault but the port, cable or hub. Start with the least-effort isolation, such as connecting directly to another port. Checking the state in Device Manager makes it easier to narrow down the cause. This article contains affiliate advertising (product links).

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="When a USB device is not recognized, check in the order of another port and direct connection, swapping the cable, Device Manager, then checking on another PC">
<defs><marker id="arr52007" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Port / direct</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52007)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Swap cable</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52007)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Check device</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52007)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Another PC</text>
</svg>
<figcaption>Not a few devices become unstable through a hub. Try a direct connection once.</figcaption>
</figure>

## Try connecting directly to another port

If you are using a USB hub, remove it and connect directly to a port on the PC. Also change to another port, such as a rear port rather than a front one. Check whether the device is powered on, and whether models with a switch have it turned on. Microsoft's USB-C support also advises checking with another port or cable. When replugging, check the connector orientation and any trapped debris.

## Try swapping the cable

A charge-only cable cannot carry data, and that can be why the device is not recognized. Try a data-transfer-capable cable. If the cable is too long or broken partway, compare with a shorter different cable. USB-C cables differ by product in transfer speed and video output support, so trying the cable that came with the device is the surest option. If swapping the cable fixes it, the device itself is not faulty.

## Check the state in Device Manager

Open Device Manager and check whether the device name appears, and whether there are warning marks or unknown devices. Microsoft's "Error codes in Device Manager in Windows" lists the possible causes and remedies for each error code. If it is not in the list, restart the PC and plug it in again. It is safest to update the driver from the maker's official page.

## Isolate from the symptom

| Symptom | Suspect | What to check |
| --- | --- | --- |
| Not recognized only through a hub | Hub / power supply | Remove the hub and connect directly |
| Charges but no data | Cable | Switch to a data-transfer-capable cable |
| Warning mark shown | Driver / error code | Check the code in Device Manager |
| Not recognized on any PC | The device itself | Consider a damaged connector or fault |

## Judge after trying on another PC

Whether the same device is recognized on another PC separates the PC side from the device side. Conversely, trying another USB device on the current PC is also useful. If it is not recognized on any PC, the cable or connector may be damaged, or the device may be faulty. Tell the maker's support the steps you tried and the error display when you consult them. For a device whose data you need to keep, consult them rather than forcing it apart.

## Summary

- Remove the hub and connect directly to another port on the PC
- Try a data-transfer-capable cable
- Check for warning marks or error codes in Device Manager
- If it is not recognized on another PC either, consider a device-side fault and contact the maker

For PC care, see also [Maintaining your work-from-home PC](/sns-affiliate-loop/en/2026/12/09/iteration-079-home-office-pc-maintenance/); for judging a used PC, [Used PCs and Windows 11](/sns-affiliate-loop/en/2026/12/09/iteration-066-used-pc-windows11/).

Also worth reading: [Checking when a device drops through a USB hub: isolating by removing the hub and connecting directly](/sns-affiliate-loop/en/2026/12/15/usb-hub-device-drop/), [Checking when your phone charges slowly: separating cable, charger and temperature in order](/sns-affiliate-loop/en/2026/12/15/smartphone-charging-slow/)

## References

- Microsoft Support: Fix USB-C problems in Windows: [Page](https://support.microsoft.com/en-us/windows/hardware/usb/fix-usb-c-problems-in-windows) (checked: 2026-12-15)
- Microsoft Support: Error codes in Device Manager in Windows: [Page](https://support.microsoft.com/en-us/windows/hardware/drivers/error-codes-in-device-manager-in-windows) (checked: 2026-12-15)
