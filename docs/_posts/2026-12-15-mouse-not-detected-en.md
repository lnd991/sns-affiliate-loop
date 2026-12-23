---
layout: post
title: "Check order when the mouse is not recognized — isolating connection, pairing and driver in turn"
description: "When the mouse doesn't respond or isn't recognized, a step-by-step check in the order of USB port and cable, wireless pairing, Device Manager, and isolation with another PC, based on Microsoft's support information."
category: device
translation_key: mouse-not-detected
lang: en
permalink: /en/2026/12/15/mouse-not-detected/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-56021.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=computer%20mouse&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When the mouse doesn't respond, the cause is not necessarily the mouse itself. Often something is stuck somewhere in power, the USB port, a hub, the battery, pairing or the driver. Here, based on Microsoft's support information, we organize the checks in the order of least effort. This article contains affiliate advertising (product links).

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="When the mouse is not recognized, check in the order of connection and power, pairing, driver, and another PC">
<defs><marker id="arr-mouse-not-detected" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Connection and power</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mouse-not-detected)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Pairing</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mouse-not-detected)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Driver</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mouse-not-detected)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Check on another PC</text>
</svg>
<figcaption>Check from left to right, and fix the spot where you find the cause.</figcaption>
</figure>

## First split the symptoms

Even when you just say "not recognized," where to look depends on the symptom.

| Symptom | Suspect | First thing to do |
| --- | --- | --- |
| No light at all | Power, cable, battery | Plug directly into another port, replace the battery |
| Light on but no cursor | Recognition, driver | Look at Device Manager |
| Only a Bluetooth mouse won't connect | Pairing | Remove it once and add it again |
| Works on another PC | The PC side | Check the port and driver |

## Check connection and power

First, check whether power is reaching it and whether it is picked up as a USB device. Microsoft's support also advises unplugging the USB cable, waiting a moment, and replugging after the driver is released.

- Wait about 10 seconds, then plug it back in
- Try another USB port (front/back, USB 2.0/3.0)
- Remove the hub and connect directly; if you use a hub, check its power
- Check the cable for damage, a dead battery, insufficient charge, the power switch on the bottom, and dirt on the sensor

## Check the wireless connection

Unplug the receiver for 10 seconds and plug it back in. If there is a reset button on the bottom or the receiver, press it. For Bluetooth, check that it is on in Settings > Bluetooth & devices, and if it doesn't appear in the list, set device discovery to "Advanced." If that still fails, "Remove device" and add it again. If Bluetooth itself is suspect, run the troubleshooter and update the adapter driver.

## Check the state in Device Manager

When there is no cursor, right-click Start to open Device Manager and look at "Mice and other pointing devices," "Human Interface Devices" and "Universal Serial Bus controllers." For items with a warning mark, read the code in "Device status."

- Code 10: cannot start → update the driver
- Code 28: driver not installed → uninstall and rescan
- Code 43: reported a problem and stopped → reinstall
- Code 22: disabled → enable it

Update the driver with "Update driver" or Windows Update, and if that doesn't help, uninstall it and run "Scan for hardware changes." If the same symptom appears with all USB devices, first see [When a USB device is not recognized](/sns-affiliate-loop/en/2026/12/15/usb-device-not-recognized/).

## Isolate with another PC and another mouse

Try the same mouse on another PC. If it doesn't work there either, the mouse itself is at fault; if it works, the PC side is. Conversely, try another mouse on the current PC: if it works, the original mouse is the problem; if not, the PC side. If the cursor appears but cuts out or jumps, check the pointer speed and "Enhance pointer precision" in Settings > Bluetooth & devices > Mouse, and for details see [When the mouse cuts out](/sns-affiliate-loop/en/2026/12/15/mouse-disconnects/). If the keyboard doesn't respond either, [the article on when the keyboard is not recognized](/sns-affiliate-loop/en/2026/12/15/keyboard-not-detected/) is also worth a look.

## Summary

- Check power and USB connection first, trying port, no hub and battery in that order
- For wireless, check replugging the receiver, the reset, and re-pairing
- Use Device Manager codes to tell whether it's a driver or a disable
- Compare with another PC and another mouse to tell the unit from the PC side
- Before contacting support, note the symptoms, what you tried, and error codes

See also: [Check order when the microphone is not recognized](/sns-affiliate-loop/en/2026/12/15/microphone-not-detected/)

## References

- Microsoft Support "Mouse and keyboard problems in Windows": [Page](https://support.microsoft.com/en-us/windows/hardware/input-devices/mouse-and-keyboard-problems-in-windows) (checked: 2026-12-15)
- Microsoft Support "Change mouse settings": [Page](https://support.microsoft.com/en-us/windows/hardware/input-devices/change-mouse-settings) (checked: 2026-12-15)
- Microsoft Support "Error codes in Device Manager in Windows": [Page](https://support.microsoft.com/en-us/windows/hardware/drivers/error-codes-in-device-manager-in-windows) (checked: 2026-12-15)
- Microsoft Support "Fix Bluetooth problems in Windows": [Page](https://support.microsoft.com/en-us/windows/hardware/bluetooth/fix-bluetooth-problems-in-windows) (checked: 2026-12-15)
