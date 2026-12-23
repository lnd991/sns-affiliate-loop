---
layout: post
title: "Before buying a USB-C to RS-232 (RJ45) console cable"
description: "Before buying an RS-232 cable to connect USB-C to an RJ45 console port, this article summarizes six points to match against the device manual and wiring diagram: manufacturer differences in RJ45 pinout, whether rollover is needed, compatible devices, conversion chip, supported OS, and price."
category: device
translation_key: usb-c-to-rs232-rj45-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-rs232-rj45-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-9059.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB-C%20RS232%20RJ45&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

For initial setup of routers, switches, firewalls, UPSes, and PLCs, a serial cable from USB-C to the RJ45 console port is sometimes used. It looks like a LAN cable, but what flows is an RS-232 signal, and the RJ45 pin assignment is not consistent across manufacturers. For checking the cable alone, see the [pre-purchase checklist for USB-C to RS-232 cables](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-cable-checklist/); for serial connections in general, see the [pre-purchase checklist for USB-C serial cables (console cables)](/sns-affiliate-loop/en/2026/12/12/usb-c-to-serial-cable-checklist/); for settings after connecting, see the [checklist for checking initial settings in a router's admin screen](/sns-affiliate-loop/en/2026/12/12/router-admin-settings-checklist/).

## What to check before buying

Once you have narrowed down candidates, note the following six items, and check them side by side with the connected device's manual and wiring diagram and the cable's spec sheet. Don't guess at items you can't fill in; ask the manufacturer or dealer.

| Check | What to confirm |
| --- | --- |
| RJ45 pinout | Which pins are TX, RX, GND on the device side, is it a manufacturer-proprietary arrangement, is rollover assumed? |
| Rollover | Is the cable straight or crossover, which does the device require? |
| Compatible devices | Is the console port RS-232 or TTL, do the voltages match, is the RJ45 not shared with LAN? |
| Conversion chip | Chip part number, is the driver source the chip maker's official one? |
| Supported OS | OS and version used, support for Apple Silicon Mac and Windows 11 |
| Price | Total payment including conversion connector, shipping, returns, and warranty |

### RJ45 pinouts differ by manufacturer

The RJ45 connector itself is a standard part, but the signal assignment for console use is not unified. The Cisco-style arrangement and those of Juniper, Huawei, MikroTik, APC, etc. are not necessarily the same, and the positions of TX, RX, and GND may differ. Open the "console port pin assignment" in the device manual and check the numbers and signal names one by one. If there is no wiring diagram, look for the model number of a cable known to work with the same model in the manufacturer's support information.

### Rollover or straight?

A rollover cable is wired with the order reversed at the RJ45 ends, e.g., pin 1 to 8 and 2 to 7. Cisco-style console connections often assume rollover, while some devices require straight wiring. If the device side is DB9 and the cable side RJ45, the wiring of the conversion connector also matters. Check in the wiring diagrams of both the cable and the conversion connector that TX→RX, RX→TX, and GND→GND are satisfied.

### Compatible devices and signal levels

Even an RJ45 console port isn't necessarily RS-232 (positive/negative voltages) inside; some devices are TTL (3.3 V or 5 V). Connecting a cable with mismatched voltage can damage the device, so check the "RS-232," "UART," or "TTL" wording in the manual. Some models share the RJ45 between console and LAN use, so also see whether it is labeled "CONSOLE."

### Conversion chip and supported OS

There are several USB-C to serial conversion chips: FTDI, Silicon Labs, Prolific, WCH, and more. The part number is often on the product page and can also be checked in the device properties after purchase. Compatible or counterfeit products may stop being recognized by the genuine driver after an OS update, so first check whether you can use the chip maker's official driver. For supported OS, check Windows, macOS, and Linux separately against the version you use in the chip maker's table. macOS support may differ between Intel and Apple Silicon versions, and on Linux the driver may be included in the kernel.

### Price

Compare by the total including not just the unit price but RJ45→DB9 conversion connectors, shipping, return terms, and warranty.

## After purchase

Plug only the cable into the PC without connecting a device, and check that it is recognized as a COM port or /dev/ttyUSB0, /dev/cu.*. Next, do a loopback shorting TX and RX and see whether sent characters come back unchanged. When connecting a device, power it off, wire it, and set the baud rate, data bits, parity, stop bits, and flow control to the same values as the device. For garbled text check the baud rate and parity; if only transmission fails, review the TX/RX swap and common ground.

## Summary

- Before buying, match six points against the manual: RJ45 pinout, rollover, compatible devices, chip, supported OS, and price
- The RJ45 arrangement differs by manufacturer, and since it can be damaged depending on whether the signal is RS-232 or TTL, check the wording and wiring diagram
- After purchase, verify in the order of port recognition, loopback, then communication settings

## References

- Wikipedia "RS-232": [Page](https://en.wikipedia.org/wiki/RS-232) (checked: 2026-12-13)
- Wikipedia "Rollover cable": [Page](https://en.wikipedia.org/wiki/Rollover_cable) (checked: 2026-12-13)
- Wikipedia "Null modem": [Page](https://en.wikipedia.org/wiki/Null_modem) (checked: 2026-12-13)
- FTDI "VCP Drivers": [Page](https://ftdichip.com/drivers/vcp-drivers/) (checked: 2026-12-13)
- Silicon Labs "CP210x USB to UART Bridge VCP Drivers": [Page](https://www.silabs.com/software-and-tools/usb-to-uart-bridge-vcp-drivers) (checked: 2026-12-13)
