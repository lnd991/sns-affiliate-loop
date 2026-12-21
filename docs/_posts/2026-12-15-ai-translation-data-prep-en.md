---
layout: post
title: "Organizing data for AI translation — a procedure for tidying the source text, terminology and symbols"
description: "Before handing source text to AI translation: deciding the purpose, removing unnecessary elements, splitting sentences short, and protecting glossaries and insertion markers."
category: ai
translation_key: ai-translation-data-prep
lang: en
permalink: /en/2026/12/15/ai-translation-data-prep/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52189.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20translation%20data%20prep&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

When AI translation comes out unnatural, the cause is often not the translated side but the source text you handed over. Just shortening and tidying the source, settling terminology, and preserving the position of symbols makes checking the translation easier. Here is a procedure for preparing text before AI translation. This article contains affiliate advertising (product links).

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Data for AI translation is prepared in the order of purpose, source text, terminology and symbols">
<defs><marker id="arrow-ai-translation-data-prep" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. Purpose</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-data-prep)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Source text</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-data-prep)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. Terminology</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-data-prep)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Symbols</text>
</svg>
<figcaption>Don't hand over the source as is; tidy it in the order of purpose, source text, terminology and symbols.</figcaption>
</figure>

## Decide the purpose and reader first

Write "why am I translating this" in one sentence. If you are just reading a document, the gist is enough, but a customer email or a public notice needs the accuracy to be usable as is. Internal and customer-facing texts need different amounts of added explanation. Deciding style, how dates and currencies are written, and which product names to translate (or not) at this stage reduces later revisions. How to choose tools by use is covered in [Using AI translation for the right jobs](/sns-affiliate-loop/en/2026/12/15/ai-translation-when-to-use/).

## Remove from the source what does not need translating

Source copied from a PDF or web page mixes in page numbers, headers, tables of contents, ads, footnote debris, OCR misreads and other elements that need no translation. Keeping them means a flood of short fragments get translated, and the flow of the body gets harder to follow. Extract only the body, join line breaks in the middle of a paragraph, and split lines that cram several paragraphs together. Check tables cell by cell, and mark merged cells and blanks. Treat figure captions and table headers separately from the body.

## Keep sentences short, one topic per paragraph

AI translation misreads more easily the longer a sentence is, the more the subject is omitted, and the more pronouns there are. If a sentence covers more than one topic, split it at the natural break. Keep conditions like "does not" and the "if A then B" relationship connected after splitting. Replace "this," "that" and "the company" with concrete names. Put only one topic per paragraph, and turn procedures into bullet lists. Keeping headings separate from the body as short standalone sentences preserves the structure in the translation too.

## Build a glossary and style rules first

Decide proper nouns and business terms before translating. Cloud Translation's glossary is a dictionary for translating field-specific terms consistently, suited to single words or short expressions under five words. Files can be TSV, CSV or TMX; TSV/CSV have no header row, and the language is specified at registration. By default it is case-sensitive. DeepL's glossary also lets you register TSV/CSV pairs, with limits on size and the length of each entry. Azure Translator's document translation also supports CSV, XLIFF and TSV glossaries. Include product names, company names, job titles and abbreviations you won't translate, and put honorifics, date formats and unit notation in a separate table.

## Don't break insertion markers and formatting

Formatting and symbols are the parts most easily lost or moved in translation. HTML tags, Markdown symbols, insertion markers (like {name}), URLs, email addresses, code and file names are not for translating. When they are present, replacing them with unique temporary tokens, translating, and restoring them afterward is the reliable way. Make the tokens strings that never appear in the body, and keep a mapping table. Align table columns, and check the line-ending and character encoding (UTF-8) too.

## Checklist before sending

Before sending, check the following from the top.

| Where to check | Common breakdown | What to do before handing over |
| --- | --- | --- |
| Names, contacts, customer names | Personal or confidential information left in the source | Replace or delete, and check how the service handles it |
| Headings, line breaks | Paragraphs cut off partway | Restore paragraph units, separate headings |
| Terminology | The same word translated differently | Put it in a glossary, decide what to translate |
| Symbols, variables | Tags or { } disappear | Replace with unique temporary tokens, restore after |
| Numbers, dates, units | Digit grouping or format changes | Decide the format, compare with the original after |

The Personal Information Protection Commission has issued advisories on using generative AI services. For source text that contains names or contact details, check how the service handles it before sending, and remove or replace it if needed. Also check the file name, author, change history, and hidden rows and columns.

## Summary

- Decide the purpose and reader, and narrow what to translate
- Remove elements that need no translation, keep sentences short, one topic per paragraph
- Build a glossary and style rules first, and protect insertion markers with temporary tokens
- Check personal information before sending, and compare the translation with the original afterward

For general data preparation before giving text to AI, see Organizing data for AI chat, and for checking the translation, see [the procedure for reviewing AI translations](/sns-affiliate-loop/en/2026/12/15/ai-translation-review-check/).

## References

- Personal Information Protection Commission "Alerts on the use of generative AI services": [Page](https://www.ppc.go.jp/news/careful_information/230602_AI_utilize_alert) (checked: 2026-12-15)
- Google Cloud "Creating and using glossaries (Advanced)": [Page](https://cloud.google.com/translate/docs/advanced/glossary) (checked: 2026-12-15)
- Microsoft Learn "What is Azure Translator document translation?": [Page](https://learn.microsoft.com/en-us/azure/ai-services/translator/document-translation/overview) (checked: 2026-12-15)
- DeepL "Create a glossary": [Page](https://developers.deepl.com/docs/api-reference/glossaries) (checked: 2026-12-15)
