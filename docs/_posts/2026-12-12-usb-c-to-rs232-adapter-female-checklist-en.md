---
layout: post
title: "Before buying a USB-C to RS-232 adapter (DB9 female) — what to check"
description: "Before buying a DB9 female adapter to connect RS-232 devices to a USB-C port, this article organizes six points to match against the device manual and the product specs: adapter vs cable, male/female, straight/crossover, conversion chip, supported OS, and price."
category: device
translation_key: usb-c-to-rs232-adapter-female-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-rs232-adapter-female-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-9006.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB-C%20RS232%20%E3%83%A1%E3%82%B9&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

RS-232 equipment is used even when working from home: router console operation, logging from measuring instruments, PLC maintenance, and more. A DB9 female adapter plugs into the male (pin) connector on the device side. For adapters in general, see the pre-purchase checklist for [USB-C to RS-232 conversion adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-adapter-checklist/); for DB9 female cables, see the pre-purchase checklist for [USB-C to RS-232 (DB9 female) cables](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-female-checklist/); for serial connections in general, see the pre-purchase checklist for [USB-C serial conversion adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-serial-adapter-checklist/).

## Adapter vs cable

An adapter packs a conversion board and a DB9 connector into a small housing, while a cable is a single lead running from USB-C to DB9. An adapter lets you swap the DB9 side, but it adds a connection point and extra length. It suits situations where you switch between several devices or want a short run left in place; if you connect one device at a fixed distance, an all-in-one cable keeps the setup simpler.

## What to check before buying

| Check | What to confirm |
| --- | --- |
| Adapter/cable | Is the DB9 side detachable or all-in-one, what length do you need, can you accept an extra connection point? |
| Male/female | Is the device's DB9 male or female, do the connectors mate, can it be screwed down? |
| Straight/crossover | Is the device DTE or DCE, do TX and RX need swapping, is there a selector switch? |
| Chip | Is the conversion chip part number known, and is the driver source the chip maker? |
| Supported OS | The OS and version you use, Intel or Apple Silicon, Linux support |
| Price | The total including the unit, DB9 cable, conversion connector, shipping, returns, and warranty |

## Male/female and wiring

Female is the side with holes (sockets), male the side with pins. If the other device is also female, you need a male-to-male conversion; gender changers come in both straight and crossover types, so check how TX and RX map after conversion.

RS-232 needs straight wiring for a DTE (such as a PC) plus DCE (such as a modem) pair, and crossover (null modem) wiring that swaps TX and RX when both ends are DTE. On the common DE-9 (DTE reference), pin 2 is receive, pin 3 is transmit, and pin 5 is ground. Even for an adapter with a selector switch, don't judge by the product name alone; confirm with a wiring diagram or a continuity check.

## Chip and supported OS

The USB-C side is just the shape; the internal USB-to-serial conversion chip determines which OS is supported. FTDI, Silicon Labs, Prolific, and WCH are representative. The OS sees it as a COM port on Windows, `/dev/cu.*` on macOS, and `/dev/ttyUSB0` and the like on Linux. Check the OS version and CPU you use against the chip maker's compatibility table, and keep in mind that compatible or counterfeit products may stop being recognized after an OS update.

## Price

Compare not just the adapter alone but also the DB9 cable, conversion connector, shipping, return terms, and warranty. Prefer products that clearly state the part number, wiring diagram, and where to obtain the driver.

## After purchase

First, without connecting any device, plug only the adapter into the PC and check that it is recognized as a serial port. Next, short pins 2 and 3 of the DB9 female with a jumper and check whether characters sent from a terminal program come back, isolating the adapter itself. When connecting a device, power it off first, then wire it, and set the baud rate, data bits, parity, stop bits, and flow control to the same values as the device. For garbled text, review the baud rate and parity; if only transmission fails, review the TX/RX swap and the common ground.

## Summary

- Before buying, match six points against the manual: adapter/cable, male/female, straight/crossover, chip, supported OS, and price
- An adapter can swap the DB9 side, but it adds a connection point and extra total length
- DB9 female is the side with holes; if the other end is also female, check the conversion wiring too
- After purchase, verify in the order of port recognition, loopback, then communication settings

## References

- Wikipedia "Serial port": [Page](https://en.wikipedia.org/wiki/Serial_port) (checked: 2026-12-13)
- Wikipedia "RS-232": [Page](https://en.wikipedia.org/wiki/RS-232) (checked: 2026-12-13)
- Wikipedia "Null modem": [Page](https://en.wikipedia.org/wiki/Null_modem) (checked: 2026-12-13)
- Wikipedia "D-subminiature": [Page](https://en.wikipedia.org/wiki/D-subminiature) (checked: 2026-12-13)
- Silicon Labs "CP210x USB to UART Bridge VCP Drivers": [Page](https://www.silabs.com/software-and-tools/usb-to-uart-bridge-vcp-drivers) (checked: 2026-12-13)
