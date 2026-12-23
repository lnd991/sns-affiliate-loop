---
layout: post
title: "Checklist before changing your router's DNS settings"
description: "Before touching a router's DNS settings: DNS's role, recording current values, the reason for the change, affected devices, impact on speed and privacy, and how to restore."
category: network
translation_key: router-dns-settings-checklist
lang: en
permalink: /en/2026/12/12/router-dns-settings-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-885.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

DNS, which looks up the destination address from a website's name, can be switched all at once in the router settings. Convenient as that is, changing the values affects every device in the home, so decide the purpose and how to restore before working. For a basic review of the admin screen, see [Checklist for reviewing initial router settings](/sns-affiliate-loop/en/2026/12/12/router-admin-settings-checklist/); for measuring speed after the change, see [Home network speed test checklist](/sns-affiliate-loop/en/2026/12/12/home-network-speed-test-checklist/). If you keep admin passwords, reading [Password manager checks](/sns-affiliate-loop/en/2026/12/12/password-manager-checklist/) too gives peace of mind.

## Checks before you start

| Item | What to check |
| --- | --- |
| Role of DNS | That it resolves names to destinations, and where the setting is in effect: router, device or browser |
| Recording current values | The DNS server values in the admin screen, manual overrides on devices, a screenshot of the screens before changes |
| Reason for the change | What do you want to improve: a specific site, speed, filtering or privacy? |
| Affected devices | Which devices are affected: Wi-Fi and wired, PCs, phones, game consoles, home appliances |
| Impact on speed and privacy | Changes in response time, that query content is passed to the provider, how ad blocking and logs are handled |
| How to restore | Steps to return to the original values, alternate DNS if it won't connect, whether the provider has recommended settings |

DNS is the mechanism that converts names like www.example.com into IP addresses. Many devices use the DNS handed out by the router, but devices or browsers may specify a different DNS. Without organizing where the setting is in effect, you get cases where you think you changed it but didn't, or where only some devices behave differently.

Current values are shown on the WAN side or in the DHCP distribution items of the admin screen. Note not just the values but also manual settings on devices, VPN apps and the browser's secure DNS setting, and take screenshots.

Make the reason specific. Not "it seems like it would be faster" but one sentence such as: a certain site responds slowly, I want filtering for the family, or I want to change providers. If there is no reason, keeping the current settings is safer.

Affected devices are everything connected to the same router, Wi-Fi or wired: work PCs, phones, TVs, game consoles, smart home appliances. If you want to change only certain devices, check whether a device-side setting can do it.

Speed and privacy differ by provider: both response time and how queried names are handled. For DNS advertised with ad blocking or filtering, read the provider's explanation of what is blocked and what is recorded. Speed can't be compared without matching measurement conditions.

For restoring, note the original values before working, and check whether your provider has recommended settings. Prepare for the router not responding by deciding how to get into the admin screen and the order of restarts.

## Checks after setup

1. Check in the admin screen that the new DNS is in effect.
2. Open web pages on a PC and smartphone, over wire and Wi-Fi.
3. Check which sites fail to resolve, and that internal systems and email work.
4. Measure speed several times at different times of day, and compare with records from before the change.
5. See whether filtering or ad blocking works as intended.
6. If there are problems, return to the original values and confirm every device can communicate.

When troubleshooting, change only one item at a time. If only one device misbehaves, suspect the device settings; if everything does, suspect the router.

Related articles: [Checklist before setting up DNS filtering on your router](/sns-affiliate-loop/en/2026/12/12/router-dns-blocking-checklist/), [Checklist before using your router's bandwidth monitor](/sns-affiliate-loop/en/2026/12/12/router-bandwidth-monitor-checklist/), [Checklist before setting up DNS over HTTPS (DoH)](/sns-affiliate-loop/en/2026/12/12/router-dns-over-https-checklist/), [Checklist before reviewing your router's time (NTP) settings](/sns-affiliate-loop/en/2026/12/12/router-ntp-settings-checklist/), and [Steps for checking DNS settings when a site won't open or is slow](/sns-affiliate-loop/en/2026/12/12/dns-settings-checklist/).

## Summary

- Check DNS's role and where the setting is in effect: router or device
- Record the current values and screens, and organize the reason, affected devices, and impact on speed and privacy
- Decide how to restore before changing, and check on several devices and times of day afterward

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the Appropriate Introduction and Implementation of Telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
