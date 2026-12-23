---
layout: post
title: "Before connecting a scanner over USB-C to RS-232"
description: "Before using a scanner with a serial (RS-232) connection on a USB-C laptop, this article organizes six points to match against the scanner manual and the PC specs: the scanner's serial specs, the cable you need, baud rate and parity, driver, power, and price."
category: device
translation_key: usb-c-to-rs232-scanner-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-rs232-scanner-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50001.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB-C%20RS232%20%E3%82%B9%E3%82%AD%E3%83%A3%E3%83%8A%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Many field devices communicate over RS-232 (serial): handheld scanners, fixed readers, scanners built into label printers, and more. When connecting one to a laptop with only USB-C ports, it doesn't necessarily work just by inserting an adapter; you need to check the scanner's communication settings and the PC's port first. For the general idea of USB-C to RS-232 conversion, see the [guide to choosing a USB-C to RS-232 cable](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-cable-checklist/); for digitizing scanned documents, see the checklist for [document scanner apps](/sns-affiliate-loop/en/2026/12/12/document-scanner-app-checklist/); for printing the output, see the guide to [choosing a printer for working from home](/sns-affiliate-loop/en/2026/12/12/printer-selection-checklist/).

## What to check before buying

Once you have decided on a candidate scanner and conversion adapter, write the following six items in a note and match them against the spec table in the manual. Don't guess at items you can't fill in; ask the manufacturer's support desk.

| Check | What to confirm |
| --- | --- |
| Scanner serial specs | RS-232C or TTL, DTE or DCE, DB9 male/female, pin assignment of TX/RX/GND and control lines, required voltage level |
| Cable needed | Straight or crossover (null modem), all-in-one DB9→USB-C or adapter type, cable length, screws |
| Baud rate and parity | Baud rate, data bits, parity, stop bits, flow control, terminator after sending (CR/LF etc.) |
| Driver | Chip part number, driver for your OS and version on the official site, how to fix the COM port number |
| Power | Is the scanner bus-powered or AC-powered, USB-C power capability, total power through a hub, isolation needed |
| Price | Total including unit, conversion adapter, power supply, spare cable, shipping, returns, warranty, and support period |

Check the scanner's serial specs first. RS-232C represents signals with positive and negative voltages, so it doesn't connect as is to TTL devices that use 3.3 V or 5 V logic levels. Also, whether the scanner is a terminal (DTE) or a modem (DCE) changes whether straight or crossover is needed. On a common DB9, pin 2 is receive (RXD), pin 3 is transmit (TXD), and pin 5 is ground (GND), but assignments differ by device, so check the wiring diagram in the manual.

For the cable you need, decide first whether crossover connection swapping TX and RX is required, then choose. For baud rate and parity, align the scanner's defaults with the settings of the receiving app. Even the commonly used 8N1 (8 data bits, no parity, 1 stop bit) can differ by device, so copy the values in the manual as they are. Most garbled text is caused by a baud rate or parity mismatch.

For the driver, check which chip the conversion uses (FTDI, Silicon Labs, Prolific, WCH, etc.) and whether the driver for your OS can be obtained from the official site. For power, since an RS-232 cable itself doesn't supply power, check the scanner's power method. If the PC and scanner are on different power systems, an isolated adapter is safer. For price, compare including not just the unit but accessories and support.

## After purchase

When it arrives, first plug only the adapter into the PC without connecting the scanner, and check whether it is recognized as a device. Next, short TX and RX in your communication software and see whether sent characters come back unchanged, isolating the adapter's transmit/receive. Then wire the scanner with the power off, and set the baud rate, data bits, parity, stop bits, and flow control as the manual says. Read an actual barcode or label and check whether the digit count, leading zeros, and terminator reach the app. If it can't read, review in the order of the settings, the TX/RX swap, and common GND.

As a related article, you can also check the pre-purchase checklist for [USB-C to barcode scanners](/sns-affiliate-loop/en/2026/12/12/usb-c-to-barcode-scanner-checklist/).

## Summary

- Before buying, match six points against the manual: serial specs, cable, baud rate and parity, driver, power, and price
- Check RS-232C or TTL and DTE or DCE, and decide whether straight or crossover is needed
- Align the communication settings between the scanner and the app, and after purchase start with a loopback of the adapter alone

## References

- USB Implementers Forum "USB Type-C® Cable and Connector Specification": [Page](https://www.usb.org/usb-type-cr-cable-and-connector-specification) (checked: 2026-12-13)
- USB Implementers Forum "USB Charger (USB Power Delivery)": [Page](https://www.usb.org/usb-charger-pd) (checked: 2026-12-13)
- FTDI "VCP Drivers": [Page](https://ftdichip.com/drivers/vcp-drivers/) (checked: 2026-12-13)
- Silicon Labs "USB to UART Bridge VCP Drivers": [Page](https://www.silabs.com/developers/usb-to-uart-bridge-vcp-drivers) (checked: 2026-12-13)
- Microsoft "SerialPort Class": [Page](https://learn.microsoft.com/en-us/dotnet/api/system.io.ports.serialport) (checked: 2026-12-13)
