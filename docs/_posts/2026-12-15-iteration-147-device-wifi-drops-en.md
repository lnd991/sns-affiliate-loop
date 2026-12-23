---
layout: post
title: "Narrowing down Wi-Fi that drops now and then — from scope to cause"
description: "When Wi-Fi drops intermittently: work out whether it's one device or all, radio or line, router or device, in that order."
category: device
translation_key: iteration-147-device-wifi-drops
lang: en
permalink: /en/2026/12/15/iteration-147-device-wifi-drops/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51003.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Wi-Fi drops now and then, cuts out only during meetings, is slow in a particular room. There may be more than one cause, so before buying anything, narrow "the scope where it happens."

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="When Wi-Fi drops: record symptoms, scope, radio vs line, device, in that order">
<defs><marker id="arr147" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Record symptoms</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr147)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Scope</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr147)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Radio or line</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr147)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Check devices</text>
</svg>
</figure>

## Record the symptoms

Narrowing down starts with records. Noting the following also helps when you contact support.

- The time it dropped and how long it lasted
- Whether it was one device or every device in the house
- Whether it also drops over wired LAN

Write down what you were doing just before the drop and whether other devices dropped at the same time; that makes it easier to reproduce. Recording as a combination of "time, device in use, location, wired or wireless" makes it easier to try the same conditions later. Don't judge from a single event: seeing whether the same phenomenon occurred several times tells it apart from an accidental delay.

## Split by one device or all devices

| Symptom | Suspect | How to check |
| --- | --- | --- |
| Only the laptop drops | Device settings, power saving | Does a phone in the same room drop too? |
| All devices drop | Router, line | Does it drop over wired too? Look at the lights |
| Drops only in a particular room | How radio reaches | Try reproducing it near the router |

If it's one device, suspect the device; if all, suspect the router or line first. When the difference between rooms is large, the [checklist for using 2.4 GHz and 5 GHz properly](/sns-affiliate-loop/en/2026/12/13/wifi-24ghz-5ghz-checklist/) is also useful.

## Separate radio from line

1. Look at the router's lights and admin screen
2. Test communication to the router and to the outside separately
3. See whether the same symptom occurs over wired LAN
4. Check whether other devices drop at the same time

If it drops over wired too, it's upstream on the line; if only wireless, it's likely the radio or the device side.

Compare whether the drop times coincide with times you use a microwave or induction cooker. If symptoms decrease on days you don't use them, that's grounds to suspect the influence. Even if an appliance is a candidate, don't replace it right away: first see whether symptoms change before and after easier changes like moving it away or shifting the time of use.

## Check the router side

- Unplug the power, wait several tens of seconds, and restart
- Update the firmware (the Ministry of Internal Affairs and Communications also recommends updating and periodic checks)
- Check whether the router is within its support period
- Avoid the floor, metal shelves and the microwave; place it high with a clear line of sight

The Ministry of Internal Affairs and Communications' guideline for home Wi-Fi lists five points: choosing WPA2 or WPA3, a hard-to-guess password, a router within its support period, firmware updates, and periodic review of settings. When drops continue, checking these five first puts your troubleshooting on solid ground.

Information for each model number can be found at the maker's [customer support](https://www.buffalo.jp/support/).

## Check the device side

- Restart the device
- Update the OS and Wi-Fi driver
- Check whether a power-saving setting is turning off Wi-Fi

If it started dropping right after you changed a setting, revert to the previous state and compare. Record the date and items you changed so you know whether you changed the router side or the device side. For details on encryption and passwords, see the article on [setting up home Wi-Fi security](/sns-affiliate-loop/en/2026/12/09/iteration-073-home-wifi-security/).

## When it still doesn't get fixed

1. Switch to wired or mobile connection so work doesn't stop
2. Check the line provider's outage information ([the four points to check before applying for a fiber line](/sns-affiliate-loop/en/2026/12/09/iteration-068-home-internet-line/))
3. Contact support with your symptom records

If it's stable over wired, the problem is narrowed to the wireless section; if it also drops over wired, that's material for consulting the line provider. Organizing the times and device scope of symptoms makes the inquiry go faster.

## Summary

- Record symptoms with time, scope and whether wired was affected
- If one device, suspect the device; if all, suspect the router or line first
- Separate radio from line by whether only wireless drops or wired does too
- Check firmware, placement and power-saving settings in order
- Keep the date and items of any setting change, and revert one at a time to compare

## References

- Ministry of Internal Affairs and Communications (Japan) "Safe use of wireless LAN (Wi-Fi) (ensuring security)": [Page](https://www.soumu.go.jp/main_sosiki/cybersecurity/wi-fi/) (checked: 2026-12-15)
- Ministry of Internal Affairs and Communications (Japan) Radio Use Portal "Overview of high-frequency use equipment": [Page](https://www.tele.soumu.go.jp/j/ele/koshuha/index.htm) (checked: 2026-12-15)
- Buffalo "Customer support": [Page](https://www.buffalo.jp/support/) (checked: 2026-12-15)
