---
layout: post
title: "Suspecting an IP address conflict — checking whether the same number is duplicated"
description: "When the connection suddenly drops or a 'duplicate IP address' message appears: how to check for duplicated addresses on your home network and review DHCP assignments and static settings."
category: network
translation_key: ip-address-conflict
lang: en
permalink: /en/2026/12/15/ip-address-conflict/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-53012.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

A "duplicate IP address" message tells you that another device on the network is using the same IP address. Before rewriting settings immediately, check which device holds that number, and resolve the overlap between static settings and automatic assignment.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="For an IP address conflict: check the message, assignments, static settings, reconnection, in that order">
<defs><marker id="arr53012" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Read message</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53012)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Assignments</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53012)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Static settings</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53012)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Reconnect</text>
</svg>
<figcaption>If a duplicated number is the cause, finding the overlapping device comes first.</figcaption>
</figure>

## Check the message and your own IP address

When a conflict message appears, first check the IP address currently used by that device. On Windows, open the connected network from Network settings and look at the IPv4 address field. If the message shows a specific number, write it down. On Mac, you can check under Network settings → Details → TCP/IP. The conflicting party is another device with the same address as shown.

## Look at the router's assignment list

Next, in the router's admin screen, check the list of connected devices and assigned IP addresses. You may see overlaps: the same number assigned to two devices, or a statically used number falling inside the DHCP automatic assignment range. This overlap is especially likely with printers and network devices that have static settings.

## Review the static settings

When you find an overlap, either move the number on the device with the static setting outside the automatic assignment range, or switch to reserving an address per device on the router. Before changing anything, check why that device uses a fixed number. After the change, restart the device and wait for it to reconnect. Microsoft's Wi-Fi connection guidance also treats checking network settings and reconnecting as the basic procedure.

## Narrow it down by symptom

| Symptom | Suspect | What to check |
| --- | --- | --- |
| Conflict message appears and the connection drops | Duplicate number | Note your IP address and the message |
| Only one specific device can't connect | Static setting | That device's IP address settings |
| Started after adding a new device | DHCP range | The router's assignment list |
| Message won't go away | Old assignment | Restart the device and router |

## Summary

- Read the message and your own IP address before acting
- Look for duplicated numbers in the router's assignment list
- Move static settings outside the automatic range or toward address reservation
- After changing settings, restart the device and confirm reconnection

For checking your whole home network, see [Home-work network environment](/sns-affiliate-loop/en/2026/12/09/iteration-139-home-office-network/); for safe Wi-Fi use, see [Home Wi-Fi security](/sns-affiliate-loop/en/2026/12/09/iteration-073-home-wifi-security/).

## References

- Microsoft Support "Fix Wi-Fi connection issues in Windows": [Page](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/fix-wi-fi-connection-issues-in-windows) (checked: 2026-12-15)
- Microsoft Support "Fix Ethernet connection problems in Windows": [Page](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/fix-ethernet-connection-problems-in-windows) (checked: 2026-12-15)
- Apple "Change TCP/IP settings on Mac": [Page](https://support.apple.com/ja-jp/guide/mac-help/change-tcpip-settings-on-mac-mchlp2628/mac) (checked: 2026-12-15)
