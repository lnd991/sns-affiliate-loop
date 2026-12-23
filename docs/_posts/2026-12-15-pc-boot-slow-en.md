---
layout: post
title: "When your PC boots slowly — check startup apps first, then work up to a clean boot"
description: "When your PC is slow to start: the number of startup apps, disabling unnecessary resident programs, narrowing down with a clean boot, and Windows Update and free disk space, in order of least effort."
category: device
translation_key: pc-boot-slow
lang: en
permalink: /en/2026/12/15/pc-boot-slow/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-54001.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%83%91%E3%82%BD%E3%82%B3%E3%83%B3&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

If it takes long from pressing the power button to being able to work, your work starts late. There isn't always one cause; factors can stack up: many apps opening at startup, more resident programs, right after an update. Check in order of least effort.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="When your PC boots slowly, check in the order: startup apps, resident programs, clean boot, updates and free space">
<defs><marker id="arr54001" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Startup apps</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54001)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Resident apps</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54001)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Clean boot</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54001)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Updates &amp; space</text>
</svg>
<figcaption>First reduce what opens at startup; if it's still slow, narrow down the cause with a clean boot.</figcaption>
</figure>

## Look at the number of startup apps

First check which apps open automatically after you log in. In Windows, see the list under Settings → Apps → Startup. Microsoft's support also explains that you can enable or disable each app on this screen. If you use chat and sync tools, the list tends to grow long. Also check whether recently installed apps have been added.

## Stop unnecessary resident programs

In Windows 11, Task Manager's "Startup apps" tab also has a list, and you can disable items there. Only disable apps you can start again yourself. Don't stop things that are meant to run resident, like security software. For items whose impact you don't know, don't disable them all at once: remove the obviously named ones a little at a time, watching boot speed and behavior right after login. Microsoft says disabling startup apps can make startup faster.

## Narrow it down with a clean boot

If it's slow even after reducing, narrow the cause with a clean boot. In Microsoft's procedure, you hide Microsoft services in System Configuration, disable the rest, and restart. Because this stops services around networking and the sign-in screen too, putting everything back exactly as instructed is a precondition. If it's slow in a clean boot even though things are usually fine, suspect updates or the machine itself rather than apps. If it gets fast, one of the stopped services or apps is the cause, so re-enable them by halves to find the culprit.

## Check updates and free space

Right after Windows Update, applying and optimizing can continue in the background, so give it a few days. Under Settings → Windows Update, check for pending updates and whether a restart has been left undone. Low free space tends to clog updates and temporary-file processing, so also review your Downloads folder and where large files live. Microsoft's "Tips to improve PC performance in Windows" also lists checking updates and free space.

## Narrow down by symptom

| Symptom | Suspected area | What to check |
| --- | --- | --- |
| Heavy right after login | Startup apps | Reduce apps that open automatically |
| Slow after installing a specific app | Resident apps/services | Narrow down with a clean boot |
| Slow only the day after an update | Update applying | Check pending updates and restart |
| Every operation feels sluggish | The machine / storage | Free space and manufacturer support |

If it doesn't improve, tell the manufacturer's support what the symptoms are and when they started, and ask for a diagnosis.

## Summary

- First check the list and number of startup apps
- Disable resident apps you can restart yourself, a little at a time
- If that doesn't help, narrow the cause by halves with a clean boot
- Also check whether updates are applying and how much free space you have

For everyday upkeep, see also [Home-office PC maintenance](/sns-affiliate-loop/en/2026/12/09/iteration-079-home-office-pc-maintenance/); for restart-related problems, [When your PC won't wake from sleep](/sns-affiliate-loop/en/2026/12/15/pc-sleep-wake-fail/).

## References

- Microsoft Support "Configure Startup applications in Windows": [Page](https://support.microsoft.com/en-us/windows/experience/startup-boot/configure-startup-applications-in-windows) (checked: 2026-12-15)
- Microsoft Support "How to perform a clean boot in Windows": [Page](https://support.microsoft.com/en-us/windows/experience/startup-boot/how-to-perform-a-clean-boot-in-windows) (checked: 2026-12-15)
- Microsoft Support "Tips to improve PC performance in Windows": [Page](https://support.microsoft.com/en-us/windows/experience/performance-optimization/tips-to-improve-pc-performance-in-windows) (checked: 2026-12-15)
