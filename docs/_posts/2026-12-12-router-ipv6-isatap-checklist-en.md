---
layout: post
title: "Checklist before using or disabling ISATAP"
description: "This organizes how ISATAP works and IPv6 migration on corporate IPv4 networks, how router advertisements (RA) are handled, when to use it and what to watch out for, and how to disable and restore it on Windows."
category: network
translation_key: router-ipv6-isatap-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-isatap-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1286.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

ISATAP (Intra-Site Automatic Tunnel Addressing Protocol) is a mechanism for carrying IPv6 over a corporate IPv4 network. It is not for internet access; it treats the IPv4 network as an IPv6 link and connects devices to a router. For tunnels in general, see [the checklist before using an IPv6 tunnel connection](/sns-affiliate-loop/en/2026/12/12/router-ipv6-tunnel-checklist/); for network safety settings, [the checklist to confirm before introducing home network security settings](/sns-affiliate-loop/en/2026/12/12/home-network-security-checklist/).

## What is ISATAP

Specified as Informational in RFC 5214, it connects dual-stack nodes across an IPv4 network. It regards the IPv4 network as the link layer and forwards IPv6 packets encapsulated in IPv4 (protocol number 41). It works even with private IPv4, unlike fixed tunnels such as 6in4 that require a public IPv4 address.

## How IPv6 migration works on a corporate IPv4 network

An ISATAP address embeds the IPv4 address in the lower 64 bits, and the interface identifier becomes `0000:5EFE:w.x.y.z` (private IPv4) or `0200:5EFE:w.x.y.z` (globally unique IPv4) (RFC 5214).

A device learns the ISATAP router's IPv4 address from the potential router list (PRL). The PRL comes from manual configuration, a DNS name (conventionally `isatap.example.com`), a DHCPv4 vendor-specific option and so on. The device sends a router solicitation (RS) directly to each address and autoconfigures its address from the prefix in the router advertisement (RA) it gets back.

## How router advertisements are handled

Ordinary RAs are multicast within the link, but an ISATAP link is an NBMA (non-broadcast multiple access) network spread across the whole IPv4 network, so multicast can't be used (RFC 5214). RAs are therefore sent directly (unicast) to the soliciting device, and the device checks whether the source is a link-local ISATAP address embedding the IPv4 address from the PRL. The PRL is "the list of routers you trust," and if it is rewritten, devices accept a fake router. RA items are organized in [the checklist for checking IPv6 router advertisements (RA)](/sns-affiliate-loop/en/2026/12/12/router-ipv6-radvd-checklist/), and reception restrictions on the switch side in [the checklist for checking the router's IPv6 RA Guard settings](/sns-affiliate-loop/en/2026/12/12/router-ipv6-ra-guard-checklist/).

## When to use it and precautions

It fits gradual migration to IPv6-capable internal services or management systems on a corporate IPv4 network that can't carry IPv6 directly, or a test environment. It is not suited for internet IPv6 access.

- Because the link spans the whole site, do IPv4 ingress filtering and protocol 41 filtering at the boundary (RFC 5214).
- Protect the PRL's DNS and settings, and don't leave old entries around.
- Encapsulation effectively reduces the MTU, so check whether large packets cause problems.
- On Windows, both ISATAP and Teredo are disabled by default (Microsoft). Don't enable them unless there is a legitimate router.

## Checks before you start

| Item to check | What to confirm |
| --- | --- |
| Purpose | Which internal IPv6 service, from which devices? |
| Router | The ISATAP router's IPv4 address, the PRL DNS name, and its administrator |
| Prefix | The prefix, lifetime and default route advertised in RA |
| IPv4 state | Fixed or DHCP, private or global (the identifier form changes) |
| Boundary defense | Protocol 41 traversal restrictions, IPv4 ingress filtering, unneeded outbound connections |
| Current values and rollback | `netsh interface isatap show state`, router settings, registry or group policy values, and the original state |

## How to disable it (Windows)

Check the state.

```powershell
netsh interface isatap show state
netsh interface isatap show router
```

To disable it, run the following.

```powershell
netsh interface isatap set state disabled
```

To stop it via overall policy, use Group Policy under "Computer Configuration > Administrative Templates > Network > TCP/IP Settings > IPv6 Transition Technologies" and set "ISATAP State" to "Disabled." The registry `DisabledComponents` (`Tcpip6\Parameters`) also has a bit for ISATAP, but the meaning of the numbers can change with the OS version, so check Microsoft's table and record the value before changing it. Microsoft does not recommend disabling IPv6 itself or unbinding it from adapters. Stop only ISATAP. Confirm the result in the isatap tunnel adapter shown by `ipconfig /all`, `netsh interface ipv6 show interfaces`, and IPv4 web browsing.

## How to roll back

1. Run `netsh interface isatap set state default` (`enabled` if it was originally enabled). If you changed group policy or the registry, restore the original values and reboot.
2. Restore the router settings: `netsh interface isatap set router <name> state=enabled` (`<name>` is the name shown by `show router`).
3. Reconnect Wi-Fi or wired, and check reachability to the internal IPv6 address and name resolution with `ipconfig /all` and `ping -6`.
4. Check that IPv4 has not broken: web browsing, mail, VPN and so on.
5. If it doesn't come back, reboot in the order of the router, ONT and device, and keep a record of the changes.

## Summary

- ISATAP is an internal tunnel that uses an IPv4 network as an IPv6 link, not for internet access
- IPv4 is embedded in the address; the device finds the router via the PRL and receives RAs directly
- Protect the PRL and protocol 41 filtering at the boundary, and check the MTU and impact on IPv4
- Windows has it disabled by default. Before enabling or disabling, record the current values and rollback

## References

- IETF "RFC 5214: Intra-Site Automatic Tunnel Addressing Protocol (ISATAP)": [Page](https://datatracker.ietf.org/doc/html/rfc5214) (checked: 2026-12-13)
- IETF "RFC 4861: Neighbor Discovery for IP version 6 (IPv6)": [Page](https://datatracker.ietf.org/doc/html/rfc4861) (checked: 2026-12-13)
- Microsoft Learn "Configure IPv6 for advanced users - Windows Server": [Page](https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/configure-ipv6-in-windows) (checked: 2026-12-13)
- Microsoft Learn "netsh interface": [Page](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/netsh-interface) (checked: 2026-12-13)
