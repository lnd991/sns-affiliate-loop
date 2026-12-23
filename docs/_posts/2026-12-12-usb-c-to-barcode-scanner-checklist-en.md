---
layout: post
title: "Before you buy a USB-C barcode scanner"
description: "Before connecting a barcode scanner to a USB-C port, how to check six points: the types of codes to read, wired or wireless, keyboard or serial input, supported OS, power, and price."
category: device
translation_key: usb-c-to-barcode-scanner-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-barcode-scanner-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1318.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB-C%20%E3%83%90%E3%83%BC%E3%82%B3%E3%83%BC%E3%83%89%E3%82%B9%E3%82%AD%E3%83%A3%E3%83%8A%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When you use a barcode scanner on a laptop or tablet's USB-C port, matching connector shapes is not enough to decide. First check whether the scanner side is USB-A or USB-C, whether the receiving USB-C port supports data communication, and which input method will pass the scanned text to the app. USB-C is a common connector you can insert either way, but its data and power capabilities differ by device. For adapter direction and the idea of OTG, see [USB-C to USB-A adapter](/sns-affiliate-loop/en/2026/12/12/usb-c-to-usb-a-adapter-checklist/); for organizing scanned receipts, [receipt management for freelancers](/sns-affiliate-loop/en/2026/12/12/receipt-management-checklist/).

## What to check before you buy

Before buying, write the following six items in a note and compare the product description with your own environment. Do not fill in unclear items by guessing; check the manual or the manufacturer's support desk.

| Item to check | What to confirm |
| --- | --- |
| Codes it can read | Which 1D codes (JAN/EAN, ITF, Code128 and so on) and which 2D codes (QR, Data Matrix and so on) you need. For GS1 labels, whether it supports GS1 DataMatrix or GS1 QR |
| Wired/wireless | USB connection, or Bluetooth or 2.4GHz. If wireless, the charging method, continuous use time, number of simultaneous connections and range |
| Keyboard emulation | Whether the scanned text is sent as keyboard input, or via serial (COM) or a dedicated API. Which of these your app can receive |
| Supported OS | Which of Windows, macOS, Android, iOS, ChromeOS or Linux you will use. Whether a driver is needed, and whether the tablet supports OTG |
| Power | Bus power or external power. If through a hub, the total power of all devices. Whether you use a charging cradle |
| Price | The total of the unit, cables and adapters, stand or cradle, software, warranty and support |

## Decide which codes you will read first

Barcodes include 1D symbols that carry information only horizontally (such as JAN symbols) and 2D symbols that carry it in two directions (such as GS1 QR codes). 2D symbols have error correction, so they stay readable with some dirt or damage. JAN codes represent Japan when the first two digits are "45" or "49". Collect samples of the codes you will actually read and compare them with the scanner's list of supported symbols. If you handle labels with GS1 application identifiers (AI), also check whether the setting keeps or strips the AI from the read data. For QR codes containing Japanese text, test with the real thing to make sure nothing turns into garbled characters.

## Match the input method with how the app receives it

The most common method sends the scanned text as keyboard input. Because it uses the USB HID class, the text goes straight into an Excel cell or a web form field. On the other hand, serial (COM), a dedicated driver, or a POS API requires the app side to support it. First check which input method your software can accept. For keyboard input, decide whether to send Enter or Tab after scanning (suffix) and how the cell should move. For wireless, check whether it connects over Bluetooth HID or SPP, and whether the target OS recognizes it. Some models switch modes with configuration barcodes, so also check whether the manual has the procedure.

## Power and USB-C cautions

USB Power Delivery (USB PD) negotiates the direction and amount of power between devices. If you connect through a hub, check that the scanner and other devices together do not exceed the hub's power capability. USB-C cables come in power-focused and data-capable kinds, so to send data, choose a data-capable cable and adapter. If the scanner is USB-A and the PC is USB-C, you need the USB-C to USB-A direction; if the scanner is USB-C, check whether you can use the cable as is. For wireless models, also check whether a charging cradle or spare battery is included, and whether you can use it while charging.

## What to test when it arrives

- Read 10–20 of the codes you will actually use, and check the digit count, leading zeros and check digit
- In both Excel and a web form, whether Enter position and cell movement work as you want
- Continuous scanning, too-close and too-far distances, and reading speed
- If wireless, how many hours it lasts on a full charge, whether it drops in another room, and whether it reconnects
- Whether it is recognized both through a hub and directly, with no overheating or dropped connection
- Whether the OS keyboard layout matches the actual input

## How to read the price

Compare not just the unit price but the total of the included cable, adapter, stand, cradle, spare battery, monthly software fee and support period. If you are deploying several units, calculate per unit. Prices change by shop and time, so check the latest listing and included accessories just before purchase.

## Summary

- Decide the types of codes you will read (1D, 2D, GS1) first, and compare them with the supported symbol list
- Match keyboard or serial input with how your app receives it, and decide settings such as Enter
- USB-C looks the same but capabilities differ, so check data-capable cables and adapters and the total power
- Compare supported OS, wireless charging and pairing, and price as unit plus accessories plus software, and test with real codes when it arrives

## References

- USB Implementers Forum "USB Type-C® Cable and Connector Specification": [Page](https://www.usb.org/usb-type-cr-cable-and-connector-specification) (checked: 2026-12-13)
- USB Implementers Forum "USB Charger (USB Power Delivery)": [Page](https://www.usb.org/usb-charger-pd) (checked: 2026-12-13)
- USB Implementers Forum "Human Interface Devices (HID)": [Page](https://www.usb.org/hid) (checked: 2026-12-13)
- GS1 Japan "Barcodes": [Page](https://www.gs1jp.org/standard/barcode/) (checked: 2026-12-13)
- GS1 Japan "Code registration and overview": [Page](https://www.gs1jp.org/code/) (checked: 2026-12-13)
