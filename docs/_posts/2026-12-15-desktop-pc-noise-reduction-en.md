---
layout: post
title: "Reducing desktop PC noise — separating sound types and checking load, airflow and placement in order"
description: "When a desktop PC's operating noise bothers you, here is the procedure to reduce it: separate the sound types and sources, then check load and power settings, dust and airflow, placement and vibration, and fan settings in order."
category: device
translation_key: desktop-pc-noise-reduction
lang: en
permalink: /en/2026/12/15/desktop-pc-noise-reduction/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-56004.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%E5%86%B7%E5%8D%B4%E3%83%95%E3%82%A1%E3%83%B3%2F"
affiliate_advertiser: "楽天市場"
---

When a desktop PC's noise bothers you, separating the sound types and sources before rushing to replace fans or the case makes it easier to predict what will help. Here is the procedure for reviewing settings, airflow and placement in that order. If you hear rubbing or abnormal noise, the troubleshooting in [When a PC fan makes an abnormal noise](/sns-affiliate-loop/en/2026/12/15/pc-fan-noise/) is also useful.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Desktop PC noise measures check in the order: separate the sound, load and settings, dust and airflow, placement and vibration">
<defs><marker id="arr-desktop-pc-noise-reduction" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Separate sound</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-desktop-pc-noise-reduction)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Load, settings</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-desktop-pc-noise-reduction)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Dust, airflow</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-desktop-pc-noise-reduction)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Placement, vibration</text>
</svg>
<figcaption>Rather than changing everything at once, proceed from separating the sound, and keep only the measures that worked.</figcaption>
</figure>

## First separate the sound types and sources

PC sounds fall into "air sound," "vibration sound" and "mechanical sound."

Never open the case or put your hand into a fan while the PC is powered on. Touching the side panel to see whether the sound changes, or listening to compare whether intake, exhaust, power supply or HDD is loudest, narrows the candidates. If it is loud only while working, suspect load; if it is loud right after startup, suspect airflow or settings.

## Review load and power settings

Use Task Manager to check apps with high CPU or disk usage. Many browser tabs, an update in progress, or a running backup raise the load and make fans spin more. Microsoft also advises reducing resident apps and background execution.

Under Settings → System → Power & battery → Power mode, you can choose the balance between performance and power use. In Microsoft's guidance for Surface, "Recommended" keeps fan speed down and runs quieter, while "Best performance" is faster but produces more heat and fan noise. If quiet matters, choose "Recommended" or "Balanced," and raise performance only for heavy work. If you are comfortable with commands, `powercfg /energy` checks power-efficiency problems and `powercfg /requests` shows apps preventing sleep.

## Secure dust and airflow

Turn off the PC and unplug the power cable, then check the intake, exhaust and filters for dust. Clogged dust lowers cooling efficiency and makes fans run longer. Intel lists "CPU and system fan too loud" as an overheating symptom and advises checking fan dust, operation, ventilation and BIOS defaults. Don't press the case against a wall or shelf, and don't cover it with cloth. Cleaning the inside involves disassembly and may affect the warranty, so consult the manufacturer if unsure. For daily care see [PC maintenance for working from home](/sns-affiliate-loop/en/2026/12/09/iteration-100-home-office-pc-maintenance/), and for the heat side, Summer heat measures for a desktop PC.

## Reduce vibration and resonance at the placement

If it is on the desk, consider whether you can move it away without blocking intake and exhaust. Note, though, that some models have bottom intakes that get blocked if placed directly on carpet, so check the bottom intake.

Thin desks and shelves can transmit the PC's vibration and resonate with a "boom." Try changes one at a time, such as putting rubber feet or a mat under it, retightening screws, not stacking things on top, and moving cables away from fans, and keep only the ones that helped.

## Fan settings and deciding when to inspect

Some BIOS/UEFI setups have fan curves or quieter presets. If you touch them, note the current values and change only one thing at a time. Lowering fan speed too much overheats the CPU or GPU, so after a change check the temperature display and confirm that heavy work is still fine. Don't touch settings you don't understand.

If a "whine," "scratching" or "clicking" continues, don't try to eliminate it with settings; stop using the PC and consult the manufacturer. For clicking from an HDD, back up important files first, check the warranty period, and don't disassemble it yourself.

| Sound you hear | Suspected place | What to try first |
| --- | --- | --- |
| Continuous "whoosh" | Fans, airflow | Lower load, remove dust, clear intake/exhaust |
| Low "boom" | HDD, PSU, resonance | Change the surface, anti-vibration mat, retighten screws |
| "Rattle", "buzz" | Panels, cables | Refasten panels, move cables away from fans |
| "Whine", "clicking" | Fan bearing, HDD | Stop using, back up, consult the manufacturer |

## Summary

- Separate the sound into "air, vibration, mechanical," compare where it is loudest, then act
- Review load and settings in Task Manager and the power mode
- After turning the power off, clear dust and secure the intake and exhaust paths
- Move the placement and reduce vibration and resonance one change at a time
- For mechanical abnormal noise, don't mask it with settings; prioritize backup and support

## References

- Microsoft Support "Fan behavior and fan noise in a Surface device" (guidance for Surface): [Page](https://support.microsoft.com/en-us/surface/performance/fan-behavior-and-fan-noise-in-a-surface-device) (checked: 2026-12-15)
- Microsoft Support "Tips to improve PC performance in Windows": [Page](https://support.microsoft.com/en-us/topic/b3b3ef5b-5953-fb6a-2528-4bbed82fba96) (checked: 2026-12-15)
- Microsoft Learn "Powercfg command-line options": [Page](https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/powercfg-command-line-options) (checked: 2026-12-15)
- Intel "Overheating Symptoms and Troubleshooting for Intel® Boxed Processors": [Page](https://www.intel.com/content/www/us/en/support/articles/000005791/processors.html) (checked: 2026-12-15)
