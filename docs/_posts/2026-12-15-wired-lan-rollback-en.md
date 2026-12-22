---
layout: post
title: "Making wired LAN settings reversible — recording PC adapter settings and rolling back"
description: "The items to record before changing wired LAN settings, plus the cautions and order for restoring DHCP, metrics, MTU and more to their original values."
category: network
translation_key: wired-lan-rollback
lang: en
permalink: /en/2026/12/15/wired-lan-rollback/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52105.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=LAN%E3%82%B1%E3%83%BC%E3%83%96%E3%83%AB&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Wired LAN settings are easy to forget once you change them. PC adapter settings in particular are scattered deep in the interface: DHCP on or off, static IP, metrics, power saving. If the connection gets flaky during remote work and you want to revert it, you can't if you don't know the original values. Here are the items to record before changing wired LAN settings, and the order for rolling back.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Rolling back wired LAN settings goes in the order: record, change one, check, restore, log">
<defs><marker id="arr-wired-lan-rollback" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="78" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. Record</text>
<path d="M153 75H183" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wired-lan-rollback)"/>
<rect x="188" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="258" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. Change one</text>
<path d="M333 75H363" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wired-lan-rollback)"/>
<rect x="368" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="438" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. Check</text>
<path d="M513 75H543" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wired-lan-rollback)"/>
<rect x="548" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="618" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. Restore</text>
<path d="M693 75H723" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wired-lan-rollback)"/>
<rect x="728" y="45" width="64" height="60" rx="10" fill="#312e81"/>
<text x="760" y="82" text-anchor="middle" fill="#ffffff" font-size="15">5. Log</text>
</svg>
<figcaption>Change and roll back one thing at a time. One round of work includes leaving the recorded values and results behind.</figcaption>
</figure>

## Split what you may restore into three layers

Wired LAN "settings" have three places to restore: PC adapter settings (IP acquisition method, metric, MTU, power saving), the adapter driver, and router-side LAN settings. If you don't keep track of what you changed, restoring only the PC may not fix it. Router-side rollback is covered in [Restoring router settings](/sns-affiliate-loop/en/2026/12/15/router-rollback/).

## Items to record before changing

PowerShell makes it harder to mistype values than screenshots. First, keep the current state as it is.

| Item | Example command to record | Caution when restoring |
| --- | --- | --- |
| Adapter name, status, link speed | `Get-NetAdapter` | Compare whether status is Up and speed hasn't dropped |
| IP address, DNS, DHCP state | `Get-NetIPConfiguration -Detailed` | Tell static apart from automatic |
| DHCP, metric, MTU | `Get-NetIPInterface` | Also record whether the metric is automatic |

Microsoft's documentation explains that Get-NetAdapter gets the adapter's basic properties, Get-NetIPConfiguration with `-Detailed` gets details including DHCP state, and Get-NetIPInterface gets interface settings including DHCP and metrics. Save the output to a text file and add "date changed, reason, original value".

## Cautions when restoring

You can restore values with `Set-NetIPInterface`, but there are pitfalls. First, the official documentation states that running it without parameters sets properties for every IP interface on the computer. Always narrow the target with `-InterfaceIndex` or `-InterfaceAlias`.

Second, fixing the metric automatically disables automatic calculation (AutomaticMetric). If it was automatic before, restore not only the number but also `-AutomaticMetric Enabled`.

Third, DHCP changes persist across reboots and are kept only in the active policy store. To avoid restoring in the wrong place, confirm with Get-NetIPInterface that `-Dhcp Enabled` has returned it to automatic acquisition.

Adding `-WhatIf` before running lets you see only "what would change" without changing anything. Take this extra step before rushing in. [Reviewing wired LAN settings](/sns-affiliate-loop/en/2026/12/15/wired-lan-settings-review/) is also helpful for organizing what to change.

## Order of rollback

Restore from the least impactful item, one at a time. Compare the list of changed values with the current state, check with `-WhatIf`, and apply just one. After each, check the result with Get-NetIPConfiguration and Get-NetIPInterface, and move to the next item if it didn't improve. If you updated the driver, record its version in Device Manager before touching settings and confirm whether it can be rolled back.

## What to check after restoring

Once the connection is back, check that an IP address is obtained, that DNS resolves, and that the link speed is as before, then update your notes. If you leave "date restored, value restored, result", you won't take the same detour next time the symptom appears. If the cause is a cable or port, [Isolating the link lamp](/sns-affiliate-loop/en/2026/12/15/lan-cable-link-light/) is also helpful.

## Summary

- Restore wired LAN in three layers: PC settings, driver, router
- Record before changing with Get-NetAdapter, Get-NetIPConfiguration -Detailed and Get-NetIPInterface
- Narrow the target for Set-NetIPInterface and check with -WhatIf before running
- When restoring the metric, restore the AutomaticMetric state too
- Record the restored values and results for the next diagnosis

## References

- Microsoft Learn "Get-NetAdapter": [Page](https://learn.microsoft.com/en-us/powershell/module/netadapter/get-netadapter) (checked: 2026-12-15)
- Microsoft Learn "Get-NetIPConfiguration": [Page](https://learn.microsoft.com/en-us/powershell/module/nettcpip/get-netipconfiguration) (checked: 2026-12-15)
- Microsoft Learn "Get-NetIPInterface": [Page](https://learn.microsoft.com/en-us/powershell/module/nettcpip/get-netipinterface) (checked: 2026-12-15)
- Microsoft Learn "Set-NetIPInterface": [Page](https://learn.microsoft.com/en-us/powershell/module/nettcpip/set-netipinterface) (checked: 2026-12-15)
