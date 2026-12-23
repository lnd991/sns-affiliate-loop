---
layout: post
title: "Before buying a USB-C to RS-232 (Mini-DIN 8-pin) adapter"
description: "Before connecting an 8-pin mini-DIN serial device to USB-C, this article organizes the procedure for matching against the device manual: male/female of the connector, pinout, the difference between RS-232 and RS-422, conversion chip, supported OS, and total price."
category: device
translation_key: usb-c-to-rs232-mini-din8-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-rs232-mini-din8-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50041-usb-c-to-rs232-mini-din8-checklist.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB-C%20RS232%20Mini%20DIN8&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

8-pin mini-DIN looks the same, but the signal assignments differ by device. Don't choose a USB-C to RS-232 adapter by shape alone; check the signal standard and pinout in the device manual. For the checkpoints for 8-pin mini-DIN, see the [pre-purchase checklist for mini-DIN (8-pin) adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-mini-checklist/); for the basics of serial conversion, see the [pre-purchase checklist for serial conversion adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-serial-adapter-checklist/); for keeping a record of router settings, see the [router admin screen checklist](/sns-affiliate-loop/en/2026/12/12/router-admin-settings-checklist/).

## The six items to write out before buying

| Check | What to confirm |
| --- | --- |
| Connector shape | Do the 8-pin mini-DIN male/female and key orientation match the device side? |
| Pinout | Do TXD, RXD, GND, and control lines match the wiring diagram in the manual? |
| Signal standard | RS-232, or RS-422/RS-423? Does the adapter support it? |
| Conversion chip | Is the part number and the manufacturer's official driver source known? |
| Supported OS | Are the version and CPU (Intel/Apple Silicon) in the compatibility table? |
| Price | What is the total including accessories, shipping, warranty, and returns? |

## Mini-DIN 8-pin is not serial-only

mini-DIN 8 is used not only for Mac and Sun serial ports but also for modems, radio equipment, measuring instruments, PLCs, and more; it is not serial-only. Check whether it is DTE (terminal side) or DCE (modem side); between two DTEs, crossover connection swapping TXD and RXD may be needed.

## Even the same 8 pins have different pinouts

| Pin | Example of a Mac serial cable | Sun IPC/IPX DIN8 cable |
| --- | --- | --- |
| 1 | HSKo | DTR |
| 2 | HSKi/CLK | CTS |
| 3 | TxD− | TXD |
| 4 | GND | GND |
| 5 | RxD− | RXD |
| 6 | TxD+ | RTS |
| 7 | Not connected (depends on cable) | DCD |
| 8 | RxD+ | RTXC |

The Mac is differential: pin 3 TxD−, pin 5 RxD−, pin 6 TxD+, pin 8 RxD+; the Sun is single-ended: pin 3 TXD, pin 5 RXD, with DCD on pin 7. Even the same pin 3 means different things, so don't judge by the "8-pin" or "for Mac" labels alone; match the wiring diagram.

## Watch out for confusion with RS-422

The Mac 8-pin is typically RS-422. RS-422 is a two-wire voltage difference, while RS-232 is single-ended, expressed as the voltage between a signal line and ground, so the mechanism differs. The Mac port can also switch to RS-232 mode, and Sun also lets you choose RS-232 (±12 V) or RS-423 (±5 V) with a jumper depending on the model. Passive conversion doesn't change the signal level, so you need a standard-compliant adapter or converter.

## Conversion chip and supported OS

Chips include FTDI, CP210x, CH340, and PL2303. The driver may be included in the OS or obtained from the manufacturer, so check the official compatibility table from the part number. Port names are a COM number on Windows, /dev/cu.* on macOS, /dev/ttyUSB* on Linux, etc.; check down to the OS version and CPU type. Also check that USB-C supports data communication.

## Price and checks after purchase

Compare prices by the total including not just the unit but a USB-C cable, conversion connector, isolation, shipping, warranty, and return terms.

When it arrives, plug the adapter alone into the PC and check port recognition, then short TXD and RXD and try loopback. Wire with the device powered off, and match the baud rate, parity, flow control, etc. to the device. For garbled text, suspect the baud rate and parity; for one direction only, suspect TXD/RXD and GND.

## Summary

- 8-pin mini-DIN has a common shape, but the pinout differs by device
- Macs are typically RS-422, and the signal standard may not match RS-232
- Check the official driver compatibility table from the chip part number, and compare prices by the total

## References

- Wikipedia "Mini-DIN connector": [Page](https://en.wikipedia.org/wiki/Mini-DIN_connector) (checked: 2026-12-13)
- Wikipedia "Serial port": [Page](https://en.wikipedia.org/wiki/Serial_port) (checked: 2026-12-13)
- Wikipedia "RS-422": [Page](https://en.wikipedia.org/wiki/RS-422) (checked: 2026-12-13)
- Wikipedia "USB-to-serial adapter": [Page](https://en.wikipedia.org/wiki/USB-to-serial_adapter) (checked: 2026-12-13)
- SunHELP "Serial Port & Cable Pinouts": [Page](https://web.archive.org/web/20130515114924/http://www.sunhelp.org/unix-serial-port-resources/serial-pinouts/) (checked: 2026-12-13)
