---
layout: post
title: "Before buying a USB-C to RS-422 conversion adapter"
description: "Before buying an adapter to connect RS-422 devices to a USB-C port, this article organizes six points to match against the connected device and adapter manuals: the difference between RS-422 and RS-485/RS-232, 4-wire wiring, termination resistors, supported OS, power, and price."
category: device
translation_key: usb-c-to-rs422-adapter-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-rs422-adapter-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1282.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB-C%20RS422%20%E3%82%A2%E3%83%80%E3%83%97%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

RS-422 is a 4-wire standard that uses two differential signal pairs for transmit and receive. USB-C to RS-422 adapters look similar but differ in the supported standard, pin assignment, presence of termination resistors, and driver availability. Before buying, check the manuals of the device you connect and the adapter side by side. For related standards, see the pre-purchase checklists for [USB-C to RS485 conversion adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs485-adapter-checklist/) and [USB-C to RS-232 conversion adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-adapter-checklist/); for serial connections in general, see [USB-C serial conversion adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-serial-adapter-checklist/).

## What to check before buying

Once you find candidates, write out the following six items and match the product information against the manual of the device you will connect. For items you don't understand, don't fill them in by guessing; confirm with the manufacturer's contact.

| Check | What to confirm |
| --- | --- |
| Identifying the standard | Is the connected device RS-422, RS-485, or RS-232? Differential or single-ended, full duplex or half duplex? |
| 4-wire wiring | Direction of Tx+/Tx−, Rx+/Rx−, the combination crossed with the other side, how ground is taken |
| Termination resistor | What resistance goes where, built-in or external, is it double-terminated? |
| Supported OS | Does it support your OS version and CPU type, and is the chip part number and official driver source known? |
| Power | USB bus power or external power, isolated or not, does it supply power to the device side? |
| Price | Total payment including included cable, terminal block, termination resistor, shipping, warranty, and return terms |

Identify the standard first. RS-422 uses differential signals and suits one transmitter connecting to up to ten receivers. RS-485 uses the same differential signals but is a multipoint type where several devices can transmit, commonly 2-wire half duplex. RS-232 is a single-ended signal referenced to ground. Since interconnection is constrained, check in the manual which one your device is and how many wires it uses.

For 4-wire wiring, cross the transmit pair and the receive pair: basically connect the adapter's Tx+ to the device's Rx+ and Rx+ to the device's Tx+. The A/B labels can be reversed by manufacturer, so record them by matching the +/- and TX/RX markings with the wiring diagram. Make GND common too, and watch for ground potential differences.

For the termination resistor, to suppress signal reflections at the cable ends, put a resistor close to the characteristic impedance across the differential pair (120 Ω is a guideline for twisted pair). Terminate only at both ends of the bus, not at intermediate devices. For built-in types check how to switch; for external ones check where to attach. To avoid double termination, write out the bus configuration first.

Supported OS is determined by the internal USB-serial conversion chip. Generally it appears as a COM port on Windows and a /dev/tty name on Linux or macOS. Check the chip part number and whether an official driver exists for your OS version and CPU type. For compatible chips, also check the driver source.

For power, check whether it runs on USB bus power or needs external power. Isolated types can separate grounds but cost more and may limit how power is supplied. If it supplies 5 V etc. to the RS-422 side, check that it matches the required voltage and current of the other device. Also check that the USB-C port supports data communication.

For price, compare including not just the unit price but the included USB-C cable, terminal block, termination resistor, shipping, warranty, and return terms. Isolated types tend to be expensive.

## After purchase

When it arrives, plug only the adapter into the PC and check whether a port appears in the OS device list. If not, reinstall the driver and try another port or cable. Next, in communication software, set the baud rate, data bits, parity, and stop bits to the same values as the device.

1. Short Tx and Rx for loopback and check whether sent characters come back unchanged.
2. With the power off, check the Tx/Rx pair crossing and common GND, then wire.
3. Try from a low speed and raise it to the target once stable.
4. For garbled text suspect the speed and parity; for one direction only, the wiring crossover.
5. If unstable, review the termination position, cable length, and distance from noise sources.

As a related article, you can also check [how to choose a USB-C to RS-485 isolation adapter](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs485-isolated-checklist/).

## Summary

- Before buying, match six points against the manual: standard, 4-wire wiring, termination resistor, supported OS, power, and price
- Terminate only at both ends of the bus, and record the wiring diagram assuming A/B and TX/RX are reversed between manufacturers
- After purchase, verify in the order of port recognition, loopback, and connection at a low speed to isolate problems

## References

- Wikipedia "RS-422": [Page](https://en.wikipedia.org/wiki/RS-422) (checked: 2026-12-13)
- Wikipedia "RS-485": [Page](https://en.wikipedia.org/wiki/RS-485) (checked: 2026-12-13)
- Wikipedia "RS-232": [Page](https://en.wikipedia.org/wiki/RS-232) (checked: 2026-12-13)
- Wikipedia "Serial port": [Page](https://en.wikipedia.org/wiki/Serial_port) (checked: 2026-12-13)
- SparkFun "Serial Communication": [Page](https://learn.sparkfun.com/tutorials/serial-communication/all) (checked: 2026-12-13)
