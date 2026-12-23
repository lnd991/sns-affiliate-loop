---
layout: post
title: "When a webcam isn't detected — isolate connection, permissions, app and driver in order"
description: "When the webcam shows no picture: check the cable and port, Windows camera permissions, device selection in the app, and the driver, in that order."
category: device
translation_key: iteration-146-device-webcam-not-detected
lang: en
permalink: /en/2026/12/15/iteration-146-device-webcam-not-detected/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51002.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Web%E3%82%AB%E3%83%A1%E3%83%A9&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When the camera shows no picture, don't assume it's broken: check in the order connection → permissions → app → driver.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Webcam checks in order: connection, permissions, app, driver">
<defs><marker id="arr146" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Connection</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr146)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Permissions</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr146)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. App</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr146)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Driver</text>
</svg>
<figcaption>Check from upstream to downstream.</figcaption>
</figure>

## First, split by "where it doesn't show"

Split where to look by the scope of the failure.

| Symptom | Suspected cause | Where to check first |
| --- | --- | --- |
| Doesn't show in any app | Connection, permissions, driver | Cable, Windows settings |
| Doesn't show only in a specific app | Device selection in the app | The app's camera settings |

If it fails in every app, the camera isn't recognized by Windows, or the cause is permissions or the driver. If it fails only in one app, the camera itself is probably working, so check that app's settings first.

## Check the physical connection and port

Check that the cable is fully inserted and that the port is free of dust. If you're going through a USB hub, plug directly into the PC. For hubs, see [Checking a USB hub before you buy](/sns-affiliate-loop/en/2026/12/12/usb-hub-selection-checklist/). Cables can look identical yet be charge-only. Also check that the connector shape matches and no force is being applied.

## Check Windows camera permissions

Microsoft's guidance says to open Settings → Privacy & security → Camera, turn on "Camera access," and then check per-app permissions too. Browsers and meeting apps count as desktop apps, so also turn on "Let desktop apps access your camera." If "Let apps access your camera" is on, you can toggle permission for each app in the list below. Apps not in the list may be desktop apps from outside the Microsoft Store. Desktop app permissions can't be changed per app, so use the setting that allows them all together.

## Check the camera selection in the app

In Google Meet, you can choose the camera from the dropdown at the bottom of the preview before joining, or during a meeting from the arrow next to the camera icon. The bottom of the pre-join preview shows mic, speaker and camera. Pressing the camera tests it: if video appears in the preview, the camera works. To switch during a meeting, press the arrow next to the camera icon. If several cameras are connected, choose the one to use from the list. For the microphone, [Audio check for web meetings](/sns-affiliate-loop/en/2026/12/11/iteration-144-web-meeting-audio-check/) is also useful.

## Update the driver

Microsoft says Windows Update can obtain recommended drivers automatically. Open Settings → Windows Update → Advanced options and turn on "Receive updates for other Microsoft products." Then open "Optional updates," select any driver updates and run "Download and install." After it finishes, restart even if you weren't asked to. If Windows Update doesn't find one, look for the driver matching your Windows version on the maker's official site. If it still doesn't show, try another cable, port or PC, and note the results. If it works on another PC, the PC side is likely; if not, the camera side.

## Summary

- Isolate in the order connection, permissions, app, driver
- Check camera access and desktop app permission
- If the preview shows video, suspect settings rather than the camera itself
- Note the results of trying another PC and decide on a replacement last

Also worth reading: [When a USB device isn't recognized — starting from port and cable](/sns-affiliate-loop/en/2026/12/15/usb-device-not-recognized/), [When keyboard input lags or repeats on its own — starting from the connection](/sns-affiliate-loop/en/2026/12/15/keyboard-input-lag/), [When smartphone tethering is unstable — starting from signal and reconnection](/sns-affiliate-loop/en/2026/12/15/smartphone-tethering-unstable/), [Checking a dark webcam image — fixing from lighting and backlight position](/sns-affiliate-loop/en/2026/12/15/webcam-dark-image/), [When the touchpad doesn't respond — fixing from enabled/disabled settings and the driver](/sns-affiliate-loop/en/2026/12/15/touchpad-not-responding/), and [When the PC won't wake from sleep — checking the power state and external devices in order](/sns-affiliate-loop/en/2026/12/15/pc-sleep-wake-fail/)

## References

- Microsoft Support "Camera app permissions": [Page](https://support.microsoft.com/en-us/windows/privacy/manage-app-permissions-for-a-camera-in-windows) (checked: 2026-12-15)
- Microsoft Support "Getting hardware drivers": [Page](https://support.microsoft.com/en-us/windows/hardware/drivers/automatically-get-recommended-and-updated-hardware-drivers) (checked: 2026-12-15)
- Google Meet Help "Connect your video & audio": [Page](https://support.google.com/meet/answer/10409699) (checked: 2026-12-15)
