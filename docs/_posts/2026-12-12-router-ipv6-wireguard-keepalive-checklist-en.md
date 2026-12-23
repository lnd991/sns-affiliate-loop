---
layout: post
title: "Checklist before configuring WireGuard PersistentKeepalive"
description: "WireGuard PersistentKeepalive is periodic sending to keep NAT and firewall state alive. Check when it is needed, how to choose the value, the impact on battery and data, and how to revert."
category: network
translation_key: router-ipv6-wireguard-keepalive-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-wireguard-keepalive-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1136.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

WireGuard basically sends no packets when there is no traffic. So when a NAT or stateful firewall sits in between, its translation entries can expire during idle periods, and you can no longer reconnect from outside. `PersistentKeepalive` compensates for this. First get the overall settings from [the WireGuard over IPv6 checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-wireguard-checklist/), the NAT concept from [the NAT66 checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-nat66-checklist/), and the assumptions for connecting from outside from [the road warrior checklist](/sns-affiliate-loop/en/2026/12/12/router-ipv6-wireguard-roadwarrior-checklist/).

`PersistentKeepalive` is a setting that keeps sending a small packet to the peer if no authenticated packet has been sent for the specified number of seconds. Understand it not as a peer liveness monitor, but as a way to keep NAT mappings and firewall state from expiring. In IPv6 each device has a global address and many setups have no NAT, so it is not always needed. It tends to be needed when one side is behind NAT and wants to initiate from outside, or when the destination address changes on a mobile line.

## Check items before starting

| Check item | What to confirm |
| --- | --- |
| Role of the connection | Which side initiates and which listens. Which side is behind NAT |
| When it is needed | Is there a symptom of dropping after idle? Is it NAT expiry, or line/device power saving? |
| State-holding time | How many seconds the router or operator-side NAT/firewall keeps idle communication |
| Setting value | 0 disables; 25 seconds is a commonly cited example. Choose a value shorter than the holding time but not too short |
| Battery and data | On always-connected devices, whether you can accept the extra wake-ups, battery use and traffic |
| How to revert | Save the pre-change settings, and decide the steps to restore the value and what to do if you cannot get back remotely |

## Checking after configuration

After configuring, check the latest handshake and send/receive counters with `wg show`. If transfer amounts grow slowly even when idle, the packets are being sent as expected. Conversely, if it still drops after idle despite the value, the holding time estimate may be off, or the cause may be device power saving rather than NAT. On smartphones, compare battery drain after leaving the screen off for a while, under the same conditions before and after.

If the setup has no NAT in IPv6, first try whether it connects without any value. That reduces unnecessary packets and makes isolating the cause of drops simpler.

To revert, set the saved value back to 0 or delete the line, and reload the interface. After reloading, confirm with `wg show` that the setting is gone, and record whether the idle-drop symptom returns. If operating remotely, consider the possibility of losing remote access after reverting, and prepare an on-site means of operation before changing.

## Summary

- PersistentKeepalive is periodic sending to keep NAT and firewall state alive; it does not monitor the peer's liveness
- IPv6 often has no NAT, so first identify whether it is needed (from inside NAT to outside, mobile lines, etc.)
- Decide the value considering the holding time and battery/data impact, verify with `wg show`, and prepare steps to restore the value

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the proper introduction and implementation of telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
