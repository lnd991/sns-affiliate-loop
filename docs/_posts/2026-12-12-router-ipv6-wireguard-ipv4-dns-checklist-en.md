---
layout: post
title: "Checks before using IPv4 DNS over WireGuard in an IPv6-preferring environment"
description: "On a host where IPv6 is preferred, when using an IPv4 DNS inside the WireGuard tunnel: steps to check in order precedence, where DNS is specified, leaks, name resolution and how to revert."
category: network
translation_key: router-ipv6-wireguard-ipv4-dns-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-wireguard-ipv4-dns-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1179.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

On IPv6-capable lines, hosts tend to prefer IPv6 for name resolution results and DNS server selection. If you connect to WireGuard there and try to use an IPv4 DNS inside the tunnel, queries may flow to the IPv6 DNS distributed by router advertisements (RA) instead of the DNS you configured. [The WireGuard DNS settings checks](/sns-affiliate-loop/en/2026/12/12/router-ipv6-wireguard-dns-checklist/) cover switching DNS in general, and [the router DNS settings checklist](/sns-affiliate-loop/en/2026/12/12/router-dns-settings-checklist/) covers reviewing values on the router side. Here we focus on environments where IPv6 and IPv4 are mixed, and organize what to look at before and after the work.

## Check items before starting

| Check item | What to confirm |
| --- | --- |
| Host precedence | Whether the setup returns IPv6 addresses first in name resolution, and whether IPv6 DNS is distributed via RA or DHCPv6 |
| Where DNS is specified | Whether in the WireGuard config DNS field or on the OS, and whether different values are set in both |
| Tunnel scope | Whether the IPv4 DNS address used is included in AllowedIPs and goes through the tunnel |
| How to check for leaks | Whether comparing resolver displays before and after connecting shows no IPv6 resolver |
| Verifying name resolution | Whether external A and AAAA records and internal device names each resolve |
| How to revert | Whether the original DNS values, IPv6-side settings and how to clear the DNS cache were noted |

Host precedence is about how the OS chooses among multiple destinations or DNS servers. When a DNS server with an IPv6 address exists on the same network, it may be used even if IPv4 DNS is specified. First list the current resolvers and check whether IPv6 entries remain. On Windows use `Get-DnsClientServerAddress`, on macOS `scutil --dns`, on Linux `resolvectl status`.

DNS can be specified in the DNS field of the WireGuard config or on the OS. The DNS field is applied on connection by supported clients, but it does not behave the same everywhere. Setting different values in both makes it unclear which is in effect, so settle on one before checking.

Tunnel scope is whether the IPv4 DNS address is in AllowedIPs. IPv6 DNS is often outside the tunnel, and that is the entry point for leaks. Decide first whether to stop IPv6 entirely or pin only DNS to IPv4.

## Checking after connecting

1. Right after connecting, list the DNS servers the host is using and check whether IPv6 entries remain.
2. Use `nslookup example.com` to see whether the responding server is the intended IPv4 DNS. Also ask directly as in `nslookup example.com <IPv4 DNS address>` and compare whether a response comes back.
3. Resolve both A and AAAA for external names, and check that only AAAA is not being resolved via an unexpected path.
4. Resolve internal device names and see whether home or office names resolve. If not, also suspect a missing search domain.
5. On a browser DNS leak test, check that the displayed resolver IP and location do not include IPv6.
6. On problems, disconnect the tunnel, restore the noted original values, and clear the cache: `ipconfig /flushdns` on Windows, `sudo dscacheutil -flushcache` and `sudo killall -HUP mDNSResponder` on macOS, `sudo resolvectl flush-caches` on Linux. Confirm with `nslookup` that the original server is used again.

During isolation, change only one item at a time. If it is fixed only when IPv6 DNS is disabled, suspect precedence or a leak; if it resolves only when IPv4 DNS is specified directly, suspect the tunnel route or AllowedIPs.

## Summary

- Before working, check host precedence, where DNS is specified, AllowedIPs and how to revert
- After connecting, check in order the resolver list, the `nslookup` responder, A and AAAA, internal names, and a leak test
- If IPv6 DNS remains, suspect precedence or a leak; when rolling back, restore the original values before clearing the cache

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the proper introduction and implementation of telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
