---
layout: post
title: "What to check when syncing AI-made flashcards"
description: "Before syncing AI-made cards across several devices, this article goes through, in order: choosing a single sync target, resolving duplicates, handling deletions and edits, an order of work that avoids conflicts, backups, and checking after syncing."
category: learn
translation_key: learning-ai-flashcard-sync-checklist
lang: en
permalink: /en/2026/12/12/learning-ai-flashcard-sync-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-9034.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=learning%20ai%20flashcard%20sync&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When you have AI make flashcards, the same question can appear several times with slightly different wording, or old cards remain after you rebuild. Start using several devices in that state, and not only do duplicates multiply, but answers you fixed on one device and cards you deleted can come back with every sync. Getting the basics from [the checklist before starting flashcard sync](/sns-affiliate-loop/en/2026/12/12/learning-flashcard-sync-checklist/), and the options for syncing and exporting from [how to choose a flashcard app](/sns-affiliate-loop/en/2026/12/12/learning-flashcard-app-checklist/), will narrow down what you need to decide here. This article contains affiliate advertising (product links).

## Choose a single sync target

Choose exactly one sync target: the app's built-in cloud, a service like AnkiWeb, or file sharing you manage yourself. With two, you lose track of which is current. Since gathering several profiles or devices under one account can cause overwrites, keep only the device you normally use and remove shared devices.

The first sync is usually one-way, either upload or download. Decide which side is authoritative first, and if you're unsure, export both before proceeding.

## Choose how to resolve duplicates

Syncing doesn't merge duplicate cards. The same question stays as two separate cards. Before syncing, normalize the questions (surrounding spaces, full-width versus half-width characters, punctuation), sort them, and check for duplicates.

Decide the criteria for which to keep too. Fixing on one side, like the newer answer or the one with more tags, removes the hesitation. Every AI rebuild adds duplicates, so gather additions in one go and tidy up before syncing.

## Handling deletions and edits

Sync distributes the latest state, so deletions reach other devices too. However, deleting attached files like images and audio may not take effect until every device has finished syncing. Do deletions in one place, and sync all devices before moving on.

If you edit the same card on two devices at once, which change survives depends on timing, and one can be lost. Make changes on one device at a time.

## An order that avoids conflicts

1. Sync every device and bring them to the same state
2. Add, edit, and delete cards on one device only
3. Sync as soon as you finish
4. On other devices, sync before opening, and don't edit on another device while it's open

For the first sync when both devices have different cards, export each first, upload one and download the other, then manually import the exported file. If you're asked for a one-way sync, decide which side to keep and choose it. Downloading replaces the changes on that device.

## Take a backup

Syncing isn't a substitute for backup. Deletions are distributed too, and a mistake can wipe both devices. Automatic backups live on the device, often don't include images or audio, and don't survive if the device breaks.

Export all decks with study history and attached files, and put the file on another device or in cloud storage. Do it before syncing, and before bulk additions or deletions. Note that restoring loses any changes made after the backup.

## Check afterwards

Right after syncing, check that the counts match, that the same question hasn't multiplied, and that deleted cards haven't come back. Open a few cards from the start, middle, and end, and look at front-back correspondence, tags, deck names, and whether study history is double-counted.

To finish, on a test deck, fix just one card and see whether it reaches another device, and review offline and see whether the record increases once you're connected. Leaving one line on what you fixed and why keeps you from repeating the same conflict.

Related articles: [what to check when burying AI-made flashcards](/sns-affiliate-loop/en/2026/12/12/learning-ai-flashcard-bury-checklist/), [what to check when importing AI-made flashcards into an app](/sns-affiliate-loop/en/2026/12/12/learning-ai-flashcard-import-checklist/), [what to check before sharing an AI-made flashcard deck](/sns-affiliate-loop/en/2026/12/12/learning-ai-flashcard-deck-sharing-checklist/), [the checklist for recording why you suspend AI-made flashcards](/sns-affiliate-loop/en/2026/12/12/learning-ai-flashcard-suspend-reason-checklist/), and [proofreading text with text-to-speech](/sns-affiliate-loop/en/2026/12/12/voice-proofreading/) are also worth a look.

## Summary

- Choose one sync target, and decide up front which side is authoritative for the first sync
- Sync doesn't merge duplicates. Normalize questions, decide what to keep, and tidy up
- Deletions are distributed too. Delete attached files only after all devices sync; edit one device at a time
- Sync all devices, work on one, sync immediately, and open other devices only after syncing
- Automatic backups are on-device and may lack attached files; export with study history to another place
- After syncing, check counts, duplicates, deletions, and history, and test on a test deck

## References

- Anki Manual "Syncing with AnkiWeb": [Page](https://docs.ankiweb.net/syncing.html) (checked: 2026-12-13)
- Anki Manual "Backups": [Page](https://docs.ankiweb.net/backups.html) (checked: 2026-12-13)
