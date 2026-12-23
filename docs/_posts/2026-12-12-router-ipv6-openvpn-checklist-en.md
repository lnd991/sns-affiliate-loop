---
layout: post
title: "Pre-checks for OpenVPN over IPv6 (purpose, certificate and key management, endpoint specification, firewall allowances, speed expectations, how to revert)"
description: "Before exposing OpenVPN over IPv6: steps to check the purpose, certificates and keys, endpoint, firewall, how to measure speed, and how to revert."
category: network
translation_key: router-ipv6-openvpn-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-openvpn-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1100.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When placing a VPN server on your home router so you can reach the home network from outside, IPv6 changes how you specify the endpoint and allow traffic through the firewall compared with IPv4. OpenVPN authenticates peers with certificates and keys, so deciding in advance on the purpose, key storage, endpoint, allowed scope, how to measure speed and how to revert makes the work stable. [The router IPv6 settings checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-settings-checklist/) covers basic IPv6 items, [the IPv6 tunnel checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-tunnel-checklist/) covers tunnels in general, and [the IPv6 firewall checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-firewall-checklist/) covers controlling the entry point.

## Check items before starting

Before opening the settings screen, check the following six items in order.

| Check item | What to confirm |
| --- | --- |
| Purpose and users | What it is for (home LAN access, site-to-site, mobile use), number of connecting devices, IPv6-only or combined with IPv4 |
| Certificate and key management | Who creates the CA, server and client certificates, expiry dates, a CRL for revocation, where private keys and passphrases are stored and backed up |
| Endpoint specification | The server's IPv6 address or a DDNS name whose AAAA can be updated, port number, UDP or TCP, and the proto in the config file |
| Firewall allowances | Which sources the router should open the VPN port to, handling of ICMPv6 (Packet Too Big, etc.), and how long the allowance lasts |
| Speed expectations | A record of line speed before introduction, the router's VPN throughput, and the policy for MTU and MSS tuning |
| How to revert | A settings backup, a record of pre-change values, and the order of stopping the service and restoring |

## Checking after configuration

First the endpoint. From another path, such as a mobile network, check that the AAAA of the DDNS name matches the router's current IPv6 address. Also confirm in the admin screen that it is not set to update only A records. In the OpenVPN configuration, specify IPv6 explicitly, as in `proto udp6` or `tcp6-server`, and put an IPv6 address or hostname in `remote` and `local`. Confirm the connection is established in the server and client logs.

Next, certificates and keys. Check the client certificate's name, expiry date and whether it is on the revocation list. Expiry or a wrong CN fails at the TLS stage. Keep the CA private key normally offline, and revoke a client via the CRL if lost. Store backups of each private key and the `tls-crypt` key encrypted or in a locked location.

In the firewall, allow the VPN port only from the needed sources to the single server. Since routers do not fragment in IPv6, oversized packets along the path trigger ICMPv6 Packet Too Big. Blocking it entirely can mean the connection succeeds but stalls on large data. Do not block ICMPv6 for neighbor discovery either, and close unneeded allowances after a set period.

For speed, measure first before adding the VPN. Record LAN transfer and Internet speed from the same host, then measure through the tunnel as well. The usable size shrinks with the IPv6 header and OpenVPN encapsulation, so vary `tun-mtu` and `mssfix` to find a value that is stable without disconnects. On home routers the encryption may become the bottleneck before the line does, so isolate the cause of slowness.

Finally, how to revert. Before changing anything, export the whole OpenVPN configuration and the router settings, and note the pre-change values. On a problem, stop the server, remove the allow rules, restore the backup and restart. Check that IPv6 address acquisition, existing host communication and the admin password are back to normal.

## Summary

- Decide the purpose, connecting hosts, and whether IPv6-only or combined; decide in advance where certificates and keys are stored and how to revoke
- Specify the endpoint concretely, including the DDNS AAAA, port and protocol; narrow the firewall allowance, and do not block ICMPv6 wholesale
- Measure and record speed before and after; prepare a settings backup and the revert order before changing anything

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the proper introduction and implementation of telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
