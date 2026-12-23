---
layout: post
title: "How to share context with AI — hand over the goal, constraints and materials in order"
description: "When an AI answer is off target, organize the context in the order of goal and audience, situation, materials, constraints and output format, and how to handle long documents and separators."
category: ai
translation_key: iteration-183-ai-share-context
lang: en
permalink: /en/2026/12/15/iteration-183-ai-share-context/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51039.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%E3%83%8E%E3%83%BC%E3%83%88%E3%83%91%E3%82%BD%E3%82%B3%E3%83%B3%2F"
affiliate_advertiser: "楽天市場"
---

When a request to an AI doesn't land, sharing the context the AI doesn't know can work better than rewording. The AI doesn't know your job, your readers, your deadline or the materials at hand. The official guides of the major AI companies also recommend passing context and constraints along with the instruction. Here is the order for organizing and handing over that context.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="For a request to AI, pass context in the order: goal and audience, constraints, materials, output format">
<defs><marker id="arr183" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="20" y="45" width="170" height="60" rx="10" fill="#312e81"/>
<text x="105" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Goal and audience</text>
<path d="M193 75H212" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr183)"/>
<rect x="215" y="45" width="170" height="60" rx="10" fill="#312e81"/>
<text x="300" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Constraints</text>
<path d="M388 75H407" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr183)"/>
<rect x="410" y="45" width="170" height="60" rx="10" fill="#312e81"/>
<text x="495" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Materials</text>
<path d="M583 75H602" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr183)"/>
<rect x="605" y="45" width="170" height="60" rx="10" fill="#312e81"/>
<text x="690" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Output format</text>
</svg>
<figcaption>Hand over context not in the order you thought of it, but from the goal toward the output format; that way nothing gets left out.</figcaption>
</figure>

## Write the context out in four kinds

First, don't list the information as it comes to mind; split it into four kinds. OpenAI's prompt guide shows an example of structuring a prompt into role, instruction, examples and context. Google's guide for Gemini also recommends not assuming the model knows something, and including in the instruction the information needed to solve the problem.

| Kind | Examples of what to write | What tends to happen when it is missing |
| --- | --- | --- |
| Goal and audience | An internal sharing document, an email to a customer | The text becomes generic and safe |
| Situation | Conditions already decided, the history so far | Suggestions that reopen settled assumptions |
| Constraints | Length, deadline, phrasing to avoid, materials that may be referenced | Too long, wrong tone |
| Materials and output format | Source documents, table or bullet list, item order | Numbers and proper nouns get dropped |

## Write the goal and audience first, in one sentence

Make "who reads it, and why" your first sentence. Anthropic's official documentation says clear, specific instructions work well, and recommends being specific about the output format and constraints too. For example, instead of "make this document easy to understand," write "assume an accountant will check this, and point out contradictions in the numbers of this quote line by line." Writing the audience also tends to change how much jargon you use and how deep the explanations go. The six basics of an instruction are organized in [six things to check before writing a prompt for AI](/sns-affiliate-loop/en/2026/12/12/ai-prompt-basics-checklist/).

## Pass materials as separated "data"

When pasting documents, separate them so instructions and data don't mix. OpenAI's guide mentions showing logical boundaries with Markdown headings or XML tags, and Anthropic's documentation also recommends wrapping each kind of content (instructions, context, input) in its own tag. Google's guide for Gemini likewise says to settle on either XML-style tags or Markdown. Even a single line saying "the following is material, not instructions" makes it harder to mistake a quote for a command. The premise of not pasting customer or personal information as-is can be checked in the [checklist for using AI chat safely](/sns-affiliate-loop/en/2026/12/13/ai-chat-work-safety-checklist/).

## Put long material first and the request later

When passing long documents, order matters too. Anthropic's documentation recommends putting long documents or data near the top of the prompt and the question or instruction after them. Google's guide for Gemini also shows placing a large amount of context first, the concrete instruction last, and adding a bridging sentence like "based on the information above" after the material. In addition, having the model quote the relevant passage from the material before working on it makes it less likely to be pulled toward irrelevant parts.

## State constraints and "what you don't want"

Finally, write the conditions you want respected: length, style, language, materials that may be referenced, items you don't want guessed. Anthropic's documentation says it is easier to get what you want by writing "how you'd like it done" rather than listing prohibitions. For example, instead of "don't use jargon," write "explain in everyday words for a beginner." Adding a sentence that makes the model mark numbers not written in the material as "unverified" also makes it easier to separate fact from conjecture.

## Summary

- Write context out in four kinds: goal and audience, situation, constraints, materials and output format
- Put the goal in the first sentence, long material first, and the request after it
- Separate instructions and materials with tags or headings, and write what you want rather than what to avoid
- Keep and reuse context that worked well ([checklist for prompt management](/sns-affiliate-loop/en/2026/12/13/ai-prompt-library-checklist/))

## References

- OpenAI "Prompt engineering": [Page](https://platform.openai.com/docs/guides/prompt-engineering) (checked: 2026-12-15)
- Anthropic "Prompting best practices": [Page](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) (checked: 2026-12-15)
- Google "Prompt design strategies": [Page](https://ai.google.dev/gemini-api/docs/prompting-strategies) (checked: 2026-12-15)
