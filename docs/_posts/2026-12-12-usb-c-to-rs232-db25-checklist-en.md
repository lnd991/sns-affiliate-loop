---
layout: post
title: "Before buying a USB-C to RS-232 (DB25) adapter"
description: "Before connecting a DB25 RS-232 device to a USB-C port, this article organizes seven points to match against the device manual and product specs: what DB25 is used for, pinout, DTE/DCE, straight/crossover, conversion chip, supported OS, and price."
category: device
translation_key: usb-c-to-rs232-db25-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-rs232-db25-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50047-usb-c-to-rs232-db25-checklist.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB-C%20RS232%20DB25%20%E3%82%A2%E3%83%80%E3%83%97%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

RS-232 devices with DB25 connectors are used in work from home too: old modems, serial printers, measuring instruments, PLC maintenance, and more. DB25 is a 25-pin D-sub connector, and connecting it to USB-C requires a conversion adapter or cable. Even when they look similar, the internal wiring, conversion chip, and supported OS differ by product, so once you have decided on the device to connect, match the specs. For cables in general, see the [pre-purchase checklist for USB-C to RS-232 cables](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-cable-checklist/); for the thinking behind serial connections, see the [pre-purchase checklist for USB-C serial conversion adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-serial-adapter-checklist/); for projector control, see the [checklist for USB-C to RS-232 (projector control)](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-projector-checklist/).

## What to check before buying

Once you have narrowed down candidates, note the following seven items and check them side by side with the device manual and the product's spec sheet. Don't guess at items you can't fill in; ask the dealer or manufacturer.

| Check | What to confirm |
| --- | --- |
| DB25 purpose | Is that DB25 RS-232, or a different use such as a parallel port or SCSI? Check the connector label and manual |
| Pinout | Signal assignments such as pins 2, 3, 7, male/female, screws, standard or proprietary wiring |
| DTE/DCE | Is the device a terminal (DTE) or modem side (DCE), which one is the wiring matched to? |
| Straight/crossover | Do TX and RX need swapping, do you use control lines such as RTS/CTS and DTR/DSR? |
| Conversion chip | Is the chip part number known, is the driver source the chip maker's official one? |
| Supported OS | OS and version you use, Intel or Apple Silicon, Linux support |
| Price | Total payment including conversion connector, shipping, returns, and warranty |

## DB25 isn't always serial just because it has 25 pins

DB25 has been used for more than RS-232. The printer parallel port on PCs was DB25 female, old Mac SCSI was also DB25, and on some devices it is a control terminal with proprietary wiring. Don't judge by the connector shape alone; check the purpose from the label on the unit (RS-232C, SERIAL, COM, PRINTER, SCSI, etc.) and the connector diagram in the manual.

Pin numbers also mean different things by form. On DTE-reference DB25, pin 2 is transmit (TXD), pin 3 is receive (RXD), pin 7 is signal ground (GND), pin 4 is RTS, pin 5 is CTS, pin 6 is DSR, pin 8 is DCD, pin 20 is DTR, and pin 22 is RI. On the common DB9, on the other hand, pin 2 is RXD, pin 3 is TXD, and pin 5 is GND, so pins 2 and 3 and the ground position swap. DB25-to-DB9 conversion connectors come in types that connect the numbers directly and types that wire by signal name, so check the wiring diagram. Because pin numbers appear reversed between male and female, decide the reference orientation and compare.

## DTE/DCE and straight/crossover

RS-232 is a standard for connecting DTE (computer, terminal) and DCE (modem, printer, measuring instrument, etc.), and this combination needs straight wiring following the signal names. If both are DTE, or both DCE, you need crossover (null modem) wiring that swaps TX and RX. Whether the device is one or the other can't be told from the outside, so check the pin table in the manual. Some devices work with three wires (TX, RX, GND), but if you use hardware flow control, check that control lines such as RTS/CTS are also wired and crossed.

## Conversion chip and supported OS

The USB-C side is a standard that defines only the shape, and inside there is a USB-serial conversion chip. FTDI, Silicon Labs, Prolific, and WCH are representative, and the driver source and supported OS differ by part number. Check the chip part number on the product page, and check support for your OS version and CPU (Intel or Apple Silicon) on the chip maker's official compatibility table. Compatible or counterfeit products may stop being recognized by the genuine driver after an OS update. Don't install drivers from sites of unknown origin.

## Price

Compare by the total including not just the unit price but DB9 and male/female conversion connectors, null modem, shipping, return terms, and warranty. Isolated models or products with different chips may cost more, so decide the functions you need first and then narrow the candidates.

## After purchase

First, without connecting any device, plug only the adapter into the PC and check that it is recognized as a serial port. Next, short pins 2 and 3 of the DB25 and check whether characters sent from a terminal program come back unchanged, isolating the adapter itself. When connecting a device, power it off, wire it, and set the baud rate, data bits, parity, stop bits, and flow control to the same values as the device. For garbled text, review the baud rate and parity; if only transmission fails, review the TX/RX swap and common ground.

As related articles, you can also check the [guide to choosing a USB-C to RS-232 adapter (DB9 female)](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-adapter-female-checklist/), the [guide to choosing a USB-C to RS-232 adapter (DB9 male)](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-adapter-male-checklist/), and the [guide to choosing a USB-C to RS-232 (Mini-DIN 8-pin) adapter](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-mini-din8-checklist/).

## Summary

- Before buying, match seven points against the manual: DB25 purpose, pinout, DTE/DCE, straight/crossover, chip, supported OS, and price
- DB25 isn't necessarily RS-232 even with 25 pins, and pins 2, 3, and ground mean different things than on DB9, so check the wiring diagram
- After purchase, verify in the order of port recognition, loopback, then communication settings

## References

- Wikipedia "RS-232": [Page](https://en.wikipedia.org/wiki/RS-232) (checked: 2026-12-13)
- Wikipedia "Null modem": [Page](https://en.wikipedia.org/wiki/Null_modem) (checked: 2026-12-13)
- Wikipedia "Serial port": [Page](https://en.wikipedia.org/wiki/Serial_port) (checked: 2026-12-13)
- Wikipedia "D-subminiature": [Page](https://en.wikipedia.org/wiki/D-subminiature) (checked: 2026-12-13)
- Silicon Labs "CP210x USB to UART Bridge VCP Drivers": [Page](https://www.silabs.com/software-and-tools/usb-to-uart-bridge-vcp-drivers) (checked: 2026-12-13)
