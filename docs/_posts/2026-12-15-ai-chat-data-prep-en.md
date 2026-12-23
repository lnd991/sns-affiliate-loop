---
layout: post
title: "Preparing data to hand to AI chat — narrow the purpose, remove, format"
description: "Before handing materials to AI chat, this article organizes the procedure: narrow the purpose to one, remove personal and unnecessary information, align the shape with tables and headings, and separate the instruction from the data."
category: ai
translation_key: ai-chat-data-prep
lang: en
permalink: /en/2026/12/15/ai-chat-data-prep/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52186.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%83%8E%E3%83%BC%E3%83%88%E3%83%91%E3%82%BD%E3%82%B3%E3%83%B3&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Pasting materials as-is and asking "summarize this" not only sends the answer off track but also sends information you didn't need to share. Preparing data for AI chat in the order of narrowing what you want to ask, then removing, aligning, and separating makes the answer easier to check. Here is the procedure to review before sending.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Preparing data for AI chat proceeds in the order of narrowing the purpose, removing, aligning, and separating">
<defs><marker id="arr-ai-chat-data-prep" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Narrow purpose</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-chat-data-prep)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Remove</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-chat-data-prep)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Align</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-chat-data-prep)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Separate</text>
</svg>
<figcaption>Deciding the purpose first, then moving on to removing, aligning and separating, reduces rework.</figcaption>
</figure>

## First narrow the purpose to one

Start by writing in one sentence "what I want out of this data." Whether it is a summary, a comparison, conversion into a table, pointing out errors, or polishing prose, the information you need and the output shape change. When there is more than one purpose, separating the conversations instead of packing them into one makes results easier to compare. Decide the output format (bullets, table, prose with headings) and the rough length at this stage too.

## Check the contents before handing it over

Before attaching a file or note, go through the contents from the top. Look for names, addresses, contact details, account or card numbers, customer names, pre-release sales figures. The Personal Information Protection Commission, in its advisory on using generative AI services, calls for attention to how input information is handled. Details of how to remove such data can be checked in the [checklist for anonymizing data before handing it to AI](/sns-affiliate-loop/en/2026/12/13/ai-data-anonymization-checklist/). Look not only at the body text but also at file names, authors, comments, revision history, and hidden rows or columns.

## Align the format for readability

Write information with the same meaning in the same way. Unify dates as either "2026-12-15" or "December 15, 2026", give amounts a unit, and put only one meaning per row in a table. Write blanks explicitly as "none" so 0 and no entry don't mix. Adding headings and grouping by topic makes it easier for both AI and people to follow what is being referred to. For long text, simply keeping paragraphs short reduces misreading.

## Separate the instruction from the data

Keep requests and materials apart, not mixed. Anthropic's documentation recommends enclosing instructions, context, and input in XML tags. Google's guide for Gemini also says to delimit with either XML-style tags or Markdown headings, consistently. The shared advice also includes putting long materials first and questions or instructions last. Having it quote the relevant part of the material before doing the work makes it less likely to be pulled toward unrelated parts. For how to hand over assumptions, the [guide on asking AI to share context](/sns-affiliate-loop/en/2026/12/15/iteration-183-ai-share-context/) is also useful.

## Keep sources and assumptions together

Attach where the information came from to the data you hand over: the original file name, the date obtained, the period covered, aggregation conditions, figures not yet confirmed. Since AI answers may fill in things not in the material you gave, match numbers and proper nouns against the original. Checks before sharing a conversation or citing it in materials are summarized in [Checks before sharing an AI conversation](/sns-affiliate-loop/en/2026/12/15/ai-chat-sharing-check/).

## Common failures and how to fix them

| Common way of handing over | What tends to happen | How to fix |
| --- | --- | --- |
| Pasting all the material as-is | It gets pulled toward unrelated parts | Narrow to the chapters relevant to the purpose |
| Instructions and material mixed | It mistakes the material for commands | Separate with tags or headings |
| Leaving blanks in a table | 0 and no entry get mixed up | Write "none" |
| Not writing the source | Unverifiable numbers remain | Attach the file name and date |

## Summary

- Narrow the purpose and output format to one first
- Remove personal and internal information, and check the file's accompanying metadata
- Align how dates, units and blanks are written
- Separate instruction and material with tags or headings, and put long material first
- Keep sources and unconfirmed points, and match answers against the original material

## References

- Personal Information Protection Commission "Advisory on the use of generative AI services": [Page](https://www.ppc.go.jp/news/careful_information/230602_AI_utilize_alert/) (checked: 2026-12-15)
- Anthropic "Prompting best practices": [Page](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) (checked: 2026-12-15)
- Google "Prompt design strategies": [Page](https://ai.google.dev/gemini-api/docs/prompting-strategies) (checked: 2026-12-15)
