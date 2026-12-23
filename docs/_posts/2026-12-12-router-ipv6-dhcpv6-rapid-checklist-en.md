---
layout: post
title: "Checklist to check first when DHCPv6 responses are slow"
description: "When IPv6 addresses or DNS take a long time to arrive via DHCPv6, this checks in order the Solicit/Advertise/Request/Reply flow, how Rapid Commit differs, server-side response settings, device-side wait times, isolation steps, and how to roll back."
category: network
translation_key: router-ipv6-dhcpv6-rapid-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-dhcpv6-rapid-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1279.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When IPv6 addresses or DNS take a long time to arrive via DHCPv6, isolate the cause before changing settings. First check "how far the messages get." Overall DHCPv6 settings are organized in [the checklist before configuring DHCPv6 on your router](/sns-affiliate-loop/en/2026/12/12/router-ipv6-dhcpv6-checklist/), lease time in [the checks before changing the DHCP lease time](/sns-affiliate-loop/en/2026/12/12/router-dhcp-lease-time-checklist/), and in-home isolation in [the home network troubleshooting checklist](/sns-affiliate-loop/en/2026/12/12/home-network-troubleshooting-checklist/).

## The message flow to look at first

Normal DHCPv6 settles an address through the following four exchanges.

| Message | Direction | Role |
| --- | --- | --- |
| Solicit | Device → server | Looks for servers that can hand out configuration. Destination ff02::1:2, UDP port 546 on the device and 547 on the server |
| Advertise | Server → device | Responds as a candidate that can hand out configuration |
| Request | Device → chosen server | Decides to receive from this server and requests it |
| Reply | Server → device | Confirms and returns settings such as address and DNS |

If Advertise doesn't come back, the device keeps resending Solicit. If Reply doesn't come back, it resends Request. Renew (refresh) and Rebind happen later and are separate flows, so look separately at whether "initial acquisition is slow" or "renewal is slow."

## How Rapid Commit differs

Rapid Commit is a mechanism where, when Solicit carries an option indicating that intent, the server can skip Advertise and return Reply directly. Four messages become two, shortening the wait.

However, if the device wants it but the server doesn't support it, you fall back to the normal flow. Also, in an environment with multiple servers, the first server to respond tends to win without comparing Advertises. Besides speed, it changes which server gets chosen. Before changing settings, check whether the device requests it and whether multiple servers exist.

## Wait time on the device side

Before sending Solicit, a device may wait a random time of up to about one second (the RFC 8415 default). If there is no response, it resends with a growing wait. If the server sends an option with a maximum time, it resends within that range.

"A few seconds slow" and "still nothing after a few minutes" mean different things. The former is often within the normal range; the latter means the response isn't arriving or the server can't hand anything out. Shortening timers is a last resort; first look at where it stops.

## Response settings on the server side

- Is the DHCPv6 service enabled on the LAN-side interface? Is only WAN-side prefix acquisition running?
- Is the pool exhausted or duplicated?
- Does the current Rapid Commit value match your intent?
- Are there multiple DHCPv6 servers or relays? Are their priorities competing?
- Do the RA M/O flags contradict the DHCPv6 mode? Is M=1 while the server is stopped?
- Is UDP 546/547 or ICMPv6 (neighbor discovery, RA) blocked by the router's or device's firewall?
- Does the server log keep responses per device DUID/IAID?

## Isolation steps

1. Check whether the device's address was made from the RA prefix or came from the DHCPv6 pool. On Linux use `ip -6 addr`, on Windows `ipconfig /all`, on macOS `ifconfig`.
2. If the address comes via SLAAC and only DNS is slow, investigate it as the stateless DHCPv6 (Information-request) path.
3. Check the RA M/O flags. M=1 means addresses and O=1 means DNS and so on are to be obtained via DHCPv6.
4. Capture packets on both the device and the router. On Linux or macOS, `tcpdump -ni any 'udp port 546 or 547'` shows Solicit retransmissions, whether Advertise appears, and whether Reply answers Request.
5. Try another device, wired vs Wi-Fi, and another OS. If only one device is affected, suspect the device; if all are, suspect the server or the path.
6. Temporarily remove VPNs, guest-network isolation and security software that blocks IPv6, and compare.
7. Check whether IPv4 DHCP is working. If IPv4 is also slow, look at the physical connection or the router's overall load first.
8. Some devices, like Android, build addresses with SLAAC, and whether DHCPv6 is used differs by device.

## How to roll back

Before changing anything, record the original values of the DHCPv6 mode, pool, Rapid Commit, RA M/O flags, DNS and lease time. Change one thing at a time, and if a problem appears, revert that one. After reverting, reconnect the device's Wi-Fi or wired link and, on Windows, also try `ipconfig /release6` and `/renew6`. If needed, reboot in the order of the ONT, router and devices.

If you disable DHCPv6, don't leave the M flag at 1. Return to a state where addresses can be obtained with SLAAC, then check both IPv6 and IPv4 connectivity.

## Summary

- When it's slow, look at where Solicit/Advertise/Request/Reply stops before looking at setting values.
- Rapid Commit can shorten it to two messages, but check server support and whether multiple servers exist.
- The device's wait grows with retransmissions. Distinguish seconds from minutes, and change timers last.
- Record the values before the change, and change one thing at a time so you can roll back.

## References

- IETF "RFC 8415: Dynamic Host Configuration Protocol for IPv6 (DHCPv6)": [Page](https://datatracker.ietf.org/doc/html/rfc8415) (checked: 2026-12-13)
- IETF "RFC 4861: Neighbor Discovery for IP version 6 (IPv6)": [Page](https://datatracker.ietf.org/doc/html/rfc4861) (checked: 2026-12-13)
- IETF "RFC 4862: IPv6 Stateless Address Autoconfiguration": [Page](https://datatracker.ietf.org/doc/html/rfc4862) (checked: 2026-12-13)
