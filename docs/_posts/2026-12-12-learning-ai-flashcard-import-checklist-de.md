---
layout: post
title: "Checkliste, wenn KI-erstellte Flashcards in eine App importiert werden"
description: "Bevor Sie KI-generierte Karten in eine App importieren, prüfen wir anhand der Schritte: Exportformat, Trennzeichen, Zeichencode, Tags und Deckname, Dubletten und Überarbeitung nach dem Import."
category: learn
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-9029.svg
translation_key: learning-ai-flashcard-import-checklist
lang: de
permalink: /de/2026/12/12/learning-ai-flashcard-import-checklist/
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%25E3%2582%25AB%25E3%2583%25BC%25E3%2583%2589%25E3%2582%25B1%25E3%2583%25BC%25E3%2582%25B9%2F&link_type=text&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

Wenn Sie KI Flashcards erstellen lassen, kommt die Liste von Frage und Antwort als Gesprächstext oder als Markdown-Tabelle zurück. Wenn Sie sie einfach in die App einfügen, werden Überschriften oder Erläuterungstexte bis zur einen Karte zusammengefügt oder die Antwort spaltet sich mitten in der Zeile. Mit Checkliste vor dem Beginn des Flashcard-Imports die allgemeinen Hinweise und mit Flashcard-App-Auswahl die Mittel zum Importieren und Exportieren klären, lässt sich das zu Entscheidende eingrenzen.

## Exportformat festlegen

Prüfen Sie zuerst, welches Format die Importquelle lesen kann (CSV, Trennzeichen-getrennt, JSON, Markdown usw.), und wählen Sie bei mehreren das einfachste. Die Spalten Vorderseite, Rückseite, Tags, Deckname reichen oft aus, und die erste Zeile ist der Spaltenname. Das festgelegte Format schreiben Sie direkt in die Anweisung an die KI. „Erste Zeile ist front,back,tags,deck, Trennzeichen Komma, Antworten mit Komma oder Zeilenumbruch werden in Anführungszeichen gesetzt“ – so verringert sich der spätere Korrekturaufwand. Entfernen Sie vor dem Import die Vorworte, nummerierte Listen, Codeblöcke und Zusammenfassungen, die in die KI-Antwort gemischt sind, und vergewissern Sie sich, dass Anfang und Ende wirklich Karten sind.

## Trennzeichen vereinheitlichen

Das Trennzeichen ist eines von Komma, Tabulator oder Semikolon. Das japanische Lesenzeichen „、“ ist kein Trennzeichen, und ein halbes Komma innerhalb der Antwort spaltet dort die Spalte. Kommas oder Zeilenumbrüche innerhalb der Antwort setzen Sie in doppelte Anführungszeichen oder wandeln sie in Tab-getrennt um. Wenn Sie aus einer Markdown-Tabelle exportieren, entfernen Sie die Zeile mit nur Bindestrichen und Senkrechtstriche, entfernen Sie die Senkrechtstriche und überführen Sie jede Zelle in eine Spalte. Öffnen Sie es in einer Tabellenkalkulation und prüfen Sie, ob jede Zeile die gleiche Anzahl an Spalten hat.

## Zeichenfehler prüfen

Der Zeichencode ist auf UTF-8 abzustimmen. Wenn Sie in einer Tabellenkalkulation speichern, wird es Shift_JIS (CP932) und es treten Zeichenfehler wie „縺“ auf. Zirkelzahlen (①), Wellen-Dash (∼), Emojis, alte Kanji-Zeichen und systemabhängige Zeichen sind fehleranfällig, daher öffnen Sie die ersten, mittleren und letzten Zeilen und prüfen sie mit den Augen. Ein UTF-8-BOM kann dazu führen, dass vor dem ersten Spaltennamen ein unsichtbares Zeichen eingefügt wird; wenn die App dies ablehnt, speichern Sie ohne BOM neu.

## Tags und Decknamen vergeben

Tags sind Markierungen, um später einzugrenzen. Vergeben Sie nur wenige Tags mit festgelegter Bedeutung, wie Quellname, Kapitel, Erstellungsdatum, „KI“, „zur Überprüfung“, und vermischen Sie nicht Voll- und Halbbuchstaben oder Groß- und Kleinschreibung. Die Trennzeichen für mehrere Tags (Leerzeichen oder Semikolon) passen Sie an die App-Spezifikation an. Der Deckname sollte pro Fach oder Quelleinheit einer sein; eine zu fein auf Kapitel aufgeteilte Unterteilung erhöht den Aufwand beim Wiederholen über Kapitel hinweg. Vergewissern Sie sich vor dem Import in der Übersicht, dass Sie keinen Decknamen erstellen, der sich vom bestehenden nur durch Groß- und Kleinschreibung unterscheidet.

## Dubletten nicht importieren

Sortieren Sie vor dem Import die Datei und prüfen Sie, ob dieselbe Frage innerhalb der Datei vorkommt. Vergleichen Sie nicht nur exakt übereinstimmende, sondern ignorieren Sie führende und nachgestellte Leerzeichen, Voll- und Halbbuchstaben sowie das Vorhandensein von Satzzeichen; dann finden Sie auch Dubletten, die sich nur in der Schreibweise unterscheiden. Wenn Sie einem bestehenden Deck hinzufügen, exportieren Sie zuerst diesen Deck und vergleichen Sie die Fragen. Der Umgang mit Dubletten unterscheidet sich je nach App; beim Texte-Import von Anki wird beispielsweise standardmäßig eine Karte mit derselben ersten Spalte als „Aktualisierung“ behandelt, wodurch die vorhandene Antwort überschrieben werden kann. Prüfen Sie auf dem Importbildschirm, ob Sie „ignorieren“ oder „als separate Karte hinzufügen“ wählen können, legen Sie ein Backup an und probieren Sie es zuerst mit einer kleinen Menge in einem Test-Deck.

## Überarbeitung

Direkt nach dem Import zählen Sie, ob die Zeilenanzahl und die Kartenanzahl übereinstimmen, und öffnen Sie einige Karten am Anfang, in der Mitte und am Ende, um die Übereinstimmung von Vorder- und Rückseite, Zeilenumbrüche, Tags und Decknamen zu prüfen. Suchen Sie nach derselben Frage, um Dubletten zu vermeiden. Schließlich lernen Sie etwa fünf Karten durch und prüfen Sie, ob die Frage eindeutig ist und ob die Antwort mit dem Originalmaterial übereinstimmt. Bei Korrekturen ist es besser, die Originaldatei zu korrigieren und erneut zu importieren, als jede Karte in der App einzeln zu korrigieren, um dieselben Fehler zu vermeiden. Notieren Sie den korrigierten Inhalt und den Grund in einer Zeile, dann müssen Sie dieselbe Karte nicht erneut erstellen.

## Zusammenfassung

- Wählen Sie ein Format, das die Importquelle lesen kann, und legen Sie vor der KI-Ausgabe Spaltennamen, Trennzeichen und Anführungszeichen fest
- Entfernen Sie Vorworte und Codeblöcke und escapen Sie Kommas, Zeilenumbrüche und Senkrechtstriche mit Anführungszeichen oder Tabulatoren, um die Spaltenanzahl gleich zu halten
- Speichern Sie in UTF-8 und prüfen Sie Zirkelzahlen, Wellen-Dash, Emojis usw. am Anfang und am Ende
- Stimmen Sie die Schreibweise von Tags und Decknamen ab und vermeiden Sie ein Überhandnehmen im Vergleich zur bestehenden Übersicht
- Vergleichen Sie Dubletten vor dem Import normalisiert, legen Sie ein Backup an und importieren Sie eine kleine Menge in einen Test-Deck
- Überprüfen Sie nach dem Import die Kartenanzahl, Dubletten und Tags und korrigieren Sie die Originaldatei, um sie erneut zu importieren

## Quellen

- Anki Manual „Text Files“: [Seite](https://docs.ankiweb.net/importing/text-files.html) (geprüft am: 2026-12-13)
- RFC 4180 „Common Format and MIME Type for Comma-Separated Values (CSV) Files“: [Seite](https://www.rfc-editor.org/rfc/rfc4180) (geprüft am: 2026-12-13)
- Unicode „FAQ - UTF-8, UTF-16, UTF-32 & BOM“: [Seite](https://www.unicode.org/faq/utf_bom.html) (geprüft am: 2026-12-13)
