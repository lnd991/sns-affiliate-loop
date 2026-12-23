---
layout: post
title: "Before buying a USB-C to RS-232 gender changer"
description: "Before buying a gender changer to insert when the DB9 genders of a USB-C to RS-232 adapter and device don't match, this article organizes six points to check: telling male and female apart, straight vs crossover conversion, handling of pin 9, screw mounting, the fact that the conversion chip doesn't change, and price."
category: device
translation_key: usb-c-to-rs232-gender-changer-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-rs232-gender-changer-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50070-usb-c-to-rs232-gender-changer-checklist.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB-C%20RS232%20%E3%82%B8%E3%82%A7%E3%83%B3%E3%83%80%E3%83%BC%E3%83%81%E3%82%A7%E3%83%B3%E3%82%B8%E3%83%A3%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

RS-232 equipment is used in work from home too: router console operation, logging from measuring instruments, UPS status monitoring, and more. If the DB9 on the USB-C to RS-232 adapter and the DB9 on the device you connect are the same gender, the cable won't plug in. The part you insert is a gender changer, but its wiring differs from the similar-looking "null modem (crossover)." For cable-side gender, see the [pre-purchase checklist for USB-C to RS-232 (DB9 male) cables](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-male-checklist/) and the [pre-purchase checklist for USB-C to RS-232 (DB9 female) cables](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-female-checklist/); for crossover wiring, see the [pre-purchase checklist for USB-C to RS-232 null modem adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-null-modem-adapter-checklist/); for the device's role, see the [guide to telling DTE and DCE apart](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-dte-dce-checklist/).

## What to check before buying

| Check | What to confirm |
| --- | --- |
| Male/female | Are the DB9s on the device and adapter pin side or hole side, do both ends mate after conversion? |
| Straight/crossover | Is it all-pin pass-through, or a null modem spec that swaps TX and RX? |
| Pin 9 | Is it passed as RI, or used for power or a proprietary signal? |
| Screw mounting | Are there 4-40 screws or nuts on both sides, is the length sufficient? |
| Chip | Do you understand that the USB-serial conversion chip does not change? |
| Price | Unit, shipping, return terms, comparison with replacing the cable |

## Male/female differences

The D-sub male is the side with protruding pins (plug), and female the side with holes (sockets). A gender changer is a part that converts between the same genders, so it becomes male-male or female-female. For example, if both the adapter and device are female, insert a male-male changer.

By the standard, male is said to have the DTE function and female the DCE function, but device implementations vary. Changing the gender does not change the DTE/DCE role. It only makes the physical connection possible; the direction of transmit and receive stays as wired.

## Straight and crossover conversion

Many gender changers are straight wiring that passes pins 1 through 9 to the same numbers. A null modem, on the other hand, is wiring that swaps TX and RX etc., and though it looks similar to a gender changer on the outside, the inside differs. Don't judge by the product name or photo; confirm with a wiring diagram or continuity check.

Inserting a straight changer where crossover is needed, such as between two DTEs, won't make communication work. If you need crossover, choose a null modem adapter and don't stack it with a straight changer.

## Handling of pin 9

Pin 9 of DB9 is RI (ring indicator) by standard. The other main signals are pin 1 DCD, pin 2 RxD, pin 3 TxD, pin 4 DTR, pin 5 GND, pin 6 DSR, pin 7 RTS, and pin 8 CTS.

RI is the line that conveys modem incoming calls etc., and many devices don't use it. However, there are cases where a device maker assigns pin 9 to power or a control signal, and some devices like UPSes use non-standard signals. Since behavior changes depending on whether the changer passes pin 9, match the pin table in the device manual with the product's wiring diagram. If pin 9 is unused, choose a type that doesn't pass it, or check the wiring before use.

## Screw mounting

The panel side of a D-sub generally has 4-40 UNC jack screws or hex standoffs. In stationary environments where things come loose easily, check on the actual product whether the changer has screws or nuts on both sides and can be tightened to the other side.

Some changers have screws on only one side, or the length may be insufficient. In that case, supplement with a 4-40 screw kit. If the device's mounting holes are clip-type, you may not be able to screw it down, so check the connector shape too.

## The chip doesn't change

A gender changer is a passive part that only connects wiring. The USB-serial conversion chip, RS-232 line driver, driver, and COM port name stay on the USB-C to RS-232 adapter side. Adding a changer doesn't turn a TTL output into RS-232 voltage, nor make it isolated.

Don't try to solve communication failures with a changer; first isolate the chip and driver, the communication settings, and the TX/RX direction. The procedure for port recognition and loopback is the same as in the existing cable articles.

## Price

Compare by the total including not just the unit price but shipping, return terms, and warranty. Sometimes replacing the cable or adapter with the required wiring is cheaper than buying a straight changer plus a null modem. Stacking several conversion connectors makes them easier to come loose, so include the option of reducing the number of stages in the cost consideration.

## Summary

- A gender changer converts between the same genders and does not change the DTE/DCE role
- Check straight or crossover with a wiring diagram or continuity; if you need crossover, choose a null modem
- Pin 9 is RI by standard. Check the manual for proprietary uses, and decide whether to pass the wiring
- For screw mounting, check the presence and length of 4-40 on the actual product
- The chip and driver don't change, so isolate the cause of communication problems separately

## References

- Wikipedia "RS-232": [Page](https://en.wikipedia.org/wiki/RS-232) (checked: 2026-12-13)
- Wikipedia "Gender changer": [Page](https://en.wikipedia.org/wiki/Gender_changer) (checked: 2026-12-13)
- Wikipedia "Null modem": [Page](https://en.wikipedia.org/wiki/Null_modem) (checked: 2026-12-13)
- Wikipedia "D-subminiature": [Page](https://en.wikipedia.org/wiki/D-subminiature) (checked: 2026-12-13)
- Wikipedia "Serial port": [Page](https://en.wikipedia.org/wiki/Serial_port) (checked: 2026-12-13)
