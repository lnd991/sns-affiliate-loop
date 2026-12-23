---
layout: post
title: "How to choose a USB-C to CAN FD adapter"
description: "Before buying a USB-C to CAN FD adapter, how to check six items — the difference between CAN and CAN FD, the conversion chip and protocol, termination resistor, supported OS and drivers, power and isolation, and price — against the manual of the device you connect."
category: device
translation_key: usb-c-to-can-fd-adapter-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-can-fd-adapter-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1291.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB-C%20CAN%20FD%20%E3%82%A2%E3%83%80%E3%83%97%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When you check automotive equipment, industrial machines, robots or microcontroller boards from a laptop, you use a USB-C to CAN adapter. But a "CAN compatible" label alone does not tell you whether it can handle CAN FD high-speed communication, whether it has a termination resistor, or whether there is a driver for your OS. With CAN FD, small differences in wiring or termination easily show up as communication errors, so checking before purchase is important. For CAN in general, see [CAN bus adapter](/sns-affiliate-loop/en/2026/12/12/usb-c-to-can-bus-adapter-checklist/); for serial, [USB-C serial adapter](/sns-affiliate-loop/en/2026/12/12/usb-c-to-serial-adapter-checklist/); for differential signals, [USB-C to RS485 adapter](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs485-adapter-checklist/).

## The difference between CAN and CAN FD

CAN FD (CAN with Flexible Data-rate) is a standard that extends classic CAN frames. The main differences are as follows.

| Item | Classic CAN | CAN FD |
| --- | --- | --- |
| Data per frame | Up to 8 bytes | Up to 64 bytes |
| Communication speed | One speed for the whole frame | Speed can change between the arbitration phase and the data phase |
| Check code | Fixed method | Strengthened to a method that follows the data length |
| Handling when mixed | Cannot interpret FD frames and errors out | Communication is disturbed if non-FD devices share the bus |

The point is that CAN FD is not a "backward-compatible high-speed version". When a classic-CAN-only device receives a CAN FD frame, it may return an error frame and stop communication on the whole bus. If you need to mix them, either separate the unsupported devices onto another bus or check whether a setting such as "FD passive" is available. CAN FD also has an ISO version and an early non-ISO version, and communication may fail when they are mixed. Check the supported version of the adapter and the device in their manuals.

## What to check before you buy

Once you find a candidate, write the following six items in a note and compare them with the device manual, the adapter's datasheet and the manufacturer's guidance page. Do not fill in unclear items by guessing; check with the support desk.

| Item to check | What to confirm |
| --- | --- |
| Supported standard | CAN FD (ISO or non-ISO), supported bit rates, and whether it can switch to classic CAN |
| Conversion chip/protocol | The installed chip and firmware, and whether it uses a public protocol such as SLCAN or gs_usb or a proprietary driver |
| Termination resistor | Whether 120Ω is built in or external, whether it can be switched, and whether it is meant for use at the end of the bus |
| Supported OS and drivers | Whether it supports your OS and version, and whether the download location, signing and installation procedure are documented |
| Power and isolation | Bus-powered or USB-powered, isolated or not, and whether the USB-C port supports data communication |
| Price | The total including included cables, termination resistor, shipping, customs and warranty/return terms |

## How to read each item

Check "supported standard" first. Look at whether you can switch between CAN FD and classic CAN and how fast the data phase can be set, and make sure it overlaps with the settings of the device you connect.

"Conversion chip/protocol" directly affects which OS and software you can use. Public protocols (SLCAN, Linux's gs_usb and so on) are easy to use with generic software but may have limited settings. For products with a proprietary driver, check the supported OS and update date on the official site, and whether the firmware can be updated.

The "termination resistor" is basically placed one at each end of the bus. If it is built into the adapter while the device side is already terminated, you get double termination and unstable communication. Check whether it is built in or external, and whether it can be switched off.

"Power and isolation" makes a difference in field wiring. Isolated adapters electrically separate the PC and the bus, which is reassuring in environments with potential differences or noise, but also watch the USB power headroom and heat. For the USB-C port and cable, choose data-capable ones rather than charge-only.

For "price", do not compare just the unit price. Decide including whether cables and termination resistors are included, and shipping, customs and return terms.

## After you buy

When it arrives, before connecting it to the bus, plug the adapter alone into the PC and check that it is recognized as a device. If not, review the driver, the USB-C cable and the port in that order.

1. With the device powered off, measure the resistance between CAN_H and CAN_L with a tester. If both ends are terminated, it should read roughly 60Ω.
2. If it stays at 120Ω, only one side is terminated; if it is extremely low, suspect double termination.
3. Set the same bit rate as the device, and first check the send/receive log at a low speed.
4. When using CAN FD, check that the other device supports FD and whether it is ISO or non-ISO before raising the speed.

If errors continue, isolate the cause in order: termination, common ground, swapped CAN_H and CAN_L, bit rate, stub length.

## Summary

- CAN FD is not simply a faster CAN; it handles data length and speed differently. Check first whether both devices support FD
- Check six items against the datasheet: conversion chip and protocol, termination resistor, supported OS and drivers, power and isolation, and price
- After purchase, measure the resistance between CAN_H and CAN_L to prevent double termination, and check the communication log starting at a low speed

## References

- ISO "ISO 11898-1:2015: Road vehicles — Controller area network (CAN) — Part 1: Data link layer and physical signalling": [Page](https://www.iso.org/standard/63648.html) (checked: 2026-12-13)
- Linux kernel "SocketCAN - Controller Area Network": [Page](https://docs.kernel.org/networking/can.html) (checked: 2026-12-13)
