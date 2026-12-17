# Independent review — English translation batch, Group 3

Date: 2026-12-17
Scope: 15 English editions listed in `R:\Temp\opencode\en_group_3.md`, compared against their Japanese originals in `docs/_posts/`.
Method: article-by-article read-through plus scripted cross-checks (Japanese-character scan, front matter fields, reference-URL equality, inline-SVG `id` equality, internal-link targets, heading/table counts).

## Common checks applied to every article

- front matter: `lang: en`, `permalink: /en/2026/12/15/<slug>/`, same `category`/`date`/`image`/`translation_key` as the original, and no `affiliate*`, `utm_campaign` or `sns_links`.
- body: all `##` headings, tables, lists, summary and captions present (heading and table counts match the original in every file).
- figures: inline SVG `aria-label`, `<text>` and `figcaption` translated; `id`s, attributes and coordinates preserved (SVG `id` sets identical to the original).
- references: heading is `## References`; every URL identical to the original; each line carries `(checked: <original date>)`.
- internal links: KEEP links point to `/sns-affiliate-loop/en/...` exactly as the packet specifies; DROP links are plain text; no link points to a Japanese URL.
- no Japanese characters remain (UTF-8 scan of hiragana/katakana/kanji returned nothing).

## Results

| # | Article | Result |
| --- | --- | --- |
| 1 | chair-squeak | PASS |
| 2 | contract-digitization | PASS |
| 3 | contract-renewal-check | PASS |
| 4 | desk-drawer-labeling | PASS |
| 5 | desk-drawer-stuck | PASS |
| 6 | desk-humidifier-no-mist | PASS |
| 7 | desk-light-cleaning | PASS |
| 8 | desk-light-layout | PASS |
| 9 | desk-mat-sliding | PASS |
| 10 | desk-top-layout | PASS |
| 11 | display-resolution-changed | PASS |
| 12 | dns-not-resolving | PASS |
| 13 | dns-settings-review | PASS |
| 14 | ebook-before-start | PASS |
| 15 | ebook-keep-going | PASS |

## Notes (non-blocking)

- Each English edition drops the Japanese `この記事にはアフィリエイト広告を含みます。` line and instead ends the lead paragraph with `This English edition does not carry the Japanese edition's affiliate link.` This is a small editorial addition not present in the original, but it is factually accurate, makes no claim about the subject matter, and accounts for the removed affiliate disclosure. Noted for consistency, not treated as a failure.
- Internal-link handling matches the packet in all cases. Representative examples: in chair-squeak, `plant-repotting-check` (DROP) appears as plain text `Checking an indoor plant before repotting.`; in dns-not-resolving, four DROP targets are plain text while `wifi-5ghz-invisible` remains a link; in contract-renewal-check, the two DROP targets (`invoice-issuance-checklist`, `contract-stamp-check`) are plain text and the two KEEP targets are linked.
- Proper nouns kept in Latin script where appropriate (OSHA, IKEA, Microsoft, Cloudflare, Apple, RFC 1034, etc.); names of Japanese bodies are translated (Ministry of Health, Labour and Welfare; Japan Fair Trade Commission; Consumer Affairs Agency; Agency for Cultural Affairs).

## Total

15 PASS / 0 FAIL.
