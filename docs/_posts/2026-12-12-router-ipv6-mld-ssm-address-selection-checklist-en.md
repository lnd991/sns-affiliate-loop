---
layout: post
title: "Checklist for checking source address selection in MLDv2 reports"
description: "This organizes why the IPv6 source address of MLDv2 reports must be link-local, the RFC 6724 selection rules, behavior with multiple addresses, the impact on SSM, how to check in Wireshark and with OS commands, and how to restore settings."
category: network
translation_key: router-ipv6-mld-ssm-address-selection-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-mld-ssm-address-selection-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50145-router-ipv6-mld-ssm-address-selection-checklist.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

MLDv2 reports (ICMPv6 type 143) contain a value called "source address" in two places. The source address in the IPv6 header is the receiving device's own address, while the Source Address inside a multicast address record is the sender (S) you want to receive in SSM. If the former isn't link-local, the router discards the whole report, so the SSM join never arrives and playback fails. For basic terms, see [the checklist for checking IPv6 MLD](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-checklist/); for reading SSM records, [the checklist for checking MLDv2 SSM](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-checklist/); and for router-to-router forwarding, reading [IPv6 multicast routing checks](/sns-affiliate-loop/en/2026/12/12/router-ipv6-multicast-routing-checklist/) alongside makes the distinction easier.

## The two kinds of source address

| Location | Meaning | Constraint |
| --- | --- | --- |
| Source in the IPv6 header | The receiving device sending the report | A valid link-local, or `::` before an address is obtained |
| Source Address in the record | The sender S you want to receive in SSM | Doesn't need to be link-local |

If you judge by "source address" alone when SSM isn't working, it's easy to confuse these two, so first decide which one you mean.

## Requirements in the standard

RFC 3810 requires MLDv2 messages to be sent with a link-local source address, hop limit 1, and Router Alert. The destination of reports is `ff02::16`, where MLDv2-capable routers listen. For reports, `::` may be used if the sending interface hasn't got a valid link-local address yet, but routers silently discard both `::` reports and non-link-local reports. The device's own state may be updated, but the join never reaches the router. After a link-local is obtained, regenerating reports for joined groups is recommended.

## Relationship with RFC 6724

The IPv6 source address is, in principle, decided by RFC 6724 selection rules. Candidate addresses for a multicast destination are limited to addresses of interfaces belonging to the same link as the sending interface. `ff02::16` is link-local scope, so rule 2 (prefer matching scope) puts link-local ahead of global, and rule 5 (prefer outgoing interface) leaves the address of that interface. Rule 7's temporary address preference normally concerns global addresses and comes after the scope rules, so it is no reason to make the report source global. If multiple link-locals remain, rule 8 (longest matching prefix) and so on decide, and ultimately it depends on the implementation.

In other words, on a normal stack, MLDv2 requirements and RFC 6724's default behavior agree. An unintended address gets chosen when you added an address manually, partially disabled IPv6, changed interface priority or privacy settings, or use a custom or old implementation. A policy table can affect priorities within the same scope, but it can't make a global address win across the scope rules.

## Link-local and multiple addresses

Link-local is `fe80::/10`, and since its meaning changes across interfaces, a zone ID is needed. Routers discard a report if they can't verify that its source belongs to the link connected to the receiving interface.

- With multiple interfaces: joins are per interface, so the link-local of the sending interface should be used. If another interface's `fe80::` is chosen, the router sees it as "an address on another link" and discards it.
- With multiple link-local addresses on the same interface: any that is valid on that link is accepted. Tentative addresses in DAD can't be used, and deprecated ones are avoided. Which one is chosen depends on the implementation's tiebreak.
- With only a global address: there is no valid link-local, so the report becomes `::` and never reaches the router.
- With IPv6 disabled: no report is sent at all.

## Impact on SSM

An SSM join is conveyed by the pair of S and group G in the record. The header source is just the receiving device, not S. So if the router discards the report because the header source isn't link-local, the (S,G) join never arrives and you get the symptom "ping works but video doesn't play." If the snooping switch validates the source, joins may be invisible for the same reason. Right after boot or while an interface is being reconfigured, they may temporarily not arrive until DAD finishes. Also, RPF checks during data transfer are made against the source S, so fixing the report source doesn't resolve RPF failures.

## How to check

Before changing anything, record the address list, joined groups, policy table, privacy settings, and the state in which playback worked.

1. In Wireshark, follow `icmpv6.type == 143` and check whether the IPv6 header source is `fe80::/10` or `::`, hop limit is 1, destination is `ff02::16`, and Router Alert is present
2. Read the record type (INCLUDE/EXCLUDE, Allow/Block) and the Source Address list, and don't confuse them with the header source
3. Check on the device. On Windows: `netsh interface ipv6 show addresses`, `netsh interface ipv6 show joins`, `Get-NetIPAddress -AddressFamily IPv6`. On Linux: `ip -6 addr show dev eth0`, `ip -6 maddr show dev eth0`, `ip -6 route get ff02::16`, `ip addrlabel show` and so on (output differs by environment)
4. If you can't use Wireshark, use a tool that parses extension headers to check the source and hop limit, such as `tshark -i eth0 -Y 'icmpv6.type == 143' -V` (match the interface name to your environment)
5. On the router, look at output equivalent to `show ipv6 mld groups` and `show ipv6 mroute` to check whether the (S,G) join arrives (differs by model)
6. Actually play the video and confirm both the report source and the playback result

## How to restore

For manual addresses, the policy table, privacy settings and interface priorities, save the output before the change and change one at a time. To restore, put back the saved values, delete added addresses, re-enable disabled IPv6, and reconnect the interface or reboot the device. Then recheck the report source, joined groups and playback. Forgetting to restore the policy table leaves effects on source selection for other traffic too, so confirm with `netsh interface ipv6 show prefixpolicies` or `ip addrlabel show` that the original rows are back.

## Summary

- The report's header source is the receiving device; the Source Address in the record is the SSM sender S: different things
- Routers silently discard non-link-local and `::` reports
- RFC 6724's scope and outgoing-interface rules normally agree with MLDv2 requirements
- With multiple addresses, watch out for another interface's link-local and tentative addresses
- Even after fixing the source, check RPF problems on the data path separately
- Save the values before the change, revert one at a time, and recheck through playback

## References

- IETF "RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6": [Page](https://datatracker.ietf.org/doc/rfc3810/) (checked: 2026-12-13)
- IETF "RFC 6724: Default Address Selection for Internet Protocol Version 6 (IPv6)": [Page](https://datatracker.ietf.org/doc/rfc6724/) (checked: 2026-12-13)
- IETF "RFC 4291: IP Version 6 Addressing Architecture": [Page](https://datatracker.ietf.org/doc/rfc4291/) (checked: 2026-12-13)
- IETF "RFC 4862: IPv6 Stateless Address Autoconfiguration": [Page](https://datatracker.ietf.org/doc/rfc4862/) (checked: 2026-12-13)
- IETF "RFC 4941: Privacy Extensions for Stateless Address Autoconfiguration in IPv6": [Page](https://datatracker.ietf.org/doc/rfc4941/) (checked: 2026-12-13)
- IETF "RFC 4607: Source-Specific Multicast for IP": [Page](https://datatracker.ietf.org/doc/rfc4607/) (checked: 2026-12-13)
