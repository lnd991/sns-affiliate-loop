---
layout: post
title: "Before buying a USB-C to RS-232 null modem cable — how to choose"
description: "Before buying a null modem (crossover) cable, this article organizes six points to match against the connected device's manual and product specs: what crossover means, what it's used for, DB9 gender, handshake wiring, supported OS, and price."
category: device
translation_key: usb-c-to-rs232-null-modem-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-rs232-null-modem-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1400.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB-C%20RS232%20%E3%82%AF%E3%83%AD%E3%82%B9%E3%82%B1%E3%83%BC%E3%83%96%E3%83%AB&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

RS-232 equipment is used in work from home too: router console operation, logging from measuring instruments, PLC maintenance, and more. USB-C to RS-232 null modem cables differ by product even with the same DB9: how TX and RX are swapped, the handshake lines, and the conversion chip. For cables in general, see the [pre-purchase checklist for USB-C to RS-232 cables](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-cable-checklist/); for console connections, see the [pre-purchase checklist for USB-C serial cables](/sns-affiliate-loop/en/2026/12/12/usb-c-to-serial-cable-checklist/); for the router side, see the [checklist for checking initial settings in a router's admin screen](/sns-affiliate-loop/en/2026/12/12/router-admin-settings-checklist/).

## Check items

| Check | What to confirm |
| --- | --- |
| Crossover | Is it a null modem (crossover) rather than straight, with TX and RX swapped? |
| Purpose | Is it decided what you connect (two PCs, device and PC, router console, etc.)? |
| DB9 gender | Is the connector on the device female or male, does it fit both ends of the cable? |
| Handshake | Are 3 wires enough, or are RTS/CTS and DTR/DSR/DCD needed? |
| Supported OS | Does the conversion chip's driver support your OS? |
| Price | Do you know the total of the unit plus shipping and conversion adapters? |

## What a crossover cable is

RS-232 is a standard premised on connecting DTE (such as a PC) and DCE (such as a modem), and this combination needs only a straight cable. When connecting DTE to DTE, such as two PCs, you need to swap transmit (TX) and receive (RX), which is the null modem (crossover) cable. It is different from a LAN crossover cable, and the wiring method is not standardized but differs by product.

## What it's used for

File transfer between PCs, printers, router and switch consoles, PLC and measuring instrument setup, kernel debugging, and more. Check in the device manual whether it is DTE or DCE; the basic rule is straight for a DCE peer and crossover for a DTE peer.

## DB9 gender

PC serial ports are often DE-9 male, and the cable side female. By the standard, male is DTE and female DCE, but some devices are reversed. Check the connector shape, pin count, and screw orientation on the actual product, and prepare a conversion connector if needed. Conversion can also change the TX/RX mapping, so check the post-conversion wiring in the specs too.

## Handshake

Wiring is divided into 3-wire (TX, RX, GND only), loopback of control lines, partial (RTS/CTS only), and full handshake crossing RTS/CTS and DTR/DSR/DCD. Devices with "no flow control" or XON/XOFF may work with 3 wires, but devices that require RTS/CTS or DTR/DSR stop partway without the corresponding wiring. Match the product's wiring diagram with the device settings. RS-232 signal lines are not a power supply, so for devices that draw current from DTR or RTS, also check that the cable doesn't send voltage.

## Supported OS

The USB-C side is only the shape; inside is a USB-serial conversion chip. The OS sees it as a COM port, `/dev/cu.*` on macOS, `/dev/ttyUSB0` and the like on Linux. Chips include FTDI, Silicon Labs, Prolific, and WCH, and Windows/macOS/Linux support differs by part number. On Windows 11 old unsigned drivers may not install, and on macOS support may differ between Apple Silicon and Intel. Check whether the part number is on the product page, and get drivers from the chip maker's official source. Compatible or counterfeit products may stop being recognized after an OS update.

## Price

Compare by the total including not just the unit but conversion connectors, shipping, return terms, and warranty. Prefer products that clearly state the part number and driver source, and judge by the spec sheet rather than assuming a particular product or price.

## After purchase

First, plug it into the PC without connecting a device, and check that it is recognized as a serial port. Next, short TX and RX on the other side (pins 2 and 3 on DE-9) and see whether characters sent from the terminal come back. When connecting a device, power it off, wire it, and set the baud rate, data bits, parity, stop bits, and flow control to the same values as the device. For garbled text, check the baud rate and parity; if it can't transmit, review the TX/RX swap and common ground.

## Summary

- A null modem is a cable that swaps TX and RX, used between DTEs. Use straight wiring for a DCE peer
- Check DB9 gender and handshake in the device specs
- Judge supported OS from the conversion chip part number and official driver, and price by the total

## References

- Wikipedia "Null modem": [Page](https://en.wikipedia.org/wiki/Null_modem) (checked: 2026-12-13)
- Wikipedia "RS-232": [Page](https://en.wikipedia.org/wiki/RS-232) (checked: 2026-12-13)
- Wikipedia "Serial port": [Page](https://en.wikipedia.org/wiki/Serial_port) (checked: 2026-12-13)
