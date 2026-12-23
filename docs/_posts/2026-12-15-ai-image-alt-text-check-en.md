---
layout: post
title: "Checks when having AI write image descriptions"
description: "When having AI write image descriptions, this article organizes the procedure for checking what the image should convey, elements that must not be omitted, whether information not in the image was added, and length and expression."
category: ai
translation_key: ai-image-alt-text-check
lang: en
permalink: /en/2026/12/15/ai-image-alt-text-check/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-54042.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%E3%83%A2%E3%83%8B%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

When having AI write image descriptions, what matters more than polished prose is checking "is any important information missing?" and "does it claim things that aren't in the image?" Microsoft's accessibility help also describes ways to convey image and audio information in text. Proceed in the order: purpose → generate → match → adjust.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Checks for AI-written image descriptions proceed in the order of purpose, important information, added information, and length">
<defs><marker id="arr54042" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. What to convey</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54042)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Missing parts</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54042)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Invented additions</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54042)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Length & wording</text>
</svg>
<figcaption>Checking in the order what to convey → omissions → invented additions → length helps you notice missing important information.</figcaption>
</figure>

## Decide what the image should convey first

First, narrow to one or two points the image should convey. For a chart image, "which figure is largest," for a work photo, "which part of which device." YouTube help explains that audio descriptions are meant to convey what is happening on screen. A description's purpose is likewise for viewers to grasp the content from that information.

Once what to convey is decided, you can check after generation whether anything is missing.

## Check for missing important information

Compare the generated description with the image and check whether important elements such as the number of people, proper nouns, figures, and places are included. AI tends to prioritize prominent elements and drop small text or numbers at the edges. If information that should be conveyed is missing, add it specifically to the instruction, like "include the figure for XX too."

## Check for added information not in the image

Conversely, check whether information that can't be known from the image has been invented. People's names or occupations, place names, guesses at intent cannot be judged from the image alone. NIST's AI risk management thinking also emphasizes evaluating the validity of output. Match against the source image, and delete unsupported parts.

## Match length and expression to the setting

| Situation | What tends to happen | What to check |
| --- | --- | --- |
| An important figure is missing | Small text gets dropped | Instruct it to include figures and proper nouns |
| A person's name not in the image appears | It fills in by guessing | Delete unsupported parts |
| The same explanation repeats | It becomes verbose | Combine into one sentence |
| Emotion is heavily guessed | Subjectivity gets mixed in | Go back to fact-only expression |

The length of the description changes with where it's placed. For alt text, keep it short; for commentary in an article, a bit longer is fine. In either case, separating fact from guess is important.

## Summary

- Before generating, narrow to one or two points the image should convey
- After generation, match omissions of people counts, proper nouns, figures against the image
- Delete unsupported additions such as names or guessed intent not in the image
- Fit length and expression to the setting, and keep to facts as the baseline

For fixing text, see also the [AI writing revision check](/sns-affiliate-loop/en/2026/12/13/ai-writing-revision-checklist/), and for confirming sources, [The habit of verifying AI sources](/sns-affiliate-loop/en/2026/12/15/ai-source-verification-habit/).

## References

- Microsoft Support "Accessibility help & learning": [Page](https://support.microsoft.com/en-us/accessibility) (checked: 2026-12-15)
- YouTube Help "Add audio descriptions": [Page](https://support.google.com/youtube/answer/16166822) (checked: 2026-12-15)
- NIST "AI Risk Management Framework": [Page](https://www.nist.gov/itl/ai-risk-management-framework) (checked: 2026-12-15)
