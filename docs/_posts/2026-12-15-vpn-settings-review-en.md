---
layout: post
title: "Reviewing VPN settings — inspecting connection target, authentication, traffic scope and name resolution in order"
description: "When reviewing a VPN after a long time: whose settings they are, connection target and authentication, traffic scope and name resolution, speed settings, and recording before and verifying after changes."
category: network
translation_key: vpn-settings-review
lang: en
permalink: /en/2026/12/15/vpn-settings-review/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52084.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

Once a VPN connects, it tends to be used as is. Even when your contract, PC or workplace changes, settings can remain old, so here we organize the order and items for reviewing. Note also that the scope you may touch differs between work and personal use.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Reviewing a VPN checks the connection target, authentication, traffic scope and how to roll back, in that order">
<defs><marker id="arr-vpn-settings-review" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Connection target</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-vpn-settings-review)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Authentication</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-vpn-settings-review)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Traffic scope</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-vpn-settings-review)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. How to roll back</text>
</svg>
<figcaption>Review starting from the connection target, and prepare how to roll back before changing anything.</figcaption>
</figure>

## Whose settings, and why review them

First, check who manages the VPN. Settings issued by your company are under the organization's management. Microsoft's guidance also explains that for work VPNs you get the settings from the internal intranet or support desk. Before changing values, separate the items you only look at from the ones you may change.

A VPN you subscribe to personally can be managed by yourself, but if you change the router side, prepare a way to roll back. Narrowing the purpose of the review to one thing makes decisions easier, and where to check changes depending on the situation: slow, drops often, contract or PC changed.

## Check the connection target and authentication settings

In Windows, go to Settings > Network & internet > VPN, select the connection, and edit it from "Advanced options". The profile contains the connection name, server name or address, VPN type, and type of sign-in info (password, certificate, smart card, etc.).

- Whether an old connection profile remains
- Whether the server name matches the current guidance
- Expiry of certificates and one-time passwords
- Password reuse and whether additional authentication is on

For profiles issued internally, don't delete them on your own judgment even if they seem unnecessary; check with the administrator.

## Check the traffic scope and name resolution

Next is the scope of traffic that goes through the VPN. Settings that route all traffic through the VPN and settings that route only internal systems (split tunneling) behave differently and carry different risks. At work, prioritize the organization's instructions.

Don't forget name resolution (DNS) either. Where names are resolved while connected to the VPN determines whether internal addresses can be looked up. If you'll touch the router's IPv6 too, record the values before changing them, using [check items for router IPv6 and OpenVPN](/sns-affiliate-loop/en/2026/12/12/router-ipv6-openvpn-checklist/) as a reference.

| Item | What to look at | Example judgment |
| --- | --- | --- |
| Connection target | Matches current guidance | Tidy old profiles |
| Authentication | Certificate / OTP expiry | Renew before expiry |
| Traffic scope | All traffic or internal only | Follow the organization |
| Name resolution | Where DNS is resolved | Check in the provider's documentation |
| Auto-connect | Connect at startup | Decide by whether always-on is needed |

## Keep speed-related settings to the minimum

Changing the encryption method or MTU one after another when you feel slowness makes the cause unknowable. If you change anything, measure speed under the same conditions, change one thing at a time, and record it. If there is a kill switch that stops traffic on disconnect, check its behavior on and off too.

If you run your own VPN server, review key management before speed. In WireGuard's official procedure, keepalive for receiving behind NAT or a firewall is around 25 seconds, and it can stay disabled (0) if unnecessary. For OpenVPN, CA private key storage, certificate revocation lists and TLS version restrictions are also inspection targets. Old explanations may not match current versions, so check them together with official documentation.

## Record before the change and verify after

Before changing settings, keep the current values as a screenshot or note. After changing, verify in this order: whether the VPN connects, whether internal email and shared folders are reachable, whether ordinary websites open, and whether disconnecting behaves as expected.

If symptoms like slowness or drops continue, separate the cause with [isolating when you can't connect to a VPN](/sns-affiliate-loop/en/2026/12/15/vpn-connection-fails/) before reviewing. If you are setting it up for the first time, [the VPN checklist before working from home](/sns-affiliate-loop/en/2026/12/11/vpn-for-remote-work-checklist/) is also helpful.

## Summary

- For work, confirm the organization's scope of management first and separate what you may change
- Inspect around four points: connection target, authentication, traffic scope and name resolution
- Change speed settings one at a time, and record values and results before and after

## References

- Microsoft Support "Connect to a VPN in Windows": [Page](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/connect-to-a-vpn-in-windows) (checked: 2026-12-15)
- Ministry of Internal Affairs and Communications "Security measures for telework": [Page](https://www.soumu.go.jp/main_sosiki/cybersecurity/telework/) (checked: 2026-12-15)
- WireGuard "Quick Start": [Page](https://www.wireguard.com/quickstart/) (checked: 2026-12-15)
- OpenVPN community wiki "Hardening": [Page](https://community.openvpn.net/openvpn/wiki/Hardening) (checked: 2026-12-15)
