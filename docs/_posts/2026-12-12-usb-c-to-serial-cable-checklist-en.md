---
layout: post
title: "Before buying a USB-C to serial console cable"
description: "Before buying a console cable for serial connection from USB-C, this article organizes six points to match against the connected device's manual and cable specs: the difference between RS-232 and TTL, conversion chip compatibility, pinout, supported OS, power, and price."
category: device
translation_key: usb-c-to-serial-cable-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-serial-cable-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1391.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB-C%20%E3%82%B7%E3%83%AA%E3%82%A2%E3%83%AB%E3%82%B1%E3%83%BC%E3%83%96%E3%83%AB&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

USB-C to serial conversion cables are used in work from home too: router and switch console connections, logging from measuring instruments, board debugging. Even with the same-looking RJ45 or DB9, a console cable changes the devices it connects to and the drivers you need depending on whether it is RS-232 or TTL inside and which conversion chip it uses. For checking the adapter type, see the [pre-purchase checklist for USB-C serial conversion adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-serial-adapter-checklist/); for RS-232 devices, see the [pre-purchase checklist for USB-C to RS-232 conversion adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-adapter-checklist/); for router-side settings, see the [checklist for checking initial settings in a router's admin screen](/sns-affiliate-loop/en/2026/12/12/router-admin-settings-checklist/).

## What to check before buying

Once you have narrowed down candidates, note the following six items and check them side by side with the device manual and the cable's spec sheet. Don't guess at items you can't fill in; ask the dealer or manufacturer.

| Check | What to confirm |
| --- | --- |
| RS-232/TTL | Is the console port of the connected device RS-232 (± voltages) or TTL (3.3 V or 5 V logic levels), and does the cable's wording match? |
| Chip compatibility | Conversion chip part number, is the driver source the chip maker's official one, are there cautions about compatible or counterfeit products? |
| Pinout | Is the device side RJ45, DB9, or DB25, male/female, positions of TX/RX/GND, straight or crossover (rollover)? |
| Supported OS | OS and version used, support for Apple Silicon Mac and Windows 11, driver signature |
| Power | Is it powered from the USB side, does the TTL VCC voltage match the device when sent, isolation? |
| Price | Total payment including conversion connectors, shipping, returns, and warranty |

Check RS-232 and TTL first. RS-232 represents signals with positive and negative voltages, while TTL uses 3.3 V or 5 V logic levels, so the two don't connect as is. Feeding RS-232 voltages into a TTL terminal can damage the device, so see whether the device manual says "console," "UART," or "RS-232."

For the pinout, note that an RJ45 shape doesn't necessarily mean a console port. Check whether the device port says "CONSOLE," and look at the cable wiring diagram for the positions of TX, RX, GND and whether rollover (crossover) is needed. If a DB9 is included, check in the specs whether it is male or female and straight or null modem.

For the chip, there are several makers such as FTDI, Silicon Labs, Prolific, and WCH, and supported OS and driver source differ by part number. Compare the product page part number with the chip maker's official compatibility table, bearing in mind that compatible or counterfeit products may stop being recognized after an OS update. For supported OS, check Windows, macOS, and Linux separately for the version you use. For power, also check in the PC's specs whether the USB-C side supports data communication rather than charging only. For price, compare including not just the unit price but conversion connectors, shipping, and return terms.

## After purchase

When it arrives, plug only the cable into the PC without connecting the device, and check whether it is recognized as a COM port, `/dev/ttyUSB0`, `/dev/cu.*`. Next, open the terminal software and match the baud rate, data bits, parity, stop bits, and flow control in the device manual. Console connections often specify 9600 baud, 8 data bits, no parity, 1 stop bit, no flow control, but values differ by model, so the manual takes priority. For garbled text check the baud rate and parity; if only transmission fails, review the TX/RX swap and common ground.

As a related article, you can also check the [pre-purchase checklist for USB-C to serial console adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-serial-console-checklist/).

## Summary

- Before buying, match six points against the manual: RS-232/TTL, chip, pinout, supported OS, power, and price
- Check the console port by the "CONSOLE" label and wiring diagram, not by the look of the RJ45
- After purchase, verify port recognition then communication settings, and for garbled text review baud rate and parity first

## References

- Wikipedia "RS-232": [Page](https://en.wikipedia.org/wiki/RS-232) (checked: 2026-12-13)
- Wikipedia "Serial port": [Page](https://en.wikipedia.org/wiki/Serial_port) (checked: 2026-12-13)
- Wikipedia "Rollover cable": [Page](https://en.wikipedia.org/wiki/Rollover_cable) (checked: 2026-12-13)
