---
layout: post
title: "What to check before running a WireGuard server at home"
description: "Before placing a WireGuard server at home, this guide organizes the steps to check in order: where to install it, generating and storing keys, interface settings, NAT and firewall, adding clients, and how to revert."
category: network
translation_key: router-ipv6-wireguard-server-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-wireguard-server-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1160.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=router%20ipv6%20wireguard%20server&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

To connect devices to your internal network from outside the home, you may run a WireGuard server. Deciding "where to put it", "how to protect the keys", and "how to get back if something fails" before configuring saves confusion. The underlying thinking is in [What to check before using WireGuard over IPv6](/sns-affiliate-loop/en/2026/12/12/router-ipv6-wireguard-checklist/), how to write the endpoint in [What to check before changing the WireGuard endpoint](/sns-affiliate-loop/en/2026/12/12/router-ipv6-wireguard-endpoint-checklist/), and deciding whether to open the entrance in [What to check before setting up port forwarding](/sns-affiliate-loop/en/2026/12/12/port-forwarding-basics-checklist/).

## What to check before setup

Before you set it up, decide the following items in order.

| Item | What to check |
| --- | --- |
| Where to install | A place with constant power, wired LAN, and heat dissipation, where family members will not unplug it. Can you fix its LAN-side address? |
| Generating and storing keys | Which commands create the private key, public key, and pre-shared key, and where file permissions and backups live. Have you decided who gets them and how? |
| Interface settings | Does the in-tunnel address overlap the existing LAN? Have you decided the UDP listening port and MTU? |
| NAT and firewall | Can you narrow the UDP allowed on the router? Is a pinhole enough for IPv6? If relaying, are IP forwarding and NAT needed? |
| Adding clients | Have you prepared a table assigning a separate key and address per device? Who must not see the QR codes? |
| Reverting | Do you have a copy of the settings before changes? Do you know the steps to stop the service and to remove the router allowances? |

The installation location can be the router itself, or a mini PC or NAS that can run all the time. If the LAN-side address stays on DHCP, it changes on reboot, so use a fixed address or a DHCP reservation.

Keys: `wg genkey` creates the private key, `wg pubkey` the public key, and `wg genpsk` the pre-shared key. Give the private key owner-only permissions (600), and back it up somewhere encrypted, such as a password manager. Avoid pasting it into chat or screenshots.

Interface: In `[Interface]`, write your own in-tunnel address, the UDP `ListenPort`, and the private key. For IPv6, using a ULA (`fd00::` and similar) inside the tunnel keeps the settings stable even when the provider changes. In `[Peer]`, write the peer's public key and the `AllowedIPs` you route to that device.

On the router side, for IPv4 forward the UDP port; for IPv6 set a pinhole in the firewall that passes only that UDP. If clients should reach the internet through the server, IP forwarding and NAT come into play, and the `AllowedIPs` range widens too. Do not expose the router's admin screen to the outside.

Assign one key pair and one address per client, and keep a table of name, public key, assigned address, and date added. Show QR codes only where others cannot see the screen.

## Checking after setup

After applying the settings, check the handshake time with `wg show`, and ping the in-tunnel address from a client. If it does not connect, suspect in order a mix-up of keys, a missed port allowance, or a mistake in `AllowedIPs`. Reboot the server and test whether the service starts automatically.

To revert, stop the service with `wg-quick down wg0` or `systemctl stop wg-quick@wg0`, remove the allowances added on the router, and revoke the distributed keys. Until you have verified everything works, keep the old settings and keys in a note.

## Summary

- Secure constant power and wired LAN for the installation location, and fix the LAN-side address
- Keep keys separate per device, store them with restricted permissions in an encrypted place, and limit who they are handed to
- Record the settings before changes, and decide the stop procedure, allowance removal, and key revocation before you start

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the proper introduction and implementation of telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
