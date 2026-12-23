---
layout: post
title: "How to measure and read home network latency (ping) — pre-checks"
description: "Before measuring latency on your home connection, this guide covers six checks: ping targets, wired vs wireless comparison, time of day, jitter, narrowing down causes, and recording."
category: network
translation_key: home-network-latency-checklist
lang: en
permalink: /en/2026/12/12/home-network-latency-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-978.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=home%20network%20latency&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Problems in web meetings such as your voice cutting out or the screen responding a beat late can't be explained by download and upload speed alone. What you look at here is latency (ping) and its variation (jitter). Ping is the round-trip time of small data packets in milliseconds (ms), and the smaller it is, the faster the response. For measuring speed, see [the pre-measurement checklist for home network speed tests](/sns-affiliate-loop/en/2026/12/12/home-network-speed-test-checklist/); for narrowing down problems, see [the pre-checks for home network troubleshooting](/sns-affiliate-loop/en/2026/12/12/home-network-troubleshooting-checklist/); and when Wi-Fi is suspected, also read [the Wi-Fi interference checks](/sns-affiliate-loop/en/2026/12/12/wifi-interference-check-checklist/). This article contains affiliate advertising (product links).

What you want to decide before measuring is "what to measure to find the cause". Looking at ping once won't tell you whether the cause is Wi-Fi, the line, or a server. Once you fix the target and conditions, the numbers become useful evidence.

## Checks before you start

Before measuring, write the following six items in a note or table.

| What to check | What to confirm |
| --- | --- |
| Target | What to ping. Have you decided and noted three levels: the router, a stable external server, and the service you use? |
| Wired vs wireless comparison | Have you decided which device is on a LAN cable and which is on Wi-Fi (and which band), so you can measure the same target? |
| Time of day | Have you decided the times to measure, such as weekday daytime, evening peak hours, and weekends, so you can compare under the same conditions? |
| Jitter | Have you decided to look not only at the average but also at the difference between max and min, and at packet loss? |
| Narrowing down the cause | Have you decided the order for suspecting the device, router, ONU (optical line terminal), line, or destination server? |
| Recording | Do you have a table for date and time, target, wired or wireless, average/max/min, and loss rate? |

## Checks after measuring

Measure with more samples. On Windows, `ping -n 20 example.com`; on macOS or Linux, `ping -c 20 example.com`. First ping the default gateway with `ping 192.168.1.1`, then an external server, and you can see where latency increases. To trace the route, use `tracert example.com` on Windows or `traceroute example.com` on macOS or Linux.

The basic way to read results is to suspect where the difference appears. If the gateway is slow or drops packets, suspect the path between your device and the router (Wi-Fi or cable). If the gateway is fast but the outside is slow, the candidates are beyond the router (ONU, line, provider, server). If wired is better, suspect Wi-Fi; if it is worse only at certain times, suspect the line or simultaneous usage.

Even if the average is low, large jitter or loss cuts out meeting audio. Look at the worst values and loss rate, not just the average. The latency you need varies by use and app, so measuring in your own situation is the surest way. When changing settings, change only one thing at a time and re-measure under the same conditions.

## Summary

- Set the target at three levels (router, external server, service you use) and measure after fixing the conditions
- Look not only at the average but at the max–min difference (jitter) and packet loss
- Suspect where the difference appears, change settings one at a time, compare before and after under the same conditions, and keep records

## References

- Consumer Affairs Agency "Fair Labeling Act and related rules": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for promoting appropriate telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
