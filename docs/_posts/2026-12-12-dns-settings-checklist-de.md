---
layout: post
title: "Wenn eine Seite nicht öffnet oder langsam ist – DNS-Einstellungen prüfen"
description: "Bestimmte Seiten öffnen sich nicht nur, seit Sie das WLAN gewechselt haben keine Verbindung besteht, nur die erste Anzeige ist langsam. Wenn es so ist, verdächtigen Sie DNS und bestätigen die Schritte: aktuellen Wert aufzeichnen, mit nslookup vergleichen, Cache löschen, temporäre DNS-Änderung und Rückgängigmachen."
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-926.svg
translation_key: dns-settings-checklist
lang: de
permalink: /de/2026/12/12/dns-settings-checklist/
affiliate: true
affiliate_link: "https://www.amazon.co.jp/dp/B0CDWRJ32Q/?tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Wenn eine Website nicht öffnet oder langsam ist, ist es nicht unbedingt ratsam, sofort die DNS-Einstellungen zu ändern. DNS ist der Mechanismus, der Domainnamen in IP-Adressen umwandelt. Trennen Sie zuerst ab, ob die Ursache DNS, die Leitung oder die Seitenbetreiberseite ist.

## Anhaltspunkte für Symptome, die auf DNS hindeuten

- Nur eine Seite öffnet sich nicht: Mögliche Störung der Seite oder Cache-Problem. Öffnen sich andere Seiten, verdächtigen Sie die Seitenbetreiberseite.
- Keine Seite öffnet sich: Mögliche DNS des Endgeräts, der Router oder die Leitung.
- Nur unmittelbar nach WLAN-Wechsel: DNS-Einstellungen pro Verbindungseinrichtung oder Einfluss eines VPN.
- Nur die erste Anzeige ist langsam: Mögliche Namensauflösung oder Cache.
- Der Inhalt ist schwer: Auch Leitung oder Server verdächtigen. Zur Messung siehe die Checkliste vor der Anschaffung zur Geschwindigkeitsmessung des Heimnetzwerks.

## Aktuelle DNS-Einstellung bestätigen

Unter Windows führen Sie in der Eingabeaufforderung `ipconfig /all` aus und sehen „DNS-Server“ an. Auch in der Einstellungs-App unter „Netzwerk und Internet“ > Adapter > „Zuweisung von DNS-Servern“ lässt es sich bestätigen, und mit PowerShell `Get-DnsClientServerAddress` lässt es sich auflisten.

Unter macOS ist es „Systemeinstellungen“ > „Netzwerk“ > Dienst > „Erweitert“ > „DNS“.

Notieren Sie die Werte zusammen mit einem Screenshot. Manuelle Einstellung, VPN und das „sichere DNS“ des Browsers können überschrieben sein.

## Router oder Betriebssystem – was hat Vorrang?

Auf dem Endgerät manuell angegebene DNS haben in der Regel Vorrang vor den vom Router verteilten DNS. Die Routereinstellung wirkt sich auf alle Endgeräte aus, und VPN oder das DoH des Browsers (DNS over HTTPS) können zusätzlich überschreiben. Ändern und notieren Sie jeweils eine Stelle. Auf der Routerseite kann auch die Checkliste vor der Änderung der DNS-Einstellungen des Routers hilfreich sein.

## Mit nslookup vergleichen

Mit `nslookup example.com` befragen Sie das aktuelle DNS, mit `nslookup example.com 8.8.8.8` vergleichen Sie es mit einem anderen DNS.

- Beide gleich: Nicht unbedingt DNS als Ursache.
- Nur das aktuelle fehlgeschlagen: Problem des aktuellen DNS oder der Route.
- Beide fehlgeschlagen: Möglichkeit der Domäne oder der Leitung.
- Jedes Mal langsam: Langsame Namensauflösung.

Notieren Sie Fehlermeldungen (timed out, Nonexistent domain usw.).

## Temporär auf öffentliches DNS umstellen

Zur Einordnung gibt es die Methode, 8.8.8.8 oder 1.1.1.1 zu versuchen. Notieren Sie den ursprünglichen Wert und versuchen Sie es an nur einem Gerät. Öffnet es sich dann, ist die Wahrscheinlichkeit hoch, dass DNS die Ursache ist; bestätigen Sie aber vor weiterer Nutzung die Datenschutzrichtlinie des Anbieters und die Auswirkungen auf interne Systeme, E-Mail und VPN, und stellen Sie es nach Erledigung zurück.

## DNS-Cache löschen

Unter Windows löschen Sie mit `ipconfig /flushdns` und bestätigen mit `ipconfig /displaydns`. Unter macOS bestätigen Sie nach Einstellungsänderung durch Neuverbindung des Netzwerks oder durch Neustart.

## Vor der Änderung zu bestätigende Punkte

- Was möchten Sie beheben?
- Wert vor der Änderung und Rückgängigmachung
- Betroffener Gerätekreis
- Empfohlene Einstellung des Providers
- Auswirkungen auf interne Systeme, E-Mail, VPN

Ohne Zweck und nur mit dem Gedanken „vielleicht wird es schneller“ zu ändern, macht die Ursache nicht mehr nachvollziehbar.

## Sicherheitshinweise

DoH verschlüsselt Anfragen über HTTPS und verhindert Abhören. Wenn aber das eigenständige DoH des Browsers verwendet wird, scheint die DNS-Einstellung des Betriebssystems nicht zu wirken. Beim öffentlichen DNS wird der abgefragte Name an den Anbieter übermittelt; lesen Sie daher die Erklärung des Anbieters zum Umgang mit Aufzeichnungen. Es ist auch wichtig, nicht leichtfertig „DNS-Beschleunigung“-Tools zu installieren.

## Mögliche Störung auf Seitenbetreiber- oder Providerseite

Bei nur einer Seite sehen Sie sich die Störungsmeldungen der Seite an und versuchen Sie es über eine andere Leitung wie Tethering. Öffnen sich gar keine Seiten, sehen Sie sich die Störungsmeldungen des Providers an und starten Sie den Router nur einmal neu. Wiederholtes Zurücksetzen ist weniger sinnvoll; notieren Sie das Ergebnis der Einordnung und fragen Sie beim Provider nach.

## Zusammenfassung

- Symptome heranziehen, um DNS als Ursache einzugrenzen
- Aktuellen Wert notieren, bevor Sie ändern
- Mit nslookup ein anderes DNS vergleichen
- Temporäre Änderung rückgängig machen
- Auf Überschreibung durch DoH oder VPN achten

## Quellen

- JPNIC „Was ist DNS“: [Seite](https://www.nic.ad.jp/ja/basics/beginners/dns.html) (geprüft am: 2026-12-12)
- Apple „Die „DNS“-Einstellungen auf dem Mac ändern“: [Seite](https://support.apple.com/ja-jp/guide/mac-help/mh14127/mac) (geprüft am: 2026-12-12)
- Microsoft „ipconfig“: [Seite](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-commands/ipconfig) (geprüft am: 2026-12-12)
- Microsoft „nslookup“: [Seite](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-commands/nslookup) (geprüft am: 2026-12-12)
- Microsoft „Get-DnsClientServerAddress“: [Seite](https://learn.microsoft.com/ja-jp/powershell/module/dnsclient/get-dnsclientserveraddress) (geprüft am: 2026-12-12)
- Microsoft „Den DNS-Client über HTTPS (DoH) unter Windows Server 2022 sichern“: [Seite](https://learn.microsoft.com/ja-jp/windows-server/networking/dns/doh-client-support) (geprüft am: 2026-12-12)
