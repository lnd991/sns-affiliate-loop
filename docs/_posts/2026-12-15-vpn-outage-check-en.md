---
layout: post
title: "Checking whether it's a VPN outage — the order of isolation and what to record"
description: "When the VPN doesn't work, this guide isolates whether it's the provider's outage or your home connection or device, in the order of checking without the VPN, comparing on another device and connection, official outage information, and recording before contacting support."
category: network
translation_key: vpn-outage-check
lang: en
permalink: /en/2026/12/15/vpn-outage-check/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52079.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

When the VPN suddenly stops connecting, you want to change settings. But if you check whether it's an outage first, you can avoid touching things you don't need to. The evidence is threefold: the connection without the VPN, reproduction on another device or connection, and the provider's or employer's outage information. For a work VPN, your organization's guidance takes top priority.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="To check whether it's a VPN outage, check the connection without VPN, another device and connection, official outage information, and recording and contacting, in that order">
<defs><marker id="arrvpnoutage" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="165" height="60" rx="10" fill="#312e81"/>
<text x="92" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. Connection without VPN</text>
<path d="M180 75H210" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrvpnoutage)"/>
<rect x="215" y="45" width="165" height="60" rx="10" fill="#312e81"/>
<text x="297" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. Other device/line</text>
<path d="M385 75H415" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrvpnoutage)"/>
<rect x="420" y="45" width="165" height="60" rx="10" fill="#312e81"/>
<text x="502" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. Official status</text>
<path d="M590 75H620" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrvpnoutage)"/>
<rect x="625" y="45" width="165" height="60" rx="10" fill="#312e81"/>
<text x="707" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. Record &amp; contact</text>
</svg>
<figcaption>The broader the conditions where it reproduces, the closer the suspect moves to the VPN side.</figcaption>
</figure>

## First check the connection without the VPN

A VPN is a connection built on top of the internet line. First, check whether Wi-Fi or wired is connected, and whether ordinary websites open with the VPN off. If they don't, the connection before the VPN is the cause. Run `ipconfig` in a command prompt and check whether `ping` reaches the default gateway (Microsoft). If the router is reachable but you can't get out to the internet, the modem or provider side is suspected. If possible, check outage information from another device. For choosing the connection itself, [internet connections for working from home](/sns-affiliate-loop/en/2026/12/09/iteration-068-home-internet-line/) is also helpful.

Check the connection state in the status display too. In Windows, it is connected if "Connected" appears under the connection name in the VPN settings screen, or a blue shield icon appears in the taskbar (Microsoft).

## Separate the symptoms to narrow the suspect

"Can't connect" covers different layers of cause. Split where to look first by symptom.

| Symptom | Suspect first | What to look at |
| --- | --- | --- |
| Can't connect, authentication error | Account / certificate | Error text (e.g., OpenVPN AUTH_FAILED), password or certificate expiry |
| Fast when the VPN is off | VPN route / settings | Compare the same work with VPN on and off |
| Drops after a while | Connection upkeep / NAT | App logs, keepalive if behind NAT |
| Sites won't open even without VPN | Home connection | Ping to router, check on another device |
| Only internal sites won't open | Scope / DNS | Split tunneling settings, internal guidance |

An authentication error is not always an outage; it can be an input or certificate problem. OpenVPN's AUTH_FAILED is the message when the server detects an authentication failure. First keep the error text as is, and separate the layers in [isolating when you can't connect to a VPN](/sns-affiliate-loop/en/2026/12/15/vpn-connection-fails/). For speed symptoms, [what to check when the VPN is slow](/sns-affiliate-loop/en/2026/12/15/vpn-slow-speed/) is helpful.

## Check whether it's the same on another device or connection

Try the same VPN on another connection, such as smartphone tethering. If the same symptom appears, the VPN side (provider, connection target, account) is more likely than the device. If only one device is affected, suspect device settings or an OS update. Record the time of day too, and look for common conditions like only in the morning or only in a specific place.

## Check the provider's or employer's outage information

For a VPN you subscribe to personally, check the provider's official site or status page. For a company VPN, internal notices or the help desk are the right source. Treat social media posts as reference and don't mix them with official information.

Repeated reconnecting doesn't shorten the wait. In the OpenVPN manual, the reconnect interval is one second by default. It doubles after every five failures to the same target, up to 300 seconds. Don't keep operating it; wait while watching the logs. If it tends to drop behind NAT or a firewall, the keepalive in WireGuard's guidance (around 25 seconds) is a clue.

## Record and contact

Before contacting support, noting the following speeds things up.

- When it happened and whether it continues
- The error text shown (a photo of the screen is fine)
- VPN app name, OS and app versions
- Whether the connection works without the VPN, and whether it reproduces on another device or connection
- What you tried (restart, reconnect, etc.) and the results

While you're contacting support, there are things you should avoid. Four of them: changing the connection target or authentication method distributed by your company on your own judgment, using it with security software turned off, accessing the company through another unapproved route, and changing several settings at once. Don't send passwords, private keys or internal network information by any means other than the one the administrator specifies.

## Summary

- First check whether the connection works without the VPN
- Use reproduction on another device or connection to separate device-side from VPN-side
- Check official outage information, and for a company VPN follow the administrator's guidance
- Record the error text and steps tried, and change settings one at a time

## References

- Microsoft Support "Fix Wi-Fi connection issues in Windows": [Page](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/fix-wi-fi-connection-issues-in-windows) (checked: 2026-12-15)
- Microsoft Support "Connect to a VPN in Windows": [Page](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/connect-to-a-vpn-in-windows) (checked: 2026-12-15)
- WireGuard "Quick Start": [Page](https://www.wireguard.com/quickstart/) (checked: 2026-12-15)
- OpenVPN "OpenVPN 2.6 Manual": [Page](https://openvpn.net/community-resources/reference-manual-for-openvpn-2-6/) (checked: 2026-12-15)
