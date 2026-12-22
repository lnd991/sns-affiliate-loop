---
layout: post
title: "Troubleshooting a monitor that keeps disconnecting — check order when it flickers off or repeats"
description: "When the monitor image blinks out, drops when you touch the cable, or disconnects during specific work: record how it drops, check cables and connectors, power and peripherals, drivers and display settings, and whether it's the monitor or the PC."
category: device
translation_key: monitor-connection-drops
lang: en
permalink: /en/2026/12/15/monitor-connection-drops/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52006.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%83%A2%E3%83%8B%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

The monitor image blinks out and comes right back, drops when you touch the cable, disconnects only during certain work — this "disconnecting" symptom has a different likely cause from when the screen shows nothing at all. If it repeats, narrowing it down in the order cables, power and peripherals, drivers, monitor vs PC works well. Here is the order you can check without stopping your work.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="When the connection drops: record the symptom, cables and connectors, power and peripherals, drivers, test with other equipment">
<defs><marker id="arr-monitor-connection-drops" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="80" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. Record drops</text>
<path d="M155 75H165" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-monitor-connection-drops)"/>
<rect x="170" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="240" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. Cable/connector</text>
<path d="M315 75H325" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-monitor-connection-drops)"/>
<rect x="330" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="400" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. Power/peripherals</text>
<path d="M475 75H485" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-monitor-connection-drops)"/>
<rect x="490" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="560" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. Driver</text>
<path d="M635 75H645" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-monitor-connection-drops)"/>
<rect x="650" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="720" y="82" text-anchor="middle" fill="#ffffff" font-size="15">5. Other devices</text>
</svg>
<figcaption>Record how it drops, then check in order of least burden.</figcaption>
</figure>

## First record "how it drops"

Even with the same "disconnect," the trigger changes where to look. Noting the situation a few times tells you what to try next.

| How it drops | Where to suspect | First thing to try |
| --- | --- | --- |
| Drops when touching the cable or desk | Connector, cable | Replug both ends, swap in another cable |
| Drops in specific apps or work | Driver, app | Reset the driver, stop the app and compare |
| Drops after waking from sleep or a power change | Power, power-saving settings | Try another outlet, review power-saving settings |
| Drops every few seconds with no action | Monitor, PC | Narrow down with another monitor or PC |

## Suspect the cable and connector first

The first thing to check is the video cable and connector. Unplug and replug both ends, and check for bent connectors or damaged jacket. A cable pulled taut puts force on the connector and makes contact unstable, so route it with slack. [The cable management article](/sns-affiliate-loop/en/2026/12/09/iteration-085-home-office-cable-management/) is also a useful reference.

If you have a spare cable, compare whether it displays. Microsoft says that if it displays with a swapped cable, you can conclude the old cable was at fault. Choosing an HDMI cable is organized in [pre-purchase check for HDMI cables](/sns-affiliate-loop/en/2026/12/11/hdmi-cable-checklist/). Docks, dongles and adapters can also cause conflicts. Removing them and connecting directly is also effective. In the VESA DisplayPort FAQ, USB-C to DisplayPort adapters are not recommended, because they can cause reduced image quality, intermittent operation or no image.

## Remove the influence of power and peripherals

Next, remove non-video factors. Removing an external hard disk, USB devices, a printer and so on one at a time reduces the candidates (Dell support information). Try the monitor's power in another outlet. Also check whether brightness, eco settings or sleep times overlap with when it drops.

## Check drivers and display settings

If cables and peripherals are fine, check the Windows side. First reset the graphics driver with Windows key + Ctrl + Shift + B. If that doesn't fix it, restart. If it started after a recent update, roll the driver back from "Display adapters" in Device Manager (Microsoft, Dell).

If flickering continues, Microsoft's support information splits the cause by whether Task Manager itself flickers. If it flickers along with everything, it's the display driver. If the Manager is fine and only other screens flicker, an incompatible app may be the cause. Return resolution and scaling to recommended values, and if it's after an update, try reinstalling the driver. If it stays unstable, check whether the same symptom appears in Safe Mode (Dell).

## Narrow down monitor vs PC

Finally, decide whether it's the monitor or the PC. Try four things in order: change the cable, plug into another video output on the PC, use the monitor with another PC, use another monitor with the same PC. Microsoft also says using the external monitor with another system can isolate it.

If it drops with the monitor alone, reset to factory defaults from the OSD (Dell). If it drops on the PC side, review your multi-monitor setup and check whether you're plugged into the graphics card's outputs. Noting the model number, connection type, when the symptom started and what you tried speeds up support conversations. If the monitor isn't recognized at all, [check order when a monitor isn't detected](/sns-affiliate-loop/en/2026/12/15/monitor-not-detected/) is also a useful reference.

## Summary

- Record how it drops, split by trigger
- Start by replugging and swapping cables and connectors
- Remove the dock, adapters and peripherals and watch for changes
- Try driver reset, rollback and reinstall
- Decide monitor vs PC with another cable, port, monitor and PC

## References

- Microsoft Support "Troubleshoot screen flickering in Windows": [Page](https://support.microsoft.com/ja-jp/windows/hardware/display-graphics/troubleshoot-screen-flickering-in-windows) (checked: 2026-12-15)
- Microsoft Support "Troubleshoot external monitor connections in Windows": [Page](https://support.microsoft.com/ja-jp/windows/hardware/display-graphics/troubleshoot-external-monitor-connections-in-windows) (checked: 2026-12-15)
- Dell "How to troubleshoot display or video issues on a Dell monitor": [Page](https://www.dell.com/support/kbdoc/ja-jp/000132354) (checked: 2026-12-15)
- VESA "FAQ - DisplayPort": [Page](https://www.displayport.org/faq/) (checked: 2026-12-15)
