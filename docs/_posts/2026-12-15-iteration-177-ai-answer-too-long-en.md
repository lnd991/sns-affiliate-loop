---
layout: post
title: "How to ask when an AI answer is too long"
description: "When AI chat answers are long: specify length, format and what to keep up front, then trim the reply with follow-up instructions, and back off if it gets too short."
category: ai
translation_key: iteration-177-ai-answer-too-long
lang: en
permalink: /en/2026/12/15/iteration-177-ai-answer-too-long/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51033.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%E3%83%8E%E3%83%BC%E3%83%88%E3%83%91%E3%82%BD%E3%82%B3%E3%83%B3%2F"
affiliate_advertiser: "楽天市場"
---

When an AI chat answer is too long, before skimming it, tell it "what you want kept" and it usually gets shorter in one go. Length is often decided not by the AI's personality but by missing instructions. Official guides from OpenAI, Google and Anthropic also recommend specifying the output format and constraints concretely. Here we separate asking for brevity up front from trimming a reply you already got.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="For long answers, specify length, format and what to keep to make them shorter">
<defs><marker id="arr177" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Request</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr177)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Long answer</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr177)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Add conditions</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr177)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Short answer</text>
</svg>
<figcaption>Specifying length, format and what to keep brings the answer close to just what you need.</figcaption>
</figure>

## Long answers often come from missing instructions

When trying to explain carefully, AI tends to add preamble, background, exceptions and a summary. Especially with broad requests like "tell me about X," it tries to cover the whole picture and gets long. Conversely, if you decide "one sentence" or "three bullets," the AI selects information to fit that frame. Prompt basics are also organized in [Six things to check before writing an AI prompt](/sns-affiliate-loop/en/2026/12/12/ai-prompt-basics-checklist/).

## Put the length in the first sentence

The most effective is writing the length at the start of the request. A length instruction doesn't necessarily work the same on every model, but the more concrete it is, the clearer the intent.

- "One sentence for the conclusion. Then one reason on the next line."
- "Three bullets, one line each."
- "Within 200 characters. No preamble."
- "As a table, up to three rows."

Numbers rather than "short" make it easier to share how much to cut. There's no guarantee it follows the count exactly, so check at the end yourself.

## Deciding the format makes trimming easier

Specify the shape along with the length.

| What you want | Example request |
| --- | --- |
| Conclusion | "One sentence starting with the conclusion. Then one line of grounds." |
| Steps | "3–5 steps. Start each with a verb." |
| Comparison | "A table. Rows are three candidates, columns are cost, effort, cautions." |
| Email text | "Within 150 characters. No greeting, ready to send as-is." |
| Review | "Quote the relevant part of the original, then comment in one line." |

Specifying tables or bullets makes it harder for the AI to repeat the same content in prose.

## Decide what to keep first

Shortening can drop important conditions. List up front what you don't want cut.

- Numbers, deadlines, amounts, proper nouns
- Exceptions and conditions ("only when ...")
- Grounds needed for a decision
- Unknown points ("if you're not sure, write 'unconfirmed'")

Asking "keep these four" together with "be short" reduces the side effects of shortening.

## Trimming the answer you got

For an already long answer, ask for more like this:

- "Summarize this answer in three lines. Don't add new information."
- "Remove the repetition."
- "Drop the preamble and closing greeting; rewrite starting from the conclusion."
- "Keep only the final summary."

Anthropic's guide says conveying the desired form ("write it in the form of ...") tends to work better than "don't do ...". Instead of "don't ramble," specify "start from the conclusion, in plain text." For summarizing long documents, [Checklist for summarizing long documents with AI](/sns-affiliate-loop/en/2026/12/13/ai-document-summary-checklist/) is also useful.

## When it got too short, step back one level

When a short answer isn't enough to decide, ask for just the missing part rather than reverting to full length.

- "Add one line of reason for each."
- "Supplement only the numbers and deadlines."
- "Compare the opposite option in one line too."

Asking it to redo everything at once makes it long again. Name the missing viewpoint.

## A template you can use as-is

```text
Purpose: (what decision this is for)
Keep: numbers, deadlines, exceptions, grounds
Length: within 3 lines
Format: bullet points
Don't write: preamble, repeated summaries, general explanation
Unknowns: mark as "unconfirmed"
```

If you reuse the same instruction, saving it as a template (as in the [checklist for managing and reusing prompts](/sns-affiliate-loop/en/2026/12/13/ai-prompt-library-checklist/)) reduces rewriting each time.

## Summary

- Specify length with numbers and format rather than "short"
- Decide what to keep (numbers, deadlines, exceptions) first
- Trim a reply in stages: "summarize," "remove repetition"
- If too short, name just the missing viewpoint and ask for it

## References

- OpenAI "Prompt engineering": [Page](https://platform.openai.com/docs/guides/prompt-engineering) (checked: 2026-12-15)
- Google "Prompt design strategies": [Page](https://ai.google.dev/gemini-api/docs/prompting-strategies) (checked: 2026-12-15)
- Anthropic "Prompting best practices": [Page](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) (checked: 2026-12-15)
