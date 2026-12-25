---
layout: post
title: "How to check whether it's a provider outage"
description: "When the internet won't connect: isolate your own equipment, the line operator and the provider in order, and check official maintenance and outage information."
category: network
translation_key: iteration-161-network-provider-outage
lang: en
permalink: /en/2026/12/15/iteration-161-network-provider-outage/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51017.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=network%20provider%20outage&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When the internet drops while you're working from home, you want to know first whether the cause is your own equipment or an outside outage. Causes split between the router, the line operator and the provider, so here's the checking order and how to read official information.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="When nothing connects: record symptoms, check your own equipment, the line operator's information, then the provider's information, in that order">
<defs><marker id="arr161" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Record symptoms</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr161)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Your equipment</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr161)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Line operator</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr161)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Provider</text>
</svg>
<figcaption>Checking from your home equipment outward makes it easier to narrow the scope of the cause.</figcaption>
</figure>

## First, split by "how far it connects"

Before contacting support, note the scope of the symptom. The scope changes what you suspect.

| Symptom | Suspect | How to check |
| --- | --- | --- |
| Only one device won't connect | Device settings | Connect another device to the same Wi-Fi |
| Every device in the house fails | Router, line | Look at the lights, try wired |
| Only a specific site won't open | The site | Open another site |
| Slow or intermittent | Radio, congestion | Compare with wired or another time of day |

If the same site opens when you tether your phone to the mobile network, the problem is very likely on your home side.

## Check your own equipment first

- The lamp states on the router and ONU (optical network unit)
- Whether the LAN cable has come out; reseat it
- Unplug the router, wait a few dozen seconds, restart
- Try another device or a wired connection

If only Wi-Fi cuts out now and then, suspect radio conditions or device settings too. Details are organized in [Narrowing down Wi-Fi that drops now and then](/sns-affiliate-loop/en/2026/12/15/iteration-147-device-wifi-drops/). The difference between 2.4 GHz and 5 GHz is summarized in the [checklist for using 2.4 GHz and 5 GHz properly](/sns-affiliate-loop/en/2026/12/13/wifi-24ghz-5ghz-checklist/).

## Look at the line operator and the provider separately

The fiber line portion (such as FLET'S) and the provider are often different companies, and maintenance/outage information is published separately. Line operators differ between East and West Japan, so where to check depends on your area.

- East Japan area: NTT East "Outages, disasters and earthquakes"
- West Japan area: NTT West "Construction and outage information"
- Provider: your provider's maintenance and outage information (e.g., OCN)

The NTT West page lets you search by prefecture, city and service, and you can register for maintenance/outage email notices. The OCN page gathers links to NTT East, NTT West, Docomo and Hikari TV under "Outage information other than OCN," so you can move from the provider page to the line-side information.

## Points for reading official information

- Distinguish maintenance from outages (a maintenance stop isn't necessarily a fault)
- Check whether it's "in progress" or "restored," and whether the area and service match your contract
- If no device in the house works at the same time and the official information lists it, an outage is likely

On the other hand, absence from official information doesn't guarantee there's no outage. The NTT West page also states that information may not be posted depending on the status of works and faults, and that it does not guarantee that all information is posted. If it's only slow, Wi-Fi radio conditions and congestion at certain times also play a role. Items to check when choosing a line are summarized in [Four points to check before applying for a home fiber line](/sns-affiliate-loop/en/2026/12/09/iteration-068-home-internet-line/).

## When it's an outage, and when it isn't

If an outage is listed, check the official information for the recovery outlook, and consider switching to another connection such as phone tethering so work doesn't stop.

If it isn't listed, check equipment, cables and devices in order, and consult the provider's support if it isn't fixed. Having the following records ready speeds things up.

- Date and time it started, and how long the symptom lasted
- Wired or wireless, and which devices were affected
- The router model number and the error shown
- What you found in the official maintenance/outage information

## Summary

- Record the impact scope separately: device, router, line
- Check official information from the line operator and the provider separately
- Even without information, don't jump to conclusions; gather records and consult support

## References

- NTT East "Outages, disasters and earthquakes": [Page](https://www.ntt-east.co.jp/info/trouble.html) (checked: 2026-12-15)
- NTT West "Construction and outage information": [Page](https://outage.ntt-west.co.jp/info-report/ku010/kU010010/) (checked: 2026-12-15)
- OCN "Construction and outage information": [Page](https://support.ocn.ne.jp/maintenance/) (checked: 2026-12-15)
