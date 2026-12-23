---
layout: post
title: "Checks before reading your router's IPv6 firewall logs"
description: "Before reading IPv6 firewall logs, this organizes what is recorded, how to tell blocks from allows, how to spot false positives, saving logs, the order of response, and handling privacy."
category: network
translation_key: router-ipv6-firewall-log-checklist
lang: en
permalink: /en/2026/12/12/router-ipv6-firewall-log-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1245.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

The IPv6 firewall is the place that decides whether communication entering devices from outside is let through or stopped. The logs keep a record of those decisions. But home router logs have short retention and may disappear on reboot, so decide first what to look at and how to keep it. The overall settings are covered in [checks before changing your router's IPv6 firewall settings](/sns-affiliate-loop/en/2026/12/12/router-ipv6-firewall-checklist/), how to keep logs in [the pre-introduction checklist for reviewing router logs](/sns-affiliate-loop/en/2026/12/12/router-log-review-checklist/), and whole-home safety settings in [the checklist to confirm before introducing home network security settings](/sns-affiliate-loop/en/2026/12/12/home-network-security-checklist/).

Item names and their order differ by model, so read the following against what your admin screen actually shows.

## Checks before you start

| Item to check | What to confirm |
| --- | --- |
| Recorded items | Are date and time, source and destination addresses, ports, protocol, block or allow, and the target device displayed? |
| Telling blocks from allows | Have you checked in the manual what "allow"/"block" labels and color coding mean? |
| Spotting false positives | Do you understand that even normal communication can produce block records, and have you decided not to judge from a single line? |
| Saving logs | Do you know the retention period and capacity, overwrite conditions, and how to export or store externally? |
| Order of response | Have you decided to save the record before changing settings? |
| Privacy | Who do you share the addresses and device names in the logs with, and where do you store them? |

## Checks after you start looking at logs

### Telling blocks from allows

First confirm that the date and time are correct. If the clock is off, you can't tie the same event to other records. Next, read each line's "block"/"allow" together with source, destination and port. Blocks on ports not opened from outside are evidence that default blocking is working, and are not unusual. What deserves attention is an allow record for a destination or device you don't recognize, or repeated connections from the same source in a short time.

### Spotting false positives

Not every block record is an attack. There are also exchanges needed to make communication work, such as device update checks, time synchronization, printer discovery and neighbor discovery. Blocking ICMPv6 entirely can make communication unstable, so on a day with many blocks, recall which devices and apps were in use at that time and compare them with the device list. Judging by groups of the same source and port rather than a single line makes it easier.

### Saving logs and privacy

When you find a suspicious record, save the screen before changing settings. Add the date, model name and firmware version to the screenshot or export. IPv6 global addresses are a clue that can narrow down a user, and MAC addresses or device names may be included, so don't post them publicly; keep them in a password-protected place. When consulting the manufacturer or provider, send only the necessary range.

### Order of response

1. Confirm the time, and identify devices in the list by MAC address
2. Save the records that concern you
3. Change the admin password and update the firmware
4. Disable remote admin access and unneeded allow rules
5. If there is an unfamiliar device, change the Wi-Fi password and reset if necessary

Resetting erases the logs, so keep your records first.

## Summary

- Before looking, check what is recorded, how to distinguish blocks from allows, false positives, how to save, the order of response, and privacy
- Don't judge by the number of blocks alone; compare time, device and destination, and look at groups rather than single lines
- Save records first, don't publish them, and keep them in a password-protected place

## References

- IETF "RFC 4890: Recommendations for Filtering ICMPv6 Messages in Firewalls": [Page](https://www.rfc-editor.org/rfc/rfc4890.txt) (checked: 2026-12-13)
- NIST "SP 800-41 Rev. 1: Guidelines on Firewalls and Firewall Policy": [Page](https://csrc.nist.gov/publications/detail/sp/800-41/rev-1/final) (checked: 2026-12-13)
