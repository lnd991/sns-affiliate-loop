---
layout: post
title: "Reviewing your DNS settings — what to check at home and how to revert"
description: "When reviewing DNS settings, a step-by-step check of recording the current values, where they are set (PC, router, device), what to look at first, and testing and reverting after a change."
category: network
translation_key: dns-settings-review
lang: en
permalink: /en/2026/12/15/dns-settings-review/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52085.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Switching lines, replacing the router, adding a work device. Around occasions like these, DNS settings alone can be left stale. The point of a review is not to install a "faster setting" but to understand what is set where now, and to reduce unexplained overrides. The premise is to make it possible to revert before you change anything. This article contains affiliate advertising (product links).

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Reviewing DNS settings goes in the order: record, check the current state, priority items, change one at a time, verify and record">
<defs><marker id="arr-dns-settings-review" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="136" height="60" rx="10" fill="#312e81"/>
<text x="76" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. Record</text>
<path d="M144 75H168" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-dns-settings-review)"/>
<rect x="168" y="45" width="136" height="60" rx="10" fill="#312e81"/>
<text x="236" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. Current state</text>
<path d="M304 75H328" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-dns-settings-review)"/>
<rect x="328" y="45" width="136" height="60" rx="10" fill="#312e81"/>
<text x="396" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. Priority items</text>
<path d="M464 75H488" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-dns-settings-review)"/>
<rect x="488" y="45" width="136" height="60" rx="10" fill="#312e81"/>
<text x="556" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. One at a time</text>
<path d="M624 75H648" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-dns-settings-review)"/>
<rect x="648" y="45" width="136" height="60" rx="10" fill="#312e81"/>
<text x="716" y="82" text-anchor="middle" fill="#ffffff" font-size="15">5. Verify and record</text>
</svg>
<figcaption>Record before changing, work through the high-priority items one at a time, and update the record when done.</figcaption>
</figure>

## Record the current settings before reviewing

On Windows, running `ipconfig /all` in Command Prompt lists the settings for each adapter, including the DNS server addresses. Microsoft Learn's explanation also describes ipconfig as a command for displaying TCP/IP settings and updating DNS settings. Open the router's admin page and the phone's Wi-Fi settings too, and note the current values in the same way. Google Public DNS's steps also recommend writing down the current server addresses before changing. Keeping a note of three things - date, reason, original value - speeds up the decision to revert if something goes wrong.

## Settings live in three layers: PC, router, device

DNS is not set in just one place. There are several layers: values the router hands out to all devices via DHCP, values entered manually on the PC, and a phone's "Private DNS" or a browser's DoH (DNS over HTTPS). Cloudflare's 1.1.1.1 guide also explains that by default the ISP's DNS server is used, and that you can choose where to change it per device or router. If a manual setting remains on the PC, it can take priority over the router's values. First sort out, layer by layer, whether each is automatic or manual, and also check that you haven't put the same DNS address as both primary and secondary. Google likewise advises setting at least two addresses for reliability and not using the same value twice.

## Items to look at first

Don't change everything at once; check in this order.

- Is there a manual setting left with no reason? (Basically return to automatic and watch.)
- Is an old provider's or old router's address left in either IPv4 or IPv6?
- Is the secondary unset, or the same value as the primary?
- Are VPN, browser, or device settings overriding DNS?
- Does the same symptom appear on family devices too?

Router-side check items are covered in [reviewing router settings](/sns-affiliate-loop/en/2026/12/15/router-settings-review/), and Wi-Fi-side settings are covered in the article on reviewing Wi-Fi settings.

## Decide where to look from the symptom

DNS splits into resolvers, which handle queries on your behalf, and authoritative servers, which hold domain information (RFC 1034). Whether only one site is odd or all names won't resolve changes where you suspect.

| Symptom | Where to look first | What to check |
| --- | --- | --- |
| No device can resolve names | Router | Upstream DNS, restart |
| Only one PC | PC settings | Manual DNS, VPN, hosts |
| Only certain sites won't open | Device, browser | Cache, DoH, private DNS |
| Trouble right after a change | The last change | Revert to the original value |
| Only fails when out and about | Device | Per-network settings |

## Change one at a time, then verify and record

After changing, clear the DNS cache with `ipconfig /flushdns` and reopen in the browser. Microsoft Learn also explains clearing the cache for DNS troubleshooting. Google's steps describe trying whether a name opens and whether an IP address opens. If the IP opens but the name doesn't, suspect the DNS settings. If neither opens, check the line or Wi-Fi first. Isolating name resolution is summarized in [when names won't resolve](/sns-affiliate-loop/en/2026/12/15/dns-not-resolving/). If a problem appears after using it for a while, revert, and finally update the record with the change date, values, and reason.

## Summary

- A review starts not with changing but with recording the current values on PC, router, and devices
- Return manual settings to automatic if there is no reason, and look at both IPv4 and IPv6
- Use a different address for primary and secondary, and check the override source layer by layer
- Change one at a time, pairing cache clearing with checking both name and IP
- If there's a problem, revert and update the change date, values, and reason

## References

- Google for Developers "Get Started | Public DNS": [Page](https://developers.google.com/speed/public-dns/docs/using) (checked: 2026-12-15)
- Cloudflare Docs "Set up | 1.1.1.1": [Page](https://developers.cloudflare.com/1.1.1.1/setup/) (checked: 2026-12-15)
- Microsoft Learn "ipconfig": [Page](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig) (checked: 2026-12-15)
- RFC 1034 "Domain Names - Concepts and Facilities": [Page](https://www.rfc-editor.org/rfc/rfc1034.html) (checked: 2026-12-15)
