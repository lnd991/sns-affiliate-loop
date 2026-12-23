---
layout: post
title: "How to choose a USB-C to Modbus adapter"
description: "Before buying an adapter to connect Modbus devices to a USB-C port, how to check six items against the manuals for the device and adapter: RTU/TCP support, connector shape, isolation, termination resistor, drivers/software, and price."
category: device
translation_key: usb-c-to-modbus-adapter-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-modbus-adapter-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1144.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB-C%20Modbus%20%E3%82%A2%E3%83%80%E3%83%97%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When you want to handle Modbus devices (meters, PLCs, power meters, sensors and so on) from your laptop's USB-C port, you need a conversion adapter. Modbus includes Modbus RTU over serial lines and Modbus TCP over Ethernet, and most USB-C to Modbus adapters convert USB-C to serial such as RS485. Choosing by connector shape alone leads to mismatches: cannot connect to TCP devices, wiring does not match, communication drops. Before buying, line up the manuals for the device and adapter. For RS485 basics, see [USB-C to RS485 adapter](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs485-adapter-checklist/); for serial conversion in general, [USB-C serial adapter](/sns-affiliate-loop/en/2026/12/12/usb-c-to-serial-adapter-checklist/); for adding ports, [USB hub selection](/sns-affiliate-loop/en/2026/12/12/usb-hub-selection-checklist/).

## What to check before you buy

Once you find a candidate, write the six items in a note and compare them with the manuals for the device and adapter. Do not fill in unclear items by guessing; check with the support desk.

| Item to check | What to confirm |
| --- | --- |
| Supported mode (RTU/TCP) | Whether the device is Modbus RTU or TCP, and if RTU whether RS485 or RS232, and 2-wire or 4-wire |
| Connector shape | Whether it matches the device side (terminal block, DB9, RJ45 and so on), and whether the A/B and GND labels are readable |
| Isolation | Isolated or non-isolated, and whether it fits how the device side is powered and grounded |
| Termination resistor | Built in or external, how it is switched, and whether it is meant for the end of the bus |
| Drivers/software | Whether it supports your OS, and whether the driver and Modbus software download sources are documented |
| Price | The total including accessories, shipping, warranty and return terms |

Check "supported mode" first. If the device is Modbus RTU, check in the manual whether the adapter converts to RS485 or RS232, and whether it is 2-wire or 4-wire. Modbus TCP devices communicate over Ethernet, so a serial conversion adapter alone may not connect. If you deal with TCP devices, first check whether you need a device with an Ethernet port or a serial-to-TCP gateway. For "connector shape", whether the device side is a terminal block, DB9 or RJ45 changes how easy the work is. A/B labels are sometimes reversed by manufacturer, so compare with the device side and record it.

"Isolation" helps with potential differences and noise between PC and device. Isolated models cost more; for non-isolated ones, check in the manual how the common ground is taken. The "termination resistor" suppresses signal reflection at both ends of the bus. If built in, check how to switch it; if external, check the resistance and where to attach it. If the device side already has termination, avoid doubling it by writing out the whole bus configuration first. For "drivers/software", the download source and supported OS differ by conversion chip. Choose one that supports your PC's OS and has a distribution page. For Modbus software, check whether it can specify slave ID and registers, whether it is free or paid, and the license terms. For "price", compare including cable inclusion, termination resistor, shipping, warranty and return terms, not just the unit price.

## After you buy

When it arrives, install the driver first, then connect to the PC over USB-C. Once the port appears in the list, open the connected device's settings in the Modbus software.

1. Match baud rate, data format and parity to the device, and start at a low speed.
2. Check the slave ID, function code and register address against the list in the device manual.
3. Connect just one device first and check whether reads return.
4. If unstable, review termination switching, cable length, and distance from noise sources.
5. Power off, measure the resistance between A and B with a tester, and check for too much or too little termination.

If it does not connect, lower the speed, suspect parity or data length, and try swapping A/B. If it still fails, isolate using another communication method on the device.

## Summary

- Before buying, check six items against the manuals: RTU/TCP support, connector shape, isolation, termination resistor, drivers/software, and price
- Serial adapters may not work as-is with Modbus TCP devices, so decide the connection method first
- After purchase, install the driver first, start at a low speed with one device, and isolate wiring, termination and settings

## References

- Consumer Affairs Agency "Act against Unjustifiable Premiums and Misleading Representations and related rules": [Page](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (checked: 2026-12-12)
- Ministry of Health, Labour and Welfare "Guidelines for promoting appropriate telework": [Page](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (checked: 2026-12-12)
