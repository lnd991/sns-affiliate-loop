---
layout: post
title: "A checklist before using AI translation"
description: "Before giving source text to AI translation, this organizes the steps of passing the original, specifying terminology and style, verifying proper nouns and numbers, back-translation, cultural expressions, and final human review, in order."
category: ai
translation_key: ai-translation-review-checklist
lang: en
permalink: /en/2026/12/12/ai-translation-review-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1307.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20translation%20review&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---



AI translation can draft documents and emails in a short time, but it leaves omissions of meaning, inconsistent terminology, and unnatural phrasing. For documents you send to business partners or text you publish, deciding the order of checks before use reduces oversights. For choosing a tool, the [guide to choosing an AI writing tool](/sns-affiliate-loop/en/2026/12/13/ai-writing-tool-selection-checklist/) is also useful (Japanese edition); for handling confidential information, the [checklist for using AI chat safely](/sns-affiliate-loop/en/2026/12/13/ai-chat-work-safety-checklist/) (Japanese edition).

## 1. Decide the purpose and the reader

- Whether it is an internal draft, a document to send to a client, or an article to publish
- Whether the reader is an expert in the field or someone reading it for the first time
- Where mistakes are not acceptable: amounts, dates, contract terms, safety-related instructions, and so on

Decide first whether it is for a draft or a finished product.

## 2. Pass the source text as it is

- Pass the headings, paragraphs, tables, and bullet structures without breaking them
- Add the surrounding context or an explanation of what the terms mean
- Clearly separate instructions from the source text, as in "The following is the source text"
- For long documents, split by section, but attach the same glossary every time
- Do not fix typos in the source on your own; confirm changes that alter meaning with the author

For confidential or personal information, do not paste it as is: replace it, or use a tool whose contract does not use it for training.

## 3. Specify terminology and style

- Decide which terms to translate and which not to (product names, codes, URLs)
- Use the same translation for the same term consistently (e.g., translate "workspace" the same way every time)
- Specify the register (formal or plain, level of politeness, first person)
- Specify the output format and notation (keep Markdown, December 13, 2026, 1,000 yen)

DeepL's API can fix expressions with glossaries, style rules, and translation memories, and Google Cloud Translation can also use glossaries to specify translations for product names or ambiguous words.

Example request:

> Please translate the following Japanese into English. The reader is an overseas business partner, and the style should be polite business writing. Use "quotation" for the estimate and "delivery" for the delivery note consistently, and do not change amounts, dates, or model numbers. Do not translate URLs or product names, and mark anything unclear with "[needs checking]".

## 4. Verify proper nouns and numbers

Do not just read the translation; place it beside the original and verify item by item.

| Item to check | Where to look |
| --- | --- |
| Names of people, companies, products | Whether the spelling has changed, and whether it matches the official spelling |
| Model numbers, codes, URLs | Whether they were translated, or symbols were dropped |
| Amounts, percentages | Whether digits, decimal points, currency symbols, or full-width vs half-width changed |
| Dates, periods | Whether the order of year/month/day, before/after a deadline, or the day of the week is off |
| Negation, conditions | Whether "do not" or "if" got reversed |

For numbers, search for the same value in the original and the translation, and for names or product names, check the spelling on the official site.

## 5. Check with back-translation

Back-translation means turning the translation back into the original language to see whether the meaning matches.

- Do it only for important paragraphs such as contracts, amounts, and procedures
- Check whether the subject, negation, conditions, tense, or quantity changed
- It does not need to become exactly the same sentence as the original; look for shifts in meaning
- Do not use it to judge style or naturalness

For places that shifted, go back to the original and retranslate, or ask a person.

## 6. Consider cultural expressions

- For proverbs and idioms, explain the meaning or replace them with a close expression
- For seasonal greetings, events, and religious expressions, check whether they fit the reader's culture
- For honorifics and forms of address, follow local custom, including the order of names
- For metaphors, jokes, and advertising copy, prioritize the intent rather than translating literally
- Check whether associations with colors, numbers, or animals carry a different meaning

When unsure, have AI explain "how this expression will come across to local readers," and let a person decide.

## 7. Have a person do the final check

- Someone who reads both the original and the translation checks for errors in meaning, omissions, and unnecessary additions
- Check whether terminology and style are consistent, and whether the wording is fine to publish or send
- Put confirmed translations back into the glossary, and record who fixed what and where

ISO 17100:2015 is the standard that sets quality requirements for translation services, and raw machine translation output is outside its scope. Treat AI translations as drafts, and use them only after human review.

## Summary

- Decide the purpose and the reader, and use it on the premise of final human review
- Pass the original with its structure and context intact, and specify terminology, style, and notation
- Verify proper nouns and numbers beside the original
- Use back-translation to check shifts in meaning, not to judge style
- For cultural expressions, consider how they come across to local readers

## References

- ISO "ISO 17100:2015 Translation services — Requirements for translation services": [Page](https://www.iso.org/standard/59149.html) (checked: 2026-12-13)
- DeepL "API Documentation": [Page](https://developers.deepl.com/docs) (checked: 2026-12-13)
- Google Cloud "Creating and using glossaries (Advanced)": [Page](https://cloud.google.com/translate/docs/advanced/glossary) (checked: 2026-12-13)
