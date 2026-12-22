---
layout: post
title: "Checklist before configuring a static route on your router"
description: "Before adding a static route, this guide organizes what to check: destination network, gateway, metric, overlap with existing routes, saving the settings, and how to revert."
category: network
translation_key: router-static-route-checklist
lang: en
permalink: /en/2026/12/12/router-static-route-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-925.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

A static route is a setting that directs traffic for a fixed destination to a specified device. It is used when connecting a second router, a NAS, a VPN, or guest devices to your home network, but if the destination overlaps existing routes it becomes a cause of "won't connect" or "slow". Before working, organize address assignment with [What to check for home network IP address design](/sns-affiliate-loop/en/2026/12/12/home-network-ip-planning-checklist/), and read the admin entrance [Router admin screen initial settings checklist](/sns-affiliate-loop/en/2026/12/12/router-admin-settings-checklist/) together with [What to check for router DHCP reservations](/sns-affiliate-loop/en/2026/12/12/router-dhcp-reservation-checklist/) to reduce mismatched values.

A static route mainly specifies "destination network", "subnet mask", "gateway (next hop)", "interface", and "metric". Item names and input fields differ by model, so adapt them to the wording in your manual.

## What to check before setup

| Item | What to check |
| --- | --- |
| Destination network | Write out the destination IP address and subnet mask, and confirm you specify the network address rather than a device address |
| Gateway | Is the target IP address on the same segment as this router, and does it respond to ping? |
| Interface | Have you mistaken the outgoing side (LAN, WAN, VPN, etc.)? |
| Metric | Compared with an existing route to the same destination, which should take priority? On many models a smaller value wins |
| Overlap with existing routes | Is it the same destination as the default route or an automatically added route? If they overlap, have you decided which to keep? |
| Saving the settings | Have you noted the routing table before the change and how to revert? |

The destination network is specified as a unit that summarizes the range you want to reach. It is often the whole subnet the device belongs to rather than a single device, written as a combination of network address and subnet mask like `192.168.10.0/24`. If you enter individual host addresses, the range can drift and traffic will not arrive.

The gateway is the address of the device that relays to that destination. It must sit on the same segment reachable directly from this router, so before configuring, check with ping that it responds, and also check that the address resolves correctly. If the target device is on another segment, you need a route beyond it as well, and one static route will not get you there.

The metric is the priority when multiple routes lead to the same destination. On many models a smaller value wins; when an automatic route competes with a manual one, check in the routing table which is selected. If the intended route is not selected, you get a state where traffic works but is slow.

## Checking after setup

1. Open the routing table in the admin screen and check that the added destination, gateway, and metric are entered as you set them.
2. Ping the device on the destination side and check for replies.
3. Use `tracert` (Windows) or `traceroute` (macOS/Linux) to check that the path goes through the intended gateway.
4. Try the traffic you actually use, such as a browser or file sharing.
5. If there is a problem, delete or disable the added route, and compare with the table from before the change.

Some models let you reboot once to verify before saving. If you cannot get back, log in to the admin screen over a wired connection and restore from backup, or reset the unit. A reset erases other settings too, so use it as a last resort.

## Summary

- Write out the destination network, gateway, interface, and metric, and check that they do not overlap existing routes
- Note the routing table before the change and how to revert, and verify the path with ping and tracert
- When it does not connect, revert one item at a time, and treat a reset as the last resort

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the proper introduction and implementation of telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
