---
layout: post
title: "How to choose a USB-C to PC card adapter"
description: "Before choosing a USB-C to PC card (PCMCIA/CardBus) adapter, check six points against your card and PC information: whether the card is 16-bit or CardBus, bridge chip support, drivers and OS, power, hot plugging, and price."
category: device
translation_key: usb-c-to-pcmcia-adapter-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-pcmcia-adapter-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1373.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB-C%20PCMCIA%20%E3%82%A2%E3%83%80%E3%83%97%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

You want to read, on your current USB-C-only PC, a LAN card, modem, SCSI card or CompactFlash adapter that used to sit in an old laptop's slot. The USB-C to PC card adapter is a candidate for that. But products like this are not a simple "plug it in and it works" conversion; they depend on the internal bridge chip and drivers. Before buying, writing out your card and PC information and comparing it reduces mismatches like "doesn't work after it arrives". If your goal is reading memory cards, see [USB-C card reader](/sns-affiliate-loop/en/2026/12/12/usb-c-card-reader-checklist/); for serial devices, [USB-C serial adapter](/sns-affiliate-loop/en/2026/12/12/usb-c-to-serial-adapter-checklist/); for adding ports, [USB hub selection](/sns-affiliate-loop/en/2026/12/12/usb-hub-selection-checklist/).

First, check what your card is. Though all called PC cards, they broadly split into 16-bit PC cards (PCMCIA 2.x) and 32-bit CardBus. They look alike but use different buses, and a CardBus card cannot be used in a 16-bit-only slot. As a guide: USB 2.0 cards and IEEE 1394 cards from the 2000s are often CardBus, while CompactFlash adapters and old modems are often 16-bit. Note what the card label or manual says: "CardBus", "32-bit" or "PC Card". ExpressCard is yet another standard, not compatible with PC cards.

## What to check before you buy

| Item to check | What to confirm |
| --- | --- |
| Supported cards | Whether it supports 16-bit PC cards or CardBus. Whether it is for memory cards only or also I/O cards (LAN, modem and so on) |
| Bridge chip | The product model number, and whether the maker has a list of tested cards or cautions |
| Drivers and OS | Whether drivers for both the bridge and the card exist for your OS version and 32/64-bit |
| Power | Whether powering from USB-C is enough, or an external power supply or powered hub is needed |
| Hot plug | Whether it supports insertion and removal while connected, or needs a restart |
| Price | Whether a cable or power adapter is included, and the total including shipping and return terms |

For "supported cards", a common mix-up is direction. There are reverse-direction products that "go into a PC card slot and add USB-C ports", and products that are read-only for memory cards. Do not judge by the product name; check in the description what goes into what. The "bridge chip" is the part inside the adapter that converts between USB and PC card signals. If you know the model number, read the maker's compatibility table and cautions, and see whether the same kind of card as yours is listed as tested.

For "drivers and OS", check in two stages. You may need both the adapter's bridge driver and the driver for the card you insert. 64-bit Windows requires signed drivers, and drivers for old cards may no longer be provided. macOS support differs by model and OS version, so prioritize the adapter and card makers' guidance for whether it is usable. Linux keeps support for relatively old hardware, but it differs by card, so check the kernel version and card combination.

For "power", keep in mind that PC cards have an upper limit on the power they draw from the slot, and the supply capability of USB-C ports differs by device. For high-consumption cards like wireless LAN cards, the adapter's power alone may be insufficient, so check whether there is external power or whether a powered hub can be used together. For "hot plug", if supported you can insert and remove during work, but some drivers or cards require a restart. Also check whether a safe removal procedure is documented. For "price", judge including accessories, shipping and return/warranty terms, not just the unit price. Since this is a product where you might run into a card that does not work, the return terms matter especially.

## After you buy

When it arrives, first connect only the adapter to the PC without a card, and see whether it is recognized as a device. Next, with a spare card that has no important data, try reading only, and check writing last. If it is not recognized, check whether the USB-C port supports data communication, whether it is charge-only, and whether you are going through a hub, and try another port. If the Device Manager or system log shows errors, isolate whether the cause is the adapter, the card or the driver. If the adapter gets too hot during use, stop and contact the manufacturer.

## Summary

- First check whether the card is a 16-bit PC card or CardBus, which standard it is, and do not confuse it with ExpressCard
- Check six items against the maker's guidance: supported cards, bridge chip, drivers and OS, power, hot plugging, and price
- After purchase, start with recognition of the adapter alone, try a spare card for reading then writing, and check the return terms

## References

- Wikipedia "PC Card": [Page](https://en.wikipedia.org/wiki/PC_Card) (checked: 2026-12-13)
- Wikipedia "ExpressCard": [Page](https://en.wikipedia.org/wiki/ExpressCard) (checked: 2026-12-13)
- Microsoft Learn "Driver signing": [Page](https://learn.microsoft.com/en-us/windows-hardware/drivers/install/driver-signing) (checked: 2026-12-13)
