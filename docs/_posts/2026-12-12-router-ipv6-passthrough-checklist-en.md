---
layout: post
title: "Checklist before using IPv6 passthrough"
description: "Items to check before configuring IPv6 passthrough: how it works and how it differs from bridging, affected devices, security, and how to revert."
category: network
translation_key: router-ipv6-passthrough-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-passthrough-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-993.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

IPv6 passthrough is a setting where the router does not terminate IPv6 itself but passes IPv6 traffic from the ONU or upstream device through to LAN hosts as-is. When enabled, PCs and smartphones may receive the provider's global IPv6 address directly, and the router's firewall may not apply. Decide the purpose and how to revert before changing it. [The router IPv6 settings checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-settings-checklist/) covers IPv6 settings overall, [the IPv6 firewall checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-firewall-checklist/) covers firewall settings, and [the home network security checklist](/sns-affiliate-loop/en/2026/12/12/home-network-security-checklist/) covers overall safety settings.

## Check items before starting

| Check item | What to confirm |
| --- | --- |
| Purpose | What it is for: speed, gaming, NAS, access from outside? If nothing is wrong, you can keep the current settings |
| Contract and upstream devices | The provider's IPv6 (IPoE) support, whether there is an IPv6 option, and where it is terminated (ONU, Hikari Denwa, HGW) |
| Name of the setting method | The admin screen labels ("IPv6 passthrough," "IPv6 bridge," "IPv6 router function") and handling of RA / DHCPv6-PD |
| Affected devices | Router, ONU/HGW, PCs, smartphones, game consoles, NAS, printers, repeaters and mesh Wi-Fi |
| Security | Whether the IPv6 firewall applies during passthrough, host-side protection, UPnP, and ports opened to the outside |
| How to revert | Pre-change screens, config files, PPPoE ID and password, restore steps, admin password |

With passthrough, the router does not assign IPv6 addresses itself; it relays router advertisements (RA) and similar messages from upstream to hosts. As a result, hosts hold global addresses using the provider's prefix. IPv4 continues to be translated and relayed by the router as before, so IPv4 and IPv6 take different paths.

It is used when the provider's recommended setting is passthrough, when the HGW terminates IPv6 and your own router sits below it, or when you want specific hosts to hold IPv6 addresses directly. If it is likely to become a double router, first decide which device handles IPv6.

Bridging forwards traffic as-is at a lower layer, whereas passthrough commonly passes only IPv6 while the router handles IPv4. Manufacturers use the words differently, though, and some models use "IPv6 bridge" to mean roughly the same as passthrough. Do not judge by the screen label alone; read the manual's description.

It affects more than the router: the ONU and Hikari Denwa equipment, Wi-Fi repeaters, mesh Wi-Fi, and every connected host. Older hosts and printers that do not support IPv6 simply keep working over IPv4.

With passthrough, hosts may sit directly on the Internet side, so you may not be able to rely on the router's firewall. Enable the host-side firewall, stop unused UPnP and external exposure, and keep firmware up to date. Blocking ICMPv6 wholesale can make communication unstable, so allow only the needed range.

Take screenshots before working, export the settings, and note the PPPoE ID and password somewhere else. Read the reset procedure in case you cannot revert, and after resetting, set the admin and Wi-Fi passwords again.

## Checking after configuration

1. Check in the admin screen that an IPv6 address and prefix were obtained.
2. Check that hosts received global IPv6 addresses.
3. Use an IPv6 test page to confirm that traffic actually runs over IPv6.
4. Try wired and Wi-Fi, on both a PC and a smartphone.
5. Review the firewall state to ensure no unneeded ports are visible from outside.
6. On problems, restore the original settings and confirm IPv4 communication works.

If it does not connect, check in the order: router restart, firmware, provider's recommended settings. Changing one thing at a time makes the cause easier to isolate.

Related articles you can also check: [the checklist before using 6to4](/sns-affiliate-loop/en/2026/12/12/router-ipv6-6to4-checklist/), [the checklist before using Teredo](/sns-affiliate-loop/en/2026/12/12/router-ipv6-teredo-checklist/), and [the checklist before using IPv6 anycast at home](/sns-affiliate-loop/en/2026/12/12/router-ipv6-anycast-checklist/).

## Summary

- Decide the purpose and the contract's method, and confirm the terms passthrough and bridge in the manual
- During passthrough, hosts may be directly exposed, so review host-side protection and unneeded exposure
- Record pre-change screens, settings and login details, and revert and verify connectivity on problems

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the proper introduction and implementation of telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
