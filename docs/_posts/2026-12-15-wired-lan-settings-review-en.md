---
layout: post
title: "Reviewing wired LAN settings — checking link speed, IP acquisition and power saving in order"
description: "When wired LAN is slow or unstable: record the current state, then check link speed and cable, how the IP address is obtained, speed, power saving and driver, and verify after changes."
category: network
translation_key: wired-lan-settings-review
lang: en
permalink: /en/2026/12/15/wired-lan-settings-review/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52083.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=LAN%E3%82%B1%E3%83%BC%E3%83%96%E3%83%AB&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Wired LAN is often assumed to be "fast and stable once the cable is plugged in", but actual speed and stability depend on a combination of factors: link speed, how the IP address is obtained, the adapter's power-saving settings, and the router's ports. When it feels slow or drops, the shortcut is not to change everything at once but to record the current state and check one item at a time.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Reviewing wired LAN goes in the order: record, link state, IP settings, speed and driver, verify and restore">
<defs><marker id="arr-wired-lan-settings-review" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="73" y="82" text-anchor="middle" fill="#ffffff" font-size="14">1. Record</text>
<path d="M143 75H167" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wired-lan-settings-review)"/>
<rect x="170" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="235" y="82" text-anchor="middle" fill="#ffffff" font-size="14">2. Link state</text>
<path d="M305 75H329" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wired-lan-settings-review)"/>
<rect x="332" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="397" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. IP settings</text>
<path d="M467 75H491" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wired-lan-settings-review)"/>
<rect x="494" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="559" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. Speed &amp; driver</text>
<path d="M629 75H653" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wired-lan-settings-review)"/>
<rect x="656" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="721" y="82" text-anchor="middle" fill="#ffffff" font-size="14">5. Verify &amp; restore</text>
</svg>
<figcaption>Change only one thing at a time. Keeping the pre-change values lets you revert if it doesn't improve.</figcaption>
</figure>

## First record the current state

First, preserve the current state as it is. On Windows, running `Get-NetAdapter` in PowerShell shows basic information such as adapter name, status and link speed. Then `Get-NetIPConfiguration -Detailed` shows the IP address, DNS servers, and whether it is DHCP or static. Microsoft's documentation describes the former as getting the adapter's basic properties and the latter as getting detailed IP configuration including DHCP state.

Screenshots are fine too. Noting "when, what changed, original value" lets you narrow the cause later.

## Check link state and cable

Next, check whether the adapter status is "Up" and whether the link speed is lower than expected. If it is low, suspect the physical connection before settings. Isolate one step at a time: try another cable, plug into another LAN port on the router, remove any hub in between once and connect directly.

Also check that the connector clip isn't broken and that the cable isn't pinched by a desk leg or door. Even with no visible problem, replacing it sometimes helps, so a spare cable speeds up your judgment.

## Review how the IP address is obtained

If the IP address starts with 169.254, DHCP probably failed and the device has a link-local address valid only within the same link. RFC 3927 says 169.254/16 is limited to communication within the same link, and manual or DHCP server assignment is not recommended. Detailed isolation of this symptom is collected in [Isolating when no IP address is obtained](/sns-affiliate-loop/en/2026/12/15/iteration-162-network-ip-not-assigned/).

On a normal home LAN, the PC should basically use automatic acquisition via DHCP. If you set a static IP, check that no other device uses the same address and that it doesn't overlap the router's pool. DHCP lends addresses for a fixed period (RFC 2131), and the state can change when the router restarts or the lease is renewed.

## Check speed, power saving and driver

From the network adapter in Device Manager, check advanced settings and power management. Leave speed and duplex on automatic (auto-negotiation) unless there is a special reason, and if you do fix them, match the settings on both ends.

If the setting that turns off the adapter to save power is enabled, brief disconnects can happen. For drivers, check the PC maker's or chip maker's official support site for the one matching your model. Make changes one at a time, and after each one look for differences with a speed test or a web meeting.

## Check ports and settings on the router

Connect the PC to the router's LAN port, and the router to the wall line via the WAN port. If there are several LAN ports, simply swapping and comparing gives you a clue. In the admin screen, check items that could affect wired connections: LAN-side DHCP, QoS (priority control), power-saving (eco) mode and so on. For reviewing all settings, [Reviewing router settings](/sns-affiliate-loop/en/2026/12/15/router-settings-review/) is helpful; for the Wi-Fi side, [Reviewing Wi-Fi settings](/sns-affiliate-loop/en/2026/12/15/smartphone-wifi-settings-review/) is helpful.

## Verify so you can revert after changes

After a change, try a speed test, a web meeting, a large file transfer and so on under the same conditions, and record the results. Revert settings that didn't improve things. If the cause is a carrier-side outage or congestion on the line itself, changing LAN settings won't help, so use the isolation results as grounds for choosing who to contact.

## Summary

- Review in the order: record, link state, IP settings, speed and driver, verify
- When link speed is low, swap cable and port before settings and compare
- An address starting with 169.254 suggests DHCP may have failed
- Change only one thing at a time, and keep the original value and result

Also worth reading: [Making wired LAN settings reversible — recording PC adapter settings and rolling back](/sns-affiliate-loop/en/2026/12/15/wired-lan-rollback/)

## References

- Microsoft Learn "Get-NetAdapter": [Page](https://learn.microsoft.com/ja-jp/powershell/module/netadapter/get-netadapter) (checked: 2026-12-15)
- Microsoft Learn "Get-NetIPConfiguration": [Page](https://learn.microsoft.com/ja-jp/powershell/module/nettcpip/get-netipconfiguration) (checked: 2026-12-15)
- RFC 3927 "Dynamic Configuration of IPv4 Link-Local Addresses": [Page](https://www.rfc-editor.org/rfc/rfc3927) (checked: 2026-12-15)
- RFC 2131 "Dynamic Host Configuration Protocol": [Page](https://www.rfc-editor.org/rfc/rfc2131) (checked: 2026-12-15)
