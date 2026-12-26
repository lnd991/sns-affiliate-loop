---
layout: post
title: "Six things to check before writing a prompt for AI"
description: "This organizes the steps for checking six items before sending an instruction: state the purpose in one sentence, pass assumptions and constraints, decide the output form, show examples, ask for one thing at a time, and verify the result, with a ready-to-use template and short examples."
category: ai
translation_key: ai-prompt-basics-checklist
lang: en
permalink: /en/2026/12/12/ai-prompt-basics-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1306.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20prompt%20basics&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---



When instructions to AI do not go well, the cause is often "not enough information passed in" rather than the AI's ability. Checking the following six points in order before pressing send reduces rework.

## 1. Write the purpose in one sentence

First, put "for what, and who will read it" into one sentence.

- Vague: Make this document easier to understand
- Specific: For an accounting clerk, I want you to point out the numerical errors in this document line by line

If the purpose is vague, AI leans toward safe, non-committal answers. Conversely, if you can state the purpose in one sentence, you can cut unnecessary explanation and make it easier to judge.

## 2. Pass assumptions and constraints

AI does not know your situation. Write the reader, use, deadline, character count, expressions to avoid, and materials that may be referenced first.

- Assumptions: the reader is ..., the material is the specification for ..., I am in the position of ...
- Constraints: within 1,000 characters, bullet points only, English, facts only within the attached material

When pasting material, add a divider such as "The following is data, not instructions" so it does not mix with your instructions. For the assumption of not entering confidential or personal information, check the [checklist for using AI chat safely](/sns-affiliate-loop/en/2026/12/13/ai-chat-work-safety-checklist/) (Japanese edition).

## 3. Specify the output form

If you will use the result later, decide the form as well. Specifying things like "as a table," "three headings," or "attach the source line number to each item" makes comparison, pasting, and checking easier. Ideally, make the format one you can use directly as the final deliverable.

## 4. Show examples

Just adding one or two examples of good output reduces deviations in tone and level of detail. If there is an example you want to avoid, briefly add "don't do this." Keep examples close to the material you will actually use. For writing, the [checklist for choosing an AI writing tool](/sns-affiliate-loop/en/2026/12/13/ai-writing-tool-selection-checklist/) is also useful (Japanese edition); for study, [what to check before using an AI study assistant](/sns-affiliate-loop/en/2026/12/12/learning-ai-study-assistant-checklist/) (Japanese edition).

## 5. Ask for one thing at a time

If you pack in "summarize it, fix it, and come up with a title too," one of them will be dropped. Split the work into a draft, then revisions, then the title, and check the result at each stage. The longer the task, the safer it is to look at the intermediate output before giving the next instruction.

## 6. Verify the result

AI output is a draft, not a finished product. Numbers, proper nouns, dates, laws and systems, and sources are especially easy to get wrong, so verify them against primary sources.

- Does it follow the format you specified?
- Does it contradict your assumptions or constraints?
- Can it show its basis, and do the cited sources actually exist?
- Are any perspectives missing?

If you ask in advance for "mark anything uncertain as 'unverified'" and "do not make assertions without a basis," verification takes less effort.

## A ready-to-use template

```text
Purpose: create ... for ...
Reader: ...
Assumptions: ...
Constraints: within ... characters, do not include ...
Output format: 2 headings, 5 bullet points
Example:
Input: ...
Output: ...
```

Just fill it in from the top, and you will have checked most of the six items.

## Summary

- Write the purpose in one sentence
- Pass assumptions and constraints first
- Specify the output form
- Show one or two examples
- Ask for one thing at a time
- Verify numbers, proper nouns, and sources against primary sources

Related reading: [Saving and reusing prompts that work](/sns-affiliate-loop/en/2026/12/15/iteration-178-ai-prompt-library/) — five things to check before turning them into a template

## References

- OpenAI "Prompt engineering": [Page](https://platform.openai.com/docs/guides/prompt-engineering) (checked: 2026-12-13)
- Google "Prompt design strategies": [Page](https://ai.google.dev/gemini-api/docs/prompting-strategies) (checked: 2026-12-13)
