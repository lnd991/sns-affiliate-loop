---
layout: post
title: "Procedura di isolamento quando la linea è lenta nel lavoro da casa"
description: "Quando senti che la linea è lenta durante il lavoro da casa, riassumiamo la procedura per restringere le cause probabili verificando nell'ordine come misurare, il confronto tra cavo e wireless, il riavvio del router, il numero di dispositivi connessi e la posizione."
category: network
translation_key: home-network-slow-troubleshooting
lang: it
permalink: /it/2026/12/12/home-network-slow-troubleshooting/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-463.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=home%20network%20slow%20troubleshooting&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---
Questo articolo contiene pubblicità di affiliazione (link a prodotti).

Nel lavoro da casa capita spesso di non capire se la causa di un «lento» che interrompe le riunioni web o che non termina un caricamento di file sia la linea, il Wi-Fi o il PC. Per prima cosa si cambia una condizione alla volta per capire dove cala la velocità.

### 1. Rendere concreto il «lento»

La velocità necessaria cambia da attività ad attività. Riunioni web e invio/ricezione di file di grandi dimensioni danno sensazioni diverse anche con la stessa linea. Annota i seguenti 3 punti.

- Quando e durante quale attività è lento (fascia oraria, tipo di lavoro)
- Su quale terminale è lento (PC, smartphone ecc.)
- Se è via cavo o Wi-Fi

Il «massimo 1 Gbps» della fibra ottica è il valore massimo previsto dalle specifiche tecniche e non indica la velocità effettiva. Anche NTT East Japan spiega che si tratta di un servizio best effort, in cui la velocità minima non è garantita. Il confronto dei numeri va fatto tra valori misurati nelle stesse condizioni.

### 2. Misurare e confrontare con la connessione via cavo

Collega il portatile al router con un cavo LAN e misura sullo stesso sito e nella stessa fascia oraria del Wi-Fi.

- Veloce via cavo e lento solo in Wi-Fi → sospetta il Wi-Fi (onde radio, impostazioni, scheda)
- Lento anche via cavo → sospetta linea, router o lato provider

Già questo solo confronto cambia molto dove guardare dopo. Anche NTT East Japan consiglia di provare la connessione via cavo quando si pensa che la causa sia la LAN wireless.

### 3. Uniformare le condizioni di misurazione

- Durante la misurazione, ferma streaming video, sincronizzazione cloud e download pesanti
- Verifica che antivirus residenti e aggiornamenti del sistema operativo non siano in esecuzione contemporaneamente
- Ripeti la stessa misurazione in fasce orarie diverse e guarda media e valore peggiore
- Confronta su più siti di misurazione, non su un solo risultato

### 4. Riavviare il router e controllare il firmware

Spegni il router, attendi qualche minuto e riaccendilo. Se il riavvio migliora la situazione, si sospettano un carico temporaneo o un'incoerenza della connessione. Controlla anche nella pagina di amministrazione che il firmware sia aggiornato. Anche NTT East Japan afferma che un firmware obsoleto può influire sulla velocità.

### 5. Guardare il numero di dispositivi connessi e l'uso simultaneo

Conta i dispositivi connessi contemporaneamente: smartphone, TV, console, elettrodomestici IoT ecc. TP-Link indica, tra gli elementi da controllare durante la misurazione, il numero di dispositivi connessi, il metodo di connessione (cavo, 2,4 GHz, 5 GHz) e se altri dispositivi stanno scaricando o guardando video. Se serve, spegni temporaneamente i dispositivi inutilizzati e misura.

### 6. Controllare posizione e interferenze

- Il router non è dietro un muro o uno scaffale metallico, né vicino al pavimento?
- Non è vicino a forno a microonde, grandi elettrodomestici o telefoni cordless?
- Non è vicino a una finestra o in un punto in cui ci sono molti Wi-Fi dei vicini?
- I risultati cambiano tra 2,4 GHz e 5 GHz?

TP-Link illustra esempi come cambiare posizione quando si è vicini a grandi elettrodomestici o Wi-Fi pubblici, e fissare il 2,4 GHz sui canali 1, 6 e 11 e il 5 GHz sui canali da 36 a 44. L'effetto varia in base all'ambiente: misura prima e dopo nelle stesse condizioni e decidi.

### 7. Controllare i cablaggi e il doppio router

- Il cavo LAN è almeno di categoria 5e e la porta LAN del PC supporta 1000BASE-T? (In caso contrario il limite è 100 Mbps)
- Il dispositivo del provider e il router personale non creano un doppio livello?

### 8. Consultare il provider

Se dopo tutti i controlli la linea è lenta anche via cavo e non migliora con riavvio o cambiando fascia oraria, contatta il provider o l'operatore della linea. In quel momento queste registrazioni rendono la conversazione più rapida.

- Linea e piano contrattuali, nome del provider, modello di router e modem
- Data e ora, sito e risultato delle misurazioni sia via cavo sia Wi-Fi
- Dispositivi connessi contemporaneamente e utilizzo durante il periodo di misurazione
- Se ci sono stati cambiamenti dopo riavvio o aggiornamento del firmware
- Momento e frequenza del problema, e su quale terminale si verifica

Più che dire solo «è lento», comunicare se è lento via cavo, solo in una certa fascia oraria o solo su un certo terminale fa progredire l'isolamento della causa.

Se è lento anche via cavo e non migliora nemmeno consultando il provider, anche rivedere il contratto della linea è un'opzione. Le linee di tipo home router, che non richiedono lavori, sono adatte anche ai traslochi o all'uso temporaneo.

Vuoi leggere anche: [procedura di isolamento quando non si ottiene un indirizzo IP](/sns-affiliate-loop/2026/12/15/iteration-162-network-ip-not-assigned/).

## Fonti

- Ministero degli affari interni e delle comunicazioni del Giappone (Ministry of Internal Affairs and Communications) «Relativo alla misurazione della qualità dei servizi di connessione Internet»: [Ministero degli affari interni e delle comunicazioni del Giappone «Relativo alla misurazione della qualità dei servizi di connessione Internet»](https://www.soumu.go.jp/menu_seisaku/ictseisaku/quality_measurement/02kiban04_04000347.html) (verificato il: 2026-12-12)
- NTT East Japan «Punti per migliorare la velocità di comunicazione»: [NTT East Japan «Punti per migliorare la velocità di comunicazione»](https://web113.ntt-east.co.jp/selfcheck/internet/speed.html) (verificato il: 2026-12-12)
- TP-Link «Sulla velocità del router»: [TP-Link «Sulla velocità del router»](https://www.tp-link.com/jp/support/faq/690/) (verificato il: 2026-12-12)
- TP-Link «Cosa fare quando il Wi-Fi del router è instabile?»: [TP-Link «Cosa fare quando il Wi-Fi del router è instabile?»](https://www.tp-link.com/jp/support/faq/722/) (verificato il: 2026-12-12)
