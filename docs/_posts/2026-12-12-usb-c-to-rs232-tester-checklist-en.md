---
layout: post
title: "Before buying a USB-C to RS-232 cable tester or breakout board"
description: "For the far end of a USB-C to RS-232 adapter, this article summarizes what a cable tester or LED breakout board can and cannot check, how to read the LEDs, how to measure continuity, male/female combinations, when to use loopback instead, and how to view the price."
category: device
translation_key: usb-c-to-rs232-tester-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-rs232-tester-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50119-usb-c-to-rs232-tester-checklist.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FRS232C%E5%A4%89%E6%8F%9B%E3%82%B1%E3%83%BC%E3%83%96%E3%83%AB%2F"
affiliate_advertiser: "楽天市場"
---

Cable testers and LED breakout boards are useful for isolating the wiring of RS-232 equipment: router consoles, logging from measuring instruments, PLC maintenance, and more. Both are RS-232-side tools and cannot check USB-C-side recognition or drivers. For pinouts, see the [guide to reading the pinout on USB-C to RS-232 adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-pinout-checklist/); for loopback, see the [loopback test checklist for USB-C to RS-232 adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-loopback-checklist/); for choosing a board, see the [pre-purchase checklist for USB-C to RS-232 breakout boards](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-breakout-checklist/).

## What can be checked

A cable tester checks the wiring at both ends (straight/crossover), breaks, and shorts between adjacent pins. An LED breakout or inline tester lets you visually see, with the device connected, the active state of signal lines, data flow, and handshaking.

| What can be checked | Method |
| --- | --- |
| Pin continuity/wiring | Continuity mode, cable tester |
| Breaks/shorts | All pins and adjacent pins |
| DTE/DCE direction | Which control lines light |
| Data transmit/receive | TD/RD blinking |
| Handshake | RTS/CTS, DTR/DSR, DCD |
| Presence of signals (model-dependent) | Pulse output, loop switch |

On the other hand, it cannot check USB-C-side recognition, driver, communication settings, waveform quality, or ground potential difference. Those are checked with loopback, terminal settings, and an oscilloscope if needed.

## Reading the LEDs

The display differs by product, but TD (transmit), RD (receive), RTS, CTS, DTR, DSR, DCD, RI, and so on are lined up. RS-232 uses negative logic: idle (mark) is negative and active (space) is positive voltage. Control lines basically light when asserted, and TD/RD go dark when idle and blink when sending. If RD doesn't light when you send, suspect the receive-side wiring or the peer's settings; if both blink, it is bidirectional.

- Lighting shows only a positive voltage, and is not proof the wiring is correct
- Even a floating line glows faintly, and at high speed the blinking can't be followed and looks constantly lit
- Leaving it connected adds load and capacitance, which can matter with long cables or high speeds
- Polarity and layout differ by product, so compare the manual with the actual unit

## Measuring pin continuity

Do it with the device powered off and the cable disconnected. In continuity mode (buzzer), check pin 1 at one end against pin 1 at the other, pin 2 against pin 2, and so on for all pins, and match against the expected wiring (1-to-1 for straight, 2 and 3 swapped for crossover). Next check that it doesn't beep between adjacent pins or between GND and signal lines (short). With a cable tester, attach the termination connectors to the opposite side.

A breakout brings the pins out to terminals or headers, making contact easier. Match the tester's own wiring against the diagram too.

## Male/female combinations

The D-sub male is the side with protruding pins, female the side with holes. To insert in between, the genders at both ends must match.

- Adapter male, device female → female/male tester
- Both male → female/female conversion connector
- Both female → male/male conversion connector
- DB25 device → DB9/DB25-compatible product or conversion connector

Inserting a conversion connector can change the orientation (even a straight one can become crossover), so check continuity each time. The point that pin numbers appear reversed front vs back is the same as in the pinout article.

## Difference from loopback

Loopback is a connector shorting pins 2 and 3 etc., to test whether the adapter, driver, port recognition, and terminal settings all work. While it looks at the whole path, a tester looks individually at which line is where and how.

When it doesn't come back, checking TD/RD and GND with a tester makes it easier to tell whether the cause is the wiring or the adapter. The order "loopback → tester → device" is efficient.

## Price

The price varies with the number of LEDs, DB9/DB25 support, termination connectors, switches or pulse output, and whether a case or manual is included. Compare by the total including not just the unit but conversion connectors, jumper wires, shipping, and return terms. A simple continuity tester is inexpensive, while an LED inline tester or a breakout bringing out all pins costs more.

## Pre-purchase checklist

- Is the connector DB9 or DB25, and what male/female combination?
- Do you only need continuity, or do you want to see signals during communication with LEDs?
- Does it include termination connectors, jumper wires, and a manual with a wiring diagram?
- Did you compare by the total including conversion connectors, shipping, and warranty?

## Summary

- A tester checks wiring, breaks, and shorts; an LED board shows signals and handshaking; neither can check the USB-C side or settings
- LEDs basically light when asserted. Data lines are watched by blinking, which can't be followed at high speed, and floating lines can glow too
- Measure continuity with the power off across all pins and adjacent pins, and check that conversion connectors don't change orientation
- Use loopback for the whole and a tester for the individual parts, in that order

## References

- Wikipedia "RS-232": [Page](https://en.wikipedia.org/wiki/RS-232) (checked: 2026-12-13)
- Wikipedia "Serial port": [Page](https://en.wikipedia.org/wiki/Serial_port) (checked: 2026-12-13)
- Wikipedia "Loopback": [Page](https://en.wikipedia.org/wiki/Loopback) (checked: 2026-12-13)
- Wikipedia "D-subminiature": [Page](https://en.wikipedia.org/wiki/D-subminiature) (checked: 2026-12-13)
