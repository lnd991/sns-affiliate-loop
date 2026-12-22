---
layout: post
title: "What to check before setting up a WireGuard pre-shared key (PSK)"
description: "Before using a WireGuard pre-shared key as extra protection, check its role, using the same value on both ends, generating and storing it, handing it over, and how to revert."
category: network
translation_key: router-ipv6-wireguard-preshared-key-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-wireguard-preshared-key-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1143.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

WireGuard is a VPN that encrypts traffic with a public key and a private key. The pre-shared key (PSK) is an optional 32-byte key you can add on top; communication works without it, but adding one layers another level of protection onto the key exchange. The basic setup is organized in [What to check before using WireGuard over IPv6](/sns-affiliate-loop/en/2026/12/12/router-ipv6-wireguard-checklist/). For storing the PSK, the approach in [What to check before adopting a password manager](/sns-affiliate-loop/en/2026/12/12/password-manager-checklist/) is a useful reference.

The PSK is auxiliary protection, and it only works when both ends hold the same value.

## What to check before setup

| Item | What to check |
| --- | --- |
| Role | Understand that it is auxiliary protection, and add it after the public key setup |
| Scope | It is a per-peer setting; do not reuse the same value across multiple peers |
| Matching both ends | Set the same value on both machines. If one side differs, communication fails |
| Generation | Generate it on a trusted device, and hand it over by copying rather than typing it by hand |
| Storage and exchange | Keep it in a file with restricted permissions or in a password manager, and do not paste it into chat |
| Reverting | Record the settings before the change, so you can remove it from both ends and go back |

## Checking after setup

Once connected, use the status display (`wg show` and similar) to see whether the last handshake time for each peer updates. If it does not update and traffic does not pass either, check whether both ends have the same value and whether it is in the right peer entry. Even a one-character difference prevents the connection, so suspect a copy mistake.

When you change the value, switch both ends at the same time. If only one side changes first, the tunnel is down in between. Remove the old value from the peer side as well. To revert, remove the PSK line from both ends and reload. Keeping the pre-change settings lets you roll back immediately if a mistyped value breaks connectivity. Treat the PSK like a private key, and keep it out of screen shares.

## Summary

- The PSK is extra protection that complements the public keys, and it only works when both ends use the same value
- Generate it on a trusted device, store it in a restricted place, and hand it over only over a secure channel
- Record the settings before the change, switch both ends at the same time, and destroy values you no longer need

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the proper introduction and implementation of telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
