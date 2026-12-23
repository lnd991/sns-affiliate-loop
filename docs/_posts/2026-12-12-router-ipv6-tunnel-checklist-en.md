---
layout: post
title: "Checklist before using IPv6 tunnel connections"
description: "Before connecting IPv6 via 6to4, Teredo or a tunnel broker: the mechanism, speed and stability, security, where settings live, and how to revert."
category: network
translation_key: router-ipv6-tunnel-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-tunnel-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1067.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

An IPv6 tunnel is a mechanism for carrying IPv6 traffic over an IPv4 line even when IPv6 is not provided directly. Since IPoE IPv6 is now available on many lines in Japan, first check whether native IPv6 is available and consider a tunnel only if needed. See also [the IPv6 settings checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-settings-checklist/), [the home network security checklist](/sns-affiliate-loop/en/2026/12/12/home-network-security-checklist/), and [the IPv6 firewall checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-firewall-checklist/).

There are three representative methods. 6to4 embeds the IPv4 address in an IPv6 address (2002::/16) and goes through a relay. Teredo wraps IPv6 in UDP so it works from behind NAT, and Windows includes a feature for it. A tunnel broker sets up a fixed tunnel (6in4 etc.) to the operator's server and receives an IPv6 address range.

Because all of them ride on IPv4, speed and stability are normally worse than native IPv6. Latency grows with the location of the relay server, and the MTU shrinks by the IPv4 header, which can cause problems in video meetings or large file transfers.

## Check items before starting

| Check item | What to confirm |
| --- | --- |
| Purpose | Is there an IPv6-only service, or is it for learning or verification? Without a purpose, prefer keeping the status quo |
| Native IPv6 availability | Whether the provider supports IPoE or an IPv6 option. If so, a tunnel is usually unnecessary |
| IPv4 address state | Public IPv4 address, behind CGNAT, or fixed. 6in4 needs a public address |
| Speed and stability | Relay location, latency, MTU, impact of disconnection. Usable for everyday meetings or transfers? |
| Security | Whether the endpoint is the router or a PC, whether the OS firewall is enabled, whether devices are visible from outside |
| Where settings live and how to revert | Admin screen or PC settings, whether pre-change values and account information were noted, and the disable procedure |

Teredo and 6to4 depend on relays, so quality varies easily by peer and time of day. Tunnel brokers are relatively stable, but also check service status, terms of use, and reconfiguration when your IPv4 address changes.

For security, note that tunneling can route IPv6 traffic along paths the router does not expect. Review whether the firewall is enabled on the terminating device and whether unneeded ports are open.

Where settings live depends on the method. 6to4 and 6in4 are usually in the router admin screen; Teredo is often a PC-side setting or OS feature. With a broker, create the tunnel on the provider's site and enter the server name, assigned IPv6 address and MTU into the router or PC. Take screenshots and note input values before working.

## Checking after use

1. Check with an IPv6 test page that communication works.
2. See whether MTU-related problems appear with large file transfers or video meetings.
3. Measure speed at different times of day and compare with no tunnel.
4. Check the firewall that no unneeded connections are possible from outside.
5. On problems, disable the tunnel and return to IPv4-only communication.

After disabling, restart the router and confirm IPv4 web browsing and email work. If you no longer need the broker contract, delete or cancel the tunnel too.

## Summary

- First check native IPv6 availability, and use a tunnel only when there is a purpose
- Check IPv4 address state, relay location, MTU and security before starting
- Record pre-change values and revert steps; if quality is poor, disable and return to IPv4

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the proper introduction and implementation of telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
