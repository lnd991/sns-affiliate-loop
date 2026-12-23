---
layout: post
title: "Before buying a USB-C to serial console adapter"
description: "Before buying an adapter to connect USB-C to a router or switch console port, this article organizes six points to match against the connected device's manual: what the console is used for, the voltage difference between RS-232 and TTL, pinout, conversion chip, supported OS and terminal settings, and price."
category: device
translation_key: usb-c-to-rs232-serial-console-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-rs232-serial-console-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50035-usb-c-to-rs232-serial-console-checklist.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB-C%20RS232%20%E3%82%B3%E3%83%B3%E3%82%BD%E3%83%BC%E3%83%AB&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Routers, switches, servers, and NAS can be configured from a serial console even when the network is unavailable. USB-C to RS-232 adapters look similar but differ in voltage, pinout, chip, and supported OS. For the overall picture, see the [pre-purchase checklist for USB-C serial conversion adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-serial-adapter-checklist/); for the cable type, see the [guide to choosing a USB-C to RS-232 cable](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-cable-checklist/); for the router side, see the [checklist for checking initial settings in a router's admin screen](/sns-affiliate-loop/en/2026/12/12/router-admin-settings-checklist/).

## What to check before buying

Once you have narrowed down candidates, note the following six items and check them side by side with the device manual and the adapter's spec sheet. Don't guess at items you can't fill in; ask the manufacturer or dealer.

| Check | What to confirm |
| --- | --- |
| Console purpose | The device you operate, the connector shape (DB9, RJ45, USB, pin header), the cable you need |
| Voltage difference | Is the device RS-232 (±3 to ±15 V) or TTL (3.3 V/5 V), the adapter's label, isolation |
| Pinout | DB9 male/female, TX/RX/GND, DTE/DCE, straight or null modem, control lines |
| Chip | Part number, driver source, not counterfeit, support for each OS |
| Supported OS and settings | OS and version, port name, baud rate, 8N1, flow control, VT100/ANSI, Break |
| Price | Total including unit, accessories, shipping, tax, returns, and warranty |

### Console purpose and connector

First, decide which device you will operate through which connector. DB9 and RJ45 console ports are often designed as RS-232, and pin headers on a board as TTL, but always check the manual. The RJ45 console is not Ethernet, so don't plug it into a LAN port; use a rollover (console) cable.

### Voltage difference

RS-232 represents 0 and 1 with +3 to +15 V and −3 to −15 V, while TTL uses logic levels of 0 V and 3.3 V or 5 V. Connecting an RS-232 adapter to a TTL console can damage the device, and conversely a TTL adapter won't communicate with RS-232 equipment. Match the product name's "RS-232," "TTL," or "UART" with the wording on the device side. In environments where the PC and device are on different power systems with a ground potential difference, consider an isolated model.

### Pinout

On DE-9, as seen from DTE, pin 2 is TxD, pin 3 is RxD, and pin 5 is GND. If the peer is DCE you need straight wiring; if both are DTE you need a null modem that swaps TX and RX. Console ports are DTE or DCE depending on the device, so match the pin table in the manual with the adapter's male/female. For devices that use RTS/CTS, also check that the adapter brings out the control lines.

### Chip

Conversion chips include FTDI, Silicon Labs (CP210x), Prolific (PL2303), and WCH (CH340/CH343). Knowing the part number lets you confirm the official driver and supported OS. FTDI chips have a history of driver problems over counterfeit parts, so after purchase check the VID/PID and consider returning it if suspicious. Check support for Apple Silicon macOS, signed drivers on Windows, and the in-kernel driver on Linux in the manufacturer's guidance before buying.

### Supported OS and terminal settings

Port names differ by OS: COM3 etc. on Windows, /dev/cu.* on macOS, /dev/ttyUSB0 etc. on Linux. Use terminal software such as PuTTY, Tera Term, or minicom, and start in serial mode with baud rate, 8 data bits, 1 stop bit, no parity, no flow control (8N1). Match the baud rate to the manual's value (9600, 115200, etc.) and review it if text is garbled. Set the display to VT100/ANSI, turn local echo off, and for devices you want to interrupt at boot, check whether you can send Break.

### Price

Don't compare by unit price alone; look at the total including DB9→RJ45 conversion or rollover cable, USB-C cable, shipping, tax, returns, and warranty. Isolated models or models that bring out control lines have more parts and are generally more expensive. Inexpensive products tend to lack chip and driver information, so prioritize whether the part number and supported OS can be confirmed.

## After purchase

When it arrives, first plug only the adapter into the PC without connecting a device, and check whether a port is added. Next, short pins 2 and 3 of the DB9 for loopback and see whether sent characters come back unchanged. When connecting a device, power it off, match the baud rate, then power it on and press Enter. For garbled text check the baud rate and parity; for no response review in order the TX/RX swap, flow control, GND, and DTR/RTS.

## Summary

- Match the console purpose, voltage, pinout, chip, supported OS, and price against the manual
- Don't confuse RS-232 with TTL; match the wording on the device and the adapter
- After purchase, verify in the order of port recognition, loopback, then communication settings

## References

- Wikipedia "RS-232": [Page](https://en.wikipedia.org/wiki/RS-232) (checked: 2026-12-13)
- Wikipedia "Null modem": [Page](https://en.wikipedia.org/wiki/Null_modem) (checked: 2026-12-13)
- Wikipedia "Rollover cable": [Page](https://en.wikipedia.org/wiki/Rollover_cable) (checked: 2026-12-13)
- Wikipedia "USB-C": [Page](https://en.wikipedia.org/wiki/USB-C) (checked: 2026-12-13)
- Wikipedia "FTDI": [Page](https://en.wikipedia.org/wiki/FTDI) (checked: 2026-12-13)
- PuTTY Documentation "Connecting to a local serial line": [Page](https://documentation.help/PuTTY/using-serial.html) (checked: 2026-12-13)
