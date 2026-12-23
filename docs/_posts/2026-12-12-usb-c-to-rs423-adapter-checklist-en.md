---
layout: post
title: "Before buying a USB-C to RS-423 conversion adapter"
description: "Before buying an adapter to connect RS-423 devices to a USB-C port, this article organizes six points to match against the connected device and adapter manuals: the difference between RS-423 and RS-232/RS-422, wiring with one signal line and a common ground, termination, supported OS, power, and price."
category: device
translation_key: usb-c-to-rs423-adapter-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-rs423-adapter-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1295.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB-C%20RS423%20%E3%82%A2%E3%83%80%E3%83%97%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

RS-423 (TIA/EIA-423) is an unbalanced (single-ended) serial standard that sends data as the voltage difference between one signal line and a common ground. Though its voltages look similar to differential RS-422, the way signals are conceived differs. Adapters converting USB-C to RS-423 are limited in number, so before buying, check the manuals of the device you connect and the adapter side by side. For the differential 4-wire type, see the pre-purchase checklist for [USB-C to RS422 conversion adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs422-adapter-checklist/); for common devices, see the pre-purchase checklist for [USB-C to RS-232 conversion adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-adapter-checklist/); for serial connections in general, see the pre-purchase checklist for [USB-C serial conversion adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-serial-adapter-checklist/).

## What to check before buying

Once you find candidates, write out the following six items and match the product information against the manual of the connected device. For items you don't understand, don't fill them in by guessing; confirm with the manufacturer's contact.

| Check | What to confirm |
| --- | --- |
| Identifying the standard | Is the connected device RS-423, RS-232, or RS-422? Unbalanced or differential, direction of transmit and receive |
| Wiring | Tx→Rx, Rx→Tx crossing, common GND, ground wire run alongside the signal line |
| Termination | Where the resistor value is attached, built-in or external, is it double-terminated? |
| Supported OS | Does it support your OS version and CPU type, and is the chip part number and official driver source known? |
| Power | USB bus power or external power, isolated or not, does it supply power to the device side? |
| Price | Total payment including included cable, terminal block, termination resistor, shipping, warranty, and return terms |

Identify the standard first. RS-423 is a one-direction-oriented standard where one transmitter connects to up to ten receivers, with signals Tx, Rx, and GND. RS-232 is also unbalanced but has different voltage specifications, and RS-422 is full-duplex 4-wire using two differential pairs. Don't assume they can interconnect just because the voltages are close; check the standard name and signal direction in the device manual.

For wiring, cross the adapter's Tx to the device's Rx and Rx to the device's Tx, and make GND common. Since RS-423 uses ground as the signal reference, it is important to run the ground wire alongside the signal wire. With devices that are far apart or connected to different power systems, ground potential differences can cause communication failures that are hard to diagnose. For multi-drop connections, check in the wiring diagram whether all receiving devices share the same ground.

For termination, the standard allows both with and without. For long cables or high speeds, put a resistor matched to the cable's characteristic impedance between the signal line and ground at the receiving end. Follow the value specified in the adapter or device manual, and don't attach it anywhere but the two ends of the bus. Check how to switch built-in types, and where to attach external ones; to avoid double termination, write out the bus configuration first.

Supported OS is determined by the internal USB-serial conversion chip. Generally it appears as a COM port on Windows and a /dev/tty name on Linux or macOS. Check the chip part number and whether an official driver exists for your OS version and CPU type. Even adapters advertised as RS-423 may actually use RS-232 or RS-422 chips, so read not just the product page wording but the manufacturer's datasheet.

For power, check whether it runs on USB bus power or needs external power. Isolated types can separate grounds but cost more and may limit how power is supplied. If it supplies power to the device side, check that it matches the required voltage and current. Check that the USB-C port supports data communication rather than charging only, and that the cable also supports data.

For price, compare including not just the unit price but the included USB-C cable, terminal block, termination resistor, shipping, warranty, and return terms. RS-423-compatible products have few options and tend to be expensive, so judge by whether the features you need are covered.

## After purchase

When it arrives, first plug only the adapter into the PC without connecting a device, and check whether a port appears in the OS device list. If not, reinstall the driver and try another port or cable. Next, in communication software, set the baud rate, data bits, parity, and stop bits to the same values as the device.

1. Short Tx and Rx for loopback and check whether sent characters come back unchanged.
2. With the power off, check the Tx/Rx crossing and common GND, then wire.
3. Try from a low speed and raise it to the target once stable.
4. For garbled text suspect the speed and parity; for one direction only, the wiring crossover.
5. If unstable, review the termination position, ground wire, cable length, and distance from noise sources.

## Summary

- Before buying, match six points against the manual: standard, wiring, termination, supported OS, power, and price
- RS-423 is unbalanced, so run ground with the signal line and watch for potential differences and double termination
- After purchase, verify in the order of port recognition, loopback, and connection at a low speed to isolate problems

## References

- Wikipedia "RS-423": [Page](https://en.wikipedia.org/wiki/RS-423) (checked: 2026-12-13)
- Wikipedia "RS-422": [Page](https://en.wikipedia.org/wiki/RS-422) (checked: 2026-12-13)
- Wikipedia "RS-232": [Page](https://en.wikipedia.org/wiki/RS-232) (checked: 2026-12-13)
- Wikipedia "Serial port": [Page](https://en.wikipedia.org/wiki/Serial_port) (checked: 2026-12-13)
