---
layout: post
title: "Troubleshooting a keyboard that keeps disconnecting — check wired, wireless, then power saving"
description: "When a keyboard cuts out mid-use or keeps reconnecting, work through it in order: record the symptom, check the wired connection and power, check USB power-saving settings, check wireless batteries and interference, then check drivers."
category: device
translation_key: keyboard-connection-drops
lang: en
permalink: /en/2026/12/15/keyboard-connection-drops/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52007.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=keyboard%20connection%20drops&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

While you work, the keyboard suddenly stops responding, then comes back a few seconds later. After a while it drops again. With this "connects and disconnects" symptom, the likely cause is different from when the keyboard isn't recognized at all. Microsoft's support information also walks through checking connection, batteries, radio, power saving and drivers in order. Here we narrow it down from the least burdensome checks while recording how it drops.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="When a keyboard keeps disconnecting, check in order: record the symptom, connection and power, power-saving settings, radio and drivers">
<defs><marker id="arrKeyboardConnectionDrops" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Record symptom</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrKeyboardConnectionDrops)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Connection/power</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrKeyboardConnectionDrops)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Power saving</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrKeyboardConnectionDrops)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. Radio/driver</text>
</svg>
<figcaption>Change one condition at a time, and record how the dropout changes as you go.</figcaption>
</figure>

## First split and record "how it drops"

Even with the same "disconnect," the way it comes back changes where to suspect. Use the table below as a guide and jot a one-line note of the symptom; it makes comparisons easier when it happens again.

| Symptom | Where to suspect | What to check first |
| --- | --- | --- |
| Wired, drops occasionally, returns after replugging | Cable, USB port, hub | Connect directly to another port |
| Wireless, drops occasionally, stable after battery change | Battery, receiver | Battery level, reseating the receiver |
| Drops only right after waking from sleep | Power-saving settings | Device power management |
| Drops only during certain work or after adding devices | Load, radio interference | Nearby USB 3.0 or Bluetooth devices |

## For a wired keyboard, start with the connection and power

Microsoft's support advises unplugging the USB cable, waiting a while for the driver to be released, then plugging it back in, and trying another USB port. If you use a hub, check whether it has its own power supply; if that doesn't fix it, remove the hub and connect directly to the PC. Also check the cable for damage and the connector for looseness.

If only some keys don't respond, suspect causes other than connection, such as dirt between the keys. Power off before checking. Detailed steps for drops that happen only through a hub are gathered in [what to check when devices drop via a USB hub](/sns-affiliate-loop/en/2026/12/15/usb-hub-device-drop/).

## Review USB power-saving settings

Windows has "USB selective suspend," which pauses unused USB ports. In Microsoft's driver documentation it is enabled by default, and disabling it is not strongly recommended. So rather than turning power saving off wholesale, look at the settings for the device that has the problem.

In Device Manager, open the keyboard or Bluetooth adapter, uncheck "Allow the computer to turn off this device to save power" on the "Power Management" tab, and see how it behaves. Also check that the taskbar's power-saving mode (Energy Saver) isn't on. If it drops only right after waking from sleep, this check tends to help.

## For wireless, check batteries and radio

A wireless keyboard tends to drop when the battery weakens. If it's rechargeable, charge it; if it's battery-powered, try a fresh one and compare. Pulling the USB receiver for about 10 seconds and plugging it back in re-establishes the connection. Models with a reset button on the bottom or receiver can also be reset.

For Bluetooth, Microsoft's support explains that unshielded USB devices plugged into nearby USB 3.0 ports can interfere with Bluetooth. Try moving the keyboard closer to the PC, removing nearby USB or other Bluetooth devices, or turning airplane mode on briefly and back off. If nothing improves, remove the device in settings and pair it again.

## Update drivers and keep the reproduction conditions

Finally, check drivers. Look for warning marks in Device Manager and update via Windows Update or "Update driver." The Bluetooth adapter can also be the cause, so check the latest version on the PC maker's official site too.

If it isn't fixed, note the following and contact the maker's support:

- How often it drops, and how long until it returns
- Wired or wireless, and the keyboard model name
- What you did right before the drop (waking from sleep, plugging peripherals, etc.)
- Results of trying another USB port or another PC

If it drops on another PC too, suspect the keyboard; if only on this PC, suspect the PC or its connection environment. The procedure for when it isn't recognized at all is gathered in the [check order for when a keyboard isn't detected](/sns-affiliate-loop/en/2026/12/15/keyboard-not-detected/). For choosing a keyboard itself, [mice and keyboards for remote work](/sns-affiliate-loop/en/2026/12/09/iteration-088-home-office-input-devices/) is also a useful reference.

## Summary

- Record how it drops, and split cases by wired, wireless, and timing after wake
- For wired, change port, cable and hub one at a time
- For power saving, don't disable everything; look at the individual device's power management
- For wireless, check battery, receiver and radio interference
- Update drivers, note the reproduction conditions, and contact support

## References

- Microsoft Support "Mouse and keyboard problems in Windows": [Page](https://support.microsoft.com/en-us/windows/hardware/input-devices/mouse-and-keyboard-problems-in-windows) (checked: 2026-12-15)
- Microsoft Support "Bluetooth keeps disconnecting in Windows": [Page](https://support.microsoft.com/en-us/windows/hardware/bluetooth/bluetooth-keeps-disconnecting-in-windows) (checked: 2026-12-15)
- Microsoft Support "Fix Bluetooth problems in Windows": [Page](https://support.microsoft.com/en-us/topic/723e092f-03fa-858b-5c80-131ec3fba75c) (checked: 2026-12-15)
- Microsoft Learn "USB Selective Suspend": [Page](https://learn.microsoft.com/en-us/windows-hardware/drivers/usbcon/usb-selective-suspend) (checked: 2026-12-15)
