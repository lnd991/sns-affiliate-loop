---
layout: post
title: "E-Mail-Filtereinstellungen für geschäftliche E-Mails – von der Ordnerstruktur bis zur Reihenfolge der Regeln"
description: "Wenn Sie geschäftliche E-Mails mit Ordnern oder Labels organisieren, haben wir die Schritte zusammengefasst: Zuerst die Klassifizierung entwerfen, Regeln basierend auf Absenderdomain und Betreff erstellen, Reihenfolge und Anwendungsbereich testen. Auch die Grenze zwischen automatisierten und von Menschen zu lesenden E-Mails wird geklärt."
category: business
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-844.svg
translation_key: email-filter-rules
lang: de
permalink: /de/2026/12/12/email-filter-rules/
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%83%93%E3%82%B8%E3%83%8D%E3%82%B9%E3%83%A1%E3%83%BC%E3%83%AB&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Wenn Anfragen, Rechnungen, Lieferungen und Benachrichtigungen im selben Posteingang eingehen, gehen die zu lesenden E-Mails unter. Wir ordnen die Schritte: Zuerst die Klassifizierung festlegen, dann die Regeln klein erstellen und testen.

## Zuerst die Ordnerstruktur festlegen

Gmail unterteilt nach „Labels“, Outlook nach „Ordnern“. Gmail-Labels unterscheiden sich von Ordnern (Gmail-Hilfe). Zuerst legen Sie grobe vier Systeme fest.

- Geschäftspartner: je Firmenname
- Projekt: laufende Arbeiten
- Verwaltung: Rechnungen, Verträge, Steuern, Bank
- Quittungen und Benachrichtigungen: nur zum Lesen

Projektnamen schreiben Sie wie „2026_12_Kundenname_Produktion“ mit Jahr-Monat und Gegenstück und halten die Schreibweise einheitlich. Teilen Sie nicht von Anfang an zu fein auf, sondern halten Sie es auf 10–15 Ordner.

## Bedingungen aus Absenderdomain und Betreff erstellen

Bedingungen aus der Kombination „von wem“ und „Wörter im Betreff“ sind leicht zu handhaben. Ist die Domain des Geschäftspartners example.co.jp, kombinieren Sie from:(@example.co.jp) mit subject:(Rechnung OR Kostenvoranschlag). Japanische Betreffe wie „Rechnung“, „Zahlungsaufforderung“, „Kostenvoranschlag“, „Lieferung“ schwanken in der Schreibweise, daher fügen Sie denkbare Varianten mit OR zusammen.

In Gmail testen Sie die Bedingung im Suchfeld, sehen sich das Ergebnis an und klicken dann auf „Filter erstellen“. Suchoperatoren wie from:, subject:, has:attachment, filename:pdf sind verwendbar. In Outlook erstellen Sie eine neue Regel unter „Einstellungen“ → „E-Mail“ → „Regeln“, legen „Absender“ oder „Betreff“ als Bedingung fest und „In Ordner verschieben“ als Aktion.

## Übermäßiges Sortieren vermeiden

Wenn Sie nur nach Absender sortieren, landen Newsletter, automatische Benachrichtigungen, Rechnungen und Antworten desselben Unternehmens alle am selben Ort. Schränken Sie das zu verschiebende Ziel ein, und die folgenden E-Mails bleiben im Posteingang.

- Laufende Projekte, bei denen Antwort oder Entscheidung nötig ist
- Verträge, Betrags-, Frist- oder Lieferänderungen
- Erstkontakt von einer neuen Person
- Zahlungs-, Bank-, Steuer- oder rechtliche Benachrichtigungen
- Kontakte mit personenbezogenen Daten oder Anhängen

Spam-Erkennung oder Löschung führen Sie nicht per Regel durch, sondern überlassen sie den Funktionen des Dienstes und der Absenderblockierung. Erstellen Sie auch keine Weiterleitungsregeln, es sei denn, es gibt einen klaren Zweck, da sie zu Informationslecks oder Fehlversand führen können. Die Gmail-Hilfe weist darauf hin, dass Weiterleitungsfilter nur auf neue E-Mails angewendet werden. Wenn nötig, bestätigen Sie Empfänger und Berechtigungen und senden Sie auf sichere Weise. Zur Vorabprüfung vor dem Versand ist auch die Checkliste zur Verhinderung von Fehlversand von E-Mails hilfreich.

## Gelesen und ungelesen sowie Archiv unterscheiden

Die Aktion des Sortierens ist nicht nur „Verschieben“.

- Quittungen und Benachrichtigungen: In Label oder Ordner verschieben und als gelesen markieren
- Rechnungen und wartende Antworten: Verschieben, aber ungelesen lassen, bis sie bearbeitet sind
- Nur lesbare Newsletter: Aus dem Posteingang auslagern und archivieren, bei Bedarf nur über Label ansehen

Im Gmail-Filter können gelesen/ungelesen und Archiv als Aktion gewählt werden, Outlook kombiniert „In Ordner verschieben“ und „Als gelesen markieren“. E-Mails, die leicht übersehen werden, lassen Sie ungelesen.

## Reihenfolge und Test überprüfen

Outlook-Regeln werden in der Listenansicht von oben nach unten angewendet; ist „Weitere Regeln stoppen“ aktiv, wird nur die erste übereinstimmende Regel ausgeführt. Konkrete Bedingungen oben, breite Bedingungen unten.

Nach der Einstellung vergewissern Sie sich in folgender Reihenfolge:

1. Senden Sie eine Test-E-Mail an sich selbst mit verändertem Betreff und Absender
2. Sehen Sie vor der Anwendung auf bestehende E-Mails im Suchergebnis, ob zu viele Ziele erfasst werden
3. Prüfen Sie eine Woche lang täglich das Verschiebungsziel und den Lesestatus; bei Fehlzuordnung die Bedingung eingrenzen oder die Regel stoppen

## Bei zu vielen Ordnern durch Suche ersetzen

Es gibt Fälle, in denen die Suche schneller ist als das Suchen, „wo es eingeordnet wurde“.

- from:client.co.jp subject:Rechnung
- has:attachment filename:pdf newer_than:30d
- label:Quittungen after:2026/01/01

Bei der Japanisch-Suche achten Sie auf Schreibschwankungen des Firmennamens (mit/ ohne „Kabushiki-gaisha“, Voll- und Halbzeichen) und versuchen Sie es mit der tatsächlichen Schreibweise der eingetroffenen E-Mail. Häufig verwendete Suchen notieren Sie sich. Überprüfen Sie einmal im Monat die Anzahl der E-Mails pro Ordner und Regeln, die zu viel bewegen. In der Zeit der Steuererklärung oder Abrechnung erhöhen Sie die Ordner für Quittungen und Rechnungen und stellen sie zurück, wenn es ruhig geworden ist.

## Zusammenfassung

- Legen Sie zuerst die vier Klassifizierungssysteme fest und vereinheitlichen Sie die Namen
- Kombinieren Sie Absenderdomain und Betreff mit OR
- Wichtige E-Mails nur verschieben und ungelesen lassen
- Erstellen Sie enge Bedingungen und testen Sie eine Woche lang

Als weiterführende Lektüre: Die Checkliste zur Suche nach E-Mails und zur Ordnerorganisation – Labels und Suchbedingungen richtig nutzen

## Quellen

- Gmail-Hilfe „E-Mail-Filterregeln erstellen“: [Seite](https://support.google.com/mail/answer/6579?hl=ja) (geprüft am: 2026-12-12)
- Gmail-Hilfe „Labels in Gmail erstellen und verwalten“: [Seite](https://support.google.com/mail/answer/118708?hl=ja) (geprüft am: 2026-12-12)
- Gmail-Hilfe „Gmail-Suche verfeinern“: [Seite](https://support.google.com/mail/answer/7190?hl=ja) (geprüft am: 2026-12-12)
- Microsoft-Support „E-Mail-Nachrichten mithilfe von Regeln in Outlook verwalten“: [Seite](https://support.microsoft.com/en-us/office/manage-email-messages-by-using-rules-c24f5dea-9465-4df4-ad17-a50704d66c59) (geprüft am: 2026-12-12)
