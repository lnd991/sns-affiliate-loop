---
layout: post
title: "Microphone noise checklist: separating hum, hiss and crackle in a home office"
description: "When noise gets into your microphone during calls or recording at home, this procedure helps you tell hum, hiss, key clicks, echo and clipping apart, and check them in order: cable, gain, phantom power, sample rate, USB power, placement, software processing, and the room."
category: device
translation_key: microphone-noise-reduction-checklist
lang: en
permalink: /en/2026/12/12/microphone-noise-reduction-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-864.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%25E3%2583%259E%25E3%2582%25A4%25E3%2582%25AF%2F&link_type=text&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

Microphone noise often comes from the cable, power, settings, placement or room rather than the microphone itself. Before replacing anything, identify which noise it is and eliminate them one at a time.

### 1. Identify the type of noise

Shure's "Noise Identifier" lets you actually listen to examples of hum, clipping and so on.

| How it sounds | Common cause | Where to look |
| --- | --- | --- |
| Hum (low and continuous) | Power, grounding, charging adapter | Power and USB |
| Buzz (intermittent) | A charging phone, USB power | Peripherals |
| Hiss (high and continuous) | Too much gain, mic sensitivity, cable | Gain |
| Clicking/rattle | Keyboard, desk vibration | Setup |
| Echo/muddiness | Reflections from walls and windows | Distance and absorption |
| Crackle/distortion | Too much input (clipping) | Gain |

For power-related hum: in Japan the commercial power is 50 Hz in eastern Japan and 60 Hz in western Japan, so for a low rumble suspect the power chain first (the boundary is near the Fuji River and Itoigawa).

### 2. Swap the cable and connectors

Replace the XLR cable with another one, and for USB, change both cable and port and remove the hub. Hold the connector body when plugging or unplugging. Dust and moisture in the mesh can also cause noise, so take particular care storing condenser microphones.

### 3. Gain and phantom power

Focusrite recommends aiming for recording peaks around -12 dBFS rather than just under 0 dBFS. Too high and the noise floor is amplified too; too low and your voice gets buried. Set the gain of unused inputs to minimum. Condenser microphones need phantom power (+48 V): connect first, then turn it on, and turn it off before unplugging. Dynamic microphones usually do not need it, but check the manual.

### 4. Sample rate and USB power

Match the sample rate across the OS, app and interface. At 48 kHz you can record up to 24 kHz, and 44.1 kHz or 48 kHz is enough for audio work. With USB power, hum sometimes disappears when you unplug the laptop's charging cable. Steps such as trying another port, moving a charging phone away, or swapping the USB power adapter are effective.

### 5. Distance, angle, mounting

RØDE describes placing the mic 5-10 cm from your mouth and lowering the gain to match. Point a directional microphone at your mouth. A cardioid pattern rejects surrounding sound better than omni, and has a proximity effect that boosts bass as you get closer. Since the mic picks up desk vibration, use an arm and a shock mount, and fix it to a different surface from the keyboard. For the microphone itself, see the [home-office microphone checklist](/sns-affiliate-loop/en/2026/12/12/microphone-selection-checklist/); for the arm, see the [microphone arm selection checklist](/sns-affiliate-loop/en/2026/12/12/microphone-arm-selection-checklist/).

### 6. Software processing comes last

A noise gate removes the noise floor in silence, but also cuts breaths and word endings. Noise suppression can make non-voice sounds muffled. If needed, also disable Windows 11 "audio enhancements" per device and compare. Reduce the source first, then add just one processor and compare recordings before and after.

### 7. Room basics

Heavy curtains, bookshelves and rugs reduce high-frequency reflections. According to Shure, absorption panels under 100 mm thick absorb little bass, and since bass tends to collect in corners, be careful not to over-apply them. Absorption addresses reflections inside the room; sound insulation addresses leakage to the outside - different purposes.

### 8. A/B testing

1. Read the same passage with distance and angle fixed.
2. Record 15 seconds each of silence, a normal voice, and a louder voice.
3. Change only one thing at a time.
4. Compare the noise floor and distortion on headphones, and try it in the meeting app too.
5. Note the conditions and results.

### Summary

- Identify the type of noise before fixing it.
- Check cable and port, gain, and phantom power in that order.
- Match sample rates, and isolate USB power and chargers.
- Keep the mic close to your mouth and away from desk vibration.
- Software processing last. Understand the limits of room absorption.

## References

- Shure "Noise Identifier": [Page](https://www.shure.com/ja-JP/support/tools/noise-identifier) (checked: 2026-12-12)
- Shure "What's That Noise? And How to Fix It!": [Page](https://www.shure.com/en-US/insights/whats-that-noise-and-how-to-fix-it) (checked: 2026-12-12)
- Shure "What is Phantom Power & Why Do I Need It?": [Page](https://www.shure.com/en-US/insights/what-is-phantom-power-why-do-i-need-it) (checked: 2026-12-12)
- Shure "Microphone Directionality and Polar Pattern Basics": [Page](https://www.shure.com/en-EU/insights/microphone-directionality-polar-pattern-basics) (checked: 2026-12-12)
- Shure "Sounding Out Home Studio Acoustics": [Page](https://www.shure.com/en-US/insights/sounding-out-home-studio-acoustics) (checked: 2026-12-12)
- RØDE "USB microphone noise troubleshooting": [Page](https://help.rode.com/hc/ja/articles/9121263541647-USB%E3%83%9E%E3%82%A4%E3%82%AF%E3%81%AE%E3%83%8E%E3%82%A4%E3%82%BA%E3%83%88%E3%83%A9%E3%83%96%E3%83%AB%E3%82%B7%E3%83%A5%E3%83%BC%E3%83%86%E3%82%A3%E3%83%B3%E3%82%B0) (checked: 2026-12-12)
- RØDE "Why Does My Microphone Pick Up Background Noise and Keyboard Clicks?": [Page](https://help.rode.com/hc/en-us/articles/7927789799823-Why-Does-My-Microphone-Pick-Up-Background-Noise-and-Keyboard-Clicks) (checked: 2026-12-12)
- RØDE "XLR Microphone Troubleshooting": [Page](https://help.rode.com/hc/en-us/articles/6964228078095-XLR-Microphone-Troubleshooting) (checked: 2026-12-12)
- RØDE "What is Noise Isolation and How to Use It with RØDE Microphones?": [Page](https://help.rode.com/hc/en-us/articles/8918573470607-What-is-Noise-Isolation-and-How-to-Use-It-with-R%C3%98DE-Microphones) (checked: 2026-12-12)
- RØDE "Understanding noise suppression and vocal isolation in Windows 11": [Page](https://help.rode.com/hc/ja/articles/14263964951311-Windows-11%E3%81%AB%E3%81%8A%E3%81%91%E3%82%8B%E3%83%8E%E3%82%A4%E3%82%BA%E6%8A%91%E5%88%B6%E3%81%A8%E3%83%9C%E3%83%BC%E3%82%AB%E3%83%AB%E3%82%A2%E3%82%A4%E3%82%BD%E3%83%AC%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%81%AE%E7%90%86%E8%A7%A3) (checked: 2026-12-12)
- Focusrite "How high should I set the gain control on my interface?": [Page](https://support.focusrite.com/hc/en-gb/articles/208958089-How-high-should-I-set-the-gain-control-on-my-interface) (checked: 2026-12-12)
- Focusrite "Sample rate, bit depth and buffer size explained": [Page](https://support.focusrite.com/hc/ja-jp/articles/115004120965-%E3%82%B5%E3%83%B3%E3%83%97%E3%83%AB%E3%83%AC%E3%83%BC%E3%83%88-%E3%83%93%E3%83%83%E3%83%88%E6%B7%B1%E5%BA%A6-%E3%83%90%E3%83%83%E3%83%95%E3%82%A1%E3%82%B5%E3%82%A4%E3%82%BA%E3%81%AE%E8%A7%A3%E8%AA%AC) (checked: 2026-12-12)
- Chubu Electric Power "Regions and frequencies": [Page](https://www.chuden.co.jp/energy/ene_about/electric/chishiki/mame_area/) (checked: 2026-12-12)
- Audio-Technica "Do you know the 'correct' way to handle a microphone?": [Page](https://www.audio-technica.co.jp/always-listening/articles/microphone-care/) (checked: 2026-12-12)
- Audio-Technica "What to do when noise occurs while using an audio mixer (AT-UMX3)": [Page](https://support.audio-technica.co.jp/answer/69dd94606b008984220c36a6/) (checked: 2026-12-12)
