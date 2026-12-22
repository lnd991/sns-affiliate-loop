---
layout: post
title: "Check order when a monitor isn't detected"
description: "When the PC doesn't recognize a monitor: split the symptom, check cables and connectors, the monitor's input selection, test with other devices, then Windows settings and drivers."
category: device
translation_key: monitor-not-detected
lang: en
permalink: /en/2026/12/15/monitor-not-detected/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-56025.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%83%A2%E3%83%8B%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

You connected a monitor but it doesn't appear in Windows display settings; only the second one isn't recognized. This state isn't necessarily a fault. Sometimes the connection just isn't being established somewhere: cable, connector, input selection, or PC-side settings. Here is the order for checking from upstream.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="For monitor detection, check in order: connection and connector, input selection, another device, Windows settings, driver">
<defs><marker id="arr-monitor-not-detected" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="80" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. Connection</text>
<path d="M155 75H165" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-monitor-not-detected)"/>
<rect x="170" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="240" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. Input selection</text>
<path d="M315 75H325" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-monitor-not-detected)"/>
<rect x="330" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="400" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. Other device</text>
<path d="M475 75H485" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-monitor-not-detected)"/>
<rect x="490" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="560" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. Windows settings</text>
<path d="M635 75H645" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-monitor-not-detected)"/>
<rect x="650" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="720" y="82" text-anchor="middle" fill="#ffffff" font-size="15">5. Driver</text>
</svg>
<figcaption>Start from the connection, and deal with the spot where you find the problem.</figcaption>
</figure>

## Split the symptom before checking

Even when you just say "no image," the place where it stops differs. Splitting the symptom first narrows where to look.

| Symptom | Where to suspect | First thing to check |
| --- | --- | --- |
| Screen completely black | Power, cable | Power light and connection |
| Menu appears but it's not in PC settings | Connector, input selection, driver | Cable type and where it's plugged |
| Only the second monitor isn't recognized | Number of video outputs, dock | Number of ports and peripherals |

## Check cables and connectors from upstream

First, remove peripherals like docks, dongles and adapters. Microsoft's support information says these can cause conflicts when connected. Replug both ends of the cable, and check for bent connectors or damaged jacket. If it displays with a swapped cable, the original cable was the cause.

On a desktop PC, check that you're plugged into the graphics card's outputs, and if there are several, try another (Microsoft). Not every USB Type-C port can output video. Dell's support information says you can check support from the logo under the connector, and gives 10 W and 5 W USB ports as examples of no video support. When wiring is a mess, [the cable management article](/sns-affiliate-loop/en/2026/12/09/iteration-085-home-office-cable-management/) is also a useful reference.

## Check the monitor-side input selection and settings

Check that the input selection matches the port the cable is in. If you're plugged into HDMI 2 but the monitor stays on HDMI 1, it can't receive the signal. Dell's support information also walks through resetting to factory defaults from the on-screen menu (OSD). At minimum brightness, it can also look as if nothing is displayed.

## Narrow down with another monitor and another PC

If changing cables and ports doesn't help, try both directions: connect the monitor to another PC, and connect another monitor to the same PC. Microsoft's support information says using the external monitor with another system can isolate the problem, and Dell also advises swapping with another monitor. If it displays on another PC, the PC side; if not, the monitor side is more likely. If a dock or adapter is in between, also check with it removed. If the monitor merely shows "no signal," [the no-signal troubleshooting article](/sns-affiliate-loop/en/2026/12/15/iteration-145-device-monitor-no-signal/) is also a useful reference.

## Check Windows settings and drivers

When the PC is running but the monitor doesn't appear, look at the Windows side too. Press Windows key + P and check that "Extend" is selected (Microsoft). If display settings has a "Detect" button, press it to try re-detection. In Device Manager's "Display adapters," you can check the manufacturer and whether there is a warning mark.

Next, Windows key + Ctrl + Shift + B can sometimes reset the graphics driver (Microsoft). If nothing changes, restart; if it still fails, consider rolling back or reinstalling the display driver. A rollback can help if the problem started after an update; otherwise install the latest driver from the maker's official site (Microsoft, Dell). For display adjustments, [the refresh rate settings article](/sns-affiliate-loop/en/2026/12/13/monitor-refresh-rate-checklist/) is also a useful reference.

If it's still not recognized, boot into Safe Mode and check the display. Dell's support information says that if it works normally in Safe Mode, resident programs or drivers may be the cause. Note the model number, connection type, when the symptom started and what you tried, contact the maker, and check the warranty period and repair desk on the official support page.

## Summary

- Split the symptom into "no image," "not in settings" and "only the second one"
- Remove docks and adapters, and check cables and connectors (including Type-C video support)
- With another monitor and another PC, decide monitor vs PC
- Try Windows key + P, driver reset, update and restart; if it isn't fixed, record it and contact support

## References

- Microsoft "Troubleshoot external monitor connections in Windows": [Page](https://support.microsoft.com/ja-jp/windows/hardware/display-graphics/troubleshoot-external-monitor-connections-in-windows) (checked: 2026-12-15)
- Dell "How to troubleshoot display or video issues on a Dell monitor": [Page](https://www.dell.com/support/kbdoc/ja-jp/000132354) (checked: 2026-12-15)
- Dell "No display or video when connecting a monitor using a USB Type-C port": [Page](https://www.dell.com/support/kbdoc/ja-jp/000217958/no-display-or-video-when-connecting-monitor-using-a-usb-type-c-port) (checked: 2026-12-15)
