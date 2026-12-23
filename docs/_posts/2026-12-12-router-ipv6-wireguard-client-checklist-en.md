---
layout: post
title: "Things to check before configuring a WireGuard client"
description: "Review a WireGuard client's keys, Endpoint, AllowedIPs, DNS, connection checks and how to revert."
category: network
translation_key: router-ipv6-wireguard-client-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-wireguard-client-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1167.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When connecting a device on the go or at home to WireGuard, the client configuration is only a few lines. A single wrong line leads directly to "cannot connect" or "cannot resolve names," so get the overall picture from [the WireGuard basics check](/sns-affiliate-loop/en/2026/12/12/router-ipv6-wireguard-checklist/), the outside setup from [the road warrior configuration check](/sns-affiliate-loop/en/2026/12/12/router-ipv6-wireguard-roadwarrior-checklist/), and the entry allowances from [the IPv6 firewall checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-firewall-checklist/).

## Check items before starting

Check the following before configuring. Item names differ by app and OS, so map them to what your manual shows.

| Check item | What to confirm |
| --- | --- |
| Client keys | Create a key per device and register only the public key. Keep the private key to the device and a password manager |
| Endpoint | Write it as IPv6 address and port, like `[2001:db8::1]:51820`, matching the listening side |
| AllowedIPs | Write only the destinations you want to pass. Full tunnel is `0.0.0.0/0, ::/0`; IPv6 only is `::/0` |
| DNS | Decide the DNS inside the tunnel and watch the name resolution path |
| Connection checks | Confirm the handshake, send/receive counters, and reachability into the tunnel |
| How to revert | Save the pre-change configuration and decide the revert steps |

## Checking after connecting

Once connected, see whether the handshake succeeded and the send/receive counters increase. If they are stuck, suspect the Endpoint address and port, UDP allowance, and where the key is registered.

AllowedIPs decides which traffic goes through the tunnel. Even with a full-tunnel setting, specifying a separate DNS can let name resolution alone go outside. When only some sites open, review AllowedIPs and DNS.

IPv6 addresses change on restart. When specifying the Endpoint by name, also check that the resolution result is current. To revert, load the saved original configuration, disable the tunnel, and confirm communication works over the normal connection.

## Summary

- Create a key per device, register only the public key, and keep private keys in limited places
- Write the Endpoint as `[IPv6 address]:port`, and decide AllowedIPs and DNS
- Check the handshake and traffic, and prepare the pre-change configuration and revert steps

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the proper introduction and implementation of telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
