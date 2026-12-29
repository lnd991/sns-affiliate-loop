---
layout: post
title: "Verschlüsselung von Arbeitsdateien und Endgeräten prüfen"
description: "Damit der Inhalt auch bei Verlust von Notebook oder USB-Stick schwer lesbar ist, prüfen wir der Reihe nach: Verschlüsselung des gesamten Geräts und einzelner Dateien, Aufbewahrung des Wiederherstellungsschlüssels, Versand an Kunden und was Verschlüsselung nicht verhindern kann."
category: business
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-845.svg
translation_key: file-encryption-checklist
lang: de
permalink: /de/2026/12/12/file-encryption-checklist/
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E6%9A%97%E5%8F%B7%E5%8C%96%20USB%E3%83%A1%E3%83%A2%E3%83%AA&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Im Homeoffice und Nebenberuf konzentrieren sich Kundendokumente, Rechnungen und laufende Projektdateien leicht auf einem einzigen Notebook oder USB-Stick. Die Verschlüsselung schützt den Inhalt bei Verlust oder Diebstahl des Geräts, ersetzt aber keine Sicherung und keine Prüfung vor der Freigabe.

### 1. Verschlüsselung des gesamten Geräts prüfen

Unter Windows ist es „BitLocker“ oder „Geräteverschlüsselung“, auf dem Mac „FileVault“ – Funktionen zur Verschlüsselung der gesamten Festplatte. Prüfen Sie, ob es im Einstellungsbildschirm aktiviert und die Verschlüsselung abgeschlossen ist. Microsoft weist an, den Wiederherstellungsschlüssel unbedingt zu sichern, sobald BitLocker aktiviert ist. Der Wiederherstellungsschlüssel ist eine 48-stellige Zahl; ohne ihn kann der Zugriff auf das Laufwerk unmöglich werden.

### 2. Wiederherstellungsschlüssel und Passwort außerhalb des Geräts aufbewahren

Liegt der Wiederherstellungsschlüssel nur im verschlüsselten Gerät, ist er im entscheidenden Moment nicht entnehmbar. Erfassen Sie, wo er gespeichert ist – Microsoft-Konto, Arbeits- oder Schulkonto, ausgedrucktes Papier, USB-Stick usw. – und notieren Sie ihn auch in einem Passwort-Manager. Versuchen Sie vor dem Bedarfsfall, ihn entnehmen zu können.

### 3. Verschlüsselung einzelner Dateien richtig einsetzen

Beim Senden per E-Mail oder auf externe Datenträger verwenden Sie passwortgeschützte verschlüsselte Archive (z. B. 7-Zip) oder verschlüsselte Container (z. B. VeraCrypt). Ein langes Passwort-Satzgefüge statt eines kurzen Worts ist leichter zu merken und schwerer zu erraten. Die IPA empfiehlt, Groß- und Kleinbuchstaben, Zahlen und Symbole zu mischen, mindestens 10 Zeichen zu verwenden und nicht wiederzuverwenden. Je nach Tool wird der Dateiname nicht verborgen; prüfen Sie, was geschützt wird – der Inhalt oder der Name.

### 4. Cloud und USB-Stick prüfen

Bei Cloud-Speichern prüfen Sie nicht nur die Verschlüsselung beim Speichern, sondern auch Umfang, Berechtigungen und Ablaufdatum des Freigabelinks. Bei vertraulichen Dateien verringert eine eigene Verschlüsselung vor dem Hochladen den Schaden bei falschen Freigabeeinstellungen. Verwenden Sie bei USB-Sticks verschlüsselte Typen oder solche mit verschlüsseltem Container; verbinden Sie keine Datenträger, deren Eigentümer unbekannt ist. Auch die IPA warnt vor dem Umgang mit externen Datenträgern.

### 5. Beim Senden an Kunden

Senden Sie verschlüsselte Dateien per E-Mail oder Cloud und übermitteln Sie das Passwort auf einem anderen Weg wie Telefon, Chat oder SMS. Grundsätzlich gehören Datei und Passwort nicht in dieselbe E-Mail. Gleichen Sie Name, Firmenname und E-Mail-Adresse des Empfängers ab, und setzen Sie für Links ein Ablaufdatum. Bitten Sie den Empfänger zu bestätigen, dass er öffnen konnte, und um Löschen unnötiger Kopien. Das Verfahren zum Umgang mit Kundendaten ist in der Checkliste zum Umgang mit Kunden- und personenbezogenen Daten im Homeoffice zusammengefasst.

### 6. Was Verschlüsselung nicht schützen kann

Verschlüsselung ist ein Mechanismus, der ausgeschaltete Geräte oder gestohlene Festplatten schwer lesbar macht. Sie wirkt nicht auf angemeldete Bildschirme, Malware oder Keylogger, schwache Passwörter und Phishing. Im Gesendeten-Ordner, in temporären Dateien, Downloads, synchronisierten Ordnern und Sicherungen können Klartextkopien verbleiben. Verlassen Sie sich nicht allein auf Verschlüsselung, sondern kombinieren Sie Bildschirmsperre, Updates und Mehrfaktorauthentifizierung.

### 7. Vor Entsorgung oder Verkauf

Sichern Sie die benötigten Daten, melden Sie sich von Konten ab, und initialisieren und entsorgen Sie gemäß den offiziellen Verfahren des Herstellers oder Betriebssystems. Verkaufen Sie es auch verschlüsselt nicht im Zustand, sondern führen Sie die Schritte bis zur Datenlöschung durch. Für den genauen Ablauf siehe die sichere Entsorgung und Freigabeentziehung von Informationen im Homeoffice.

## Zusammenfassung

- Prüfen Sie, ob BitLocker/FileVault des Geräts aktiviert ist, und bewahren Sie den Wiederherstellungsschlüssel außerhalb des Geräts auf
- Verschlüsseln Sie gesendete Dateien und übermitteln Sie das Passwort auf anderem Weg
- Prüfen Sie den Freigabeumfang der Cloud und den Eigentümer des USB-Sticks
- Erfassen Sie Leckwege, die Verschlüsselung nicht verhindern kann
- Führen Sie Entsorgung und Verkauf bis zu den Schritten Sicherung und Initialisierung durch

## Quellen

- Microsoft, „Übersicht über BitLocker“: [Seite](https://support.microsoft.com/ja-jp/windows/security/encryption/bitlocker-overview) (geprüft am: 2026-12-12)
- Microsoft, „BitLocker-Wiederherstellungsschlüssel suchen“: [Seite](https://support.microsoft.com/ja-jp/windows/security/encryption/find-your-bitlocker-recovery-key) (geprüft am: 2026-12-12)
- Apple, „Übersicht über FileVault“: [Seite](https://support.apple.com/ja-jp/guide/deployment/dep82064ec40/web) (geprüft am: 2026-12-12)
- Independent Administrative Institution Information-technology Promotion Agency, „Informationssicherheitsmaßnahmen im Alltag“: [Seite](https://www.ipa.go.jp/security/anshin/measures/everyday.html) (geprüft am: 2026-12-12)
- Personal Information Protection Commission, „Hinweise zu Fällen von Lecks personenbezogener Daten im Zusammenhang mit Telearbeit“: [Seite](https://www.ppc.go.jp/news/careful_information/telework/) (geprüft am: 2026-12-12)
