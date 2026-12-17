---
layout: post
title: "When the 5 GHz SSID is not visible — checking both the device and the router"
description: "When the 5 GHz SSID does not appear in a device's list, this organizes the steps to check in order: the device's support, the SSID name and settings, the router's wireless settings, and distance and a restart."
category: network
translation_key: wifi-5ghz-invisible
lang: en
permalink: /en/2026/12/15/wifi-5ghz-invisible/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-54022.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

You may see the 2.4 GHz SSID but the 5 GHz SSID does not appear in the list. Possible reasons: the device does not support 5 GHz, the 5 GHz SSID is disabled on the router, or the naming makes them hard to tell apart. Check from both the device and the router, in order. This article contains affiliate advertising (product links).

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="When the 5 GHz SSID is not visible, check in the order of the device's support, the SSID display, the router's wireless settings, then distance and a restart">
<defs><marker id="arr54022" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Device support</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54022)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. SSID display</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54022)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Router settings</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54022)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Distance &amp; restart</text>
</svg>
<figcaption>Separating first whether it is the device side or the router side makes it harder to change the wrong setting.</figcaption>
</figure>

## Check whether the device supports 5 GHz

First, check whether the device itself supports 5 GHz Wi-Fi. Older devices and some equipment are 2.4 GHz only. Also try whether a newer device can see the 5 GHz SSID. If other devices cannot see it either, suspect the router side. You can check the supported wireless types in the device's manual or the maker's product page.

## Check the names of the SSIDs you can see

Check whether the SSIDs in the list have the same name for 2.4 GHz and 5 GHz. With the same name, the device switches automatically, so the 5 GHz SSID is not shown separately. In the router's settings screen, check whether the 2.4 GHz and 5 GHz have different names, or whether they are set to be merged into one SSID. Apple's recommended settings also describe a setup with a separate name for each band.

## Check the router's wireless settings

In the router's admin screen, check whether 5 GHz wireless is enabled and whether SSID broadcasting is on. Also check that only another SSID, such as guest Wi-Fi or a child-unit function, is not the one enabled. Right after changing settings, it may take time to apply. If the firmware is old, update it following the maker's guidance.

## Move closer and check again

Move the device near the router and refresh the list. If it is hard to find from a distant room but visible up close, that is a reason to review the placement or consider a repeater. To refresh the list, toggle Wi-Fi off and on, or restart the device, and look again. Microsoft's guidance also gives steps to refresh the network list and try moving closer to the router.

## Isolate from the symptom

| Symptom | Suspect | What to check |
| --- | --- | --- |
| Visible on other devices | Device support | Device specifications and Wi-Fi settings |
| Visible up close | Placement and distance | Obstacles and placement |
| Not visible on any device | Router settings | 5 GHz wireless enabled or disabled |
| Only one shown with the same name | SSID merge setting | Separate names per band |

If you changed the SSID name or password, remove the network on connected devices once and rejoin. If it does not get fixed, check the guidance for your model number with the maker's support.

## Summary

- Compare whether the device supports 5 GHz and whether other devices can see it
- Check whether 2.4 GHz and 5 GHz have the same SSID name
- Check whether 5 GHz wireless is enabled on the router
- Move closer, refresh the list, and restart if needed

For reviewing the whole configuration, see also [Reviewing router settings](/sns-affiliate-loop/en/2026/12/15/router-settings-review/); for reach, [Mesh Wi-Fi checklist](/sns-affiliate-loop/en/2026/12/11/mesh-wifi-checklist/); for home Wi-Fi security settings, [Home Wi-Fi security](/sns-affiliate-loop/en/2026/12/09/iteration-073-home-wifi-security/).

## References

- Microsoft Support: Fix Wi-Fi connection issues in Windows: [Page](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/fix-wi-fi-connection-issues-in-windows) (checked: 2026-12-15)
- Apple Support: Recommended settings for Wi-Fi routers and access points: [Page](https://support.apple.com/en-us/102766) (checked: 2026-12-15)
- Buffalo: FAQ: [Page](https://www.buffalo.jp/support/faq/) (checked: 2026-12-15)
