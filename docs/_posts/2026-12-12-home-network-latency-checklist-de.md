---
layout: post
title: "Checkliste vor Messung und Lesart der Verzögerung (Ping-Wert) im Heimnetzwerk"
description: "Bevor Sie die Verzögerung Ihrer Heimleitung messen, ordnen wir die Schritte zum Prüfen von sechs Punkten: Ziel der Ping-Messung, Vergleich kabelgebunden/kabellos, Tageszeit, Jitter, Ursacheneingrenzung, Aufzeichnung."
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-978.svg
translation_key: home-network-latency-checklist
lang: de
permalink: /de/2026/12/12/home-network-latency-checklist/
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

Unregelmäßigkeiten wie abgebrochene Sprache in Webkonferenzen oder eine um einen Takt verzögerte Bedienung sind allein mit Download- und Upload-Geschwindigkeit nicht erklärbar. Zu betrachten ist die Verzögerung (Ping-Wert) und deren Streuung (Jitter). Der Ping-Wert drückt die Hin- und Rückfahrzeit kleiner Daten in Millisekunden (ms) aus; je kleiner, desto schneller die Reaktion. Für das Verfahren der Geschwindigkeitsmessung lesen Sie auch die Checkliste vor der Geschwindigkeitsmessung des Heimnetzwerks, für die Eingrenzung von Störungen die Checkliste vor der Eingrenzung bei Störungen des Heimnetzwerks, und wenn das WLAN verdächtig ist, die Checkliste zur Überprüfung der Funkstörung des WLAN.

Vor der Messung möchten Sie entscheiden: „Was muss gemessen werden, um die Ursache zu erkennen?“ Ein einmaliger Blick auf den Ping-Wert zeigt nicht, ob die Ursache WLAN, Leitung oder Server ist. Angleichung von Ziel und Bedingungen macht die Zahlen zum Entscheidungsmaterial.

## Zu prüfende Punkte vor der Anschaffung

Schreiben Sie vor der Messung die folgenden sechs Punkte in ein Memo oder eine Tabelle.

| Zu prüfender Punkt | Was Sie prüfen |
| --- | --- |
| Ziel | Worauf senden Sie Ping? Haben Sie drei Stufen festgelegt und notiert – Router, externer stabiler Server, genutzter Dienst? |
| Vergleich kabelgebunden/kabellos | Haben Sie die LAN-Kabel-Endgeräte und WLAN-Endgeräte bzw. Frequenzbänder festgelegt und können Sie dasselbe Ziel messen? |
| Tageszeit | Haben Sie Tageszeiten festgelegt – Wochentag mittags, abendliche Stoßzeit, Feiertag – und können Sie unter denselben Bedingungen vergleichen? |
| Jitter | Haben Sie entschieden, nicht nur den Mittelwert zu sehen, sondern auch die Differenz von Maximal- und Minimalwert und den Paketverlust? |
| Ursacheneingrenzung | Haben Sie die Reihenfolge festgelegt, welchen der Endgeräte, Routers, ONU (Glasfaserterminal), Leitungs- oder Zielservers Sie verdächtigen? |
| Aufzeichnung | Haben Sie eine Tabelle vorbereitet, um Datum/Uhrzeit, Ziel, kabelgebunden/kabellos, Mittel/Max/Min und Verlustrate zu hinterlassen? |

## Nach der Messung

Erhöhen Sie bei der Messung die Anzahl. Unter Windows `ping -n 20 example.com`, unter macOS oder Linux `ping -c 20 example.com`. Senden Sie zuerst mit `ping 192.168.1.1` zum Standardgateway, dann zum externen Server – dann sieht man, von wo die Verzögerung zunimmt. Um den Pfad zu verfolgen, verwenden Sie unter Windows `tracert example.com`, unter macOS oder Linux `traceroute example.com`.

Die grundlegende Lesart ist, die Stelle zu verdächtigen, an der die Differenz auftritt. Wenn das Gateway langsam ist oder Verlust auftritt, verdächtigen Sie den Abschnitt zwischen Endgerät und Router (WLAN oder Kabel). Ist das Gateway schnell, aber außen langsam, sind Kandidaten jenseits des Routers (ONU, Leitung, Provider, Server). Verbessert es sich bei Kabel, liegt es auf der WLAN-Seite; verschlechtert es sich nur zu bestimmten Tageszeiten, verdächtigen Sie Leitung oder gleichzeitige Nutzung.

Auch wenn der Mittelwert niedrig ist, brechen die Konferenzgeräusche bei großem Jitter oder Verlust ab. Sehen Sie nicht nur den Mittelwert, sondern auch den schlechtesten Wert und die Verlustrate. Da die benötigte Verzögerung je nach Verwendungszweck und App variiert, ist es sicher, in Ihrer eigenen Nutzungssituation zu messen. Beim Ändern der Einstellungen ändern Sie nur eine Sache auf einmal und messen unter denselben Bedingungen nach.

## Zusammenfassung

- Legen Sie das Ziel in drei Stufen fest – Router, externer Server, genutzter Dienst – angleichen Sie die Bedingungen und messen Sie dann
- Sehen Sie nicht nur den Mittelwert, sondern auch die Differenz von Max und Min (Jitter) und den Paketverlust
- Verdächtigen Sie die Stelle, an der die Differenz auftritt, ändern Sie die Einstellungen einzeln, vergleichen Sie vorher und nachher unter denselben Bedingungen und hinterlassen Sie Aufzeichnungen

## Quellen

- Verbraucherschutzbehörde Japans, „Gesetz faire Produktkennzeichnung usw.“: [Seite](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (geprüft am: 2026-12-12)
- Ministerium für Gesundheit, Arbeit und Wohlfahrt Japans, „Leitfaden zur Förderung der richtigen Einführung und Umsetzung von Telearbeit“: [Seite](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (geprüft am: 2026-12-12)
