---
layout: post
title: "What to check before resetting your keyboard settings"
description: "Before a keyboard reset, sort out which settings you would lose: narrow down the symptom, record the settings, and know how to restore them afterward."
category: device
translation_key: keyboard-before-reset
lang: en
permalink: /en/2026/12/15/keyboard-before-reset/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-56008.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=keyboard%20before%20reset&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

"Keys don't respond," "shortcuts don't work," "typing is slow." When a keyboard misbehaves, resetting the settings looks like an easy fix. But a reset isn't an undo: it replaces everything with factory values. Key assignments, repeat speed, accessibility settings and even onboard profiles change. Here is what to check before resetting.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Before resetting: note the symptom, record settings, narrow down the cause, then restore settings after the reset">
<defs><marker id="arr-keyboard-before-reset" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="80" y="82" text-anchor="middle" fill="#ffffff" font-size="15">Note symptom</text>
<path d="M155 75H185" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-keyboard-before-reset)"/>
<rect x="195" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="265" y="82" text-anchor="middle" fill="#ffffff" font-size="15">Record settings</text>
<path d="M340 75H370" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-keyboard-before-reset)"/>
<rect x="380" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="450" y="82" text-anchor="middle" fill="#ffffff" font-size="15">Narrow down</text>
<path d="M525 75H555" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-keyboard-before-reset)"/>
<rect x="565" y="45" width="100" height="60" rx="10" fill="#312e81"/>
<text x="615" y="82" text-anchor="middle" fill="#ffffff" font-size="15">Reset</text>
<path d="M670 75H690" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-keyboard-before-reset)"/>
<rect x="695" y="45" width="95" height="60" rx="10" fill="#312e81"/>
<text x="742" y="82" text-anchor="middle" fill="#ffffff" font-size="15">Restore</text>
</svg>
<figcaption>Resetting is the last resort. If you keep the symptom and settings first, it's easier to recover even when the reset can't be undone.</figcaption>
</figure>

## Know what a reset brings back

Keyboard settings live in at least three layers: the OS, the apps, and the keyboard itself. On the OS side there are key repeat speed, input language, modifier key behavior; on the app side, remaps and macros; on the device side, onboard profiles and connection targets. Resetting one layer doesn't restore the others. Get the layer wrong and you lose settings without fixing the symptom.

How to reset the device differs by model. For example, on the Logitech PRO X2 RAPID you go from the menu to "Settings" → "Reset," confirm, and return to factory defaults. Some models reset by holding a button, so don't guess: check the reset section of the manual first.

## Narrow down the symptom before resetting

Before resetting, check whether the symptom comes from settings or from the device or connection. Connect the same keyboard to another PC and see if the symptom appears. The reverse test, connecting another keyboard to the current PC, is also useful. If only certain keys fail on any PC, suspect the keyboard or stuck keys rather than settings. If the symptom follows the PC, it's on the OS or app settings side.

If the keyboard doesn't work at all, use the on-screen keyboard. On Windows, Windows key + Ctrl + O shows the on-screen keyboard. The detailed checks are gathered in [what to check when a keyboard isn't detected](/sns-affiliate-loop/en/2026/12/15/keyboard-not-detected/).

## Record the current settings

Before resetting, save the current values in photos or notes. You don't need to copy everything; just the items you might want back later.

| Layer | What to record | Where to check |
| --- | --- | --- |
| OS | Key repeat speed, modifier keys, input language and IME | Windows Settings, macOS "Keyboard" settings |
| Apps | Remaps, shortcuts, per-app assignments | PowerToys Keyboard Manager, etc. |
| Device | Profiles, macros, connection target, lighting | The maker's settings app, the device menu |

Photographing each screen with a smartphone saves you from hunting for the item names again. If the tool can export, save the settings to a file.

## Settings that are easy to overlook

Accessibility settings can be on without you meaning them to be. On Windows, holding the right Shift key for 8 seconds toggles Filter Keys, pressing Shift five times toggles Sticky Keys, and holding Num Lock for 5 seconds toggles Toggle Keys. If input is suddenly slow, the same character repeats, or keys you never pressed respond, checking these toggles first is a shortcut.

Modifier key changes are also easy to leave behind. On macOS you can change them in "System Settings" → "Keyboard" → "Keyboard Shortcuts" → "Modifier Keys," and "Restore Defaults" undoes it. If you changed assignments on Windows, the [remapping procedure for changing key assignments](/sns-affiliate-loop/en/2026/12/12/keyboard-remap-checklist/) is also a useful reference. On Japanese layouts, the half-width/full-width, convert, non-convert and alphanumeric keys relate to IME settings, so resetting can change Japanese input behavior.

## Order for resetting, and how to restore

First, restore what can be restored without resetting. PowerToys remaps stop when you exit PowerToys or disable Keyboard Manager. Note, though, that they don't work on the sign-in screen, so a problem at the password screen has a different cause.

If that doesn't fix it, reset the device or the app. Afterward, reconnect Bluetooth or the receiver, reinstall the settings app, load the saved settings, and test both Japanese input on and off in a safe app like Notepad. If only the repeat settings are off, [what to check when key input repeats](/sns-affiliate-loop/en/2026/12/15/keyboard-key-repeat/) is also a useful reference.

## Summary

- A reset isn't "undo" but "replace with factory values." The scope differs across OS, apps and the device
- First narrow down the symptom with another keyboard or PC, and try turning off accessibility toggles or remaps
- Record or export settings before resetting, and treat reconnecting and reloading settings as one job

## References

- Microsoft Learn "Remap Keys and Shortcuts with PowerToys Keyboard Manager": [Page](https://learn.microsoft.com/en-us/windows/powertoys/keyboard-manager) (checked: 2026-12-15)
- Microsoft Support "Windows keyboard shortcuts for accessibility": [Page](https://support.microsoft.com/en-us/topic/021bcb62-45c8-e4ef-1e4f-41b8c1fc87fd) (checked: 2026-12-15)
- Apple Support "Change modifier key behavior on Mac": [Page](https://support.apple.com/ja-jp/guide/mac-help/mchlp1011/mac) (checked: 2026-12-15)
- Logitech Support "How to reset the PRO X2 RAPID keyboard to default settings": [Page](https://support.logi.com/hc/ja/articles/42976462030615-PRO-X2-RAPID-%E3%82%AD%E3%83%BC%E3%83%9C%E3%83%BC%E3%83%89%E3%82%92%E3%83%87%E3%83%95%E3%82%A9%E3%83%AB%E3%83%88%E8%A8%AD%E5%AE%9A%E3%81%AB%E3%83%AA%E3%82%BB%E3%83%83%E3%83%88%E3%81%99%E3%82%8B%E6%96%B9%E6%B3%95) (checked: 2026-12-15)
