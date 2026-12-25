---
layout: post
title: "Checklist for understanding the differences between IPv4-over-IPv6 methods"
description: "The methods used for IPv6 connections on fiber lines (IPoE, MAP-E, DS-Lite, and others), what your provider supports, router settings, loading IPv4 sites, and what to watch when switching."
category: network
translation_key: ipv4-over-ipv6-method-checklist
lang: en
permalink: /en/2026/12/13/ipv4-over-ipv6-method-checklist/
date: 2026-12-13 00:00:00 +0900
image: /assets/img/post-1231.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ipv4%20over%20ipv6%20method&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

There is more than one way to connect over IPv6. Depending on the method, whether IPv4 sites work, whether setup is automatic or manual, and what equipment is supported all change.

## The methods at a glance

| Method | Features | Notes |
| --- | --- | --- |
| IPoE (IPv6 only) | Prioritizes IPv6 traffic | Sites that only support IPv4 need separate handling |
| MAP-E | One way of carrying IPv4 over IPv6 | Check provider and equipment support |
| DS-Lite | One way of carrying IPv4 through a tunnel | Requires support on the equipment side |
| PPPoE | The conventional IPv4 connection | Can be more affected by congestion |

The names of the methods and what is supported differ by provider. Check the guidance for the line you subscribe to.

## Procedure for checking
1. Check which methods your provider offers in their guidance.
2. Check whether your router supports that method.
3. In the admin screen, check the connection method and settings (if needed).
4. Open both an IPv6 test page and a site that is IPv4 only.
5. Check on wired LAN and on Wi-Fi separately.
6. Before changing settings, note the original values so you can restore them.

## Notes when switching
- Don't guess and enter the provider's settings values.
- Check the effect on other services such as Hikari Denwa and TV.
- Update the router firmware to the latest version.
- After switching, look not only at speed but at connection stability.
- Check the connections of family devices, game consoles, and IoT devices.

## When you get stuck
- If your equipment doesn't support the method, you may need to replace it.
- Tell the provider's support the device model and the values in the settings screen.
- Temporarily switch back to PPPoE to narrow down the cause.
- If speed doesn't improve, also check Wi-Fi, time of day, and the device.

## Summary

Methods differ by provider, and both router support and settings are needed. Test both IPv6 and IPv4 sites, and note your settings before switching.

## References

- Ministry of Internal Affairs and Communications "ICT policy": [Page](https://www.soumu.go.jp/menu_seisaku/ictseisaku/) (checked: 2026-12-13)
- NTT East "FLET'S Hikari Next": [Page](https://flets.com/flets-hikari/next/) (checked: 2026-12-13)
