---
layout: post
title: "Things to check before starting with Tailscale in an IPv6 environment"
description: "Before using Tailscale on an IPv6 line, check in order: purpose, authentication and device management, subnet router, MagicDNS, firewall allowances and how to revert."
category: network
translation_key: router-ipv6-tailscale-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-tailscale-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1113.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Tailscale is a VPN that connects multiple devices into one virtual network, built on WireGuard. On IPv6-enabled lines each device has a global address, so how you specify the endpoint and think about firewall allowances changes slightly from IPv4. [The WireGuard checks](/sns-affiliate-loop/en/2026/12/12/router-ipv6-wireguard-checklist/) cover WireGuard itself, [the IPv6 firewall checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-firewall-checklist/) covers narrowing the entry point, and [the IPv6 settings checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-settings-checklist/) covers basic IPv6 configuration.

Deciding the peers and scope first, with room to add devices later, saves you from redoing the configuration. Screen names and items change with the app version and OS, so map what you see against the documentation.

## Check items before starting

| Check item | What to confirm |
| --- | --- |
| Purpose | Decide what it is for: access to home devices, corporate resources from outside, site-to-site connections |
| Authentication and device management | Decide who administers it, which devices join, whom to share with, key expiry, and how to remove devices no longer needed |
| Subnet router | Check the routes to advertise, approval in the admin console, OS forwarding settings, and whether the device in the path runs continuously |
| MagicDNS | Decide whether to connect by name or address, whether names collide, and how to investigate when resolution fails |
| Firewall allowances | Allow the UDP port used for direct connection (default 41641, or your changed value) and outbound traffic, and nothing broader |
| How to revert | Save the pre-change settings and decide the steps to remove routes, log out devices, revoke keys and restore the firewall |

## Checking after configuration

After joining a device, first check in the admin console that it is registered as intended and when its key expires. Next, check connection state from the command line. `tailscale status` shows how each device is connected, `tailscale netcheck` shows the line type and UDP reachability, and `tailscale ping` verifies the path to a peer.

If using MagicDNS, check separately whether names resolve, and whether address-based connections work when they do not. If only names fail, suspect search domains or duplicate names. With a subnet router, confirm in the admin console that routes are approved and that you can actually reach the network via the device in the path.

For speed, measure before and after on the same device at the same time of day and compare. Results differ depending on whether it is a direct connection or goes through a relay, so record the `tailscale status` display along with the numbers. If it is extremely slow, suspect the performance or line of the device in the path.

Firewalls fail to connect if too narrow and are dangerous if too broad. When something cannot connect, do not add allowances; first check in the logs which traffic is being blocked. Remove devices you no longer use from the admin console, and do not leave distributed auth keys behind.

## Summary

- Decide the purpose and scope first, down to key expiry and what to do with devices no longer needed
- For a subnet router, check route approval and forwarding settings; for MagicDNS, isolate names and addresses separately
- Keep pre-change settings and how to revert, and measure speed before and after under the same conditions

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the proper introduction and implementation of telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
