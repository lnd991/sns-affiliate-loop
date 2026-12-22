---
layout: post
title: "What to check before connecting to your home network from outside with WireGuard"
description: "Before a road-warrior setup that connects an outside device to a WireGuard server at home, check the purpose, server-side listening, client keys, AllowedIPs, handling of IPv6 addresses, and how to revert."
category: network
translation_key: router-ipv6-wireguard-roadwarrior-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-wireguard-roadwarrior-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1120.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

Using WireGuard to connect from a laptop or smartphone on the go to devices at home is sometimes called a road warrior setup. Because the connecting address is not fixed, it helps to keep the difference in roles in mind: the home side "listens", and the outside device "specifies where to connect". The basics of WireGuard are covered in [What to check before using WireGuard over IPv6](/sns-affiliate-loop/en/2026/12/12/router-ipv6-wireguard-checklist/), opening the entrance in [What to check before changing a router's IPv6 firewall settings](/sns-affiliate-loop/en/2026/12/12/router-ipv6-firewall-checklist/), and key storage in [What to check before adopting a password manager](/sns-affiliate-loop/en/2026/12/12/password-manager-checklist/).

## What to check before setup

Before you start writing settings, go through the following items in order. Screens and item names differ by router and OS, so read them as they appear in your manual.

| Item | What to check |
| --- | --- |
| Purpose | Decide what you connect to and from where (managing home devices, shared folders, and so on), and allow only the peers and ranges you need |
| Server-side settings | The listening port (51820/UDP is the WireGuard default), the public key, registration of peers allowed to connect, and whether to accept IPv4, IPv6, or both |
| Client keys | Create a key for each device, and register only the public key on the server. Keep private keys inside the device and a management app |
| AllowedIPs | On the server side, the client's in-tunnel address; on the client side, the destinations you want to reach. To send all traffic through the tunnel, `0.0.0.0/0, ::/0` |
| Handling IPv6 addresses | Write the endpoint as `[IPv6 address]:port`, and decide the in-tunnel IPv6 address, `::/0` for full tunneling, and the MTU |
| Reverting | Save the settings before changes, and also decide an on-site rollback procedure in case you cannot revert remotely |

## Checking after use

Once connected, first check whether the peer's in-tunnel address is reachable. In the status display such as `wg show`, seeing whether a recent handshake succeeded and whether the send/receive counters increase makes key or port mismatches easier to notice. If it does not connect, check in order whether the endpoint IPv6 address and port are correct, and whether UDP is allowed by the firewall on the server side.

AllowedIPs is the item that decides "which traffic goes through the tunnel". If you choose to route all traffic, review the DNS settings as well, or name resolution alone may leak outside. IPv6 has a fixed minimum MTU of 1280, so when extremely large packets fail, suspect the MTU. If the connection drops easily behind NAT, check the keepalive setting too.

The endpoint IPv6 address can change when the router reboots or because of the provider's circumstances. If you specify it by name, recheck that the resolved result is current, and when you change keys, delete the old public key from the server's settings as well. Do not leave unused peers behind, and do not paste private keys into shared notes or chat.

## Summary

- Decide the purpose and the range to connect first, create a key per device, and register only the public key on the server
- Write the endpoint as `[IPv6 address]:port`, and decide AllowedIPs, the MTU, and DNS handling to match your use
- Check the state with the handshake and traffic counters, keep the pre-change settings, and prepare a procedure for when the address changes

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the proper introduction and implementation of telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
