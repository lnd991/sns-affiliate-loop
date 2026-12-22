---
layout: post
title: "When your PC shuts down by itself — handle abnormal heat or smell first, then check in order"
description: "When your PC shuts down by itself, here is the order of checks: safety checks for abnormal heat, smell or swelling; power and connections; heat and airflow; and narrowing down by symptom."
category: device
translation_key: pc-sudden-shutdown
lang: en
permalink: /en/2026/12/15/pc-sudden-shutdown/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-54008.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%E3%83%91%E3%82%BD%E3%82%B3%E3%83%B3%2F"
affiliate_advertiser: "楽天市場"
---

When the power drops during work, you not only lose unsaved data; it may also point to a hardware fault. Causes range widely, from power supply issues to heat, drivers, and updates, so it matters to isolate them step by step. However, if the PC itself is abnormally hot, smells burnt, or the battery is swollen, stop using it before continuing to investigate.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="When a PC shuts down by itself, check in this order: any abnormality, power and connections, heat and airflow, narrowing down by symptom">
<defs><marker id="arr54008" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Any abnormality</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54008)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Power and connections</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54008)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Heat and airflow</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54008)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Narrow by symptom</text>
</svg>
<figcaption>If a hardware fault is suspected, stopping use and contacting the manufacturer takes priority over isolating the cause.</figcaption>
</figure>

## Check for abnormal heat, smell or swelling

First, check whether the PC or AC adapter is so hot you cannot touch it, whether there is a burnt smell or smoke, and whether the battery area is swollen or the body deformed. If any of these apply, do not try to power it on: stop using it, unplug the power cord, and contact the manufacturer's support. Do not press on a swelling or open the case. Even when nothing seems wrong, stop using it immediately if a smell or swelling appears later.

## Check the power supply and connections

Check that the AC adapter and power cable are firmly plugged into both the PC and the outlet, and that the cable has no breaks or damage to the insulation. If you use a power strip, removing other devices and plugging directly into the outlet is a useful way to isolate the problem. On a laptop, check the charging light and remaining battery to distinguish this from simply running out of charge. Do not open the power supply unit of a desktop PC; if you suspect a problem, contact the manufacturer. Also, if it is not shutting down but failing to wake from sleep, the symptom is different, so treat it separately.

## Check heat, airflow and startup state

Check whether vents are blocked by a wall or cloth, whether you are using it on something soft, and whether the fan has been louder than usual for a while. High temperatures can cause the PC to shut down for protection, so suspect heat if it drops during heavy work or after long use. Follow the device manual for dust cleaning, and do not disassemble the PC. If it shuts down right after restarting, or stops partway through startup, suspect both power and heat, and follow the manufacturer's guidance instead of repeatedly trying to start it.

## Narrow it down by symptom

| Symptom | Suspect | What to check |
| --- | --- | --- |
| Shuts down only during heavy work | Heat, airflow | Vents, placement, fan noise |
| Cuts out when you touch the cable | Power, connection | Cable insertion and damage, another outlet |
| Started after an update | Updates, drivers | Update history and error records |
| Restarts after a blue screen | System error | Event Viewer records around the time |

The Windows Event Viewer helps you tell whether it is a heat problem or a software problem: check for errors logged around the time the power dropped. Microsoft's guidance also recommends recording the circumstances when unexpected restarts or stop errors occur and isolating from there.

## Summary

- If there is abnormal heat, smell, smoke or swelling, stop using it and contact the manufacturer
- Check the AC adapter, cable, and outlet connections
- Review conditions that trap heat, such as blocked vents and placement
- Use the time it dropped and the symptoms to narrow the suspect, and contact support if it repeats

If it stops when waking from sleep, see also [When your PC won't wake from sleep](/sns-affiliate-loop/en/2026/12/15/pc-sleep-wake-fail/); for a broader review of your workspace, see [Organizing peripherals and choosing a USB hub](/sns-affiliate-loop/en/2026/12/09/iteration-105-home-office-peripherals/).

## References

- Microsoft Support "Troubleshooting Windows unexpected restarts and stop code errors": [Page](https://support.microsoft.com/windows/resolving-blue-screen-errors-in-windows-60b01860-58f2-be66-7516-5c45a66ae3c6) (checked: 2026-12-15)
- Microsoft Support "Shut down, sleep, or hibernate your PC": [Page](https://support.microsoft.com/en-us/windows/experience/power-battery/shut-down-sleep-or-hibernate-your-pc) (checked: 2026-12-15)
- Microsoft Support "Caring for your battery in Windows": [Page](https://support.microsoft.com/en-us/windows/experience/power-battery/caring-for-your-battery-in-windows) (checked: 2026-12-15)
