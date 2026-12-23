---
layout: post
title: "How to verify numbers in an AI-made table — checking totals, counts and units"
description: "Before using numbers in a table made by AI, work through the checks in order: match against the source data, reconcile totals with the breakdown, count rows, check units and digits, and recalculate another way."
category: ai
translation_key: iteration-184-ai-check-table-numbers
lang: en
permalink: /en/2026/12/15/iteration-184-ai-check-table-numbers/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51040.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%E3%83%8E%E3%83%BC%E3%83%88%E3%83%91%E3%82%BD%E3%82%B3%E3%83%B3%2F"
affiliate_advertiser: "楽天市場"
---

When AI outputs numbers in table form, the tidy look makes you want to use them as-is. But generative AI can produce mistakes together with natural-sounding prose: totals that don't match the breakdown, missing rows, yen confused with thousands of yen. Unlike text, numbers can't be verified just by "reading it and feeling no discomfort." Here is the order of verification to run before using an AI-made table for work.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Verify an AI table in the order: match source data, totals and breakdown, counts and units, recalculate another way">
<defs><marker id="arr184" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="165" height="60" rx="10" fill="#312e81"/>
<text x="92.5" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. Match source data</text>
<path d="M180 75H195" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr184)"/>
<rect x="200" y="45" width="165" height="60" rx="10" fill="#312e81"/>
<text x="282.5" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. Totals and breakdown</text>
<path d="M370 75H385" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr184)"/>
<rect x="390" y="45" width="165" height="60" rx="10" fill="#312e81"/>
<text x="472.5" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. Counts and units</text>
<path d="M560 75H575" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr184)"/>
<rect x="580" y="45" width="165" height="60" rx="10" fill="#312e81"/>
<text x="662.5" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. Recalculate</text>
</svg>
<figcaption>Start from the source data, and don't use the table until you can explain the reason for any difference.</figcaption>
</figure>

## First match the source data and the row count

The starting point of verification is not the AI's table but the source data. Count the rows of the CSV or invoice details you gave the AI, and the rows of the table it returned. In spreadsheet software you can select to the last row to see the count, or count with COUNTA. When the row counts don't match, read the output's explanation to see whether the AI merged duplicates, filtered by a condition, or simply dropped rows. Don't leave a difference unexplained.

## Check three things: total, breakdown, count

Next, compute the following three separately.

| Number to check | What to look at | Common mismatches |
| --- | --- | --- |
| Total | Whether the sum of the details matches the total the AI gave | Rounding of fractions, missing rows |
| Breakdown | Whether the category subtotals add up to the overall total | Overlapping categories, uncategorized rows |
| Count | Whether the number of detail lines explains the aggregated count | Blank rows, merged duplicates |

Recalculate the total directly from the original column with the spreadsheet's SUM function. Asking the AI to "check" its own total can repeat the same mistake, so leave calculation to a deterministic tool. The [spreadsheet basics checklist](/sns-affiliate-loop/en/2026/12/12/spreadsheet-basics-checklist/) is also a useful reference for spreadsheet fundamentals.

## Align units and digits

For amounts and percentages, unit mix-ups are the most confusing mistakes. Check yen vs thousands of yen, percent vs percentage points, people vs items, against the table header, one row at a time. For percentage columns, check whether they sum to 100% or whether the gap is within rounding error. For dates, also check that the year isn't missing and that month and day aren't swapped. For reading formulas and specifying ranges, the [checklist for building spreadsheet formulas with AI](/sns-affiliate-loop/en/2026/12/13/ai-spreadsheet-formula-checklist/) is also helpful.

## Recalculate a different way

Produce the same numbers again by another procedure. For example: sort and look at the top and bottom, filter to count only rows matching a condition, or trace one line by hand from the original details. Tracing one line by hand reveals the assumptions the AI used in its calculation and can make you notice the overall tendency of errors. For extremely large or small values, check against the source data whether they are outliers or input mistakes. The overall flow for asking AI to organize or analyze data is gathered in the [checklist for organizing and analyzing data with AI](/sns-affiliate-loop/en/2026/12/13/ai-data-analysis-checklist/).

## Don't use it until you can explain the difference

When two calculation results disagree, record the difference itself. Don't use the table until you can explain whether the difference is within rounding or caused by a specific row. Asking the AI for a reason is useful, but in the end verify with the source data and calculation. Saving the formulas you used, the source data, and the reason for the difference together with the table lets you review it later.

## Summary

- Start checking an AI table by matching row and item counts against the source data
- Compute total, breakdown and count separately with a deterministic method such as a spreadsheet
- Cross-check yen vs thousands of yen, percent vs percentage points, and the digits and order of dates
- Produce the numbers again by another procedure such as sorting or filtering, and use them only after explaining any difference

## References

- NIST "AI Risk Management Framework": [Page](https://www.nist.gov/itl/ai-risk-management-framework) (checked: 2026-12-15)
- Ministry of Economy, Trade and Industry "AI Business Operator Guidelines Study Group": [Page](https://www.meti.go.jp/shingikai/mono_info_service/ai_shakai_jisso/index.html) (checked: 2026-12-15)
- Microsoft "SUM function": [Page](https://support.microsoft.com/en-us/office/sum-function-043e1c7d-7726-4e80-8f32-07b23e057f89) (checked: 2026-12-15)
