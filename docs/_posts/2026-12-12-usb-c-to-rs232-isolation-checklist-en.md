---
layout: post
title: "Before buying a USB-C to RS-232 isolated adapter"
description: "Before buying an isolated adapter to connect RS-232 devices to USB-C, this article organizes what isolation means, ground loops, when isolation is needed, how insulation withstand voltage is stated, differences from non-isolated models, supported OS, and price, matched against device and adapter documentation."
category: device
translation_key: usb-c-to-rs232-isolation-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-rs232-isolation-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50099-usb-c-to-rs232-isolation-checklist.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB%20%E3%82%A2%E3%82%A4%E3%82%BD%E3%83%AC%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

RS-232 equipment is used in work from home too: router console operation, PLC maintenance, logging from measuring instruments, and more. RS-232 is a signal referenced to GND (signal ground), so when the grounds of the PC and device differ, communication becomes unstable. Isolated adapters are chosen to cut this path. For the overall picture, see the [guide to choosing a USB-C serial conversion adapter](/sns-affiliate-loop/en/2026/12/12/usb-c-to-serial-adapter-checklist/); for the cable type, see the [guide to choosing a USB-C to RS-232 cable](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-cable-checklist/); for reading the wiring, see the [guide to reading the pinout on USB-C to RS-232 adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-pinout-checklist/).

## What isolated means

Isolation means conveying the signal while cutting electrical continuity between the PC side and the RS-232 side. Internally, the signal is conveyed through isolation elements such as transformers, capacitive coupling, or photocouplers, and the isolated side generally has its own dedicated power supply. TI also explains galvanic isolation as a way to electrically separate two domains, suppress the effect of potential differences between grounds, and improve noise immunity.

## What a ground loop is

When two devices are connected to different power systems, a potential difference arises between their grounds. Since RS-232 is referenced to the GND line, this difference drives a current through the GND line or shield (a ground loop), causing noise, garbled text, and communication dropouts. When the difference is large or a surge is added, it can damage equipment. An isolated type cuts this loop with a barrier.

## When an isolated type is needed

- The PC and device are on different power systems, or the device runs on its own power
- The cable is long, runs outdoors, or connects to equipment in another building or control panel
- It is used near noise sources such as motors and inverters
- There is concern about lightning surges, or you want to protect expensive equipment
- Communication drops intermittently and a ground potential difference is suspected

With a short cable and the same power supply, a non-isolated type works, but in the field where isolation is hard to pin down, there is also the judgment that an isolated type leaves less to undo later.

## How to read insulation withstand voltage

A "○kVrms" figure in the documentation is often the value from a withstand-voltage test of, say, one minute, and it means something different from a voltage that is continuously applied in daily use.

| Check | What to confirm |
| --- | --- |
| Standard and conditions | Safety standard name, test voltage, application time, conditions for insulation life |
| Working voltage | Rating of the voltage that can be continuously applied to the insulation barrier |
| Surge tolerance | Value that withstands short overvoltages from lightning or switching |
| Scope of isolation | Whether not only signal lines but the power supply on the isolated side is isolated |

Read not just the size of the number but which standard, under which conditions. For installation-side potential differences and lightning protection, follow the instructions of the equipment maker and electrical work professionals.

## Differences from non-isolated types

A non-isolated type shares GND between the PC and device, is often inexpensive and compact, and may be sufficient with a short cable and the same power supply. An isolated type tends to be larger and more expensive because of the isolation elements and isolated power supply, so prioritize it when noise sources, long cables, and separate power supplies coincide.

## Supported OS

USB serial appears to the OS as a communication resource such as a COM port. Since the driver source and supported OS differ by conversion chip, check not the product page but the chip maker's official compatibility table for the OS and version, CPU type (Intel or Apple Silicon), and signature guidance. On managed PCs, check the installation rights first too.

## Price

Isolated types cost more than non-isolated ones. Compare by the total payment including not just the unit price but included cables and terminal blocks, shipping, warranty, and return terms.

## After purchase

1. Install the driver first, then connect to USB-C.
2. Without connecting a device, check that the adapter alone is recognized.
3. If possible, short TX and RX and check whether sent characters come back unchanged (loopback).
4. Power off the device, wire it, and match speed, data length, and parity to the device.
5. For garbled text check speed and parity; for no response check the pinout and GND in order.

Even with an isolated type, the isolated side needs wiring that matches the device's signal ground reference. Connect GND as the manual says, and keep the box, receipt, and warranty information.

## Summary

- An isolated type separates the grounds of the PC and device, cutting ground loops and overvoltage paths
- Consider an isolated type when there are different power systems, long cables, noise sources, or lightning concerns
- Check insulation withstand voltage by separating test values from working voltage, and check supported OS on the chip maker's official table

## References

- TI "Isolation technologies": [Page](https://www.ti.com/en-us/technologies/isolation) (checked: 2026-12-13)
- TI "RS-232 Glossary and Selection Guide (SLLA607)": [Page](https://www.ti.com/document-viewer/lit/html/slla607) (checked: 2026-12-13)
- TI "RS-232 transceivers": [Page](https://www.ti.com/interface/rs-232/overview.html) (checked: 2026-12-13)
- Microsoft Learn "Communications Resources": [Page](https://learn.microsoft.com/en-us/windows/win32/devio/communications-resources) (checked: 2026-12-13)
- USB Implementers Forum (USB-IF): [Page](https://www.usb.org/) (checked: 2026-12-13)
