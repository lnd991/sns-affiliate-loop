---
layout: post
title: "Finding mistakes in AI images — check count, text, light and meaning, in that order"
description: "A step-by-step check before publishing: wrong fingers or counts, garbled text, contradictions in light and shadow, and details that make no sense, in the order they are easiest to catch."
category: ai
translation_key: ai-image-find-errors
lang: en
permalink: /en/2026/12/15/ai-image-find-errors/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52197.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20image%20find%20errors&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

AI images can look clean at first glance but still hide errors when you look closely: too many fingers, text that is wrong, shadows pointing the wrong way. Official documentation also says that rendering text, consistency and composition control are not yet perfect. Here we organize the order and checklist for finding errors before using an image in remote work or a document. This article contains affiliate advertising (product links).

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Checking AI image errors goes in the order of count and shape, text and numbers, light and perspective, meaning and structure, similarity and provenance">
<defs><marker id="arr-ai-image-find-errors" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="80" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. Count &amp; shape</text>
<path d="M155 75H170" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-image-find-errors)"/>
<rect x="170" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="240" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. Text &amp; numbers</text>
<path d="M315 75H330" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-image-find-errors)"/>
<rect x="330" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="400" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. Light &amp; depth</text>
<path d="M475 75H490" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-image-find-errors)"/>
<rect x="490" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="560" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. Meaning &amp; structure</text>
<path d="M635 75H650" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-image-find-errors)"/>
<rect x="650" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="720" y="82" text-anchor="middle" fill="#ffffff" font-size="15">5. Similarity &amp; origin</text>
</svg>
<figcaption>Errors are easier to handle if you look at the countable things first, not the most conspicuous ones.</figcaption>
</figure>

## First, count numbers and shapes

The first thing to look at is what can be counted. Fingers, limbs, eyes, teeth, buttons, chair legs, cup handles, bicycle wheels — counting them one by one makes errors easy to spot. Also check whether both arms start from the same position, whether a leg disappears partway, and whether a line melts into another object. Shrinking the whole image to view it will not catch these, so zoom in on anything that looks off.

## Compare text and numbers character by character

Compare signs, labels, chart values, dates and units character by character against what you asked for. OpenAI's image generation guide explains that while text rendering has improved, accurate placement and clarity are still a challenge. Numbers break especially often: 1 and 7, 0 and O, 6 and 8, 5 and S get confused. Treat unreadable text as "mood text," and if the meaning must come across, overlay the text outside the image.

## Consistency of light, shadow and depth

Check that the light source and shadow directions match. Confirm whether shadows stretch in two directions despite light coming from a window, whether objects on a desk float, whether feet touch the floor, and whether what appears in a mirror or on water matches the object itself. For depth, check that the sizes of near and far objects, the height of the horizon, and the depth of the same shelf are not contradictory.

## Read meaning and structure

Even something that looks tidy may not work as a tool. Structural errors include scissor blades joined together, a key's groove bending for no reason, a cup handle on the inside. For a diagram explaining steps, re-read the arrow directions, the order of numbers, and whether labels match what they point to. If the background and foreground melt into the same color, treat that as an error too, since the information no longer comes across.

## Organize in a table

| Error type | How to find it | Common appearance |
| --- | --- | --- |
| Count | Count fingers, limbs, legs, buttons | Too many fingers, three legs |
| Text | Compare character by character with the prompt | Swapped digits, missing letters |
| Light | Compare light source and shadow direction | Shadows in two directions, floating objects |
| Structure | Put the tool's mechanism into words | Blades or handles that do not connect |
| Context | Read the steps, numbers and labels | Reversed arrows, misplaced labels |

## Check look-alikes and provenance

Separately from errors, check whether the image resembles a real logo, product or person. Also, whether an image is AI-generated cannot always be judged from its content. Google's SynthID embeds an invisible watermark in AI-generated content so it can be detected, and is said to be applied to images generated by Gemini as well. The presence of a watermark is a clue to whether an image is AI-generated, and should be treated separately from whether the image has errors.

## Summary

- Looking in the order count → text → light → meaning → similarity reduces misses
- Zoom in and compare text and numbers character by character
- Do not hide unfixable errors with edits; regenerate or switch to a diagramming tool

Also worth reading: [AI image generation work checklist](/sns-affiliate-loop/en/2026/12/13/ai-image-generation-work-checklist/), [Using AI image generation for the right jobs](/sns-affiliate-loop/en/2026/12/15/ai-image-when-to-use/), [Tips for directing composition in AI image generation](/sns-affiliate-loop/en/2026/12/15/iteration-180-ai-image-composition/), [Verifying AI image output — checking purpose, text, shape, instructions and provenance](/sns-affiliate-loop/en/2026/12/15/ai-image-verify-output/), [Finding mistakes in AI translation — priority-checking reversals, omissions and numbers against the original](/sns-affiliate-loop/en/2026/12/15/ai-translation-find-errors/), [Finding mistakes in AI chat — a procedure for doubting plausible answers](/sns-affiliate-loop/en/2026/12/15/ai-chat-find-errors/)

## References

- OpenAI "Image generation": [Page](https://platform.openai.com/docs/guides/image-generation) (checked: 2026-12-15)
- Google "Nano Banana image generation": [Page](https://ai.google.dev/gemini-api/docs/image-generation) (checked: 2026-12-15)
- Google DeepMind "SynthID": [Page](https://deepmind.google/technologies/synthid/) (checked: 2026-12-15)
