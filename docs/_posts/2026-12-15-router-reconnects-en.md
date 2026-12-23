---
layout: post
title: "How to isolate frequent Wi-Fi reconnections"
description: "When Wi-Fi keeps dropping and reconnecting, this organizes the steps to check in order: the device's power-saving settings, signal and channel, IP address assignment, and the router settings and firmware."
category: network
translation_key: router-reconnects
lang: en
permalink: /en/2026/12/15/router-reconnects/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52101.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=router%20reconnects&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When Wi-Fi drops every few minutes and reconnects, web meetings and online work stop midway. If the router's lights go out and come back on, that is a "restart"; if the lights stay on and only the device disconnects, that is a "reconnection", and the places to suspect differ. Here is the isolation procedure in order of least effort. This article contains affiliate advertising (product links).

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="When Wi-Fi keeps reconnecting, check in the order of the device settings, signal and interference, IP address, then the router itself">
<defs><marker id="arrRouterReconnects" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Device settings</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrRouterReconnects)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Signal &amp; interference</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrRouterReconnects)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. IP address</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrRouterReconnects)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Router itself</text>
</svg>
<figcaption>When reconnections happen often, check the device side first, and if it happens on every device in the home, look at the router itself.</figcaption>
</figure>

## Separate "reconnection" from "restart"

First check which phenomenon it is. A restart means the lights go out once and take tens of seconds to minutes to come back. A reconnection means the lights stay on while only the Wi-Fi icon drops, reconnecting a few seconds later. Microsoft's support explains that while the signal bars move up and down, the connection is being processed. For a reconnection, check the device and IP address before power or heat. For checking the restart side, see [the article on what to check when the router restarts frequently](/sns-affiliate-loop/en/2026/12/15/router-reboot-frequent/).

## Check the device's power-saving settings

On Windows laptops and the like, the Wi-Fi adapter may turn off after a set time to save power and reconnect each time it is used. Microsoft's support lists two points: in Device Manager, open the Wi-Fi adapter's properties and clear "Allow the computer to turn off this device to save power"; and set "Wireless Adapter Settings" in Power Options to Maximum Performance. Keeping the driver up to date also makes it easier to compare whether the dropping changes.

## Check the signal and channel

Next, the signal. Apple recommends using one name for the SSID of every band, leaving the channel on automatic, and setting the 2.4 GHz width to 20 MHz. The 2.4 GHz band interferes easily with microwaves and Bluetooth devices, and may end up on the same channel as a neighbor's router. Microsoft also describes how to change the channel to reduce interference. Distance, walls and metal furniture matter too, so for checking placement see also [Measures for spots Wi-Fi cannot reach](/sns-affiliate-loop/en/2026/12/15/wifi-dead-zone/).

## Check whether an IP address has been obtained

If it says "no internet" every time it disconnects, suspect the IP address assignment. On Windows, run `ipconfig` in the command prompt and check whether the IPv4 address is 169.254.x.x. According to Microsoft's support, this means the router could not assign an IP address, and you need to check whether DHCP is enabled. Re-acquire it with `ipconfig /release` and `ipconfig /renew`, and if that does not fix it, check the router's DHCP settings. Multiple DHCP servers cause duplicate addresses and instability, so Apple recommends having just one. The lease (loan period) is also related to how often it drops. RFC 2131 defines the flow where a device requests an extension, the server replies with a refusal if the address is not correct, and the device re-acquires its configuration.

## Check the router settings and firmware

Finally, the router side. The Ministry of Internal Affairs and Communications' home Wi-Fi guidelines list five points: WPA2/WPA3 encryption, a hard-to-guess password, devices within their support period, the latest firmware, and regular checking of settings. Apple also recommends automatic firmware updates and WPA3 (or WPA2/WPA3 transitional mode if some devices do not support it). After you change settings, remove the network on each device and rejoin so the change takes effect.

## Isolate from the symptom

| Symptom | Suspect | What to check |
| --- | --- | --- |
| Drops at regular intervals | Device power saving | Adapter power management, power plan |
| Drops in a particular room or time | Signal / interference | Channel, 2.4 GHz width, distance |
| "No internet" after dropping | IP address | 169.254.x.x, release and renew |
| All devices at home drop at once | Router itself | Firmware, lights, number of connected devices |

## Summary

- If the lights come back on, treat it as a restart; if they stay on, as a reconnection
- Check the device's Wi-Fi adapter power-saving settings and driver first
- Review the channel, the 2.4 GHz width, and unifying the SSID
- Check whether an IP address is obtained, and look into duplicate DHCP servers and the lease
- If it still continues, bring the firmware and encryption settings up to date

For the overall home Wi-Fi settings, see also [Home Wi-Fi security settings](/sns-affiliate-loop/en/2026/12/09/iteration-073-home-wifi-security/).

Also worth reading: [When Wi-Fi feels slow only at night: the order to check under the same conditions](/sns-affiliate-loop/en/2026/12/15/wifi-slow-at-night/)

## References

- Microsoft Support: Fix Wi-Fi connection issues in Windows: [Page](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/fix-wi-fi-connection-issues-in-windows) (checked: 2026-12-15)
- Apple Support: Recommended settings for Wi-Fi routers and access points: [Page](https://support.apple.com/en-us/102766) (checked: 2026-12-15)
- Ministry of Internal Affairs and Communications: Safe use of wireless LAN (Wi-Fi) (ensuring security): [Page](https://www.soumu.go.jp/main_sosiki/cybersecurity/wi-fi/) (checked: 2026-12-15)
- IETF RFC 2131: Dynamic Host Configuration Protocol: [Page](https://www.rfc-editor.org/rfc/rfc2131) (checked: 2026-12-15)
