# Handoff: next languages hi / es / fr (start in a NEW session)

User instruction (2026-12-11): "新たなセッションでヒンディー語、スペイン語、フランス語もそれぞれ200記事を言語対応させて。"
→ In a fresh session, add Hindi (`hi`), Spanish (`es`), French (`fr`), 200 articles each.
Order below is the user's requested order. (locales.yml rollout priorities:
hi=3, es=4, fr=6; ar/pt-BR/ru/id/de/it/tr/ko remain unpublished unless user asks.)

Frozen scope is unchanged: only the 200 Japanese posts present at commit `3dceab9`
(`git ls-tree -r --name-only 3dceab9 docs/_posts`, excluding `-en.md`).
Japanese posts 201+ are NEVER translated. All 200 already have `translation_key`
on the JA original and `-en.md` + `-zh.md` editions — never edit JA originals for a new language.

## Per-language foundation (repeat for hi, then es, then fr)

1. `docs/_data/locales.yml`: flip that locale to `published: true`.
   - URL prefix is the lowercased code (`/hi/`, `/es/`, `/fr/`). The downcase
     prefix handling already exists in `docs/_includes/language-head.html`
     and `docs/_layouts/post.html`; the switcher loops published locales
     automatically. `docs/index.html` already excludes all `post.lang != 'ja'`.
2. `docs/_data/ui/<code>.yml`: mirror `ja.yml`/`en.yml`/`zh-CN.yml` keys
   (skip_to_content … language_switch_label + 5 categories).
   Set `references_anchor` to that language's References heading text.
   Category labels: desk / device / network / learn / business.
3. `docs/<code>/` pages: adapt `docs/zh-cn/` (or `docs/en/`) —
   index, search.html, search.json, guide, about, privacy.
   `lang="<code>"`, `og:locale` from locales.yml, `inLanguage`, permalinks
   `/<code>/...`, filter `where: "lang", "<code>"`, categories via
   `site.data.ui["<code>"].categories` (bracket syntax for hyphenated keys;
   hi/es/fr have no hyphen), switcher links to `/` (日本語), `/en/`, and
   (once published) `/zh-cn/`, each with `data-loop-lang="<code>"`.
   Include `language-head.html` + `analytics.html`. `<!--` no Japanese article links.
4. `docs/assets/js/language.js`: add banner messages for the code
   (text with `{language}`, switchLabel, dismissLabel) following the zh-CN/en entries.
5. `scripts/check-posts.js`: add a branch per language:
   - refHeading: hi `## संदर्भ` (choose and use consistently), es `## Referencias`, fr `## Références`
   - checkedDatePattern for the localized "checked date" label used in that language's files
     (pick ONE label per language and enforce it, e.g. es `(verificado: YYYY-MM-DD)`,
     fr `(vérifié le YYYY-MM-DD)`, hi `(जाँच तिथि: YYYY-MM-DD)`)
   - disclosurePattern: a language-appropriate affiliate word, only relevant if an
     `affiliate_link` were present (translations must never carry one).
   Keep other languages' branches untouched.
6. Translation rulebook `prompts/<nn>-i18n-<code>-translation.md`:
   copy `prompts/06-i18n-zh-translation.md` structure, adapting:
   - suffix: `-hi.md` / `-es.md` / `-fr.md` (files) — e.g. `2026-12-11-chair-mat-checklist-hi.md`
   - `lang: hi|es|fr`, permalink `/<code>/<original-date>/<slug>/`
   - affiliate sentence in that language when the JA original had `affiliate_link`,
     e.g. es: "Esta edición en español no incluye el enlace de afiliado de la edición en japonés."
     fr: « Cette édition en français ne contient pas le lien d'affiliation de l'édition japonaise. »
     hi: "इस हिंदी संस्करण में जापानी संस्करण का एफिलिएट लिंक शामिल नहीं है।"
   - References heading + checked-date format from step 5; source names localized,
     URLs unchanged; Japan-specific institutions/tax kept faithful, not generalized.
   - Internal links only to slugs having that language's edition (§4 list in the
     prompt file, cumulative, appended per wave) or the current wave, using each
     slug's ORIGINAL date (`iteration-*` are mostly 2026/12/09; iteration-142 is
     2026/12/10; iteration-143/144 and all checklist slugs are 2026/12/11).
     Otherwise plain text, never Japanese URLs.
7. Template article: translate `2026-12-11-chair-mat-checklist.md` (JA) into the
   language as `<date>-chair-mat-checklist-<suffix>.md` (mirror the zh template),
   run `node scripts/check-posts.js` + `node tests/language_test.js`.

## Translation waves (per language, until 200)

- Selection: frozen 200 minus slugs already having a `-<suffix>.md` file,
  sorted by Japanese original file length ascending (shortest first), 16 per wave.
  (Do NOT select by missing `translation_key` — all 200 JA posts have one.)
  Selection script pattern: see the zh waves (`git ls-tree 3dceab9` ∩ current files).
- Parallelism: 8 subagents × 2 articles (final wave may be fewer/existing template counts).
  Each subagent: read the language prompt file + template, create only its `-<suffix>.md`
  files, never edit JA originals, no commit/push, report Japan-specific flags.
- Integrate per wave: `node scripts/check-posts.js` PASS; per-slug tk count grows
  (ja+en+zh+hi = 4 after hi completes a slug, etc.); no `affiliate_link`,
  no `](/2026/` links in new files; frozen-remaining = 200 − slugs with `-<suffix>.md`.
  Append wave record to `STATE.md`/`HANDOFF.md`; append wave slug list to the
  language prompt file; stage ONLY that wave's files + records (never `ADS.md`,
  never untracked drafts/images; concurrent publisher commits land in this worktree —
  `git fetch` first, and if push is rejected, `git pull --rebase` then push).
- Commit message pattern: `Add 16 <Language> translations wave N (X <code> posts total)`.
- Pages: push triggers Verify + pages build. Concurrent pushes often cancel the
  in-progress run — list runs and watch the NEWEST in-progress/pending Pages run to success.
  Then curl-verify `https://lnd991.github.io/sns-affiliate-loop/<code>/` shows the expected count.

Worked examples to copy: EN = `prompts/05-i18n-translation.md` + `docs/en/`;
zh-CN = `prompts/06-i18n-zh-translation.md` + `docs/zh-cn/` + `docs/_data/ui/zh-CN.yml`.
Known limitation to keep in mind: switcher/banner only lists `published: true`
languages; flip `published` only together with real pages+content (step 1 with steps 2–7).
