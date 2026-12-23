---
layout: post
title: "Before buying a USB-C to RS-485 isolation adapter"
description: "Before buying an isolated adapter to connect RS-485 devices to USB-C, this article organizes six points to match against device and adapter documentation: what isolation means, when it is needed, how isolation voltage is stated, termination resistor, supported OS, and price."
category: device
translation_key: usb-c-to-rs485-isolated-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-rs485-isolated-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-9032.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB-C%20RS485%20%E7%B5%B6%E7%B8%81&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When connecting measuring instruments, PLCs, power meters, or sensors over RS-485 from a laptop's USB-C port, a non-isolated conversion adapter may make communication unstable or damage the device. The isolated type differs in that it carries parts that separate the electrical connection between the PC side and the RS-485 side. So that you don't choose by connector shape and product name alone, let's first grasp the terms and the check items. For the difference from a general adapter, see the pre-purchase checklist for [USB-C to RS485 conversion adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs485-adapter-checklist/); for the all-in-one cable type, see the pre-purchase checklist for [USB-C to RS-485 cables](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs485-cable-checklist/); for serial connections in general, see the pre-purchase checklist for [USB-C serial conversion adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-serial-adapter-checklist/).

## What isolation is

Isolation means conveying the signal but cutting the electrical continuity between the two sides. Inside the adapter, the digital signal is generally conveyed through isolation elements (transformers, capacitive coupling, photocouplers, etc.), and the bus side has its own dedicated power supply. This lets it communicate even when the PC ground and the device ground are not at the same potential, and blocks noise due to ground loops and the path of overvoltage or surges entering the PC from the device side.

## When isolation is needed

- The PC and device are connected to different power systems, or the device runs on its own power
- The cable is long, runs outdoors, or connects to equipment in another building or panel
- Used near noise sources such as motors, inverters, welders, pumps
- Concern about lightning surges, or the device is expensive and you don't want to damage it
- Communication drops intermittently, or a ground potential difference is suspected

With a short cable, the same outlet, and the same ground, a non-isolated type may work in the lab. However, in the field where isolating the cause is difficult, there is also the judgment that an isolated type leaves less to undo later. Decide the necessity from the connected device's manual and the installation environment.

## How to read isolation voltage

Documents list values like "○kVrms," but this is often a short-time withstand voltage test value, which means something different from a voltage that is continuously applied day to day. Check the following points separately.

| Check | What to confirm |
| --- | --- |
| Standard and conditions | Are the safety standard name of the isolation element, test voltage, application time, and insulation life conditions stated? |
| Working voltage | The rating of the voltage that can be continuously applied to the isolation barrier |
| Surge tolerance | The value that withstands short overvoltages from lightning or switching |
| Scope of isolation | Is not only the signal lines but the bus-side power supply isolated? |
| Common mode range | Does it stay within the common mode voltage range the RS-485 receiver can handle? |

Rather than comparing only the size of the numbers, read which standard and under which conditions the value applies. For installation-side potential differences and lightning protection, follow the instructions of the equipment maker and electrical work professionals.

## Termination resistor

The RS-485 bus is terminated at both ends, with bias added as needed. Check whether the adapter has a termination switch, and if the device side also has termination, write out the whole bus configuration before setting so you don't double-terminate.

## Supported OS

The driver source and supported OS differ by conversion chip. Rather than the product page, check the chip maker's official compatibility table for support of your PC's OS and version and CPU type (Intel or Apple Silicon), and choose one with installation instructions and signature guidance.

## Price

Isolated types cost more than non-isolated ones. Compare including not just the unit price but the included cable or terminal block, termination resistor, shipping, warranty, and return terms.

## After purchase

1. Install the driver first, then connect to USB-C.
2. Set a low communication speed and wire A/B and ground as the manual says.
3. Loop transmit and receive and check whether it returns on the PC side alone (if possible).
4. Power off, measure the resistance between A/B with a tester, and check for too much or too little termination.
5. If it doesn't connect, isolate by changing speed, parity, data length, and A/B in order.

Keep the box, receipt, and warranty information.

## Summary

- An isolated type separates the grounds of the PC and device, cutting noise and overvoltage paths
- For isolation voltage, check the standard and test conditions separately from the working voltage and surge tolerance in the documentation
- Avoid double termination, check supported OS in the chip maker's official table, and compare prices including accessories and warranty

## References

- Texas Instruments "RS-485/422 Circuit Implementation Guide (SLLA197)": [PDF](https://www.ti.com/lit/an/slla197/slla197.pdf) (checked: 2026-12-13)
- USB Implementers Forum (USB-IF): [Page](https://www.usb.org/) (checked: 2026-12-13)
