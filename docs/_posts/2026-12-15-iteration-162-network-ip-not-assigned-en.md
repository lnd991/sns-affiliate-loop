---
layout: post
title: "Narrowing down when no IP address is assigned"
description: "When you get an address starting with 169.254: check the connection, the router's DHCP, and the device settings in order to narrow the cause."
category: network
translation_key: iteration-162-network-ip-not-assigned
lang: en
permalink: /en/2026/12/15/iteration-162-network-ip-not-assigned/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51018.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

Trying to join a web meeting during home work, you see "No internet," and the connection details show an address starting with 169.254. Microsoft's support information also explains that 169.254.x.x means "Windows could not get an IP address from the router." Deciding the checking order in advance, before replacing equipment, makes isolating the cause faster.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="When no IP address is assigned: check the display, the connection, DHCP, device settings, in that order">
<defs><marker id="arr162" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Read display</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr162)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Check link</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr162)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Check DHCP</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr162)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Isolate device</text>
</svg>
<figcaption>After reading the display, go in order: connection, router DHCP, device; stop at the stage where you find the problem.</figcaption>
</figure>

## An address starting with 169.254 is a sign of "not obtained"

169.254/16 is a "link-local address" that a device unable to get an address from DHCP assigns to itself so it can communicate within the same link (RFC 3927). It works for limited communication between devices on the same network, but it isn't suitable for communication beyond the router, so you can't get out to the internet. In other words, this address isn't proof of failure but a sign that "the side handing out addresses isn't answering." DHCP is a mechanism where a server responds to a device's request and passes out addresses (RFC 2131), so first check whether that exchange is getting through.

## First check the device display and connection

- If Wi-Fi: are you connected to the intended SSID (not the neighbor's or a guest one)?
- If wired: is the cable in the PC and the router's LAN port, and is the link light on?
- Airplane mode or Wi-Fi off? A VPN left connected?

On Windows, run `ipconfig` in Command Prompt and look at the "IPv4 Address" and "Default Gateway" of the connection in use. If it starts with 169.254 and the gateway is empty, you haven't received an address.

## Check DHCP on the router side

Log in to the router's admin screen and check whether the DHCP server function is enabled, whether an assignment range is set, and whether the maximum number of clients has been reached. If you recall manually setting a fixed address on a device, suspect an address conflict too. How to design this is summarized in [Checking before designing home network IP addresses](/sns-affiliate-loop/en/2026/12/12/home-network-ip-planning-checklist/), and fixing a specific device in [Checking before setting a DHCP reservation](/sns-affiliate-loop/en/2026/12/12/router-dhcp-reservation-checklist/). If you don't know how to enter the admin screen, [Checklist for reviewing router admin settings](/sns-affiliate-loop/en/2026/12/12/router-admin-settings-checklist/) is also useful.

## Separate the device side from the network side

| Symptom | Suspect |
| --- | --- |
| Starts with 169.254, empty gateway | Not obtained from DHCP. Connection and router DHCP |
| Connects on another device | Device-side settings or driver |
| Every device gets 169.254 | Router or upstream line equipment |
| Connects over wired | The Wi-Fi portion (radio, password, band) |

Comparing by connecting another phone or PC to the same Wi-Fi makes it easier. If other devices work normally, it's the device side; if every device gets 169.254, the router or line side is likely.

## Renew and reset only in a state you can roll back

On Windows, running `ipconfig /release` followed by `ipconfig /renew` in an administrator Command Prompt tries to obtain the address again (Microsoft). If that doesn't help, `netsh winsock reset`, `netsh int ip reset`, and the network reset are operations that initialize settings, so do them last, after noting your VPN and sharing settings. Restarting the router (unplug for about 30 seconds, then plug back in) is a basic operation you can try without erasing settings.

## Summary

- An address starting with 169.254 means no address was obtained from DHCP
- Check in order: connection (SSID, cable), router DHCP, device
- Try another device or wired connection to separate device side from line side
- Resets initialize settings, so note them down and do resets last

Also worth reading: [When name resolution fails — starting from DNS](/sns-affiliate-loop/en/2026/12/15/dns-not-resolving/), [Narrowing down a slow evening connection by comparing wired and Wi-Fi](/sns-affiliate-loop/en/2026/12/15/evening-internet-slow/), [Suspecting an IP address conflict — checking whether the same number is duplicated](/sns-affiliate-loop/en/2026/12/15/ip-address-conflict/), [Narrowing down frequent mobile router reconnections](/sns-affiliate-loop/en/2026/12/15/mobile-router-reconnects/)

## References

- Microsoft Support "Fix Wi-Fi connection issues in Windows": [Page](https://support.microsoft.com/en-us/windows/fix-wi-fi-connection-issues-in-windows-9424a1f7-6a3b-65a6-4d78-7f07eee84d2c) (checked: 2026-12-15)
- RFC 3927 "Dynamic Configuration of IPv4 Link-Local Addresses": [Page](https://www.rfc-editor.org/rfc/rfc3927) (checked: 2026-12-15)
- RFC 2131 "Dynamic Host Configuration Protocol": [Page](https://www.rfc-editor.org/rfc/rfc2131) (checked: 2026-12-15)
