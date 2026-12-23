---
layout: post
title: "Checks when having AI build a table — verifying against source data and totals"
description: "When having AI build a table, this article organizes the procedure for fixing the source data, specifying columns and units, verifying totals and ratios, and saving the sources."
category: ai
translation_key: ai-data-table-check
lang: en
permalink: /en/2026/12/15/ai-data-table-check/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52033.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%E3%83%8E%E3%83%BC%E3%83%88%E3%83%91%E3%82%BD%E3%82%B3%E3%83%B3%2F"
affiliate_advertiser: "楽天市場"
---

The tidier a table looks, the harder its numerical mistakes are to notice. When you have AI build one, fix the source data first, decide what the columns mean and their units, and then verify the totals and ratios yourself. For the numbers in the table, adopt only what has been recalculated from the source data, not what the generation produced.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Building a table proceeds in the order of checking source data, fixing columns and units, verifying totals, and keeping the source">
<defs><marker id="arr52033" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Source data</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52033)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Columns & units</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52033)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Verify totals</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52033)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Keep sources</text>
</svg>
<figcaption>Go back to the source data and verify from the totals.</figcaption>
</figure>

## Hand over the source data and column definitions first

Before requesting, fix the range of the source data, what the columns mean, the units, and the aggregation period. Put units in the headers so "sales" and "profit," or "count" and "ratio," aren't mixed in the same column. Decide up front how to handle missing values (set to 0, leave blank, exclude). If you have it built while the definitions are vague, plausible numbers get filled in.

## Verify totals, ratios, and row counts

For the generated table, first count whether the rows and columns are as requested. Next, recalculate the total row with a calculator or spreadsheet, and check the denominator for ratios. If rounding makes the total not add up, leave a note to that effect under the table. Microsoft Support's guidance for Copilot also lets you check how features are used in official support, but the correctness of numbers is guaranteed by the source data.

## Fix from symptoms

| Symptom | What to suspect | What to check |
| --- | --- | --- |
| Total doesn't match | Rounding or double counting | Re-aggregate from source data |
| Units are mixed | Yen, % and count confused | State the unit in the header |
| Rows increase or decrease | Missing or duplicated rows filled in | Match against the row count of the source data |
| Unclear what period the numbers are from | Wrong period | Note the aggregation period on the table |

Confidential information such as customer names, unit prices, and unreleased sales should be checked against company rules before pasting into an external service, and only the necessary aggregation done. OpenAI's terms of use also say output may be inaccurate, so don't rely on it as the sole source of facts and evaluate it before use. Google's Gemini Apps Privacy Hub also warns not to enter confidential information.

## Summary

- Fix the source data range, column definitions, units, and period first
- Recalculate and verify row counts, column counts, totals, and ratios
- Note how missing values and rounding are handled on the table
- Check the rules before pasting confidential data, and keep sources on the table

For how to polish text, see also the [AI writing revision check](/sns-affiliate-loop/en/2026/12/13/ai-writing-revision-checklist/), and for handling numbers, the [check when organizing expenses with AI](/sns-affiliate-loop/en/2026/12/13/ai-expense-bookkeeping-checklist/).

Also worth reading: [Checks when creating a manual with AI — steps and owners](/sns-affiliate-loop/en/2026/12/15/ai-manual-creation-check/), [Checks before asking AI to turn a table into a chart](/sns-affiliate-loop/en/2026/12/15/ai-chart-creation-check/), [Checks to align conditions before asking AI to research something](/sns-affiliate-loop/en/2026/12/15/ai-research-brief-check/), [Checks when verifying the answers to practice questions made by AI — comparing scope, conditions and sources in order](/sns-affiliate-loop/en/2026/12/15/ai-practice-question-check/)

## References

- Microsoft Support "Get help with Copilot": [Page](https://support.microsoft.com/en-us/microsoft-copilot/) (checked: 2026-12-15)
- Google Gemini Apps Help "Gemini Apps Privacy Hub": [Page](https://support.google.com/gemini/answer/13594961) (checked: 2026-12-15)
- OpenAI "Privacy Policy": [Page](https://openai.com/policies/privacy-policy/) (checked: 2026-12-15)
