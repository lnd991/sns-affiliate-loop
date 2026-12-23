---
layout: post
title: "Checks when asking AI to clean up tabular data — source data and verification"
description: "When asking AI to clean up tabular data, this article organizes the procedure for checking preservation of the original file, removal of personal information, explicit processing conditions, and verification of the results."
category: ai
translation_key: ai-data-cleaning-check
lang: en
permalink: /en/2026/12/15/ai-data-cleaning-check/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-53035.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%83%8E%E3%83%BC%E3%83%88%E3%83%91%E3%82%BD%E3%82%B3%E3%83%B3&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Cleaning tabular data with AI is faster, but overwriting the original file or handing it over with personal information still in it is irreversible. Here is the procedure: preserve the source data, state the processing conditions explicitly, and verify the results.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Cleaning tabular data proceeds in the order of preserving the original, removing information, stating conditions, and verifying the result">
<defs><marker id="arr53035" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Preserve original</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53035)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Remove info</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53035)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. State conditions</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53035)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Verify result</text>
</svg>
<figcaption>Receive the AI result in a working copy and match it against the original figures.</figcaption>
</figure>

## Preserve the original file and hand over a copy

First, save a duplicate of the original file and work on a copy. Even when you attach it for AI to analyze, specifications differ by service, so check the latest handling in the official help before handing it over. OpenAI Help Center's "Uploading files, audio, and videos to ChatGPT" also explains how attached files are handled and the steps to check. Keeping a state you can restore is the top priority.

## Remove personal and internal information

Delete entire columns or mask information not needed for the cleanup, such as names, email addresses, business partner names, and amount breakdowns. If you are only looking at trends in the data, dropping columns that identify individuals often still achieves the purpose. Before handing it over, review column by column whether the column names and contents are necessary for the purpose.

## State the processing conditions explicitly

State what you want done and what you don't, such as "remove duplicates," "unify the date format," "delete blank rows." If you change table formatting in a way you can reproduce with your own tools, such as Google Sheets' "Edit & format a spreadsheet" or the QUERY function, the results become easier to verify. For aggregation conditions, write the target range and exclusion conditions too.

## Verify the result

For the returned table, verify row count, totals, and the date range side by side with the source data. Check whether the reason the count dropped matches the conditions, and whether the totals agree. Don't judge correctness from the AI's explanation alone; open the numbers themselves in your own spreadsheet and check. If they disagree, look at whether the interpretation of the conditions drifted.

## Where to fix things by situation

| Situation | What to suspect | What to check |
| --- | --- | --- |
| Totals don't match | Aggregation conditions | Target range and exclusion conditions |
| Too many rows disappeared | Definition of duplicates | Explicit deletion conditions |
| Dates are shifted | Interpretation of format | Original format and target format |
| Personal information remains | Input data | Deleting unnecessary columns |

## Summary

- Duplicate and preserve the original file, and work on a copy
- Remove unnecessary columns with personal or internal information before handing it over
- State processing and exclusion conditions explicitly, in a reproducible form
- Verify row counts and totals against the source data before making it official

For expense-related cleanup, see also the [AI expense and bookkeeping checklist](/sns-affiliate-loop/en/2026/12/13/ai-expense-bookkeeping-checklist/), and for automating work, the [AI coding assistant checklist](/sns-affiliate-loop/en/2026/12/13/ai-coding-assistant-checklist/).

Also worth reading: [Checks for fixing AI transcripts](/sns-affiliate-loop/en/2026/12/15/ai-transcript-proofread-check/)

## References

- OpenAI Help Center "Uploading files, audio, and videos to ChatGPT": [Page](https://help.openai.com/en/articles/8555545-sharing-and-publishing-chatgpt-conversations) (checked: 2026-12-15)
- Google Docs Editors Help "QUERY function": [Page](https://support.google.com/docs/answer/3093343) (checked: 2026-12-15)
- Google Docs Editors Help "Edit & format a spreadsheet": [Page](https://support.google.com/docs/answer/46973) (checked: 2026-12-15)
