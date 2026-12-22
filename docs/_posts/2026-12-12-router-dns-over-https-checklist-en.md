---
layout: post
title: "Checklist before setting up DNS over HTTPS (DoH)"
description: "Before enabling DNS over HTTPS on a router or device: how it works, support, where to configure it, impact on speed and compatibility, privacy, and how to revert."
category: network
translation_key: router-dns-over-https-checklist
lang: en
permalink: /en/2026/12/12/router-dns-over-https-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-945.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

DNS over HTTPS (DoH) wraps the DNS queries that turn website names into addresses inside HTTPS traffic. With ordinary DNS the queries flow in plain text, and people on the same connection or along the route may be able to see the content. DoH encrypts the content, but not everything becomes anonymous: the DNS provider that receives the query still sees the names. Before enabling it, decide what changes, where to configure it and how to revert. For the basics before a change, see [Checklist before changing router DNS settings](/sns-affiliate-loop/en/2026/12/12/router-dns-settings-checklist/); for reviewing the admin screen, see [Checklist for reviewing initial router settings](/sns-affiliate-loop/en/2026/12/12/router-admin-settings-checklist/); and for everyday security settings, see [Home network security checks](/sns-affiliate-loop/en/2026/12/12/home-network-security-checklist/).

## Checks before you start

| Item | What to check |
| --- | --- |
| How DoH works | What is encrypted is the path of the query, while the provider still receives the content. What it protects and what it doesn't |
| Is your equipment supported | Does the router admin screen have items like "DNS over HTTPS", "DoH" or "encrypted DNS"? What about OS and browser support? |
| Where to configure | Router, OS or browser? When several are enabled, which takes priority? |
| Impact on speed and compatibility | Changes in response time, public Wi-Fi login pages, VPN, local names for printers and NAS, filtering |
| Privacy | The provider's log retention policy, relationship with family filtering, rules for work devices |
| How to revert | Values before the change, steps to revert each layer individually, clearing the DNS cache, the order of restarts |

You can configure it in three places: the router, the OS and the browser. A browser's "secure DNS" setting may take priority over the router, so you can think it is enabled while another path is actually used. If several places are configured, check which is actually in effect on the provider's confirmation page, and narrowing it to one layer makes troubleshooting easier.

For support, check the item names in the admin or settings screens. Old equipment often has no such item at all, and in that case you can use the device-side setting or do nothing. With the model number and firmware version in hand, look for the manual or the manufacturer's guidance.

Speed may gain a slight delay from encryption, but the distance to the provider and its response performance often matter more. Don't judge by feel; measure several times before and after at different times of day. For compatibility, check for symptoms such as public Wi-Fi login pages not appearing, internal VPN or printer/NAS names not resolving, or provider filtering not working. Prepare exception settings or a way to temporarily disable it if needed.

For privacy, while it becomes harder for the carrier to see, the DoH provider can see the queries. Read the provider's log retention policy and judge whether it fits your purpose. On work devices, also check whether company rules restrict encrypted DNS.

For reverting, note the current values for the router, OS and browser before working, and take screenshots. If problems appear, revert one layer at a time, clear the OS's DNS cache, then restart the device and then the router.

## Checks after setup

1. On the provider's confirmation page, see whether the intended DoH is actually in use.
2. Open web pages on a PC and a smartphone, over wire and Wi-Fi.
3. Check that connections using local names or VPN, such as printers, NAS and internal systems, work.
4. Imagine situations needing a public Wi-Fi login page, and try whether it appears.
5. Measure speed several times under the same conditions as before the change.
6. If there are problems, revert each layer in turn and confirm every device can communicate.

## Summary

- DoH encrypts queries, but the provider still receives the content. Decide first what you want to protect
- Narrow down where to configure it (router, OS or browser), and check support and priority
- Estimate the impact on speed, compatibility and privacy, and decide how to revert before enabling

## References

- IETF "RFC 8484: DNS Queries over HTTPS (DoH)": [Page](https://datatracker.ietf.org/doc/html/rfc8484) (checked: 2026-12-12)
- JPCERT/CC "JPCERT Coordination Center": [Page](https://www.jpcert.or.jp/) (checked: 2026-12-12)
