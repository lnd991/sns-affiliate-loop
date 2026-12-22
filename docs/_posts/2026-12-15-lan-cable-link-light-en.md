---
layout: post
title: "When the LAN cable light doesn't come on — check the plug, port, cable and settings in order"
description: "When the link light for a wired LAN connection is dark, work through it in order: the cable plug, which port to use, the cable itself, and the PC's network settings."
category: network
translation_key: lan-cable-link-light
lang: en
permalink: /en/2026/12/15/lan-cable-link-light/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-53013.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FLAN%E3%82%B1%E3%83%BC%E3%83%96%E3%83%AB%2F"
affiliate_advertiser: "楽天市場"
---

When the wired LAN light is dark, it's not rare that the cable is simply half-unplugged. But it can also be the wrong port, a broken cable, or the PC-side setting being disabled. Start from the plug and stack up the least burdensome checks.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="For a LAN cable light, check in order: plug, port, cable, settings">
<defs><marker id="arr53013" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Plug</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53013)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Port</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53013)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Cable</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53013)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. PC settings</text>
</svg>
<figcaption>Looking at the light at both ends shows where the connection is broken.</figcaption>
</figure>

## Check the plugs at both ends

First, check both ends: the PC side and the router or hub side. See whether the connector tab is caught and whether it is fully inserted, then unplug once and plug it back in. In places you can't see, like behind furniture, also check that the cable isn't pinched and damaged by a door or caster. A half-inserted cable may keep the light off.

## Check which port you used

If replugging doesn't help, check the port you plugged into. Plugging into the internet-connection port instead of a router LAN port won't connect. If you use a hub, check the hub's power and the light for the port you used. Microsoft's wired-connection guidance also says to start by checking the cable's connection state. If moving to another LAN port makes the light come on, the port is the problem.

## Suspect the cable itself

If no port works, try a different cable. A spare cable at home, or a short cable connecting PC and router directly, makes the result clearer. Cables with a broken connector tab or a crushed jacket are easy to spot visually. If a direct connection lights up, you also know that somewhere in the original wiring is a problem.

## Check the PC-side settings

If a different cable still doesn't light up, check whether the wired LAN is disabled on the PC. On Windows, check the adapter's status in network settings, and enable it if disabled. If you use a USB LAN adapter, it's also effective to try another USB port, or connect directly without a hub.

| Symptom | Where to suspect | What to check |
| --- | --- | --- |
| Lights off at both ends | Plug, cable | Replug, direct connection with another cable |
| Only one end lit | Port | Move to another LAN port |
| Lights up with another cable | Cable | Don't use the original cable; store and replace |
| No cable lights up | PC-side settings | Enable the adapter, change USB port |

## Summary

- Check the plugs at both ends and cable damage first
- Confirm you are plugged into a LAN port, not the WAN port
- Narrow down with a spare cable and a short direct connection
- If it still doesn't light up, look at the PC's adapter settings and USB port

For reviewing your whole internet service, see [internet lines for remote work](/sns-affiliate-loop/en/2026/12/09/iteration-068-home-internet-line/); for checking your network environment, see [network setup for remote work](/sns-affiliate-loop/en/2026/12/09/iteration-139-home-office-network/).

## References

- Microsoft Support "Fix Ethernet connection problems in Windows": [Page](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/fix-ethernet-connection-problems-in-windows) (checked: 2026-12-15)
- Buffalo "FAQ": [Page](https://www.buffalo.jp/support/faq/) (checked: 2026-12-15)
- TP-Link Japan "What should I do when the router's Wi-Fi is unstable?": [Page](https://www.tp-link.com/jp/support/faq/722/) (checked: 2026-12-15)
