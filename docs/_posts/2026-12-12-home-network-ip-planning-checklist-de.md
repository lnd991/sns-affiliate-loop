---
layout: post
title: "Checkliste vor der Planung von IP-Adressen im Heimnetzwerk"
description: "Bevor Sie IP-Adressen im Heimnetzwerk fixieren, fassen wir die Schritte zum Prüfen von sechs Punkten zusammen: zu fixierende Geräte, DHCP-Bereich, Vermeidung von Dubletten, Art der Aufzeichnung, Auswirkungen bei Änderungen, Rückgängigmachung."
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-793.svg
translation_key: home-network-ip-planning-checklist
lang: de
permalink: /de/2026/12/12/home-network-ip-planning-checklist/
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Im Homeoffice nehmen PC, NAS, Drucker und intelligente Haushaltsgeräte zu, und IP-Adressen ändern sich bei jedem Neustart, sodass gemeinsame Ordner oder Drucker nicht mehr sichtbar sind. Das Fixieren der Adresse stabilisiert; beginnen Sie aber ohne festgelegten Bereich und Aufzeichnung, ist das später Ursache für Dubletten und „keine Verbindung“. Listen Sie vor der Arbeit mit der Checkliste vor der Erstellung eines Netzwerkplans die Geräte auf; für den Eingang zum Einstellungsbildschirm die Checkliste für die Ersteinstellung im Routerverwaltungsbildschirm; und wenn Sie NAS fixieren möchten, lesen Sie auch die Checkliste vor der Auswahl eines NAS – dann wird das Festzulegende geordnet.

Es gibt im Wesentlichen zwei Fixiermethoden: die direkte IP-Adresseneinstellung am Gerät und die Zuweisung derselben Adresse an eine MAC-Adresse per DHCP-Reservierung am Router. Letztere sammelt die Einstellungen beim Router und lässt sich leichter korrigieren, wenn ein Gerät getauscht wird; prüfen Sie daher zuerst, ob die Reservierung ausreicht.

## Zu prüfende Punkte vor der Anschaffung

| Zu prüfender Punkt | Was Sie prüfen |
| --- | --- |
| Zu fixierende Geräte | Haben Sie alle Geräte aufgelistet, bei denen eine Adressänderung problematisch ist, wie NAS, Drucker, Arbeits-PC, Überwachungskamera, und Prioritäten festgelegt? |
| DHCP-Bereich | Haben Sie im Verwaltungsbildschirm die Start- und Endadressen der automatischen Zuweisung des Routers bestätigt und für Fixierungen einen Bereich außerhalb des Bereichs sichergestellt? |
| Vermeidung von Dubletten | Haben Sie im Verwaltungsbildschirm der Geräteliste oder mit `ping`, `arp -a` bestätigt, dass die gewünschte Adresse derzeit nicht verwendet wird? |
| Art der Aufzeichnung | Haben Sie Gerätename, MAC-Adresse, fix/automatisch, IP-Adresse, Einstellungsdatum auf einem Blatt zusammengefasst und gesichert? |
| Auswirkungen bei Änderungen | Haben Sie aufgelistet, was bei Nichtverbindung problematisch wäre: Endgeräte der Familie, Fernseher, intelligente Haushaltsgeräte, Arbeits-VPN? |
| Rückgängigmachung | Haben Sie Screenshot des Bildschirms vor der Änderung, Verwaltungspasswort, Initialisierungsmethode und Kontaktweg zur Familie vorbereitet? |

## Nach der Einstellung

Die Adresse legen Sie so fest, dass sie nicht mit der Adresse des Routers selbst kollidiert. Ein Bereich wie `192.168.x.x`, der zu Hause häufig verwendet wird, entscheidet sich nach Anzahl der Geräte und Vorhandensein eines Repeaters über Räume hinweg. Da die Anfangswerte je nach Modell unterschiedlich sind, sehen Sie den Wert im Verwaltungsbildschirm an, statt aus Vorannahmen zu entscheiden.

Beim DHCP-Bereich trennen Sie zum Beispiel, wenn die automatische Zuweisung `100`–`200` umfasst, die Fixierung wie `2`–`99`. Wenn die Grenzen direkt aneinander angrenzen, kollidieren sie leicht, wenn Sie den Bereich erweitern. Außerdem bedeutet ein einmaliges Nichtreagieren auf `ping` nicht zwangsläufig, dass es frei ist. Da ausgeschaltete Geräte nicht reagieren, bestätigen Sie in beiden – Aufzeichnung und Übersicht.

In der Aufzeichnung hinterlassen Sie nicht nur den Gerätenamen, sondern auch die MAC-Adresse. Der Gerätename kann geändert werden, die MAC-Adresse ändert sich grundsätzlich nicht und ist auch beim Einrichten der DHCP-Reservierung nötig. Ein Blatt in einer Tabellenkalkulation oder einem Memo genügt; legen Sie es am selben Ort wie den Netzwerkplan ab und hinterlassen Sie auch in der Cloud eine Kopie.

Die Änderung führen Sie einzeln und in einer Zeit durch, in der die Familie nicht arbeitet oder ansieht. Wenn Sie die LAN-Seitenadresse des Routers ändern, brechen die davon abhängigen fixierten Geräte und Druckereinstellungen auf einmal; gehen Sie daher besonders vorsichtig vor. Gibt es eine Exportfunktion des Einstellungsbildschirms, speichern Sie, sonst fotografieren Sie die einzelnen Bildschirme vor der Änderung. Bei Nutzung der Initialisierungstaste kann es sein, dass die Verbindungseinstellung des Providers von vorne beginnt; prüfen Sie daher zuerst, ob Sie die für die Verbindung nötigen Informationen zur Hand haben.

Öffnen Sie nach der Änderung auf dem PC `ipconfig` (Windows) bzw. den Netzwerkeinstellungsbildschirm (macOS) und prüfen Sie, ob die beabsichtigte Adresse eingestellt ist. Testen Sie dann der Reihe nach Internet, Drucker, NAS-Ordnerfreigabe, Arbeits-VPN und aktualisieren Sie zuletzt die Aufzeichnung.

## Zusammenfassung

- Legen Sie zuerst die zu fixierenden Geräte und den DHCP-Bereich fest und trennen Sie den Fixierbereich von der automatischen Zuweisung
- Bestätigen Sie vor der Nutzung den bestehenden Nutzungsstand und hinterlassen Sie Gerätename, MAC-Adresse und Einstellungsdatum auf einem Blatt
- Führen Sie Änderungen einzeln durch, bereiten Sie Auswirkungsbereich und Rückgängigmachung vor, und aktualisieren Sie nach Abschluss die Aufzeichnung

## Quellen

- Verbraucherschutzbehörde Japans, „Gesetz faire Produktkennzeichnung usw.“: [Seite](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (geprüft am: 2026-12-12)
- Ministerium für Gesundheit, Arbeit und Wohlfahrt Japans, „Leitfaden zur Förderung der richtigen Einführung und Umsetzung von Telearbeit“: [Seite](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (geprüft am: 2026-12-12)
