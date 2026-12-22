---
layout: post
title: "Changing the router admin password — steps and checks from the default"
description: "Log in to the router admin screen and change the admin password from its default: what to note down first, how to choose a password, checks afterward, and what to do if you get locked out."
category: network
translation_key: iteration-163-network-router-password
lang: en
permalink: /en/2026/12/15/iteration-163-network-router-password/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51019.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

The router admin screen is the entry point for changing your home network settings wholesale: Wi-Fi, firmware and more. If you leave the default password, a third party could change settings using values from the manual or the sticker on the unit. Here's everything from preparation to post-change checks.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Changing the admin password: note the information, log in, change it, log in again and store it, in that order">
<defs><marker id="arr163" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Note info</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr163)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Log in</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr163)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Change password</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr163)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Re-login, store</text>
</svg>
<figcaption>Do it in the order note → log in → change → log in again, and finally store the new password.</figcaption>
</figure>

## Why change the admin password

Once someone can log in to the admin screen, they can change almost anything in the home network: the Wi-Fi password, external connections, DNS, firmware. The default username and password are in the manual and on the unit sticker, and are guessable for the same model.

The Ministry of Internal Affairs and Communications' guidance for home Wi-Fi users names using a hard-to-guess password and checking the router settings periodically as key points. IPA's "Guide for safe selection and use of internet-connected products" also says products with account settings should be changed right after purchase. The Wi-Fi password and admin password have different roles, so use different values. For changing the Wi-Fi side, see [Checklist before and after changing your Wi-Fi password](/sns-affiliate-loop/en/2026/12/12/wifi-password-change-checklist/); for day-to-day settings, the article on [setting up home Wi-Fi security](/sns-affiliate-loop/en/2026/12/09/iteration-073-home-wifi-security/) is also useful.

## What to note down before changing

Write down the following before starting. Use a PC with a wired LAN connection if possible, so you can keep going even if Wi-Fi drops mid-change.

| What to note | Why |
| --- | --- |
| Admin screen address | The IP address such as 192.168.0.1, or the URL the maker provides. Shown in the manual or sticker |
| Current username and password | Needed to log in. Keep them distinct from the new values so you can roll back |
| Wi-Fi SSID and password | Different from the admin password. Used to check when you can't connect after the change |
| Settings backup | If there's an export feature, save it before changing |
| Reset button location | The last resort for initializing if you get locked out |

Keep the settings backup on your PC or cloud, not on the router itself. Initial admin setup is summarized in [Checklist for reviewing router admin settings](/sns-affiliate-loop/en/2026/12/12/router-admin-settings-checklist/).

## How to change it in the admin screen

Menu names and layouts differ by model. The following is the general flow; adapt it to what you actually see and the maker's support pages.

1. Connect the PC to the router via LAN cable or stable Wi-Fi.
2. Open the admin address in a browser.
3. Log in with the current username and password.
4. Open items such as "Administrator password," "Login password," or "System management."
5. Decide a new password, enter it in the confirmation field too, and save.
6. You'll be logged out automatically, so log in again with the new password.

After saving, wait tens of seconds for it to take effect. Don't cut the power even if the screen stops opening.

## How to choose a password

IPA recommends passwords that are "as long as possible," "complex," and "not reused." This applies to the admin password too.

- Aim for 12 characters or more; longer is harder to guess.
- Don't reuse a password from another service or your Wi-Fi.
- Avoid easily guessed words like admin, password, birthdays or addresses.
- Store it in a password manager; if writing it on paper, keep it somewhere locked.

Prioritize changing the default first, and also change it if you suspect a leak. If the household manages it together, decide who shares it and how.

## Checking afterward, and if you get locked out

After changing it, check that you can log in again with the new password. Also confirm the Wi-Fi SSID and password haven't changed (if you changed only the admin one). Retake the backup in the new state and store the password where you keep passwords.

If you can't get in, first check upper/lower case, full-width/half-width, and your input mode. If that fails, try the default, and the last resort is initializing with the reset button. Initializing returns all settings, including Wi-Fi, to defaults, requiring reconnection and reconfiguration. Even with a backup, you may not be able to restore if you can't log in, so read the manual's steps before doing it.

## Summary

- Change the admin screen password from the default, and make it different from the Wi-Fi password
- Before changing, note the admin address, login info, Wi-Fi settings, backup, and reset button location
- After changing, confirm you can log in again, redo the backup and storage. If locked out, understand the impact of initialization before doing it

## References

- Ministry of Internal Affairs and Communications (Japan) "Safe use of wireless LAN (Wi-Fi) (ensuring security)": [Page](https://www.soumu.go.jp/main_sosiki/cybersecurity/wi-fi/) (checked: 2026-12-15)
- IPA "Unauthorized login countermeasures feature page": [Page](https://www.ipa.go.jp/security/anshin/measures/account_security.html) (checked: 2026-12-15)
- IPA "Guide for safe selection and use of internet-connected products - detailed edition": [Page](https://www.ipa.go.jp/security/guide/vuln/forconsumer.html) (checked: 2026-12-15)
