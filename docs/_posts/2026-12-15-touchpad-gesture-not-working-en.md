---
layout: post
title: "When touchpad gestures don't work — checking settings on/off first, then through to the driver"
description: "When touchpad gestures stop working, this guide checks in order: the gesture settings on/off, disabling when a mouse is connected, sensitivity, and the driver and a restart."
category: device
translation_key: touchpad-gesture-not-working
lang: en
permalink: /en/2026/12/15/touchpad-gesture-not-working/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-54004.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=touchpad%20gesture%20not%20working&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When two-finger scrolling or three-finger swipes stop working, moving the pointer alone is not enough to get work done. The cause may be that the gestures themselves are off, or a setting that disables the touchpad when a mouse is connected. Check settings in order.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="When touchpad gestures don't work, check settings on/off, behavior with a mouse connected, sensitivity and the driver, in that order">
<defs><marker id="arr54004" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Settings on/off</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54004)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. With a mouse</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54004)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Sensitivity</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54004)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Driver/restart</text>
</svg>
<figcaption>Gestures are often just turned off in settings, so check on/off first.</figcaption>
</figure>

## Check whether gesture settings are on or off

First open Settings → Bluetooth & devices → Touchpad, and check whether the touchpad itself is on and each gesture is enabled. With Windows touch gestures, the action performed changes with the number of fingers and the movement. Microsoft's "Touch gestures for Windows" also explains the types of gestures and where the settings are. Some models toggle the touchpad on and off by double-tapping a corner.

## Check the behavior when a mouse is connected

If gestures fail only while a mouse is connected, check the setting for that. Windows touchpad settings include an item for whether to keep the touchpad enabled when a mouse is connected. If that is on for work where you usually use a mouse, it may look like gestures fail even right after you unplug the mouse. Some laptops also disable the touchpad itself with a function key, so check the key labels too.

## Check sensitivity and hand position

If gestures only work occasionally, review sensitivity. Raising "Touchpad sensitivity" in settings a little makes it easier to pick up light touches. Conversely, lower it if your hands brushing the keyboard cause misinputs. Microsoft's "Fix touchpad problems in Windows" also lists checking sensitivity and settings as basic steps. Simple checks are also effective: try with dry hands, and see whether a protector or case is touching the touchpad.

## Check with the driver and a restart

If it is not fixed after restoring settings, restart the PC and try the same gesture. If that doesn't help, check the touchpad driver in Device Manager and see whether Windows Update has an update. Some models have manufacturer utilities that override gestures, so if you installed one recently, stop it and check. In the end, describe to the manufacturer which symptom remains: does only movement work, or only clicking.

## Narrow it down from the symptoms

| Symptom | Suspect | What to check |
| --- | --- | --- |
| No gestures work at all | Settings on/off | Touchpad and each gesture item |
| Fails only with a mouse connected | Setting for mouse connection | The "keep on when connected" item |
| Works only sometimes | Sensitivity | Raise sensitivity and check hand position too |
| Movement doesn't work either | Device / driver | Restart, update, isolate with another input device |

## Summary

- Check whether the touchpad and gesture settings are on
- Look at the disable-when-mouse-connected setting and function keys
- Adjust sensitivity, and check hand position and screen protectors
- If a restart and driver update don't fix it, contact the manufacturer

For reviewing all your peripherals, [choosing peripherals for working from home](/sns-affiliate-loop/en/2026/12/09/iteration-105-home-office-peripherals/), and for cursor instability, [what to check when the mouse pointer drifts](/sns-affiliate-loop/en/2026/12/15/mouse-pointer-drift/) are also helpful.

## References

- Microsoft Support "Touch gestures for Windows": [Page](https://support.microsoft.com/en-us/windows/hardware/input-devices/touch-gestures-for-windows) (checked: 2026-12-15)
- Microsoft Support "Fix touchpad problems in Windows": [Page](https://support.microsoft.com/en-us/windows/hardware/input-devices/fix-touchpad-problems-in-windows) (checked: 2026-12-15)
