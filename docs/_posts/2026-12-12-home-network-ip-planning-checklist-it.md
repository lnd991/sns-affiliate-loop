---
layout: post
title: "Verifica prima di progettare gli indirizzi IP della rete di casa"
description: "Prima di impostare indirizzi IP fissi nella rete di casa, riassumiamo la procedura per verificare i dispositivi da fissare, l'intervallo DHCP, come evitare i duplicati, come conservare la documentazione, l'impatto delle modifiche e come tornare indietro."
category: network
translation_key: home-network-ip-planning-checklist
lang: it
permalink: /it/2026/12/12/home-network-ip-planning-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-793.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---
Questo articolo contiene pubblicità di affiliazione (link a prodotti).

Nel lavoro da casa, quando aumentano PC, NAS, stampanti ed elettrodomestici smart, l'indirizzo IP cambia a ogni riavvio e capita che le cartelle condivise o la stampante non siano più visibili. Fissare gli indirizzi rende la situazione più stabile, ma se si inizia senza aver deciso gli intervalli e la documentazione, in seguito si creano duplicati e cause di «non si connette». Prima di procedere, individua i dispositivi con [Verifica prima di creare lo schema della rete di casa](/sns-affiliate-loop/it/2026/12/12/home-network-diagram-checklist/), leggi anche la [checklist per verificare la configurazione iniziale nella pagina di amministrazione del router](/sns-affiliate-loop/2026/12/12/router-admin-settings-checklist/) e, se devi fissare il NAS, la [verifica preliminare alla scelta del NAS](/sns-affiliate-loop/it/2026/12/12/nas-selection-checklist/): così avrai le idee più chiare su cosa decidere.

I metodi per fissare gli indirizzi sono essenzialmente due: impostare direttamente l'indirizzo IP sul dispositivo, oppure assegnare lo stesso indirizzo al MAC address tramite la prenotazione DHCP del router. Il secondo concentra le impostazioni nel router ed è più facile da correggere anche quando si sostituisce un dispositivo: per questo conviene prima valutare se la prenotazione è sufficiente.

## Elementi da verificare prima dell'introduzione

| Elemento da verificare | Cosa controllare |
| --- | --- |
| Dispositivi da fissare | Hai elencato tutti i dispositivi per cui è un problema se l'indirizzo cambia, come NAS, stampante, PC di lavoro e telecamera di sicurezza? Hai stabilito le priorità? |
| Intervallo DHCP | Hai controllato nella pagina di amministrazione gli indirizzi iniziale e finale usati dal router per l'assegnazione automatica e riservato una fascia esterna per gli indirizzi fissi? |
| Come evitare i duplicati | Hai verificato che l'indirizzo desiderato non sia già in uso, tramite l'elenco dei dispositivi connessi nella pagina di amministrazione, `ping` o `arp -a`? |
| Come conservare la documentazione | Hai riunito in un unico foglio nome del dispositivo, MAC address, fisso o automatico, indirizzo IP e data di configurazione, e ne hai fatto un backup? |
| Impatto delle modifiche | Hai individuato ciò che creerebbe problemi se smettesse di funzionare: terminali della famiglia, TV, elettrodomestici smart, VPN di lavoro? |
| Come tornare indietro | Hai preparato screenshot delle schermate precedenti alla modifica, password di amministrazione, procedura di ripristino e un mezzo per contattare la famiglia? |

## Verifica dopo la configurazione

L'indirizzo non deve sovrapporsi a quello del router stesso. L'intervallo tipo `192.168.x.x`, spesso usato in casa, dipende dal numero di dispositivi e dalla presenza o meno di ripetitori tra le stanze. I valori iniziali variano da modello a modello: non darli per scontati e controlla i valori nella pagina di amministrazione.

Per l'intervallo DHCP, ad esempio, se l'assegnazione automatica va da `100` a `200`, tieni i fissi da `2` a `99` o simili, ben separati. Se i due intervalli sono adiacenti, è più facile che si scontrino quando si allarga l'intervallo. Inoltre, il fatto che un indirizzo non abbia risposto a `ping` una volta non significa che sia libero: un dispositivo spento non risponde, quindi verifica sia sulla documentazione sia sull'elenco.

Nella documentazione conserva non solo il nome del dispositivo ma anche il MAC address. Il nome si può cambiare, ma il MAC address in genere resta lo stesso, ed è necessario anche quando si imposta la prenotazione DHCP. Basta un foglio di calcolo o un foglio di note, purché sia conservato nello stesso posto dello schema di rete e con una copia anche nel cloud.

Le modifiche vanno fatte un punto alla volta, in un momento in cui la famiglia non sta lavorando né guardando qualcosa. Cambiare l'indirizzo lato LAN del router scollega in un colpo solo i dispositivi fissi e la stampante che ne dipendono: qui serve particolare attenzione. Se la pagina di amministrazione ha una funzione di esportazione, salva la configurazione; altrimenti fotografa ogni schermata prima della modifica. Il pulsante di ripristino può richiedere di rifare da capo la configurazione di connessione del provider: verifica prima di avere a portata di mano le informazioni necessarie alla connessione.

Dopo la modifica apri `ipconfig` (Windows) o la schermata delle impostazioni di rete (macOS) sul PC e controlla che l'indirizzo sia quello voluto. Poi prova nell'ordine Internet, la stampante, la cartella condivisa del NAS e la VPN di lavoro, e infine aggiorna la documentazione.

## Riepilogo

- Decidi prima i dispositivi da fissare e l'intervallo DHCP, e tieni la fascia dei fissi lontana dall'assegnazione automatica
- Prima di usarli, controlla l'utilizzo attuale e annota nome del dispositivo, MAC address e data di configurazione in un unico documento
- Fai le modifiche una alla volta, prepara l'impatto e il modo di tornare indietro prima di configurare, e aggiorna la documentazione al termine

## Fonti

- Agenzia giapponese per i consumatori (Consumer Affairs Agency) «Legge sui premi e sulla rappresentazione»: [Pagina](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (verificato il: 2026-12-12)
- Ministero della salute, del lavoro e del welfare del Giappone (Ministry of Health, Labour and Welfare) «Linee guida per la corretta introduzione e attuazione del telelavoro»: [Pagina](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (verificato il: 2026-12-12)
