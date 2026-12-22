---
layout: post
title: "When your PC clock drifts — check automatic settings and the time zone first, in order"
description: "When your PC clock drifts, here is the order of checks: automatic time and time zone settings, syncing now, switching to and from manual settings, and how far it drifts after a restart."
category: device
translation_key: pc-time-drift
lang: en
permalink: /en/2026/12/15/pc-time-drift/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-54005.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%83%91%E3%82%BD%E3%82%B3%E3%83%B3&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When your PC clock drifts, it affects meeting schedules, file timestamps, and certificate checks. A large offset often means the setting is manual, while a gradual drift may mean time synchronization isn't working. Check the settings in order.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="When the PC clock drifts, check in this order: automatic settings, time zone, sync now, switching to and from manual settings">
<defs><marker id="arr54005" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Automatic settings</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54005)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Time zone</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54005)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Sync now</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54005)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Manual vs. automatic</text>
</svg>
<figcaption>Whether automatic settings are on is the first thing to check.</figcaption>
</figure>

## Check automatic time and time zone settings

First, open Settings → Time & language → Date & time and check whether "Set time automatically" and "Set time zone automatically" are on. Microsoft's support pages also explain that turning these on adjusts the time and time zone automatically. In environments where location access is not allowed, automatic time zone may not work; in that case, set the time zone manually to your current region.

## Check that the time zone is correct

If only the time is off by a fixed amount, suspect a wrong time zone selection. If you are in Japan but a different region's time zone is selected, the display will be far off. If you have selected a time zone with daylight saving time, the offset can change depending on the season. Microsoft also provides guidance on daylight saving settings, and how automatic adjustment is handled depends on the time zone. If you don't remember changing it, turn automatic settings on and re-check the display.

## Try syncing now

If the offset remains even with automatic settings on, use "Sync now" to align with the time server again. If syncing fails, check whether you are connected to the network and whether an internal network restriction is in place. On a home connection, a restart or reconnecting the line can fix it. Also check the last sync time shown to see whether it synced recently.

## Try manual settings and watch drift after power-off

Turning automatic settings off once, entering the correct time manually, and then turning them back on can refresh the settings. If the clock is far off every time you power off the PC, it may be that the PC itself cannot keep time rather than a settings problem. In that case, it will repeat even after resetting the time, so contact the manufacturer's support and tell them how far it drifts when powered off.

## Narrow it down by symptom

| Symptom | Suspect | What to check |
| --- | --- | --- |
| Always off by the same amount | Time zone | Automatic settings and region selection |
| Drifts gradually | Synchronization | Sync now and last sync time |
| Reverts even after manual entry | Automatic settings state | Turn off, set, then turn on |
| Far off after power-off | Timekeeping in the hardware | Tell the manufacturer the symptoms |

## Summary

- Check that automatic time and time zone settings are on
- Review the time zone selection and daylight saving handling
- Re-sync with "Sync now", and check your connection if it fails
- If it drifts badly when powered off, ask the manufacturer about the hardware

For routine PC checks, see also [Home office PC maintenance](/sns-affiliate-loop/en/2026/12/09/iteration-079-home-office-pc-maintenance/); for power-related problems, see [When your PC won't wake from sleep](/sns-affiliate-loop/en/2026/12/15/pc-sleep-wake-fail/).

## References

- Microsoft Support "Set time, date, and time zone settings in Windows": [Page](https://support.microsoft.com/en-us/windows/experience/personalization/set-time-date-and-time-zone-settings-in-windows) (checked: 2026-12-15)
- Microsoft Support "KB914387: How to configure daylight saving time for Microsoft Windows operating systems": [Page](https://support.microsoft.com/en-us/servicing/os/windows-server/2020/08/kb914387-how-to-configure-daylight-saving-time-for-microsoft-windows-operating-systems) (checked: 2026-12-15)
