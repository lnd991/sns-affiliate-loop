---
layout: post
title: "Before buying a USB-C to RS-232 null modem adapter"
description: "Before buying a null modem (crossover) adapter, this article organizes six points to match against the device manual and product specs: what you connect, whether 3 wires are enough or control lines are needed, the crossover wiring, DB9 male/female, conversion chip and supported OS, and price."
category: device
translation_key: usb-c-to-rs232-null-modem-adapter-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-rs232-null-modem-adapter-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50065-usb-c-to-rs232-null-modem-adapter-checklist.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=RS232%20%E3%82%AF%E3%83%AD%E3%82%B9%E3%82%A2%E3%83%80%E3%83%97%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

RS-232 equipment is used in work from home too: router console operation, logging from measuring instruments, PLC maintenance, and more. USB-C to RS-232 null modem adapters are all "crossover," but they mix types that swap only TX and RX, types that cross control lines as well, and types that loop them back. For cables in general, see the [pre-purchase checklist for USB-C to RS-232 cables](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-cable-checklist/); for telling DTE/DCE apart, see the [guide to telling DTE and DCE apart with USB-C to RS-232 adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-dte-dce-checklist/); for isolation after purchase, see the [loopback test checklist for USB-C to RS-232 adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-loopback-checklist/).

## What a null modem adapter is for

RS-232 is a standard premised on connecting DTE (such as a PC) and DCE (such as a modem), and this combination needs only straight wiring. When connecting DTE to DTE, such as PC to PC, PC to device, or device to device, the null modem (crossover) swaps transmit and receive. It is different from a network crossover cable, and the wiring method is not standardized. Check in the device manual whether it is DTE or DCE, and don't use crossover with a DCE peer.

## 3 wires, or control lines too?

The simplest is 3 wires: TX, RX, and GND. Many devices work with this for just sending and receiving characters, and it also suits devices with flow control "None" or XON/XOFF. On the other hand, devices that require RTS/CTS or DTR/DSR/DCD need a type that crosses or loops back the control lines. Check in the product specs whether the adapter is "full handshake" or "3-wire," and align it with the device's flow control settings. RS-232 signal lines are not a power supply, so for devices that draw current from DTR or RTS, also check how the voltage is handled.

## Checking the crossover wiring

The main DB9 signal assignments are:

| Signal | DB9 pin |
| --- | --- |
| DCD | 1 |
| RxD (receive) | 2 |
| TxD (transmit) | 3 |
| DTR | 4 |
| GND | 5 |
| DSR | 6 |
| RTS | 7 |
| CTS | 8 |

A null modem swaps pins 2 and 3. Beyond that, whether to cross RTS and CTS (7 and 8) and DTR and DSR (4 and 6), or loop each back on its own connector side, differs by product. Don't judge by numbers alone; check the product's wiring diagram side by side with the device's pin arrangement.

## Checking male/female

DB9 comes in male (pins) and female (sockets). By the standard, DTE (such as a PC) is male and DCE (such as a modem) is female, but implementations differ by device, so look at the actual product to see whether the combination at both ends fits. If not, insert a conversion connector, but conversion can also change the TX/RX mapping, so check the post-conversion wiring in the specs too. For stationary environments where things come loose easily, also check whether there are screws.

## Conversion chip and supported OS

The USB-C side is only the shape; inside are a USB-serial conversion chip and an RS-232 line driver. Chips include FTDI, Silicon Labs, Prolific, and WCH, and Windows/macOS/Linux support differs by part number. The OS sees it as a COM port (Windows), `/dev/cu.*` (macOS), or `/dev/ttyUSB*` (Linux). Support may hinge on Apple Silicon vs Intel, the Windows driver signature, or the presence of an in-kernel Linux driver, and drivers come from the chip maker's official source. Some inexpensive products output at TTL levels instead of true RS-232 voltage (±3 to ±15 V), so check the "RS-232" label and part number.

## Price

Compare by the total including not just the unit but conversion connectors, shipping, return terms, and warranty. Prefer products that clearly state the part number, wiring diagram, and driver source, and judge by the spec sheet rather than assuming a particular product or price.

## After purchase

First, plug it into the PC without connecting a device, and see whether it is recognized as a serial port. Next, short pins 2 and 3 on the adapter side and check whether characters sent from the terminal come back (local echo and flow control off). When connecting a device, power it off, wire it, and set the baud rate, data bits, parity, stop bits, and flow control to the same values as the device.

## Summary

- A null modem is a crossover used between DTEs, not with a DCE peer
- Decide from the device settings whether 3 wires are enough or control lines are needed, and match them against the wiring diagram
- Check male/female, conversion chip and OS support, and the total price before buying

## References

- Wikipedia "Null modem": [Page](https://en.wikipedia.org/wiki/Null_modem) (checked: 2026-12-13)
- Wikipedia "RS-232": [Page](https://en.wikipedia.org/wiki/RS-232) (checked: 2026-12-13)
- Wikipedia "Serial port": [Page](https://en.wikipedia.org/wiki/Serial_port) (checked: 2026-12-13)
- Silicon Labs "CP210x USB to UART Bridge VCP Drivers": [Page](https://www.silabs.com/software-and-tools/usb-to-uart-bridge-vcp-drivers) (checked: 2026-12-13)
