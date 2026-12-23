---
layout: post
title: "Checklist before configuring mDNS in an IPv6 environment"
description: "When printers or NAS drives can't be found, this organizes what to check before and after enabling IPv6. It covers how mDNS works, allowing multicast, its relationship with the firewall, isolating why devices aren't visible, and how to restore settings."
category: network
translation_key: router-ipv6-mdns-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-mdns-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1249.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When a printer, NAS or smart appliance can't be found, and it's right after you enabled IPv6, mDNS (multicast DNS) traffic may be blocked. mDNS resolves device names within the same network, and is separate from internet connectivity itself. IPv6 multicast settings are in [the checklist for checking IPv6 MLD](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-checklist/), the router-side entrance in [checks before changing your router's IPv6 firewall settings](/sns-affiliate-loop/en/2026/12/12/router-ipv6-firewall-checklist/), and overall isolation in [the checklist before isolating home network trouble](/sns-affiliate-loop/en/2026/12/12/home-network-troubleshooting-checklist/).

## What is mDNS

mDNS asks devices on the same link "this name is this address" without a DNS server. The specification is RFC 6762, the service name listing is RFC 6763, and it uses UDP port 5353. It is sent to the multicast address 224.0.0.251 in IPv4 and ff02::fb in IPv6.

Names ending in `.local`, like `printer.local`, are the typical example. IPv6 multicast stays within the link, so it normally isn't forwarded past a router into another network. It is different from ordinary internet DNS and has nothing to do with displaying websites.

## When it is needed

- Automatically discovering printers and multifunction devices
- Finding a NAS shared folder or admin screen by name
- Device discovery for AirPlay, Chromecast, smart speakers and so on
- Finding peers in video conferencing or file sharing apps

Ordinary web browsing works even if mDNS is stopped. On the other hand, if devices on the same LAN can't find each other by name, mDNS is worth suspecting.

## Allowing multicast

mDNS is multicast, so it is affected by multicast restrictions and snooping. Before changing settings, check the following.

| Item to check | What to confirm |
| --- | --- |
| Same segment | Are the device and the appliance connected to the same SSID and the same VLAN? |
| Device isolation | Is privacy separation or AP isolation enabled? |
| Guest Wi-Fi | Isn't communication between devices blocked on the guest network? |
| MLD snooping | Are unknown multicasts, including ff02::fb, being dropped? |
| Repeaters/mesh | Does it fail only when going through a repeater? |
| mDNS repeater | Is forwarding needed when subnets are separated? |

Disabling MLD snooping entirely can affect even IPv6 neighbor discovery. It is safer to first record the snooping state and whether a querier exists, then temporarily change only how unknown multicast is handled and compare.

## Relationship with the firewall

If you block reception of UDP 5353 on the LAN side, mDNS won't work. There is no need to open 5353 on the WAN side, and you don't port-forward it.

On Windows, check that the network type is "Private" and that "Network discovery" is allowed in the firewall. `Get-NetConnectionProfile` shows the current classification, and leaving it as a public network restricts discovery. Also check that IPv6 firewall rules don't block multicast within the LAN.

## When printers or NAS are not visible

1. Check that the device and the appliance are on the same SSID and network.
2. Note the IP address and `.local` name in the printer or NAS admin screen.
3. Try name resolution. On macOS `dns-sd -B _ipp._tcp`, on Linux `avahi-browse -a`, on Windows `ping <hostname>.local` if supported.
4. See who is listening on UDP 5353. On Windows `netstat -ano | findstr 5353`, on Linux `ss -ulpn | grep 5353`.
5. In Wireshark, use `udp.port == 5353` and check whether queries and responses appear.
6. If IPv4 finds it but only IPv6 fails, temporarily disable IPv6 on one device and compare. Always record the original settings.
7. NAS drives may offer sharing methods that don't use mDNS (direct IP address or SMB), so not being visible by name doesn't mean the appliance is broken.

For connection steps on the printer side, see [the checklist for connecting a printer to Wi-Fi](/sns-affiliate-loop/en/2026/12/13/printer-wifi-setup-checklist/), and for choosing a model, [the pre-introduction checks for choosing a printer for working from home](/sns-affiliate-loop/en/2026/12/12/printer-selection-checklist/).

## How to roll back

Before changing anything, note the admin screen values, the target VLAN, firewall rules, and the date and time. Change one thing at a time, and if it fails, revert the last change.

After reverting, reboot the router and devices, and recheck IPv6 address acquisition, discovery of the main appliances, and internet connectivity. On macOS `sudo killall -HUP mDNSResponder`, on Linux `sudo systemctl restart avahi-daemon` resets the name resolution state. Note that `ipconfig /flushdns` on Windows is for ordinary DNS and doesn't affect the mDNS cache.

## Summary

- mDNS uses UDP 5353 and multicast (ff02::fb in IPv6) for link-scoped name resolution
- Before changing anything, check that devices are on the same segment, device isolation, MLD snooping, and the firewall
- When devices aren't visible, isolate in the order: name resolution, who listens on 5353, packets
- Change settings one at a time, restore recorded values, and recheck after rebooting

## References

- IETF "RFC 6762 Multicast DNS": [Page](https://www.rfc-editor.org/rfc/rfc6762) (checked: 2026-12-13)
- IETF "RFC 6763 DNS-Based Service Discovery": [Page](https://www.rfc-editor.org/rfc/rfc6763) (checked: 2026-12-13)
- Apple "Bonjour": [Page](https://developer.apple.com/bonjour/) (checked: 2026-12-13)
- Microsoft "ipconfig": [Page](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-commands/ipconfig) (checked: 2026-12-13)
- Microsoft "Windows help and learning": [Page](https://support.microsoft.com/ja-jp/windows) (checked: 2026-12-13)
- Ministry of Internal Affairs and Communications "Safe use of wireless LAN (Wi-Fi)": [Page](https://www.soumu.go.jp/main_sosiki/cybersecurity/wi-fi/) (checked: 2026-12-13)
- IANA "Service Name and Transport Protocol Port Number Registry": [Page](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml) (checked: 2026-12-13)
