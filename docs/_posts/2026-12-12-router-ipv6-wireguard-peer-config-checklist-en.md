---
layout: post
title: "Checklist before starting WireGuard peer configuration"
description: "Before adding or changing a WireGuard peer: check PublicKey, Endpoint, AllowedIPs and PersistentKeepalive, and organize verification after applying and how to revert."
category: network
translation_key: router-ipv6-wireguard-peer-config-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-wireguard-peer-config-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1172.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

WireGuard peer configuration is only a few lines, but a swapped public key or an over-broad AllowedIPs can do more than fail to connect: it can pull unintended traffic into the tunnel. Get the overall approach from the [WireGuard over IPv6 checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-wireguard-checklist/), multi-device setups from the [multiple peers checks](/sns-affiliate-loop/en/2026/12/12/router-ipv6-wireguard-multiple-peers-checklist/), and route ranges from the [AllowedIPs checks](/sns-affiliate-loop/en/2026/12/12/router-ipv6-wireguard-allowedips-checklist/).

Edit one peer at a time. Save the pre-change config under another name and note what you added to which peer; isolation and recovery become much easier. Never distribute private keys; hand the peer only the public key.

## Check items before starting

| Check item | What to confirm |
| --- | --- |
| PublicKey | Have you noted the peer's public key together with device name and role? Have you not sent private keys in chats or notes? |
| Endpoint | Do you know the destination address and port? Write IPv6 with brackets and port, like `[2001:db8::1]:51820` |
| AllowedIPs | Have you decided the range through the tunnel, and not repeated the same range on another peer? |
| PersistentKeepalive | Is it really needed (e.g. connecting from behind NAT to outside)? Did you choose 0 or 25 seconds, etc., for a reason? |
| Applying settings | Have you saved the pre-change file and confirmed the apply and reload steps? |
| How to revert | Have you prepared the revert steps if it cannot connect, and an on-site means of operation if remote access may be lost? |

## Checking after configuration

After saving, reload the interface to apply. With `wg show`, check that the peer's public key, Endpoint, AllowedIPs and PersistentKeepalive are the intended values. IPv6 addresses can change on restarts of the line or device, so know whether the Endpoint is fixed or dynamic and decide how to update it when it changes.

Next look at the latest handshake and the send/receive counters. If the handshake does not progress, suspect in order a swapped public key, the Endpoint address or port, and a firewall blocking UDP. If the handshake progresses but communication fails, check AllowedIPs overlap and the return path. Verify with `ping` to addresses inside the tunnel or actual traffic, and also check that no unintended entries were added to the routing table.

To revert, restore the saved config file and reload, then confirm with `wg show` that the previous peer settings are back. When operating remotely, consider that you may lose access after reverting, and secure an on-site means of operation before changing anything.

## Summary

- Before peer configuration, check public key, Endpoint, AllowedIPs and Keepalive against a mapping of device names and roles
- Do not distribute private keys; save the pre-change configuration and edit only one peer at a time
- After applying, check the handshake and counters with `wg show`, and keep revert steps and an on-site fallback ready

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the proper introduction and implementation of telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
