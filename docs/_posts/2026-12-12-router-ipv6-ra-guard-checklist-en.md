---
layout: post
title: "Checklist before enabling IPv6 RA Guard"
description: "Before enabling IPv6 RA Guard: what spoofed RAs can cause, the role of RA Guard, supported devices, where settings live, the impact of enabling it, and how to revert."
category: network
translation_key: router-ipv6-ra-guard-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-ra-guard-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1029.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

In IPv6, routers periodically send router advertisements (RA), and hosts use them to configure IPv6 addresses, default gateways and DNS automatically. If a device on the same network sends a fake RA, it can redirect a host's traffic, so RA Guard blocks advertisements from places that should not send RAs. Before changing settings, also read [the IPv6 settings checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-settings-checklist/), [the home network security checklist](/sns-affiliate-loop/en/2026/12/12/home-network-security-checklist/) and [the router firewall rules check](/sns-affiliate-loop/en/2026/12/12/router-firewall-rules-checklist/).

Screen names and layout differ by model. Treat the following as a general procedure.

## Check items before starting

| Check item | What to confirm |
| --- | --- |
| Where IPv6 is used | Which VLANs and SSIDs have IPv6 enabled, and which hosts receive RAs |
| Legitimate RA sources | Devices that send RAs (router, access point, repeater) and the ports they connect to |
| Supported devices | Whether the device supports RA Guard, and the firmware version |
| Where settings live | Whether under IPv6, security or switch settings, and whether it is per VLAN or per port |
| Impact of enabling | The possibility that hosts can no longer obtain IPv6 addresses or gateways |
| How to revert | A record of current settings, a wired or console access method, and the reset procedure |

### What spoofed RAs can cause

RAs contain the leading part of addresses (the prefix), the default gateway, DNS servers, lifetimes and more. If a malicious or misconfigured device rewrites and sends these, hosts communicate through that device and their traffic can be intercepted. An RA with an extremely short lifetime can make addresses and routes disappear, making communication unstable. The troublesome part is that the cause is hard to see from the host's screen alone.

### Role of RA Guard

RA Guard inspects ICMPv6 router advertisements (type 134) on switch ports and discards RAs from ports where no router is connected. It targets only RAs and is not a substitute for a firewall. Rogue DHCPv6 servers or spoofing via Neighbor Discovery (ND) need other measures. Do not over-trust it; combine it with encrypted communication and keeping hosts updated.

### Supported devices and where settings live

RA Guard is often found on managed switches and business access points, and home routers may lack the item entirely. Settings are usually per port or VLAN, designating "router role" versus "host role." Since Wi-Fi hosts are on the same VLAN, first map where repeaters and mesh devices connect.

### Impact of enabling

If a port where the legitimate router is connected is mistakenly set to host role, every host in the home loses IPv6 addresses and gateways. RAs from repeaters, guest SSIDs or virtual routers can also be blocked. Do it at a time when you can revert immediately, and make sure you can reach the admin screen over a wired connection.

## Checking after configuration

1. Check that hosts obtained IPv6 addresses, default gateways and DNS.
2. Try web browsing, email, web meetings and video over both IPv6 and IPv4.
3. Reconnect and check the devices you normally use: mesh repeaters, guest SSIDs, TVs, game consoles.
4. Check whether the logs show RA permit/deny records.
5. On problems, revert based on your records and confirm IPv6 communication recovers.

If communication fails, first disable RA Guard on the relevant port or VLAN. If you cannot reach the admin screen, connect by wire, and if that fails, resetting the device is the last resort. After a reset reconfiguration is needed, so check your records first.

## Summary

- Before changing, record the VLANs and SSIDs using IPv6, the devices that legitimately send RAs, where settings live, and how to revert
- RA Guard targets only RAs and does not replace a firewall or other anti-spoofing measures
- After enabling, check address acquisition and key communication, and keep a way to revert immediately

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the proper introduction and implementation of telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
