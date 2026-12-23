---
layout: post
title: "Checklist before setting up router time limits and access restrictions"
description: "A checklist for organizing the purpose, the devices to restrict, the time slots, how MAC addresses are handled, and how to set and lift restrictions before limiting family members' online time."
category: network
translation_key: router-access-schedule-checklist
lang: en
permalink: /en/2026/12/12/router-access-schedule-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-781.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When limiting children's screen time at home or restricting only certain devices at night, opening the settings screen right away tends to leave it vague which devices to block and from when to when. Deciding the purpose and targets first makes checking and lifting the settings much easier later. For basic admin screen operation, see the [router admin settings checklist](/sns-affiliate-loop/en/2026/12/12/router-admin-settings-checklist/); for safety settings for the whole home, see [Home network security checks](/sns-affiliate-loop/en/2026/12/12/home-network-security-checklist/); and for separating a guest network, see the [guest Wi-Fi setup checklist](/sns-affiliate-loop/en/2026/12/12/wifi-guest-network-checklist/).

Names differ by model, such as "kids time", "parental controls" or "access restrictions", so read the items below as they appear in your manual and screens.

## Checks before you start

| Item | What to check |
| --- | --- |
| Purpose | Who is it for and why? For study or sleep, or to prevent overuse? Has the family agreed? |
| Target devices | Can you identify the devices to restrict by user name or model? Are there several with the same name, and did you note the MAC address? |
| Time slots | Have you set start and end times, weekday vs holiday differences, and settings that cross midnight (e.g. 22:00 to 6:00 the next day)? |
| Handling MAC addresses | Do you need to fix the MAC address on the device, and do you understand the effect of turning off randomization? |
| How to configure | Do you know where the restriction items are in the admin UI, and have you checked the location in the manual? |
| How to lift restrictions | Have you decided the steps to lift them, where to keep the admin password, and how to restore after resetting the settings? |

State the purpose in words first. When the restriction itself becomes the goal, you tend to block even needed research or communication. Decide the reason for blocking together with what you want to allow, such as "reduce entertainment before bed" or "block a certain device only at night", and tell the family.

Choose target devices from the connected-device list in the router admin screen. With several devices from the same maker, names alone can't tell them apart, so note the model and user name as well. Also check that devices you don't want to block, such as a work PC or smart speaker, aren't mixed in.

For time slots, set both start and end. Some models allow separate weekday and holiday settings, and for settings that cross midnight, remember that the end is the next day, as in "22:00 to 6:00". If the router's internal clock is off, it won't work on time, so check the time setting as well.

A MAC address is an identifier per device, but many smartphones have per-network randomization enabled by default, so restrictions may not work as-is. Temporarily turn randomization off only on the devices you restrict, and match against the actual address shown in the router's list. Since MAC addresses can be spoofed, it is realistic to treat MAC-based restrictions as an aid rather than the main mechanism for time limits.

For configuration, look in the manual's index for items like "access restrictions", "usage time" or "parental controls", and check whether you are wired or on Wi-Fi and whether the connection will drop during the work. How to lift the restrictions matters as much as setting them. Many models require a reset if you forget the admin password, so decide where to keep it and record the settings in a photo or note.

## Checks after setup

1. On a restricted device, try whether it actually loses connection after the start time.
2. Check the next morning whether it comes back automatically at the end time.
3. See whether unrestricted devices (such as a work PC) are unaffected.
4. Check that the time shown in the admin UI matches the actual time.
5. Note the settings and how to lift them, and share with the family.

When something behaves unexpectedly, change settings one at a time to isolate which item is having the effect.

## Summary

- Decide the purpose and target devices first, and share with the family what you want to block and what you want to allow
- Check the time slots and how MAC addresses are handled, and watch out for device-side randomization
- Decide how to lift restrictions and where to keep the admin password before configuring

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the Appropriate Introduction and Implementation of Telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
