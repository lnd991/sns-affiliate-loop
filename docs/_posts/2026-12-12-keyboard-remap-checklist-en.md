---
layout: post
title: "Remapping keys to make work easier: a step-by-step method of trying one key at a time"
description: "When changing hard-to-press or unused keys to other roles: backing up the original assignments, choosing a tool, checking shortcut conflicts, notes for the Japanese layout, and preparing to revert."
category: device
translation_key: keyboard-remap-checklist
lang: en
permalink: /en/2026/12/12/keyboard-remap-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-899.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/dp/B01HGGWZMG/?tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Pressing the same key by mistake, tiring only your pinky, or having unused keys in the way. In such cases, remapping key assignments helps. But if you change many keys at once, you lose track of the cause, so change one key at a time and test it. This article contains affiliate advertising (product links).

## 1. Narrow the problem down to one key

Write down in one line a situation that actually bothered you, such as "I press Shift when I mean Caps Lock" or "the Henkan key is too far." If you have pain, review not only key changes but also your keyboard position and breaks.

## 2. Back up the original assignment

Note the key's name and role before the change in a memo or screenshot. If the setting is per app, write down which app as well.

## 3. Check whether the OS settings are enough

On macOS, you can change the behavior of Control or Option in "System Settings" → "Keyboard" → "Keyboard Shortcuts" → "Modifier Keys", and the official help gives the example of making Caps Lock act as Control. You can revert with "Restore Defaults".

On Windows, many keys cannot be changed with OS settings alone, so use the tools described below.

## 4. Choose a tool

- OS settings: change only the supported range, such as modifier keys. No extra software needed
- Microsoft PowerToys Keyboard Manager: on Windows, reassign keys, shortcuts, and text. Per-app settings are also possible
- Keyboard firmware: if your model supports it, you can set it independently of the PC you connect to. Check supported models and how to configure them in the manufacturer's documentation

PowerToys Keyboard Manager works only while PowerToys is running. If you close it, the reassignments no longer apply, which also makes it a way to revert.

## 5. Global or per app?

The same key can mean different things in different apps. PowerToys can reassign per app by specifying the process name. Try it globally first, and split it out only when an app has a problem; that keeps the number of settings down.

## 6. Check for conflicts with shortcuts

List the combinations you use often before and after the change: copy, paste, undo, save, switching windows, switching input language, IME on/off, and so on. On Windows, Ctrl+Space is for the Chinese IME, Windows+Slash is reconversion, and Windows+Space switches the input language. Moving modifier keys can make these combinations harder to press.

Also, combinations reserved by the OS, such as Windows+L or Ctrl+Alt+Del, and Fn keys cannot be reassigned. In games, reassignment may not work, and the official documentation also advises against it. For organizing the operations you use often, see also [how to learn shortcut keys](/sns-affiliate-loop/en/2026/12/12/keyboard-shortcut-learning/).

## 7. On the Japanese layout, check the IME keys first

The Japanese layout has keys that the English layout does not, such as Hankaku/Zenkaku, Muhenkan, Henkan, Katakana-Hiragana, and Eisuu. IME on/off and conversion depend on these keys and the IME settings, so changing them to another role can make Japanese input impossible.

First check the current assignments in the Microsoft IME settings, and if you change anything, start with keys unrelated to the IME. Even on an English layout, Japanese IME operations are not always on the same keys. The classic "Caps Lock to Ctrl" does not apply as-is to the Japanese layout either, since on some models the Caps Lock key is where the Eisuu key is. Compare the actual key legends with the key names the OS recognizes. If you are reviewing before replacing your layout, [the keyboard layout selection checklist](/sns-affiliate-loop/en/2026/12/12/keyboard-layout-selection-checklist/) has items to check.

## 8. Order for testing and how to revert

In an app where breakage is no problem, such as Notepad, type Japanese with the IME both on and off, then check the shortcuts you use often, the settings after a restart, and the results after using it for a week.

Prepare a way to revert for each tool. On macOS, "Restore Defaults"; in PowerToys, delete or disable the setting; for firmware, keep the configuration file from before you flash it. Keyboard Manager does not work on the login screen, so before changing keys used in your password, make sure you can use another keyboard or the on-screen keyboard.

## References

- Microsoft Learn "Remap keys and shortcuts with PowerToys Keyboard Manager": [Page](https://learn.microsoft.com/ja-jp/windows/powertoys/keyboard-manager) (checked: 2026-12-12)
- Apple "Change the behavior of modifier keys on Mac": [Page](https://support.apple.com/ja-jp/guide/mac-help/mchlp1011/mac) (checked: 2026-12-12)
- Microsoft "Keyboard shortcuts in Windows": [Page](https://support.microsoft.com/ja-jp/windows/keyboard-shortcuts-in-windows-dcc61a57-8ff0-cffe-9796-cb9706c75eec) (checked: 2026-12-12)
