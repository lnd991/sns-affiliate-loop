---
layout: post
title: "How to choose a USB-C to RS-232 adapter"
description: "Before buying an adapter to connect RS-232C devices to a USB-C port, how to check six items against the manuals for the device and adapter: supported standard, pinout, isolation, drivers, connector shape, and price."
category: device
translation_key: usb-c-to-rs232-adapter-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-rs232-adapter-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1117.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/dp/B08B5M1KBZ/?tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

RS-232C devices are still active in work-from-home environments too: router console connections, logging from instruments, controlling label printers and old machine tools. USB-C to RS-232C adapters look very similar but differ in supported signals, connector shape and whether they are isolated, so once you decide the device to connect, checking against its manual is the reliable approach. For serial connections in general, see [USB-C serial adapter](/sns-affiliate-loop/en/2026/12/12/usb-c-to-serial-adapter-checklist/); if you want more ports, [USB hub selection](/sns-affiliate-loop/en/2026/12/12/usb-hub-selection-checklist/); if the field device is RS-485, reading [USB-C to RS485 adapter](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs485-adapter-checklist/) together makes the differences between standards easier to grasp.

## What to check before you buy

Once you narrow candidates, write the following six items in a note and compare them with the connected device's manual and the adapter maker's guidance. Do not guess at items you cannot fill in; check with the manufacturer's support desk.

| Item to check | What to confirm |
| --- | --- |
| Supported standard | Whether the device is RS-232C (plus and minus voltages) or TTL, per its manual, and whether the adapter's labeling is the same standard |
| Pinout | The DB9 male/female, the positions of TX, RX and GND, straight or cross (null modem) connection, and whether control lines such as RTS/CTS are used |
| Isolation | Isolated or non-isolated, whether the withstand voltage is stated, and whether you can judge it is needed when the device and PC are on separate power systems |
| Drivers | Whether the conversion chip model is known and a driver for your OS and version can be obtained from the official site |
| Connector shape | Whether the USB-C side is a cable-integrated or detachable type, and whether the DB9 side is male, female or a terminal block, and can be screwed down |
| Price | Whether cable or conversion connectors are included, and whether you can see the total payable including shipping and return/warranty terms |

Check "supported standard" first. RS-232C expresses signals with ± voltages, while TTL uses 3.3V or 5V logic levels, so they cannot connect directly. Whether the adapter is "RS-232C" or "TTL", and whether the device is a modem (DCE) or terminal (DTE), decides whether you need straight or cross wiring. For "pinout", check in the manual's wiring diagram whether cross wiring that swaps TX and RX is needed, and whether control lines are used. "Isolation" matters when the PC and device grounds are on separate systems or in environments with noise from long cables. Isolated models often cost more than non-isolated ones, so decide first whether you need it.

For "drivers", since some models are not recognized just by plugging in, check the official compatibility table. For "connector shape", mixing up DB9 male and female means you need an extra conversion connector, so confirm the device-side connector in a photo. For "price", compare including accessories, shipping and return terms, not just the unit price.

## After you buy

When it arrives, first plug only the adapter into the PC without the device, and check whether it is recognized as a device. If not, check whether the driver is installed and whether the USB-C port supports data communication. Next, open your communication software and short TX and RX to see whether the characters you send come back as they are, isolating whether the adapter alone can send and receive. When connecting to the device, wire with the power off and set baud rate, data bits, parity, stop bits and flow control to the same values as the device. For garbled text, check baud rate and parity; for send-only failures, check swapped TX/RX and common GND. If it does not work, use the chip model number to narrow the cause with the official driver and diagnostic tools.

Related articles: [USB-C to RS-423 adapter](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs423-adapter-checklist/), [USB-C to RS-530 adapter](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs530-adapter-checklist/), [USB-C to Profibus adapter](/sns-affiliate-loop/en/2026/12/12/usb-c-to-profibus-adapter-checklist/).

## Summary

- Before buying, check six items against the manuals: supported standard, pinout, isolation, drivers, connector shape, and price
- Check standard and pinout with the device labeling and wiring diagram, and decide whether cross wiring and control lines are needed
- After purchase, check recognition and loopback of the adapter alone, then the communication settings; for garbled text review baud rate and parity first

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations and related rules": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for promoting appropriate telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
