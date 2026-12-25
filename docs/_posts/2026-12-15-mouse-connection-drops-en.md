---
layout: post
title: "Troubleshooting a mouse that keeps disconnecting — narrow the cause from how it drops and how it connects"
description: "When a mouse keeps disconnecting: narrow the cause from how it drops (returns immediately, doesn't return, only after sleep) and how it connects (wired, receiver, Bluetooth)."
category: device
translation_key: mouse-connection-drops
lang: en
permalink: /en/2026/12/15/mouse-connection-drops/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-56036.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=mouse%20connection%20drops&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

The mouse suddenly stops. It stays disconnected. It drops only after waking from sleep. The same "connection drops" can have different causes. Before buying a replacement, narrow it down from how it drops and how it connects.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Check in order: how it drops, connection type, power saving, another port">
<defs><marker id="arr-mouse-connection-drops" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Record drops</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mouse-connection-drops)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Connection type</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mouse-connection-drops)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Power saving</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mouse-connection-drops)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Other port/PC</text>
</svg>
<figcaption>Record first, then check by connection type.</figcaption>
</figure>

## First record how it drops

Record: when it dropped and how long until it returned, whether it returns, whether it's only after sleep, and whether other devices on the same port also drop. A Bluetooth mouse goes idle after 8–10 minutes of no operation and can take a few seconds to resume. That's by design, so check whether the recovery time fits.

## Split where to look by connection type

| Connection | Common way it drops | Where to look first |
| --- | --- | --- |
| Wired | Drops when moved | Cable, port, hub |
| Receiver | Drops when farther away | Position, interference, battery |
| Bluetooth | Drops after sleep | Battery, power saving, pairing |

For wired, remove the hub and connect directly to another port on the unit. When it drops via a hub, [when devices drop via a USB hub](/sns-affiliate-loop/en/2026/12/15/usb-hub-device-drop/) is also a useful reference. For the receiver, avoid under the desk or the back of the PC, and put it where there is little shielding. For Bluetooth, removing the pairing and redoing it is also effective. Note that Bluetooth pairs the mouse directly with the PC, while a receiver connects the mouse to the USB port it's plugged into. So Bluetooth-side power saving or re-pairing isn't relevant to troubleshooting a receiver connection.

## Check Bluetooth disconnects

Microsoft lists power-saving settings, old drivers and temporary glitches as causes.

1. Check the battery level and that Bluetooth is on
2. Turn battery saver off once
3. In Device Manager, on the Bluetooth device's "Power Management" tab, uncheck allowing the computer to turn it off to save power
4. Restart the "Bluetooth Support Service" in `services.msc`
5. Update the Bluetooth driver

If it doesn't appear in the list, hold the pairing button for 5–7 seconds and watch the light blink. If it doesn't blink, suspect the battery. If it blinks three times and goes out, it's connected to another nearby PC. Remove the registration on that PC and try again.

## Review USB ports and interference

Power-saving settings can also cut the connection. If via a hub, remove it and compare with a port on the unit. For USB ports, comparing with a port where other devices like the keyboard are stable makes the difference clear. Unshielded USB devices, especially those on USB 3.0 ports, can interfere with Bluetooth. Also run Windows Update. Old or incompatible drivers are a common cause of connection problems.

## If it isn't fixed, narrow it down

- Try another mouse on the same PC → if it occurs, the PC side
- Try the same mouse on another PC → if it occurs, the mouse side
- Compare hub vs direct → a difference points to the hub

Along the way, record what you tried together with the result. Notes like "dropped via the hub but not on the unit's port" or "dropped at the same time even after a battery change" keep your judgment stable.

If it's the same on any PC, suspect the mouse and contact the maker. If another mouse also drops on the same PC, check the USB port, Bluetooth adapter and drivers. If it isn't recognized, [check order when a mouse isn't detected](/sns-affiliate-loop/en/2026/12/15/mouse-not-detected/); if the cursor jumps, [when the mouse cuts out or the cursor jumps](/sns-affiliate-loop/en/2026/12/15/mouse-disconnects/) are also useful references.

## Summary

- Record how it drops before checking
- Split where to look by connection type
- Narrow down with another mouse, another PC, and with or without the hub

## References

- Microsoft Support "Bluetooth keeps disconnecting in Windows": [Page](https://support.microsoft.com/ja-jp/windows/hardware/bluetooth/bluetooth-keeps-disconnecting-in-windows) (checked: 2026-12-15)
- Microsoft Support "Troubleshoot problems with your Surface mouse or keyboard": [Page](https://support.microsoft.com/topic/5afe478d-6402-d72b-93b9-e4235fd5c4cd) (checked: 2026-12-15)
- Microsoft Support "Pair a Bluetooth device in Windows": [Page](https://support.microsoft.com/ja-jp/windows/hardware/bluetooth/pair-a-bluetooth-device-in-windows) (checked: 2026-12-15)
