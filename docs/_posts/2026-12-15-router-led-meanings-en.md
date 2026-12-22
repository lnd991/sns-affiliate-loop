---
layout: post
title: "What the router lamps mean — check power, line, Wi-Fi, and LAN in order"
description: "When a router lamp is off or blinking red, this organizes the procedure for checking in the order of power, the line-side connection, Wi-Fi, and LAN ports, comparing against the manual for your model."
category: network
translation_key: router-led-meanings
lang: en
permalink: /en/2026/12/15/router-led-meanings/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-53011.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Router lamps differ by model in which color means which state, so judging from generalities alone often leads you astray. First check whether it has power, then narrow down in the order of the line-side connection, Wi-Fi, and LAN ports, and finally confirm what the lamps mean in the manual for your model.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="For router lamps, check in the order of power, line, Wi-Fi, and LAN">
<defs><marker id="arr53011" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Power</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53011)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Line</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53011)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Wi-Fi</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53011)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. LAN &amp; manual</text>
</svg>
<figcaption>Don't decide from the lamp color alone; check in order from upstream.</figcaption>
</figure>

## Start with the power

When the power lamp is off, before concluding the router itself is broken, check the power cable and AC adapter connections and the switch on the outlet side. If it runs through a power strip, check that the strip isn't switched off either. If it is blinking, check the manual for your model to see whether that means it is starting up or something is wrong. On some models, blinking represents a normal startup sequence.

## Isolate with the line-side lamps

Once it has power, look at the lamps showing the connection to the optical line terminal (ONU) or modem. If the router is on but the internet doesn't work, and this lamp is off or showing an error, no amount of reviewing router settings will fix it. Check that the cable is correctly in the WAN port and whether it can be reseated; if the problem continues, contact the line operator or device maker support and describe the lamp state exactly as it is.

## Look at the Wi-Fi and LAN lamps

When the Wi-Fi lamp is off, the wireless function may have been turned off unintentionally. Check the Wi-Fi switch on the router body and the settings in the admin screen. For LAN port lamps, look only at the ports you have used. It is not a fault for unused ports to be dark. Apple's router settings guide also treats checking the connection state as a prerequisite before changing settings on the device side.

## Symptoms and where to suspect

| Symptom | Where to suspect | What to check |
| --- | --- | --- |
| All lamps are off | Power | Cable, AC adapter, outlet, power strip |
| Only the power lamp is on | Line side | WAN cable, lamps on the terminal device |
| Only Wi-Fi doesn't work | Wireless settings | Wi-Fi switch, wireless settings in the admin screen |
| Only wired doesn't work | LAN side | Port number, cable seating |

Buffalo's and TP-Link's official FAQs also explain the meaning of the lamps and connection procedures by model. Rather than judging by the color name alone, the surest way is to find the same lamp name on the page for your model.

## Summary

- First check the power cable and outlet, starting from the power lamp
- If the line-side lamps show an error, check upstream of the router settings
- Check Wi-Fi and LAN separately, by port and by function
- Lamp meanings differ by model, so always compare against the manual for your model

For choosing the line itself, see [Home internet line for remote work](/sns-affiliate-loop/en/2026/12/09/iteration-068-home-internet-line/); for checking your whole home network, see [Network environment for working from home](/sns-affiliate-loop/en/2026/12/09/iteration-139-home-office-network/).

## References

- Buffalo "FAQ": [Page](https://www.buffalo.jp/support/faq/) (checked: 2026-12-15)
- TP-Link Japan "What should I do when the router's Wi-Fi is unstable?": [Page](https://www.tp-link.com/jp/support/faq/722/) (checked: 2026-12-15)
- Apple Support "Recommended settings for Wi-Fi routers and access points": [Page](https://support.apple.com/en-us/102766) (checked: 2026-12-15)
