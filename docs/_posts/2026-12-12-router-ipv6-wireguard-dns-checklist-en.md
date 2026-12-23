---
layout: post
title: "Checks before changing DNS settings when connecting via WireGuard"
description: "Before connecting with WireGuard: where DNS is specified, whether it goes through the tunnel, how to check for leaks, how to use home DNS and external DNS differently, and how to revert."
category: network
translation_key: router-ipv6-wireguard-dns-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-wireguard-dns-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1128.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When connecting to a home or office network with WireGuard, DNS settings affect not only "whether it connects" but "where name resolution happens." Even with the tunnel up, DNS queries escaping outside mean you cannot resolve internal or home device names, or you use a resolver other than intended. Connection checks are covered by [the WireGuard over IPv6 checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-wireguard-checklist/), and the purpose and revert steps for switching DNS by [the router DNS settings checklist](/sns-affiliate-loop/en/2026/12/12/router-dns-settings-checklist/). Here we focus on how to verify DNS before and after connecting.

## Check items before starting

Before rewriting settings, check the following in order. Screen and item names differ by router and OS, so map them to what your manual shows.

| Check item | What to confirm |
| --- | --- |
| How DNS is specified | Whether in the DNS field of the config file or on the host OS, and whether the client you use honors that field |
| Route to the DNS server | Whether the DNS server address is included in AllowedIPs and goes through the tunnel |
| Home DNS vs external DNS | Whether you need to resolve internal device names, or prioritize filtering and privacy |
| How to check for leaks | Whether you can compare the DNS server values before and after connecting with the resolver shown by a leak test |
| Verifying name resolution | Whether both external and internal names resolve, and whether IPv6 DNS is taking precedence |
| How to revert | Whether the original DNS values, a copy of the config file, and how to clear the DNS cache are ready |

DNS can be specified in the DNS field of the WireGuard config file or on the host OS. The DNS field is applied automatically by clients that support it, but it does not work the same in every environment, so check the actual values after connecting. Also, if the DNS server address is outside AllowedIPs, queries go outside the tunnel as usual, leaving only name resolution leaked while connected.

Home DNS is advantageous for resolving internal device names such as NAS and printers. On the other hand, it becomes unusable when the tunnel is down, so decide whether to use external DNS alongside or use it only while connected. External DNS more easily gives the same filtering or answers from anywhere, but cannot resolve internal names.

## Checking after installation

After connecting, display the DNS values on the host and confirm they are the intended server. See the current resolver with `ipconfig /all` on Windows, `scutil --dns` on macOS, and `resolvectl status` on Linux. Next run `nslookup example.com` and check whether the server shown is the configured DNS. To ask a specific server directly, specify it as in `nslookup example.com <DNS server address>`.

For internal names, actually resolve the names of home or office devices. If only external names resolve and internal ones do not, suspect that the DNS server does not go through the tunnel or that the search domain is missing. Checking on a browser DNS leak test page that the displayed resolver IP and location are as expected makes IPv6-based leaks easier to notice. If an IPv6 DNS address reaches the host from router advertisements (RA), it may take precedence when the tunnel is IPv4-centric.

To revert, disconnect the tunnel first and restore the original DNS values you noted. Then clear the cache: `ipconfig /flushdns` on Windows, `sudo dscacheutil -flushcache` and `sudo killall -HUP mDNSResponder` on macOS, `sudo resolvectl flush-caches` on Linux, and confirm with `nslookup` that the original server is used again.

## Summary

- Before changing, decide where DNS is specified, its relationship with AllowedIPs, the roles of home and external DNS, and how to revert
- After connecting, check in order the host's DNS values, the server shown by `nslookup`, internal name resolution, and a leak test
- Watch whether IPv6 DNS is taking precedence, and when reverting, restore the original values before clearing the cache

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the proper introduction and implementation of telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
