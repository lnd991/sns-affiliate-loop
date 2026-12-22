---
layout: post
title: "Checklist before switching your router to bridge (AP) mode"
description: "Before switching a router to bridge (AP) mode: the purpose, how it differs from router mode, IP address handling, carrying over settings, how to reach the admin screen, and how to revert."
category: network
translation_key: router-bridge-mode-checklist
lang: en
permalink: /en/2026/12/12/router-bridge-mode-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1011.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

When you want to add Wi-Fi under an existing router or ONU, using the extra device in bridge (AP) mode extends the signal without doubling the network. But you may lose access to the admin screen the moment you switch, so recording things beforehand matters. For thinking about where to place the unit, see [Mesh Wi-Fi placement checklist](/sns-affiliate-loop/en/2026/12/12/mesh-wifi-placement-checklist/); for organizing addresses, see [Home network IP address planning checks](/sns-affiliate-loop/en/2026/12/12/home-network-ip-planning-checklist/); and for basic admin screen operation, see [Checklist for reviewing initial router settings](/sns-affiliate-loop/en/2026/12/12/router-admin-settings-checklist/).

In router mode, the device handles NAT, DHCP and a firewall and creates another network beneath it. In bridge mode, it leaves those to the upstream device and acts as a bridge between wired and wireless. Choose it when you want all devices in the house on one network or want to avoid a double router. On the other hand, if there is no router upstream, you may not reach the internet at all, so understand your line's topology first.

## Checks before you start

Before switching, check the following items in order and keep what you learn on paper or in a note.

| Item | What to check |
| --- | --- |
| Purpose | Are you extending Wi-Fi, eliminating a double router, or is there a router upstream? |
| Difference from router mode | Leaving NAT, DHCP and the firewall to the upstream device, and that some models lose the WAN port |
| Handling IP addresses | Whether it gets one from upstream after switching, whether the admin address is fixed, and that it doesn't overlap the DHCP range |
| Carrying over settings | Have you noted SSID, password and encryption? Does this model reset on switching? |
| Reaching the admin screen | Have you checked the entry URL before and after, login details, and how to connect by wire? |
| How to revert | The reset button location, factory-reset steps, and whether a settings backup exists |

With IP addresses especially, after switching the device may get one from the upstream router, so the old admin address may no longer work. Note the MAC address too, so you can find your device in the upstream device's client list. Decide before switching whether to use the same SSID and password or different ones. The same makes devices connect automatically, but makes it harder to tell which device you're connected to.

## Checks after setup

After switching, from a wired device open the upstream router's client list and check that the added device has been given an address. For Wi-Fi, check signal strength and speed a little farther away to confirm the addition is worthwhile. If you can't reach the admin screen, some models allow connecting to the default address in the few seconds after power-on, and some have a dedicated management address, so follow the manual's procedure.

If you need to revert, hold the reset button to return to factory settings and reconfigure from router mode. If you backed up the settings before switching you can restore them, but settings saved in bridge mode differ from the original configuration, so don't overwrite with those.

## Summary

- Before switching, check the purpose, the difference from router mode, IP address handling, carrying over settings, reaching the admin screen and how to revert
- Note the admin address, MAC address, SSID and password on paper or in a note
- After switching, check the assigned address and improved signal, and prepare reset and reconfigure steps for reverting

## References

- TP-Link "TP-Link Japan": [Page](https://www.tp-link.com/jp/) (checked: 2026-12-12)
- Buffalo "Buffalo official site": [Page](https://www.buffalo.jp/) (checked: 2026-12-12)
