---
layout: post
title: "Before buying a USB-C to RS-232 mini-DIN (8-pin) adapter"
description: "Before connecting an 8-pin mini-DIN RS-232 device to USB-C, this article organizes six points to match against the device and adapter manuals: connector shape, pinout, signal standard, conversion chip, supported OS, and price."
category: device
translation_key: usb-c-to-rs232-mini-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-rs232-mini-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-9045.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB-C%20RS232%20%E3%83%9F%E3%83%8B&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

8-pin mini-DIN connectors look the same but have different signal assignments depending on the device. In particular, the round serial port on old Macs is RS-422, not RS-232, so an adapter that only matches the connector shape won't connect. The basics of RS-232 conversion are organized in the [guide to choosing a USB-C to RS-232 conversion adapter](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-adapter-checklist/), and serial connections in general in the [guide to choosing a USB-C serial conversion adapter](/sns-affiliate-loop/en/2026/12/12/usb-c-to-serial-adapter-checklist/). If you want to keep a record before connecting to a router and changing settings, the [checklist for checking initial settings in a router's admin screen](/sns-affiliate-loop/en/2026/12/12/router-admin-settings-checklist/) is also useful.

## What to check before buying

Once you find a candidate, write the following six items in a note, and check them side by side with the connected device's manual and the product's information. Don't guess at items you can't fill in; ask the manufacturer's support desk.

| Check | What to confirm |
| --- | --- |
| Connector shape | Do the 8-pin mini-DIN male/female match the device side? Since there is no locking mechanism, is it not in a place where it easily comes out? |
| Pinout | Do the wiring diagram in the manual and the adapter's TXD/RXD/GND, +/−, and control-line assignments match? |
| Signal standard | Are both device and adapter RS-232? Are they RS-422 or RS-423? Differential or single-ended? |
| Conversion chip | Is the USB-serial conversion chip part number known, and is the manufacturer's official driver source stated? |
| Supported OS | Is it not just the OS name but the version and CPU type (Intel/Apple Silicon, etc.) in the support table? |
| Price | What is the total including included cables, conversion connectors, isolation, shipping, warranty, and return terms? |

## Even the same 8 pins carry different signals

mini-DIN 8 has a common shape about 9.5 mm in diameter, but the meaning of the pins is not fixed by a standard. Representative examples:

| Device example | Connector signals |
| --- | --- |
| Mac printer/modem port | RS-422 (pin 3 TxD−, pin 5 RxD−, pin 6 TxD+, pin 8 RxD+, pin 4 GND) |
| Sun serial port | RS-232 or RS-423 (pin 3 TXD, pin 5 RXD, pin 4 GND, control lines assigned separately) |
| Some Mitsubishi Electric sequencer models | RS-422 |
| Amateur radio equipment etc. | Assignment per device |

Even with the same "8 pins," Mac and Sun have different control-line positions. Even if the product name says "for Mac" or "for Sun," check the supported models and the wiring diagram.

## Compatibility with Macs and old equipment

The Mac's 8-pin round serial port is differential RS-422, which is electrically different from RS-232's single-ended ± voltage signals. A passive adapter that only converts the connector won't convert the signal levels either. To connect to a Mac, you need a USB adapter that supports RS-422, or an RS-422 to RS-232 converter in combination.

Sun equipment is set to either RS-232 or RS-423 depending on the model, and some switch it with a jumper on the board. Match the device-side setting with the adapter's supported standard in the manuals. For devices that use control lines such as DTR, CTS, RTS, and DCD, check whether you need flow control and status monitoring, not just data.

## Chip and supported OS

The conversion chip on the USB-C side determines the type of port the OS sees. Generally it appears as a COM number on Windows and a /dev/tty name on macOS or Linux. Since it may work with the OS's built-in driver or may need the manufacturer's, don't judge by the "supported OS" on the product page alone; check the official support table from the chip part number.

On macOS support may differ between Intel and Apple Silicon versions, and on Windows by OS version. Write out the OS and version and CPU type you use, and check them one by one against the official table. Also check whether the USB-C port supports data communication and whether the cable is charging-only.

## Price

8-pin mini-DIN adapters have few options, and even products that look the same differ in total cost depending on included accessories and features. Line up the USB-C cable, male/female conversion connectors, and isolation, and compare including shipping, warranty, and return terms. Whether you can return it if the pinout doesn't match is a point you especially want to confirm.

## After purchase

1. Plug only the adapter into the PC without connecting a device, and check whether a port appears in the device list.
2. In communication software, short TXD and RXD for loopback and see whether sent characters come back unchanged.
3. Wire with the power off, and set the baud rate, data bits, parity, stop bits, and flow control to the same values as the device.
4. For garbled text, suspect the baud rate and parity; for one direction only, suspect the TXD/RXD direction and common GND.

## Summary

- 8-pin mini-DIN has a common shape, but the pinout differs by device
- Old Mac serial ports are RS-422, so the signal standard doesn't match RS-232 adapters
- Check the official driver compatibility table from the chip part number, down to the OS version and CPU type
- Compare prices by the total including accessories, shipping, warranty, and return terms

## References

- Wikipedia "Mini-DIN connector": [Page](https://en.wikipedia.org/wiki/Mini-DIN_connector) (checked: 2026-12-13)
- Wikipedia "Serial port": [Page](https://en.wikipedia.org/wiki/Serial_port) (checked: 2026-12-13)
- Wikipedia "Mini-DIN connector" (Japanese edition): [Page](https://ja.wikipedia.org/wiki/%E3%83%9F%E3%83%8BDIN%E3%82%B3%E3%83%8D%E3%82%AF%E3%82%BF) (checked: 2026-12-13)
- SunHELP "Serial Port & Cable Pinouts": [Page](https://web.archive.org/web/20130515114924/http://www.sunhelp.org/unix-serial-port-resources/serial-pinouts/) (checked: 2026-12-13)
