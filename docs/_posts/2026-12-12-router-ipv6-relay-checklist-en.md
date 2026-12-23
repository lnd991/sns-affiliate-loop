---
layout: post
title: "Checklist before configuring a DHCPv6 relay"
description: "The role of the DHCPv6 relay, setups with a separate server, interface specification, option handling, cautions with two devices, and how to revert."
category: network
translation_key: router-ipv6-relay-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-relay-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1322.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

When hosts and the DHCPv6 server are on different networks, a relay forwards between them. Misconfiguration can mean hosts get no address, or get an address from another subnet. The basics are covered in [the DHCPv6 checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-dhcpv6-checklist/).

## Role of the relay

The client sends to `ff02::1:2`, and if no server is on the same link, the relay wraps it in Relay-forward and forwards it. The server returns Relay-reply. The relay does not alter the contents; it only adds its own level of encapsulation and options. hop-count increases by 1 per hop, and per RFC 8415 packets exceeding the limit of 8 are discarded.

## Setup with a separate server

Draw a diagram of which device is the server and which is the relay. Check the server's address and route, the interfaces on both sides, the link-address, pool alignment, and allowance of UDP 547. The link-address is the GUA or ULA of the client-side link, and the server uses it to decide where to assign. 0 is ignored, so a mistake keeps the pool from matching.

## Specifying interfaces

Separate downstream (client side) and upstream (server side), and put the downstream link address in link-address. When there are multiple downstream links and the return path cannot be determined, use the Interface-ID option to identify the receiving interface. Item names differ by model, so note the names and current values.

## Option handling

| Option | Role and caution |
| --- | --- |
| Relay Message (9) | Wraps the original message. Do not alter the contents |
| Interface-ID (18) | Identifies the receiving interface. Keep it stable as an opaque value; the server returns it as-is |
| Remote-ID (37) | Identifies the subscriber/line. Do not use it to decide the return path |
| Preference (7) | Priority of Advertise. Affects selection between two servers |

## When two devices are running

With two servers, check for overlapping pools. If the same range is managed separately, the same address may be assigned to different hosts. Advertise is chosen by Preference. RFC 8415 has no synchronization procedure, so you need a design such as splitting pools or priorities, or stopping one.

With two relays, both forward and Relay-forward gets duplicated. If one link-address is wrong, addresses from another subnet are assigned. In serial connections hop-count grows, so watch for looped wiring.

## How to revert

Before changes, note the link-address, interface names, options, pool and Preference, and change one thing at a time. Hosts keep old information for the rest of its lifetime, so reconnect or restart, and on Windows also try `ipconfig /release6` and `/renew6`. Restart in the order server, relay, host. If it is not fixed, inspect Relay-forward and Relay-reply, hop-count and link-address in a packet capture.

Related articles you can also check: [the checklist before enabling DHCPv6 Rapid Commit](/sns-affiliate-loop/en/2026/12/12/router-ipv6-rapid-commit-checklist/), and [the pre-check checklist when DHCPv6 responses are slow](/sns-affiliate-loop/en/2026/12/12/router-ipv6-dhcpv6-rapid-checklist/).

## Summary

- The relay adds encapsulation without altering contents. The hop-count limit is 8
- link-address is the client-side link. Align the pool and subnet
- In two-device setups, watch for pool overlap, duplicate forwarding and wrong link-address

## References

- IETF "RFC 8415: Dynamic Host Configuration Protocol for IPv6 (DHCPv6)": [Page](https://www.rfc-editor.org/rfc/rfc8415.html) (checked: 2026-12-13)
- IETF "RFC 4649: Dynamic Host Configuration Protocol for IPv6 (DHCPv6) Relay Agent Remote-ID Option": [Page](https://www.rfc-editor.org/rfc/rfc4649.html) (checked: 2026-12-13)
- IETF "RFC 6221: Lightweight DHCPv6 Relay Agent": [Page](https://www.rfc-editor.org/rfc/rfc6221.html) (checked: 2026-12-13)
