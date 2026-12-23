---
layout: post
title: "Tips for specifying composition in AI image generation — putting the subject, placement and ratio into words"
description: "When AI image generation does not give you the composition you want, here is how to think about specifying, in order, the subject's size, placement, aspect ratio, viewpoint and the elements you want to keep."
category: ai
translation_key: iteration-180-ai-image-composition
lang: en
permalink: /en/2026/12/15/iteration-180-ai-image-composition/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51036.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20image%20composition&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When AI image generation gives you "the subject is not where I expected" or "it gets lost in the background", the cause is not necessarily the model's limits. What official documentation consistently recommends is to write the composition not as mood words but as concrete information: subject, placement, ratio, viewpoint. For people who use images at work or in documents, here is the order in which to specify them. This article contains affiliate advertising (product links).

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="For specifying composition, proceed in order: use and ratio, subject and placement, viewpoint and light, then fixing">
<defs><marker id="arr180" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="150" height="60" rx="10" fill="#312e81"/>
<text x="85" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. Use and ratio</text>
<path d="M165 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr180)"/>
<rect x="215" y="45" width="150" height="60" rx="10" fill="#312e81"/>
<text x="290" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. Subject, placement</text>
<path d="M370 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr180)"/>
<rect x="420" y="45" width="150" height="60" rx="10" fill="#312e81"/>
<text x="495" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. Viewpoint, light</text>
<path d="M575 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr180)"/>
<rect x="625" y="45" width="150" height="60" rx="10" fill="#312e81"/>
<text x="700" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. Fix one at a time</text>
</svg>
<figcaption>Decide the ratio first, then write the subject and placement, adjust the viewpoint last, and fix with one change at a time.</figcaption>
</figure>

## Write the composition as subject, placement and ratio

OpenAI's image generation prompt guide recommends first deciding what image you need, then describing the subject, composition, style and constraints. For complex requests, adding headings such as "scene, subject, details, constraints" makes them easier to read.

| Element | What to write concretely | Example |
| --- | --- | --- |
| Subject | What, and how large on the canvas | A laptop in the center of a desk, about a third of the frame |
| Placement | What goes where | Person toward the right, window at the back left |
| Ratio | The output aspect ratio | Wide 16:9 |
| Viewpoint | Height, distance, lens | Eye level, a 50mm-equivalent close-up |
| Constraints | What you do not want | No extra text or logos |

## Decide the aspect ratio first

Before thinking about composition, decide the output aspect ratio. Google Cloud's Imagen guide describes five: square (1:1, the default), 4:3, 3:4, 16:9 and 9:16. Midjourney uses `--ar` and the OpenAI API uses `size` (such as 1024x1024, 1536x1024, 1024x1536). Custom sizes must be multiples of 16 in both dimensions, with a ratio from 1:3 to 3:1.

Changing the ratio changes what fits. If you force a wide composition into a portrait frame, elements get cut off at the edges or the subject becomes small. Where you specify it differs by tool, so check first.

## Use camera words as hints for how it should look

Words like "overhead", "low angle" or "macro lens" help convey the composition. The Imagen guide organizes camera distance (close-up, pulled back), position (overhead, from below), lens (35mm, 50mm, fisheye, wide-angle, macro) and lighting as items.

However, OpenAI's guide treats camera specifications as hints for how it should look, not a guarantee of exact physical simulation. Rather than numbers, it is easier to work with whether it is close or pulled back, high or low.

## Specify the subject's orientation, gaze, hands and feet

When placing a person or object, write not only the position but the size relationship, the gaze, and how they interact with things. In OpenAI's guide examples, poses and actions are made concrete, such as "full body, down to the feet", "looking down at an open book", "holding the handle naturally".

"Coffee on the table" alone does not fix the cup's size or orientation. Adding "a white cup on the table in front, handle on the right, an open notebook behind" reduces the ambiguity of the placement.

## Fix one thing at a time, and write what to keep

Do not try to get the result right in one shot; use the previous image as input and refine it repeatedly. OpenAI's guide recommends asking for only one change at a time and rewriting the details you want to keep each time. List the elements to keep, such as the person's face, the placement and the lighting, and make it clear that "only X changes".

For elements you want to avoid, the trick is to write the unwanted thing plainly rather than as a negative command. The Imagen guide recommends straightforward descriptions like "wall, picture frame", and explains to avoid imperative phrasing like "no wall" or "don't show a wall".

## What to review when it still falls apart

OpenAI's guide notes as model limits that elements are hard to place accurately in layout-sensitive compositions, and that improving the position and legibility of text is still difficult. Reviewing in the following order makes it easier to isolate the problem.

- Whether the ratio and composition contradict each other (not cramming a wide scene into a portrait ratio)
- Whether you are asking for too much (not putting subject, supporting elements, background and text in at once)
- Whether the position words are vague (turn "toward the right" into "the right third of the frame")
- Whether text or logos can be overlaid in post-generation editing

For everyday prompt basics, see [Six things to check before writing a prompt for AI](/sns-affiliate-loop/en/2026/12/12/ai-prompt-basics-checklist/). For check items when generating images at work, see the [AI image generation for work checklist](/sns-affiliate-loop/en/2026/12/13/ai-image-generation-work-checklist/); for rights and safety, see the [safety checklist before making images with AI](/sns-affiliate-loop/en/2026/12/12/ai-image-generation-safety-checklist/).

## Summary

- Write the composition split into subject, placement, ratio, viewpoint and constraints
- Decide the aspect ratio first, and make the composition consistent with what fits
- When fixing, change one thing at a time and state the elements you want to keep

## References

- OpenAI: "Image prompting": [Page](https://developers.openai.com/api/docs/guides/image-prompting) (checked: 2026-12-15)
- Google Cloud: "Imagen prompt guide": [Page](https://cloud.google.com/vertex-ai/generative-ai/docs/image/img-gen-prompt-guide) (checked: 2026-12-15)
- Midjourney: "Parameter List": [Page](https://docs.midjourney.com/hc/en-us/articles/32859204029709-Parameters) (checked: 2026-12-15)
- OpenAI: "Image generation": [Page](https://platform.openai.com/docs/guides/image-generation) (checked: 2026-12-15)
