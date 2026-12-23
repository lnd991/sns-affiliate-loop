---
layout: post
title: "Organizing data for AI meeting minutes — a procedure for gathering audio, materials and participant info"
description: "AI minutes are only as good as the input data. A procedure for preparing before you hand things over: the meeting's purpose, audio and transcript, handouts and participant names, what to mask, and how to split by agenda."
category: ai
translation_key: ai-minutes-data-prep
lang: en
permalink: /en/2026/12/15/ai-minutes-data-prep/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52188.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20minutes%20data%20prep&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

If you hand meeting audio and materials to AI minutes as is, the key points blur or content nobody said gets filled in. The quality of AI minutes depends far more on the input data than on the summarization instructions. Here we organize the data to gather before and after a meeting, and the order in which to review it before handing it over. This article contains affiliate advertising (product links).

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Data for AI minutes is organized in order: purpose and agenda, audio and transcript, materials and participants, then masking and splitting">
<defs><marker id="arr-ai-minutes-data-prep" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Purpose &amp; agenda</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-minutes-data-prep)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Audio &amp; transcript</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-minutes-data-prep)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Materials &amp; people</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-minutes-data-prep)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Mask &amp; split</text>
</svg>
<figcaption>Gather data starting from the purpose, and finally mask personal information and split by agenda.</figcaption>
</figure>

## Decide "what to keep" first

Before handing anything to AI, decide the meeting's purpose and what you want to keep, in one line. Whether it is decisions, To-dos, the flow of discussion or the verbatim remarks changes the data you need. If there is an agenda, you can use its headings as the units for splitting. Telling participants in advance "this meeting will be recorded by AI" also cuts down on later checking. Which meetings suit it and which do not is covered in [Using AI minutes for the right meetings](/sns-affiliate-loop/en/2026/12/15/ai-minutes-when-to-use/).

## Gather audio and transcript

Audio and transcript are the core data for AI minutes. According to Google Meet's help, a transcript contains only the words spoken in the meeting, not chat messages. Transcripts are saved to the host's Google Drive, cannot be paused, and a new file is created each time you start one. The help also notes that longer meetings take longer to process.

Recordings have an 8-hour limit, and captions can be saved along with them. So when a meeting is cut off partway or split into multiple files, add notes of the time and agenda to fill in the continuity. Mark spots that are hard to hear, and check their content against the handouts if needed.

## Pass materials and participant names first

Errors in minutes often come from mishearing proper nouns or abbreviations. Passing the handouts, agenda, participant names and roles, and the meaning of in-house abbreviations alongside the audio makes it harder for AI to misread the context. Tables and graphs can lose their shape, so extracting just the key points as text makes them easier to handle. Put the date and meeting name in the file names too, so you can trace which file corresponds to what later.

## Remove personal and confidential information

Recordings and transcripts require consent and a check of the sharing scope. Mask or delete information not needed for the summary, such as names, contact details, health information or performance evaluations. If you are unsure about handling personal information, check the guidelines published by the Personal Information Protection Commission (the General Rules section and others).

If you hand data to an external AI service, also check whether it is used for training and what the retention period is. OpenAI's business-facing explanation says that by default customer data is not used to train models, and that some plans such as Enterprise let you choose the retention period. Conditions differ between consumer and business products and between plans, though, so compare the contract terms with your company's rules.

## Split long meetings by agenda

Handing everything over at once can mix key points from different parts. Split by agenda, and at the start of each section write "date and time, agenda, participants, material names." Asking for "only decisions" or "only To-dos" per section and combining the overall summary at the end makes results easier to check. Tell the AI in advance: "do not add anything not in the materials" and "write 'unknown' for unclear points."

## Checklist before handing over

| Item | What to check |
| --- | --- |
| Purpose | What the meeting is meant to preserve, and whether the deliverable is decided |
| Audio and transcript | Missing parts, multiple files, marks on hard-to-hear spots |
| Materials and names | Handouts, participant names, meaning of abbreviations |
| Confidentiality | Consent, what to mask, retention period and sharing scope |
| Splitting | Division by agenda, and a heading for each section |
| Instructions | Separate data from instructions, and specify the output format |

Even after handing it over, a person checks proper nouns and numbers. The procedure for fixing a transcript is gathered in [Checking a transcript before correcting it](/sns-affiliate-loop/en/2026/12/15/ai-transcript-proofread-check/), and overall items to check for minutes in the [AI meeting minutes work checklist](/sns-affiliate-loop/en/2026/12/13/ai-meeting-minutes-checklist/).

## Summary

- Decide the purpose and deliverable first, and use the agenda as heading units
- Transcripts can come as multiple files, so fill in continuity with time and agenda
- Pass materials, participant names and abbreviations to reduce proper-noun errors
- Mask personal information, and check external services' training use and retention
- Split long meetings, and instruct the AI to write "unknown" for unclear points

Also worth reading: [Organizing data for AI translation — a procedure for tidying the source text, terminology and symbols](/sns-affiliate-loop/en/2026/12/15/ai-translation-data-prep/)

## References

- Google Meet Help "Use Transcripts with Google Meet": [Page](https://support.google.com/meet/answer/12849897) (checked: 2026-12-15)
- Google Meet Help "Record a video meeting": [Page](https://support.google.com/meet/answer/9308681) (checked: 2026-12-15)
- OpenAI "Enterprise privacy at OpenAI": [Page](https://openai.com/enterprise-privacy/) (checked: 2026-12-15)
- Personal Information Protection Commission "Personal Information Protection Act etc.": [Page](https://www.ppc.go.jp/personalinfo/) (checked: 2026-12-15)
