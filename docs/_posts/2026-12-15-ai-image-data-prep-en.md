---
layout: post
title: "Organizing data before AI image generation — assets, format, rights and records, in that order"
description: "Before handing reference images or assets to AI image generation: deciding the purpose and output format, separating assets by role, unifying file formats and sizes, checking rights and personal information, and keeping generation records."
category: ai
translation_key: ai-image-data-prep
lang: en
permalink: /en/2026/12/15/ai-image-data-prep/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52187.svg
affiliate: true
affiliate_link: "https://af.moshimo.com/af/c/click?a_id=5987843&p_id=54&pc_id=54&pl_id=616&url=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%E3%83%A2%E3%83%8B%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

AI image generation is not just about handing over a prompt. More and more, you feed in assets you already have: editing an existing photo, or combining reference images of a person or product. When asset names and formats are inconsistent, you lose track of which image plays which role, and redos multiply. Here is a procedure for organizing data into four parts before you pass it in: "purpose and output, asset roles, format and size, rights and records." This article contains affiliate advertising (product links).

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Organizing data for image generation proceeds in the order of purpose and output, asset roles, format and size, rights and records">
<defs><marker id="arraidataprep" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Purpose &amp; output</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arraidataprep)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Asset roles</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arraidataprep)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Format &amp; size</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arraidataprep)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Rights &amp; records</text>
</svg>
<figcaption>Decide the purpose, then choose assets, fix the format, and treat checking rights and keeping records as one set.</figcaption>
</figure>

## Decide the purpose and output format first

First, decide what the image is for. A blog eyecatch, an illustration for a document, an SNS post and a product cutout each need a different aspect ratio and resolution. OpenAI's image generation guide lists output sizes such as 1024x1024 (square), 1536x1024 (landscape) and 1024x1536 (portrait); custom sizes must be multiples of 16 in both dimensions, with ratios from 1:3 to 3:1. Google Cloud's Imagen guide also sets out the 1:1, 4:3, 3:4, 16:9 and 9:16 ratios. If you need transparency, choose PNG or WebP. How to decide what kind of image to use AI for is covered in [Using AI image generation for the right jobs](/sns-affiliate-loop/en/2026/12/15/ai-image-when-to-use/).

## Separate assets by role

Do not hand over reference images all at once; decide a role for each one. OpenAI's prompt guide recommends identifying each input image with a number and a purpose (subject, style, clothing, background, etc.), and explaining how to combine them and which element moves where. Split folders into "subject," "style," "background" and "text," and put the role in the file name too. To avoid mixing duplicates or old versions, keep only the latest one or two images per role.

| Asset | Example role | Check before handing over |
| --- | --- | --- |
| Portrait photo | Subject, clothing | The person's consent, people in the background |
| Product photo | Shape, texture | Whether the model number is current, background |
| Logo or text | Mood, constraints | Usage rights, whether it can be overlaid afterward |
| Reference image | Style, color scheme | Source, whether commercial use is allowed |

## Unify file format and size

Before handing files to AI, check format, pixel count, aspect ratio and file size. In OpenAI's image generation guide, edit inputs are raster images such as PNG, JPEG and WebP; even when the output is SVG, the input is assumed to be raster. If you use a mask (a transparent image marking areas with circles), create a transparent PNG of the same width and height as the source image. The source and annotated images are each up to 16,777,216 pixels, and the annotation file is up to 50MB. Mask format and size differ by model and endpoint, so check the service specs. If you need transparency, prepare a PNG with the background cut out, and eyeball the output to confirm it did not come out opaque. Naming files "date_purpose_role_number" makes them easier to match with records. For specifying composition, [tips on directing composition in AI image generation](/sns-affiliate-loop/en/2026/12/15/iteration-180-ai-image-composition/) are also useful.

## Check rights and personal information

Assets involve the consent of the people in them and permission to use the images. As a rule, use photos of people only with their consent, and do not use images grabbed from SNS or search results. The same goes for customer photos, confidential documents, and other people's works or logos: check your internal rules and the service's terms. Personal information handling can be checked in the Personal Information Protection Commission's "Personal Information Protection Act." Photos retain metadata such as where and when they were taken, so strip unnecessary information from the copy you pass in, and keep the original file separately. If you use a cloud service, also check whether your data is set not to be used for training, and the retention period. Anonymization steps are gathered in the checklist for anonymizing data before giving it to AI.

## Keep generation records

To reduce redos, record what you passed in and what came out. Before comparing, save representative prompts, reference images and outputs as a baseline, which makes later differences easier to compare. When comparing, keep the prompt, reference images, size, quality and output format fixed, and change one condition at a time. In a table, record the date, purpose, model name, prompt, reference image file names and sources, aspect ratio, output file name and reason for adoption. If you want to reproduce the same output, check the official docs for whether a random setting such as a seed is available (support differs by service).

## Summary

- Decide the purpose and output format (ratio, size, transparency) first
- Split reference images by role and keep only the latest one or two
- Check the format, pixel and size limits, and preserve the original files
- Keep rights, people and personal-information checks together with generation records

## References

- OpenAI "Image prompting": [Page](https://developers.openai.com/api/docs/guides/image-prompting) (checked: 2026-12-15)
- OpenAI "Image generation": [Page](https://developers.openai.com/api/docs/guides/image-generation) (checked: 2026-12-15)
- Google Cloud "Imagen prompt guide": [Page](https://cloud.google.com/vertex-ai/generative-ai/docs/image/img-gen-prompt-guide) (checked: 2026-12-15)
- Personal Information Protection Commission "Personal Information Protection Act etc.": [Page](https://www.ppc.go.jp/personalinfo/) (checked: 2026-12-15)
