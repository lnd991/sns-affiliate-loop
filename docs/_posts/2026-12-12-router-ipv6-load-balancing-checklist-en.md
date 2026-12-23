---
layout: post
title: "Checklist before configuring IPv6 load balancing across multiple lines"
description: "Before load-balancing multiple lines over IPv6, this covers the steps for confirming your purpose, differences between methods, prefix handling, session consistency, where to configure, and rollback."
category: network
translation_key: router-ipv6-load-balancing-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-load-balancing-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1092.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

You use two or more lines for working from home and want to keep working when one drops, or handle a meeting and a file transfer at the same time. That is when you consider load balancing across multiple lines. IPv4 has comparatively more information, but with IPv6 the way addresses are handed out differs per line, so configuring with the same assumptions may not behave as expected. Start with the overview in [the checklist before changing IPv6 settings on your router](/sns-affiliate-loop/en/2026/12/12/router-ipv6-settings-checklist/), check address distribution in [the checklist before configuring IPv6 prefix delegation (PD)](/sns-affiliate-loop/en/2026/12/12/router-ipv6-prefix-delegation-checklist/), and check how to measure the effect with [the pre-introduction checklist for measuring your home network speed](/sns-affiliate-loop/en/2026/12/12/home-network-speed-test-checklist/), so you can judge more easily after the change.

## Checks before you start

| Item to check | What to confirm |
| --- | --- |
| Purpose | Narrow to one: redundancy (continuing when one line drops), combined bandwidth, or routing specific apps. Understand that load balancing is not a feature that raises line speed itself |
| Differences between methods | The router's feature names such as "dual WAN" or "multi WAN", whether distribution is weighted, priority or failover, and whether IPv4 and IPv6 behave the same |
| Prefix handling | Whether each line receives a separate prefix, which one is handed out on the LAN, and what stops when devices' addresses switch |
| Session consistency | Which communication breaks when the line changes mid-session (calls, VPN, file transfer), and whether there is a mechanism to keep the same connection on the same line |
| Where to configure | Where IPv6 per WAN, load balancing policy, and the LAN-side RA/DHCPv6 source are. Have login details and the manual ready |
| Rollback | Have you recorded the screens and values before the change, a settings backup, the original PPPoE and IPv6 state per line, and a restore procedure? |

Decide the purpose first. Whether you want to keep working when one line drops, or to run several communications at once and use bandwidth effectively, changes the method you should choose. If you enable it with a vague purpose, you can't judge whether anything changed.

Differences between methods are hard to tell from item names in the admin screen alone. Weighted distributes traffic per line, priority prefers a specified line, and failover normally uses one line and switches to the other on failure. Some models behave differently for IPv6 than IPv4, so check the manual for IPv6 support notes.

Prefixes are generally delegated per line as separate blocks from the provider. With two lines holding separate prefixes, you must decide which one to hand to devices and whether existing addresses remain usable when it switches. Devices that are vulnerable to address changes, such as ones with fixed addresses, port forwarding, NAS or VPN, are more affected by switching, so list them first.

Session consistency matters too. If load balancing switches lines per communication, connection-oriented traffic such as web meetings or VPN may drop midway. Check whether there is a setting to keep the same connection on the same line, and estimate the impact for each app you use for work.

## Checks after configuring

1. Confirm in the admin screen that each line obtains an IPv6 address or prefix.
2. Unplug one cable and try whether communication continues on the other.
3. Actually use the traffic that must not drop: web meetings, VPN, file transfer and so on.
4. Check on wired and Wi-Fi, on a PC and a smartphone.
5. Run speed measurements several times under the same conditions and compare with the numbers before the change.
6. If there is a problem, restore the original settings and confirm that both lines can communicate.

If switching doesn't work, don't change multiple items at once; isolate one at a time in the order of line enablement, prefix distribution, and load balancing policy. If you can't recover with a line unplugged, check the router reboot and reset procedures too.

## Summary

- Narrow the purpose of load balancing to one, and check the method (weighted, priority, failover) and IPv6 behavior in the manual
- List first the per-line prefixes, the devices that stop when addresses change, and the sessions that must not drop
- Record the values before the change, change one at a time, and if there is a problem roll back and check both lines

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for promoting appropriate telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
