---
layout: post
title: "Checklist before changing router IPv6 settings"
description: "Before touching the router's IPv6 settings: purpose, contract-side support, configuration method, devices used, firewall, and how to revert."
category: network
translation_key: router-ipv6-settings-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-settings-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-829.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

IPv6 does not become comfortable automatically just because you "support" it; it works only when the contract's method, the router settings and host support all line up. Deciding the purpose and how to revert before changing settings makes isolation easier when something stops connecting. [The IPv6 connection checklist](/sns-affiliate-loop/en/2026/12/12/ipv6-connection-checklist/) covers how to verify that you are actually communicating over IPv6, [the router admin settings checklist](/sns-affiliate-loop/en/2026/12/12/router-admin-settings-checklist/) covers basic admin screen review, and [the home network security checklist](/sns-affiliate-loop/en/2026/12/12/home-network-security-checklist/) covers overall safety settings.

## Check items before starting

| Check item | What to confirm |
| --- | --- |
| Purpose | Why enable it: speed, using a specific service, access from outside? If there is no purpose, you can keep the current settings |
| Contract-side support | Whether the provider supports IPoE (IPv6), whether an IPv6 option must be applied for, and whether other equipment such as Hikari Denwa sits in between |
| Difference in configuration methods | Whether to use IPoE or PPPoE, IPv6 passthrough or router function, and how DHCPv6-PD and RA are handled |
| Devices used | The router model and firmware, the ONU, and whether PCs, smartphones, game consoles and other connected hosts support IPv6 |
| Firewall settings | Whether the IPv6 firewall is enabled, whether hosts are protected during passthrough, and whether anything beyond the truly needed ports is open |
| How to revert | Whether you noted the pre-change values and screenshots, PPPoE login information, a settings backup, and the restore steps |

Decide the purpose first. If there is a concrete problem such as video meetings, gaming or NAS access, check whether that service improves over IPv6. With a vague purpose, you cannot judge the effect after changing settings.

Check contract-side support in the provider's guidance or the contract. IPv6 is sometimes optional, and without applying for it no router change will make it work. If Hikari Denwa or rented equipment from another company sits in between, clarify where the connection is terminated.

Configuration methods differ greatly between IPoE and PPPoE. IPoE connects while sharing IPv4, while PPPoE is the traditional authentication method. There are settings where the router "passes through" IPv6 and settings where it makes the IPv6 connection itself and distributes to the LAN, so check in the admin screen which one you have.

For devices used, check that the router firmware is current and that hosts can receive IPv6. If an old host is mixed in, only that device may fail to connect.

Always check the firewall, even for IPv6. With passthrough, hosts can be exposed directly to the Internet side, so make sure either the router or the host side is blocking.

How to revert matters most before starting. Take screenshots before changes, save the PPPoE ID and password and the exported settings file somewhere else, and reread the restore procedure.

## Checking after configuration

1. Check in the admin screen that an IPv6 address or prefix was obtained.
2. Use an IPv6 test page to see whether traffic actually runs over IPv6.
3. Try wired and Wi-Fi, on both a PC and a smartphone.
4. Measure speed several times at different times of day and record the changes.
5. Review whether the firewall is still enabled and no unneeded ports are visible from outside.
6. On problems, restore the original values and confirm PPPoE communication works.

If it does not connect, check in the order: router restart, firmware, provider's recommended settings. Do not change multiple items at once; trying one at a time makes the cause easier to isolate.

Related articles you can also check: [the checklist before changing DHCPv6 server settings](/sns-affiliate-loop/en/2026/12/12/router-ipv6-dhcpv6-server-checklist/), [the checklist before changing IPv6 firewall zone settings](/sns-affiliate-loop/en/2026/12/12/router-ipv6-firewall-zone-checklist/), and [the checklist before keeping router logs externally (syslog)](/sns-affiliate-loop/en/2026/12/12/router-syslog-server-checklist/).

## Summary

- Decide why you are enabling IPv6 and first check whether the contract supports IPoE
- Look at the configuration method (IPoE/PPPoE, passthrough/router function) and the firewall state in the admin screen
- Record pre-change values, a backup and restore steps, and revert and verify connectivity on problems

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the proper introduction and implementation of telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
