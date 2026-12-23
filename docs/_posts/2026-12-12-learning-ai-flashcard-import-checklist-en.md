---
layout: post
title: "What to check when importing AI-made flashcards into an app"
description: "Steps to check in order before importing AI output into a flashcard app: export format, delimiters, character encoding, tags and deck names, duplicates, and review after import."
category: learn
translation_key: learning-ai-flashcard-import-checklist
lang: en
permalink: /en/2026/12/12/learning-ai-flashcard-import-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-9029.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=learning%20ai%20flashcard%20import&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When you have AI make flashcards, it returns the list of questions and answers as conversational prose or a Markdown table. If you paste that into an app as it is, headings and explanations become a card, or columns drift in the middle of an answer. Get the general cautions from [the checklist before starting a flashcard import](/sns-affiliate-loop/en/2026/12/12/learning-flashcard-import-checklist/), and the import and export options from [how to choose a flashcard app](/sns-affiliate-loop/en/2026/12/12/learning-flashcard-app-checklist/), so you know what to decide. This article contains affiliate advertising (product links).

## Decide the export format

First check which formats the destination can read (CSV, tab-separated, JSON, Markdown, etc.) and, if there are several, pick the simplest. Four columns - front, back, tags, deck - are usually enough, with the first row as the column names. Write the decided shape directly into the prompt: "first row is front,back,tags,deck, delimiter is comma, answers containing commas or line breaks are quoted". That reduces later fixes. Strip the preamble, numbered lists, code blocks, and summary that AI mixes into its reply before importing, and check that the first and last rows are really cards.

## Align the delimiters

Unify the delimiter to exactly one of comma, tab, or semicolon. A Japanese-style comma doesn't act as a delimiter, and a plain comma inside an answer splits the column there. Escape commas or line breaks inside answers by wrapping the field in double quotes or switching to tab separation. When exporting from a Markdown table, delete the separator row of hyphens and pipes, remove the pipes, and move each cell into a column. Open it in a spreadsheet and confirm every row has the same number of columns.

## Check for garbled characters

Unify the encoding to UTF-8. Saving from spreadsheet software can produce Shift_JIS (CP932) and garble the text. Circled numbers, wave dashes, emoji, old character forms, and platform-dependent characters garble easily, so open a few rows at the start, middle, and end and check by eye. A UTF-8 BOM can put invisible characters before the first row's column names, so if the app dislikes that, save again without the BOM.

## Add tags and deck names

Tags are markers for filtering later. Add only a few meaningful ones - material name, chapter, creation date, "AI", "needs check" - and don't mix full-width/half-width or upper/lower case within a tag. Match the app's spec for separating tags (space or semicolon). Keep one deck per subject or material; splitting by chapter adds switching effort during review. Check the existing deck list before importing so you don't create names that differ only in capitalization.

## Don't import duplicates

Before importing, sort the file and look for identical questions. Comparing while ignoring leading/trailing spaces, full-width vs half-width, and punctuation also catches duplicates that differ only in wording. When adding to an existing deck, export that deck first and match the questions. Apps differ in how they handle duplicates: Anki's text import treats cards with the same first column as "update" by default, which can overwrite existing answers. Check whether the import screen lets you choose "ignore" or "add as new card", take a backup, and then import a small number into a test deck first.

## Recap
Right after importing, count rows against cards, open a few from the start, middle, and end, and check front-back pairing, line breaks, tags, and deck names. Search for a repeated question to confirm duplicates didn't increase. Finally, study about five cards and check that each question is unique and the answer matches the source. When fixing, correcting the original file and re-importing prevents the same mistake better than fixing cards one by one in the app. Leave one line on what you fixed and why so you don't recreate the same card.

## Summary

- Choose a format the destination can read, and decide column names, delimiter, and quoting before having AI output it
- Remove preamble and code blocks, escape commas, line breaks, and pipes with quotes or tabs, and align column counts
- Save as UTF-8, and check the start and end for circled numbers, wave dashes, emoji, and similar
- Keep tags and deck names consistent, and check them against the existing list without over-adding
- Normalize and compare duplicates before import, take a backup, and try a small number in a test deck
- After import, review counts, duplicates, and tags, and fix the original file then re-import

## References

- Anki Manual "Text Files": [Page](https://docs.ankiweb.net/importing/text-files.html) (checked: 2026-12-13)
- RFC 4180 "Common Format and MIME Type for Comma-Separated Values (CSV) Files": [Page](https://www.rfc-editor.org/rfc/rfc4180) (checked: 2026-12-13)
- Unicode "FAQ - UTF-8, UTF-16, UTF-32 & BOM": [Page](https://www.unicode.org/faq/utf_bom.html) (checked: 2026-12-13)
