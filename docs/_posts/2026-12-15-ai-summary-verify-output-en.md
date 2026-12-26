---
layout: post
title: "How to verify AI summary output — matching added content, substitutions and dropped content against the original"
description: "Rather than using an AI summary as-is, this article covers matching each claim against the original, checking added content and substitutions, checking important items that were dropped, the limits of automatic checks, and the pass criteria and records to keep."
category: ai
translation_key: ai-summary-verify-output
lang: en
permalink: /en/2026/12/15/ai-summary-verify-output/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52250.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20summary%20verify%20output&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

AI summaries are fluent and easy to read, so you tend to read them before the original. But a summary is not "a shortened text" — it is a set of claims AI chose and rephrased. Used as-is, it can mix in conclusions not in the original or assertions with conditions dropped. Splitting verification into "was anything added?", "was anything substituted?", "was anything dropped?" makes clear where to check. Here is the procedure before using a summary at work.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Verifying a summary proceeds in the order of returning claims to the original, checking added content, checking dropped content, and keeping criteria and records">
<defs><marker id="arr-asvo" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="170" height="60" rx="10" fill="#312e81"/>
<text x="95" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. Back to original</text>
<path d="M185 75H215" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-asvo)"/>
<rect x="225" y="45" width="170" height="60" rx="10" fill="#312e81"/>
<text x="310" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. Match each claim</text>
<path d="M400 75H430" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-asvo)"/>
<rect x="440" y="45" width="170" height="60" rx="10" fill="#312e81"/>
<text x="525" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. Check omissions</text>
<path d="M615 75H645" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-asvo)"/>
<rect x="655" y="45" width="135" height="60" rx="10" fill="#312e81"/>
<text x="722" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. Record</text>
</svg>
<figcaption>Return each claim to the original one at a time, and finally keep a record of dropped content and your judgment.</figcaption>
</figure>

## Split verification into three questions

Summary quality is easier to check when split into these three.

- **Faithfulness**: Whether each claim in the summary is supported by what the original says
- **Completeness**: Whether the important points needed for a decision remain
- **Usefulness**: Whether length and granularity are appropriate for the purpose

In Google Cloud's check grounding, the state where every claim in a candidate answer is supported by one or more facts is called "fully grounded," and claims that are only partly correct are treated as not grounded. Don't stop at "roughly right" for a summary either; check at the level of individual claims.

## Return each claim to the original, sentence by sentence

Split the summary into sentences and open the corresponding passage in the original for each. Searching from the original side for keywords rather than searching from the summary makes oversights easier to notice. Mark claims you can't find as "unconfirmed" and judge them all together later. If one sentence contains several claims, split it further before matching.

| Sentence type | Points to look at | Common drift |
| --- | --- | --- |
| Numbers, dates | Digits, units, period, basis of comparison | "Down 30%" vs. original "30% down year on year" |
| Negation, conditions | Can/cannot, at least/less than, exceptions | "Free" vs. original "free only the first time" |
| Attribution | Who said it, who decided | "Authorities approved" vs. original "the operator explained" |
| Causality, chronology | Cause and result, order | "Because X happened" vs. original "it happened at the same time as X" |

A study by Liu et al. auditing generative search engines reported that, across the four services examined, on average only 51.5% of generated sentences were fully supported by their citations, and 74.5% of citations supported the corresponding sentence.

## Find added content and substitutions

AI sometimes adds connecting explanations or conclusions not in the original. Changes in numbers, subjects, or assertions become harder to notice the more natural the prose is. Microsoft Learn's groundedness detection provides task specifications assuming matching of a summary against the original, but also states the limitation that it is currently optimized for English content. For Japanese summaries, use automatic judgment as a premise for human matching rather than as a pass on its own. General fact-checking perspectives are gathered in [the checklist for fact-checking AI output](/sns-affiliate-loop/en/2026/12/13/ai-fact-checking-checklist/).

## Check dropped content

List the original's headings, chapter structure, and table rows, and match in the reverse direction whether there is a corresponding description in the summary. Deadlines, amounts, exceptions, out-of-scope conditions, and opposing views are items that are easily dropped. If the original is long, don't compare it all at once; split by chapter. Prioritize whether the conditions needed for a decision remain over brevity. For how to craft instructions when having long documents summarized, the [AI document summary checklist](/sns-affiliate-loop/en/2026/12/13/ai-document-summary-checklist/) is also useful.

## Use automatic checks as assistance

A grounding check API returns a support score from 0 to 1 and can also output scores per claim. But the score indicates the approximate proportion of grounded claims, and there are constraints on the languages and lengths you can input. Discarding by threshold alone can't catch conclusions not in the original or attribution errors. Use automatic checks to narrow candidates, and leave the final judgment to a person. For verifying numbers, [the procedure for verifying numbers in tables made by AI](/sns-affiliate-loop/en/2026/12/15/iteration-184-ai-check-table-numbers/) is also useful.

## Decide pass criteria and records

- The number and selection of samples (e.g., one per chapter)
- The types of errors allowed (zero for numbers, proper nouns, conditions; wording variation acceptable)
- Who checks and where it is recorded (summary, original, findings, corrected version)
- The number of retries and the conditions for deciding not to use it

With records, you can later compare whether re-summarizing repeats the same errors.

## Summary

- Check summaries by splitting into three questions: faithfulness, completeness, usefulness
- Return sentence by sentence to the original and look at numbers, negation, conditions, attribution, causality
- For dropped important items, match in reverse from the original's headings and tables
- Use automatic scores for narrowing; make the final judgment yourself

## References

- Google Cloud "Check grounding": [Page](https://cloud.google.com/generative-ai-app-builder/docs/check-grounding) (checked: 2026-12-15)
- Microsoft Learn "Groundedness detection in Azure AI Content Safety": [Page](https://learn.microsoft.com/en-us/azure/ai-services/content-safety/concepts/groundedness) (checked: 2026-12-15)
- Nelson F. Liu, Tianyi Zhang, Percy Liang "Evaluating Verifiability in Generative Search Engines": [Page](https://arxiv.org/abs/2304.09848) (checked: 2026-12-15)
- Tianyu Gao et al. "Enabling Large Language Models to Generate Text with Citations": [Page](https://arxiv.org/abs/2305.14627) (checked: 2026-12-15)
