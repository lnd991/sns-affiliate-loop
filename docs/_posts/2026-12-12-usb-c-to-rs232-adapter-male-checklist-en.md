---
layout: post
title: "Before buying a USB-C to RS-232 adapter (DB9 male) — what to check"
description: "Before buying a DB9 male adapter to connect RS-232 devices to a USB-C port, this article organizes six points to match against the device manual and the product specs: adapter vs cable, male-to-male combinations, straight/crossover, conversion chip, supported OS, and price."
category: device
translation_key: usb-c-to-rs232-adapter-male-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-rs232-adapter-male-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-9023.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB-C%20RS232%20%E3%82%AA%E3%82%B9&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

RS-232 equipment is used even when working from home: router console operation, UPS status monitoring, logging from measuring instruments, PLC maintenance, and more. A DB9 male adapter plugs into the female (socket) connector on the device side. For adapters in general, see the [pre-purchase checklist for USB-C to RS-232 conversion adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-adapter-checklist/); for DB9 male cables, see the [pre-purchase checklist for USB-C to RS-232 (DB9 male) cables](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-male-checklist/); for the basics of serial connections, see the [pre-purchase checklist for USB-C serial conversion adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-serial-adapter-checklist/).

## Adapter vs cable

An adapter packs a conversion board and a DB9 connector into a small housing, while a cable is a single lead running from USB-C to DB9. An adapter lets you change the DB9-side conversion connector or extension cable, but it adds a connection point and extra length. It suits switching between several devices or keeping a short run on the desk; if you connect one device at a fixed distance, an all-in-one cable keeps the setup simpler.

## What to check before buying

| Check | What to confirm |
| --- | --- |
| Adapter/cable | Is the DB9 side detachable or all-in-one, what length do you need, can you accept an extra connection point? |
| Male-to-male | Is the device's DB9 female or male, can it plug in directly, is a conversion connector needed, can it be screwed down? |
| Straight/crossover | Is the device DTE or DCE, do TX and RX need swapping, is there a selector switch? |
| Chip | Is the conversion chip part number known, and is the driver source the chip maker? |
| Supported OS | The OS and version you use, Intel or Apple Silicon, Linux support |
| Price | The total including the unit, DB9 cable, conversion connector, shipping, returns, and warranty |

## Are you ending up male-to-male?

Male is the side with protruding pins, female the side with holes (sockets). If the adapter is male, the other side is normally female, but if the device is also male (male-to-male) it cannot plug in as is. You need a female-to-female gender changer or a conversion cable, and since these come in both straight and crossover types, check how TX and RX map after conversion. A device with a DB9 male is not necessarily DTE; some devices, like UPSes, use female connectors but send only control signals over proprietary wiring. Pin numbers appear mirrored when you look at male and female face-on, so don't judge by position alone; rely on the markings or the device's pin table.

## Straight or crossover?

RS-232 is a standard for connecting DTE (such as a PC) and DCE (such as a modem), and this combination only needs straight wiring with the same pin numbers. If both ends are DTE, you need crossover (null modem) wiring that swaps transmit (TX) and receive (RX). On the common DE-9 (DTE reference), pin 2 is receive, pin 3 is transmit, and pin 5 is ground. Crossover wiring is not defined by the standard, and handshake lines are handled differently by product, so even for an adapter with a selector switch, don't judge by the product name alone; confirm with a wiring diagram or continuity check.

## Chip and supported OS

The USB-C side is just the shape; the internal USB-to-serial conversion chip determines supported OS. FTDI, Silicon Labs, Prolific, and WCH are representative. The OS sees it as a COM port on Windows, `/dev/cu.*` on macOS, and `/dev/ttyUSB0` and the like on Linux. Check the OS version and CPU (Intel or Apple Silicon) against the chip maker's compatibility table. On Windows 11, old unsigned drivers may not install, and compatible or counterfeit products may stop being recognized after an OS update. Look at whether the product page gives the chip part number and the official driver source.

## Price

Compare not just the adapter alone but also the DB9 cable, gender changer, shipping, return terms, and warranty. Prefer products that clearly state the part number, wiring diagram, and where to obtain the driver.

## After purchase

First, without connecting any device, plug only the adapter into the PC and check that it is recognized as a serial port. Next, short pins 2 and 3 of the DB9 male with a jumper that fits the pins, and check whether characters sent from a terminal program come back unchanged, isolating the adapter itself. When connecting a device, power it off first, then wire it, and set the baud rate, data bits, parity, stop bits, and flow control to the same values as the device. For garbled text, review the baud rate and parity; if only transmission fails, review the TX/RX swap and the common ground.

## Summary

- Before buying, match six points against the manual: adapter/cable, male-to-male, straight/crossover, chip, supported OS, and price
- DB9 male is the side with pins; if the other end is also male, check the female-to-female conversion and wiring too
- An adapter can swap the DB9 side, but it adds a connection point and extra total length
- After purchase, verify in the order of port recognition, loopback of pins 2 and 3, then communication settings

## References

- Wikipedia "RS-232": [Page](https://en.wikipedia.org/wiki/RS-232) (checked: 2026-12-13)
- Wikipedia "Serial port": [Page](https://en.wikipedia.org/wiki/Serial_port) (checked: 2026-12-13)
- Wikipedia "D-subminiature": [Page](https://en.wikipedia.org/wiki/D-subminiature) (checked: 2026-12-13)
- Wikipedia "Null modem": [Page](https://en.wikipedia.org/wiki/Null_modem) (checked: 2026-12-13)
- Silicon Labs "CP210x USB to UART Bridge VCP Drivers": [Page](https://www.silabs.com/software-and-tools/usb-to-uart-bridge-vcp-drivers) (checked: 2026-12-13)
