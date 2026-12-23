---
layout: post
title: "Verifying AI image output — checking purpose, text, shape, instructions and provenance in order"
description: "A procedure for verifying AI image output in order: criteria from the purpose, text and numbers, consistency of counts and shapes, matching against the instructions, edge details, and provenance records."
category: ai
translation_key: ai-image-verify-output
lang: en
permalink: /en/2026/12/15/ai-image-verify-output/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52177.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20image%20verify%20output&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

An image made with AI may look tidy at a glance yet have broken text or the wrong number of fingers or objects. If you use it in a document or blog, you need to judge it not by "does it look nice" but by "does it correctly show what I want to convey." Here is a top-to-bottom procedure for checking an image made in remote work or a side job before publishing or delivering it. This article contains affiliate advertising (product links).

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Verifying an AI image goes in the order of purpose and criteria, text and numbers, shape and physics, matching against instructions, provenance and records">
<defs><marker id="arr-ai-image-verify-output" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="80" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. Purpose &amp; criteria</text>
<path d="M152 75H163" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-image-verify-output)"/>
<rect x="165" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="235" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. Text &amp; numbers</text>
<path d="M307 75H318" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-image-verify-output)"/>
<rect x="320" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="390" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. Shape &amp; physics</text>
<path d="M462 75H473" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-image-verify-output)"/>
<rect x="475" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="545" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. Match instructions</text>
<path d="M617 75H628" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-image-verify-output)"/>
<rect x="630" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="700" y="82" text-anchor="middle" fill="#ffffff" font-size="15">5. Provenance &amp; records</text>
</svg>
<figcaption>If you find a problem at one stage, don't move on to the next: regenerate or fix it first.</figcaption>
</figure>

## Decide what the image should convey first

Make the criteria before you look at the image. For "a cute illustration," matching the impression is enough; for "a diagram showing three steps," you need to check that the number, order and labels of elements are correct. Writing the purpose and pass conditions in one line keeps later checks from wandering. How to decide what kind of image to use AI for is covered in [Using AI image generation for the right jobs](/sns-affiliate-loop/en/2026/12/15/ai-image-when-to-use/).

## Read text and numbers one at a time

Text inside an image is one of the parts AI gets wrong most often. Google Cloud's Imagen prompt guide explains that text in an image is best kept to 25 characters or fewer, and that even when you specify placement, results vary. For titles, units, dates, names and model numbers, zoom in and read the image character by character, checking against the original draft. If anything is doubtful, do not try to fix it in the image; putting the text outside the image and overlaying it is more reliable.

## Check counts, shapes and physics

Next, check what can be counted and what is physically possible. The number of fingers, chair legs, windows, repeated patterns, shadow directions, light reflected in a cup, where an object touches a desk. It may look natural at first, but on closer look there are only three legs, or the shadow points opposite the light source. When counting, following each item with your finger while hiding parts of the image reduces misses.

## Match against the instructions

Put the original prompt beside the finished image and check whether the specified elements remain. OpenAI's image generation guide also explains that changing the complexity setting changes how text and layout come out while sometimes adding unintended changes, and recommends comparing results by use. Go through the table below from the top.

| Check | What to look at | Common breakdown |
| --- | --- | --- |
| Subject | What is central, is the size appropriate | Buried in the background, the wrong thing becomes the subject |
| Layout | Is it the specified spatial relationship | Left and right swapped, unnatural overlap |
| Ratio | Is the aspect ratio right for the use | Wrong output size, composition cut off |
| Text | Spelling, numbers, units | Typos, missing digits, unreadable symbols |
| Constraints | Is anything there that should not be | Extra logos, watermarks, people |

## Zoom in on the edges and details

Even if the whole image looks fine, the edges or background may still be unnatural. Zoom in on the four corners and edges to look for broken lines, melted-looking boundaries, meaningless patterns and failing repetition. Do not judge from a thumbnail view only; check how it looks at the size you will actually use. A flaw that is invisible in a thumbnail can stand out when used large.

## Keep provenance and records

Finally, keep a record of how the image was made. C2PA's Content Credentials is a standard for showing a piece of content's origin and edit history, and on supported tools the information is embedded in the image. Google's SynthID embeds an invisible watermark at generation time and is described as designed to survive modifications such as cropping and compression. However, some images carry no information, or lose it along the way. The absence of a watermark is not evidence that an image is not AI-generated, so note the prompt, model name, date and any edits yourself. For checks before publishing, [Using AI image generation safely](/sns-affiliate-loop/en/2026/12/15/ai-image-safety-check/), and for specifying composition, [tips on directing composition in AI image generation](/sns-affiliate-loop/en/2026/12/15/iteration-180-ai-image-composition/) are also useful.

## Summary

- Decide pass conditions from the purpose before looking at the image
- Zoom in and check text, numbers and countable shapes one by one
- Treat matching the instructions, checking edge oddities and recording provenance as one set

Also worth reading: [Finding mistakes in AI images — checking count, text, light and meaning in order](/sns-affiliate-loop/en/2026/12/15/ai-image-find-errors/), [Verifying AI coding output — steps to check "works," "correct" and "safe" separately](/sns-affiliate-loop/en/2026/12/15/ai-coding-verify-output/), [Verifying AI translation output — an evaluation procedure starting from pass criteria and error categories](/sns-affiliate-loop/en/2026/12/15/ai-translation-verify-output/)

## References

- OpenAI "Image generation": [Page](https://platform.openai.com/docs/guides/image-generation) (checked: 2026-12-15)
- Google Cloud "Imagen on Vertex AI prompt guide": [Page](https://cloud.google.com/vertex-ai/generative-ai/docs/image/img-gen-prompt-guide) (checked: 2026-12-15)
- C2PA "Coalition for Content Provenance and Authenticity": [Page](https://c2pa.org/) (checked: 2026-12-15)
- Google DeepMind "SynthID": [Page](https://deepmind.google/technologies/synthid/) (checked: 2026-12-15)
