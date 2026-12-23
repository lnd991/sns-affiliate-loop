---
layout: post
title: "Checking whether a mesh Wi-Fi device is faulty — separating a satellite being offline from an outage"
description: "When a mesh Wi-Fi satellite shows as offline, work through whether it's a device fault, placement, cabling, or an internet or service outage."
category: network
translation_key: mesh-device-outage-check
lang: en
permalink: /en/2026/12/15/mesh-device-outage-check/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52224.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%E3%83%A1%E3%83%83%E3%82%B7%E3%83%A5Wi-Fi%2F"
affiliate_advertiser: "楽天市場"
---

When mesh Wi-Fi shows "satellite offline" or "can't connect to the network," you first want to suspect a device failure. In reality, though, the cause splits into several: the satellite's power or placement, the distance to the main unit, an outage at your internet provider, a service outage in the app. Here we organize the order for checking whether it's a device fault, while distinguishing "just one unit" from "the whole house." App names and menus differ by maker, so translate the operations to the official help for your device.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Mesh Wi-Fi outage checks proceed in order: scope, app display, cabling and power, restart, internet and service status">
<defs><marker id="arr-mesh-device-outage-check" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="80" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. Scope</text>
<path d="M155 75H180" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mesh-device-outage-check)"/>
<rect x="185" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="255" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. App display</text>
<path d="M330 75H355" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mesh-device-outage-check)"/>
<rect x="360" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="430" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. Cabling/power</text>
<path d="M505 75H530" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mesh-device-outage-check)"/>
<rect x="535" y="45" width="120" height="60" rx="10" fill="#312e81"/>
<text x="595" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. Restart</text>
<path d="M660 75H685" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mesh-device-outage-check)"/>
<rect x="690" y="45" width="100" height="60" rx="10" fill="#312e81"/>
<text x="740" y="82" text-anchor="middle" fill="#ffffff" font-size="15">5. Internet</text>
</svg>
<figcaption>Looking outward from the satellite in order makes it harder to confuse a device fault with an internet outage.</figcaption>
</figure>

## First: "just one unit" or "everything"?

Mesh Wi-Fi consists of a main unit (router) and satellites (points). The scope of the symptom changes where to suspect.

| Symptom | Suspect first | Do first |
| --- | --- | --- |
| Only one satellite offline | Satellite power, distance, cabling | Move the satellite closer, power-cycle it |
| Devices all over the house can't connect | Main unit, modem, internet line | Compare with wired or another line |
| App says offline but communication works | App display, settings | Check the official mesh test |
| Only a specific device can't connect | The device side | Try the same with another device |

If it's "just one," it isn't necessarily a whole-mesh failure; if it's "everything," look at the main unit or the line before the satellite.

## Don't judge from the app's "offline" display alone

The app display doesn't necessarily mean the device itself is broken. Official help explains what to check when the mesh test shows offline, and what to do when the internet works but the app shows offline. In the latter case, it shows steps like temporarily disabling IPv6 or restarting with the power cable. Before changing settings, note the current values and the date you changed them, and try one thing at a time.

## Look at cabling and power first

- Is the modem firmly plugged into the main unit's WAN port?
- Is the satellite powered on and not unplugged from the outlet?
- If using a wired backhaul, is the LAN cable in the right destination?
- Is the satellite too far from the main unit?

Official help also puts checking loose or broken cables and the power supply first. If only the satellite is offline, try moving it closer to the router or another satellite and see if it improves. If distance is the cause, the same symptom recurs even after buying new equipment. For how to think about placement, see [pre-purchase check for mesh Wi-Fi](/sns-affiliate-loop/en/2026/12/11/mesh-wifi-checklist/).

## Restart in the order: modem → main unit → satellites

In the official procedure, unplug all network devices, confirm the lights are out, then plug in the modem alone first, wait for it to boot, then the main unit, then the satellites and additional routers. After restarting, run the mesh test and see whether each point is recognized. Don't jump to a factory reset; stop at restarting and checking the cabling first.

## Compare with an internet or service outage

When every device in the house goes offline at once, suspect an outage outside the mesh equipment too.

- Can your smartphone, on mobile data, open the same site?
- Is there outage information from your internet provider or ISP?
- Is there an outage on the maker's status page?
- Does the same symptom occur when wired directly to the main unit?

Official help also advises checking the ISP for outages and checking the maker's service status dashboard. During an outage, the basics are not to reset or unlink your account, but to wait for recovery. How to tell whether it's an ISP outage is gathered in [checking whether it's a provider outage](/sns-affiliate-loop/en/2026/12/15/iteration-161-network-provider-outage/).

## Summary

- If only one satellite is offline, check distance, power and cabling first
- If everything is down, widen outward: main unit, modem, internet line, service outage
- Don't conclude "broken" from the app's offline display; combine the mesh test and the official status page
- Restart in the order modem → main unit → satellites. Record settings changes one at a time
- Make a factory reset the last resort, and don't do it during an outage

## References

- Google "Google Nest Wifi Pro, Google Nest Wifi, and Google Wifi network isn't working": [Page](https://support.google.com/googlehome/answer/13151717?hl=ja) (checked: 2026-12-15)
- Google "Restart your Nest Wifi or Google Wifi device": [Page](https://support.google.com/googlehome/answer/6272001?hl=ja) (checked: 2026-12-15)
- Google "Check the status of Google Home, Google Nest and related services": [Page](https://support.google.com/googlehome/answer/18909131?hl=ja) (checked: 2026-12-15)
