---
layout: post
title: "Checking whether it's the repeater at fault — isolating the main unit, repeater, and line in order"
description: "When a Wi-Fi repeater misbehaves: the steps to isolate, in order, what you're connected to, the placement, the repeater's settings, and a fault on the main unit or the line."
category: network
translation_key: repeater-outage-check
lang: en
permalink: /en/2026/12/15/repeater-outage-check/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52223.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=repeater%20outage%20check&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When the repeater you set up to extend Wi-Fi around the house misbehaves, you want to suspect the main unit and the line too. But a repeater is just one hop between the main unit and your devices. Isolating in this order is the shortcut: are you connected to the repeater, is it receiving the signal from the main unit, or is it the line side? This article contains affiliate advertising (product links).

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="When checking a repeater fault, proceed in order: check the connection target, record the symptom, placement, settings and main unit, line and consulting">
<defs><marker id="arr-repeater-outage-check" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="73" y="82" text-anchor="middle" fill="#ffffff" font-size="14">1. Check connection</text>
<path d="M143 75H167" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-outage-check)"/>
<rect x="170" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="235" y="82" text-anchor="middle" fill="#ffffff" font-size="14">2. Record symptom</text>
<path d="M305 75H329" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-outage-check)"/>
<rect x="332" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="397" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. Placement</text>
<path d="M467 75H491" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-outage-check)"/>
<rect x="494" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="559" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. Settings/main unit</text>
<path d="M629 75H653" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-outage-check)"/>
<rect x="656" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="721" y="82" text-anchor="middle" fill="#ffffff" font-size="14">5. Line/consult</text>
</svg>
<figcaption>A repeater sits in between, so check both the device side and the main unit side in order.</figcaption>
</figure>

## First, check "am I connected to the repeater"

Check the SSID your device shows. If the main unit and the repeater use the same SSID, you can't tell which one you're connected to. TP-Link's setup guide also recommends changing the repeater's SSID to reliably distinguish it from the main unit. If you keep the SSIDs separate, you can tell apart "I connect to the repeater but can't communicate" from "I can't even see the repeater's SSID."

## Record the symptom and split where to suspect

Note in one sentence "since when, on which device, what doesn't work." Even for the same "can't connect," where to suspect changes with the symptom.

| Symptom | Suspect first | How to check |
| --- | --- | --- |
| The repeater's SSID doesn't appear | Repeater power or failure | Power, lights, admin screen |
| Connects to the repeater but is slow or drops | Placement, how it receives the signal | Distance to the main unit, obstacles, band |
| Only via the repeater can't communicate | Repeater settings, compatibility with the main unit | Admin screen, main unit's DHCP or MAC filtering |
| Fails even directly on the main unit | Main unit or line | Try wired, check outage info |
| Only one specific device fails | The device side | Compare with another device |

## Check placement and how the signal is received

The repeater receives the main unit's signal and retransmits it. Too far from the main unit, the signal it receives is weak, and repeating it doesn't improve quality. Place it halfway between the main unit and the area with no signal, away from obstacles and interference sources like microwaves. After moving it, do the same check on the same device in the same place and compare the results, and don't change several conditions at once. If disconnections are frequent, [Isolating when Wi-Fi drops](/sns-affiliate-loop/en/2026/12/15/iteration-147-device-wifi-drops/) is also useful.

## Look at the repeater's admin screen and settings

On the repeater's admin screen, check its connection status to the main unit, the SSID, the security method, and the firmware version. Initial setup generally goes: connect to the repeater's SSID, open the admin screen, scan for the main unit's SSID, and enter the password (TP-Link's steps). TP-Link warns that if MAC address filtering is on, the DHCP server is off, or a hidden SSID is on at the main unit, the repeater may not connect to it. After changing settings, test one at a time.

## Rule out the main unit and the line side

Connect directly to the main unit's SSID near the repeater and try opening the same site. If it works when connected directly but not via the repeater, the repeater is the issue; if neither works, it's the main unit or the line. If the same symptom appears on wired LAN, it's likely outside the repeater. Check the provider's (such as NTT East) outage information in the same time window. A device can show "connected" yet fail to communicate because it couldn't get an address via DHCP, and it may keep using an old address until the lease expires (RFC 2131). The whole picture of isolation is in [Checking whether it's a Wi-Fi outage](/sns-affiliate-loop/en/2026/12/15/wifi-outage-check/), and the main unit side in [Checking whether it's the router at fault](/sns-affiliate-loop/en/2026/12/15/router-outage-check/).

## Summary

- First confirm by SSID whether you're connected to the repeater, and keep the main unit and repeater SSIDs separate
- Record the symptom; after changing placement, compare under the same conditions and test one thing at a time
- Rule out the outside possibility in the order: direct to main unit, wired, then outage info
- If it isn't fixed, consult with the model number, firmware version, time it occurred, and steps you tried

Also worth reading: [Deciding where to put a repeater — checking distance, height, and obstacles from the main unit in order](/sns-affiliate-loop/en/2026/12/15/repeater-placement/)

## References

- TP-Link "About the initial setup of a repeater (web browser)": [Page](https://www.tp-link.com/jp/support/faq/1577/) (checked: 2026-12-15)
- TP-Link "About the initial setup procedure for a wireless LAN repeater": [Page](https://www.tp-link.com/jp/support/faq/1699/) (checked: 2026-12-15)
- NTT East "About failures, outages, and disasters": [Page](https://www.ntt-east.co.jp/info/trouble.html) (checked: 2026-12-15)
- RFC 2131 "Dynamic Host Configuration Protocol": [Page](https://www.rfc-editor.org/rfc/rfc2131) (checked: 2026-12-15)
