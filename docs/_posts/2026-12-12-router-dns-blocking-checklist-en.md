---
layout: post
title: "Checklist before setting up DNS filtering on your router"
description: "Before starting DNS filtering on your home router: the purpose, what to block, how to lift it, checking false blocks, reading logs, and how to restore."
category: network
translation_key: router-dns-blocking-checklist
lang: en
permalink: /en/2026/12/12/router-dns-blocking-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-988.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

DNS filtering is a mechanism where the router stops connections to specified categories or sites at the stage of resolving domain names. Unlike per-app restrictions, it applies at once to every device connected by Wi-Fi or cable. Convenient as that is, it can block sites you need for work, or leave you stuck not knowing how to lift it. Before configuring, write out the purpose and how to revert. For the basics of DNS, read [Router DNS settings checks](/sns-affiliate-loop/en/2026/12/12/router-dns-settings-checklist/) too, along with [Access restriction checks](/sns-affiliate-loop/en/2026/12/12/router-access-schedule-checklist/) for time-based limits and [Home network security settings](/sns-affiliate-loop/en/2026/12/12/home-network-security-checklist/) for whole-home safety.

## Checks before you start

| Item | What to check |
| --- | --- |
| Purpose | Who is it for and what does it prevent? Children, scam sites, ads, or focus? |
| What to block | Categories or individual domains? List the sites you want to allow first. |
| How to lift it | How to temporarily disable, where the password is kept, who can lift it. |
| Expect false blocks | Things that hurt if blocked: work, school, email, payments, app updates. |
| Reading logs | What is recorded, retention period, who can read it, how privacy is handled. |
| How to restore | Steps to disable, original values, what to do if you can't get into the admin screen. |

Decide the purpose in one sentence. Not "it seems safer" but: restrict minors, reduce accidental clicks on scam sites, stay focused. If it is vague, you either broaden the scope too much or waver each time you lift it.

For what to block, don't start with the strictest setting; decide whether to specify by category or by individual domain. First write out the learning sites, shopping and video services your family often uses and put them on an allow list.

How to lift it matters as much as setting it. Keep the admin password where the family doesn't know it, and decide who lifts it in a hurry. Decide an expiry for the lift too, so you don't forget to turn it back on.

Assume false blocks will happen. If your company VPN, school portal, online bank, email or update server is blocked, work stops. List first the things that hurt when blocked, and check them right after setting it up.

Logs are what let you check later what was blocked. Items differ by model, but they usually show time, device, domain and whether it was allowed or blocked. Since browsing records remain, talk as a family about who can read them and how long they are kept before enabling them.

Check how to restore before you start. Find in the manual where to turn filtering off, the original settings, and the reset procedure if you can't get into the admin screen.

## Checks after setup

1. Open the sites you normally use on several devices: PC, phone, game console.
2. Try both a site you want to allow and one you want to block.
3. Check that email, payments, VPN and app updates work.
4. See whether entries appear in the log and who can read them.
5. Try a temporary lift once, and check you don't forget to put it back.
6. If there are problems, disable it and confirm all devices can connect.

Change only one thing at a time and note the result, and causes become easier to trace.

## Summary

- Decide the purpose and scope first, and write out the sites you want to allow
- Share with the family how to lift it, false blocks, logs and how to restore
- Check on several devices after setup, and always put a temporary lift back

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the Appropriate Introduction and Implementation of Telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
