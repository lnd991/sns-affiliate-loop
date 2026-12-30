---
layout: post
title: "Eingrenzungsverfahren bei langsamer Leitung während des Homeoffice"
description: "Wenn Sie während des Homeoffice eine langsame Leitung verspüren, ordnen wir die Schritte zur Eingrenzung der Ursachenkandidaten: Messmethode, Vergleich kabelgebunden/kabellos, Neustart des Routers, Anzahl der Verbindungen, Aufstellort."
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-463.svg
translation_key: home-network-slow-troubleshooting
lang: de
permalink: /de/2026/12/12/home-network-slow-troubleshooting/
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=home%20network%20slow%20troubleshooting&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Im Homeoffice wird „langsam“ – unterbrochene Webkonferenzen, Dateiuploads, die nicht fertig werden – oft unklar gelassen, ob die Leitung, das WLAN oder der Computer die Ursache ist. Ändern Sie zuerst nur eine Bedingung nach der anderen und grenzen Sie ein, wo die Geschwindigkeit abfällt.

### 1. „Langsam“ konkretisieren

Die benötigte Geschwindigkeit unterscheidet sich je nach Arbeit. Bei Webkonferenzen und dem Senden/Empfangen großer Dateien ändert sich das Empfinden auch bei derselben Leitung. Notieren Sie die folgenden drei Punkte:

- Wann, bei welcher Tätigkeit ist es langsam (Tageszeit, Arbeitsinhalt)
- Auf welchem Endgerät ist es langsam (PC, Smartphone usw.)
- Kabelgebunden oder kabellos

„Maximal 1 Gbps“ bei einer Glasfaserleitung ist der Höchstwert nach technischen Spezifikationen, kein Wert der tatsächlichen Effektivgeschwindigkeit. NTT Ost erklärt auch, dass es sich um einen Best-Effort-Service handelt, für den keine Mindestgeschwindigkeit garantiert wird. Vergleichen Sie Zahlen nur unter denselben Bedingungen gemessen.

### 2. Messen mit kabelgebundener Verbindung und vergleichen

Verbinden Sie den Laptop per LAN-Kabel mit dem Router und messen Sie dasselbe Site zur gleichen Tageszeit wie beim WLAN.

- Kabelgebunden schnell, nur WLAN langsam → Verdächtigen Sie WLAN (Funkwelle, Einstellung, Adapter)
- Auch kabelgebunden langsam → Verdächtigen Sie Leitung, Router, Provider

Mit diesem einen Vergleich ändert sich der nächste Prüfpunkt erheblich. NTT Ost empfiehlt auch, bei Verdacht auf WLAN als Ursache eine kabelgebundene Verbindung zu versuchen.

### 3. Messbedingungen angleichen

- Beenden Sie während der Messung Video-Streaming, Cloud-Synchronisation und große Downloads
- Prüfen Sie, ob residenten Sicherheitssoftware oder OS-Updates gleichzeitig laufen
- Führen Sie dieselbe Messung zu verschiedenen Tageszeiten mehrfach durch und sehen Sie Durchschnitt und schlechtesten Wert an
- Vergleichen Sie nicht nur ein Ergebnis, sondern an mehreren Messseiten

### 4. Router neu starten und Firmware prüfen

Schalten Sie den Router aus, warten Sie einige Minuten und schalten Sie ihn wieder ein. Bessert sich der Neustart, sind vorübergehende Last oder Verbindungsinkonsistenzen als Ursache denkbar. Bestätigen Sie gleichzeitig im Verwaltungsbildschirm, ob die Firmware auf dem neuesten Stand ist. NTT Ost weist ebenfalls darauf hin, dass eine veraltete Firmware die Geschwindigkeit beeinträchtigen kann.

### 5. Anzahl der Verbindungen und gleichzeitige Nutzung prüfen

Zählen Sie die gleichzeitig verbundenen Geräte – Smartphone, Fernseher, Spielkonsole, IoT-Haushaltsgeräte usw. TP-Link nennt als Prüfpunkte bei der Geschwindigkeitsmessung die Anzahl der Verbindungen und die Verbindungsart (kabelgebunden, 2,4 GHz, 5 GHz) sowie ob andere Geräte Downloads oder Video-Streaming ausführen. Falls erforderlich, schalten Sie nicht genutzte Geräte vorübergehend aus und messen Sie erneut.

### 6. Aufstellort und Funkstörung prüfen

- Steht der Router in einer Ecke hinter Wand oder Metallregal, in Bodennähe?
- Steht er in der Nähe von Mikrowelle, Großgeräten, Schnurlostelefon?
- Steht er am Fenster, einem Ort mit vielen WLANs der Nachbarschaft?
- Unterschieden sich die Ergebnisse zwischen 2,4 GHz und 5 GHz?

TP-Link nennt als Beispiele, den Aufstellort bei Großgeräten oder öffentlichen WLAN in der Nähe zu ändern, bei 2,4 GHz die Kanäle 1, 6, 11 zu fixieren, bei 5 GHz die Kanäle 36–44. Da die Wirkung von der Umgebung abhängt, urteilen Sie nach dem Messen unter denselben Bedingungen vor und nach der Änderung.

### 7. Verkabelung und Doppelrouter prüfen

- Ist das LAN-Kabel Kategorie 5e oder höher, ist der LAN-Port des PCs 1000BASE-T kompatibel (andernfalls ist 100 Mbps die Obergrenze)?
- Sind das Gerät des Providers und der eigene Router doppelt vorhanden?

### 8. Beim Provider beraten

Wenn auch nach all diesen Prüfungen kabelgebunden langsam ist und weder Neustart noch Tageszeitenwechsel eine Besserung bringen, kontaktieren Sie den Provider oder den Leitungsanbieter. Folgende Aufzeichnungen beschleunigen das Gespräch:

- Vertragsleitung und Tarif, Name des Providers, Modellnummer von Router und Modem
- Messdatum/Uhrzeit, Messseite und Ergebnis von kabelgebundenem und kabellosem WLAN
- Gleichzeitig verbundene Geräte und Nutzung während des Messzeitraums
- Ob es durch Neustart oder Firmware-Update verändert wurde
- Zeitpunkt und Häufigkeit des Auftretens, auf welchem Endgerät es auftritt

Wenn Sie nicht nur „es ist langsam“ sagen, sondern ob kabelgebunden langsam, nur zu bestimmten Tageszeiten oder nur an bestimmten Endgeräten, schreitet die Ursacheneingrenzung voran.

Wenn es auch kabelgebunden langsam ist und eine Beratung beim Provider keine Besserung bringt, ist auch eine Überprüfung des Leitungsvertrags selbst eine Option. Ein arbeitslose Router-Art (Heimrouter ohne Bauarbeiten) eignet sich auch für Umzüge oder vorübergehende Nutzung.

Als weiterführende Lektüre: Die Eingrenzungsverfahren bei nicht erhaltener IP-Adresse

## Quellen

- Ministerium für allgemeine Angelegenheiten Japans „Zur Messung der Qualität von Internetzugangsdiensten usw.“: [Ministerium für allgemeine Angelegenheiten Japans „Zur Messung der Qualität von Internetzugangsdiensten usw.“](https://www.soumu.go.jp/menu_seisaku/ictseisaku/quality_measurement/02kiban04_04000347.html) (geprüft am: 2026-12-12)
- NTT Ost „Punkte zur Verbesserung der Kommunikationsgeschwindigkeit“: [NTT Ost „Punkte zur Verbesserung der Kommunikationsgeschwindigkeit“](https://web113.ntt-east.co.jp/selfcheck/internet/speed.html) (geprüft am: 2026-12-12)
- TP-Link „Über die Geschwindigkeit des Routers“: [TP-Link „Über die Geschwindigkeit des Routers“](https://www.tp-link.com/jp/support/faq/690/) (geprüft am: 2026-12-12)
- TP-Link „Was tun, wenn das WLAN des Routers instabil ist?“: [TP-Link „Was tun, wenn das WLAN des Routers instabil ist?“](https://www.tp-link.com/jp/support/faq/722/) (geprüft am: 2026-12-12)
