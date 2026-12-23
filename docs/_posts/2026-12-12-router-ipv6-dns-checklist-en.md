---
layout: post
title: "Checklist before changing IPv6 DNS settings on your router"
description: "Before touching IPv6 DNS settings, this organizes the items to check: the role of DNS, how it is handed out, current values, where to configure it, the impact on name resolution and speed, and how to roll back."
category: network
translation_key: router-ipv6-dns-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-dns-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-997.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

When you enable IPv6, DNS information may be handed out to devices over a different path than IPv4. If you know what is being handed out where before changing values, it is easier to isolate the cause when connectivity breaks. For IPv6 itself, see [the checklist before changing IPv6 settings on your router](/sns-affiliate-loop/en/2026/12/12/router-ipv6-settings-checklist/); for general DNS thinking, [the checklist before changing DNS settings on your router](/sns-affiliate-loop/en/2026/12/12/router-dns-settings-checklist/); and for measuring speed after the change, [the pre-introduction checklist for measuring your home network speed](/sns-affiliate-loop/en/2026/12/12/home-network-speed-test-checklist/).

## Checks before you start

| Item to check | What to confirm |
| --- | --- |
| Role of IPv6 DNS | The job of resolving names is the same as IPv4. The difference between resolving IPv6 destinations and carrying the DNS queries themselves over IPv6 |
| How it is handed out | Whether the router hands it out via RDNSS in RA (router advertisement), via DHCPv6 options, or devices receive it automatically |
| Recording current values | WAN- and LAN-side DNS values in the admin screen, the values devices actually use, screenshots of screens before the change |
| Where to configure | WAN-side automatic acquisition, LAN-side DHCPv6/RA distribution settings, or an override on the device. What changes affect what |
| Impact on speed and name resolution | The possibility of slower responses or sites that won't resolve, fallback to IPv4 when only IPv6 fails, differences between providers |
| Rollback | Original values, provider-recommended values, how to temporarily disable IPv6, reboot order |

The role of IPv6 DNS is basically the same as IPv4 DNS: turning a name like www.example.com into the address of the destination. What differs is that the thing being resolved may be an IPv6 address, and that the query to the DNS server may itself be carried over IPv6. Confusing these two makes it unclear what you changed.

"How it is handed out" is the path by which the router passes DNS server information to devices. With IPv6, it can be sent as RDNSS inside RA or via DHCPv6 options, and which methods are available differs by model. Check which one is enabled in the admin screen.

For current values, record separately what is automatically obtained on the WAN side and what is handed to devices on the LAN side. Devices may have manual settings or a VPN app overriding them, so also check the PC network settings and the smartphone screen, and keep both values and screenshots.

If you touch settings without deciding where to configure them, you can end up with another place taking effect instead of the one you meant, or with different behavior on only some devices. Keep in mind that WAN side is upstream DNS and LAN side is the DNS handed out to clients.

The impact on speed and name resolution depends on the provider and response time. If only IPv6 DNS fails to respond, there can be a wait until devices fall back to IPv4, making things feel slow. If you compare speeds, do it under identical measurement conditions.

Rollback is decided before the work. If you record the original values, provider-recommended values, how to temporarily disable IPv6, and the router reboot order, you can recover quickly even if something goes wrong.

## Checks after configuring

1. Confirm in the admin screen that the DNS values being handed out are the ones you intended.
2. Open the same site on a PC and a smartphone, over wired and Wi-Fi.
3. Check sites whose names won't resolve, and whether internal systems, mail and VPN still work.
4. Run speed measurements several times at different times of day and compare with before the change.
5. Isolate whether only IPv6 fails or IPv4 fails too.
6. If there is a problem, restore the original values and confirm connectivity.

Changing one item at a time instead of several at once makes the cause easier to isolate.

## Summary

- For IPv6 DNS, think separately about what is resolved and the path of the query, and check how it is handed out (RA's RDNSS or DHCPv6)
- Record current values separately for WAN side, LAN side and device overrides, and decide where to configure before changing anything
- Record the values before the change and the rollback procedure, and after configuring check name resolution and speed per device and connection method

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for promoting appropriate telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
