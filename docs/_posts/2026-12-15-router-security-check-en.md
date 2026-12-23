---
layout: post
title: "Router security check — inspect the admin screen, Wi-Fi, external exposure, and connected devices in order"
description: "When checking your router's security, this organizes the order for reviewing the admin password, firmware, Wi-Fi encryption, remote management and UPnP, and the list of connected devices."
category: network
translation_key: router-security-check
lang: en
permalink: /en/2026/12/15/router-security-check/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52091.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

Your router is the "entrance" through which your home's PCs, smartphones, and smart appliances all pass. If you have used it for years with the settings from when it was installed, the admin password may still be the default, or ports you opened for an old game console may still be open. A security check is not a task of changing everything at once; it is a task of looking at "how things stand now" in order from the items with the biggest impact, and changing only what is needed.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="For a router security check, proceed in the order of record, admin screen, Wi-Fi, external exposure, connected devices">
<defs><marker id="arr-router-security-check" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="78" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. Record</text>
<path d="M153 75H183" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-security-check)"/>
<rect x="188" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="258" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. Admin screen</text>
<path d="M333 75H363" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-security-check)"/>
<rect x="368" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="438" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. Wi-Fi</text>
<path d="M513 75H543" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-security-check)"/>
<rect x="548" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="618" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. External exposure</text>
<path d="M693 75H723" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-security-check)"/>
<rect x="728" y="45" width="64" height="60" rx="10" fill="#312e81"/>
<text x="760" y="82" text-anchor="middle" fill="#ffffff" font-size="15">5. Devices</text>
</svg>
<figcaption>Record the current state first, then check in the order of entrance, radio, external exposure, and connected devices.</figcaption>
</figure>

## Record first, then decide priorities

After logging in to the admin screen, before making changes, keep screenshots or an export of the settings: the Wi-Fi settings, the admin login method, port forwarding, the list of connected devices, and so on. If you note "the date changed, the reason, and the original value," you will be able to decide faster whether to roll back when something stops connecting. Do the work from a wired-LAN PC, which is less likely to lose its connection in the middle of a change. How to get into the admin screen is covered in the [checklist for confirming initial settings in the router admin screen](/sns-affiliate-loop/en/2026/12/12/router-admin-settings-checklist/).

## Harden the admin screen entrance

The first thing to look at is the password for logging in to the admin screen. If it is still the device's default password, anyone who can connect to the Wi-Fi can change the settings. Change it to a long, hard-to-guess password, and make it different from the Wi-Fi password. Next, check the firmware and enable automatic updates if available. While you are at it, checking the end-of-support schedule for your model on the manufacturer's support page tells you whether this is a device where you should think about replacing it before reviewing settings.

## Check the Wi-Fi encryption and password

For Wi-Fi encryption, make WPA3 Personal your first choice, and choose WPA2/WPA3 Transitional if you have older devices. Check that WEP, TKIP, or "no encryption" settings are not left behind. Apple's support page also recommends WPA3 Personal or WPA2/WPA3 Transitional, and advises avoiding WEP, TKIP, and open settings. For passwords, separate the Wi-Fi one you might share with family or guests from the admin-screen one, and make both long and hard to guess.

## Close settings that let people in from outside

Next are the paths that let people enter your home from the internet side. If you do not plan to operate things from outside, turn remote management off. UPnP is a mechanism that lets game consoles and apps open ports automatically, so turning it off is an option if you have devices that don't use it. For ports you opened manually, decide based on whether you can explain what you opened them for.

| Item | Example of a risky state | What to decide after checking |
| --- | --- | --- |
| Admin screen | Still the default password | Change it right away, and make it different from the Wi-Fi one |
| Firmware | Updates have stopped | Enable automatic updates. If support has ended, consider replacing the device |
| Wi-Fi encryption | WEP, TKIP, or no encryption | Use WPA2 or later, and replace the older devices instead |
| Remote management | Enabled though unused | Turn it off |
| UPnP / port forwarding | Settings you can't explain remain | Close the ones you don't use first |

## The connected-device list and unfamiliar devices

Compare the connection list in the admin screen with the devices in your home. Even if names are model numbers or "unknown", the count and connection times give you a clue. If there is a device you don't recognize, first change the Wi-Fi password, and then identify the device afterward. MAC address filtering can be spoofed, so it is no substitute for encryption. For the full picture of the audit, see the [checklist to confirm before starting a home Wi-Fi security audit](/sns-affiliate-loop/en/2026/12/12/wifi-security-audit-checklist/); for how to change the admin password, see [Changing the router's admin password](/sns-affiliate-loop/en/2026/12/15/iteration-163-network-router-password/) as well.

## Summary

- Before changing anything, record the screens and settings
- Look first at the admin password, firmware, and support period
- Use WPA2 or later encryption for Wi-Fi, with a long password
- For remote management, UPnP, and port forwarding, close anything you can't explain
- Cross-check the connected-device list, and make checking twice a year a habit

Also worth reading: [When Wi-Fi connected devices increase — checking the list and usage in order](/sns-affiliate-loop/en/2026/12/15/wifi-many-devices-check/)

## References

- Ministry of Internal Affairs and Communications "Safe Use of Wireless LAN (Wi-Fi) (Ensuring Security)": [Page](https://www.soumu.go.jp/main_sosiki/cybersecurity/wi-fi/) (checked: 2026-12-15)
- Apple Support "Recommended settings for Wi-Fi routers and access points": [Page](https://support.apple.com/en-us/102766) (checked: 2026-12-15)
