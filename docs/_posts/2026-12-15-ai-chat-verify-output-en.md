---
layout: post
title: "Verifying AI chat output — check claims, numbers, quotes and code by type"
description: "This article organizes the procedure for sorting AI chat output into facts, numbers, quotes, code and current information, and matching each against source data or primary documents. It also covers why not to leave verification to the same AI, and how to decide what part to use."
category: ai
translation_key: ai-chat-verify-output
lang: en
permalink: /en/2026/12/15/ai-chat-verify-output/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52176.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%E3%83%8E%E3%83%BC%E3%83%88%E3%83%91%E3%82%BD%E3%82%B3%E3%83%B3%2F"
affiliate_advertiser: "楽天市場"
---

An AI chat answer doesn't show its mistakes as awkward prose. Its grammar is usually correct, it sounds confident, and even its tables look tidy. OpenAI describes hallucination as "plausible but false text." The practical approach is to change how you verify depending on the type of output. Here is how to verify an answer you will use in a work draft or document before you use it.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Verify AI chat output in the order of sorting by type, matching against source data, reconfirming another way, opening sources, and deciding what to use">
<defs><marker id="arr-ai-chat-verify-output" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="75" y="82" text-anchor="middle" fill="#ffffff" font-size="14">1. Sort by type</text>
<path d="M145 75H155" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-chat-verify-output)"/>
<rect x="160" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="225" y="82" text-anchor="middle" fill="#ffffff" font-size="14">2. Match source data</text>
<path d="M295 75H305" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-chat-verify-output)"/>
<rect x="310" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="375" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. Confirm another way</text>
<path d="M445 75H455" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-chat-verify-output)"/>
<rect x="460" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="525" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. Open sources</text>
<path d="M595 75H605" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-chat-verify-output)"/>
<rect x="610" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="675" y="82" text-anchor="middle" fill="#ffffff" font-size="14">5. Decide what to use</text>
</svg>
<figcaption>Don't check everything with the same effort; change the means of checking by type.</figcaption>
</figure>

## The more polished the prose, the less the mistakes stand out

According to OpenAI, language models learn by predicting the next word, so rare proper nouns and dates are more error-prone. It also points out that evaluations measuring only accuracy rate reward guessing over saying "I don't know" when the model doesn't know. Anthropic likewise acknowledges that even the most advanced models produce text that is factually wrong or doesn't match the materials. Whether the prose is natural is not evidence of correctness.

## Sort the output into "types verified differently"

First, split the answer by type. A single answer often mixes facts, numbers, quotes, code, and current information.

| Type of output | Common mistakes | How to check |
| --- | --- | --- |
| Factual claims | Events or people that don't exist | Search for and open primary sources |
| Numbers and totals | Total doesn't match the breakdown, missing rows | Recalculate from source data |
| Quotes and sources | Quotes not in the original, links that won't open | Open the original and match the wording |
| Code and commands | Working but dangerous, outdated style | Read first, then try with limited permissions |
| Current information | Old prices, systems, screen names | Confirm on official pages, with the date |

You don't need to check everything with the same effort. Prioritize what is hard to notice and irreversible. Prioritize text you will publish, numbers involving money or contracts, and code you will run; for brainstorming or paraphrasing, read and judge.

## Don't ask the same AI to "check" it

Even if you ask the same AI "verify this answer," you only get a plausible re-explanation, and the mistake doesn't disappear. Anthropic mentions running the same request multiple times and looking at the inconsistency of the outputs (best-of-N). But that is a clue, not proof of correctness.

Prepare an independent means. Search primary sources, calculate in a spreadsheet, run a small test, or have a person read it. Anthropic also introduces techniques like requiring citations and retracting claims not found in the materials. Still, these methods can reduce hallucination but not eliminate it completely. The more important the decision, the more you check outside the AI.

## Recalculate numbers from the source data

Tables and totals are a typical case where the tidy appearance makes errors hard to notice. Check totals, counts, averages, units, and the period covered against the source data in a spreadsheet. Have the AI output the formula and the rows it's based on, and enter the same formula yourself to see if they match. Trying how the result changes when you change one condition also makes missing rows easier to spot. The procedure is summarized in [having AI check the numbers in a table](/sns-affiliate-loop/en/2026/12/15/iteration-184-ai-check-table-numbers/).

## Open quotes and sources in the original

Even with a source, don't adopt it until you have opened the link yourself. In the opened material, check whether the quote is verbatim and whether the period or population the numbers refer to hasn't been dropped. Links that won't open, or pages whose title doesn't match the content, are not a basis. Making source-checking a habit is covered in detail in [How to make source-checking AI answers a habit](/sns-affiliate-loop/en/2026/12/15/ai-source-verification-habit/).

## Output that involves execution: read first

Understand code and commands before running them. OWASP's Top 10 for LLM applications lists two risks: passing AI output to the next process without validating or sanitizing it (LLM05: Improper Output Handling), and misinformation (LLM09: Misinformation). Check first what the code will delete, send, or install, and try it with a backup and limited permissions. For handling links and attachments, see also [Checks for using AI chat safely](/sns-affiliate-loop/en/2026/12/15/ai-chat-safety-check/).

## Summary

- Don't treat natural, polished prose as evidence of correctness
- Split answers into facts, numbers, quotes, code and current information, and check by type
- Don't ask the same AI to confirm; use search, spreadsheets, execution, or human eyes
- Prioritize what is hard to notice and irreversible, and decide what part to use

Also worth reading: [Verifying AI minutes output — matching summaries, decisions, numbers and speakers against the original](/sns-affiliate-loop/en/2026/12/15/ai-minutes-verify-output/)

## References

- Anthropic "Reduce hallucinations": [Page](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) (checked: 2026-12-15)
- OpenAI "Why language models hallucinate": [Page](https://openai.com/index/why-language-models-hallucinate/) (checked: 2026-12-15)
- OWASP "Top 10 for LLM Applications": [Page](https://genai.owasp.org/llm-top-10/) (checked: 2026-12-15)
