---
layout: post
title: "Checklist for confirming whether you are on an IPv6 connection"
description: "When using IPv6 (IPoE) on a fibre line, check the router settings, your provider's method, speed tests, the difference from IPv4, and the order of troubleshooting."
category: network
translation_key: ipv6-connection-checklist
lang: en
permalink: /en/2026/12/12/ipv6-connection-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-743.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ipv6%20connection&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Even if you hear that something "supports IPv6", it does not necessarily mean you are actually communicating over IPv6. Check the router display and the measurement results separately. This article contains affiliate advertising (product links).

## Information to check

| Item | Where to look |
| --- | --- |
| Your provider's method | IPoE (IPv6) or PPPoE (IPv4) |
| The router's connection method | Internet connection settings in the admin screen |
| Address acquisition | Whether an IPv6 address and prefix are shown |
| Measurement results | IPv6 check on a speed test site or test page |
| Target devices | Per device you use, such as PC, smartphone, game console |

## Steps
1. Check your provider's information to see whether your line supports IPoE (IPv6).
2. Open the router's admin screen and check whether the connection method is IPoE or PPPoE.
3. If needed, check the provider-specified settings (DHCPv6-PD, IPv6 passthrough, and so on).
4. Open a browser on your PC and check the IPv6 test page for a connection.
5. Measure over wired LAN first, then over Wi-Fi.
6. Change the date and time, time of day, wired or wireless, and device, and record the results.

## Differences between IPv4 and IPv6
- IPv6 was created to make up for the shortage of IPv4 addresses.
- Whether it works also depends on the site or service.
- Even on IPv6, speed does not always improve. Congestion, devices, and Wi-Fi matter a lot too.
- The security basics (router password, updates, Wi-Fi encryption) do not change.

## When it does not connect
- Check a router restart and firmware updates.
- Check the provider's settings and recommended devices.
- Check whether an IP phone or another company's device is in between.
- Temporarily switch back to IPv4 (PPPoE) to narrow it down.
- Before changing a setting, note the original value so you can revert it.

## Summary

Check IPv6 separately at three levels: your contract, the router settings, and the device measurements. Do not judge speed from one result; change wired or wireless, time of day, and device, and record them.

## References

- NTT East, "FLET'S Hikari Next": [Page](https://flets.com/flets-hikari/next/) (checked: 2026-12-12)
- NTT East, "Internet speed measurement": [Page](https://web113.ntt-east.co.jp/selfcheck/internet/speed.html) (checked: 2026-12-12)
