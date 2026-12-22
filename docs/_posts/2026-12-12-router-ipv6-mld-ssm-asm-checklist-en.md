---
layout: post
title: "Checklist for when ASM and SSM are mixed in MLDv2"
description: "When ASM and SSM are mixed on the same network, the mode and forwarding path change per group. This organizes how addresses inside and outside ff3x::/32 are handled, INCLUDE/EXCLUDE, record granularity, and the order for checking and rolling back."
category: network
translation_key: router-ipv6-mld-ssm-asm-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-mld-ssm-asm-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50034-router-ipv6-mld-ssm-asm-checklist.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

In MLDv2, when ASM (Any-Source Multicast) and SSM (Source-Specific Multicast) are mixed, the mode and forwarding path change per group. The key point is to check the address range, record type and presence of a rendezvous point (RP) per group so they don't get crossed.

## Organizing the difference between ASM and SSM

| Item | ASM | SSM |
| --- | --- | --- |
| Specifying the source | Not specified (receive from any source) | Specify the source and group as a pair |
| Report form | Expressed per group with INCLUDE/EXCLUDE | Report with source addresses included in INCLUDE |
| RP | Basically goes through a rendezvous point | Doesn't use RP registration |
| Suited for | Delivery where the source isn't fixed | Delivery where the source is fixed |

MLDv2 INCLUDE/EXCLUDE is compatible with MLDv1 handling, while records containing source lists are MLDv2-specific. If a device runs in MLDv1 compatibility mode, source information may not be conveyed.

## Checking procedure

1. Write out per group whether the group address is in the SSM range (inside ff3x::/32) or the ASM range, checked against the device documentation.
2. For each group, check whether the host reports with INCLUDE (source-specific) or EXCLUDE.
3. For ASM groups, check the RP's configured address and reachability. Also see whether RP settings remain for SSM groups.
4. Check whether snooping devices can hold MLDv2 records (those containing source lists), and the device limits (entry counts and so on).
5. When you switch sources, test whether forwarding follows on the receiving side and whether entries for sources no longer needed disappear.
6. Record what you changed and the results, and keep the rollback (procedure for reverting RP and mode settings) together with them.

## Common failures

- Leaving RP-based settings on a group in the SSM range, so the path doesn't match and reception fails
- Sending source-list records to MLDv1-compatible devices, so only group-level information gets through
- Exceeding the snooping entry limit, so sources added later aren't held
- Applying ASM and SSM with the same configuration template, crossing the mode per group

## Summary

- Separate per group: address range, record type (INCLUDE/EXCLUDE and source list), and whether an RP is needed
- Check the device's MLD version and snooping entry limits before applying settings
- Test through source switching and entry deletion, and leave the rollback in your records

## References

- IETF "RFC 3810 Multicast Listener Discovery Version 2 (MLDv2) for IPv6": [Text](https://www.rfc-editor.org/rfc/rfc3810.txt) (checked: 2026-12-13)
- IETF "RFC 4604 (Source-Specific Multicast in IPv6)": [Text](https://www.rfc-editor.org/rfc/rfc4604.txt) (checked: 2026-12-13)
