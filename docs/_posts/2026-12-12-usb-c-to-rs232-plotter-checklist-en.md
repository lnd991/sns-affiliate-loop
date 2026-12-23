---
layout: post
title: "Before connecting a plotter to USB-C via RS-232"
description: "Before connecting an RS-232 plotter to a USB-C port, this article organizes six points to match against the plotter manual and product specs: the plotter's serial specs, baud rate and parity, flow control, cable gender and crossover needs, driver, and price."
category: device
translation_key: usb-c-to-rs232-plotter-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-rs232-plotter-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50008.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB-C%20RS232%20%E3%83%97%E3%83%AD%E3%83%83%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Old plotters are still used today for outputting drawings and illustrations. To connect one over RS-232 from a laptop with only USB-C ports, match the plotter's communication settings against the specs of the conversion adapter or cable. A single mismatched item causes garbled text or stopping partway, so check the manual before buying. For the basics of cables, see the [guide to choosing a USB-C to RS-232 cable](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-cable-checklist/); for the adapter alone, see the [guide to choosing a USB-C serial conversion adapter](/sns-affiliate-loop/en/2026/12/12/usb-c-to-serial-adapter-checklist/); for choosing a printer overall, see the [guide to choosing a printer for working from home](/sns-affiliate-loop/en/2026/12/12/printer-selection-checklist/).

## What to check before buying

Once you have narrowed down the candidates, note the following six items and check them side by side with the plotter manual and the product spec sheet. For items you can't fill in, don't guess; ask the plotter maker or dealer.

| Check | What to confirm |
| --- | --- |
| Plotter serial specs | RS-232C connector shape (DB25 or DB9), male/female, pinout, DTE or DCE |
| Baud rate | Baud rate, data bits, parity, stop bits, DIP switch or menu setting |
| Flow control | Which is needed: XON/XOFF, RTS/CTS, DTR/DSR; does the cable have those control lines? |
| Cable gender | Are both ends male or female, straight or crossover, length, shield, pin count |
| Driver | Conversion chip part number, OS support, plotter command language, sending software |
| Price | Total payment including cable, conversion connector, shipping, returns, and warranty |

Check the serial specs from the connector shape and pinout. There are DB25/DB9 and male/female variants; look at TX, RX, GND, and the positions of RTS, CTS, DTR, and DSR in the manual's pin table. Whether you need crossover (null modem) wiring that swaps TX and RX depends on whether the plotter is DTE or DCE, so also read the [guide to choosing a USB-C to RS-232 null modem cable](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-null-modem-checklist/).

Check baud rate, data bits, parity, and stop bits as a set of four. Even if the manual says "9600 8N1," some units have been changed by DIP switch or menu. For a used unit, compare the default with the current settings, and set the terminal software on the PC to the same values. Mismatched parity or data bits cause garbled text, so suspect them first.

Flow control determines whether output stops partway. With XON/XOFF (software), three lines TX, RX, and GND are enough, but if you use RTS/CTS or DTR/DSR (hardware), the cable needs those control lines. Match the method specified in the manual with the wiring diagram.

Cable gender is determined by whether both ends are male (pins) or female (holes). If the plotter side is female, the cable is male; if the adapter side is male, the cable is female. Male-male can only be used when both devices are female. Null modem cables are often female-female, requiring a conversion connector or gender changer, so check the final combined form.

Think of drivers separately for the plotter and for the USB conversion chip. The adapter carries a chip such as FTDI, Silicon Labs, Prolific, or WCH, with different OS support and sources. On the plotter side, some models need a printer driver, while others can draw just by sending HP-GL etc. to a COM port. Also check that your sending software can output to a COM port and supports HP-GL/2 etc.

Compare prices by the total of the cable itself, conversion connector, gender changer, shipping, returns, and warranty. Inexpensive cables can fail due to chip compatibility or driver updates, so whether it can be returned is also a factor.

## After purchase

When it arrives, plug only the adapter in without connecting the plotter, and check that it is recognized as a COM port. Short TX and RX at the cable end and see whether sent characters come back unchanged; that isolates the cable alone. Wire the plotter with the power off, align the settings, and check the response with a simple command such as `IN;`. For garbled text check the baud rate and parity; for stopping partway check flow control; for no response check the TX/RX swap and common ground.

## Summary

- Before buying, match six points against the manual: serial specs, baud rate, flow control, cable gender, driver, and price
- For the cable, check the gender at both ends and the presence of hardware control lines in the wiring diagram
- After purchase, isolate in the order of COM port recognition, loopback, then communication settings

## References

- Wikipedia "RS-232": [Page](https://en.wikipedia.org/wiki/RS-232) (checked: 2026-12-13)
- Wikipedia "Null modem": [Page](https://en.wikipedia.org/wiki/Null_modem) (checked: 2026-12-13)
- Wikipedia "HP-GL": [Page](https://en.wikipedia.org/wiki/HP-GL) (checked: 2026-12-13)
- FTDI "VCP Drivers": [Page](https://ftdichip.com/drivers/vcp-drivers/) (checked: 2026-12-13)
- Silicon Labs "CP210x USB to UART Bridge VCP Drivers": [Page](https://www.silabs.com/software-and-tools/usb-to-uart-bridge-vcp-drivers) (checked: 2026-12-13)
