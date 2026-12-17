---
layout: post
title: "Checklist per le prove di ripristino dei backup"
description: "Per proteggere i dati del PC e del cloud, verifichiamo oggetto del backup, destinazione, frequenza, generazioni, prova di ripristino, chiavi, registri e miglioramenti in caso di fallimento."
category: device
translation_key: backup-restore-drill-checklist
lang: it
permalink: /it/2026/12/12/backup-restore-drill-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-452.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/dp/B08N4TY6RV/?tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Questo articolo contiene pubblicità di affiliazione (link a prodotti).

Avere configurato un backup e riuscire a tornare ai dati necessari sono due cose diverse. Nelle prove di ripristino si riportano i dati in un'altra posizione senza danneggiare quelli attuali, si aprono i file e si verificano contenuto e permessi. 

## Obiettivo e traguardo

| Voce | Cosa verificare |
| --- | --- |
| Dati importanti | Dove si trovano lavoro, fatture, contratti, certificazioni, finanze domestiche, fotografie, materiali dei clienti, progetti in corso, informazioni per il recupero delle password |
| Dati esclusi | Dichiarare cosa non si salva, cosa si conserva in un altro sistema e cosa non è recuperabile |
| Periodo che non ci si può permettere di perdere | Fino a quale momento bisogna poter tornare: subito dopo una modifica, un giorno prima, una settimana prima o l'ultima versione |
| Tempo di inattività accettabile | Tempo tollerabile per recuperare i dati e riprendere il lavoro. Distinguere i numeri misurati dai requisiti |
| Frequenza di salvataggio | Automatica o manuale, giornaliera o settimanale, a ogni modifica, prima di un invio. Sia l'ultima versione sia le generazioni più vecchie |
| Periodo di conservazione | Quante generazioni, quanti giorni, quanti mesi conservare. Periodo entro cui accorgersi di cancellazioni errate o backup danneggiati |
| Destinazione | Nel PC, su un disco esterno, su NAS, nel cloud, su un altro servizio. Non si perdono tutti insieme per un singolo guasto? |

Nella «regola 321» per i dati importanti presentata dall'IPA, si verificano tre copie dei dati, il backup su due tipi diversi di supporto e la conservazione fuori sede di una di esse. Si legge come un dato operativo più due backup. Si adatta ai requisiti e al rischio accettabile dell'organizzazione.

## Verifica dello stato del backup

1. Controllare data e ora dell'ultimo successo, log degli errori, cartelle e applicazioni incluse, esclusioni, capacità e stato dell'esecuzione automatica.
2. Distinguere se il backup è «eseguito» o «ripristinabile». Non fermarsi al solo successo del log.
3. Verificare che si possano leggere sia l'ultima versione sia una generazione un po' più vecchia. Controllare se si può far fronte a cancellazioni errate o a file danneggiati.
4. Se è cifrato, verificare dove si trovano e come si ottengono chiave di ripristino, password e codice di recupero. Evitare che le chiavi restino solo sullo stesso supporto andato perso.
5. Controllare impostazioni di condivisione, autenticazione, capacità, completamento della sincronizzazione, conservazione offline e rimozione periodica per cloud, NAS e dischi esterni.
6. Verificare che la gestione di dati personali, informazioni di lavoro, contratti, periodo di conservazione e smaltimento sicuro rispetti le procedure dell'organizzazione.

## Procedura della prova di ripristino

1. Scegliere file importanti per la prova. Se possibile, includere file modificati di recente, formati complessi, file grandi e file che richiedono permessi.
2. Senza toccare l'originale prima della prova, usare come destinazione una cartella vuota, un altro disco, un altro PC o un altro account. Non sovrascrivere l'originale.
3. Ripristinare i file dal backup e aprire quelli recuperati. Verificare che si possano modificare, salvare, avviare le applicazioni necessarie, e che funzionino link, allegati e permessi.
4. Confrontare contenuto, data di aggiornamento, dimensione, allegati, immagini, tabelle, commenti e versione necessaria dei file scelti, verificando che non manchino. Se possibile, usare checksum o strumenti di confronto. Riportare solo l'ambito in cui si è confrontato il contenuto.
5. Registrare a quale momento si è tornati. Se non è l'ultima versione, verificare l'ampiezza delle modifiche perse.
6. Registrare gli elementi falliti, gli errori, le possibili cause, le azioni intraprese e la data della prossima prova. Se non si può verificare, non segnare PASS.
7. Eliminare in modo sicuro, secondo le procedure dell'organizzazione, i dati recuperati e i dati di test creati durante la prova, senza mescolarli con gli originali.

## Condizioni da evitare per non fallire

- Esiste il backup, ma non si è verificato né che si apra né che contenga i dati.
- Backup e originale sono sullo stesso disco, nello stesso account, sotto l'effetto dello stesso ransomware.
- Si ripristina solo l'ultima versione e manca una generazione vecchia per cancellazioni errate o file danneggiati.
- La master password del gestore di password, l'autenticazione e le informazioni di recupero restano fuori dal backup.
- Si confondono il «cestino» o la cancellazione sincronizzata del cloud con backup immutabili, altri servizi o copie fuori sede.
- Durante la prova si sovrascrive la produzione o si mescolano i dati di test con la produzione.
- La procedura di ripristino esiste solo nella memoria di una persona.

## Sintesi

Più dell'esistenza del backup, conta poter documentare di saper tornare, al momento deciso, nella posizione decisa, ai dati necessari, con una procedura verificata. Si registrano i risultati della prova e le cose da correggere, e si ripete regolarmente.

## Fonti

- Agenzia giapponese per la promozione delle tecnologie informatiche (IPA) «Contromisure di sicurezza informatica nella vita quotidiana»  Ebackup periodici e regola 321: [Pagina](https://www.ipa.go.jp/security/anshin/measures/everyday.html) (verificato il: 2026-12-12)
- JPCERT Coordination Center «FAQ da leggere quando si subisce un attacco ransomware intrusivo»  Eripristino dopo il danno: [Pagina](https://www.jpcert.or.jp/magazine/security/ransom-faq.html) (verificato il: 2026-12-12)
