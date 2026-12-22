---
layout: post
title: "When the monitor's built-in speakers have no sound — check the output device and connection"
description: "When the monitor's built-in speakers have no sound, check in order: the Windows output device, the monitor's volume and video cable, the app's output, and the driver."
category: device
translation_key: monitor-speaker-no-sound
lang: en
permalink: /en/2026/12/15/monitor-speaker-no-sound/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-55002.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%83%A2%E3%83%8B%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Sometimes the image is on the monitor but only the sound doesn't come from it. In many cases it's one of: the audio output is set to another device, the monitor is muted, or the cable isn't carrying audio. Check in order of least burden.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="When the monitor's speakers have no sound, check in order: output device, volume and connection, app output, driver">
<defs><marker id="arr55002" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Output device</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr55002)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Volume/cable</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr55002)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. App output</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr55002)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Driver</text>
</svg>
<figcaption>When there's no sound from the monitor, first see whether Windows' output is set to the monitor.</figcaption>
</figure>

## Check the Windows output device

First, check whether the audio output is set to the monitor. On Windows you can choose the output from the arrow next to the speaker icon on the taskbar, or under "Settings" → "System" → "Sound" → "Output." Microsoft's support advises checking, when there are several outputs, that the desired device is selected. Devices connected by USB or HDMI may also need to be set as the default output. The reverse case, where a monitor without built-in speakers is selected and no sound comes out, is also visible on this screen.

## Look at the monitor's volume and the video cable

Next, check the volume and mute in the monitor's own menu. Even with the button and power on, only the volume may be turned down. Replug both ends of the video cable, and try another port or another cable. Some models require a separate audio input from the video cable, so check the manual for how audio is carried. If headphones are still plugged into the PC, the sound may be going there instead.

## Match the app's output

Even if the Windows output is set to the monitor, there will be no sound if the meeting app or playback app has a different output selected. Check in the app's settings whether the monitor can be selected as the speaker. If only system notification sounds come from the monitor and video audio doesn't, suspect the app's settings. Switching browser tabs or restarting the app is also effective isolation.

## If the output device isn't listed, look at the driver

If the monitor's name is missing from the "Output" list, the device may not be detected. Microsoft's support covers checking for undetected output devices and updating audio drivers. Try in this order: replug the cable and reopen Device Manager, check for updates in Windows Update. Whether sound comes out with another monitor or another cable is also a yardstick. Noting which device produced sound and which didn't makes it clearer whether to suspect the cable or the monitor next.

## Narrow down from the symptom

| Symptom | Where to suspect | What to check |
| --- | --- | --- |
| Other speakers produce sound | Output device | Select the monitor in Windows |
| Neither notifications nor video | Monitor side, connection | Volume, mute, cable |
| Only a specific app is silent | App output | Select the monitor in app settings |
| Monitor name missing from the list | Detection, driver | Replug, update the driver |

## Summary

- Check whether the Windows output is the monitor's built-in speakers
- Check the monitor's volume and mute, and the video cable's insertion
- Match the meeting app's output to the monitor too
- If it isn't listed, check detection and drivers, and finally contact the maker

If the audio output switches by itself, see [when the audio output switches by itself](/sns-affiliate-loop/en/2026/12/15/audio-output-device-switch/); for checks when setting up a monitor, see [monitor pre-purchase checklist](/sns-affiliate-loop/en/2026/12/11/monitor-checklist/) as well.

## References

- Microsoft Support "Fix sound or audio problems in Windows": [Page](https://support.microsoft.com/en-us/windows/hardware/audio/fix-sound-or-audio-problems-in-windows) (checked: 2026-12-15)
- Microsoft Support "Fix missing or undetected audio output device in Windows": [Page](https://support.microsoft.com/en-us/windows/hardware/audio/fix-missing-or-undetected-audio-output-device-in-windows) (checked: 2026-12-15)
- Microsoft Support "Automatically get recommended and updated hardware drivers": [Page](https://support.microsoft.com/en-us/windows/hardware/drivers/automatically-get-recommended-and-updated-hardware-drivers) (checked: 2026-12-15)
