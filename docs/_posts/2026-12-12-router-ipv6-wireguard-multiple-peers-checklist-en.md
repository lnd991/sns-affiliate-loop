---
layout: post
title: "Checks before managing multiple WireGuard peers"
description: "Before connecting multiple devices or sites with WireGuard: per-peer keys, AllowedIPs overlap, hub-and-spoke topology, splitting configuration, checks when adding, and how to revert."
category: network
translation_key: router-ipv6-wireguard-multiple-peers-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-wireguard-multiple-peers-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1156.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

Connecting a single device takes little configuration, but as peers multiply (laptop, phone, office router), it becomes easy to lose track of what was written where. The [WireGuard over IPv6 checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-wireguard-checklist/) covers the basics, the [AllowedIPs checks](/sns-affiliate-loop/en/2026/12/12/router-ipv6-wireguard-allowedips-checklist/) cover route ranges, and the [site-to-site checks](/sns-affiliate-loop/en/2026/12/12/router-ipv6-wireguard-site-to-site-checklist/) cover connecting sites.

The first decision in multi-peer management is how to hold keys. WireGuard identifies peers by public key, so copying one private key to several devices means a single loss forces you to redo everything. Create a key pair per device and keep a mapping of public key, device name, role and tunnel address. A peer you no longer need can be detached simply by removing its public key entry from the hub's configuration.

Next is AllowedIPs overlap. On the hub, write each peer's tunnel address as `/32` (IPv4) or `/128` (IPv6), and never write the same range for two peers. Even when connecting LANs to each other, the principle is not to overlap per-site ranges. When they overlap, the longer prefix wins and traffic may go to an unintended peer.

A hub-and-spoke topology, where a central hub connects to every peer, is easier to manage. Spokes do not connect to each other directly; enable forwarding on the hub if needed. On the hub, AllowedIPs holds each spoke's tunnel address; on each spoke, write the hub's address and only the LAN range you need. For spokes behind NAT, adding PersistentKeepalive helps keep the state alive.

Split configuration per peer. Writing everything in one file means touching all of it every time you add a device. Use file names or fragments that show device name and role, and give the hub a fixed ListenPort.

## Check items before starting

| Check item | What to confirm |
| --- | --- |
| Per-peer keys | Have you created a separate key pair per device and kept a mapping of public key, device name and role? |
| AllowedIPs overlap | On the hub, are each peer's addresses written as `/32`/`/128`, with no range repeated across peers? |
| Topology | Hub-and-spoke or site mesh? Have you decided whether the hub forwards spoke-to-spoke traffic? |
| Split configuration | Are files or fragments split per peer, with names that show device and role? |
| Record before adding | Have you noted existing peers' handshake times, transfer amounts and routes? |
| How to revert | Have you prepared a pre-change backup, isolation steps, and a remote recovery entry point? |

## Checking after configuration

Add only one device at a time. Before adding, note the handshake times and transfer amounts from `wg show`, and after adding check that existing peers did not stop. For the new peer, check in order with `wg show` that allowed ips is as intended, that the handshake succeeds, and that ping and name resolution work. When there is no response, isolate in the order wrong key, AllowedIPs overlap, routes, firewall.

To revert, keep the pre-change config file and `wg showconf` output. `wg-quick down` stops the routes along with the tunnel, so during isolation the reliable approach is to restore the original file and reapply it. When configuring remotely, decide in advance on a contact person and a recovery entry point so you cannot get locked out.

Related articles you can also check: [the WireGuard client configuration checks](/sns-affiliate-loop/en/2026/12/12/router-ipv6-wireguard-client-checklist/), [the whole-LAN access checks](/sns-affiliate-loop/en/2026/12/12/router-ipv6-wireguard-lan-access-checklist/), and [the WireGuard peer configuration checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-wireguard-peer-config-checklist/).

## Summary

- Separate keys per peer and keep a mapping of public key, device name and address
- Do not overlap AllowedIPs; in hub-and-spoke write each peer's address as `/32`/`/128`
- Split configuration per peer, add one device at a time, and prepare a backup and revert plan

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the proper introduction and implementation of telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
