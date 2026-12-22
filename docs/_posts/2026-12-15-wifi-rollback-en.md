---
layout: post
title: "Making Wi-Fi settings restorable — notes before changes and the rollback order"
description: "Items to note before changing the Wi-Fi SSID, password or encryption method, and the procedure for restoring them when a device can't connect."
category: network
translation_key: wifi-rollback
lang: en
permalink: /en/2026/12/15/wifi-rollback/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52104.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Changing Wi-Fi settings can disconnect every device in the house at once, including the PC you're working on. When working from home, losing the means to restore can stop your work, so here we organize how to note things before changes and the rollback order.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="For Wi-Fi settings, proceed in the order of noting, working wired, one change, checking on devices, and deciding">
<defs><marker id="arr-wifi-rollback" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="78" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. Note</text>
<path d="M153 75H183" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wifi-rollback)"/>
<rect x="188" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="258" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. Work wired</text>
<path d="M333 75H363" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wifi-rollback)"/>
<rect x="368" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="438" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. One change</text>
<path d="M513 75H543" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wifi-rollback)"/>
<rect x="548" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="618" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. Check devices</text>
<path d="M693 75H723" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wifi-rollback)"/>
<rect x="728" y="45" width="64" height="60" rx="10" fill="#312e81"/>
<text x="760" y="82" text-anchor="middle" fill="#ffffff" font-size="15">5. Decide</text>
</svg>
<figcaption>Wi-Fi changes: note first, then one at a time. One session lasts until you can check on a device.</figcaption>
</figure>

## Divide what can be restored into three

There are three places to restore Wi-Fi settings. Values in the admin page can be restored by typing them in, but if your model can export a settings file, restoring that is more reliable. On the device side, if it still remembers the old SSID or password, it will look like it "can't connect," so a separate "forget" step is needed. You may not recover by restoring only the router if you don't restore the device side. Router-wide settings are covered in [the article on restoring router settings](/sns-affiliate-loop/en/2026/12/15/router-rollback/).

## Wi-Fi items to note before changes

Open the Wi-Fi screen in the admin page and keep both a screenshot and a note. Writing values as "item, original value, date changed, reason" makes them easier to find when restoring. For what to prioritize when reviewing, [the article on reviewing Wi-Fi settings](/sns-affiliate-loop/en/2026/12/15/wifi-settings-review/) is helpful.

| Item | What to note | Where restoring gets tricky |
| --- | --- | --- |
| SSID | Name per band | With different names per band, it is easy to pick the wrong target |
| Password | Original string (including symbols) | If mistyped, devices can't auto-connect |
| Encryption method | WPA3, WPA2/WPA3 mixed, etc. | Old devices can't connect to newer methods |
| Guest network | Name, password, enabled/disabled | Work and private use get mixed up |

Apple recommends backing up before changes and, after changes, "forgetting" the network on each device and rejoining. The Ministry of Internal Affairs and Communications' home guidance also mentions checking settings regularly.

## Work from a wired LAN PC, one change at a time

Do the work from a PC connected by wired LAN rather than Wi-Fi. Changing the SSID or encryption method disconnects you too. Make only one change at a time, and check the connection on a smartphone after each. Avoid doing this right before a meeting or the night before a deadline. Changing encryption and password at the same time makes the cause unknowable.

## Restoring devices that can't connect

First, on the device side, select the previous network again. In Windows, run "Forget" on the known network under "Wi-Fi" and connect again (Microsoft). If you changed only the password, [the checklist before changing the Wi-Fi password](/sns-affiliate-loop/en/2026/12/12/wifi-password-change-checklist/) is also helpful. If that still doesn't work, check whether you can get into the router over wired. If you can, restore the noted original values or restore the settings file.

If you can't get in, proceed in the order of power-cycling, rechecking the wired connection, and factory resetting. A reset erases settings, so your notes are the last restore point. Windows' "Network reset" is a last resort; it also resets adapter and related software settings.

## Summary

- Wi-Fi restores at three levels: admin page, settings file and device-side memory
- Before changing, note the SSID (per band), password, encryption method and guest settings
- Work from a wired LAN PC, and make only one change at a time
- When you can't connect: "Forget" on the device → admin page over wired → reset, in that order
- After restoring, verify the connection and update your notes and settings file

## References

- Apple Support "Recommended settings for Wi-Fi routers and access points": [Page](https://support.apple.com/en-us/102766) (checked: 2026-12-15)
- Microsoft Support "Fix Wi-Fi connection issues in Windows": [Page](https://support.microsoft.com/en-us/windows/fix-wi-fi-connection-issues-in-windows-9424a1f7-6a3b-65a6-4d78-7f07eee84d2c) (checked: 2026-12-15)
- Ministry of Internal Affairs and Communications "Safe use of wireless LAN (Wi-Fi) (ensuring security)": [Page](https://www.soumu.go.jp/main_sosiki/cybersecurity/wi-fi/) (checked: 2026-12-15)
