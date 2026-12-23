---
layout: post
title: "Loopback test checklist for USB-C to RS-232 adapters"
description: "Before connecting a USB-C to RS-232 adapter to a device, check whether sent characters come back by shorting pins 2 and 3 and setting up the terminal, and organize how to handle flow control, isolate failures, and restore the settings."
category: device
translation_key: usb-c-to-rs232-loopback-checklist
lang: en
permalink: /en/2026/12/12/usb-c-to-rs232-loopback-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50057-usb-c-to-rs232-loopback-checklist.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=RS232%20%E3%83%AB%E3%83%BC%E3%83%97%E3%83%90%E3%83%83%E3%82%AF%20%E3%82%B3%E3%83%8D%E3%82%AF%E3%82%BF&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When you buy a USB-C to RS-232 adapter, the loopback test checks whether it works with just the PC, before connecting it to a router or measuring instrument. Before suspecting the wiring or the device, it lets you isolate where the problem is: the adapter, the driver, or the terminal settings. For cables in general, see the [pre-purchase checklist for USB-C to RS-232 cables](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-cable-checklist/); for telling DTE/DCE apart, see the [guide to telling DTE and DCE apart with USB-C to RS-232 adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-rs232-dte-dce-checklist/); for the basics of serial connections, see the [pre-purchase checklist for USB-C serial conversion adapters](/sns-affiliate-loop/en/2026/12/12/usb-c-to-serial-adapter-checklist/).

## What a loopback test is

A loopback test sends the signal from the transmit line straight back to the receive line, and checks whether the PC can read "the characters it sent" as "the characters it received." If you connect transmit (TxD) and receive (RxD) on the RS-232 side of the adapter, characters typed in the terminal come back on screen. If they come back, that is evidence that the conversion chip, driver, COM port recognition, and terminal settings are all working.

## Shorting pins 2 and 3

TxD and RxD on RS-232 are pins 2 and 3. However, the mapping between signal names and pin numbers changes with the connector, so don't memorize it by number alone; check it.

| Signal | DB9 | DB25 |
| --- | --- | --- |
| TxD (transmit) | 3 | 2 |
| RxD (receive) | 2 | 3 |
| GND (common) | 5 | 7 |

Short pins 2 and 3 on DB9, or pins 2 and 3 on DB25. Touch only these two with a jumper wire, a conductor, or a bent clip. Don't let GND (pin 5 on DB9, pin 7 on DB25) or other control lines touch at the same time. The short is between signal lines, so do it with no device connected.

## Terminal settings

Once shorted, open the adapter's COM port in terminal software. Align the settings as follows.

- Baud rate: any value such as 9600 is fine, but use the same value for send and receive
- Data bits: 8
- Parity: None
- Stop bits: 1 (together, 8N1)
- Flow control: None (both hardware and software disabled)
- Local echo: Off

With local echo on, typed characters appear on screen even without loopback, and you mistake it for success. Always turn it off. On macOS or Linux it may appear as `/dev/cu.*` or `/dev/ttyUSB*`, and the port name differs by OS and driver.

## Handling flow control

With only pins 2 and 3 shorted, control lines such as RTS/CTS and DTR/DSR are not connected. If hardware flow control is enabled, the sending side keeps waiting for CTS permission and characters may not come back. Keep flow control at "None" during the test. XON/XOFF (software control) can also misbehave if control codes mix into the returned string, so disable it at first.

## Checking whether sent characters come back

In the terminal, type a few characters such as "abc123" and send. If the same characters appear unchanged, the transmit and receive paths are working. If upper/lower case or line breaks look different, check the terminal's newline setting (CR/LF). If the text is garbled, suspect a baud rate mismatch.

## Isolating failures

If they don't come back, check in the following order.

1. Is it recognized as a COM port in Device Manager or `ls /dev`? If not, reinstall the chip's driver from the official source
2. Are the shorted pins correct? DB9 is 2 and 3, DB25 is 2 and 3, and note that the meaning of the numbers swaps
3. Is local echo off? With it on, it looks like success
4. Is all flow control disabled?
5. Try another baud rate (9600, 115200, etc.)
6. Is the adapter true RS-232 output? With TTL-level products, short at the board terminals, not the RS-232 connector side
7. If possible, run the same test with a known-good cable or another PC

For devices where you want to check the hardware flow control lines too, run an additional test shorting RTS to CTS and DTR to DSR/DCD. However, the wiring differs by product, so do it while looking at the pinout in the manual.

## Restoring the settings

When the test is done, remove the short and close the terminal. Before connecting the device, restore flow control to match the device settings, and set the baud rate, data bits, parity, and stop bits to the same values as the device. Wire with the device powered off, then power it on and check the connection. If you forget to restore the settings, you get a hard-to-diagnose fault where communication works on the device side but stops on a control line.

## Summary

- Short pins 2 and 3 (on both DB9 and DB25), turn local echo and flow control off, and see whether sent characters come back
- If they come back, the adapter, driver, and port recognition are fine; if not, isolate in the order of port recognition, pins, and baud rate
- When finished, remove the short and restore flow control and communication settings to match the device

## References

- Wikipedia "RS-232": [Page](https://en.wikipedia.org/wiki/RS-232) (checked: 2026-12-13)
- Wikipedia "Loopback": [Page](https://en.wikipedia.org/wiki/Loopback) (checked: 2026-12-13)
- Wikipedia "Serial port": [Page](https://en.wikipedia.org/wiki/Serial_port) (checked: 2026-12-13)
