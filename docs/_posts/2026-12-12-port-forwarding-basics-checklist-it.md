---
layout: post
title: "Checklist prima di configurare l'apertura delle porte (port forwarding)"
description: "Prima di configurare l'apertura delle porte del router per usare da fuori i dispositivi di casa, riassumiamo i punti da verificare: scopo, porte necessarie, IP fisso, rischi dell'esposizione, procedura di configurazione e come ripristinare."
category: network
translation_key: port-forwarding-basics-checklist
lang: it
permalink: /it/2026/12/12/port-forwarding-basics-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-748.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/dp/B0CDWRJ32Q/?tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Nel lavoro da casa, quando si vogliono usare da fuori il NAS, il desktop remoto, una VPN o la console di gioco, si considera l'apertura delle porte (port forwarding) del router. L'apertura delle porte è l'impostazione che inoltra le comunicazioni arrivate da Internet a una porta determinata di un solo dispositivo specificato. Prima leggere [Cosa verificare per rendere sicura la rete domestica](/sns-affiliate-loop/it/2026/12/12/home-network-security-checklist/) e [la verifica delle impostazioni della schermata di amministrazione del router](/sns-affiliate-loop/2026/12/12/router-admin-settings-checklist/); confrontando con [l'impostazione DMZ](/sns-affiliate-loop/2026/12/12/router-dmz-checklist/), che espone un ambito più ampio, decidere se questo è un metodo che apre solo la parte necessaria.

In questo articolo separiamo ciò che va deciso prima della configurazione e ciò che va verificato dopo. I nomi delle schermate variano da modello a modello: adattarli a quanto indicato nel manuale.

## Voci da verificare prima della configurazione

| Voce da verificare | Cosa verificare |
| --- | --- |
| Scopo | Annotare cosa si vuole usare da fuori e se non si possa sostituire con archiviazione cloud, VPN o un servizio relay del produttore |
| Porte necessarie | Si sono annotati protocollo (TCP/UDP) e numero di porta dal manuale, porte esterne e interne e indirizzo IP del dispositivo usato |
| IP fisso | Si è fissato l'indirizzo IP lato LAN del dispositivo di destinazione con prenotazione DHCP o impostazione manuale, annotando la corrispondenza con nome e indirizzo MAC |
| Rischi dell'esposizione | Partendo dal presupposto che chiunque possa provare a connettersi, si sono verificati password amministratore del dispositivo, firmware, servizi non necessari e impostazioni di condivisione |
| Procedura di configurazione | Si sono verificati la posizione della schermata di apertura porte (port forwarding/server virtuale), le porte esterne e interne e come specificare il protocollo |
| Come ripristinare | Si è esportata e conservata la configurazione precedente e preparata la procedura per disattivare o eliminare la regola di inoltro aggiunta |

Per lo scopo si annota cosa si vuole usare da fuori e si verifica anche se non sia sostituibile con archiviazione cloud, VPN o servizio relay del produttore. Aprendo in modo vago restano porte che non si usano.

Per le porte necessarie si annotano protocollo (TCP/UDP) e numero indicati nel manuale. Poiché a volte i numeri differiscono tra esterno e interno, si verificano entrambi.

L'IP fisso è necessario perché, se cambia l'IP di destinazione, le comunicazioni arrivano a un altro dispositivo o l'inoltro si ferma. Si fissa con prenotazione DHCP o impostazione manuale e si annota la corrispondenza con nome e indirizzo MAC.

Il rischio dell'esposizione nasce nel momento in cui si apre. Poiché chiunque può provare a connettersi, si rafforza la password amministratore, si aggiorna il firmware e si disattivano servizi e condivisioni non necessari. Se UPnP è attivo, le app possono aprire porte automaticamente: si rivedono anche le impostazioni abituali.

Per la procedura si cerca nella schermata di amministrazione la voce «apertura porte», «server virtuale» ecc. In genere si specificano porta esterna, IP interno, porta interna e protocollo; su molti modelli la stessa porta esterna non può essere assegnata a più dispositivi, quindi si verifica che non ci siano duplicati.

Per ripristinare, si esporta la configurazione precedente e si annotano le regole aggiunte schermata per schermata. Quando non servono più, si disattivano o eliminano per tornare allo stato originale.

## Verifiche dopo la configurazione

1. Rivedere porta esterna, IP interno, porta interna e protocollo della regola.
2. Provare a connettersi al servizio voluto dall'esterno di casa (es. rete mobile).
3. Se non si connette, verificare in ordine firewall del dispositivo, avvio del servizio e IP fisso.
4. Controllare nei log della schermata di amministrazione e del dispositivo che non ci siano accessi inattesi.
5. Terminato l'uso, disattivare e verificare che dall'esterno non sia più possibile connettersi.

Se non si riesce più a connettersi, si entra nella schermata di amministrazione via cavo e si torna all'impostazione precedente. Modificare una cosa alla volta rende più facile isolare il problema.

Come articoli correlati si possono vedere anche: [Checklist prima di configurare il port triggering](/sns-affiliate-loop/2026/12/12/router-port-triggering-checklist/) e [Checklist prima di usare l'hotspot dello smartphone](/sns-affiliate-loop/it/2026/12/12/mobile-tethering-checklist/).

## Riepilogo

- Annotare scopo e porte necessarie e valutare prima se sostituirli con cloud o VPN
- Fissare l'IP di destinazione, sistemare password e aggiornamenti, poi aprire solo le porte minime
- Annotare la configurazione e, a uso finito, disattivarla verificando che dall'esterno non sia più raggiungibile

## Fonti

- Agenzia giapponese per i consumatori (Consumer Affairs Agency) «Legge contro le rappresentazioni ingannevoli ecc.»: [Pagina](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (verificato il: 2026-12-12)
- Ministero giapponese della salute, del lavoro e del welfare «Linee guida per l'introduzione e l'attuazione adeguate del telelavoro»: [Pagina](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (verificato il: 2026-12-12)
