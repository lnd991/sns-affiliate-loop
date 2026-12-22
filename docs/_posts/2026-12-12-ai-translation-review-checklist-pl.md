---
layout: post
title: "Lista kontrolna przed użyciem tłumaczenia AI"
description: "Przed przekazaniem tekstu źródłowego do tłumaczenia AI porządkujemy procedurę: sposób przekazania tekstu, określenie terminologii i stylu, weryfikacja nazw własnych i liczb, tłumaczenie zwrotne, wyrażenia kulturowe i końcowa kontrola przez człowieka."
category: ai
translation_key: ai-translation-review-checklist
lang: pl
permalink: /pl/2026/12/12/ai-translation-review-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1307.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20translation%20review&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---
Ten artykuł zawiera linki afiliacyjne (linki do produktów).


Tłumaczenie AI pozwala w krótkim czasie przygotować wersję roboczą dokumentu czy e-maila, ale zostawia braki w znaczeniu, niespójną terminologię i nienaturalne sformułowania. W dokumentach wysyłanych do partnerów i publikowanych tekstach ustalenie kolejności kontroli przed użyciem ogranicza przeoczenia. Przy wyborze narzędzia przyda się artykuł o wyborze narzędzia AI do pisania, a przy informacjach poufnych lista kontrolna bezpiecznego korzystania z czatu AI.

## 1. Ustal cel i odbiorcę

- Czy to wersja robocza do wewnątrz, dokument do klienta czy artykuł do publikacji
- Czy odbiorca zna się na dziedzinie, czy czyta pierwszy raz
- Gdzie błąd jest niedopuszczalny: kwoty, daty, warunki umowy, instrukcje dotyczące bezpieczeństwa

Najpierw zdecyduj, czy potrzebujesz wersji roboczej, czy gotowego tekstu.

## 2. Przekaż tekst źródłowy bez zmian

- Zachowaj strukturę nagłówków, akapitów, tabel i list
- Dodaj kontekst i wyjaśnienie znaczenia terminów
- Wyraźnie oddziel polecenie od tekstu, np. „Poniżej tekst źródłowy”
- Długi dokument dziel na sekcje, ale za każdym razem dołączaj ten sam słowniczek
- Nie poprawiaj samodzielnie literówek w oryginale. Zmiany wpływające na znaczenie uzgadniaj z autorem

Informacje poufne i dane osobowe zastąp lub użyj narzędzia, którego umowa nie dopuszcza wykorzystania danych do trenowania.

## 3. Określ terminologię i styl

- Zdecyduj, które terminy tłumaczyć, a których nie (nazwy produktów, kody, adresy URL)
- Ten sam termin tłumacz konsekwentnie (np. workspace jako „workspace”)
- Określ styl (formalny lub prosty, poziom grzeczności, osoba)
- Określ format wyjściowy i zapis (zachowaj Markdown, 13 grudnia 2026 r., 1 000 jenów)

API DeepL pozwala ustalić brzmienie dzięki słownikom, regułom stylu i pamięci tłumaczeń, a Google Cloud Translation pozwala wskazać tłumaczenie nazw produktów i niejednoznacznych słów w słowniku.

Przykład polecenia:

> Przetłumacz następujący tekst japoński na angielski. Odbiorcą jest zagraniczny partner, styl to uprzejmy dokument biznesowy. Ujednolić: 「見積書」 jako quotation, 「納品」 jako delivery, nie zmieniaj kwot, dat ani numerów modeli. URL-i i nazw produktów nie tłumacz, a w miejscach niejasnych dopisz „[do sprawdzenia]”.

## 4. Zweryfikuj nazwy własne i liczby

Nie tylko czytaj tłumaczenie, ale porównuj je z oryginałem punkt po punkcie.

| Element | Gdzie patrzeć |
| --- | --- |
| Imiona i nazwiska, nazwy firm, produkty | Czy zapis się nie zmienił, czy zgadza się z oficjalnym |
| Numery modeli, kody, URL | Czy nie zostały przetłumaczone, czy nie zniknęły znaki |
| Kwoty, procenty | Czy nie zmieniły się cyfry, kropka dziesiętna, symbol waluty, znaki pełno- i półszerokościowe |
| Daty, okresy | Czy kolejność rok-miesiąc-dzień, terminy i dni tygodnia się nie przesunęły |
| Przeczenia, warunki | Czy „nie” i „w przypadku” nie zostały odwrócone |

Liczby wyszukaj w oryginale i tłumaczeniu jako te same wartości, a zapis imion i nazw produktów sprawdź na oficjalnych stronach.

## 5. Sprawdź tłumaczeniem zwrotnym

Tłumaczenie zwrotne polega na przetłumaczeniu wyniku z powrotem na język oryginału i porównaniu, czy znaczenie się zgadza.

- Rób to tylko dla ważnych akapitów: umów, kwot, procedur
- Patrz, czy nie zmieniono podmiotu, przeczenia, warunku, czasu, liczby
- Nie musi być identyczne z oryginałem. Szukaj przesunięć znaczenia
- Nie używaj go do oceny stylu i naturalności

Miejsca z przesunięciem wróć do oryginału i przetłumacz ponownie lub poproś o sprawdzenie człowieka.

## 6. Sprawdź wyrażenia kulturowe

- Przysłowia i idiomy wyjaśnij lub zamień na bliskie wyrażenie
- Sprawdź, czy życzenia sezonowe, święta, wyrażenia religijne pasują do kultury odbiorcy
- Formy grzecznościowe i zwroty dostosuj do miejscowego zwyczaju, także kolejność imienia i nazwiska
- Przenośnie, żarty, hasła reklamowe tłumacz intencją, nie dosłownie
- Sprawdź, czy skojarzenia kolorów, liczb, zwierząt nie mają innego znaczenia

W razie wątpliwości poproś AI o wyjaśnienie, jak odbierze to miejscowy czytelnik, a decyzję zostaw człowiekowi.

## 7. Człowiek sprawdza na końcu

- Osoba znająca oryginał i tłumaczenie sprawdza błędy znaczenia, braki i zbędne dopowiedzenia
- Sprawdź spójność terminologii i stylu oraz czy tekst można opublikować lub wysłać
- Ustal terminologię w słowniczku i zapisz, kto co poprawił

ISO 17100:2015 to norma określająca wymagania jakościowe dla usług tłumaczeniowych; surowe wyniki tłumaczenia maszynowego nie są nią objęte. Tłumaczenie AI traktuj jako wersję roboczą i używaj dopiero po kontroli człowieka.

## Podsumowanie

- Ustal cel i odbiorcę, korzystaj z założeniem, że człowiek sprawdzi na końcu
- Przekazuj oryginał z zachowaniem struktury i kontekstu, określ terminologię, styl i zapis
- Nazwy własne i liczby porównuj z oryginałem obok siebie
- Tłumaczenie zwrotne służy do sprawdzania przesunięć znaczenia, nie do oceny stylu
- Wyrażenia kulturowe sprawdzaj pod kątem odbioru przez miejscowego czytelnika

## Źródła

- ISO, „ISO 17100:2015 Translation services — Requirements for translation services”: [strona](https://www.iso.org/standard/59149.html) (sprawdzono: 2026-12-13)
- DeepL, „API Documentation”: [strona](https://developers.deepl.com/docs) (sprawdzono: 2026-12-13)
- Google Cloud, „Creating and using glossaries (Advanced)”: [strona](https://cloud.google.com/translate/docs/advanced/glossary) (sprawdzono: 2026-12-13)
