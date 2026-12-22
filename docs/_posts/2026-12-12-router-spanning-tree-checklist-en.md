---
layout: post
title: "Checklist before configuring spanning tree (STP)"
description: "Before enabling or configuring spanning tree (STP), this guide covers where loops occur, what STP does and does not prevent, temporary disconnects when enabling it, how to verify, which devices to configure, and how to revert."
category: network
translation_key: router-spanning-tree-checklist
lang: en
permalink: /en/2026/12/12/router-spanning-tree-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-975.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

Connecting two wired switches, or plugging two cables into the same device, can create a "loop" where frames keep circling. Once a loop forms, communication becomes extremely slow within seconds, and sometimes everything stops. STP (spanning tree) is a mechanism that automatically blocks part of the paths between switches to prevent such loops.

However, enabling STP can temporarily stop communication right after a cable is plugged in or when the path changes. Misconfiguration can even cut off devices you need. Before working, also check [How to choose a network switch (hub)](/sns-affiliate-loop/en/2026/12/12/network-switch-selection-checklist/), [Checklist for checking initial settings in the router admin screen](/sns-affiliate-loop/en/2026/12/12/router-admin-settings-checklist/), and [What to check before using a wall LAN outlet](/sns-affiliate-loop/en/2026/12/12/ethernet-wall-port-checklist/) for the devices, admin operations, and wall jack wiring respectively.

STP is mainly a switch feature, and home routers often do not even have the item. Read the following as a general checking flow and adapt it to the actual screen names.

## What to check before setup

| Item | What to check |
| --- | --- |
| Where loops occur | Two cables into the same switch or router, two cables between switches, the same device connected twice via a wall outlet and Wi-Fi |
| What STP prevents | STP prevents broadcast storms from wired loops. Know that it does not prevent duplicate IP addresses, configuration mistakes, or loops in the wireless segment |
| Impact of enabling | Can communication stop for tens of seconds (a few seconds on some models) right after plugging in a cable or on a path change? Is there a setting to shorten the wait on device ports (edge port, etc.)? |
| How to verify | Can the admin screen or command line show the root bridge, port roles (Root/Designated/Alternate), and states (Forwarding/Blocking)? |
| Devices to configure | Can STP be configured only on a managed switch? Unmanaged switches and routers often cannot change it even if it is on. Have you decided which device should be the root bridge? |
| Reverting | Do you have a settings backup, a console or wired management connection, the reset procedure, and the login information needed to reconfigure? |

The cause of a loop is not only a double cable. If you daisy-chain switches and then wire back to the original switch, you get a ring that is hard to see. Drawing a topology diagram and writing out where each cable goes first makes checking easier.

## Checking after setup

1. Plug in cables one at a time, and confirm each port becomes Forwarding after link-up.
2. With a spare cable plugged in, confirm one side becomes Blocking (Alternate, etc.) and the loop is stopped.
3. Unplug the cable in use, and measure how long it takes to switch to the spare and for communication to return.
4. Confirm that all devices can reach the internet, shared folders, and the printer.
5. Save the settings and keep a mapping of ports to cables.

For ports that connect devices, an edge port or BPDU guard may be available. These are insurance so that a switch connected in place of a device does not extend the loop. Check the manual for availability. If a configuration mistake locks you out of the admin screen, try connecting directly by cable with a fixed IP, and if that fails, reset and configure from scratch. Avoid remote changes and work in front of the device.

## Summary

- Before configuring, write out where loops occur, what STP covers, and the temporary disconnects enabling it causes.
- After configuring, actually test port states and failover to the spare path, and check communication from all devices.
- So you can get back, prepare a settings backup, wired or console access, and the information for reset and reconfiguration in advance.

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for the proper introduction and implementation of telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
