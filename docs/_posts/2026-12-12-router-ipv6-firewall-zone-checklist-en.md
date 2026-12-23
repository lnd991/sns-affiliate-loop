---
layout: post
title: "Checklist before changing IPv6 firewall zone settings"
description: "Before splitting zones in the IPv6 firewall and assigning LAN, WAN and Guest, this organizes what zones mean, default policies, how to narrow allow rules, and how to verify and roll back after changes."
category: network
translation_key: router-ipv6-firewall-zone-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-firewall-zone-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1188.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

With IPv6, address translation by NAT decreases, and devices such as PCs and smartphones may each hold a global address. Because addresses reach devices directly, the firewall's role of deciding which network can communicate with which grows larger. A zone is a group of interfaces treated the same way, and rules decide whether communication can pass between zones. For the thinking behind the IPv6 entrance, see [checks before changing your router's IPv6 firewall settings](/sns-affiliate-loop/en/2026/12/12/router-ipv6-firewall-checklist/); for reading rules, [the checklist before changing router firewall rules](/sns-affiliate-loop/en/2026/12/12/router-firewall-rules-checklist/); and for whole-home safety settings, [the checklist to confirm before introducing home network security settings](/sns-affiliate-loop/en/2026/12/12/home-network-security-checklist/).

Typical zones are WAN on the internet side, LAN where work and home devices connect, and Guest for visitors. The basic approach is to decide policy per direction, and a common combination is: reject new communication from WAN to LAN, allow LAN to WAN, and reject Guest to LAN. Zone names, order and how rules are written differ by model, so treat the following as general steps and read them against your actual screens.

## Checks before you start

Before touching the settings, check the following items in order.

| Item to check | What to confirm |
| --- | --- |
| Zone assignment | Which zone each interface belongs to. Are Wi-Fi SSIDs, LAN ports and the guest network in the intended zones? |
| Default policy | Is the initial behavior between zones reject or allow? Are WAN→LAN and Guest→LAN rejected? |
| Minimizing allow rules | Can you identify the service, source, destination and port to allow? Is it not set to allow all or open to all devices? |
| ICMPv6 handling | Are you not blocking ICMPv6 entirely, which is needed for neighbor discovery and path MTU adjustment? |
| Recording current settings | Have you kept the zones, rules and default policy via an export function or screenshots? |
| Rollback | Is there a settings backup? Have you decided the reset procedure and the order for restoring previous values? |

Limit allow rules to those whose purpose you can explain. Rather than "allow everything when needed," write out the devices and services you use, and even for temporary openings decide an expiry and a closing procedure so unneeded holes don't remain later.

## Checks after changing settings

After changing, first re-read the zone assignments and default policy in the admin screen, and confirm that WAN→LAN and Guest→LAN are still rejected and that allow rules are narrowed to the intended single device and port. Next, use ordinary web browsing and meeting apps from a LAN device and see whether communication works. Also confirm that a device connected to the Guest SSID cannot reach the NAS, printer or router admin screen on the LAN. When testing reachability from outside, do it via another path such as a smartphone's mobile connection. If it doesn't connect, check the reject records in the firewall log and isolate whether it is a zone mix-up, a missing allowance, or an ICMPv6 restriction. When you finish isolating, close the temporarily opened rules, and to restore settings either restore the backup or put the recorded values back in reverse order, then check communication again after rebooting.

## Summary

- Before changing, check zone assignment, default policy, the scope of allow rules, ICMPv6 handling, the settings record, and rollback
- After changing, verify in order: normal communication from LAN, blocking from Guest to LAN, and reachability from outside
- When it doesn't connect, isolate the cause with logs, close temporary allowances, then restore the recorded values and check again

## References

- IETF "RFC 4890: Recommendations for Filtering ICMPv6 Messages in Firewalls": [Page](https://www.rfc-editor.org/rfc/rfc4890.txt) (checked: 2026-12-13)
- IETF "RFC 8200: Internet Protocol, Version 6 (IPv6) Specification": [Page](https://www.rfc-editor.org/rfc/rfc8200.txt) (checked: 2026-12-13)
- NIST "SP 800-41 Rev. 1: Guidelines on Firewalls and Firewall Policy": [Page](https://csrc.nist.gov/publications/detail/sp/800-41/rev-1/final) (checked: 2026-12-13)
