---
layout: post
title: "Checklist before enabling IPv4/IPv6 dual stack"
description: "This covers how to know whether IPv4 or IPv6 is used in a dual-stack environment, how Happy Eyeballs behaves, how to isolate when only one side fails, confirmation commands, and how to roll back."
category: network
translation_key: router-ipv6-dual-stack-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-dual-stack-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1334.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

Being able to use IPv4 and IPv6 at the same time is called "dual stack." When your home line supports IPv6, PCs and smartphones usually hold both addresses. But having both doesn't always mean stability: when only one side fails, you get the confusing symptom of "some sites connect, others don't." For IPv6 itself, see [the checklist before changing IPv6 settings on your router](/sns-affiliate-loop/en/2026/12/12/router-ipv6-settings-checklist/); for name resolution, [the checklist before changing IPv6 DNS settings on your router](/sns-affiliate-loop/en/2026/12/12/router-ipv6-dns-checklist/); and for general isolation, [the home network troubleshooting checklist](/sns-affiliate-loop/en/2026/12/12/home-network-troubleshooting-checklist/).

## Checks before you start

| Item to check | What to confirm |
| --- | --- |
| Meaning of dual stack | One device holds both IPv4 and IPv6 addresses and can communicate over both paths. Confirm that IPv4 works and that IPv6 works separately |
| How priority is decided | The OS has a mechanism to reorder name resolution results (address selection from RFC 6724), and by default global IPv6 tends to be preferred over IPv4. Not every app follows that order |
| Happy Eyeballs | Browsers and the like try IPv6 and IPv4 connections in parallel with a slight delay and use whichever succeeds first (RFC 8305). It is a safeguard for when one side is slow or fails, and the wait differs by app |
| Signs that only one side fails | Symptoms such as only some sites being slow or not opening, IPv6 test pages passing but apps failing, or conversely only IPv4 failing |
| Recording the current state | Device IPv4/IPv6 addresses, default gateway, DNS, the router's WAN-side state, and screenshots of screens before the change |
| Rollback | How to disable IPv6 on the router, how to temporarily disable IPv6 on devices, the reboot order, and the original values |

Priority is not as simple as "IPv6 is faster"; it is decided by the combination of the OS's address selection rules and the app's implementation. The OS normally reorders candidates by considering reachability, scope and address type, so even on the same line, some apps use IPv4 and others IPv6.

Happy Eyeballs is a mechanism that doesn't keep waiting for an IPv6 connection but starts an IPv4 connection after a fixed time. Because of it, most browsers can still display pages when IPv6 is broken, but the wait can make things feel "slow." Apps with their own implementation, such as non-browser apps and VPNs, may lack this mechanism and wait for the IPv6 failure as it is.

## Isolating when only one side fails

1. Check name resolution first. Use `nslookup -type=A example.com` and `nslookup -type=AAAA example.com` (on macOS/Linux `dig example.com A` / `dig example.com AAAA`) to see whether both IPv4 and IPv6 addresses come back. If only AAAA comes back and there is no route, only the IPv6 side fails.
2. Test the paths separately. Specify the protocol and compare, as in `ping -4` and `ping -6`, or `curl -4 https://example.com` and `curl -6 https://example.com`.
3. Look at the device's addresses and gateway. On Windows use `ipconfig /all` and `netsh interface ipv6 show route`; on macOS/Linux use `ip addr` and `ip -6 route`, and confirm there is an IPv6 address and a default route.
4. Use an IPv6 test page to see whether the device can communicate over IPv6. Also check that the displayed IPv6 address matches the device's.
5. If in doubt, temporarily disable IPv6 only on the device and see whether the symptom disappears. If it does, suspect the IPv6 path; if not, suspect the IPv4 side, the app, or DNS.
6. Review the router's firewall, MTU and IPv6 passthrough settings. Change only one thing at a time.

## Rollback and confirmation

- Save the values and screens before the change, and decide both procedures: disabling IPv6 on the router and disabling it only on the device.
- After rolling back, reboot the router and confirm that IPv4 can reach ordinary sites and the services you use for work (mail, VPN, meetings).
- If you enable it again, test IPv4-only and IPv6-only communication in the enabled state, and check for slow sites at different times of day.

## Summary

- With dual stack, check IPv4 and IPv6 separately. Priority is decided by OS address selection and app implementation
- Happy Eyeballs can hide failures, so isolate slowness by specifying the protocol
- Record the values before the change and the rollback procedure, and check A/AAAA name resolution, routes, test pages and per-app communication in order

## References

- RFC 6724 "Default Address Selection for Internet Protocol Version 6 (IPv6)": [Page](https://www.rfc-editor.org/rfc/rfc6724) (checked: 2026-12-13)
- RFC 8305 "Happy Eyeballs Version 2: Better Connectivity Using Concurrency": [Page](https://www.rfc-editor.org/rfc/rfc8305) (checked: 2026-12-13)
- IETF "RFC 8200: Internet Protocol, Version 6 (IPv6) Specification": [Page](https://www.rfc-editor.org/rfc/rfc8200.txt) (checked: 2026-12-13)
