---
layout: post
title: "Verifying AI translation output — an evaluation procedure that starts with pass criteria and error classification"
description: "A procedure for evaluating AI translations: decide in advance how much to accept, classify and count errors, and standardize sample selection and record-keeping so results can be compared under the same conditions."
category: ai
translation_key: ai-translation-verify-output
lang: en
permalink: /en/2026/12/15/ai-translation-verify-output/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52179.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20translation%20verify%20output&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

An AI translation may look natural yet invert the meaning or drop a number. Conversely, slightly informal wording is fine if the reader understands it and can act correctly. So instead of asking "does it look good?", decide pass criteria for each use first, classify and count errors, and shape the process so every round can be compared the same way.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Verifying AI translation proceeds in order: set pass criteria, classify errors, check samples, record and compare">
<defs><marker id="arr-ai-translation-verify-output" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Set criteria</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-translation-verify-output)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Classify errors</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-translation-verify-output)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Check samples</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-translation-verify-output)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Record and compare</text>
</svg>
<figcaption>Verification starts with criteria; record the counted errors and conditions so the next round uses the same yardstick.</figcaption>
</figure>

## Decide what counts as a pass first

First decide the evaluation criteria. Before looking at the translation, put into words who reads the document, what happens if it is wrong, and how many errors you will tolerate. Draw lines such as: for contract, medical, or safety text, even one critical error is a fail; for an informational email, a few minor errors are acceptable. If you set criteria afterward, the line moves to match your impression of the translation. How to hand over the source is organized in the [pre-use checklist for AI translation](/sns-affiliate-loop/en/2026/12/12/ai-translation-review-checklist/).

## Classify and count errors

Recording only "it's off in places" gives you nothing to compare next time. MQM's error typology is built on seven main dimensions: terminology, accuracy, linguistic conventions (fluency), style, locale conventions, audience appropriateness, and design and markup. Narrow the items to fit your use and use the same ones every time. Add a short symptom, like "omission, addition, mistranslation" for accuracy or "differs from the specified term" for terminology. Stacking several errors on the same spot inflates the count, so keep only the most severe one. If the source itself is questionable, put it in a separate column from translation errors.

| Dimension | Example to look at | Easy to miss |
| --- | --- | --- |
| Accuracy | Inverted negation, missing condition, wrong subject | Fluent reading hides the meaning shift |
| Terminology | Product names, titles, business terms translated inconsistently | Paraphrased into synonyms so they look different |
| Locale conventions | Date, currency, address, unit formats | Leaving the source format as-is |
| Design and markup | Headings, table rows, links, Markdown symbols | Pasting only the translation breaks the structure |

## Read everything or sample

MQM's guidelines explain that full-text evaluation is the safest, but sample evaluation is common for cost reasons. Sampling can be random or stratified. In stratified sampling, choose with an awareness of risk concentration: headings and openings, tables, captions, footnotes, machine-translated spans, and so on. Record the sampling method and scope and keep the same conditions next time. If you read different spots each time, you cannot tell whether it improved or was simply easier.

## Reconcile numbers, proper nouns, and structure mechanically

Before human reading, complete the fixed checks. Line up the numbers in source and translation and see whether amounts, dates, model numbers, and percentages match. Use search to confirm URLs, codes, and product names are unchanged in the translation. Count headings, table rows and columns, and list items too. For checking the numbers in a table, [the procedure for checking numbers in an AI-made table](/sns-affiliate-loop/en/2026/12/15/iteration-184-ai-check-table-numbers/) can be used as is. Recording errors at this stage as "machine checks", separate from human evaluation, lets you see translation quality and process quality separately.

## Record in a comparable form

Each evaluation should keep the model name and version, date, prompt, glossary and style instructions, source, translation, judge, classification and severity of each error, and pass/fail. If you fix the glossary or style rules, retranslate with the same test set and compare before and after. DeepL's API can fix terms with a glossary, specify date, number, and punctuation formats with style rules, and reuse approved translations with a translation memory. When you change settings, look at both what improved and what got worse before adopting. Decide by error type whether to retranslate or fix by hand: terms go to the glossary, tone is fixed by hand, and spans where meaning breaks are retranslated with different conditions.

## Common pitfalls

- Being pulled by fluency and missing meaning errors
- Letting AI grade your own translation and accepting the result as a pass
- Relying only on a back-translation resembling the original
- Changing the test set each time so improvements can't be compared

Finally, finish by placing source and translation side by side, as in [Reviewing an AI translation](/sns-affiliate-loop/en/2026/12/15/ai-translation-review-check/).

## Summary

- Decide pass criteria before looking at the translation
- Count errors with the same classification and severity
- Record how samples are drawn and keep conditions the same every time
- Reconcile numbers and structure mechanically and keep them separate from human evaluation
- After changing settings, compare before and after on the same test set

## References

- MQM Council "The MQM Error Typology": [Page](https://themqm.org/mqm-pillars/typology/) (checked: 2026-12-15)
- MQM Council "Sampling": [Page](https://themqm.org/guidance/sampling/) (checked: 2026-12-15)
- Japan Translation Federation "Translation Quality Evaluation Guidelines": [Page](https://www.jtf.jp/tips/translation_quality_guidelines) (checked: 2026-12-15)
- DeepL "Customize": [Page](https://developers.deepl.com/docs/customize/overview.md) (checked: 2026-12-15)
