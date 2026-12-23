---
layout: post
title: "Checklist before using IPsec over IPv6"
description: "Before using IPsec on an IPv6 line, this checks in order how to decide the purpose, IKEv2 basics, choosing algorithms, key management, firewall allowances, and how to roll back."
category: network
translation_key: router-ipv6-ipsec-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-ipsec-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1103.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

IPsec is a mechanism for encrypting and authenticating between two communicating devices or networks, used for site-to-site connections or connecting from outside to home. With IPv6, each device often has a global address, so there are more cases where you specify the source and destination directly by address. How to narrow the entrance is organized in [checks before changing your router's IPv6 firewall settings](/sns-affiliate-loop/en/2026/12/12/router-ipv6-firewall-checklist/). Key handling is covered in [the checks before using WireGuard over IPv6](/sns-affiliate-loop/en/2026/12/12/router-ipv6-wireguard-checklist/), and whole-home policy in [the checklist to confirm before introducing home network security settings](/sns-affiliate-loop/en/2026/12/12/home-network-security-checklist/).

## Checks before you start

Before writing any configuration, check the following items in order. Screen names and item order differ by device and OS, so read them against your manual.

| Item to check | What to confirm |
| --- | --- |
| Purpose | Decide what you connect (between sites, device to home, only a specific peer) and target only the peers and scope you need |
| IKEv2 basics | Assuming IKEv2 for key exchange, know the authentication method (certificate or pre-shared key), the peer identifier, and the renegotiation interval |
| Choosing algorithms | List the encryption, authentication and key exchange algorithms, avoid old ones (DES, 3DES, MD5, SHA-1 and so on), and confirm the same combination works on both ends |
| Key management | Use a sufficiently long random pre-shared key, and decide where private keys and certificates are stored, who they are given to, and how to regenerate them |
| Firewall allowances | Allow UDP 500 and 4500 for IKE and ESP (protocol number 50) in both directions, consider AH (51) if needed, and don't block ICMPv6 entirely |
| Rollback | Save the settings before the change, and decide on local access and a procedure in case you can't roll back remotely |

## Checks after configuring

Once connected, first confirm in the logs that the IKEv2 negotiation succeeded. Then re-read in order whether encrypted communication passes, whether the peer identifier and address are the intended ones, and whether allow rules are narrowed to the specific peer and ports. IPv6 addresses can change at the line's convenience, so even when you think they are fixed, review them periodically.

Measure speed on the same device and line, with and without IPsec, at the same time of day. Encryption processing depends on the device or router performance, so don't rely on generic numbers; record the results in your own environment. When it doesn't connect, suspect in order: a missing firewall allowance, mismatched algorithms on the two ends, then clock skew.

When you change keys, delete the old key from the peer's settings as well. Don't paste pre-shared keys or the secret part of certificates into chat or shared notes; keep them in a limited place.

A related article you can check as well: [the checklist before using an IPv6 ND proxy](/sns-affiliate-loop/en/2026/12/12/router-ipv6-nd-proxy-checklist/), and [the checklist before using Wake-on-LAN](/sns-affiliate-loop/en/2026/12/12/router-wake-on-lan-checklist/).

## Summary

- Decide the purpose and scope first, and list the IKEv2 authentication method and the algorithms that must match on both ends before configuring
- Manage keys as long random values or certificates, and allow only UDP 500/4500 and ESP to the peers you need
- Keep the settings from before the change, and decide how to roll back on failure and how to review things when the address changes

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for promoting appropriate telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
