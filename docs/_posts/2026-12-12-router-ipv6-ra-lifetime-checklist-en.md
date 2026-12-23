---
layout: post
title: "Checklist before changing IPv6 RA lifetimes"
description: "The meaning of Router Lifetime and Valid/Preferred Lifetime in IPv6 router advertisements (RA), the effects of too short or too long values, how hosts reflect them, check commands, and how to revert."
category: network
translation_key: router-ipv6-ra-lifetime-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-ra-lifetime-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1266.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

IPv6 router advertisements (RA) contain several "lifetimes." Changing them changes at once how long the addresses and default router of smartphones and work PCs remain valid. [The RA checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-radvd-checklist/) covers RA items overall, and [the SLAAC checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-slaac-checklist/) covers automatic address generation.

## Check items before starting

| Check item | What to confirm |
| --- | --- |
| Router Lifetime | Current value. Seconds for which it may be used as a default router. Is it not 0? |
| Valid Lifetime | Validity period of the prefix. When it expires, addresses become invalid |
| Preferred Lifetime | Period during which an address can be used for new communication. Is it at or below Valid? |
| RA send interval | MaxRtrAdvInterval. Its relationship in size to Router Lifetime |
| Affected hosts | How PCs, smartphones and IoT devices interpret the lifetimes |
| Where settings live and how to revert | Pre-change values, defaults, provider-recommended values, host renewal steps |

## What the three lifetimes mean

**Router Lifetime** is how long that router is used as the default router. In RFC 4861, 0 means "do not use as a default router," and the sender's value must be 0 or "at least MaxRtrAdvInterval and at most 9000 seconds." The default is three times the send interval (1800 seconds for a 600-second interval). This is separate from prefix lifetimes.

**Valid Lifetime** is how long the address remains valid, and **Preferred Lifetime** is how long it can be used for new communication. When Preferred expires, the address becomes "deprecated": existing connections can continue but new ones rarely use it. When Valid expires, it becomes invalid and communication on that address fails. Advertisements where Preferred exceeds Valid are ignored by hosts, so always keep Preferred at or below Valid.

Hosts have a **2-hour rule**. Shortening the Valid Lifetime of an in-use prefix below 2 hours is ignored by unauthenticated RAs (RFC 4862). Know this before trying to shorten it. Preferred has no such restriction, so shortening it deprecates the address immediately.

## Effects of too short or too long

Too short and addresses change frequently, breaking connections as they go from deprecated to invalid. DNS, access restrictions and log correlation break down too, and RA processing increases. If Router Lifetime is shorter than the send interval, the default route flaps and communication becomes unstable.

Too long and old addresses remain after a provider or prefix change, and hosts keep using the old path. A long Router Lifetime also leaves an old default route even when the router goes down. Normally use the router's automatic calculation or the provider-recommended values, and shorten only when isolating a problem.

## Renewing host addresses

RAs arrive periodically and lifetimes reset on each receipt. After a settings change, hosts keep the old information for the rest of its lifetime. To apply it sooner, reconnect Wi-Fi or Ethernet. Options include `ipconfig /release6` and `/renew6` on Windows, or `ip -6 addr flush dev <interface>` on Linux, but existing connections will drop.

## How to check

1. Note Router Lifetime, Valid/Preferred and the send interval in the router's admin screen.
2. On Linux, look at `ip -6 addr show` (valid_lft, preferred_lft, deprecated indication) and `ip -6 route show default`.
3. On Windows, use `ipconfig /all`, `netsh interface ipv6 show addresses` and `netsh interface ipv6 show route` (output differs by OS version).
4. On macOS, check with `ifconfig` (pltime, vltime) and `netstat -rn -f inet6`.
5. See the RA contents with `radvdump` or `rdisc6` on Linux, or Wireshark `icmpv6.type == 134`.
6. Check communication separately over Wi-Fi and wired, and on PC and smartphone.

## How to revert

Before changes, note the original values, defaults, provider-recommended values and the host renewal steps. Change one thing at a time and restore the original on problems. Even after reverting, hosts keep old lifetimes, so reconnect or restart, and check in the order router, ONT, host. Finally confirm communication is back with the original values.

## Summary

- Router Lifetime is the default router's lifetime; Valid/Preferred are address lifetimes. The meanings differ.
- Preferred expiry means deprecated; Valid expiry means no communication. When shortening Valid, mind the 2-hour rule.
- Too short causes disconnects and instability; too long leaves stale information.
- Record pre-change values and how to revert, check per host, then restore.

## References

- IETF "RFC 4861: Neighbor Discovery for IP version 6 (IPv6)": [Page](https://datatracker.ietf.org/doc/html/rfc4861) (checked: 2026-12-13)
- IETF "RFC 4862: IPv6 Stateless Address Autoconfiguration": [Page](https://datatracker.ietf.org/doc/html/rfc4862) (checked: 2026-12-13)
- Debian Manpages "radvd.conf(5)": [Page](https://manpages.debian.org/bookworm/radvd/radvd.conf.5.en.html) (checked: 2026-12-13)
