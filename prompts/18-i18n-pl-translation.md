# Prompt: i18n translation (Japanese article → Polish edition)

Rejestr języków i zasady publikacji: `I18N.md` oraz `docs/_data/locales.yml`. Ciągi interfejsu: `docs/_data/ui/pl.yml`.
Szablon formatu: `docs/_posts/2026-12-11-chair-mat-checklist-pl.md`.

## Procedura dla jednego artykułu

1. Przeczytaj oryginał (japoński `.md`) i szablon (polski `chair-mat`).
2. Utwórz nowy plik `docs/_posts/<nazwa oryginału>-pl.md`.
   - front matter: `layout: post`, tytuł i opis przetłumaczone naturalnie,
     `category` bez zmian, `translation_key: <slug>` (bez prefiksu daty),
     `lang: pl`, `permalink: /pl/<data oryginału YYYY/MM/DD>/<slug>/`, data i obraz bez zmian.
   - nie kopiuj pól `affiliate` / `affiliate_link` / `affiliate_advertiser`. Reklamy przypisuje się w osobnym kroku.
3. Przetłumacz całą treść (nagłówki, tabele, listy, podsumowanie) na polski. Nie dodawaj twierdzeń, cen ani specyfikacji, których nie ma w oryginale.
   Japońskie instytucje i przepisy tłumacz konkretnie, bez uogólniania
   (np. Japońska Agencja Konsumentów, Ministerstwo Zdrowia, Pracy i Opieki Społecznej). Liczby i jednostki zachowaj jak w oryginale.
4. Linki wewnętrzne: nie linkuj do japońskich adresów URL. Jeśli polska wersja istnieje w Twojej paczce,
   użyj `/sns-affiliate-loop/pl/<data oryginału YYYY/MM/DD>/<slug>/` z polskim tekstem linku.
   W przeciwnym razie usuń link i zostaw sam tekst. Linkuj tylko do plików utworzonych w tej paczce.
5. Źródła: nagłówek `## Źródła`, nazwy źródeł po polsku, URL bez zmian,
   na końcu każdej linii `(sprawdzono: YYYY-MM-DD)` (data z oryginału).
6. Nie modyfikuj oryginału ani innych plików. Nie commituj i nie pushuj.

## Kontrola przed ukończeniem

- front matter kompletny, `lang: pl` i poprawny permalink `/pl/...`
- brak pól `affiliate_*`, brak `TODO` / placeholderów
- `## Źródła` istnieje, a każda linia źródła ma link Markdown i datę sprawdzenia
- brak linków do japońskich adresów URL i japońskich tekstów linków
- `node scripts/check-posts.js` nie zgłasza błędów dla Twoich artykułów

## エンコーディング必須ルール（文字化け防止）

- 書き込みは **UTF-8（BOM なし）・LF 改行** で行う。読み書き時に `encoding='utf-8'` を明示し、OS 既定のコードページ（Windows の CP932 等）に依存しない。
- 一度書いたテキストを別コードページで再デコードしない（二重デコード禁止）。
- 出力ファイルに文字化けシグネチャ（`U+FFFD` / 私用領域 `U+E000–U+F8FF` / 半角カナ `U+FF61–U+FF9F` / `U+2001` / `U+2181` / `ÁE` / `ﾂｫﾂｻ`）が無いことを確認する。
- 詳細: `I18N.md` の「文字化け（エンコーディング破損）の原因と防止策」を参照。
