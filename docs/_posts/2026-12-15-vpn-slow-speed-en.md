---
layout: post
title: "What to check when the VPN is slow — isolating from how you measure to connection target, protocol and MTU"
description: "When the VPN is slow, this guide covers keeping measurement conditions equal, then isolating the cause in the order of VPN on/off, the connection target, UDP vs TCP, MTU, and the device and connection."
category: network
translation_key: vpn-slow-speed
lang: en
permalink: /en/2026/12/15/vpn-slow-speed/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52089.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

A VPN feels slow because encryption and routing through the connection target add more conditions to the communication. Before changing the encryption method or MTU right away, keep the way you measure equal, and isolate in the order of VPN on/off, connection target, protocol and MTU, and device and connection.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="When the VPN is slow, check the measurement conditions, with and without VPN, the connection target, and settings and device, in that order">
<defs><marker id="arr-vpn-slow-speed" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Equal conditions</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-vpn-slow-speed)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. With/without VPN</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-vpn-slow-speed)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Connection target</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-vpn-slow-speed)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Settings and device</text>
</svg>
<figcaption>Change only one thing at a time. Measuring the same way before and after tells you what worked.</figcaption>
</figure>

## First, equalize how you measure

Compare VPN on and off on the same device, place and time of day, using the same site and the same task. Stop large downloads while measuring, and take several measurements to see the spread. Don't mix Mbps and MB/s. If it is slow even with the VPN off, the problem is on the connection or Wi-Fi side. Microsoft also explains that Wi-Fi interference, obstacles, resident programs and network congestion affect speed. You can isolate the Wi-Fi side with [what to check when Wi-Fi is slow](/sns-affiliate-loop/en/2026/12/15/wifi-slow-speed/).

## Compare VPN on and off

If it is slow with the VPN connected and fast when disconnected, the cause is the VPN route or settings. If both are slow, suspect the connection, time of day or device before the VPN. Since the VPN encrypts traffic and sends it to the connection target, traffic goes through the target once. For a service you subscribe to, see whether you can choose another connection target or check outage information. For a company VPN, don't change the target yourself; follow the administrator's guidance.

## Check the protocol and MTU

Whether it runs over UDP or TCP also matters. The OpenVPN manual says it is optimized for UDP, and explains that TCP may be less efficient and robust on unreliable or congested networks. WireGuard doesn't tunnel TCP, citing the poor performance of TCP over TCP.

If the MTU (the maximum packet size you can send at once) doesn't fit, you get symptoms like slower speed or the connection freezing while working. The OpenVPN manual sets the default tun-mtu at 1500 and explains that MTU problems tend to appear as the connection stalling during active use. You can adjust with mssfix or fragment, but values differ by connection, so record the previous value and change one at a time. For the settings overall, [reviewing VPN settings](/sns-affiliate-loop/en/2026/12/15/vpn-settings-review/) is also helpful.

## Check the device and connection state

Finally, look at the load on the device. Extensions, resident software, free disk space and malware can affect speed, and Microsoft also lists these as causes of slowness. Restart the PC and, if possible, compare the same task over wired LAN. If the difference between Wi-Fi and wired is big, it is the radio side; if both are slow, it is the connection or device side. If you can't connect to the VPN, read [what to check when you can't connect to a VPN](/sns-affiliate-loop/en/2026/12/15/vpn-connection-fails/) first.

## Narrow it down from the symptoms

| Symptom | Suspect | Next |
| --- | --- | --- |
| Fast when the VPN is off | VPN route / settings | Change the connection target, change settings one at a time |
| Slow even after changing target | Device / connection | Go wired, stop resident software |
| Changes by time of day | Congestion on the line or target | Measure at another time |
| Stalls while working | MTU | Keep the previous value, try mssfix |

## Summary

- Measure VPN on and off under the same conditions, and look at the difference first
- If there is a difference, check the connection target, UDP vs TCP, and MTU in that order
- If there is no difference, suspect the connection, Wi-Fi or the device
- Record values before changing, and change only one thing at a time

## References

- WireGuard "WireGuard: fast, modern, secure VPN tunnel": [Page](https://www.wireguard.com/) (checked: 2026-12-15)
- WireGuard "Known Limitations": [Page](https://www.wireguard.com/known-limitations/) (checked: 2026-12-15)
- OpenVPN "OpenVPN 2.6 Manual": [Page](https://openvpn.net/community-resources/reference-manual-for-openvpn-2-6/) (checked: 2026-12-15)
- Microsoft Support "Why is my Internet connection so slow?": [Page](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/why-is-my-internet-connection-so-slow) (checked: 2026-12-15)
