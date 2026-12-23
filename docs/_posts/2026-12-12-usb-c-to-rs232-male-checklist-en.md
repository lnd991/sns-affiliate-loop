---
layout: post
title: "Before buying a USB-C to RS-232 (DB9 male) cable"
description: "Before buying a DB9 male cable to connect RS-232 devices to a USB-C port, this article organizes six points to match against the device manual and product specs: how to tell male apart, straight vs crossover, compatibility with the connected device, conversion chip, supported OS, and price."
category: device
translation_key: usb-c-to-rs232-male-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-rs232-male-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-9003.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB-C%20RS232%20%E3%82%AA%E3%82%B9%E3%82%B1%E3%83%BC%E3%83%96%E3%83%AB&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

RS-232 equipment is used in work from home too: router console operation, logging from measuring instruments, UPS status monitoring, PLC maintenance, and more. A cable with a male (pin) DB9 side plugs into the female (hole) connector on the device. Even with the same DB9, wiring, conversion chip, and supported OS differ by product, so once you have decided the device to connect, match the specs. For cables in general, see the [pre-purchase checklist for USB-C to RS-232 cables](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-cable-checklist/); for crossover wiring, see the [pre-purchase checklist for USB-C to RS-232 null modem cables](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-null-modem-checklist/); for router-side settings, see the [checklist for checking initial settings in a router's admin screen](/sns-affiliate-loop/en/2026/12/12/router-admin-settings-checklist/).

## What to check before buying

Once you have narrowed down candidates, note the following six items and check them side by side with the device manual and the cable's spec sheet. Don't guess at items you can't fill in; ask the dealer or manufacturer.

| Check | What to confirm |
| --- | --- |
| Telling male apart | Is the device's DB9 female (holes), is the cable side pins, do the pin count and screws match? |
| Straight/crossover | Is the device DTE or DCE, do TX and RX need swapping, do you use RTS/CTS? |
| Compatibility with the device | RS-232 or TTL, communication settings, flow control, isolation needed, proprietary pinout? |
| Chip | Is the conversion chip part number known, and is the driver source the chip maker? |
| Supported OS | OS and version, Intel or Apple Silicon, Linux support |
| Price | Total payment including conversion adapter, shipping, returns, and warranty |

## Telling DB9 male apart

The D-sub male is the side with protruding pins (plug), and female the side with holes (sockets). If the cable's DB9 is male, the other end is a female connector. The 9-pin size is precisely called DE-9 from the shell size, and is sold as "DB9" with much the same meaning. Also check on the actual product the D-shape orientation and whether there are screws (jack screws) on both sides.

Pin numbers appear mirrored when you look at male and female face-on, so don't judge by position alone; rely on the number markings or the device's pin table. Also, male/female doesn't necessarily match the signal role. By the standard, male is said to have DTE and female DCE function, but some devices are reversed. Some UPSes use a female DB9 but send only control signals over a manufacturer-proprietary wiring.

## Straight or crossover?

RS-232 is a standard for connecting DTE (such as a PC) and DCE (such as a modem), and this combination only needs straight wiring with the same pin numbers. If both ends are DTE, you need crossover (null modem) wiring that swaps transmit (TX) and receive (RX). Crossover wiring is not defined by the standard, and handshake lines are handled differently by product, so don't judge by the product name alone; confirm with a wiring diagram or continuity check.

## Compatibility with the connected device

First check in the device manual whether it is RS-232 or TTL. RS-232 uses positive and negative voltages, while TTL uses 3.3 V or 5 V logic levels, so they don't connect as is. Feeding RS-232 voltages into a TTL terminal can damage the device.

On the common PC DE-9 (DTE), pin 2 is receive (RxD), pin 3 is transmit (TxD), and pin 5 is ground (GND). If the device is DCE the roles swap, so compare with the pin table in the manual. Devices that require control lines such as RTS/CTS will stop partway without the corresponding wiring. In environments where ground potential differences are a concern, consider an isolated model.

## Conversion chip and supported OS

The USB-C side is only the shape; inside is a USB-serial conversion chip. FTDI, Silicon Labs, Prolific, and WCH are representative, and the driver source and supported OS differ by part number. The OS sees it as a COM port on Windows, `/dev/cu.*` on macOS, and `/dev/ttyUSB0` and the like on Linux.

Check the OS version and CPU (Intel or Apple Silicon) you use against the chip maker's compatibility table. On Windows 11 old unsigned drivers may not install, and compatible or counterfeit products may stop being recognized after an OS update. Look at whether the product page gives the chip part number and the official driver source.

## Price

Compare including not just the unit price but conversion connectors, shipping, return terms, and warranty. Prefer products that clearly state the part number, wiring diagram, and driver source.

## After purchase

First, without connecting any device, plug only the cable into the PC and check whether it is recognized as a serial port. Next, short pins 2 and 3 on the DB9 male side with a jumper that fits the pins or a breakout, and check whether characters sent from terminal software come back unchanged, isolating the cable alone.

When connecting a device, power it off, wire it, and set the baud rate, data bits, parity, stop bits, and flow control to the same values as the device. For garbled text, review the baud rate and parity; if only transmission fails, review the TX/RX swap and common ground.

## Summary

- Before buying, match six points against the manual: telling male apart, straight/crossover, compatibility with the connected device, chip, supported OS, and price
- DB9 male is the side with pins, and its numbers are mirrored relative to female. Gender and DTE/DCE role don't always match
- After purchase, verify in the order of port recognition, loopback of pins 2 and 3, then communication settings

## References

- Wikipedia "RS-232": [Page](https://en.wikipedia.org/wiki/RS-232) (checked: 2026-12-13)
- Wikipedia "Serial port": [Page](https://en.wikipedia.org/wiki/Serial_port) (checked: 2026-12-13)
- Wikipedia "D-subminiature": [Page](https://en.wikipedia.org/wiki/D-subminiature) (checked: 2026-12-13)
- Wikipedia "Null modem": [Page](https://en.wikipedia.org/wiki/Null_modem) (checked: 2026-12-13)
