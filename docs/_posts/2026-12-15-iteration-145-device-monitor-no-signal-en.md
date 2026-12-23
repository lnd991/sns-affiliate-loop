---
layout: post
title: "Narrowing down a monitor that says 'No Signal'"
description: "When a monitor gets no signal: check power, input source, cable, port, PC settings and the monitor itself in order, and separate whether the cause is the monitor or the PC."
category: device
translation_key: iteration-145-device-monitor-no-signal
lang: en
permalink: /en/2026/12/15/iteration-145-device-monitor-no-signal/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51001.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%83%A2%E3%83%8B%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

"No Signal," "Check HDMI cable" — even when a monitor shows this, the monitor itself isn't necessarily broken. It may just be that the video signal isn't arriving somewhere between power, input source, cable and PC settings. Here's the checking order, based on maker support information.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="No-signal troubleshooting in order: power, input source, cable, another device, Windows settings">
<defs><marker id="arr145" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="80" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. Power, light</text>
<path d="M155 75H165" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr145)"/>
<rect x="170" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="240" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. Input source</text>
<path d="M315 75H325" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr145)"/>
<rect x="330" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="400" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. Cable, port</text>
<path d="M475 75H485" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr145)"/>
<rect x="490" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="560" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. Other device</text>
<path d="M635 75H645" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr145)"/>
<rect x="650" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="720" y="82" text-anchor="middle" fill="#ffffff" font-size="15">5. Windows</text>
</svg>
<figcaption>When nothing shows, check each stage in order and act at the stage where the problem is found.</figcaption>
</figure>

## Check the message shown and the power

First, read the wording on the monitor. "No Signal" means no video signal is arriving; "Check HDMI cable" points at the connection itself. Both assume the monitor is powered, so look at power first.

Dell's support information says that if the power button's indicator light isn't on, a power problem is suspected. Check that the monitor is plugged into a working outlet, and unplugging the power cord, waiting a few minutes and plugging it back in resets the power state. Microsoft's support information also says to confirm the monitor is connected, plugged in, and powered on.

## Check the input source, cable and port

Next, check that the monitor's input source matches the port the cable is actually in. If you're plugged into HDMI 2 but the monitor is still on HDMI 1, no signal is displayed.

Unplug and replug both ends of the cable, and check the connector for bends and the sheath for damage. If a different cable shows a picture, the original cable is the cause. On desktop PCs, also check that you're plugged into the graphics card's video output, not the motherboard's. If there are several video outputs, try another port.

If your cabling is a mess, the article on [cable management](/sns-affiliate-loop/en/2026/12/09/iteration-085-home-office-cable-management/) is also useful.

## Separate the monitor side from the PC side

When a new cable still shows nothing, tell apart whether the cause is the monitor or the PC. Check in two directions: connect the monitor to another PC, and connect another monitor to the same PC.

Microsoft's support information also says that using the external monitor on another system can tell the monitor side from the PC side. Dell's support information says that if the monitor shows an image on another computer, the computer's graphics card side is the suspect; if not, run the monitor's self-test. If nothing displays, consult support about repair.

Before narrowing down, detach peripherals such as docks, dongles and adapters to reduce the chance of conflicts. If the screen flickers or shows stripes, also check the article on [narrowing down screen flicker](/sns-affiliate-loop/en/2026/12/13/screen-flicker-checklist/).

## Check the Windows side

When the PC runs but the screen shows nothing, check Windows too. Press Windows key + P and see whether "Extend" is selected; output may be going only to another display.

Windows key + Ctrl + Shift + B can sometimes reset the graphics driver. If nothing changes, restart, and if that fails, consider rolling back or reinstalling the display driver. In Device Manager under "Display adapters" you can check the manufacturer and name.

For reviewing display settings, the article on [refresh rate settings](/sns-affiliate-loop/en/2026/12/13/monitor-refresh-rate-checklist/) is also useful. If Safe Mode shows a picture, resident programs or drivers may be the cause.

## Reset the monitor settings, and if it still fails

If the monitor brightness is at minimum, it can look blank even while powered on. Dell's support information describes steps like setting brightness to maximum, resetting to factory defaults from the OSD menu, and checking for physical damage.

If the symptom remains, note the model number, message, connection type and when it started, then contact the maker. Check the warranty period and repair desk on the official support page.

## Summary

- "No Signal" doesn't mean failure: it may be that the signal isn't arriving from power, input source, cable or PC settings
- Check in order: power light, input source, cable replug and swap, another port
- Try another monitor and PC to separate monitor side from PC side
- Check Windows extend mode, driver reset, brightness and factory defaults; if it's not fixed, record the model and symptom before consulting

## References

- Microsoft "Troubleshoot external monitor connections in Windows": [Page](https://support.microsoft.com/ja-jp/windows/hardware/display-graphics/troubleshoot-external-monitor-connections-in-windows) (checked: 2026-12-15)
- Microsoft "Troubleshooting blank screens in Windows": [Page](https://support.microsoft.com/ja-jp/windows/hardware/display-graphics/troubleshooting-blank-screens-in-windows) (checked: 2026-12-15)
- Dell "How to troubleshoot display or video issues on a Dell monitor": [Page](https://www.dell.com/support/kbdoc/ja-jp/000132354) (checked: 2026-12-15)
- Dell "Computer powers on but nothing displays: troubleshooting display issues": [Page](https://www.dell.com/support/contents/ja-jp/article/product-support/self-support-knowledgebase/monitor-screen-video/monitors-and-screens) (checked: 2026-12-15)
