---
layout: post
title: "How to read the pinout of a USB-C to RS-232 adapter"
description: "Before buying a USB-C to RS-232 adapter, this article organizes the order for checking six points: the main DB9/DB25 signals, the direction that changes with DTE/DCE, how numbers appear on male/female connectors, reading a wiring diagram, continuity checks with a tester, and price."
category: device
translation_key: usb-c-to-rs232-pinout-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-rs232-pinout-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50080-usb-c-to-rs232-pinout-checklist.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=RS232%20%E3%82%B1%E3%83%BC%E3%83%96%E3%83%AB&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

RS-232 equipment is used in work from home too: router console operation, PLC maintenance, logging from measuring instruments, and more. A USB-C to RS-232 adapter doesn't connect just because the connectors fit; whether the pinout matches the device decides whether communication succeeds. Here, before buying, we summarize the checking order for being able to read pin assignment tables and wiring diagrams yourself. For choosing the whole cable, see the [pre-purchase checklist for USB-C to RS-232 cables](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-cable-checklist/); for the device's role, see the [guide to telling DTE and DCE apart with USB-C to RS-232 adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-dte-dce-checklist/); for crossover wiring, see the [pre-purchase checklist for USB-C to RS-232 null modem adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-null-modem-adapter-checklist/).

## Main DB9 and DB25 signals

First, grasp the mapping between signal names and pin numbers. The table below uses names as seen from DTE (the PC or terminal side).

| Signal | Meaning | DB9 | DB25 |
| --- | --- | --- | --- |
| DCD | Carrier detect | 1 | 8 |
| RxD | Receive data | 2 | 3 |
| TxD | Transmit data | 3 | 2 |
| DTR | Data terminal ready | 4 | 20 |
| GND | Signal ground | 5 | 7 |
| DSR | Data set ready | 6 | 6 |
| RTS | Request to send | 7 | 4 |
| CTS | Clear to send | 8 | 5 |
| RI | Ring indicator | 9 | 22 |

On DB9 and DB25, the numbers of TxD and RxD swap. DB9 has RxD on pin 2 and TxD on pin 3; DB25 has TxD on pin 2 and RxD on pin 3. The ground also differs: pin 5 vs pin 7. If you memorize "cross pins 2 and 3," it means the opposite on DB25, so always check by signal name.

## Direction changes with DTE/DCE

Even with the same pin number, the signal direction reverses between DTE and DCE. TxD is the "outgoing" line on DTE and the "incoming" line on DCE. RxD is the reverse, and control lines such as RTS and CTS swap in the same way.

In other words, when reading a wiring diagram, first decide "from which side is this diagram drawn?" Some diagrams draw the adapter side as DTE, others are referenced to the device side. Without checking the arrow direction and the DTE/DCE label at the edge of the diagram, you can end up miswiring TxD output to TxD output.

## Numbers look different on male/female

On a D-sub connector, the side with protruding pins is male (plug), and the side with holes is female (socket). Pin numbers are assigned based on the front (mating face) of the connector, but when you look at a female from the front, the arrangement appears mirrored relative to the male. Moreover, a diagram viewed from the solder side (back) is mirrored relative to the front view.

When looking at a diagram, use the trapezoid orientation (whether the short side is up or down) and the pin 1 mark to align which side you are viewing from. If you apply a table based on the male pin 1 position directly to a female connector, you will mix up pins 1 and 5. Decide the wiring after checking against an enlarged diagram with pin numbers or the markings on the actual product.

## Checking the wiring diagram

Read the product's wiring diagram in the following order.

- Viewpoint of the diagram: front or solder side, male or female side
- Type of wiring: all-pin pass-through (straight), or crossover (null modem) that swaps TxD/RxD
- Data lines: where TxD and RxD connect
- Control lines: whether RTS/CTS, DTR/DSR, and DCD are crossed or looped back
- Ground: whether GND is common, where the shield (drain) is handled
- Pins at the end such as pin 9: whether RI is passed through, or used for power or a proprietary signal

Some devices work with only 3 wires (TxD, RxD, GND), but for devices using hardware flow control the control-line wiring matters. Go through the diagram to see whether lines are omitted or a note says "control lines not connected."

## Checking with a tester

Once it arrives, check the adapter alone and the cable before connecting a device. Use the tester's continuity mode (buzzer), and always measure with the power off.

1. Touch the tester to a pin at one end and check continuity to the expected pin at the other end, one by one
2. Check that there is no continuity (short) between adjacent pins or between GND and signal lines
3. For a crossover type, check from both directions that TxD and RxD cross
4. Once connected to the PC, short pins 2 and 3 and see in terminal software whether characters come back (loopback)

Since the pins are small, making the test lead tips finer or using a breakout board makes contact easier. If you measure voltage, knowing that the RS-232 idle state is negative voltage helps you locate the lines. However, the receive line may float, so don't conclude it is the transmit line from voltage alone.

## Price

The price varies with the conversion chip, isolation, connector shape, and cable length. Compare by the total including not just the unit but conversion connectors, shipping, return terms, and warranty. Choosing on cheapness alone can mean the wiring diagram doesn't match the product or the driver source is unknown, so decide first whether the needed functions are covered.

## Pre-purchase checklist

- Did you check the device's signal names and pin numbers (DB9/DB25, DTE/DCE) in the manual?
- Do you understand male/female and from which side the wiring diagram is drawn?
- Did you decide straight or crossover, and whether control lines are needed?
- Did you check how ground and shield are handled?
- Do you have the tools and procedure to test continuity, shorts, and loopback after arrival?
- Did you compare by the total including conversion connectors, shipping, and warranty?

## Summary

- Learn pin numbers together with signal names, and note that pins 2, 3, and ground swap between DB9 and DB25
- Signal direction reverses between DTE and DCE, so confirm the reference side of the wiring diagram first
- Keep in mind that numbers appear mirrored between male/female and front/solder side
- Back up the wiring diagram and the actual product with continuity, shorts, and loopback before connecting the device

## References

- Wikipedia "RS-232": [Page](https://en.wikipedia.org/wiki/RS-232) (checked: 2026-12-13)
- Wikipedia "D-subminiature": [Page](https://en.wikipedia.org/wiki/D-subminiature) (checked: 2026-12-13)
- Wikipedia "Null modem": [Page](https://en.wikipedia.org/wiki/Null_modem) (checked: 2026-12-13)
- Wikipedia "Serial port": [Page](https://en.wikipedia.org/wiki/Serial_port) (checked: 2026-12-13)
