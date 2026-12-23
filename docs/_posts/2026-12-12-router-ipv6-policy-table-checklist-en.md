---
layout: post
title: "Checklist for checking the IPv6 policy table"
description: "How the source is chosen when a host has multiple IPv6 addresses, the role of the policy table and label table, display commands on Linux and Windows, when to change them, and how to save and restore the original settings."
category: network
translation_key: router-ipv6-policy-table-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-policy-table-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1064.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

When a PC has multiple IPv6 addresses, the OS picks one source for each communication and also decides the order in which destinations are tried. The basis for this selection is the policy table (destination precedence) and the label table (matching with sources). Checking first [how addresses are assigned (SLAAC)](/sns-affiliate-loop/en/2026/12/12/router-ipv6-slaac-checklist/), [the overall arrangement (home network IP planning)](/sns-affiliate-loop/en/2026/12/12/home-network-ip-planning-checklist/), and [narrowing down symptoms (home network isolation)](/sns-affiliate-loop/en/2026/12/12/home-network-troubleshooting-checklist/) makes it easier to judge whether you need to touch anything.

## Check items before starting

| Check item | What to confirm |
| --- | --- |
| Current address types | Whether global, temporary (privacy), ULA, deprecated and link-local addresses are mixed together |
| Policy table defaults | Whether the destination precedence has been changed |
| Label table defaults | Whether the labels matching sources and destinations have been changed |
| Source actually used | Which address became the source on active connections |
| Whether a change is warranted | Whether the problem is one the tables should solve, such as VPN, multihoming, or ULA coexisting with global |
| Backup and how to revert | Whether the pre-change output and config files are saved, and the revert steps decided |

The policy table is a table that orders which destination address to try first when the same hostname has several. The label table is the classification used when evaluating destination-source combinations: for a destination with a given label, a source with the same label is preferred. By default a global destination gets a global source and a ULA destination gets a ULA source, and temporary addresses are preferred under certain conditions. Easily confused is `ip -6 rule`, which is a routing policy that changes routes by source, and is a different thing from the RFC 6724 policy table.

For display: on Linux, `ip addrlabel show` for the label table, `cat /etc/gai.conf` for name resolution precedence, and `ip -6 addr` for current addresses. On Windows, `netsh interface ipv6 show prefixpolicies` shows the policy table and `ipconfig /all` or `Get-NetIPAddress -AddressFamily IPv6` lists addresses. To see which address was used, inspect active connections with `ss -6 -tn` or `netstat -ano`.

Changing the tables is for limited cases: wanting a specific address only while on a VPN, fixing the source in an environment with both ULA and global, or using a stable address rather than a temporary one for listening. When communication simply fails, suspect router advertisements, the firewall or DNS first. Few problems are solved by changing policy.

Before changing, save the full output of the display commands as text, and on Linux duplicate `/etc/gai.conf`. Changes made with `ip addrlabel` disappear on restart, so making them permanent requires a config file or a command at boot. On Windows, note each line before the change (precedence, label, prefix) and restore them with `netsh interface ipv6 set prefixpolicy`. There are ways to reset everything at once, but they also revert other IPv6 settings, so compare against your notes before running them.

## Checking after configuration

1. Compare the `netsh interface ipv6 show prefixpolicies` and `ip addrlabel show` output before and after, and check that only the intended lines changed.
2. Try communication to a single fixed destination and check with `ss -6 -tn` that the source address is as expected.
3. Switch between wired and Wi-Fi, and VPN on and off, and see whether results are consistent.
4. If it does not work, revert one line at a time and isolate effectiveness by whether the symptom returns.
5. Check that the settings persist after a restart (temporary changes disappear).
6. Leave a note of the final values and the reason for the change so the next person can revert.

## Summary

- The policy table sets destination precedence; the label table matches sources. First check defaults with the display commands
- Restrict changes to limited cases such as VPN, ULA and global coexisting, or fixing the listening address; for communication failure suspect advertisements, firewall or DNS first
- Record the pre-change output and config files, revert line by line to isolate, and check persistence after restart

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the proper introduction and implementation of telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
