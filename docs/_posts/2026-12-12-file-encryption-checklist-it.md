---
layout: post
title: "Verificare la crittografia dei file di lavoro e dei dispositivi"
description: "Per rendere più difficile leggere il contenuto anche in caso di smarrimento di notebook o chiavette USB, verifichiamo in ordine la crittografia dell'intero dispositivo e a livello di file, la custodia della chiave di ripristino, come inviare i file al cliente e cosa la crittografia non può impedire."
category: business
translation_key: file-encryption-checklist
lang: it
permalink: /it/2026/12/12/file-encryption-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-845.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E6%9A%97%E5%8F%B7%E5%8C%96%20USB%E3%83%A1%E3%83%A2%E3%83%AA&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---
Questo articolo contiene pubblicità di affiliazione (link a prodotti).

Nel lavoro da casa o nel lavoro secondario, i materiali dei clienti, le fatture e i file di progetto in lavorazione tendono a concentrarsi su un solo notebook o su una chiavetta USB. La crittografia protegge il contenuto in caso di smarrimento o furto del dispositivo, ma non sostituisce il backup né le verifiche prima della condivisione.

### 1. Verificare la crittografia dell'intero dispositivo

In Windows «BitLocker» o «Crittografia dispositivo», su Mac «FileVault» sono le funzioni che cifrano l'intero disco. Verifica nella schermata delle impostazioni se sono attive e se la crittografia è completata. Microsoft raccomanda di eseguire sempre il backup della chiave di ripristino quando si attiva BitLocker. La chiave di ripristino è un numero di 48 cifre: senza di essa può diventare impossibile accedere all'unità.

### 2. Custodire chiave di ripristino e password fuori dal dispositivo

Se la chiave di ripristino è solo all'interno del dispositivo cifrato, non la si può estrarre quando serve davvero. È importante sapere dove è stata salvata (account Microsoft, account di lavoro o scolastico, foglio stampato, chiavetta USB) e annotarla anche nello strumento di gestione delle password. Prova in anticipo se riesci a recuperarla prima che serva.

### 3. Usare diversamente la crittografia a livello di file

Per l'invio via e-mail o per i supporti esterni si usano archivi cifrati con password (come 7-Zip) o contenitori cifrati (come VeraCrypt). Come password non una parola breve, ma una passphrase lunga come una frase: è più facile da ricordare e più difficile da indovinare. L'IPA consiglia di mescolare maiuscole, minuscole, cifre e simboli, con almeno 10 caratteri, e di non riutilizzarla. Alcuni strumenti non nascondono il nome del file: verifica se viene protetto il contenuto, il nome o entrambi.

### 4. Verificare cloud e chiavette USB

Per l'archiviazione cloud verifica non solo la crittografia al salvataggio ma anche l'ambito, i permessi e la scadenza del link di condivisione. Per i file molto riservati, cifrandoli personalmente prima del caricamento si riduce il danno in caso di errore nelle impostazioni di condivisione. Per le chiavette USB usa modelli cifrati o su cui è stato inserito un contenitore cifrato, e non collegare supporti di cui non si conosce il proprietario. Anche l'IPA invita a prestare attenzione alla gestione dei supporti esterni.

### 5. Quando si inviano al cliente

Invia il file cifrato via e-mail o cloud e comunica la password con un altro canale, come telefono, chat o SMS. La regola di base è non mettere file e password nella stessa e-mail. Confronta nome, ragione sociale e indirizzo e-mail del destinatario e imposta una scadenza sul link. Chiedi al destinatario di confermare che l'abbia aperto e di eliminare le copie inutili. La procedura per trattare i dati dei clienti è riassunta nella [procedura di verifica per trattare dati dei clienti e dati personali nel lavoro da casa](/sns-affiliate-loop/2026/12/12/private-customer-data-handling-checklist/).

### 6. Cosa la crittografia non protegge

La crittografia è un meccanismo che rende più difficile leggere un dispositivo spento o un disco rubato. Non è efficace contro lo schermo lasciato connesso, malware o keylogger, password deboli o phishing. Copie in chiaro possono restare nella posta inviata, nei file temporanei, nei download, nelle cartelle sincronizzate o nei backup. Senza affidarti solo alla crittografia, combina blocco dello schermo, aggiornamenti e autenticazione a più fattori.

### 7. Prima di smaltire o vendere

Esegui il backup dei dati necessari, esci dagli account e poi inizializza e smaltisci seguendo la procedura ufficiale del produttore o del sistema operativo. Anche se cifrato, non venderlo così com'è: esegui anche la procedura di cancellazione dei dati. Per il flusso dettagliato consulta lo [smaltimento sicuro delle informazioni e la revoca delle condivisioni nel lavoro da casa](/sns-affiliate-loop/2026/12/12/secure-disposal-for-remote-work/).

## Riepilogo

- Ho verificato che BitLocker e FileVault siano attivi e ho custodito la chiave di ripristino fuori dal dispositivo
- Ho cifrato i file da inviare e ho comunicato la password con un altro canale
- Ho verificato l'ambito di condivisione del cloud e il proprietario delle chiavette USB
- Ho individuato i percorsi di fuga che la crittografia non impedisce
- Per smaltimento e vendita ho eseguito anche le procedure di backup e inizializzazione

## Fonti

- Microsoft «Panoramica di BitLocker»: [Pagina](https://support.microsoft.com/ja-jp/windows/security/encryption/bitlocker-overview) (verificato il: 2026-12-12)
- Microsoft «Trovare la chiave di ripristino di BitLocker»: [Pagina](https://support.microsoft.com/ja-jp/windows/security/encryption/find-your-bitlocker-recovery-key) (verificato il: 2026-12-12)
- Apple «Panoramica di FileVault»: [Pagina](https://support.apple.com/ja-jp/guide/deployment/dep82064ec40/web) (verificato il: 2026-12-12)
- Agenzia giapponese per la promozione dell'informatica (IPA) «Misure di sicurezza delle informazioni nella vita quotidiana»: [Pagina](https://www.ipa.go.jp/security/anshin/measures/everyday.html) (verificato il: 2026-12-12)
- Commissione giapponese per la protezione dei dati personali «Note sui casi di fuga di dati personali legati al telelavoro»: [Pagina](https://www.ppc.go.jp/news/careful_information/telework/) (verificato il: 2026-12-12)
