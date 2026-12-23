---
layout: post
title: "Before buying a USB-C to RS-232 adapter with LEDs — what to check"
description: "What the TX, RX and PWR LEDs on a USB-C to RS-232 adapter show, what blinking can and cannot tell you, organized together with RS-232 negative logic, supported OS, and price."
category: device
translation_key: usb-c-to-rs232-adapter-led-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-rs232-adapter-led-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50169-usb-c-to-rs232-adapter-led-checklist.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=RS232C%E5%A4%89%E6%8F%9B%E3%82%B1%E3%83%BC%E3%83%96%E3%83%AB&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

The LEDs on a USB-C to RS-232 adapter help you isolate problems when working on a router console or logging from measuring instruments, but they are not proof that communication is working. For cable-type products, see the pre-purchase checklist for [USB-C to RS-232 cables](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-cable-checklist/); for loopback, see the loopback test checklist for [USB-C to RS-232 adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-loopback-checklist/).

## LED types

Common indicators are PWR (power), TX (transmit), and RX (receive), and some models add control lines such as RTS, CTS, DTR, DSR, and DCD. Which side TX and RX are named from differs by product, so check the wording in the manual. In a direct connection, the adapter's TX goes into the device's RX.

## What PWR tells you

A lit PWR is an indication that power is reaching the adapter. If it does not light, suspect the cable, the USB port, or the hub's power supply. It does not, however, show whether the driver loaded, the COM port opened, or the communication settings match. Whether the OS recognizes it as a communication resource is checked in Device Manager or the port list of your terminal software.

## What TX/RX blinking tells you

When you send data TX blinks, and when you receive data RX blinks. In loopback (TX shorted to RX), send characters and, if both TX and RX react, that is an indication that the adapter, driver, port, and terminal settings are all working. If only one reacts, suspect the wiring direction or the settings on the other side. SparkFun's guide also describes the TX/RX LEDs as a way to see the flow of serial communication at a glance.

## What blinking does not tell you

- Whether the baud rate, data length, parity, and flow control match the other side
- Whether the data that arrived is correct (garbled, missing, errors)
- Whether the signal voltage is within the standard's range, or whether there is a potential difference between grounds
- Whether the wiring is correct (it blinks even when TX/RX are swapped)

The LED only shows that something is flowing, not that it is arriving correctly. At high speeds it can look constantly lit, and short bursts may not be visible. Isolation is done by combining loopback, a tester, and terminal logs.

## Relationship to negative logic

RS-232 uses negative logic: on the data lines, the idle state (mark = logical 1) is negative voltage and the active state (space = logical 0) is positive voltage. Control lines are the opposite: asserted is positive and de-asserted is negative (Wikipedia "RS-232"). A lit LED does not necessarily mean the signal line is positive, and the LED cannot substitute for measuring voltage or polarity. Confirm with a tester or oscilloscope.

## Supported OS

Apart from the LEDs, whether you can use it depends on the USB-to-serial conversion chip and driver. Representative chips include FTDI, CP210x, CH340, and PL2303, and supported OSes differ by chip. Beyond the "Windows supported" note on the product page, check the OS name, version, and CPU type (Intel or Apple Silicon) on the chip maker's official compatibility table using the chip part number.

## Price

The price varies with the number of LEDs, whether it is isolated, whether it uses a genuine chip, and whether it includes a case or cable. Compare by the total you pay, including shipping, warranty, and return terms.

## Pre-purchase checklist

| Check | What to confirm |
| --- | --- |
| LED types | Are there control-line indicators besides PWR, TX, and RX? |
| Naming reference | Which side are TX/RX named from? |
| Purpose | Is visual inspection enough, or do you also need a tester or loopback? |
| Supported OS | Chip part number, OS and version, CPU, driver permissions |
| Price | Total including accessories, shipping, warranty, and return terms |

## Summary

- PWR indicates power; it does not show driver or COM port status
- TX/RX blinking indicates data flow; at high speed it looks constantly lit, and it does not show whether the contents are correct
- RS-232 uses negative logic; don't use LED lighting to judge signal-line voltage or polarity
- Check supported OS from the chip part number on the official table, and compare prices including accessories and shipping

## References

- Wikipedia "RS-232": [Page](https://en.wikipedia.org/wiki/RS-232) (checked: 2026-12-14)
- SparkFun "Serial Basic Hookup Guide": [Page](https://learn.sparkfun.com/tutorials/serial-basic-hookup-guide/all) (checked: 2026-12-14)
- Microsoft Learn "Communications Resources": [Page](https://learn.microsoft.com/en-us/windows/win32/devio/communications-resources) (checked: 2026-12-14)
