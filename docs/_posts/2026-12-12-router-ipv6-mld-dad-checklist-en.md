---
layout: post
title: "Checklist for checking IPv6 MLD and duplicate address detection (DAD)"
description: "This organizes how IPv6 duplicate address detection (DAD) works, the relationship between solicited-node multicast and MLD snooping, how to tell when DAD fails or misjudges, how to check on devices and the router, and how to restore settings."
category: network
translation_key: router-ipv6-mld-dad-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-mld-dad-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-9046.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

In IPv6, duplicate address detection (DAD) runs before an address is used, checking "is the same address already in use elsewhere?" If DAD stops, addresses aren't assigned, or communication stays unstable because of duplicates, so it is worth checking whenever you change multicast settings. MLD basics are in [the checklist for checking IPv6 MLD](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-checklist/), the neighbor table in [the checklist for checking the IPv6 NDP cache](/sns-affiliate-loop/en/2026/12/12/router-ipv6-ndp-cache-checklist/), and address autogeneration in [the checklist to confirm before enabling SLAAC](/sns-affiliate-loop/en/2026/12/12/router-ipv6-slaac-checklist/).

## What is DAD

DAD is performed before assignment for any unicast address obtained via SLAAC, DHCPv6 or manual configuration (RFC 4862). The device sends a neighbor solicitation (NS, ICMPv6 type 135) for the address it wants to verify, with an unspecified source (`::`). If a machine already uses the address, it responds with a neighbor advertisement (NA, type 136), so the device judges it a "duplicate" and does not use it. Until the check finishes, the address is in the "tentative" state and is not used for ordinary communication.

## Solicited-node multicast and MLD

DAD's NS is sent not to a broadcast but to the solicited-node multicast address (`ff02::1:ff00:0/104` with the target address's low 24 bits loaded into the low 24 bits, RFC 4291). Devices join this group and send MLD reports, and switches doing MLD snooping use those reports to forward to the target port (RFC 4862).

In other words, when MLD reports don't arrive, are suppressed, or group information expires, the switch can't forward NS or NA, and DAD may wrongly conclude "no duplicate." Conversely, if only the NA from the destination device arrives, it is judged a "duplicate." On wireless, even a single lost packet can cause a misjudgment, so enhancements such as Enhanced DAD (RFC 7527) have been proposed. Switch-side settings are organized in [the checklist before enabling IPv6 MLD snooping](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-snooping-checklist/), and the querier role in [the checklist for checking the IPv6 MLD querier](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-querier-checklist/).

## When DAD fails

When "Duplicate" is displayed, first suspect that it really is duplicated. Typical examples: the same fixed address configured twice, cloned virtual machines, overlapping DHCPv6 reservations, USB-LAN adapters or used devices sharing the same MAC address, or a clash with the router's own address.

On the other hand, if it fails when there is no duplicate, or succeeds when there is one (communication breaks later), suspect the multicast path. This includes MLD snooping dropping unknown groups, expiry due to a missing querier, report suppression, fast leave, firewalls or ACLs dropping ICMPv6 NS/NA (types 135/136), Wi-Fi client isolation, and multicast-to-unicast conversion. For how to let ICMPv6 through, also see [the checklist for checking the IPv6 ICMP filter](/sns-affiliate-loop/en/2026/12/12/router-ipv6-icmp-filter-checklist/).

## Isolation guide

| Symptom | Suspected cause | Example check command |
| --- | --- | --- |
| Address stays Tentative → waiting for DAD response, or solicited-node multicast not arriving | MLD/snooping or firewall blocking | `ip -6 addr show`, `Get-NetIPAddress -AddressFamily IPv6` |
| Shows dadfailed/Duplicate → another device uses the same address | Duplicate fixed IP, cloned virtual machine | `ip -6 neigh show`, `netsh interface ipv6 show neighbors` |
| Address is Preferred but communication fails → neighbor resolution or routing problem | NDP cache, VLAN, device isolation | `ping6 ff02::1:ffXX:XXXX%iface`, `dmesg | grep -i dad` |
| Only multicast doesn't arrive → MLD query/report blocked | Missing querier, report suppression, ICMPv6 filter | `tcpdump -ni iface icmp6` |

## How to check

- Windows: `Get-NetIPAddress -AddressFamily IPv6 | Format-Table IPAddress, InterfaceAlias, AddressState` shows whether AddressState is Tentative, Duplicate or Preferred. Neighbors: `netsh interface ipv6 show neighbors`.
- Linux: `ip -6 addr show` shows `tentative` or `dadfailed`, and `ip -6 neigh show` shows neighbors. Kernel log: `dmesg | grep -i dad`.
- Router: look for TENTATIVE/DUPLICATE in the IPv6 address list in the admin screen, or in CLI output such as `show ipv6 interface`.
- Packets: in Wireshark, follow `icmpv6.type == 135 && ipv6.src == ::` as the sender and `icmpv6.type == 136` as the responder. Also check whether MLD reports (types 131/143) appear.
- Isolation: try in order unplugging one target port, temporarily disabling snooping, and connecting directly by wire, and record whether the symptom changes.

## How to roll back

Note the values before the change (snooping enabled/disabled, VLANs, unknown group handling, querier, fast leave, firewall rules), and change only one thing at a time. If a problem appears, restore the recorded values, save, reboot the switch and router, reconnect devices, and then recheck address state and the main functions.

Even if disabling DAD (such as `dad_transmits=0`) makes it look "connected," communication stays unstable while duplicates remain. Keep disabling as a temporary isolation step and fix the cause of the duplicates.

## Summary

- DAD checks for duplicate addresses with NS/NA and solicited-node multicast. It can misjudge if MLD reports don't arrive
- A Duplicate display could be an actual duplicate or the multicast path; suspect both
- Change one thing at a time, record the previous values, and don't stop at disabling DAD: fix the cause

## References

- Internet Engineering Task Force "RFC 4862: IPv6 Stateless Address Autoconfiguration": [Page](https://www.rfc-editor.org/rfc/rfc4862) (checked: 2026-12-13)
- Internet Engineering Task Force "RFC 4291: IP Version 6 Addressing Architecture": [Page](https://www.rfc-editor.org/rfc/rfc4291) (checked: 2026-12-13)
- Internet Engineering Task Force "RFC 7527: Enhanced Duplicate Address Detection": [Page](https://www.rfc-editor.org/rfc/rfc7527) (checked: 2026-12-13)
- Internet Engineering Task Force "RFC 4890: Recommendations for Filtering ICMPv6 Messages in Firewalls": [Page](https://www.rfc-editor.org/rfc/rfc4890) (checked: 2026-12-13)
- Microsoft Learn "Get-NetIPAddress": [Page](https://learn.microsoft.com/en-us/powershell/module/nettcpip/get-netipaddress) (checked: 2026-12-13)
- man7.org "ip-address(8)": [Page](https://man7.org/linux/man-pages/man8/ip-address.8.html) (checked: 2026-12-13)
