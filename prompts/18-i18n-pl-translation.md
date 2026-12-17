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
