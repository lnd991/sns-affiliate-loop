---
layout: post
title: "When your PC won't wake from sleep — check power state and external devices first, in order"
description: "When your PC won't wake from sleep, here is a safe order of checks: power and screen state, differences between wake methods, external devices, and power settings and drivers."
category: device
translation_key: pc-sleep-wake-fail
lang: en
permalink: /en/2026/12/15/pc-sleep-wake-fail/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-53006.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%83%91%E3%82%BD%E3%82%B3%E3%83%B3&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When a PC seems not to come back from sleep, it may be fully stopped, or it may just be the screen that is showing nothing. Your data may still be intact, so before holding the power button for a forced shutdown, check the power state and the wake methods in order.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="When a PC won't wake from sleep, check in this order: power state, wake method, external devices, settings and drivers">
<defs><marker id="arr53006" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Power and screen</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53006)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Wake method</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53006)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. External devices</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53006)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Settings and drivers</text>
</svg>
<figcaption>Checking the power state and wake method before forcing a shutdown makes it easier to avoid losing unsaved work.</figcaption>
</figure>

## Check the power and screen state

Look at the power light, fan noise, and keyboard lights to see whether the PC is powered on. On a laptop, check that the AC adapter is connected and the battery is not empty. If only the monitor shows nothing, also check the monitor's input selection and brightness. If the fan is running but the screen is black, wait a while before moving on.

## Check the wake method

Microsoft's "Shut down, sleep, or hibernate your PC" explains that on most PCs pressing the power button wakes the device, and that depending on the model, a key on the keyboard, a mouse click, or opening the lid of a laptop may also wake it. Check your model's wake method in its manual or on the manufacturer's page.

## Isolate external devices

When the PC won't wake, remove devices such as USB hubs and external drives, then reconnect them to see whether the symptom changes. The same page advises checking by disconnecting and reconnecting devices, or restarting, when they don't work after waking from sleep or hibernation. If it wakes with the devices removed, add them back one at a time and compare.

## Check power settings and drivers

Once it wakes again, check whether the problem reproduces under the same conditions. Running `powercfg /devicequery wake_armed` in Command Prompt lists the devices allowed to wake the PC. `powercfg /lastwake` shows information about the last wake. Microsoft Learn's "Powercfg command-line options" explains each option.

Check recommended drivers in Windows Update, and if there are updates for the display or chipset, follow the manufacturer's instructions. When you change a setting, write down what you changed.

## Narrow it down by symptom

| Symptom | Suspect | What to check |
| --- | --- | --- |
| No lights, no sound | Power, battery | AC connection, charging, power button |
| Fan runs but screen is dark | Screen, wake method | Input selection, the model's wake method |
| Wakes when external devices are removed | External devices | Add them back one at a time and compare |
| Happens only under certain conditions | Power settings, drivers | powercfg, Windows Update |

## Summary

- Start with the power light, AC connection, and the monitor's input state
- Before forcing a shutdown, try the wake method, which differs by model
- Remove external devices and compare whether it wakes, then add them back one at a time
- Record the conditions that reproduce it, check powercfg and drivers, then seek help

For PC upkeep, see also [Home office PC maintenance](/sns-affiliate-loop/en/2026/12/09/iteration-079-home-office-pc-maintenance/); for checking a PC's condition, see [Used PCs and Windows 11](/sns-affiliate-loop/en/2026/12/09/iteration-066-used-pc-windows11/).

## References

- Microsoft Support "Shut down, sleep, or hibernate your PC": [Page](https://support.microsoft.com/en-us/windows/experience/power-battery/shut-down-sleep-or-hibernate-your-pc) (checked: 2026-12-15)
- Microsoft Learn "Powercfg command-line options": [Page](https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/powercfg-command-line-options) (checked: 2026-12-15)
- Microsoft Support "Automatically get recommended and updated hardware drivers": [Page](https://support.microsoft.com/en-us/windows/hardware/drivers/automatically-get-recommended-and-updated-hardware-drivers) (checked: 2026-12-15)
