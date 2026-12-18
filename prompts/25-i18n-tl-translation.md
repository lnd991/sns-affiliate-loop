# Prompt: i18n translation (Japanese article → Filipino edition)

Language registration and publishing rules: `I18N.md` and `docs/_data/locales.yml`.
UI strings: `docs/_data/ui/tl.yml`.
Format template: `docs/_posts/2026-12-11-chair-mat-checklist-tl.md`.

## Per-article workflow

1. Read the source (Japanese `.md`) and the template (chair-mat Filipino edition).
2. Create a new file `docs/_posts/<original-filename>-tl.md`.
   - front matter: `layout: post`, title and description in natural Filipino,
     `category` unchanged, `translation_key: <slug>` (no date prefix),
     `lang: tl`, `permalink: /tl/<original date YYYY/MM/DD>/<slug>/`, date and image unchanged.
   - Do NOT copy `affiliate` / `affiliate_link` / `affiliate_advertiser` (ads assigned separately).
3. Translate the full body (headings, tables, lists, summary). Do not add claims, prices,
   or specifications not present in the source. Keep Japanese institutions and systems
   concrete; do not over-generalize. Keep numbers and units as-is.
4. Internal links: do not link Japanese URLs. If a Filipino edition exists IN THE SAME
   BATCH, use `/sns-affiliate-loop/tl/<original date YYYY/MM/DD>/<slug>/` with a Filipino
   anchor text. Otherwise remove the link and keep plain text. Only link files created
   in the same batch.
   - For `iteration-NNN-*` sources: filename keeps `iteration-NNN-`, but the permalink
     slug DROPS the `iteration-NNN-` prefix (e.g. `iteration-077-home-office-chair` →
     `/tl/2026/12/09/home-office-chair/`).
5. References: heading `## Mga Sanggunian`, source names translated to Filipino, URLs
   unchanged, every line ends with `(Sinuri noong: YYYY-MM-DD)` (the original's date).
6. Do not modify the source or other files. Do not commit or push.

## Pre-completion checks

- front matter complete, `lang: tl`, permalink `/tl/...` correct
- no `affiliate_*` fields, no `TODO` / placeholder
- has `## Mga Sanggunian`, every source line has a Markdown link and check date
- no leftover Japanese URLs or Japanese anchor text
- `node scripts/check-posts.js` reports no errors for your files
