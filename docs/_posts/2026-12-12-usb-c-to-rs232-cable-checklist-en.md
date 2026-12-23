---
layout: post
title: "Before buying a USB-C to RS-232 cable"
description: "Before buying a cable to connect RS-232 devices to a USB-C port, this article organizes six points to match against the device manual and cable specs: straight vs crossover, DB9/DB25 shape, conversion chip compatibility, supported OS, power, and price."
category: device
translation_key: usb-c-to-rs232-cable-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-rs232-cable-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1384.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/dp/B08B5M1KBZ/?tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

RS-232 equipment is still used in work-from-home environments: router console operation, logging from measuring instruments, PLC control, and more. USB-C to RS-232 cables differ by product in internal wiring, connector shape, and conversion chip, so once you have decided on the device to connect, match the specs. For the adapter type, see the [pre-purchase checklist for USB-C to RS-232 conversion adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-adapter-checklist/); for serial connections in general, see the [pre-purchase checklist for USB-C serial conversion adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-serial-adapter-checklist/); for the router side, see the [checklist for checking initial settings in a router's admin screen](/sns-affiliate-loop/en/2026/12/12/router-admin-settings-checklist/).

## What to check before buying

Once you have narrowed down candidates, note the following six items and check them side by side with the device manual and the cable's spec sheet. Don't guess at items you can't fill in; ask the dealer or manufacturer.

| Check | What to confirm |
| --- | --- |
| Straight/crossover | Is the device DTE or DCE, do TX and RX need swapping, do you use RTS/CTS? |
| Connector shape | DB9 or DB25, male/female, number of pins, screws or not |
| Conversion chip | Is the part number stated, is the driver source the chip maker? |
| Supported OS | OS and version you use, chip maker's table, Apple Silicon Mac support |
| Power | Is it powered from USB, does it avoid sending voltage to the device, is it isolated? |
| Price | Total payment including conversion connector, shipping, returns, and warranty |

Check straight vs crossover first. RS-232 was originally a standard for connecting DTE (computer) and DCE (modem), and this combination needs only a straight cable with the same pin numbers. If both devices are DTE, you need crossover (null modem) wiring that swaps transmit (TX) and receive (RX). Some types also cross RTS with CTS and DTR with DSR, so check the control lines you use against the device's pin arrangement.

Connectors come in DB9 and DB25. The standard defines DB25, but on computers the compact DB9 (DE-9) is common. Even with the same pin numbers, the signal assignments differ between the two, so don't judge by number alone; look at the pin assignment table. Male/female also differs by device, so check the socket and prepare a conversion connector if needed.

For the conversion chip, there are several makers such as FTDI, Silicon Labs, Prolific, and WCH, and the driver source and supported OS differ by chip. Check the part number on the product page or in the device properties after purchase. Since compatible or counterfeit products may stop being recognized by the genuine driver after an OS update, first check whether you can use the chip maker's official driver.

For supported OS, check each of Windows, macOS, and Linux against the version you use in the chip maker's table. macOS support may differ between Intel and Apple Silicon versions, and on Linux the driver may be included in the kernel.

On power: RS-232 signal lines are not a power supply. Some devices draw a small current from DTR or RTS, but for cable types that send voltage to the device side, check that it doesn't exceed the input specs. In environments where the ground is a separate system, an isolated type is safer. Also check in the PC's specs whether the USB-C port supports data communication rather than charging only.

For price, compare including not just the unit price but conversion connectors, shipping, return terms, and warranty.

## After purchase

Plug only the cable into the PC without connecting a device, and check that it is recognized as a COM port. Next, short TX and RX and see whether the characters you send come back unchanged, isolating the cable alone. When connecting a device, power it off, wire it, and set the baud rate, data bits, parity, stop bits, and flow control to the same values as the device. For garbled text, review the baud rate and parity; if only transmission fails, review the TX/RX swap and common ground.

As related articles, you can also check the [guide to choosing a USB-C to RS-232 Y cable (splitter)](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-y-cable-checklist/), the [guide to choosing a USB-C to RS-232 (RJ45) console cable](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-rj45-checklist/), the [checklist for USB-C to RS-232 null modem cables](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-null-modem-cable-checklist/), the [guide to USB-C to RS-232 plotter connections](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-plotter-checklist/), the [guide to choosing the cable length for USB-C to RS-232 adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-adapter-length-checklist/), the [guide to choosing between a USB-C to RS-232 adapter and cable](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-adapter-vs-cable-checklist/), the [checklist for USB-C to RS-232 scanner connections](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-scanner-checklist/), and the [checklist for USB-C to RS-232 cable testers and breakout boards](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-tester-checklist/).

## Summary

- Before buying, match six points against the manual: straight/crossover, connector shape, chip, supported OS, power, and price
- The need for crossover is decided by whether the device is DTE or DCE and the control lines used; check DB9 and DB25 in the pin assignment table
- After purchase, verify in the order of COM port recognition, loopback, then communication settings

## References

- Wikipedia "RS-232": [Page](https://en.wikipedia.org/wiki/RS-232) (checked: 2026-12-13)
- Wikipedia "Null modem": [Page](https://en.wikipedia.org/wiki/Null_modem) (checked: 2026-12-13)
- Silicon Labs "CP210x USB to UART Bridge VCP Drivers": [Page](https://www.silabs.com/software-and-tools/usb-to-uart-bridge-vcp-drivers) (checked: 2026-12-13)
