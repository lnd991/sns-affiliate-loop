---
layout: post
title: "Check order when a keyboard isn't detected"
description: "When a keyboard doesn't respond or isn't recognized, check in order: connection and battery, wireless pairing, Device Manager, and testing on another PC, based on Microsoft's support information."
category: device
translation_key: keyboard-not-detected
lang: en
permalink: /en/2026/12/15/keyboard-not-detected/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52002.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=keyboard%20not%20detected&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

You open your PC in the morning and the keyboard doesn't respond; you type but the screen doesn't change. At times like that, the cause isn't necessarily a broken keyboard. Often something has stalled: the USB connection, the battery, wireless pairing, or the driver. Here is the order for narrowing it down from the least burdensome checks.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="When a keyboard isn't detected, look in order: connection and battery, pairing, Device Manager, another PC">
<defs><marker id="arrKeyboardNotDetected" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Connection/battery</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrKeyboardNotDetected)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Pairing</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrKeyboardNotDetected)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="13">3. Device Manager</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrKeyboardNotDetected)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Another PC</text>
</svg>
<figcaption>Check from upstream to downstream, and deal with the cause at the stage where you find the problem.</figcaption>
</figure>

## First split "where it is stuck"

The first place to look changes with the symptom. Splitting by whether the lights come on, and whether it's only some keys or all of them, avoids detours.

| Symptom | Suspected cause | First place to check |
| --- | --- | --- |
| Lights on but no characters | OS recognition, app settings | Device Manager, another app |
| No lights either (wired) | Cable, USB port, hub | Another USB port, cable |
| No lights either (wireless) | Battery, pairing, receiver | Battery, receiver, Bluetooth |

## Start with the connection and power

Microsoft's support pages advise basic checks first.

- Unplug the USB cable, wait a moment for Windows to release the driver, then plug it back in
- Try another USB port
- If using a USB hub, check whether it has its own power; if not fixed, remove the hub and connect directly to the PC
- Check the cable for damage
- For battery-powered models, check whether the battery is charged or new
- Check for dirt covering the keys or sensors

For an external keyboard, suspect the USB connection first. Troubleshooting USB devices in general is gathered in [when a USB device isn't recognized](/sns-affiliate-loop/en/2026/12/15/usb-device-not-recognized/).

## For wireless, look at pairing and battery

Bluetooth keyboards sometimes stop responding when the battery runs low. Microsoft's support pages walk through pressing the reset button on the bottom, and unplugging the USB receiver for about 10 seconds before plugging it back in.

For Bluetooth, remove the device once in "Bluetooth & devices" in settings, then pair it again. Turning airplane mode on for 10–15 seconds and back off, or temporarily turning off other Bluetooth devices, is also effective. If the pairing light blinks three times and goes out, it may already be connected to another nearby PC. Bluetooth troubleshooting explains that devices on USB 3.0 ports can also interfere with Bluetooth.

## Check the state in Device Manager

Next, see whether Windows recognizes the keyboard. Open Device Manager and check whether the "Keyboards" entry has a warning mark. You can update drivers from Windows Update or from "Update driver" in Device Manager. If a restart is requested, test again after restarting. For wireless devices, the Bluetooth adapter's driver can also be the cause.

If it is recognized but input lags or repeats on its own, the troubleshooting is gathered in [when keyboard input lags or repeats on its own](/sns-affiliate-loop/en/2026/12/15/keyboard-input-lag/).

## Compare with another keyboard and another PC

Finally, split keyboard vs PC. Check in both directions: connect another keyboard to this PC, and connect this keyboard to another PC. Microsoft's support pages explain that if it doesn't work on another PC either, the device may need replacing. Note, though, that some devices need their own dedicated driver, so interpret the result with care.

If only some keys don't respond, or only symbol input is odd, the layout setting may be off rather than the keyboard being broken. [The checklist for checking JIS and US keyboard layouts](/sns-affiliate-loop/en/2026/12/13/keyboard-jis-us-layout-checklist/) is also a useful reference.

## Summary

- Narrow down in the order: connection and battery → pairing → Device Manager → another PC
- First try removing the hub and connecting directly, and switching to another USB port
- For Bluetooth, remove the device and re-pair; for a receiver, unplug it for about 10 seconds
- If it isn't fixed, contact the maker's support and check the warranty terms

## References

- Microsoft Support "Mouse and keyboard problems in Windows": [Page](https://support.microsoft.com/windows/mouse-and-keyboard-problems-in-windows-94b4ca7b-4f2f-077e-4eb4-f7b4ecdf4f61) (checked: 2026-12-15)
- Microsoft Support "Troubleshoot problems with your Microsoft mouse or keyboard": [Page](https://support.microsoft.com/topic/troubleshoot-problems-with-your-microsoft-mouse-or-keyboard-5afe478d-6402-d72b-93b9-e4235fd5c4cd) (checked: 2026-12-15)
- Microsoft Support "Fix Bluetooth problems in Windows": [Page](https://support.microsoft.com/en-us/topic/723e092f-03fa-858b-5c80-131ec3fba75c) (checked: 2026-12-15)
