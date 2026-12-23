---
layout: post
title: "Checks before planning IP addresses for your home network"
description: "Before fixing IP addresses on your home network, this guide covers six checks: which devices to fix, the DHCP range, avoiding duplicates, how to keep records, the impact of changes, and how to roll back."
category: network
translation_key: home-network-ip-planning-checklist
lang: en
permalink: /en/2026/12/12/home-network-ip-planning-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-793.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When PCs, NAS drives, printers, and smart home appliances increase while you work from home, IP addresses change on every restart and your shared folders or printer may disappear. Fixing addresses makes things stable, but if you start without deciding ranges and records, it later causes duplicates and "can't connect" problems. Before you begin, list your devices with [checks before drawing your home network diagram](/sns-affiliate-loop/en/2026/12/12/home-network-diagram-checklist/); for getting into the settings screen, read [the router admin settings checklist](/sns-affiliate-loop/en/2026/12/12/router-admin-settings-checklist/); and if you plan to fix your NAS, also read [the NAS selection checklist](/sns-affiliate-loop/en/2026/12/12/nas-selection-checklist/), and you will have a clearer picture of what to decide. This article contains affiliate advertising (product links).

There are two main ways to fix addresses: setting the IP address directly on the device, and using DHCP reservation on the router to assign the same address to a MAC address. The latter keeps settings on the router and is easier to fix when you replace a device, so first consider whether reservation is enough.

## Checks before you start

| What to check | What to confirm |
| --- | --- |
| Devices to fix | Have you listed every device that causes trouble when its address changes, such as NAS, printer, work PC, and security camera? Have you set priorities? |
| DHCP range | Have you checked the start and end addresses the router uses for automatic assignment in the admin screen, and reserved a band outside that range for fixed addresses? |
| Avoiding duplicates | Have you checked that the address you want is not already in use, using the connected-devices list, `ping`, or `arp -a`? |
| How to keep records | Have you collected device name, MAC address, fixed or auto, IP address, and configuration date in one sheet and backed it up? |
| Impact of changes | Have you listed things that cause trouble if they stop connecting: family devices, TV, smart home appliances, work VPN, and so on? |
| How to roll back | Do you have screenshots of the screens before the change, the admin password, the reset procedure, and a way to contact your family? |

## Checks after configuring

Addresses should not overlap with the router's own address. The range you use at home, such as `192.168.x.x`, depends on the number of devices and whether repeaters span rooms. Defaults differ by model, so don't decide from assumptions; look at the values in the admin screen.

For the DHCP range, if automatic assignment is, say, `100`–`200`, keep fixed addresses separate, like `2`–`99`. If the two ranges sit right next to each other, they are more likely to collide when you widen the range. Also, just because an address did not respond to `ping` once doesn't mean it is free. Devices that are powered off don't respond, so check both your records and the device list.

In your records, keep the MAC address, not just the device name. Device names can be changed, but MAC addresses basically don't change, and you need them when setting up DHCP reservations. A spreadsheet or a single sheet of notes is enough, but keep it in the same place as the diagram and keep a copy in the cloud or elsewhere.

Make changes one at a time, at a time when your family isn't working or watching something. Changing the router's LAN-side address is especially risky because fixed devices and printer settings that depend on it all break at once. If the settings screen has an export function, save it; if not, take screenshots of each screen before the change. Using the reset button may mean redoing the provider connection settings, so first check that you have the information needed to connect.

After the change, open `ipconfig` (Windows) or the network settings screen (macOS) on your PC and check that you have the intended address. Then test in order: internet, printer, NAS shared folder, and work VPN, and finally update your records.

## Summary

- Decide the devices to fix and the DHCP range first, and keep the fixed band away from automatic assignment
- Check existing usage before using an address, and keep device name, MAC address, and configuration date in one record
- Change one place at a time, prepare the scope of impact and a rollback plan, and update the records when you are done

## References

- Consumer Affairs Agency "Fair Labeling Act and related rules": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for promoting appropriate telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
