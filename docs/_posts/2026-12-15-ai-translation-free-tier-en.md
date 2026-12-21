---
layout: post
title: "Understanding AI translation free tiers — comparing by character count, features and data handling"
description: "Based on official information from DeepL Free, Google Cloud Translation and Azure Translator: free-tier character counts, available features, how counting differs, how to estimate whether it covers your use, and checking data before pasting."
category: ai
translation_key: ai-translation-free-tier
lang: en
permalink: /en/2026/12/15/ai-translation-free-tier/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52194.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20translation%20free%20tier&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

"Free to use" for AI translation means something completely different depending on the service. Translation tools used from a screen are bounded by monthly characters and features, while APIs are bounded by a monthly free allowance or an hourly cap. Comparing only the numbers makes you miss differences in features and limits. Here, based on what could be confirmed on each company's official pages, we organize how to read a free tier and how to check whether it is enough. This article contains affiliate advertising (product links).

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Check a free tier in the order of character count, available features, data handling, and whether it is enough for your use">
<defs><marker id="arrow-ai-translation-free-tier" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Characters</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-free-tier)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Features</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-free-tier)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. Data handling</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-free-tier)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. Judge by use</text>
</svg>
<figcaption>Don't decide on character count alone; check features and data handling too, in order.</figcaption>
</figure>

## A free tier is set by three things: characters, features, data handling

Look at a free tier separated into three: characters, features, data handling. Characters may be per month or per hour, which changes behavior during long use. Even if text translation works, file translation, glossaries and layout preservation may be on a separate allowance. Since free versions may handle input differently from paid ones, check data handling before character count.

## Tool-type free tiers: DeepL Free

On DeepL's pricing page, the free version is listed as 50,000 characters per month for text translation, file translation once a month up to 5MB per file, one glossary (5 entries per language pair), and saved translations for one item. It is enough for translating text on screen, but not for translating PDFs or Word files every day. The number of file translations is the dividing line for whether the free version is enough.

## API-type free tiers: Google Cloud Translation and Azure Translator

APIs have free allowances too. On Google Cloud Translation's pricing page, both Basic and Advanced are free for the first 500,000 characters per month, applied as a $10 monthly credit. The credit is combined across Basic and Advanced, does not carry over, and does not apply to formatted document translation. On Azure Translator's pricing page, the free F0 tier gives 2 million characters per month (standard translation combined with custom translation training). However, Microsoft Learn's limits page states F0 is 2 million characters per hour and 50,000 characters per request across all target languages combined. APIs are billed once you exceed the free tier, so check card registration and spending limits first.

## The same document can be counted differently

Character counting differs by service too. Google counts in characters (code points) including spaces, and also counts untranslated characters included in the request. Azure counts per target language: translating 3,000 characters into 3 languages counts as 9,000 characters. DeepL is bounded by the monthly total. The same material consumes differently depending on the number of target languages and whether there are spaces, so the numbers cannot be compared directly.

## Estimating whether it is enough for your use

First, count the characters of the documents you often translate with your word processor's character count, and multiply the characters per session by the number of sessions per month. A 10,000-character document five times a month is 50,000 characters total, the same scale as DeepL Free's monthly allowance. File translation also consumes a per-use allowance separate from characters. As you approach a limit, deal with it in this order: split requests into shorter ones, narrow the languages you translate into, then use another service alongside. What to hand to which tool is gathered in [Using AI translation for the right jobs](/sns-affiliate-loop/en/2026/12/15/ai-translation-when-to-use/), and how it differs from the free tier on the AI chat side in [Understanding AI chat free tiers](/sns-affiliate-loop/en/2026/12/15/ai-chat-free-tier/).

## Data handling to check before using a free tier

How your source text is handled is not necessarily the same on free and paid versions. In DeepL's comparison table, the free version lacks the "not used for training" item that paid plans have. For customer names, pre-contract documents or HR information, check your internal rules and privacy policy before pasting, and replace proper nouns if needed. The procedure for checking translations is gathered in [the procedure for reviewing AI translations](/sns-affiliate-loop/en/2026/12/15/ai-translation-review-check/).

## Summary

- Look at a free tier as a set: characters, features, data handling
- DeepL Free is 50,000 characters/month and one file translation/month; APIs are 500,000 characters/month for Google and 2 million for Azure F0
- Character counting differs by service, and consumption changes with target languages and spaces
- Estimate from your document's character count and monthly sessions, and if near the limit, split or use services together
- For confidential documents, check training-use settings and terms before pasting into a free version

## References

- DeepL "Pricing": [Page](https://www.deepl.com/en/pro) (checked: 2026-12-15)
- Google Cloud "Cloud Translation pricing": [Page](https://cloud.google.com/translate/pricing) (checked: 2026-12-15)
- Microsoft Learn "Service limits - Translator": [Page](https://learn.microsoft.com/en-us/azure/ai-services/translator/service-limits) (checked: 2026-12-15)
- Microsoft Azure "Azure Translator in Foundry Tools pricing": [Page](https://azure.microsoft.com/en-us/pricing/details/cognitive-services/translator/) (checked: 2026-12-15)
