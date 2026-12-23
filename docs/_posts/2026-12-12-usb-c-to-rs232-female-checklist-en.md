---
layout: post
title: "Before buying a USB-C to RS-232 (DB9 female) cable"
description: "Before buying a DB9 female cable to connect RS-232 devices to a USB-C port, this article organizes six points to match against the device manual and product specs: how to tell male from female, straight vs crossover, compatibility with the connected device, conversion chip, supported OS, and price."
category: device
translation_key: usb-c-to-rs232-female-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-rs232-female-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1453.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB-C%20RS232%20%E3%83%A1%E3%82%B9%20%E3%82%A2%E3%83%80%E3%83%97%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

RS-232 equipment is used in work from home too: router console operation, logging from measuring instruments, PLC maintenance, and more. A cable with a female (hole) DB9 side plugs into the male (pin) connector on the device. Even with the same DB9, wiring, conversion chip, and supported OS differ by product, so once you have decided the device to connect, match the specs. For cables in general, see the [pre-purchase checklist for USB-C to RS-232 cables](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-cable-checklist/); for crossover wiring, see the [pre-purchase checklist for USB-C to RS-232 null modem cables](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-null-modem-checklist/); for router-side settings, see the [checklist for checking initial settings in a router's admin screen](/sns-affiliate-loop/en/2026/12/12/router-admin-settings-checklist/).

## What to check before buying

Once you have narrowed down candidates, note the following six items and check them side by side with the device manual and the cable's spec sheet. Don't guess at items you can't fill in; ask the dealer or manufacturer.

| Check | What to confirm |
| --- | --- |
| Male/female | Is the device's DB9 male (pins) or female (holes), does it match the cable's connector, can it be screwed down? |
| Straight/crossover | Is the device DTE or DCE, do TX and RX need swapping, do you use RTS/CTS? |
| Compatibility with the device | RS-232 or TTL, communication settings, flow control, isolation needed, proprietary pinout? |
| Chip | Is the conversion chip part number known, and is the driver source the chip maker? |
| Supported OS | OS and version, Intel or Apple Silicon, Linux support |
| Price | Total payment including conversion adapter, shipping, returns, and warranty |

## Telling DB9 female apart

The D-sub female is the side with socket contacts, and male the side with pins. For 9 pins it is DE-9; also check the D-shaped shell and whether there are screws on both sides. Pin numbers change orientation depending on the face you look at, and appear mirrored between male and female, so decide a reference orientation and compare.

Even if it says "DB9 female," the inside isn't necessarily standard RS-232 wiring. There are console conversion cables and device-maker-specific pinouts. If the device side is also female, you need a male-to-male conversion, but gender changers come in both straight and crossover types, so check how TX and RX map after conversion.

## Straight or crossover?

RS-232 is a standard for connecting DTE (such as a PC) and DCE (such as a modem), and this combination only needs straight wiring. If both ends are DTE, you need crossover (null modem) wiring that swaps TX and RX. Don't judge by the product name alone; confirm with a wiring diagram or continuity check.

## Compatibility with the connected device

In the device manual, first check whether it is RS-232 or TTL. RS-232 uses positive and negative voltages, while TTL uses 3.3 V or 5 V logic levels, so they don't connect as is. Feeding RS-232 voltages into a TTL terminal can damage the device.

On the common DE-9 (DTE reference), pin 2 is receive (RXD), pin 3 is transmit (TXD), and pin 5 is ground (GND). If the device is DCE the meanings swap, so compare with the pin table in the manual. Check whether control lines such as RTS/CTS are needed in the settings and wiring, and in environments where ground potential differences are a concern, consider an isolated model.

## Conversion chip and supported OS

The USB-C side is only the shape; inside is a USB-serial conversion chip. FTDI, Silicon Labs, Prolific, and WCH are representative, and the driver source and supported OS differ by part number. The OS sees it as a COM port on Windows, `/dev/cu.*` on macOS, and `/dev/ttyUSB0` and the like on Linux.

Check the OS version and CPU (Intel or Apple Silicon) you use against the chip maker's compatibility table. On Windows 11 old drivers may not install, and compatible or counterfeit products may stop being recognized after an OS update. Look at whether the chip part number and the official driver distribution page are provided.

## Price

Compare including not just the unit price but conversion connectors, shipping, return terms, and warranty. Prefer products that clearly state the part number, wiring diagram, and driver source.

## After purchase

First, without connecting any device, plug only the cable into the PC and check whether it is recognized as a serial port. Next, short pins 2 and 3 of the DB9 female and check whether characters sent from terminal software come back unchanged, isolating the cable alone.

When connecting a device, power it off, wire it, and set the baud rate, data bits, parity, stop bits, and flow control to the same values as the device. For garbled text, review the baud rate and parity; if only transmission fails, review the TX/RX swap and common ground.

## Summary

- Before buying, match six points against the manual: male/female, straight/crossover, compatibility with the connected device, chip, supported OS, and price
- DB9 female is the side with holes; watch the pin-number orientation and the fact that it isn't necessarily standard wiring
- After purchase, verify in the order of port recognition, loopback, then communication settings

## References

- Wikipedia "Serial port": [Page](https://en.wikipedia.org/wiki/Serial_port) (checked: 2026-12-13)
- Wikipedia "RS-232": [Page](https://en.wikipedia.org/wiki/RS-232) (checked: 2026-12-13)
- Wikipedia "Null modem": [Page](https://en.wikipedia.org/wiki/Null_modem) (checked: 2026-12-13)
- Wikipedia "D-subminiature": [Page](https://en.wikipedia.org/wiki/D-subminiature) (checked: 2026-12-13)
- Silicon Labs "CP210x USB to UART Bridge VCP Drivers": [Page](https://www.silabs.com/software-and-tools/usb-to-uart-bridge-vcp-drivers) (checked: 2026-12-13)
