---
layout: post
title: "Reducing speaker noise — classify the sound, then check Windows settings"
description: "Classify the noise coming from your speakers and follow the steps to reduce it in the order of Windows sound effects, default audio format, output device and drivers."
category: device
translation_key: speaker-noise-reduction
lang: en
permalink: /en/2026/12/15/speaker-noise-reduction/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-56002.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%82%B9%E3%83%94%E3%83%BC%E3%82%AB%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When you hear a hum, a hiss or crackling from your speakers, the cause is not always the speakers themselves. By observing how the sound appears, classifying it, and checking Windows settings in order, you can sometimes fix it without buying anything. Detailed isolation of electrical hum is left to [when you are bothered by speaker noise or hum](/sns-affiliate-loop/en/2026/12/15/speaker-hum-noise/); here we focus on settings and audio formats.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="For speaker noise, record the sound, then check sound effects, audio format and drivers in that order">
<defs><marker id="arr-speaker-noise-reduction" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Record sound</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-speaker-noise-reduction)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Sound effects</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-speaker-noise-reduction)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Audio format</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-speaker-noise-reduction)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Drivers</text>
</svg>
<figcaption>After changing a setting, listen again with the same source and volume, and note whether anything changed.</figcaption>
</figure>

## First, classify and record the kind of sound

"noise" covers many things, and where to fix it depends on the sound. Listen to 10 seconds of silence and 10 seconds of the same song at the same volume, and classify it using the table below.

| What you hear | Suspect | First thing to try |
| --- | --- | --- |
| A hum that continues when nothing is playing | Power / cable | Arrangement of connections and the power area |
| Grainy when you raise the volume | Volume / sound effects | Turn off sound effects, lower the volume |
| Crackling dropouts | Connection / driver | Another USB port, Bluetooth distance |
| Only in a specific app | App settings | Output device and app volume |

If you change a condition, always listen again with the same source and volume, and note whether anything changed. Changing several settings at once makes it impossible to tell what worked, so change one at a time.

## Turn sound effects off and compare

Microsoft notes that sound effects such as equalizers and virtual surround can cause audio problems, and that turning them off sometimes solves them. In Windows 11, go to Settings → System → Sound → Output, select the speaker you use, turn off "Audio enhancements" and compare the same sound. If nothing changes, set it back and move on.

## Try changing the default audio format

In Settings → System → Sound → Output, select the device and try another format under "Default format" in "Advanced". Microsoft also explains that an unsupported format can reduce audio quality. Change the bit depth or sample rate one at a time, and note the original value before trying.

## Check the output device and connection

- Whether the intended speaker is selected from the speaker icon in the taskbar
- Whether the cable is fully inserted and not muted
- If connected by USB, try another USB port
- If Bluetooth, move closer to the PC and disconnect other devices

If a monitor without speakers is selected as the output, not only will there be no sound, but it may come out of another device and make the cause harder to see. Microsoft also advises checking the output device selection first.

## Check the drivers and audio services

If it is not fixed, open "Sound, video and game controllers" in Device Manager and update the driver for the device you use. Microsoft also advises, when an update doesn't fix it, reinstalling the driver by deleting it, and restarting "Windows Audio" and "Windows Audio Endpoint Builder". Close any apps that are playing before doing this.

## Adjust placement and volume

On a desk, if the speakers are close to a wall or vibrations reach the desk, noise and echo can stand out. Try one change at a time: moving them a few centimeters from the wall, putting a soft mat underneath, or moving them away from the power adapter. For choosing speakers, the [pre-purchase check for PC speakers](/sns-affiliate-loop/en/2026/12/11/pc-speaker-checklist/) is also helpful.

As a rule, keep the volume modest within a range you can hear, rather than raising it until noise becomes audible. The WHO says listening to loud sounds for a long time can lead to hearing damage, and calls for safe listening. If ringing in the ears or a change in hearing persists, consult a medical institution. When listening with headphones, [reducing headset noise](/sns-affiliate-loop/en/2026/12/15/headset-noise-reduction/) is also helpful.

## Summary

- Compare silence and playback at the same volume, and record symptoms by type
- Change one thing at a time in the order of sound effects, audio format, output device, and drivers/audio services
- Hum caused by cables or power should be isolated using the steps in the hum article
- Don't mask it by raising the volume; protect how you listen

Also worth reading: [Reducing desktop PC noise — classifying the sound and checking load, airflow and placement in order](/sns-affiliate-loop/en/2026/12/15/desktop-pc-noise-reduction/), and [Reducing microphone noise — isolating ambient sound, electrical noise and settings in order](/sns-affiliate-loop/en/2026/12/15/microphone-noise-reduction/).

## References

- Microsoft Support "Fix sound or audio problems in Windows": [Page](https://support.microsoft.com/en-us/windows/fix-sound-or-audio-problems-in-windows-73025246-b61c-40fb-671a-2535c7cd56c8) (checked: 2026-12-15)
- Microsoft Support "Fix distorted or crackling audio in Windows": [Page](https://support.microsoft.com/en-us/topic/5304e452-38a6-4f3b-83cd-664beb3e68aa) (checked: 2026-12-15)
- WHO "Making listening safe": [Page](https://www.who.int/activities/making-listening-safe) (checked: 2026-12-15)
