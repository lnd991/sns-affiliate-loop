---
layout: post
title: "Come misurare e leggere la latenza (valore ping) della rete di casa: verifica preliminare"
description: "Prima di misurare la latenza della connessione di casa, riassumiamo la procedura per verificare 6 punti: destinazione del ping, confronto tra cavo e wireless, fascia oraria, jitter, isolamento delle cause e documentazione."
category: network
translation_key: home-network-latency-checklist
lang: it
permalink: /it/2026/12/12/home-network-latency-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-978.svg
affiliate: true
affiliate_link: "https://af.moshimo.com/af/c/click?a_id=5987843&p_id=54&pc_id=54&pl_id=616&url=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F"
affiliate_advertiser: "楽天市場"
---

Questo articolo contiene pubblicità di affiliazione (link a prodotti).

I problemi come la voce che si interrompe durante una riunione web o le operazioni che rispondono con un ritardo non si spiegano solo con la velocité in download e upload. Qui entrano in gioco la latenza (valore ping) e la sua variabilité (jitter). Il valore ping esprime in millisecondi (ms) il tempo di andata e ritorno di un piccolo pacchetto di dati: piéｹ éｨ basso, piéｹ rapida éｨ la risposta. La procedura per misurare la velocité éｨ nella [Checklist preliminare per la misurazione della velocité della rete di casa](/sns-affiliate-loop/it/2026/12/12/home-network-speed-test-checklist/); per isolare i problemi leggi la checklist preliminare alla diagnosi dei guasti della rete di casa e, se sospetti il Wi-Fi, anche la verifica delle interferenze Wi-Fi.

Prima di misurare bisogna decidere ﾂｫcosa misurare per capire la causaﾂｻ. Un solo valore ping non dice se il problema éｨ il Wi-Fi, la linea o il server. Uniformando destinazione e condizioni, i numeri diventano materiale su cui basare le decisioni.

## Elementi da verificare prima dell'introduzione

Prima di misurare, annota i seguenti 6 elementi in un memo o in una tabella.

| Elemento da verificare | Cosa controllare |
| --- | --- |
| Destinazione | Verso cosa si esegue il ping. Hai deciso e annotato i tre livelli: router, un server esterno stabile e il servizio che usi? |
| Confronto tra cavo e wireless | Hai deciso quale terminale collegare via cavo LAN e quale terminale e banda di frequenza usare in Wi-Fi, in modo da misurare la stessa destinazione? |
| Fascia oraria | Hai deciso le fasce da misurare, ad esempio giorno feriale, orario serale congestionato e fine settimana, coséｬ da confrontare condizioni uguali? |
| Jitter | Hai deciso di guardare non solo la media ma anche la differenza tra massimo e minimo e la perdita di pacchetti? |
| Isolamento delle cause | Hai stabilito l'ordine in cui sospettare terminale, router, ONU (terminale ottico), linea o server di destinazione? |
| Documentazione | Hai preparato una tabella in cui annotare data e ora, destinazione, cavo o wireless, media, massimo e minimo e percentuale di perdita? |

## Verifica dopo la misurazione

Quando misuri, aumenta il numero di tentativi. Su Windows `ping -n 20 example.com`, su macOS e Linux `ping -c 20 example.com`. Prima esegui `ping 192.168.1.1` verso il gateway predefinito, poi verso un server esterno: coséｬ vedi da dove aumenta la latenza. Per seguire il percorso, su Windows usa `tracert example.com`, su macOS e Linux `traceroute example.com`.

La regola di base per leggere i risultati éｨ sospettare il punto in cui compare la differenza. Se il ping verso il gateway éｨ lento o perde pacchetti, sospetta il tratto tra terminale e router (Wi-Fi o cavo). Se il gateway éｨ veloce ma l'esterno éｨ lento, i candidati sono oltre il router (ONU, linea, provider, server). Se con il cavo migliora, il problema éｨ probabilmente il Wi-Fi; se peggiora solo in certe fasce orarie, sospetta la linea o l'uso simultaneo.

Anche con una media bassa, se jitter e perdita sono elevati l'audio delle riunioni si interrompe. Guarda non solo la media ma anche il valore peggiore e la percentuale di perdita. La latenza necessaria varia in base all'uso e alle applicazioni, quindi la cosa piéｹ affidabile éｨ misurare nelle proprie condizioni d'uso. Quando cambi un'impostazione, cambiane una sola alla volta e misura di nuovo nelle stesse condizioni.

## Riepilogo

- Decidi la destinazione su tre livelli (router, server esterno, servizio usato) e misura dopo aver uniformato le condizioni
- Guarda non solo la media ma anche la differenza tra massimo e minimo (jitter) e la perdita di pacchetti
- Sospetta il punto in cui compare la differenza, cambia le impostazioni una alla volta confrontando prima e dopo nelle stesse condizioni, e conserva la documentazione

## Fonti

- Agenzia giapponese per i consumatori (Consumer Affairs Agency) ﾂｫLegge sui premi e sulla rappresentazioneﾂｻ: [Pagina](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (verificato il: 2026-12-12)
- Ministero della salute, del lavoro e del welfare del Giappone (Ministry of Health, Labour and Welfare) ﾂｫLinee guida per la corretta introduzione e attuazione del telelavoroﾂｻ: [Pagina](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (verificato il: 2026-12-12)
