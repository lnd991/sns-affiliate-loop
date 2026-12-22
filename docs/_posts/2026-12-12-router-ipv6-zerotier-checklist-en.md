---
layout: post
title: "What to check before using ZeroTier over IPv6 (purpose, network ID, IPv6 handling, firewall, speed, reverting)"
description: "Before using ZeroTier in an IPv6 environment, this guide organizes what to check: purpose, network ID and permissions, IPv6 handling, firewall allowances, speed benchmarks, and how to revert."
category: network
translation_key: router-ipv6-zerotier-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-zerotier-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1108.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When connecting to home devices or another site's network while working from home, ZeroTier is one option for creating a virtual LAN. With IPv6, you need to look at both the internet-side route and the addresses assigned to devices inside ZeroTier. How to handle the VPN entrance is covered in [What to check before changing a router's IPv6 firewall settings](/sns-affiliate-loop/en/2026/12/12/router-ipv6-firewall-checklist/). The differences from WireGuard are in [What to check before using WireGuard over IPv6](/sns-affiliate-loop/en/2026/12/12/router-ipv6-wireguard-checklist/), and OpenVPN certificate management in [What to check before OpenVPN over IPv6](/sns-affiliate-loop/en/2026/12/12/router-ipv6-openvpn-checklist/).

## What to check before setup

Before configuring, check these six items in order.

| Item | What to check |
| --- | --- |
| Purpose | Decide what it is for (reaching home devices, connecting sites, sharing with family or colleagues), which devices connect, and for how long |
| Managing the network ID | Record the 16-digit hexadecimal network ID, and decide who the admin is, who approves members, and where the API token is stored |
| IPv6 handling | Decide whether to use IPv6 for the internet-side route, whether to assign IPv6 addresses to devices inside ZeroTier, and whether they overlap existing IPv6 addresses |
| Firewall allowances | Allow the UDP port used for communication (9993 by default), narrowed to the necessary devices and direction |
| Speed baseline | Record the speed before setup on the same device at the same time of day, so you can tell direct connections from relayed ones |
| Reverting | Record the pre-change settings, the networks joined, and the rules allowed, and decide the order to undo them |

## Checking after setup

First, match the network ID and joined members in the admin screen. ZeroTier's network ID identifies the destination, and joining requires the admin's approval. Check whether the settings prevent entry with only the ID, and whether any unnecessary device has been approved. Do not hand the API token to anyone, and erase it from any screen or shared note where you used it.

Next is IPv6. On the device, check the address assigned to ZeroTier's virtual interface, and see whether it duplicates an IPv6 address on your home LAN. If you enabled IPv6 address distribution in the admin screen, make sure it does not double up with the router advertisements. Even when the internet side is IPv6, traffic with the peer can end up on IPv4, so check the actual path in the device's status display.

For the firewall, do not open UDP 9993 to everything; limit it to the devices that use ZeroTier. When direct communication is impossible, traffic may go through a relay server, and widening the allowance does not necessarily make it faster. Measure speed under the same conditions as before setup, and record direct and relayed cases separately. When it is slow, isolate the cause in the order of the line, the device's performance, and the networks in between.

Finally, reverting. If a problem appears, remove the device from the ZeroTier network and restore the virtual interface settings and the firewall rules you added. Check that existing communication, IPv6 address acquisition, and login to the admin screen are back to normal, and tidy up unneeded networks from the admin screen.

## Summary

- Decide the purpose and the devices to connect first, and manage the network ID, approvers, and where the API token is kept
- Check the internet-side IPv6 and the IPv6 inside ZeroTier separately, and avoid address duplication
- Narrow the UDP 9993 allowance to the necessary devices, measure speed separately for direct and relayed connections, and prepare the undo order

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the proper introduction and implementation of telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
