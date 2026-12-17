# English translation review — Group 7 (2026-12-17)

- Packet: `R:\Temp\opencode\en_group_7.md` (15 articles)
- Compared: `docs/_posts/2026-12-15-<slug>.md` (Japanese original) vs `docs/_posts/2026-12-15-<slug>-en.md` (English edition)
- Method: read every pair in full; checked (1) front matter, (2) body structure/content/numbers, (3) inline SVG, (4) references, (5) internal links against the packet, (6) leftover Japanese.

## Notes applying to the whole group

- Every English file opens with the sentence "This English edition does not carry the Japanese edition's affiliate link." This is a corpus-wide convention of the English editions (used in all groups), an editorial note explaining the removal of the affiliate link, so it is not counted as an added claim.
- The Japanese affiliate disclosure line is intentionally absent from the English editions, consistent with stripping affiliate fields. No English file has `affiliate`, `affiliate_link`, `affiliate_advertiser`, `utm_campaign`, or `sns_links` in its front matter.
- No Japanese characters remain in any of the 15 English files, and none contains a link to a Japanese URL (`/sns-affiliate-loop/2026/...`).
- All 15 have `lang: en`, `permalink: /en/2026/12/15/<slug>/`, and the same `date`, `image`, and `translation_key` as the original.

## 2026-12-15-online-course-record-en.md — PASS

- Front matter: title/description correctly translate the original; category `learn`; date/image/translation_key match; lang/permalink correct; no affiliate fields.
- Body: all 6 sections, the 5-row table, summary, and closing paragraph present and equivalent.
- SVG: aria-label, all `<text>`, and figcaption translated; markup, `id="arr-online-course-record"`, attributes, and coordinates unchanged.
- Internal links: 3 DROP links (online-course-materials, video-course-record, online-english-record) are plain text; KEEP links (learn-study-time-recording, online-course-keep-going, ebook-record) point to the packet URLs.
- References: `## References`, 4 URLs identical, `(checked: 2026-12-15)` on each row.

## 2026-12-15-online-course-restart-en.md — FAIL

- Internal link missing: the original links 「学習ノートの作り方の記事」 to `/2026/12/15/learn-study-note-method/`, and the packet says KEEP as `/sns-affiliate-loop/en/2026/12/15/learn-study-note-method/`. In the English edition (line 76) it is plain text: "How to put notes together is covered in the article on making study notes." The link is not present anywhere in the file.
- Everything else matches: front matter correct; all 5 sections, table, summary present; SVG translated with the same markup/ids/coordinates; the other DROP links (online-course-playback-speed-checklist, video-editing-learning-plan-checklist, video-editing-restart) are plain text and the other KEEP links (exam-restart, learn-course-finish-check) use the packet URLs; references heading, URLs, and checked dates correct; no Japanese.
- 再レビュー: PASS — line 76 now contains `[the article on making study notes](/sns-affiliate-loop/en/2026/12/15/learn-study-note-method/)`, matching the packet's KEEP URL. No other change, all other checks still pass.

## 2026-12-15-online-course-review-en.md — PASS

- Front matter: title/description correctly translate the original; category/date/image/translation_key match; lang/permalink correct; no affiliate fields.
- Body: all sections, table, summary present; figures (200 characters, 15 minutes–1 hour, every six months, 30 minutes, two weeks) preserved.
- SVG: aria-label, text, figcaption translated; markup and `id="arr-online-course-review"` preserved.
- Internal links: all 4 are KEEP and point to the packet URLs (learn-review-notes-method, learn-course-finish-check, online-course-keep-going, reading-review).
- References: `## References`, URLs identical, checked dates present.

## 2026-12-15-payment-reminder-call-en.md — PASS

- Front matter: title/description correctly translate the original; category `business`; date/image/translation_key match; lang/permalink correct; no affiliate fields.
- Body: all sections, table, summary present and equivalent.
- SVG: aria-label, text, figcaption translated; markup and `id="arr53021"` preserved.
- Internal links: invoice-issuance-checklist DROP → plain text; iteration-134-home-office-invoicing KEEP → packet URL; accounting-software-migration DROP → plain text.
- References: `## References`, 2 URLs identical, checked dates present.

## 2026-12-15-power-strip-long-life-en.md — PASS

- Front matter: title/description correctly translate the original; category `device`; date/image/translation_key match; lang/permalink correct; no affiliate fields.
- Body: all sections, warning table, summary present; NITE and other cautions preserved.
- SVG: aria-label, text, figcaption translated; markup and `id="arr52011"` preserved.
- Internal links: 3 KEEP links (iteration-085-home-office-cable-management, iteration-083-home-office-power, speaker-hum-noise) use the packet URLs.
- References: `## References`, 3 URLs identical, checked dates present.

## 2026-12-15-projector-cleaning-en.md — PASS

- Front matter: title/description correctly translate the original; category `device`; date/image/translation_key match; lang/permalink correct; no affiliate fields.
- Body: all sections, the 4-row parts table, summary present; Sony/BenQ/Epson guidance preserved.
- SVG: aria-label, text, figcaption translated; markup and `id="arrProjectorCleaning"` preserved.
- Internal links: 3 KEEP links (projector-checklist, air-duster-checklist, under-desk-cleaning) use the packet URLs.
- References: `## References`, 4 URLs identical, checked dates present.

## 2026-12-15-reading-before-start-en.md — PASS

- Front matter: title/description correctly translate the original; category `learn`; date/image/translation_key match; lang/permalink correct; no affiliate fields.
- Body: all sections, table, final paragraph, summary present; external links (mext, bunka) kept in the body.
- SVG: aria-label, text, figcaption translated; markup and `id="arr-reading-before-start"` preserved.
- Internal links: 3 KEEP links (reading-keep-going, reading-record, ebook-learning-habit) use the packet URLs.
- References: `## References`, 3 URLs identical, checked dates present.

## 2026-12-15-reading-keep-going-en.md — PASS

- Front matter: title/description correctly translate the original; category/date/image/translation_key match; lang/permalink correct; no affiliate fields.
- Body: all sections, bullet list, table, summary, closing paragraph present.
- SVG: aria-label, text, figcaption translated; markup and `id="arr-reading-keep-going"` preserved.
- Internal links: 4 KEEP links (reading-restart, audiobook-learning-habit, learn-study-time-recording, ebook-keep-going) use the packet URLs; video-course-keep-going DROP → plain text.
- References: `## References`, 3 URLs identical, checked dates present.

## 2026-12-15-reading-record-en.md — PASS

- Front matter: title/description correctly translate the original; category/date/image/translation_key match; lang/permalink correct; no affiliate fields.
- Body: all sections, bullet lists, 5-item table, summary present.
- SVG: aria-label, text, figcaption translated; markup and `id="arr-reading-record"` preserved.
- Internal links: 3 KEEP links (reading-keep-going, reading-restart, learn-study-time-recording) use the packet URLs.
- References: `## References`, 3 URLs identical, checked dates present.

## 2026-12-15-reading-restart-en.md — PASS

- Front matter: title/description correctly translate the original; category/date/image/translation_key match; lang/permalink correct; no affiliate fields.
- Body: all sections, bullet list, table, summary paragraph present.
- SVG: aria-label, text, figcaption translated; markup and `id="arr-reading-restart"` preserved.
- Internal links: 3 KEEP links (ebook-learning-habit, audiobook-learning-habit, learn-study-time-recording) use the packet URLs.
- References: `## References`, 2 URLs identical, checked dates present.

## 2026-12-15-reading-review-en.md — PASS

- Front matter: title/description correctly translate the original; category/date/image/translation_key match; lang/permalink correct; no affiliate fields.
- Body: all sections, bullet list, table, summary present.
- SVG: aria-label, text, figcaption translated; markup and `id="arr-reading-review"` preserved.
- Internal links: ai-reading-notes-checklist DROP → plain text; 3 KEEP links (reading-keep-going, learn-review-notes-method, online-course-review) use the packet URLs.
- References: `## References`, 4 URLs identical, checked dates present.

## 2026-12-15-receipt-digitization-en.md — PASS

- Front matter: title/description correctly translate the original; category `business`; date/image/translation_key match; lang/permalink correct; no affiliate fields.
- Body: all sections, bullet list, table, summary present; NTA references preserved.
- SVG: aria-label, text, figcaption translated; markup and `id="arr-receipt-digitization"` preserved.
- Internal links: iteration-175-business-reissue-invoice, iteration-070-home-office-expenses, contract-digitization KEEP → packet URLs; receipt-retention-period and withholding-digitization DROP → plain text.
- References: `## References`, 4 URLs identical, checked dates present.

## 2026-12-15-receipt-mistake-en.md — PASS

- Front matter: title/description correctly translate the original; category/date/image/translation_key match; lang/permalink correct; no affiliate fields.
- Body: all sections, table, 5-bullet summary present; 5-year retention note preserved.
- SVG: aria-label, text, figcaption translated; markup and `id="arr-receipt-mistake"` preserved.
- Internal links: 3 KEEP links (iteration-175-business-reissue-invoice, iteration-071-invoice-practice, receipt-digitization) use the packet URLs.
- References: `## References`, 3 URLs identical, checked dates present.

## 2026-12-15-receipt-trouble-en.md — PASS

- Front matter: title/description correctly translate the original; category/date/image/translation_key match; lang/permalink correct; no affiliate fields.
- Body: all sections, table, summary present; 5-year/7-year retention figures preserved.
- SVG: aria-label, text, figcaption translated; markup and `id="arr-receipt-trouble"` preserved.
- Internal links: 3 KEEP links (receipt-mistake, receipt-digitization, iteration-071-invoice-practice) use the packet URLs.
- References: `## References`, 4 URLs identical, checked dates present.

## 2026-12-15-repeater-outage-check-en.md — PASS

- Front matter: title/description correctly translate the original; category `network`; date/image/translation_key match; lang/permalink correct; no affiliate fields.
- Body: all sections, table, summary present; RFC 2131 and NTT East notes preserved.
- SVG: aria-label, text, figcaption translated; markup and `id="arr-repeater-outage-check"` preserved (coordinates unchanged).
- Internal links: iteration-147-device-wifi-drops and wifi-outage-check DROP → plain text; router-outage-check and repeater-placement KEEP → packet URLs.
- References: `## References`, 4 URLs identical, checked dates present.

## Result

14 PASS / 1 FAIL

- FAIL: `2026-12-15-online-course-restart-en.md` — KEEP link to `/sns-affiliate-loop/en/2026/12/15/learn-study-note-method/` is missing (plain text at line 76).
