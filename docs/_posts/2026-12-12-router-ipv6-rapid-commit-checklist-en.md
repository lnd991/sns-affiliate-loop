---
layout: post
title: "Checklist before enabling DHCPv6 Rapid Commit"
description: "A checklist covering the role of DHCPv6 Rapid Commit, how it differs from the usual 4-message exchange, support on both server and client, verifying after enabling, isolation on problems, and how to revert."
category: network
translation_key: router-ipv6-rapid-commit-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-rapid-commit-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1270.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

DHCPv6 Rapid Commit is a candidate when you want to finish distributing IPv6 addresses quickly. But it is a feature that shortens the message exchange; it does not solve problems like not getting an address or DNS not arriving. Reading [the DHCPv6 checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-dhcpv6-checklist/), [the DHCP lease time checks](/sns-affiliate-loop/en/2026/12/12/router-dhcp-lease-time-checklist/), and [the home network troubleshooting checklist](/sns-affiliate-loop/en/2026/12/12/home-network-troubleshooting-checklist/) together will make this easier to organize.

## What is Rapid Commit

Normal DHCPv6 settles an address with four messages: the host sends Solicit ("give me candidates"), the server returns candidates with Advertise, the host picks one with Request, and the server confirms with Reply.

With Rapid Commit, when the host includes the Rapid Commit option in Solicit, a supporting server can skip Advertise and Request and return Reply directly. The result completes in two messages, Solicit and Reply. What is distributed (address, DNS, etc.) is the same as the normal exchange; what changes is the procedure and wait time until confirmation.

## Server and client support

| Check item | What to confirm |
| --- | --- |
| Server support | Whether the router or DHCPv6 server implements Rapid Commit and can enable it in settings |
| Client support | Whether the host OS or DHCP client can send and receive Rapid Commit |
| Combination | With only one side supporting it, you do not get 2 messages and fall back to the usual 4 |
| Multiple servers | With several DHCPv6 servers on the same LAN, unused assignments may remain |
| Current values | Enabled/disabled on both server and client, and the pre-change values |

The server should not reply in two messages on its own when the host did not request Rapid Commit. Nor should the host treat a Reply it did not request as Rapid Commit. Support differs by OS and device generation, so do not judge by the settings screen label alone; record the actual traffic and check.

## Checks before enabling

1. Note the Rapid Commit item name and current value in the admin screen or server settings (labels differ by model, such as "Rapid Commit" or "fast commit").
2. Record, per target host, whether IPv6 addresses and DNS are currently obtained.
3. Change only one setting at a time. Do not change the DHCPv6 mode or RA flags at the same time.
4. Have the server logs accessible so you can compare before and after.
5. Decide the revert steps (restore settings, reconnect hosts, temporarily disable IPv6).

## Isolating problems

- Host gets no address: check not only Rapid Commit but the DHCPv6 server's operation, exhaustion of the pool, and the RA M/O flags.
- Only DNS missing: the address may come from SLAAC. Look separately at what DHCPv6 distributes and what RA distributes.
- Not two messages: use a packet capture (display DHCPv6 in Wireshark, etc.) to check whether the Rapid Commit option is in the Solicit and in the Reply.
- Behavior differs by host: try separately Wi-Fi and wired, PC and smartphone, IoT devices, and record each result.
- Basic isolation: disable Rapid Commit and see whether the normal 4 messages work. If they do, the issue is on the Rapid Commit side; if not, it is DHCPv6 or IPv6 as a whole.

Check address and DNS acquisition with `ipconfig /all` on Windows, `ifconfig` and `scutil --dns` on macOS, and `ip -6 addr` and `resolvectl status` on Linux.

## How to revert

Record the pre-change values, and first disable Rapid Commit on the server side. If hosts have a setting, revert that too, then reconnect Wi-Fi or restart. On Windows also try `ipconfig /release6` and `ipconfig /renew6`. Restart in the order ONT, router, host, and confirm IPv6 communication and DNS are back to normal.

## Summary

- Rapid Commit shortens the DHCPv6 exchange from 4 messages to 2; what is distributed does not change.
- It works only when both server and client support it and the host requests it.
- Before enabling, note current values and how to revert; on problems, disable it and compare whether the normal exchange works.

## References

- IETF "RFC 8415: Dynamic Host Configuration Protocol for IPv6 (DHCPv6)": [Page](https://datatracker.ietf.org/doc/html/rfc8415) (checked: 2026-12-13)
