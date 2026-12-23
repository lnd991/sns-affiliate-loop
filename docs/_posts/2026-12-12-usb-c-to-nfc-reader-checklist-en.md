---
layout: post
title: "How to choose a USB-C NFC reader (supported standards, read/write, OS and drivers, uses, security, price)"
description: "Before buying an NFC reader that connects over USB-C, how to check six points: supported standards and cards, read-only or read/write, OS and drivers, what you use it for, how you handle PINs and tags, and the total price."
category: device
translation_key: usb-c-to-nfc-reader-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-nfc-reader-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1340.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB-C%20NFC%20%E3%83%AA%E3%83%BC%E3%83%80%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

NFC is 13.56MHz contactless communication that reads and writes cards and tags held within a few centimeters. There are several supported standards, such as ISO/IEC 14443 Type A/B, ISO/IEC 15693, ISO/IEC 18092 and JIS X 6319-4 (FeliCa), and the range differs by device. Before buying a USB-C NFC reader, checking six points — supported standards, read/write capability, OS and drivers, use, security and price — helps avoid mismatches after it arrives.

Write out the cards and services you use. If you handle the electronic certificate on a My Number Card, you need a reader that supports the public personal authentication service (JPKI). For general IC card readers, see [USB-C IC card reader](/sns-affiliate-loop/en/2026/12/12/usb-c-to-smart-card-reader-checklist/); reading SD cards is a different use from [USB-C card reader](/sns-affiliate-loop/en/2026/12/12/usb-c-card-reader-checklist/). For managing PINs, see also [password manager](/sns-affiliate-loop/en/2026/12/12/password-manager-checklist/).

## What to check before you buy

| Item to check | What to confirm |
| --- | --- |
| Supported standards | Whether it supports the standard of your card (ISO/IEC 14443 A/B, 15693, FeliCa and so on) |
| Read/write capability | Whether it is read-only, or a reader/writer that can also write. What can be written, and whether it can be locked |
| Supported OS and drivers | Which of Windows, macOS or Linux. Where the driver comes from and its supported OS versions |
| Use | Whether your use — e-Tax, checking transit IC history, NFC tags, access control and so on — is within the supported range |
| Security | Whether you can enter the PIN in official software, and whether you can check a tag's contents before writing |
| Price | The total of the unit, cable and conversion adapter, shipping, warranty and support period |

For "supported standards", compare the product's supported card list with the standard of your card. NFC Forum specifications cover several standards, but actual devices may support only some. For My Number Cards, check the model number in JPKI's "list of IC card readers/writers compatible with My Number Card", and note that cards with Braille may not be readable by contact-type readers.

"Read/write capability" is about whether it is read-only or can also write. Transit IC history and balance can be read, but writing such as topping up requires a dedicated service. If you write to NFC tags, check capacity and whether the tag can be locked after writing.

For "supported OS and drivers", check whether your PC's OS and version are in the compatibility table. Windows and macOS handle readers via PC/SC, with macOS using its own implementation and Linux using pcsc-lite and the like. The manufacturer's NFC port software may be required, and on some products it is no longer needed from macOS 13. Check support for M1 Macs and any end-of-support notices for drivers.

For "use", choose from e-Tax and the My Number Portal, checking transit IC history, NFC tags, timekeeping and access control, electronic vehicle inspection certificates and so on. Sometimes your smartphone's NFC is enough.

For "security", follow the basics: enter the PIN in official software, use the official driver, and remove the card when done. NFC tags can hold URLs or Wi-Fi settings, so do not casually read tags you find, do not write confidential information, and lock tags after writing.

For "price", do not compare just the unit price. If the included cable is USB-A to micro-USB, you need a conversion adapter or another cable for a USB-C PC. Judge by the total including shipping, warranty, support period and whether paid apps are needed.

## After you buy

When it arrives, try it with a spare card or tag before real data. Connect it directly to the PC port without a hub, and check whether it reads. Next, write a test string to a tag and read it back with another app. For My Number Cards, in a situation where failure is harmless (such as logging in to the My Number Portal), check the orientation and PIN entry. If it does not read, isolate in order: connector, cable, card. If that fails, contact support.

## Summary

- Compare supported standards with the product specs, and if you use JPKI check the model number in its compatibility list
- Check whether it is read-only or can write, and whether writing and locking are possible
- Check the supported OS/driver versions and end-of-support notices, and compare price including a conversion adapter
- Check the contents before writing NFC tags, do not write confidential information, and lock them after writing

## References

- NFC Forum "What is NFC": [Page](https://nfc-forum.org/what-is-nfc/) (checked: 2026-12-13)
- NFC Forum "NFC Technology": [Page](https://nfc-forum.org/learn/nfc-technology/) (checked: 2026-12-13)
- PC/SC Workgroup: [Page](https://pcscworkgroup.com/) (checked: 2026-12-13)
- PCSC lite project: [Page](https://pcsclite.apdu.fr/) (checked: 2026-12-13)
- Japan Agency for Local Authority Information Systems "Choosing devices for applications": [Page](https://www.jpki.go.jp/prepare/reader_writer.html) (checked: 2026-12-13)
- Sony "FeliCa": [Page](https://www.sony.co.jp/Products/felica/) (checked: 2026-12-13)
- Sony "PaSoRi RC-S300": [Page](https://www.sony.co.jp/Products/felica/consumer/products/RC-S300.html) (checked: 2026-12-13)
