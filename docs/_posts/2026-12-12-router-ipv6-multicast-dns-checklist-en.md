---
layout: post
title: "Checklist before configuring IPv6 multicast DNS (mDNS)"
description: "Before changing settings when a printer or NAS cannot be seen: the difference between mDNS and ordinary DNS, the reach of ff02::fb, what to look at in the firewall and MLD snooping, and how to revert, checked in order."
category: network
translation_key: router-ipv6-multicast-dns-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-multicast-dns-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1303.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When a printer, NAS or smart speaker cannot be found, especially right after enabling IPv6, the mDNS (multicast DNS) traffic is worth suspecting. But before changing router or firewall settings, understanding "what mDNS does and how far it reaches" speeds up isolation. For basic mDNS check items see [the checklist before configuring mDNS in an IPv6 environment](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mdns-checklist/), for multicast control [the IPv6 MLD checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-checklist/), and for overall isolation [the checklist before isolating home network trouble](/sns-affiliate-loop/en/2026/12/12/home-network-troubleshooting-checklist/).

## Difference between mDNS and DNS

The goal of resolving names is the same, but where the query goes and how far it reaches are different.

| Item | Ordinary DNS | mDNS |
| --- | --- | --- |
| Where it asks | The configured DNS server | All nodes on the same link (multicast) |
| Port | UDP/TCP 53 | UDP 5353 |
| Example name | example.com | printer.local |
| Server | Required | Not required (each device answers for itself) |
| Reach | Broad, including the Internet | The same link (does not cross routers) |

Ordinary DNS asks a server and gets an answer. mDNS broadcasts a name like `.local` to everyone on the same network ("does anyone know?"), and the matching device answers for itself. Web browsing works even if mDNS is down, so when "the Internet works but only devices are invisible," mDNS is worth suspecting.

## Role of ff02::fb

The IPv6 multicast address mDNS uses is `ff02::fb`. The leading `ff02::/16` is multicast with "link-local only" scope (RFC 4291), and routers normally do not forward it to other networks. The trailing `fb` is hexadecimal 251, aligned with the low byte of IPv4 `224.0.0.251`.

Devices using mDNS join this group and send queries and responses to `ff02::fb:5353`. The destination MAC address on Ethernet is `33:33:00:00:00:fb`. Because it is a link-local address, `ping` also needs the interface (zone) specified (for example `ping ff02::fb%eth0`). MLD (RFC 3810) manages the participants, and switch snooping uses this join information to narrow the forwarding target.

## When it is needed

- Automatically detecting printers and multifunction devices
- Opening a NAS admin page or shared folder by name
- Device discovery for AirPlay, Chromecast, smart speakers and so on
- Finding peers in conferencing or file-sharing apps

Conversely, web browsing, email and video conferencing over the Internet mostly work even with mDNS down. If you can use IP addresses directly, you can also operate without depending on mDNS.

## Firewall and snooping

If UDP 5353 reception is blocked on the LAN side, mDNS does not work. There is no need to open 5353 on the WAN side, and no port forwarding is done. IPv6 firewalls often reject inbound by default, so check whether link-local multicast and 5353 are excepted.

On Windows, check that the network type is "Private" and that discovery is allowed (check the classification with `Get-NetConnectionProfile`). Also check privacy separators, AP isolation, guest Wi-Fi, and whether the path goes through a repeater or mesh.

With MLD snooping configured to drop unknown multicast, `ff02::fb` may not arrive. However, disabling snooping entirely also affects IPv6 neighbor discovery, so the safe approach is to record the state and whether a querier exists, then temporarily change only the handling of unknown groups and compare.

## When a printer or NAS is invisible

1. Check that the host and the device are on the same SSID and VLAN.
2. Note the device's IP address and `.local` name from its admin page.
3. Try name resolution (macOS: `dns-sd -B _ipp._tcp`, Linux: `avahi-browse -a`, Windows: `ping <hostname>.local`).
4. Check that UDP 5353 is listening (Windows: `netstat -ano | findstr 5353`, Linux: `ss -ulpn | grep 5353`).
5. In Wireshark, filter `udp.port == 5353` and see whether queries and responses appear.
6. If it is found over IPv4 but fails only over IPv6, temporarily disable IPv6 on one device and compare. Always record the original settings.
7. NAS also has sharing methods other than mDNS, such as direct IP or SMB. Not being visible by name does not necessarily mean a fault.

## How to revert

Before changes, note the admin screen values, target VLANs, firewall rules and date/time. Change one thing at a time, and on failure revert the last change first.

After reverting, restart the router and host, and recheck IPv6 address acquisition, device discovery and Internet connectivity. Name resolution state can be reset with `sudo killall -HUP mDNSResponder` on macOS or `sudo systemctl restart avahi-daemon` on Linux. Note that Windows `ipconfig /flushdns` clears the ordinary DNS cache and does not affect mDNS.

## Summary

- mDNS is link-limited name resolution using UDP 5353 and multicast (ff02::fb for IPv6)
- ff02::fb has link-local scope and does not cross routers. MAC is 33:33:00:00:00:fb
- Before changing anything, check the same segment, host isolation, MLD snooping and UDP 5353 allowance
- When it is invisible, isolate in the order name resolution, 5353 listening, packets
- Change settings one at a time, restore recorded values, and recheck after restart

## References

- IETF "RFC 6762 Multicast DNS": [Page](https://www.rfc-editor.org/rfc/rfc6762) (checked: 2026-12-13)
- IETF "RFC 6763 DNS-Based Service Discovery": [Page](https://www.rfc-editor.org/rfc/rfc6763) (checked: 2026-12-13)
- IETF "RFC 4291 IP Version 6 Addressing Architecture": [Page](https://www.rfc-editor.org/rfc/rfc4291) (checked: 2026-12-13)
- IETF "RFC 3810 Multicast Listener Discovery Version 2": [Page](https://www.rfc-editor.org/rfc/rfc3810) (checked: 2026-12-13)
- IANA "Service Name and Transport Protocol Port Number Registry": [Page](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml) (checked: 2026-12-13)
- Apple "Bonjour": [Page](https://developer.apple.com/bonjour/) (checked: 2026-12-13)
