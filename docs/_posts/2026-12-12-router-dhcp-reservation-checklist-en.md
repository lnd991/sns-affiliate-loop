---
layout: post
title: "Checks before setting up a DHCP reservation"
description: "Before fixing IP addresses with DHCP reservations: how to find target devices and MAC addresses, splitting the reservation and automatic-assignment ranges, handling printers and NAS, avoiding duplicates, and preparing to undo."
category: network
translation_key: router-dhcp-reservation-checklist
lang: en
permalink: /en/2026/12/12/router-dhcp-reservation-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-915.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%25E3%2583%25AB%25E3%2583%25BC%25E3%2582%25BF%25E3%2583%25BC%2F&link_type=text&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

When using a NAS, printer or work PC while working from home, the IP address can change on every restart and shared folders or print destinations go missing. A DHCP reservation assigns the same address to a device's MAC address every time, and its advantage is that you can fix the address without touching the device. Before starting, organize things by checking [Home network IP address planning](/sns-affiliate-loop/en/2026/12/12/home-network-ip-planning-checklist/) for the big picture, [Checklist for reviewing initial router settings](/sns-affiliate-loop/en/2026/12/12/router-admin-settings-checklist/) for where to begin, and the [NAS selection checks](/sns-affiliate-loop/en/2026/12/12/nas-selection-checklist/) for choosing a model.

There are two ways to fix an address: writing the IP address directly on the device, or using a DHCP reservation. With reservations the settings gather on the router and are easy to fix even if the device changes, so first consider whether a reservation is enough. However, a reservation alone doesn't change the address immediately, so reconnect or restart to make the device pick it up.

## Checks before you start

| Item | What to check |
| --- | --- |
| Devices to fix | Have you listed devices where a changed address would hurt (NAS, printer, work PC, security camera) and set priorities? |
| MAC address | Did you note it from the router's client list or `ipconfig /all` (Windows), `ifconfig` (macOS)? Have you checked that wired and Wi-Fi are separate addresses, and MAC randomization on phones and PCs? |
| Reservation and assignment ranges | Have you looked at the DHCP automatic range in the admin UI and secured a reservation band outside it? Does it not overlap the router's own address? |
| Printers and NAS | Have you checked the current address on the printer panel or settings page and the NAS admin screen? For devices that also have a fixed setting, have you decided which side fixes it? |
| Checking duplicates | Have you checked the address you want isn't in use, via the client list, `ping` or `arp -a`? Have you checked records for powered-off devices too? |
| How to revert | Have you prepared screenshots before changes, the admin password, reset method, a way to contact family, and provider connection details? |

## Checks after setup

The MAC address is not just needed for the reservation but is also a record that prevents mix-ups. Wired and Wi-Fi are often treated as separate interfaces, so watch out for registering the wired one when you meant Wi-Fi. Phones and laptops may change MAC address per connection, so turn that feature off on devices you reserve.

Don't put the reservation range right next to automatic assignment. For example, if the pool is `100`–`200`, keep reservations at `2`–`99`, leaving margin at the boundary. That makes collisions less likely if you widen the pool later. Network edge numbers (like `0` and `255`) are normally unusable, so avoid them.

Printers are used from family devices too, so a changed address forces you to reconfigure. Check the current address and whether it can be fixed on its panel or settings page. NAS is a priority because shared folder paths and backup destinations depend on its address. Setting different values on the router and the device makes the cause hard to find, so decide in one place which side manages it.

Always check for duplicates before using an address. No response to `ping` doesn't mean it is free, since powered-off devices don't answer. Compare the client list with your records, and pick another number if unsure.

Make changes one device at a time when the family isn't working or watching. Back up the settings if the model supports export; if not, photograph the screens before changes. After changing, open `ipconfig` or network settings on the PC, confirm you got the intended address, and test in the order internet, printer, NAS shared folder.

When reverting, deleting the reservation alone may not free the address immediately. Devices sometimes keep using the previous address for a while, so keep restarts and the lease expiry in mind. Using the reset button puts some models back to redoing provider connection settings, so first check that you have the connection details at hand.

## Summary

- List the devices to fix and their MAC addresses first, and watch out for wired vs Wi-Fi differences and MAC randomization
- Keep the reservation band outside the automatic range, and decide in one place whether the printer or NAS is fixed on the router or the device
- Change one device at a time, prepare backup and revert steps before configuring, and update records when done

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the Appropriate Introduction and Implementation of Telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
