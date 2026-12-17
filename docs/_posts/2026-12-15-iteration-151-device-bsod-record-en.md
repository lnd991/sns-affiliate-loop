---
layout: post
title: "How to keep a record when a blue screen appears"
description: "What to do when a blue screen (bug check / stop code error) appears: how to save the on-screen information, the event log and the dump file so you can use them to isolate the cause."
category: device
translation_key: iteration-151-device-bsod-record
lang: en
permalink: /en/2026/12/15/iteration-151-device-bsod-record/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51007.svg
affiliate: true
affiliate_link: "https://af.moshimo.com/af/c/click?a_id=5987843&p_id=54&pc_id=54&pl_id=616&url=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%E3%83%91%E3%82%BD%E3%82%B3%E3%83%B3%2F"
affiliate_advertiser: "楽天市場"
---

A blue screen is the "bug check (stop code error)" screen that Windows shows when it decides it cannot continue running safely and stops processing. Most of the time a restart returns you to normal use, but if the same stop code repeats, a record helps narrow down the cause. Here we cover the information worth keeping right after the screen appears, where it is stored, and how to use it. This article contains affiliate advertising (product links).

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="When a blue screen appears, photograph the screen, note the stop code, save the dump and logs, then move on to searching or asking for help">
<defs><marker id="arr151" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Photograph</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr151)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Stop code</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr151)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Dump and logs</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr151)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Search / ask</text>
</svg>
<figcaption>Before restarting, photograph the screen, note the stop code, and save the dump and logs, then move on to searching or asking for help.</figcaption>
</figure>

## First, note the information on the screen

At the bottom of the stop code screen, a stop code such as `PAGE_FAULT_IN_NONPAGED_AREA` or `MEMORY_MANAGEMENT` may be shown together with the name of the module that was running. Photographing the screen with a smartphone is enough. It also helps to note the date and time and what you were doing just before, as these help later isolation.

- The stop code (the letter code name and the number in `0x...` form)
- The module name if shown (e.g. `something.sys`)
- The date and time and what you did just before (an update, connecting or removing a device, installing software)
- Whether the same symptom continues after a restart or it recovered the first time

Note that Microsoft says the color and display differ by version, for example the screen becomes black on Windows 11 24H2 and later. Even if it looks different, it is treated the same way as a stop code.

## Stop automatic restarts and keep a dump

If the PC restarts immediately after it stops, you have no time to check the screen. First open "Advanced system settings" and go to **System Properties → Advanced → Startup and Recovery → Settings**, then set **Write debugging information** to **Automatic memory dump**. In Microsoft's steps, you restart afterwards so the change takes effect.

The dump file location depends on the type.

| Dump type | Location |
| --- | --- |
| Small memory dump (256 KB) | `%SystemRoot%\Minidump` |
| Kernel memory dump | `%SystemRoot%\MEMORY.DMP` |
| Complete memory dump | `%SystemRoot%\MEMORY.DMP` |
| Automatic memory dump | `%SystemRoot%\MEMORY.DMP` |

The dump is useful material for investigating the cause, but it takes up space. If free disk space is low, it is safer to free some up first, following the PC free space cleanup guide.

## Check the time in the event log

After the restart, open Event Viewer's "Windows Logs → System" and look for critical errors around the date and time of the stop. Microsoft also lists checking the stop code in the event log as the first troubleshooting step. Even if you failed to photograph the screen, you may find a clue to the stop code here.

## The order for isolating a recurrence

Once the records are in place, isolate the cause along the basic steps Microsoft gives.

1. If you added hardware just before, remove it and restart
2. If it will not start, boot into Safe Mode
3. In Device Manager, check for devices marked with "!" and update their drivers
4. Free up disk space (Microsoft suggests 10–15% as a guide)
5. Apply Windows Update
6. If it does not improve, use recovery options such as System Restore

According to Microsoft's analysis, about 70% of stop errors are caused by third-party drivers, about 10% by hardware, about 5% by Microsoft's own code, and the remaining roughly 15% cannot be analyzed because of memory corruption. In other words, the records do not always identify the cause. For checking updates, the article on [PC maintenance for working from home](/sns-affiliate-loop/en/2026/12/09/iteration-079-home-office-pc-maintenance/) is also useful.

## A template for the record memo

Putting the following items into a memo makes searching and asking support smoother.

- Date and time, and the software you were using
- Stop code and module name (attach the photo of the screen if you have one)
- What you did just before (update, connecting a peripheral, a settings change)
- The dump file name and location
- What you tried and the symptoms afterwards

If the way the power drops or the PC restarts seems unusual, also check the power supply and cabling at the same time. Check items are gathered in the article on [power and cabling for working from home](/sns-affiliate-loop/en/2026/12/09/iteration-083-home-office-power/). Also, to protect your work data, it is safest to back it up using the steps in the [backup article](/sns-affiliate-loop/en/2026/12/09/iteration-081-home-office-backup/) while the symptoms are calm.

## Summary

- Photograph the stop code screen and note the date, time and what you did just before
- Stop automatic restarts and keep the `MEMORY.DMP` or `Minidump` dump
- Gather the event log and the record memo, then isolate in order: driver, hardware, free space

## References

- Microsoft Support: "Troubleshooting Windows unexpected restarts and stop code errors": [Page](https://support.microsoft.com/windows/resolving-blue-screen-errors-in-windows-60b01860-58f2-be66-7516-5c45a66ae3c6) (checked: 2026-12-15)
- Microsoft Learn: "Stop code error or bug check troubleshooting - Windows Client": [Page](https://learn.microsoft.com/en-us/troubleshoot/windows-client/performance/stop-code-error-troubleshooting) (checked: 2026-12-15)
- Microsoft Learn: "Bug Check Code Reference - Windows drivers": [Page](https://learn.microsoft.com/en-us/windows-hardware/drivers/debugger/bug-check-code-reference2) (checked: 2026-12-15)
