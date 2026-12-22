---
layout: post
title: "Checking whether it's a wired LAN fault — isolating cable, port and line in order"
description: "When a wired LAN won't connect: how to sort the symptoms, then check lamps and link state, cable and port, comparison with another device or route, and the carrier's outage information, in order."
category: network
translation_key: wired-lan-outage-check
lang: en
permalink: /en/2026/12/15/wired-lan-outage-check/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52078.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=LAN%E3%82%B1%E3%83%BC%E3%83%96%E3%83%AB&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When the internet is unavailable over wired LAN, assuming "the cable is bad" or "the router is broken" makes you lose sight of the cause. Faults split into layers: the physical connection, the device settings, the router, and the carrier. If you sort the symptoms and check from the inside out, you can see which parts can be fixed without buying replacements.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="When checking a wired LAN fault, go in order: sort the symptoms, lamps and link state, cable and port, comparison with another device and route, and carrier outage information">
<defs><marker id="arr-wired-lan-outage-check" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="73" y="82" text-anchor="middle" fill="#ffffff" font-size="14">1. Sort symptoms</text>
<path d="M143 75H167" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wired-lan-outage-check)"/>
<rect x="170" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="235" y="82" text-anchor="middle" fill="#ffffff" font-size="14">2. Lamp/link</text>
<path d="M305 75H329" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wired-lan-outage-check)"/>
<rect x="332" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="397" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. Cable/port</text>
<path d="M467 75H491" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wired-lan-outage-check)"/>
<rect x="494" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="559" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. Compare route</text>
<path d="M629 75H653" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wired-lan-outage-check)"/>
<rect x="656" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="721" y="82" text-anchor="middle" fill="#ffffff" font-size="14">5. Carrier outage info</text>
</svg>
<figcaption>Don't replace equipment right away; start by recording symptoms and work outward.</figcaption>
</figure>

## Sorting "can't connect" by symptom

First, write down in one sentence what you can't do. The lamps and the state of other devices change what you should suspect.

| Symptom | Suspect first | How to check |
| --- | --- | --- |
| LAN port lamp is off | Cable, port, device adapter | Replug, try another cable and another port |
| Lamp is on but no communication | Device settings, router to line | Check address acquisition, another device, outage information |
| Works on Wi-Fi but not wired | The wired segment | Check the wired adapter's state and whether a USB adapter is involved |
| Drops occasionally | Cable, connector, power-saving settings | Replace the cable, check adapter settings |

Noting the time and what you were doing then also makes support inquiries shorter.

## Checking lamps and link state

First, look at the LAN port lamps on the router or ONU (optical network unit). If the link lamp is on, the cable and port are electrically connected. If it isn't, suspect the cable, the port or the adapter on the device side. The meaning of colors and blinking differs by model, so check the manual.

On the PC, running `Get-NetAdapter` in PowerShell shows the adapter name, status and link speed (Microsoft Learn). Check that the status isn't "Disconnected" and that the speed isn't too low.

## Replacing cable and port one at a time

When the lamp is off or the speed is low, suspect the physical connection before settings.

- Is the connector clip broken, or is the cable pinched or damaged?
- Try another LAN cable and compare
- Move to another LAN port on the router and compare
- If there is a hub in between, remove it once and connect directly
- If it's a USB wired LAN adapter, try another port or another adapter too

For speeds above 100Mbps, the router, hub, LAN cable and LAN card must all support 1000BASE-T, with a straight-through cable of category 5e or higher (NTT East). If any one of them is 10BASE-T or 100BASE-TX, the ceiling is 10Mbps or 100Mbps. 1Gbps is the theoretical value in the standard and differs from actual throughput (NTT East).

## Comparing with another device and another route

If changing the cable doesn't help, compare with another device. If only one device fails, the adapter or settings on that device are candidates.

Next, switch to Wi-Fi and open the same site. If only wired fails, it's the wired segment; if both fail, the problem is likely outside the router. For isolating Wi-Fi issues, see also [Checking whether it's a Wi-Fi fault](/sns-affiliate-loop/en/2026/12/15/wifi-outage-check/).

If possible, connect the PC directly to the ONU or modem and compare the same site with the router route. TP-Link also recommends the same comparison. If direct connection improves things, the router is the culprit; if not, the line or the device side remains. For detailed router checks, see [Steps to check whether the router is at fault](/sns-affiliate-loop/en/2026/12/15/router-outage-check/).

If it's just slow, see [What to check when wired LAN speed is low](/sns-affiliate-loop/en/2026/12/15/wired-lan-slow-speed/) for how to standardize your measurement conditions.

## Checking the carrier's outage information

When neither wired nor Wi-Fi works, check the line side. NTT East publishes failure, outage and disaster information on its official site. Check outage information for both your carrier and your provider at the same time. During area-wide outages or maintenance, changing settings won't solve it, so wait for recovery.

If there's no outage information, direct connection doesn't help, and several devices show the same symptom, consult your provider or carrier. If direct connection works but only the router route fails, consult manufacturer support. Before contacting them, gather the model number, the time it started, lamp states and the steps you tried.

## Summary

- First record and sort the symptom: is the lamp on, is it wired-only, is it one device only
- Check status and link speed with the lamps and `Get-NetAdapter` to judge physical vs. settings
- Replace cable, port and hub one at a time and compare
- Compare with Wi-Fi and a direct ONU connection to narrow it to the router or the line
- Check outage information, and if nothing helps, ask for support with the model number and history

## References

- NTT East "Failures, outages and disasters": [Page](https://www.ntt-east.co.jp/info/trouble.html) (checked: 2026-12-15)
- NTT East "Tips for improving communication speed": [Page](https://web113.ntt-east.co.jp/selfcheck/internet/speed.html) (checked: 2026-12-15)
- TP-Link "About router speed": [Page](https://www.tp-link.com/jp/support/faq/690/) (checked: 2026-12-15)
- Microsoft Learn "Get-NetAdapter": [Page](https://learn.microsoft.com/ja-jp/powershell/module/netadapter/get-netadapter) (checked: 2026-12-15)
