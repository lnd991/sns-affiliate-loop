---
layout: post
title: "When devices drop through a USB hub — isolating by removing the hub and connecting directly"
description: "When devices like keyboards or storage drop through a USB hub, this guide isolates it in the order of connecting directly without the hub, the port and cable, power, and Device Manager."
category: device
translation_key: usb-hub-device-drop
lang: en
permalink: /en/2026/12/15/usb-hub-device-drop/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-53007.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB%E3%83%8F%E3%83%96&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When only the devices connected through a hub drop midway, it is not necessarily a failure of the devices themselves. The connection through the hub may be unstable in terms of power or transfer. First remove the hub and connect directly to the PC to isolate the cause.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="When devices drop through a USB hub, check removing the hub, the port and cable, power, and errors, in that order">
<defs><marker id="arr53007" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Remove hub</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53007)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Port/cable</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53007)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Check power</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53007)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Look at errors</text>
</svg>
<figcaption>One move, removing the hub, separates a hub problem from a device problem.</figcaption>
</figure>

## Remove the hub and connect directly

Connect the device in question directly to a port on the PC, without the hub. For storage and similar devices, check the removal procedure for data safety before reconnecting. If it is stable when connected directly, the hub, cable or power is suspect. If it still drops when connected directly, suspect the device or cable.

## Change the port and cable

Try another port on the PC, and swap in another cable to compare. Microsoft's "Fix USB-C problems in Windows" advises reviewing ports and cables as part of checking a USB-C device connection. Check connectors for looseness or dirt visually with the power off. Don't insert metal objects to clean them.

## Check the hub's power and connected devices

For a hub with an AC adapter, check that the adapter is properly connected. If several high-power devices are connected to the hub, only a specific device may drop. Remove connected devices one at a time and see which combination causes the drop. If devices drop right after waking from sleep, also note whether reconnecting brings them back.

## Narrow it down from the symptoms

| Symptom | Suspect | What to check |
| --- | --- | --- |
| Stable when connected directly | Hub / power | The hub alone, AC adapter |
| Stable on another port | Port / cable | Another port, another cable |
| Only a specific device drops | That device | Direct connection, another PC |
| Drops only right after waking | Connection state | Reconnect, restart |

## Check errors in Device Manager

In Device Manager, look for yellow warning marks or unknown devices. Microsoft's "Error codes in Device Manager in Windows" explains what the error codes mean. Check recommended drivers with Windows Update, and if it isn't fixed, note the model number of the device and whether it reproduces when connected directly, then contact the manufacturer.

## Summary

- First remove the hub and compare by connecting directly to the PC
- Change the port and cable to separate problems on the connection side
- Check the hub's power and the combination of connected devices
- Check Device Manager errors and note the conditions for reproducing

For choosing peripherals, [choosing peripherals for working from home](/sns-affiliate-loop/en/2026/12/09/iteration-105-home-office-peripherals/), and for checking the PC side, [PC maintenance for working from home](/sns-affiliate-loop/en/2026/12/09/iteration-079-home-office-pc-maintenance/) are also helpful.

## References

- Microsoft Support "Fix USB-C problems in Windows": [Page](https://support.microsoft.com/en-us/windows/hardware/usb/fix-usb-c-problems-in-windows) (checked: 2026-12-15)
- Microsoft Support "Error codes in Device Manager in Windows": [Page](https://support.microsoft.com/en-us/windows/hardware/drivers/error-codes-in-device-manager-in-windows) (checked: 2026-12-15)
- Microsoft Support "Automatically get recommended and updated hardware drivers": [Page](https://support.microsoft.com/en-us/windows/hardware/drivers/automatically-get-recommended-and-updated-hardware-drivers) (checked: 2026-12-15)
