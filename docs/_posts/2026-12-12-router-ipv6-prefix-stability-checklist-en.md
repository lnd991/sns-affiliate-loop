---
layout: post
title: "Pre-check checklist for IPv6 prefixes changing or not changing"
description: "Causes of IPv6 prefix changes, PD lifetimes, how to think about pinning it, how to check for changes, and how to revert."
category: network
translation_key: router-ipv6-prefix-stability-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-prefix-stability-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1327.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When your home IPv6 address changes on every restart, or conversely stays the same forever, it becomes hard to tell "which is normal." Here we go through how addresses are assigned, why they change, how to think about pinning them, and how to check and revert, in order. [The IPv6 prefix delegation (PD) checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-prefix-delegation-checklist/) covers configuring PD, [the IPv6 RA lifetime checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-ra-lifetime-checklist/) covers RA lifetimes, and [the router IPv6 settings checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-settings-checklist/) covers IPv6 settings overall.

## Where the prefix comes from

The IPv6 global prefix is handed to the router by the line operator via DHCPv6-PD (prefix delegation). The router splits the received range into /64 per LAN and distributes it to hosts with router advertisements (RA). The upper half of the host address depends on the "lease" between the operator and the router, and is not something you can freely choose.

## Why it changes

| Trigger | What happens |
| --- | --- |
| Router or ONU restart or replacement | The same prefix may come back, or a different one |
| Change of the PD requested length | Changing from /56 to /60, etc., changes the assigned range itself |
| Change of the router's MAC or DUID | A changed DHCPv6 identifier can mean a different lease |
| Adding a downstream router | The downstream requests further PD, changing assignments below it |
| Operator maintenance or contract change | Can change for the operator's reasons |

Even a prefix lasting a long time is not a "guarantee"; the same lease is merely being returned. Whether fixed prefixes are offered and at what price differ by operator, so check the customer guidance (not verified here).

## PD lifetimes

PD leases also have preferred and valid lifetimes, like RA (RFC 8415). When the valid lifetime expires, that prefix can no longer be used. If the RA lifetime is long, hosts keep old addresses even after the prefix changes. Note also that shortening the valid lifetime of an in-use address to under 2 hours is ignored by unauthenticated RAs (the 2-hour rule in RFC 4862).

## How to think about pinning it

- **Pin everything**: Check whether the operator offers a fixed prefix, or whether the router has a prefix-retention setting (availability, pricing and specs need checking).
- **Do not change identifiers or the requested length**: Before replacement or reset, note the DUID, MAC and lease information, and change the requested length only one step at a time.
- **Keep the inside stable**: Use ULA (RFC 4193) alongside for device registration and NAS, and track the outside with DNS AAAA records.
- **Operate by name**: Base port forwarding, VPN and access restrictions on hostnames or DDNS rather than fixed addresses.
- **Limit NPTv6 to specific uses**: It can absorb outside changes while the inside stays fixed (RFC 6296), but it needs a supported model and not every application works.

## How to check

1. On the router's status screen, note the WAN-side delegated prefix and lease expiry.
2. On a PC run `ip -6 addr show` (Windows `ipconfig /all`, macOS `ifconfig`) and note the upper half of the global address.
3. Compare the values before and after a restart, and after some time has passed.
4. Check the default route with `ip -6 route show default`, and the RA prefix and lifetimes with `radvdump` or Wireshark (`icmpv6.type == 134`).
5. Cross-check whether DNS AAAA records, port forwarding or VPN still point at the old prefix.

## How to revert

Before changes, note the prefix, requested length, lifetimes, DUID and affected device settings screen by screen. Change one thing at a time, and on a problem restore the original and restart. Hosts keep old lifetimes, so reconnect Wi-Fi or Ethernet before rechecking. Isolating in the order router, ONU, host makes it easier to narrow the cause.

## Summary

- The prefix is a PD lease from the operator, with no guarantee that it stays the same.
- The main causes of change are restarts, requested length, DUID, downstream routers and operator circumstances.
- To pin it, check whether the operator offers one, avoid changing the DUID or requested length, and stabilize names and internal addresses with DNS or ULA.
- Record the values before changes, compare before and after, and reconnect hosts before reverting.

## References

- IETF "RFC 8415: Dynamic Host Configuration Protocol for IPv6 (DHCPv6)": [Page](https://datatracker.ietf.org/doc/html/rfc8415) (checked: 2026-12-13)
- IETF "RFC 4862: IPv6 Stateless Address Autoconfiguration": [Page](https://datatracker.ietf.org/doc/html/rfc4862) (checked: 2026-12-13)
- IETF "RFC 4861: Neighbor Discovery for IP version 6 (IPv6)": [Page](https://datatracker.ietf.org/doc/html/rfc4861) (checked: 2026-12-13)
- IETF "RFC 4193: Unique Local IPv6 Unicast Addresses": [Page](https://datatracker.ietf.org/doc/html/rfc4193) (checked: 2026-12-13)
- IETF "RFC 6296: IPv6-to-IPv6 Network Prefix Translation": [Page](https://datatracker.ietf.org/doc/html/rfc6296) (checked: 2026-12-13)
