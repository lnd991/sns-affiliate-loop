---
layout: post
title: "When your screen resolution changes by itself — checking settings and connections in order"
description: "When the screen resolution changes by itself, a step-by-step check of the recommended resolution in display settings, the scale, the monitor connection and input switch, and driver updates."
category: device
translation_key: display-resolution-changed
lang: en
permalink: /en/2026/12/15/display-resolution-changed/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-55001.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%83%A2%E3%83%8B%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When the screen suddenly looks small or the text looks rough, it is natural to worry the monitor has failed. In reality, the cause is often that the resolution setting changed, only the scale changed, or the connection or input switched. Check in the order that is easiest to fix. This article contains affiliate advertising (product links).

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="When the screen resolution changes, check resolution setting, scale, connection and input, and driver in that order">
<defs><marker id="arr55001" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Resolution</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr55001)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Scale</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr55001)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Connection/input</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr55001)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Driver</text>
</svg>
<figcaption>Resolution and scale are different things. Go through Settings → System → Display in order.</figcaption>
</figure>

## Check the resolution in display settings

First, check "Display resolution" in Windows Settings → System → Display. Microsoft's support guidance says to choose the option shown as "Recommended" for this item. If the resolution is lower than recommended, the whole screen looks coarse and large. Set it back to recommended and compare whether the view returns to normal. When using multiple screens, resolution is set per screen, so select the target display first.

## Distinguish resolution from scale

If only text and icons got bigger, the scale may have changed rather than the resolution. Under "Scale and layout" in the same Display settings, see whether it is set to the recommended value. Microsoft's support also says to choose the recommended scale. Restoring only the scale without changing the resolution can keep the size of your work area while fixing only the text size. Restarting the app before comparing makes it easier to tell whether the change took effect.

## Check the monitor connection and input

Replug the cable and check that the input selection on the monitor matches the connected port. If the resolution changed after plugging or unplugging partway, or after waking from sleep, the connection may have been re-detected. Microsoft's troubleshooting for external monitor connections also treats checking the connection and detection as basic steps. Connecting the same monitor to another port or with another cable also tells you whether the cable is the problem.

## Look back at the driver update timing

If it changed right after a Windows Update or graphics driver update, suspect the driver. Microsoft's support explains how to automatically get recommended and updated hardware drivers. If you are going through a dock or adapter, disconnect them and connect directly to the PC's own port to see if the resolution returns. Before changing settings, note the current resolution and scale so you have a reference when reverting. It is also reassuring to confirm that settings are separate for each connected screen. If it doesn't fix, record the model number and symptoms and consult the maker.

## Narrowing it down by symptom

| Symptom | Suspect | What to check |
| --- | --- | --- |
| Coarse and large overall | Resolution | Set it back to the recommended resolution |
| Only text is large | Scale | Set it back to the recommended scale |
| Changed after plugging/unplugging | Connection, input | Replug and input selection |
| Changed after an update | Driver | Whether there was an update, direct connection |

## Summary

- Set "Display resolution" back to recommended and compare
- For text-only changes, check the scale
- Replug the cable and check the monitor input
- If it happened right after an update, suspect the driver, and consult the maker as a last step

For the whole picture of choosing a monitor, see [monitor pre-purchase checklist](/sns-affiliate-loop/en/2026/12/11/monitor-checklist/); for when the screen stays dark, see [when the monitor stays dark](/sns-affiliate-loop/en/2026/12/15/monitor-too-dark/).

## References

- Microsoft Support "Change your screen resolution and layout in Windows": [Page](https://support.microsoft.com/en-us/windows/hardware/display-graphics/change-your-screen-resolution-and-layout-in-windows) (checked: 2026-12-15)
- Microsoft Support "Troubleshoot external monitor connections in Windows": [Page](https://support.microsoft.com/en-us/windows/hardware/display-graphics/troubleshoot-external-monitor-connections-in-windows) (checked: 2026-12-15)
- Microsoft Support "Automatically get recommended and updated hardware drivers": [Page](https://support.microsoft.com/en-us/windows/hardware/drivers/automatically-get-recommended-and-updated-hardware-drivers) (checked: 2026-12-15)
