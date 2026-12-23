---
layout: post
title: "Checklist before configuring DNS64/NAT64"
description: "For DNS64 and NAT64, used to open IPv4-only sites on IPv6-only lines: this organizes the mechanism, supported devices, where to configure, the impact on speed and compatibility, and how to roll back."
category: network
translation_key: router-ipv6-dns64-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-dns64-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1072.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

On an IPv6-only line you cannot reach sites that have only an IPv4 address. That is where DNS64, which fills in name resolution, and NAT64, which translates the traffic, come in. If you understand before configuring what is translated and what isn't, you won't panic when only some apps fail to connect. For IPv6 itself, see [the checklist before changing IPv6 settings on your router](/sns-affiliate-loop/en/2026/12/12/router-ipv6-settings-checklist/); for how DNS is handed out, [the checklist before changing IPv6 DNS settings on your router](/sns-affiliate-loop/en/2026/12/12/router-ipv6-dns-checklist/); and for isolating troubles, [the checklist before isolating home network trouble](/sns-affiliate-loop/en/2026/12/12/home-network-troubleshooting-checklist/).

## Checks before you start

| Item to check | What to confirm |
| --- | --- |
| Understanding the mechanism | The flow where DNS64 synthesizes AAAA from A for names without AAAA, and NAT64 translates that traffic to IPv4. Name translation and traffic translation are separate roles |
| When to connect to IPv4-only sites | Is the segment really IPv6-only? Is this a line where IPv4 also works, and is there a case for enabling it deliberately? |
| Supported devices | Does the router support DNS64 and NAT64? Do devices, printers, IoT devices and VPNs work over IPv6? Are IPv4-only devices mixed in? |
| Where to configure | Whether it lives under IPv6 settings, DNS settings, NAT64/DNS64 items, RA or DHCPv6 distribution settings, or prefix delegation in the admin screen |
| Impact on speed and compatibility | It may be slower because of the translation. Check whether DNSSEC, apps that specify IP addresses directly, incoming connections, games or VPNs have problems |
| Rollback | Values and screens before the change, whether communication stops if NAT64 is turned off on an IPv6-only line, the restore procedure and reboot order |

DNS64 works like this: when a device queries AAAA (IPv6 address) and the name has only A (IPv4 address), it returns an AAAA combining the NAT64 IPv6 prefix with the A record. NAT64 translates traffic to that address into IPv4 and relays it. Name translation and traffic translation are separate roles, and either one alone cannot open IPv4-only sites.

You need IPv4-only site access when the line or LAN is IPv6-only and the destination site has only an A record. If the site has AAAA, DNS64 does not create a new AAAA. Also, if an app specifies an IPv4 address directly instead of a name, it bypasses DNS64 and may not be translated. If IPv4 is also available on the line, you can also choose to leave it disabled for compatibility.

Check supported devices not only on the router but on the device side. Even if devices can receive IPv6, IPv4-only printers and IoT devices may not work on an IPv6-only segment. Decide first whether the router also provides IPv4, and how to handle IPv4-only devices.

Where to configure differs by model: DNS64 and NAT64 may sit together under IPv6 items, or appear as part of DNS settings. If the router runs in passthrough or bridge mode, another device may be doing the translation, so check which device you are enabling it on. Changing only the device-side DNS to a DNS64 server still won't work without a route to NAT64.

The impact on speed and compatibility: it may be slower because of the translation. Apps that specify IP addresses directly, incoming connections, VPNs and games may open the site but lose other functions. In environments that validate DNSSEC strictly, synthesized AAAA can make name resolution fail, so check whether you need it before changing anything.

Rollback is decided before the work. Keep the values and screens before the change, and note the provider-recommended settings too. Disabling NAT64 on an IPv6-only line can stop all communication, so prepare a path to the admin screen and another connection method for switching back.

## Checks after configuring

1. Confirm in the admin screen that DNS64 and NAT64 are in the intended state.
2. Check on a PC and a smartphone that devices receive an IPv6 address and DNS.
3. Open an IPv6-only site and an IPv4-only site respectively.
4. Resolve names with nslookup and compare with before: does AAAA come back, and does AAAA come back even for names that have only A?
5. Try everything you normally use: browser, mail, VPN, web meetings, printer, game console and so on.
6. Run speed measurements several times under the same conditions and compare with before the change.
7. If there is a problem, restore the settings and confirm that both IPv6-only and IPv4-only sites open.

Changing one item at a time instead of several at once makes the cause easier to isolate.

A related article you can check as well: [the checklist before configuring CLAT (464XLAT)](/sns-affiliate-loop/en/2026/12/12/router-ipv6-clat-checklist/).

## Summary

- DNS64 fills in names and NAT64 translates traffic. Both are needed, and they may not work for sites that have AAAA or apps that specify IPv4 addresses directly
- Check compatibility not only on the router but on devices, printers, IoT devices and VPNs, and identify where to configure before changing anything
- Record the values before the change and the rollback procedure, and decide after comparing IPv6-only sites, IPv4-only sites, the apps you normally use, and speed

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for promoting appropriate telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
