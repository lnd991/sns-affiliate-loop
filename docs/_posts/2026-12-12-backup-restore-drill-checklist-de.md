---
layout: post
title: "Checkliste für Backup-Wiederherstellungsübung"
description: "Um Daten auf dem PC oder in der Cloud zu schützen, werden Backup-Ziel, Speicherort, Häufigkeit, Generationen, Wiederherstellungstest, Schlüssel, Aufzeichnungen und Verbesserungen bei Fehlern geprüft."
category: device
translation_key: backup-restore-drill-checklist
lang: de
permalink: /de/2026/12/12/backup-restore-drill-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-452.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/dp/B08N4TY6RV/?tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Dass ein Backup eingerichtet ist und dass benötigte Daten zurückgewonnen werden können, sind zwei verschiedene Dinge. Bei der Wiederherstellungsübung werden die aktuellen Daten nicht beschädigt, sondern an einen anderen Ort zurückgespielt, die Datei geöffnet und Inhalt sowie Berechtigungen geprüft.

## Ziel und Zielsetzung

| Punkt | Zu prüfendes |
| --- | --- |
| Wichtige Daten | Ort von Arbeitsdaten, Rechnungen, Verträgen, Qualifikationen, Haushaltsbuch, Fotos, Kundendokumenten, laufenden Projekten, Informationen zur Passwortwiederherstellung |
| Ausgeschlossene Daten | Was nicht gebackupt wird, was in anderen Systemen gespeichert wird, was nicht abrufbar ist, eindeutig benennen |
| Zeitraum, dessen Verlust problematisch ist | Bis zu welchem Zeitpunkt zurückgekehrt werden muss. Direkt nach Änderung, Vortag, Vorwoche oder aktuelle Version |
| Zulässige Ausfallzeit | Zeit, die bis zur Datenwiederherstellung und Wiederaufnahme der Arbeit tolerierbar ist. Numerische Werte unterscheiden gemessene Ergebnisse und Anforderungen |
| Speicherhäufigkeit | Automatisch oder manuell, täglich oder wöchentlich, bei Änderung, vor dem Versand usw. Sowohl aktuelle Version als auch ältere Generationen |
| Aufbewahrungsdauer | Wie viele Generationen, Tage oder Monate bleiben. Zeitraum bis falsches Löschen oder defekte Backups auffallen |
| Speicherort | PC-intern, extern, NAS, Cloud, anderer Dienst. Nicht gleichzeitig bei einem einzigen Ausfall verloren gehen |

Die „3-2-1-Regel“ für wichtige Daten, die von der IPA vorgestellt wird, bestätigt, dass Daten dreifach gehalten, auf zwei verschiedenen Medientypen gebackupt und davon einer außerhalb des Standorts aufbewahrt wird. Die Lesart ist ein operatives Datum plus zwei Backups. An die Anforderungen der Organisation und das akzeptable Risiko angepasst.

## Backup-Status prüfen

1. Letzter erfolgreicher Zeitpunkt, Fehlerprotokoll, Zielordner, Zielanwendung, Ausschluss-Einstellungen, Kapazität und Status der automatischen Ausführung prüfen.
2. Unterscheiden zwischen „ausgeführt“ und „wiederherstellbar“. Nicht mit dem Erfolgsprotokoll abschließen.
3. Sowohl die aktuelle Version als auch eine etwas ältere Generation auf Lesbarkeit prüfen. Ob falsches Löschen oder Dateibeschädigung bewältigt werden kann.
4. Bei Verschlüsselung den Aufbewahrungsort und die Beschaffungsmethode des Wiederherstellungsschlüssels, Passworts und Wiederherstellungscodes prüfen. Vermeiden, dass der Schlüssel nur auf dem verlorenen Medium liegt.
5. Freigabeeinstellungen, Authentifizierung, Kapazität, Synchronisationsabschluss, Offline-Speicherung und regelmäßiges Entfernen bei Cloud, NAS und externen Medien prüfen.
6. Ob die Handhabung von personenbezogenen Daten, Geschäftsinformationen, Verträgen, Aufbewahrungsfrist und sichere Entsorgung den internen Vorschriften entspricht, prüfen.

## Wiederherstellungsübung

1. Wichtige Datei für die Übung auswählen. Wenn möglich, kürzlich geänderte Dateien, komplexe Formate, große Dateien und Dateien mit Berechtigungseinschränkungen einschließen.
2. Das Original vor der Übung nicht verändern, den Wiederherstellungsort auf einen leeren anderen Ordner, ein anderes Laufwerk, einen anderen PC oder ein anderes Konto setzen. Nicht in das Original überschreiben.
3. Datei aus dem Backup zurückspielen, wiederhergestellte Datei öffnen. Bearbeiten, Speichern, erforderlicher Anwendungsstart, Links, Anhänge, Berechtigungen auf Nutzbarkeit prüfen.
4. Inhalt, Änderungsdatum, Größe, Anhänge, Bilder, Tabellen, Kommentare, erforderliche Versionen der ausgewählten Datei vergleichen. Wenn möglich, Prüfsummen oder Vergleichstools verwenden. Nur den verglichenen Bereich melden.
5. Auf welchen Zeitpunkt zurückgekehrt wurde, aufzeichnen. Falls nicht die aktuelle Version, den Umfang der verlorenen Änderungen prüfen.
6. Fehlgeschlagene Ziele, Fehler, mutmaßliche Ursachen, Gegenmaßnahmen, nächsten Übungstag aufzeichnen. Bei nicht verifizierbarem Ergebnis nicht als bestanden markieren.
7. Durch die Übung erstellte Wiederherstellungsdaten und Testdaten getrennt vom Original auf organisatorische Weise sicher löschen.

## Bedingungen, um Fehler zu vermeiden

- Backup vorhanden, aber Öffnen oder Inhalt nicht geprüft.
- Backup und Original auf derselben Festplatte, demselben Konto oder im selben Betroffensegmentsbereich von Ransomware.
- Nur die aktuelle Version zurückspielen, keine ältere Generation für falsches Löschen oder defekte Dateien vorhanden.
- Masterpasswort des Passwortmanagers, Authentifizierung, Wiederherstellungsinformationen vom Backup-Ziel ausgenommen.
- Cloud „Papierkorb“ oder Synchronisationslöschung mit unveränderlichem Backup, anderem Dienst, außerhalb des Standorts verwechseln.
- Im Training das Produktionssystem überschreiben oder Trainingsdaten in die Produktion mischen.
- Wiederherstellungsverfahren nur im Gedächtnis einer bestimmten Person vorhanden.

## Zusammenfassung

Wichtiger als die Existenz des Backups ist, dass benötigte Daten zu dem festgelegten Zeitpunkt, an dem festgelegten Ort, mit den geprüften Verfahren zurückgespielt werden können. Das Ergebnis des Trainings und das Nächste zu korrigierende aufzeichnen und regelmäßig wiederholen.

## Quellen

- Unabhängige Verwaltungsstelle Informationsverarbeitungsförderungsorganisation „Informationssicherheitsmaßnahmen im Alltag“ Regelmäßige Backups und 3-2-1-Regel: [Seite](https://www.ipa.go.jp/security/anshin/measures/everyday.html) (geprüft am: 2026-12-12)
- JPCERT-Koordinationszentrum „Wenn Sie Ziel eines Eindring-Ransomware-Angriffs geworden sind, lesen Sie diese FAQ“ Wiederherstellung von Schäden: [Seite](https://www.jpcert.or.jp/magazine/security/ransom-faq.html) (geprüft am: 2026-12-12)
