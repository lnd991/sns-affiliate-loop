---
layout: post
title: "Checks before changing your router's IPv6 firewall settings"
description: "With IPv6, each device gets a global address, and the router's firewall becomes the effective entrance. This organizes the steps for recording the current state, deciding what to allow, how to verify, and how to roll back before making changes."
category: network
translation_key: router-ipv6-firewall-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-firewall-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-983.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When you enable IPv6, the router translates and relays addresses less than with IPv4, and devices such as PCs and smartphones may each hold a global address. Because an address reachable from outside is assigned directly to the device, the firewall's job of deciding "what to let through" becomes bigger. IPv6 settings themselves are organized in [the checklist before changing IPv6 settings on your router](/sns-affiliate-loop/en/2026/12/12/router-ipv6-settings-checklist/), general rules in [the checklist before changing router firewall rules](/sns-affiliate-loop/en/2026/12/12/router-firewall-rules-checklist/), and whole-home safety in [the checklist to confirm before introducing home network security settings](/sns-affiliate-loop/en/2026/12/12/home-network-security-checklist/).

With IPv6, most routers take the policy of "block new inbound communication from outside by default, and allow only responses to communication you initiated." Unlike IPv4 port forwarding, there is no NAT address translation, so the range you allow reaches the device as is. Also, blocking ICMPv6 entirely, which is used for neighbor discovery and path MTU adjustment, can make communication itself unstable. Whether devices use temporary addresses (privacy extensions) also affects how logs look.

## Checks before you start

Before touching anything, check the following items in order. Screen names and order differ by model, so read them against the wording in your manual.

| Item to check | What to confirm |
| --- | --- |
| Recording current settings | Can you save or export the default blocking policy, existing allow rules, and UPnP state screen by screen? |
| How addresses are assigned | Does the router hand out addresses to devices via RA or DHCPv6, or use fixed addresses? |
| Default blocking | Is new inbound communication blocked in the initial state, not fully allowed? |
| Necessary allowances | Have you identified the services and devices you use, and can you narrow down ports and target addresses? What ICMPv6 do you allow? |
| Scope and duration of openings | Is it open to all devices or just one, how long is it needed, and can it be closed when unused? |
| Rollback | Do you have a settings backup, the reset procedure, and the order for restoring the previous values? |

## Checks after the change

After changing, first re-read in the router's admin screen that an IPv6 address is obtained and that the allow rule is narrowed to the intended single device and port. Next, test from an internal device that the allowed service really works, and check reachability from outside via another path such as a smartphone's mobile connection. Checking that ICMPv6 passes with a web page display or ping6 also makes it easier to isolate whether the cause is a missing allowance or the path.

If you see unexpected connections, check the source and destination ports in the router log and, if needed, remove all allowances once and return to default blocking. After restoring the settings, reboot and compare IPv6 address acquisition, existing device communication and UPnP state with what you recorded at the start. If it doesn't go back, restore the backup or reset, and change the admin password again.

A related article you can check as well: [checks before reviewing the router's IPv6 firewall logs](/sns-affiliate-loop/en/2026/12/12/router-ipv6-firewall-log-checklist/), and [checks before using ZeroTier over IPv6 (purpose, network ID, IPv6 handling, firewall, speed, rollback)](/sns-affiliate-loop/en/2026/12/12/router-ipv6-zerotier-checklist/).

## Summary

- With IPv6, devices may get global addresses, so don't leave it to NAT; confirm the firewall's default blocking
- Narrow allowances by purpose, device and port, and don't block ICMPv6 entirely. Record the settings before changing and decide how to roll back
- After the change, test reachability from inside and outside, cross-check the logs, close unneeded allowances, and compare with the original state

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for promoting appropriate telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
