---
layout: post
title: "How to check Wi-Fi security — inspecting router settings one at a time"
description: "For home Wi-Fi, this guide covers inspecting encryption, the two kinds of passwords, unnecessary features, firmware and connected devices in the admin page, one at a time."
category: network
translation_key: wifi-security-check
lang: en
permalink: /en/2026/12/15/wifi-security-check/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52092.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

Home Wi-Fi is often left untouched for years after it is set up once. Encryption, passwords and router features are not necessarily safe just because they are at their defaults. Before working from home, inspect them in order in the admin page.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="A Wi-Fi security check proceeds in the order of encryption, password, unnecessary features, updates, and connected devices">
<defs><marker id="arr-wifi-security-check" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="73" y="82" text-anchor="middle" fill="#ffffff" font-size="14">1. Encryption</text>
<path d="M143 75H167" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wifi-security-check)"/>
<rect x="170" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="235" y="82" text-anchor="middle" fill="#ffffff" font-size="14">2. Passwords</text>
<path d="M305 75H329" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wifi-security-check)"/>
<rect x="332" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="397" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. Unneeded features</text>
<path d="M467 75H491" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wifi-security-check)"/>
<rect x="494" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="559" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. Updates</text>
<path d="M629 75H653" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wifi-security-check)"/>
<rect x="656" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="721" y="82" text-anchor="middle" fill="#ffffff" font-size="14">5. Connected devices</text>
</svg>
<figcaption>Work from the top, changing one thing at a time.</figcaption>
</figure>

## Prepare before checking

First, get ready the information for entering the admin page. The label on the device or the manual has the address (e.g., 192.168.0.1) and the initial username and password. Before changing anything, note whether the current SSID, encryption method and password are defaults. Make one change at a time so you can restore the original if the connection drops. Item names differ by model. The five basic measures are gathered in [the article on home Wi-Fi security settings](/sns-affiliate-loop/en/2026/12/09/iteration-073-home-wifi-security/).

The items to inspect are as follows.

| Item | Desired state | Guide for judgment |
| --- | --- | --- |
| Encryption method | WPA3 (WPA2 if unsupported) | If only WEP or WPA, update or replace |
| Network password | Unique and hard to guess | Change defaults or anything containing your name |
| Admin password | Changed from the default | Top priority if unchanged |
| WPS / UPnP / remote management | Off if not used | Check the manual for whether you need them |
| Firmware | Latest version | Check update notices and the support period |

## Check the encryption method

The first thing to look at is encryption. The Ministry of Internal Affairs and Communications advises choosing WPA2 or WPA3 and not using WEP. WEP is easy to decrypt and cannot be called safe. According to the Wi-Fi Alliance, WPA3 is mandatory for Wi-Fi CERTIFIED devices, and WPA3-Personal strengthens protection against password guessing, with Protected Management Frames (PMF) also mandatory. The FTC also considers WPA3 Personal best, and WPA2 Personal acceptable otherwise. For old models with only WPA and WEP, consider updating or replacing.

## There are two kinds of passwords

Next, check two passwords: the network password that connects devices to Wi-Fi, and the admin password for logging into the admin page. The FTC advises not leaving either at the default, and not using easily guessed words like names, addresses or brand names. If the SSID contains your name or model name, change that too. Changing the network side requires re-entering it on each device. Since you'll be stuck if you forget the admin one, record it in a safe place.

## Turn off features you don't use

Routers also have features that widen the attack surface. The FTC lists WPS, UPnP and remote management from outside as things to disable if not needed. WPS allows button-based connection but also allows connecting without a password. UPnP makes configuration convenient while sometimes opening unintended holes. Names differ by model, so before turning anything off, check the manual for the impact, and keep the firewall enabled.

## Check firmware and the support period

Firmware includes fixes for bugs and vulnerabilities. The Ministry of Internal Affairs and Communications advises using a router within its support period and keeping it up to date. Check the version in the admin page or the manufacturer's support page, and update if newer. The connection drops during an update, so do it when you have time. For equipment borrowed from a provider, check the provider's update policy (FTC).

## Inspect connected devices and guest networks

Finally, look at the connected device list. If it's only devices you can explain, that's fine. If there's a device you don't recognize, change the password and check again whether it disappears from the list. Preparing a separate guest network for visitors or appliances can contain any damage (FTC). When out and about, [the checklist before using a VPN](/sns-affiliate-loop/en/2026/12/11/vpn-for-remote-work-checklist/), and for overall work-from-home measures, [the article on information security measures](/sns-affiliate-loop/en/2026/12/09/iteration-075-home-office-security/) are helpful. The Ministry of Internal Affairs and Communications also recommends regular checks.

## Summary

- Change one thing at a time, noting the current settings first
- Choose WPA2 or better for encryption, preferably WPA3
- Change both passwords from defaults, and review unnecessary features and updates

## References

- Ministry of Internal Affairs and Communications "Safe use of wireless LAN (Wi-Fi) (ensuring security)": [Page](https://www.soumu.go.jp/main_sosiki/cybersecurity/wi-fi/) (checked: 2026-12-15)
- Wi-Fi Alliance "Security": [Page](https://www.wi-fi.org/discover-wi-fi/security) (checked: 2026-12-15)
- U.S. Federal Trade Commission (FTC) "How To Secure Your Home Wi-Fi Network": [Page](https://consumer.ftc.gov/articles/how-secure-your-home-wi-fi-network) (checked: 2026-12-15)
