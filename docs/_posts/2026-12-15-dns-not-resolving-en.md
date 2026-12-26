---
layout: post
title: "Isolating name resolution problems — checking DNS in order"
description: "When names won't resolve, a step-by-step check of whether IP addresses connect, the DNS cache, DNS server settings, and the router side."
category: network
translation_key: dns-not-resolving
lang: en
permalink: /en/2026/12/15/dns-not-resolving/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52012.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=dns%20not%20resolving&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

You may see "server not found" while Wi-Fi itself is connected. What to suspect then is DNS, which handles name resolution. If you check whether connecting by IP address works, you can see where the problem is.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="When names won't resolve, check IP connection, cache, DNS settings, and router in that order">
<defs><marker id="arr52012" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. IP connection check</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52012)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Cache</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52012)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. DNS settings</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52012)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Router side</text>
</svg>
<figcaption>When a name won't open, whether the number still does tells you if it is a DNS problem.</figcaption>
</figure>

## Check whether the IP address connects

First, check whether you can reach the other side by the numbers of the IP address rather than the name. On Windows, use `ping` in Command Prompt to check whether there is a response from the default gateway or the DNS server. Checking the current IP address and DNS server with `ipconfig` is the starting point. If the number connects but the name won't open, it isn't the line or Wi-Fi but the name resolution side.

## Clear the DNS cache

If an old result stays in the cache, name resolution can fail, for example right after a destination's address changed. On Windows, `ipconfig /flushdns` clears the DNS client cache. Microsoft Learn's explanation of `ipconfig` also lists this option. After clearing, reopen the page in the browser.

## Try resolving the name directly

`nslookup` lets you see what the DNS server returns for a given name. Microsoft Learn's explanation of `nslookup` describes how to query a DNS server. If the result is that the name can't be resolved or it times out, suspect the DNS server's settings or response. Google Public DNS's troubleshooting also walks through checking whether a DNS query is reaching the server.

## Look at the DNS server settings and the router side

If the IP address is obtained automatically, the DNS server is normally also handed out by the router. If you have manual DNS settings on the PC, try temporarily returning them to automatic. If no device can resolve names, the router's DNS settings or a router restart sometimes resolves it. If trouble started right after a settings change, put that change back first.

## Narrowing it down by symptom

| Symptom | Suspect | What to check |
| --- | --- | --- |
| Only names won't open | DNS cache, settings | `ipconfig /flushdns`, back to automatic |
| IP doesn't connect either | Line, Wi-Fi | Response to the gateway with `ping` |
| Only certain sites won't open | Their name resolution | Whether `nslookup` resolves it |
| No device can open | Router side | DNS settings and restart |

## Summary

- When names won't open, first check whether the IP address connects
- See the current settings with `ipconfig`, and clear the cache with `/flushdns`
- Check the DNS server's response with `nslookup`
- If it happens on all devices, check the router's settings and restart

For checking the line itself, see [choosing a home internet line](/sns-affiliate-loop/en/2026/12/09/iteration-068-home-internet-line/); for the home's whole network environment, see [home office network](/sns-affiliate-loop/en/2026/12/09/iteration-139-home-office-network/).

Related reading: [When a VPN won't connect](/sns-affiliate-loop/en/2026/12/15/vpn-connection-fails/), [When the LAN cable light doesn't come on](/sns-affiliate-loop/en/2026/12/15/lan-cable-link-light/), [Isolating remote desktop lag](/sns-affiliate-loop/en/2026/12/15/remote-desktop-lag/), [When IPv6 won't connect](/sns-affiliate-loop/en/2026/12/15/ipv6-connection-trouble/), and [when the 5GHz SSID is invisible](/sns-affiliate-loop/en/2026/12/15/wifi-5ghz-invisible/).

## References

- Microsoft Learn "ipconfig": [Page](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig) (checked: 2026-12-15)
- Microsoft Learn "nslookup": [Page](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup) (checked: 2026-12-15)
- Google for Developers "Troubleshooting | Public DNS": [Page](https://developers.google.com/speed/public-dns/docs/troubleshooting) (checked: 2026-12-15)
