---
layout: post
title: "Checklist before changing the IPv6 ICMPv6 filter"
description: "ICMPv6 supports neighbor discovery and path MTU discovery, so blocking it entirely makes communication unstable. This organizes how to think about which types to allow, its relation to ND and PMTUD, post-configuration checks, and rollback."
category: network
translation_key: router-ipv6-icmp-filter-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-icmp-filter-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1060.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

ICMPv6 corresponds to IPv4's ICMP, but it is not just for reachability testing. In IPv6, neighbor discovery (ND) for address resolution, PMTUD for adjusting path size, router discovery, multicast joins and more are all done with ICMPv6 messages. Before changing the filter, the IPv6 firewall default policy is organized in [checks before changing your router's IPv6 firewall settings](/sns-affiliate-loop/en/2026/12/12/router-ipv6-firewall-checklist/), large-communication trouble in [the checklist for checking IPv6 MTU/MSS](/sns-affiliate-loop/en/2026/12/12/router-ipv6-mtu-checklist/), and the role of router advertisements in [the checklist for checking IPv6 router advertisements (RA)](/sns-affiliate-loop/en/2026/12/12/router-ipv6-radvd-checklist/).

Know first what happens if you block too much. Blocking neighbor discovery (types 133–136) means you can't resolve the address of peers on the same link, and you won't reach the router either. Blocking Packet Too Big (type 2) stops only large communication, causing symptoms like parts of web pages being unreadable or encrypted connections hanging. Blocking Destination Unreachable (type 1) or Time Exceeded (type 3) means the source never learns why something failed and keeps retransmitting. Blocking multicast joins (types 130–132, 143) affects neighbor discovery, video delivery and so on.

Think about which types to allow not as "is it needed?" but "from where to where, in which direction is it needed?" The basic approach is to keep new outbound communication blocked by default and let its responses through. ND-related messages (133–136) are needed on the link, so let them through, and always let Packet Too Big (type 2) through. Keep Echo Request (type 128) minimal for diagnostics and don't allow it unlimited from outside. Handle Redirect (type 137) carefully even internally. ICMPv6 filtering policy is organized in RFC 4890, so comparing it with your model's initial rules makes decisions easier.

## Checks before you start

| Item to check | What to confirm |
| --- | --- |
| Current filter settings | The default policy (block or allow) and individual ICMPv6 rules. Can you export or save the screens? |
| Listing the needed types | Have you decided per use whether to allow ND (133–136), Packet Too Big (2), Echo (128/129) and so on? |
| Scope and direction of blocking | From outside to inside, or inside to inside? All devices or one? Do you distinguish send and receive directions? |
| Handling of ND and RA | How do you handle internal router advertisements? Does it contradict RA Guard or ND proxy settings? |
| Impact on PMTUD | Are you not blocking Packet Too Big, and are you not planning to change MTU at the same time? |
| Rollback | Have you recorded a settings backup, the reset procedure, the values before the change, and whether a reboot is needed? |

## Checks after configuring

After changing, check on devices that the IPv6 address and default gateway remain. On Linux use `ip -6 addr` and `ip -6 route`, on Windows `ipconfig`, on macOS `ifconfig`. Next, use `ping -6` (`ping6` on macOS) to try devices on the same link, then the router, then something external. If small communication works but large communication stops, vary the size, as in `ping -6 -l 1400` (`-s 1400` on Linux), to isolate whether Packet Too Big is passing.

Also check web page display and name resolution, and look at the ICMPv6 block counts and types in the router log. When something doesn't connect, temporarily allow only the suspected type and see whether the symptom changes; that separates a missing allowance from a path problem. If unexpected blocks continue, remove all allowances once and return to default blocking, then redo it while comparing with the original settings.

To roll back, restore the recorded values in the admin screen, reboot, and compare four points with your first record: address acquisition, gateway, small communication and large communication. If it looks fixed but recurs, another device or an MTU change is still a remaining cause.

## Summary

- ICMPv6 is used for basic IPv6 operation such as ND, PMTUD and RA, so don't block it entirely; narrow it by type and direction
- In particular, don't block ND (133–136) or Packet Too Big (2). Keep Echo Request from outside and similar to the minimum necessary
- Record settings before and after, test address, gateway, small communication and large communication, and roll back if there is a problem

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for promoting appropriate telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
