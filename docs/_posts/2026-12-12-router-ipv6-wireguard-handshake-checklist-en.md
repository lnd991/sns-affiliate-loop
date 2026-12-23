---
layout: post
title: "How to check the WireGuard handshake — reading the display and isolating when it will not connect"
description: "Read the latest handshake time and transferred bytes on the WireGuard screen, isolate in order the endpoint, clock skew and UDP allowance when it will not connect, and how to revert changes."
category: network
translation_key: router-ipv6-wireguard-handshake-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-wireguard-handshake-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1140.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Even when you think you have connected with WireGuard, you may not actually be communicating with the peer. This article uses the handshake and transfer display as clues to judge whether you are connected, and organizes the order to check when you are not. Basic connection settings are in [the WireGuard over IPv6 checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-wireguard-checklist/), name resolution after connecting in [the WireGuard DNS settings checks](/sns-affiliate-loop/en/2026/12/12/router-ipv6-wireguard-dns-checklist/), and entry allowances in [the IPv6 firewall checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-firewall-checklist/).

## Check items before starting

Before changing settings, check the following in order. Screen and item names differ by device, so map them to what you see.

| Check item | What to confirm |
| --- | --- |
| Endpoint display | Whether the endpoint address and port match the listening side's configuration |
| Handshake presence | Whether a time appears in the latest handshake, or it stays stuck at "none" |
| Transferred bytes | Whether received and sent numbers grow over time, or only one direction grows |
| Clock | Whether the date and time of the host and router differ significantly |
| Listening allowance | Whether the UDP port is allowed on the listening side and not opened wider than needed |
| How to revert | Whether the pre-change settings are saved and the revert steps and contacts decided |

## Checking after connecting (reading the display)

To check from the command line use `wg show`. Per interface it lists the listening port, and per peer the public key, endpoint, AllowedIPs, latest handshake and transfer amounts. Router admin screens and apps show the same content under names like "latest handshake," "received" and "sent."

If the latest handshake refreshes like "1 minute ago," the key exchange has succeeded. If it stays "none" or hours old, communication has not started. For transfer amounts, see whether both received and sent increase. Note that restarting the interface resets the displayed numbers.

## Isolating when it will not connect

First, if the handshake has never succeeded, check the public keys on both ends, the endpoint address and port, and the UDP allowance on the listening side. IPv6 addresses can change due to the line side, so even when specified by name, verify the resolution is current.

Next, the case where the handshake succeeds but transfer amounts do not increase. Review whether AllowedIPs on both sides include the source and destination of the traffic you want to pass. If only large transfers fail, also suspect the MTU being too large.

If transfer amounts increase but the application cannot connect, the tunnel can be considered working. Check the DNS settings, the listening state of the destination service, and the routes inside the tunnel.

## Clock skew

The WireGuard handshake uses time to prevent reuse of old messages. If the clock of the host or router is significantly off, the peer may not accept the handshake. Check the date and time, enable automatic time synchronization (NTP) on both ends, and restart the interface if needed before retrying.

## Reverting

Save the pre-change config files or admin screen settings and get to a state where you can revert before working. To revert, delete the added peers and firewall allowances on both ends, restore the saved settings and restart the interface. Finally, check that the original communication works without the VPN, and record what changed and when it was reverted.

## Summary

- First look at the latest handshake time to judge whether the key exchange succeeded
- If it does not succeed, check in order the keys, endpoint, UDP allowance and clock skew
- Isolate further with transfer amounts and DNS, and save the pre-change settings so you can revert

Also worth reading: [steps to check whether it is a provider outage](/sns-affiliate-loop/en/2026/12/15/iteration-161-network-provider-outage/)

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the proper introduction and implementation of telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
