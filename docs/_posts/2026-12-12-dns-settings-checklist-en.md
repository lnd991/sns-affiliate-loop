---
layout: post
title: "How to check DNS settings when a site won't open or is slow"
description: "Only one site won't open, nothing connects after switching Wi-Fi, only the first load is slow. In these cases, suspect DNS and check your current values, compare with nslookup, clear the cache, and change DNS temporarily and restore it."
category: network
translation_key: dns-settings-checklist
lang: en
permalink: /en/2026/12/12/dns-settings-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-926.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/dp/B0CDWRJ32Q/?tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When a website won't open or is slow, changing DNS right away is not a good idea. DNS is the system that converts domain names into IP addresses. First, determine whether the cause is DNS, your connection, or the site itself. This article contains affiliate advertising (product links).

## Signs that suggest DNS

- Only one site won't open: possibly that site's outage or cache. If others open, suspect the site.
- Nothing opens: one of your device's DNS, the router, or the connection.
- Only right after switching Wi-Fi: DNS settings per connection, or VPN effects.
- Only the first load is slow: possibly name resolution or cache.
- Content is heavy: also suspect the connection or the server. For how to measure, see [the pre-purchase checklist for home network speed testing](/sns-affiliate-loop/en/2026/12/12/home-network-speed-test-checklist/).

## Checking your current DNS settings

On Windows, run `ipconfig /all` in Command Prompt and look at "DNS Servers". You can also check in Settings > Network & internet > adapter > "DNS server assignment", or list them in PowerShell with `Get-DnsClientServerAddress`.

On macOS, it's System Settings > Network > service > Details > DNS.

Write the values down along with a screenshot. Manual settings, VPNs, or the browser's "secure DNS" may remain and override them.

## Which takes priority: router or OS

DNS you set manually on the device usually takes priority over the DNS the router hands out. Router settings affect all devices, and a VPN or the browser's DoH (DNS over HTTPS) may override even that. Change one place at a time and record it. For the router side, also see [the pre-purchase check for changing router DNS settings](/sns-affiliate-loop/en/2026/12/12/router-dns-settings-checklist/).

## Comparing with nslookup

Query your current DNS with `nslookup example.com`, and compare with another DNS using `nslookup example.com 8.8.8.8`.

- Both the same: DNS isn't necessarily the cause.
- Only the current one fails: a problem with the current DNS or route.
- Both fail: possibly the domain or connection.
- Always slow: name resolution is slow.

Note the error messages (timed out, Nonexistent domain, etc.).

## Temporarily switching to public DNS

One way to isolate the issue is to try 8.8.8.8 or 1.1.1.1. Record the original values and try it on just one device. If the site opens, DNS is likely the cause, but before continuing to use it, check the provider's privacy policy and the impact on company systems, email, and VPN, and restore the original settings when you're done.

## Clearing the DNS cache

On Windows, clear it with `ipconfig /flushdns` and check with `ipconfig /displaydns`. On macOS, check after reconnecting the network or restarting following a settings change.

## What to check before changing

- What you want to fix
- The values before the change and how to restore them
- The range of affected devices
- Your provider's recommended settings
- Impact on company systems, email, and VPN

If you change it with no purpose other than "it will probably be faster", you lose track of the cause.

## Security notes

DoH encrypts queries over HTTPS and prevents interception. However, when a browser uses its own DoH, the OS DNS settings appear not to take effect. Public DNS receives the names you query, so read the provider's explanation of how records are handled. It's also important not to casually install "DNS speeding-up" tools.

## It might be a site or provider outage

If it's only one site, check that site's status information and try another connection such as tethering. If nothing opens, check your provider's outage information and restart the router just once. Rather than repeatedly resetting, note the results of your isolation and contact support.

## Summary

- Narrow down from symptoms whether it is DNS
- Record current values before changing
- Compare with another DNS using nslookup
- Restore temporary changes
- Watch for DoH or VPN overrides

## References

- JPNIC "What is DNS": [Page](https://www.nic.ad.jp/ja/basics/beginners/dns.html) (checked: 2026-12-12)
- Apple "Change DNS settings on Mac": [Page](https://support.apple.com/ja-jp/guide/mac-help/mh14127/mac) (checked: 2026-12-12)
- Microsoft "ipconfig": [Page](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-commands/ipconfig) (checked: 2026-12-12)
- Microsoft "nslookup": [Page](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-commands/nslookup) (checked: 2026-12-12)
- Microsoft "Get-DnsClientServerAddress": [Page](https://learn.microsoft.com/ja-jp/powershell/module/dnsclient/get-dnsclientserveraddress) (checked: 2026-12-12)
- Microsoft "Secure DNS client over HTTPS (DoH) on Windows Server 2022": [Page](https://learn.microsoft.com/ja-jp/windows-server/networking/dns/doh-client-support) (checked: 2026-12-12)
