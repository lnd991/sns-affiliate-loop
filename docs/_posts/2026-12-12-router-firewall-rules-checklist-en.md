---
layout: post
title: "Checklist before changing your router's firewall settings"
description: "Before changing a router's firewall: recording the current settings, how to allow only what is needed, the difference from port forwarding, reading logs, and checks and reverting after changes."
category: network
translation_key: router-firewall-rules-checklist
lang: en
permalink: /en/2026/12/12/router-firewall-rules-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-920.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

A router's firewall decides whether incoming traffic from outside is passed or stopped. Before changing settings, checking what is currently allowed and why that permission exists helps you avoid opening unnecessary holes. For basic admin screen operation, see [Checklist for reviewing initial router settings](/sns-affiliate-loop/en/2026/12/12/router-admin-settings-checklist/); for letting traffic through to a specific device, see [Port forwarding checks](/sns-affiliate-loop/en/2026/12/12/port-forwarding-basics-checklist/); and for automatic opening via UPnP, see the [UPnP security checks](/sns-affiliate-loop/en/2026/12/12/upnp-security-checklist/).

Screen names and item order differ by model. The following is a general procedure, so read it as it appears in your manual and screens.

## Checks before you start

Before touching anything, check the following items in order.

| Item | What to check |
| --- | --- |
| Current settings | Names of enabled rules, source, destination, port number, protocol, allow or deny |
| Saving settings | Can you export the settings file, or did you keep screenshots somewhere else? |
| Necessary traffic | Which devices or apps communicate with the outside, and can you explain why? |
| Relationship with port forwarding | Are both forwarding and firewall permission needed, and is UPnP opening things automatically? |
| Logs | Are logs enabled, the retention period and capacity, and can you read the records of denies and allows? |
| How to revert | Have you noted the values before changes, and decided a way to revert other than a reset? |

### Record the current settings

Write out each enabled rule line by line. Note not just the name but the source, destination, port number, protocol (TCP or UDP), allow or deny, and enabled or disabled. If there is an export feature, save the file, and keep screenshots of the screens. Save them not on the router itself but in another place such as a PC or cloud. This record is what you rely on when restoring later.

### Allow only what is needed

Delete rules whose purpose you can't explain. Avoid broad rules like "allow all" or "any source to any destination", and narrow to the necessary ports and destination devices. Even for temporary openings, note what you are checking and delete it when done. If the model supports day-of-week or time restrictions, use those too.

### The difference from port forwarding

Port forwarding sends traffic arriving from outside to a specific internal device. The firewall is the filter that allows or blocks that traffic. To connect to a server or device from outside, you may need both the forwarding destination and the firewall permission. If you set only forwarding but the firewall blocks it, traffic won't get through. With UPnP enabled, apps can change both automatically, so also check that unexpected forwards or permissions haven't increased.

### Reading logs

The admin log lists time, source, destination, port, protocol and whether allowed or denied. First check whether logging is enabled and the retention period and capacity. It is common for large numbers of unsolicited connection attempts from outside to be denied. What deserves attention is allowed connections from outside that you don't recognize. Don't panic at a high number of denies; check whether the destination is your device and the port belongs to a service you remember.

## Checks after setup

1. Try normal web browsing, email, web meetings and video.
2. Confirm that the traffic you allowed (VPN, games, file sharing, etc.) actually passes.
3. From another device, check that traffic you never allowed is blocked.
4. Review that the rule list in the admin screen matches the intended state.
5. Check whether the log shows any allowed connections you don't recognize.

If communication stops, revert one item at a time based on your records and backup. If you can't get into the admin screen, connect by wire, and if that fails, reset the device as a last resort. Since a reset requires reconfiguration, check your records first.

## Summary

- Before changes, record the enabled rules and settings and save them somewhere other than the router itself
- Delete permissions you can't explain, and narrow to the necessary ports and destination devices
- Remember that forwarding and permission are separate settings; after changes, check communication and logs, and keep it revertible

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the Appropriate Introduction and Implementation of Telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
