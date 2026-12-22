---
layout: post
title: "Troubleshooting a microphone that keeps disconnecting"
description: "For symptoms like the mic dropping only during meetings or not working after waking from sleep: record how it drops, check the connection type, Windows power saving and drivers, then app settings."
category: device
translation_key: microphone-connection-drops
lang: en
permalink: /en/2026/12/15/microphone-connection-drops/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52010.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%83%9E%E3%82%A4%E3%82%AF&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Only the microphone stops working during a meeting. Input disappears after waking from sleep. Even with the same "connection drops," the cause differs: the cable, USB power saving, Bluetooth, apps competing for the device. Before buying a replacement, narrow it down starting from a record of how it drops.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="When the mic disconnects: record how it drops, check connection type, power-saving settings, then apps and other devices">
<defs><marker id="arr-microphone-connection-drops" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Record drops</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-connection-drops)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Connection type</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-connection-drops)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Power saving</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-connection-drops)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Apps/devices</text>
</svg>
<figcaption>Record how it drops, check by connection type, and finally separate apps from devices.</figcaption>
</figure>

## First note how it drops

First, put the symptom into words. Write down the time it dropped and how long until it returned, whether it comes back by itself, whether it's only during meetings, only after sleep, only the mic or all audio.

- Drops after idle → possibly the device is being stopped by power saving
- Drops while talking → cable, connector, or load
- Drops when switching apps → several apps competing

Writing down the operations that reproduce it lets you try changes one at a time and compare effects.

## Split where to look by connection type

| Connection | Common way it drops | Where to look first |
| --- | --- | --- |
| USB, USB-C | Drops when the cable or hub moves | Port, cable, hub |
| 3.5 mm | Drops depending on plug angle, one side only | Insertion, extension, adapter |
| Bluetooth | Drops when moved away, drops after sleep | Power saving, driver, connected device |

Insert 3.5 mm fully, and also compare with the extension or adapter removed. Microsoft's guidance says pink is microphone input and green is audio output. For Bluetooth, remove the device once and add it again.

## For USB, suspect the port and hub

For USB, first remove the hub and connect directly. Insufficient power or a bad port can cause only the microphone to drop. Try another USB port, preferably a direct port on the back of the PC, and compare with a different cable. If other devices on the same hub drop at the same time, the hub is the problem. For details, see [when devices drop via a USB hub](/sns-affiliate-loop/en/2026/12/15/usb-hub-device-drop/).

## Check Windows power saving and drivers

If it drops after waking from sleep or after idle, suspect power saving. Microsoft lists power-saving settings, old drivers and temporary glitches as causes of Bluetooth disconnects.

1. Temporarily turn off battery saver (Energy Saver)
2. In Device Manager, open the target device's (microphone, USB root hub, Bluetooth device, etc.) "Properties" → "Power Management" and uncheck "Allow the computer to turn off this device to save power"
3. For Bluetooth, restart the "Bluetooth Support Service" in `services.msc`
4. Update the audio device or Bluetooth drivers

Note that USB selective suspend is enabled by default, and disabling it entirely is not recommended (Microsoft's documentation for driver developers). Make changes one at a time and revert any with no effect.

To reinstall a driver, right-click the audio device in Device Manager, choose "Uninstall device," check "Delete the driver software for this device," and restart. Windows will try to reinstall it, so also check Windows Update.

## Check app competition and Bluetooth

If the connection continues but it drops only during meetings, look at the app side too.

- Is the meeting app's input set to the intended mic, and is it not muted?
- Are a recording app or another meeting app open at the same time?
- In a browser, is mic permission granted for the site?
- In the sound settings, is the recording device enabled, and is input volume not extremely low?

A Bluetooth microphone may switch to another PC or smartphone it is still connected to. Disconnect devices you aren't using. On headsets, "Headset" and "Headphones" are sometimes listed separately, and using the mic can switch some models into call mode. For that difference, see [troubleshooting a headset that keeps disconnecting](/sns-affiliate-loop/en/2026/12/15/headset-connection-drops/) as well. If sound doesn't come back, try restarting "Windows Audio" and "Windows Audio Endpoint Builder."

## If it isn't fixed, narrow it down with another device

- Try another microphone on the same PC → if it doesn't drop, the microphone
- Try the same microphone on another PC → if it doesn't drop, the PC
- Compare hub vs direct and different ports → a difference points to the hub or port

If it drops on any PC, suspect the microphone itself, and contact the maker with your notes on how it drops and the steps you tried. If it isn't recognized at all, check the input and permissions in [check order when a microphone isn't detected](/sns-affiliate-loop/en/2026/12/15/microphone-not-detected/).

## Summary

- Record when it dropped, how it returned, which app, and whether it involved sleep
- Check the port, connector and Bluetooth for each connection type
- Look in the order: power saving, drivers, apps, Bluetooth connection target
- With another mic, another PC and the hub, separate the device side from the PC side

## References

- Microsoft Support "Fix microphone problems": [Page](https://support.microsoft.com/en-us/windows/hardware/drivers/fix-microphone-problems) (checked: 2026-12-15)
- Microsoft Support "Bluetooth keeps disconnecting in Windows": [Page](https://support.microsoft.com/en-us/windows/hardware/bluetooth/bluetooth-keeps-disconnecting-in-windows) (checked: 2026-12-15)
- Microsoft Support "Fix sound or audio problems in Windows": [Page](https://support.microsoft.com/en-us/windows/hardware/audio/fix-sound-or-audio-problems-in-windows) (checked: 2026-12-15)
- Microsoft Learn "USB Selective Suspend": [Page](https://learn.microsoft.com/en-us/windows-hardware/drivers/usbcon/usb-selective-suspend) (checked: 2026-12-15)
