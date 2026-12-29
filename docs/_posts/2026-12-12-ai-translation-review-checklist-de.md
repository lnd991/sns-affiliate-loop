---
layout: post
title: "Checkliste vor der Nutzung von KI-Übersetzung"
description: "Bevor Sie KI-Übersetzung den Quelltext übergeben, werden die Übergabe des Quelltexts, die Festlegung von Terminologie und Stil, der Abgleich von Eigennamen und Zahlen, die Rückübersetzung, kulturelle Formulierungen und die abschließende Prüfung durch Menschen der Reihe nach durchgeführt."
category: ai
translation_key: ai-translation-review-checklist
lang: de
permalink: /de/2026/12/12/ai-translation-review-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1307.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIO5B+B1PKVM+1JUK+1HL85U"
affiliate_advertiser: "Value AI Writer"
---

KI-Übersetzung ermöglicht zwar die schnelle Erstellung von Entwürfen für Unterlagen oder E-Mails, lässt jedoch Weglassungen, Terminologieunterschiede und unnatürliche Formulierungen zurück. Bei Dokumenten für Geschäftspartner oder veröffentlichten Texten reduziert eine festgelegte Prüfreihenfolge vor der Nutzung Übersehenes. Zur Tool-Auswahl lesen Sie auch die Checkliste zur Auswahl von KI-Schreibwerkzeugen, zum Umgang mit vertraulichen Informationen die Checkliste zur sicheren Nutzung von KI-Chat.

## 1. Zweck und Leserschaft festlegen

- Entwurf für den internen Gebrauch, Dokument für Kundinnen oder veröffentlichter Artikel
- Sind die Lesenden mit dem Fachgebiet vertraut oder lesen sie es zum ersten Mal?
- Wo dürfen keine Fehler vorkommen, etwa Beträge, Daten, Vertragsbedingungen oder sicherheitsrelevante Anweisungen?

Legen Sie zuvor fest, ob es sich um einen Entwurf oder ein fertiges Produkt handelt.

## 2. Quelltext unverändert übergeben

- Struktur von Überschriften, Absätzen, Tabellen und Aufzählungszeichen nicht zerstören
- Kontext und Begriffserklärungen hinzufügen
- Anweisung und Quelltext klar trennen, etwa mit „Das Folgende ist der Quelltext“
- Lange Dokumente nach Abschnitten teilen, aber dasselbe Glossar jedes Mal hinzufügen
- Tippfehler im Quelltext nicht eigenmächtig korrigieren. Sinn verändernde Korrekturen mit dem Ersteller abklären

Vertrauliche Informationen oder personenbezogene Daten werden nicht unverändert eingefügt, sondern ersetzt oder es wird ein Tool genutzt, das nicht zum Lernen verwendet wird.

## 3. Terminologie und Stil festlegen

- Zu übersetzende und nicht zu übersetzende Begriffe (Produktnamen, Code, URLs) festlegen
- Derselbe Begriff einheitlich übersetzen (Beispiel: workspace wird zu „Arbeitsbereich“)
- Stil festlegen (Desu-Masu-Form / Da-Dearu-Form, Ehrenwörter, Ich-Form)
- Ausgabeformat und Schreibweise festlegen (Markdown beibehalten, 13.12.2026, 1.000 EUR)

Die DeepL-API kann über Glossare, Stilregeln und Translation Memory Ausdrücke festlegen, Google Cloud Translation kann über Glossare Produktnamen oder zweideutige Wörter festlegen.

Beispiel für eine Auftragsanfrage:

> Bitte übersetzen Sie den folgenden Japanischen Text ins Englische. Die Lesenden sind Geschäftspartner im Ausland, der Stil ist ein höfliches Geschäftsdokument. „Angebot“ wird einheitlich mit „quotation“, „Lieferung“ mit „delivery“ übersetzt, Beträge, Daten und Modellnummern werden nicht geändert. URLs und Produktnamen werden nicht übersetzt, unklare Punkte werden mit „[zur Prüfung]“ gekennzeichnet.

## 4. Eigennamen und Zahlen abgleichen

Nicht nur die Übersetzung lesen, sondern den Quelltext daneben legen und Punkt für Punkt abgleichen.

| Zu prüfender Punkt | Zu sehendes |
| --- | --- |
| Personennamen, Firmennamen, Produktnamen | Schreibweise unverändert, mit der offiziellen Schreibweise übereinstimmend |
| Modellnummern, Codes, URLs | Nicht übersetzt, keine Symbole verloren |
| Beträge, Prozentsätze | Stellen, Dezimalstelle, Währungssymbol, Vollbreit- und Halbzeichen unverändert |
| Daten, Zeiträume | Reihenfolge von Jahr, Monat, Tag, Vorher-Nachher der Frist, Wochentag nicht verschoben |
| Verneinung, Bedingung | „Nicht“ und „im Falle von“ nicht umgekehrt |

Zahlen werden im Quelltext und in der Übersetzung nach dem gleichen Wert gesucht, Personennamen oder Produktnamen werden auf der offiziellen Website nach der Schreibweise gesucht.

## 5. Rückübersetzung zur Vergewisserung

Bei der Rückübersetzung wird der übersetzte Text wieder in die Ausgangssprache zurückübersetzt und geprüft, ob die Bedeutung mit dem Quelltext übereinstimmt.

- Nur für wichtige Absätze wie Verträge, Beträge, Abläufe
- Subjekt, Verneinung, Bedingung, Zeitform, Menge nicht verändert
- Der Text muss nicht exakt gleich zum Quelltext werden, es geht um die Suche nach Bedeutungsabweichungen
- Nicht für die Beurteilung von Stil und Natürlichkeit verwenden

Abweichende Stellen werden zum Quelltext zurückgeführt und neu übersetzt oder mit Menschen abgeklärt.

## 6. Kulturelle Formulierungen prüfen

- Sprichwörter und Redewendungen werden erklärt oder durch ähnliche Ausdrücke ersetzt
- Saisonale Grüße, Feiertage, religiöse Ausdrücke werden auf die Kultur der Lesenden abgestimmt
- Anreden und Ansprachen werden den lokalen Gepflogenheiten angepasst, einschließlich der Namensfolge
- Vergleiche, Witze, Werbeslogans nicht wörtlich übersetzen, sondern die Absicht priorisieren
- Farben, Zahlen, Tiere auf andere Bedeutungen hin prüfen

Im Zweifel lassen Sie die KI erklären, wie der Ausdruck bei den Lesenden vor Ort ankommt, und Menschen entscheiden.

## 7. Abschließende Prüfung durch Menschen

- Eine Person, die sowohl Quelltext als auch Übersetzung lesen kann, prüft auf Bedeutungsfehler, Auslassungen und überflüssige Ergänzungen
- Terminologie und Stil sind einheitlich, der Ausdruck ist für Veröffentlichung oder Versand geeignet
- Festgelegte Übersetzungen werden ins Glossar zurückgeführt, es wird festgehalten, wer wo korrigiert hat

ISO 17100:2015 ist eine Norm, die Qualitätsanforderungen für Übersetzungsdienste festlegt, die Rohausgabe maschineller Übersetzung ist ausgenommen. KI-Übersetzungen werden als Entwurf behandelt und nach Prüfung durch Menschen verwendet.

## Zusammenfassung

- Zweck und Leserschaft festlegen, unter der Voraussetzung der abschließenden Prüfung durch Menschen verwenden
- Quelltext mit Struktur und Kontext übergeben, Terminologie, Stil und Schreibweise festlegen
- Eigennamen und Zahlen mit dem Quelltext abgleichen
- Rückübersetzung zur Überprüfung von Bedeutungsabweichungen nutzen, nicht für die Stilbeurteilung
- Kulturelle Formulierungen aus der Perspektive der Lesenden vor Ort betrachten

## Quellen

- ISO „ISO 17100:2015 Translation services — Requirements for translation services“: [Seite](https://www.iso.org/standard/59149.html) (geprüft am: 2026-12-13)
- DeepL „API Documentation“: [Seite](https://developers.deepl.com/docs) (geprüft am: 2026-12-13)
- Google Cloud „Creating and using glossaries (Advanced)“: [Seite](https://cloud.google.com/translate/docs/advanced/glossary) (geprüft am: 2026-12-13)
