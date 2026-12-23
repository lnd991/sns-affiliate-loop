---
layout: post
title: "Making router settings reversible — recording before changes, backups, and the order for rolling back"
description: "Before changing router settings, this organizes the procedure for creating a state you can return to, in the order of recording the current state, saving the settings file, narrowing changes to one at a time, and how to roll back when you can't connect."
category: network
translation_key: router-rollback
lang: en
permalink: /en/2026/12/15/router-rollback/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52103.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

A router settings change takes only minutes when it goes well, but when you can't connect, the work stops. In remote work, both web meetings and file exchanges ride on one router, so creating a reversible state beforehand matters more than the change itself. We organize this in the order of recording before the change, backup, how to proceed with changes, and how to roll back.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Router settings proceed in the order of record, backup, change only one, verify, and roll back or confirm">
<defs><marker id="arr-router-rollback" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="80" y="82" text-anchor="middle" fill="#ffffff" font-size="14">1. Record</text>
<path d="M155 75H165" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-rollback)"/>
<rect x="170" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="240" y="82" text-anchor="middle" fill="#ffffff" font-size="14">2. Backup</text>
<path d="M315 75H325" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-rollback)"/>
<rect x="330" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="400" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. Change only one</text>
<path d="M475 75H485" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-rollback)"/>
<rect x="490" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="560" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. Verify</text>
<path d="M635 75H645" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-rollback)"/>
<rect x="650" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="720" y="82" text-anchor="middle" fill="#ffffff" font-size="14">5. Roll back / confirm</text>
</svg>
<figcaption>Record and back up before the change, try only one change at a time, and if there is a problem, return to the previous state.</figcaption>
</figure>

## Record "the original state" before changing

After logging in to the admin screen, take screenshots of the screens you are about to touch: SSID, encryption method and password, DHCP, static IP, port forwarding, remote management, and so on. Noting values as "item name, original value, date changed, reason" saves you the trouble of searching when rolling back. Screen names differ by model, so note them together with the terminology from the manual. For priorities when reviewing, [the article on reviewing router settings](/sns-affiliate-loop/en/2026/12/15/router-settings-review/) is useful. Apple's support page also recommends backing up existing settings before changing them and making them restorable if needed.

## Export the settings file and keep it elsewhere

If the admin screen has "Backup", "Save settings", or "Export", write the current settings to a file. Names differ by model, so check the manual. The file often contains Wi-Fi and admin passwords, so don't put it in a shared folder; keep it in an encrypted location or a password manager. Include the date and firmware version in the file name to distinguish generations. Restoring may only be accepted with the same model and firmware line, so save separately before and after updates. The items to check are gathered in [the checklist before backing up router settings](/sns-affiliate-loop/en/2026/12/12/router-backup-config-checklist/). For items that can't be exported, read the notes and fill them in with your own notes.

## One change at a time, in the order that is easiest to undo

If you change multiple items at once, you won't know the cause when you can't connect. Make only one change at a time and check the connection after each. Work from a wired-LAN PC, which is unlikely to lock you out. The order is from items with the least impact: start with DNS and port forwarding, and leave SSID and encryption method for last. Changing those disconnects devices, and rolling back also requires touching the devices.

| Item to change | Likely impact | Preparation to roll back |
| --- | --- | --- |
| DNS / port forwarding | Only certain sites or apps don't connect | Note the original values |
| Admin screen password | You can't log in | Store the new value immediately |
| SSID / encryption method | All devices are disconnected | Wired PC and the original values at hand |
| Firmware update | Settings reset, reboot | Save the file before updating |

## How to roll back when you can't connect

First, try whether you can get into the admin screen over wired LAN. If you can, restore the exported settings file or return to the recorded original values. If you can't, restart the router, and if that still doesn't work, initialize it following the manual and reconfigure while looking at your notes. Initializing erases the settings, so the backup file and notes are the last route to roll back. On the device side, as Apple explains, deleting the previous network and connecting again makes the new settings take effect. The idea of "roll back unless you can confirm it works" is also defined in the network device configuration protocol (NETCONF) as candidate configuration, commit, and rollback on failure (RFC 6241). If you changed Wi-Fi-side settings, see [the article on reviewing Wi-Fi settings](/sns-affiliate-loop/en/2026/12/15/wifi-settings-review/) as well.

## Confirm that you rolled back

1. Can you log in to the admin screen, and is the password as expected?
2. Do the PC and smartphone connect to Wi-Fi?
3. Do web meetings and video work?
4. Are the items you wanted to roll back (such as port forwarding) at their original values?
5. Has the firmware version not changed?

If some devices still can't connect, besides restarting, make them forget the network and rejoin it. The Ministry of Internal Affairs and Communications' household guidelines also mention checking settings regularly. Update your records after rolling back as well.

## Summary

- Before changing, keep both screen records and a settings file
- Save the settings file to a separate encrypted location, with the date and version
- Change one thing at a time, starting with items of small impact
- When you can't connect, get back in over wired, and be ready to restore or initialize and reconfigure
- After rolling back, verify the connection and settings, and update your records

## References

- Apple Support "Recommended settings for Wi-Fi routers and access points": [Page](https://support.apple.com/en-us/102766) (checked: 2026-12-15)
- Ministry of Internal Affairs and Communications "Safe Use of Wireless LAN (Wi-Fi) (Ensuring Security)": [Page](https://www.soumu.go.jp/main_sosiki/cybersecurity/wi-fi/) (checked: 2026-12-15)
- IETF RFC 6241 "Network Configuration Protocol (NETCONF)": [Page](https://www.rfc-editor.org/rfc/rfc6241) (checked: 2026-12-15)
