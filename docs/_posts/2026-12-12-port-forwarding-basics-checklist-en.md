---
layout: post
title: "Checklist before setting up port forwarding"
description: "Key points to check before configuring port forwarding on your router to use home devices from outside: purpose, required ports, fixed IP, exposure risks, setup steps and how to undo it."
category: network
translation_key: port-forwarding-basics-checklist
lang: en
permalink: /en/2026/12/12/port-forwarding-basics-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-748.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/dp/B0CDWRJ32Q/?tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When you want to use your home NAS, remote desktop, VPN, game console or similar from outside while working from home, you consider port forwarding on your router. Port forwarding is a setting that sends traffic arriving from the internet to a fixed port on one specified device. First read [Home network security checks](/sns-affiliate-loop/en/2026/12/12/home-network-security-checklist/) and the [router admin settings checklist](/sns-affiliate-loop/en/2026/12/12/router-admin-settings-checklist/), and compare with the wider-exposure [DMZ settings checklist](/sns-affiliate-loop/en/2026/12/12/router-dmz-checklist/) to decide whether this method opens only the range you need.

This article separates what to decide before configuring from what to check afterward. Screen labels differ by model, so read them as they appear in your manual.

## Checks before you start

| Item | What to check |
| --- | --- |
| Purpose | Write out what you want to use from outside, and whether cloud storage, a VPN or the manufacturer's relay service could do instead |
| Required ports | Have you noted the protocol (TCP/UDP) and port numbers from the manual, the external and internal port numbers, and the IP address of the device you will use? |
| Fixed IP | Have you fixed the LAN-side IP address of the destination device with a DHCP reservation or manual setting, and noted the mapping to device name and MAC address? |
| Exposure risk | Assuming anyone can try to connect, have you checked the device's admin password, firmware, unnecessary services and sharing settings? |
| Setup steps | Have you confirmed where the port forwarding (virtual server) screen is in the admin UI, and how to specify external and internal ports and protocol? |
| How to undo | Have you exported and saved the settings before changes, and prepared the steps to disable or delete the forwarding rule you add? |

For purpose, write out what you want to use from outside, and also check whether cloud storage, a VPN or the manufacturer's relay service could replace it. Opening ports vaguely leaves unused ports exposed.

For required ports, note the protocol (TCP/UDP) and numbers listed in the manual. The external and internal numbers may differ, so check both.

A fixed IP is needed because if the destination IP changes, traffic reaches another device or forwarding stops. Fix it with a DHCP reservation or manual setting, and note the mapping to device name and MAC address.

Exposure risk starts the moment you open a port. Since anyone can try to connect, strengthen the admin password, update the firmware, and stop unnecessary services and sharing settings. With UPnP enabled, apps can open ports automatically, so review your everyday settings too.

For setup steps, look for items like "port forwarding" or "virtual server" in the admin UI. Specifying external port, internal IP, internal port and protocol is typical; many models can't assign the same external port to several devices, so check for duplicates.

For undoing, export the settings before changes and note the rule you add, screen included. When you no longer need it, disable or delete it to return to the original state.

## Checks after setup

1. Review the rule's external port, internal IP, internal port and protocol.
2. Try connecting to the service from outside your home (e.g. a mobile connection).
3. If you can't connect, check in order the device firewall, whether the service is running, and the fixed IP.
4. Look for unexpected access in the admin UI and device logs.
5. When finished, disable it and confirm it can't be reached from outside.

If you lose the connection, get into the admin UI over a wired connection and revert to the previous settings. Changing one thing at a time makes troubleshooting easier.

Related articles: [Checklist before setting up port triggering](/sns-affiliate-loop/en/2026/12/12/router-port-triggering-checklist/), and [Checklist before using smartphone tethering](/sns-affiliate-loop/en/2026/12/12/mobile-tethering-checklist/).

## Summary

- Write out the purpose and required ports, and first consider whether cloud or a VPN could replace it
- Fix the destination IP, tidy passwords and updates, then open only the minimum ports
- Record the settings, and when finished disable them and confirm the port can't be reached from outside

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations, etc.": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the Appropriate Introduction and Implementation of Telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
