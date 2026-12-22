---
layout: post
title: "Wired LAN security check — inspecting outlets, connected devices and settings in order"
description: "A wired LAN isn't automatically safe just because you plugged in a cable. Here is the order to check the outlet around the desk, the router's connected-device list, admin screen settings, and sharing settings on the PC."
category: network
translation_key: wired-lan-security-check
lang: en
permalink: /en/2026/12/15/wired-lan-security-check/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52093.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FLAN%E3%82%B1%E3%83%BC%E3%83%96%E3%83%AB%2F"
affiliate_advertiser: "楽天市場"
---

A wired LAN is often thought of as "safe" because radio waves don't leak, but plugging in a cable is also a route into the same network. If the outlet is somewhere people can touch, you need to check the devices beyond it and their settings too. Here, assuming a desk setup, we inspect in order: cabling, connected devices, router, and PC.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="For a wired LAN security check, go in the order: cabling, connected devices, router, PC settings, log">
<defs><marker id="arr-wired-lan-security-check" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="145" height="60" rx="10" fill="#312e81"/>
<text x="80" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. Cabling</text>
<path d="M158 75H183" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wired-lan-security-check)"/>
<rect x="188" y="45" width="145" height="60" rx="10" fill="#312e81"/>
<text x="260" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. Devices</text>
<path d="M338 75H363" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wired-lan-security-check)"/>
<rect x="368" y="45" width="145" height="60" rx="10" fill="#312e81"/>
<text x="440" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. Router</text>
<path d="M518 75H543" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wired-lan-security-check)"/>
<rect x="548" y="45" width="145" height="60" rx="10" fill="#312e81"/>
<text x="620" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. PC settings</text>
<path d="M698 75H723" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wired-lan-security-check)"/>
<rect x="728" y="45" width="64" height="60" rx="10" fill="#312e81"/>
<text x="760" y="82" text-anchor="middle" fill="#ffffff" font-size="14">5. Log</text>
</svg>
<figcaption>Look at the cabling around the desk before settings, and record changes at the end.</figcaption>
</figure>

## Start with the outlet and cabling

The first thing to look at is not a screen but behind the desk and around the floor. Trace where the work PC's LAN cable comes from and whether there is a hub or coupler in between. Check whether cables are exposed where anyone can plug or unplug them, and whether cables remain in unused ports. Labeling where each cable goes makes it easier to spot an "unknown cable" later.

## Inspect connected devices and the router's entry points

Open the connected-device (DHCP client) list in the router's admin screen and match it against the PCs, smartphones, TVs and networked appliances you use. Device names are often hard to read, so note MAC addresses and identify unknown devices by switching them off and seeing whether they disappear from the list.

If a device you don't recognize remains, change the admin password from its default and update the firmware. Also check whether remote management from outside, or unused UPnP or port forwarding entries, are left enabled. IPA also advises checking the manufacturer's site and applying the latest firmware to your home router. Note down what you change. For step-by-step procedures per item, see [Router security check](/sns-affiliate-loop/en/2026/12/15/router-security-check/).

| Where to look | What to check | Easy to overlook |
| --- | --- | --- |
| Cabling around the desk | Where cables come from, unused ports | Cables left in unused ports |
| Connected device list | Any unknown devices | Forgetting appliances' network features |
| Admin screen | Password, external exposure | Still on the default password |
| PC sharing settings | File sharing, connection profile | Sharing left on |

## Separate work and personal use

Putting work devices on the same network as personal PCs and appliances widens the scope a vulnerable appliance can affect your work. If you have a guest Wi-Fi or isolation feature, move appliances and visitors' devices there. For company-issued PCs, company rules come first. If you work on a personal PC, check how VPN and file sharing are handled according to IPA's guidance, and also cover [Information security for working from home](/sns-affiliate-loop/en/2026/12/09/iteration-075-home-office-security/). The Ministry of Internal Affairs and Communications telework security guidelines and checklist are also helpful.

## Check sharing settings and the connection on the PC

In Windows "Settings > Network & internet", check the connection type and profile; outside your home network, leaving it on "Public" makes sharing less likely. Wired adapters can be listed with `Get-NetAdapter`, which Microsoft's documentation also describes as a command that gets basic properties. Turn off unneeded sharing, and review OS updates, screen lock and password management too. For speed and link state, [Reviewing wired LAN settings](/sns-affiliate-loop/en/2026/12/15/wired-lan-settings-review/) is helpful.

## Know when authentication is required

A home wired LAN basically communicates as soon as you plug in a cable. On the other hand, wired ports in offices and shared spaces may control connections with authentication such as IEEE 802.1X. 802.1X controls access per port and can be combined with EAP mutual authentication or MACsec encryption. When connecting a company device, follow instructions and don't change settings on your own judgment.

## Summary

- Even on wired, check cabling and ports, including who can plug in
- Match the connected device list, and fix the default password and external exposure first
- Separate work and personal use, and check PC sharing settings and updates
- Record changes, and check unknowns with your company or the manufacturer

Also worth reading: [Fiber line security check — inspecting the ONU, connection details and contract in order](/sns-affiliate-loop/en/2026/12/15/fiber-line-security-check/), [VPN security check — reviewing the scope of protection, authentication, traffic leaks and updates in order](/sns-affiliate-loop/en/2026/12/15/vpn-security-check/), [ONU security check — inspecting the install location, settings screen and connection details in order](/sns-affiliate-loop/en/2026/12/15/onu-security-check/), [Wi-Fi repeater security check — reviewing the admin screen, encryption and operating mode in order](/sns-affiliate-loop/en/2026/12/15/repeater-security-check/)

## References

- Ministry of Internal Affairs and Communications "Ensuring security for telework": [Page](https://www.soumu.go.jp/main_sosiki/cybersecurity/telework/) (checked: 2026-12-15)
- IPA "Security precautions when teleworking": [Page](https://www.ipa.go.jp/security/anshin/measures/telework.html) (checked: 2026-12-15)
- IEEE 802.1 "802.1X: Port-Based Network Access Control": [Page](https://1.ieee802.org/security/802-1x/) (checked: 2026-12-15)
- Microsoft Learn "Get-NetAdapter": [Page](https://learn.microsoft.com/en-us/powershell/module/netadapter/get-netadapter) (checked: 2026-12-15)
