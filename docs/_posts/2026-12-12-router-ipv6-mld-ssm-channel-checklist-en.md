---
layout: post
title: "Checklist for checking SSM channel (S,G) management in MLDv2"
description: "This organizes the granularity at which SSM channels (S,G) are created and how they change when switching INCLUDE/EXCLUDE, the causes of channels remaining after an app stops, checking steps in Wireshark, on devices, switches and routers, and how to roll back."
category: network
translation_key: router-ipv6-mld-ssm-channel-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-mld-ssm-channel-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50007.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

In SSM (Source-Specific Multicast), you receive the pair of source S and group G, (S,G), as a "channel." When joins and leaves don't take effect as expected, the quickest way is to identify which layer still holds state. SSM basics are in [the checklist for checking MLDv2 SSM](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-checklist/), address-to-(S,G) mapping in [MLDv2 SSM and multicast address mapping](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mld-ssm-mapping-checklist/), and router-to-router forwarding in [IPv6 multicast routing checks](/sns-affiliate-loop/en/2026/12/12/router-ipv6-multicast-routing-checklist/); reading them together makes the connections clear.

## What is a channel (S,G)

A channel is the pair of unicast source address S and multicast group G. Even for the same G, a different S is a different channel, and the receiver state is managed as "interface + G + list of sources you want to receive." Devices convey this in MLDv2 reports, and routers create per-(S,G) forwarding entries. Switches often keep G and ports via snooping, and some models don't look as far as S.

SSM uses (S,G) directly and doesn't create (*,G) as ASM does. Also, MLD join state and PIM forwarding state are different things. Even after a device's join disappears, the router's forwarding entry may remain for a while if data is flowing; conversely, only the join may remain while forwarding has stopped. In isolation, check these two separately.

## Switching INCLUDE/EXCLUDE

A host keeps a mode (INCLUDE/EXCLUDE) and a source list per group. The main report record types are as follows.

| Type | Name | Meaning |
| --- | --- | --- |
| 1 | MODE_IS_INCLUDE | Receive only the sources in the list |
| 3 | CHANGE_TO_INCLUDE | Change to INCLUDE mode |
| 4 | CHANGE_TO_EXCLUDE | Change to EXCLUDE mode |
| 5 | ALLOW_NEW_SOURCES | Additionally allow the sources in the list |
| 6 | BLOCK_OLD_SOURCES | Block the sources in the list |

In the SSM range, EXCLUDE isn't used, and SSM-capable routers ignore MODE_IS_EXCLUDE (type 2) and CHANGE_TO_EXCLUDE (RFC 4604). A normal switch is from INCLUDE(S1) to INCLUDE(S2): either BLOCK S1 and ALLOW S2, or send the new list with CHANGE_TO_INCLUDE. A router that receives a BLOCK sends a group-and-source-specific query and deletes (S,G) if there are no other receivers.

When multiple apps on the same device join the same group, the OS consolidates them into one state and reports it. If any one joins with EXCLUDE, the consolidated result is also EXCLUDE, with INCLUDE-side sources removed from the EXCLUDE list. Closing one app doesn't remove the channel if another app or tab still holds the same G.

## Symptoms of lingering channels

| Symptom | Common cause | Where to look |
| --- | --- | --- |
| (S,G) remains after closing the app | Another app or device is receiving the same G. An EXCLUDE join remains | Device join list, reports |
| Video from the previous S continues | BLOCK isn't arriving. The switch is MLDv1-compatible. PIM forwarding state remains | Report type, mroute |
| Can't receive after switching channels | The S the app specifies differs from the actual source. Source selection picked another address | S,G match, RPF |
| State doesn't change after rejoining | A socket or background process remains | Processes, sockets |
| It disappears by itself after a few minutes | Waiting for the group membership interval timer (about 260 s by default) | Elapsed time |

When the last receiver leaves, the router sends a source-specific query and deletes (S,G) if there is no response. This wait is decided by LLQI (default 1 second) and the robustness variable, about 2 seconds by default. If it still remains, suspect another receiver or another layer's state, not the timer.

## How to check

Before changing anything, record the target interface, S, G, the app in use, MLD version, SSM range, PIM mode and timer values.

1. In Wireshark, follow `icmpv6.type == 143` (reports) and read the record type and source list. For `icmpv6.type == 130` (queries), check Number of Sources. MLDv1 Done is type 132
2. On devices, see joined groups with `ip -6 maddr show` on Linux or `netsh interface ipv6 show joins` on Windows. Supplement source details with Wireshark or `/proc/net/igmp6`
3. On switches, see G and ports with `bridge mdb show` (Linux) or your model's MLD snooping table
4. On routers, use commands equivalent to `show ipv6 mld groups detail`, `show ipv6 mroute`, `show ipv6 pim` and check for (S,G) and (*,G) (differs by model)
5. Measure the time from stopping video until the entry disappears, and compare with the default of about 260 seconds
6. Finally, actually play the video and confirm both the join display and the reception

When "ping works but playback doesn't," isolate in this order: G's scope, whether S matches, RPF, and SSM range settings.

## How to roll back

Revert changes one at a time and note the date and setting values. First, quit not just the video app but every tab and background process using the same group, and confirm the join disappears. If test EXCLUDE joins or check scripts remain, clean those up too.

Then restore the MLD version, SSM range, PIM mode and timers to the recorded values, save, and reboot the devices if needed. If a join remains, the app's socket is still alive and manually deleting it just recreates it, so stopping the process comes first. After rebooting, recheck IPv6 address acquisition, joined groups and video playback, and capture reports again to see whether the type and source are as intended. On models that can export settings, taking one before the change makes isolation easier.

## Summary

- A channel is (S,G), and receive state is managed as interface + G + source list
- The SSM range doesn't use EXCLUDE, and routers ignore EXCLUDE records (RFC 4604)
- Switching is done with BLOCK/ALLOW or CHANGE_TO_INCLUDE, and after a BLOCK a source-specific query checks for remaining receivers
- Lingering channels can be explained by another receiver, an EXCLUDE join, a leftover socket, or separate MLD and PIM timers
- Check in the order reports → device → switch → router, and stop apps before restoring settings

## References

- IETF "RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6": [Page](https://datatracker.ietf.org/doc/rfc3810/) (checked: 2026-12-13)
- IETF "RFC 4604: Using IGMPv3 and MLDv2 for Source-Specific Multicast": [Page](https://datatracker.ietf.org/doc/rfc4604/) (checked: 2026-12-13)
- IETF "RFC 4607: Source-Specific Multicast for IP": [Page](https://datatracker.ietf.org/doc/rfc4607/) (checked: 2026-12-13)
- IETF "RFC 3678: Socket Interface Extensions for Multicast Source Filters": [Page](https://datatracker.ietf.org/doc/rfc3678/) (checked: 2026-12-13)
