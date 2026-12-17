---
layout: post
title: "Configurare lo smistamento delle email di lavoro 窶・dalla progettazione delle cartelle all'ordine delle regole"
description: "Quando si organizzano le email di lavoro in cartelle ed etichette, riassumiamo i passi: decidere prima la struttura di classificazione, creare regole basate sul dominio del mittente e sull'oggetto, testare ordine e ambito di applicazione. Chiariamo anche la linea tra le email da automatizzare e quelle che una persona deve leggere."
category: business
translation_key: email-filter-rules
lang: it
permalink: /it/2026/12/12/email-filter-rules/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-844.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%83%93%E3%82%B8%E3%83%8D%E3%82%B9%E3%83%A1%E3%83%BC%E3%83%AB&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Questo articolo contiene pubblicità di affiliazione (link a prodotti).

Quando richieste di informazioni, fatture, consegne e notifiche si accumulano nella stessa casella di posta, le email che vale la pena leggere finiscono per essere sepolte. Riassumiamo l'ordine: decidere prima la classificazione, creare regole mirate e poi testarle.

## Decidere prima la struttura delle cartelle

Gmail usa le ﾂｫetichetteﾂｻ, Outlook le ﾂｫcartelleﾂｻ. Le etichette di Gmail sono diverse dalle cartelle (Guida di Gmail). Per prima cosa si stabiliscono quattro grandi gruppi.

- Clienti: per nome aziendale
- Progetti: lavori in corso
- Amministrazione: fatture, contratti, fisco, banca
- Ricevute e notifiche: cose che basta leggere

Per il nome del progetto si usa una forma uniforme, ad esempio ﾂｫ2026_12_nome_cliente_produzioneﾂｻ, con anno, mese e interlocutore. Non si parte con suddivisioni troppo fini: si resta entro 10窶・5 elementi.

## Creare le condizioni con dominio del mittente e oggetto

Le condizioni piéｹ facili da gestire sono la combinazione di ﾂｫda chiﾂｻ e ﾂｫparola nell'oggettoﾂｻ. Se il dominio del cliente éｨ example.co.jp, si combina from:(@example.co.jp) con subject:(fattura OR preventivo). Gli oggetti in giapponese variano nella grafia (ﾂｫfatturaﾂｻ, ﾂｫrichiesta di pagamentoﾂｻ, ﾂｫpreventivoﾂｻ, ﾂｫconsegnaﾂｻ): conviene elencare con OR tutte le formulazioni possibili.

In Gmail si prova la condizione nella casella di ricerca e, visto il risultato, si preme ﾂｫCrea filtroﾂｻ. Si possono usare operatori di ricerca come from:, subject:, has:attachment, filename:pdf. In Outlook si crea una nuova regola da ﾂｫImpostazioniﾂｻ 竊・ﾂｫEmailﾂｻ 竊・ﾂｫRegoleﾂｻ, con condizioni come ﾂｫMittenteﾂｻ o ﾂｫOggettoﾂｻ e azione ﾂｫSposta nella cartellaﾂｻ.

## Evitare uno smistamento eccessivo

Se si smista solo in base al mittente, newsletter, notifiche automatiche, fatture e risposte della stessa azienda finiscono tutte nello stesso posto. Si restringe ciéｲ che viene spostato e si lasciano nella casella di posta le seguenti email.

- Quelle di progetti in corso che richiedono una risposta o una decisione
- Quelle relative a modifiche di contratti, importi o termini di consegna
- I messaggi di un interlocutore nuovo
- Le notifiche di pagamenti, banca, fisco o procedure legali
- Le comunicazioni che contengono dati personali o allegati

Non usare le regole per giudicare o eliminare lo spam: lascia questo alle funzioni del servizio e al blocco del mittente. Anche le regole di inoltro possono causare fughe di informazioni o invii errati, quindi non crearle senza uno scopo chiaro. La guida di Gmail avverte inoltre che i filtri di inoltro si applicano solo alle nuove email. Se servono, verifica il destinatario e le autorizzazioni e inoltra in modo sicuro. Per i controlli prima dell'invio consulta anche [Controlli per prevenire l'invio errato di email](/sns-affiliate-loop/it/2026/12/12/email-misdelivery-prevention-checklist/).

## Usare diversamente letto, non letto e archiviazione

L'azione dello smistamento non éｨ solo ﾂｫspostaﾂｻ.

- Ricevute e notifiche: sposta in un'etichetta o cartella e segna come letto
- Fatture e attese di risposta: sposta ma lascia non letto, coséｬ restano finché non sono gestite
- Newsletter da leggere soltanto: togli dalla casella di posta e archivia, guardandole solo quando serve tramite l'etichetta

Nei filtri di Gmail si possono scegliere come azioni anche letto/non letto e archiviazione; in Outlook si combinano ﾂｫSposta nella cartellaﾂｻ e ﾂｫSegna come lettoﾂｻ. Le email che rischi di non notare vanno lasciate non lette.

## Verificare ordine e test

Le regole di Outlook si applicano dall'alto verso il basso dell'elenco e, se éｨ attiva l'opzione ﾂｫInterrompi l'elaborazione di altre regoleﾂｻ, viene eseguita solo la prima regola che corrisponde (guida di Microsoft). Metti in alto le condizioni specifiche e in basso quelle ampie.

Dopo la configurazione, verifica nel seguente ordine.

1. Invia a te stesso un'email di prova cambiando oggetto e mittente
2. Prima di applicarla alle email esistenti, controlla nei risultati di ricerca che i destinatari non siano troppi
3. Per una settimana controlla ogni giorno la destinazione e il non letto; se qualcosa éｨ smistato male, restringi le condizioni o ferma la regola

## Se le cartelle sono troppe, usa la ricerca

A volte la ricerca éｨ piéｹ veloce che cercare ﾂｫdove l'ho messaﾂｻ.

- from:client.co.jp subject:fattura
- has:attachment filename:pdf newer_than:30d
- label:ricevute after:2026/01/01

Per le ricerche in giapponese, attenzione alle varianti grafiche dei nomi aziendali (presenza o meno della denominazione sociale, caratteri a larghezza piena o meté): prova con la grafia effettivamente ricevuta. Annota le ricerche usate spesso. Una volta al mese rivedi il numero di email per cartella e le regole che spostano troppo. Nei periodi di dichiarazione dei redditi o di fatturazione puoi aggiungere temporaneamente cartelle per ricevute e fatture, ripristinando la situazione quando torna la calma.

## Riepilogo

- Decidere prima la classificazione in quattro gruppi e uniformare i nomi
- Combinare dominio del mittente e oggetto con OR
- Per le email importanti fare solo lo spostamento e lasciarle non lette
- Partire da condizioni ristrette e testare per una settimana

Vuoi leggere anche: Idee per la ricerca e l'organizzazione delle email in cartelle 窶・usare etichette e criteri di ricerca

## Fonti

- Guida di Gmail ﾂｫCreare regole di filtro per le emailﾂｻ: [Pagina](https://support.google.com/mail/answer/6579?hl=ja) (verificato il: 2026-12-12)
- Guida di Gmail ﾂｫCreare e gestire le etichette in Gmailﾂｻ: [Pagina](https://support.google.com/mail/answer/118708?hl=ja) (verificato il: 2026-12-12)
- Guida di Gmail ﾂｫRestringere la ricerca in Gmailﾂｻ: [Pagina](https://support.google.com/mail/answer/7190?hl=ja) (verificato il: 2026-12-12)
- Supporto Microsoft ﾂｫManage email messages by using rules in Outlookﾂｻ: [Pagina](https://support.microsoft.com/en-us/office/manage-email-messages-by-using-rules-c24f5dea-9465-4df4-ad17-a50704d66c59) (verificato il: 2026-12-12)
