---
layout: post
title: "Before buying a USB-C to RS-232 adapter — telling DTE and DCE apart"
description: "Before buying a USB-C to RS-232 adapter, this article organizes how to identify whether the device you connect is DTE or DCE from its manual, pinout, and actual measurement, and how to match straight/crossover, conversion chip, supported OS, and price."
category: device
translation_key: usb-c-to-rs232-dte-dce-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-rs232-dte-dce-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50052-usb-c-to-rs232-dte-dce-checklist.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB-C%20RS232%20DTE%20DCE&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

RS-232 equipment is used in work from home too: router console operation, PLC maintenance, logging from measuring instruments, and more. Before choosing a USB-C to RS-232 adapter, determine whether the device you connect is DTE (terminal side) or DCE (communication equipment side). Get this wrong and, even if the connector fits, transmit and receive are swapped, causing no response or garbled text. For cables in general, see the [pre-purchase checklist for USB-C to RS-232 cables](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-cable-checklist/); for DB25 devices, see the [pre-purchase checklist for USB-C to RS-232 (DB25) adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-db25-checklist/); for the basics of serial connections, see the [pre-purchase checklist for USB-C serial conversion adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-serial-adapter-checklist/).

## The difference between DTE and DCE

RS-232 is a standard premised on connecting DTE and DCE. A PC or terminal is typically DTE and a modem is DCE, and signal names are defined from the DTE perspective. DTE's TxD is "data going out" and RxD is "data coming in"; for DCE it is the reverse. PLCs, measuring instruments, and printers differ in implementation by product.

## Telling them apart by pinout

On DB9 and DB25, the meaning of pins 2 and 3 swaps.

| Signal | DB9 | DB25 | DTE | DCE |
| --- | --- | --- | --- | --- |
| TxD | 3 | 2 | Transmit | Receive |
| RxD | 2 | 3 | Receive | Transmit |
| GND | 5 | 7 | Common | Common |
| RTS | 7 | 4 | Transmit | Receive |
| CTS | 8 | 5 | Receive | Transmit |

TxD/RxD are pins 2 and 3 on both DB9 and DB25, but on DB9 pin 2 is RxD and pin 3 is TxD, while on DB25 pin 2 is TxD and pin 3 is RxD. When mixing connectors, don't match numbers directly; check the signal names in the pin assignment table.

The order for telling them apart is: look for a DTE/DCE label in the manual or on the unit; look at the connector gender (by the standard, male is DTE and female is DCE, but implementations vary); then power on the device, remove the cable, and measure the DC voltage between the data lines and GND. On DB9 use pins 2 and 3 against pin 5; on DB25 use pins 2 and 3 against pin 7. The idle state (mark) is a negative voltage, so the side that stably shows negative is more likely the transmit line. However, the receive line also floats, so this isn't conclusive; in the end, watch the line during transmission with an LED breakout box or an oscilloscope, or check the datasheet from the part number.

## Straight and crossover (null modem)

| Adapter side | Device side | Basic wiring |
| --- | --- | --- |
| DTE | DCE | Straight |
| DTE | DTE | Crossover (null modem) |
| DCE | DTE | Straight |
| DCE | DCE | Crossover (null modem) |

Crossover for connecting two DTEs is called a null modem. The wiring is not standardized: there are 3-wire types with only TxD/RxD, types that cross RTS/CTS, and types that also loop back DTR/DSR and DCD. For devices that require hardware flow control, check the control-line wiring diagram too.

## Conversion chip and supported OS

The USB-C side is only the shape; inside is a USB-serial conversion chip, and products with RS-232 output also have a line driver. Chips include FTDI, Silicon Labs (CP210x), Prolific (PL2303), and WCH (CH340/CH341). Some inexpensive products have no RS-232 voltage conversion and output at 3.3 V/5 V TTL levels, so check for the "RS-232 (±3 to ±15 V)" label. Connecting a TTL output directly can damage the device.

The OS sees it as a COM port (Windows), `/dev/cu.*` (macOS), or `/dev/ttyUSB*` or `/dev/ttyACM*` (Linux). Support varies with the chip part number and OS version; the deciding factors are whether macOS is Intel or Apple Silicon, the driver signature on Windows, and whether Linux has an in-kernel driver. Get drivers from the chip maker's official source.

## Price

The price varies with the chip, isolation, connector, and cable length. Compare by the total including not just the unit but conversion connectors, shipping, return terms, and warranty. If you connect devices with different ground potentials, consider an isolated model too.

## Pre-purchase checklist

- Are DTE/DCE, DB9/DB25, male/female, and pin assignment settled?
- Do you know whether you need straight or crossover, and which control lines?
- Is it a true RS-232 output, and is the chip and OS driver support clear?
- Did you compare by the total including conversion connectors, shipping, and warranty?

## After purchase

Plug it into the PC without connecting a device and check that it is recognized as a COM port. Next, short TxD and RxD on the adapter side (pins 2 and 3 on both DB9 and DB25) and see whether characters sent from a terminal come back. When connecting a device, power it off, wire it, and set the baud rate, data bits, parity, stop bits, and flow control to the same values as the device.

## Summary

- Check DTE/DCE in the order of manual, pinout, and actual measurement, and note that pins 2 and 3 swap between DB9 and DB25
- Decide straight or null modem from the combination of roles, and check the control-line wiring diagram too
- Settle before buying: true RS-232 output, chip and OS driver support, and the total price

## References

- Wikipedia "RS-232": [Page](https://en.wikipedia.org/wiki/RS-232) (checked: 2026-12-13)
- Wikipedia "Null modem": [Page](https://en.wikipedia.org/wiki/Null_modem) (checked: 2026-12-13)
- Wikipedia "Serial port": [Page](https://en.wikipedia.org/wiki/Serial_port) (checked: 2026-12-13)
- Silicon Labs "CP210x USB to UART Bridge VCP Drivers": [Page](https://www.silabs.com/software-and-tools/usb-to-uart-bridge-vcp-drivers) (checked: 2026-12-13)
