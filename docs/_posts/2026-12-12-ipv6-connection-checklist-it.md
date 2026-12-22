---
layout: post
title: "Checklist per verificare se la connessione è IPv6"
description: "Cosa controllare quando si usa IPv6 (IPoE) su una linea in fibra: impostazioni del router, modalità del provider, misurazione della velocità, differenze rispetto a IPv4 e ordine delle verifiche."
category: network
translation_key: ipv6-connection-checklist
lang: it
permalink: /it/2026/12/12/ipv6-connection-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-743.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ipv%206%20connection&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---
Questo articolo contiene pubblicità di affiliazione (link a prodotti).

Sentire «compatibile IPv6» non significa che la comunicazione avvenga davvero in IPv6. Si controllano separatamente le indicazioni del router e i risultati delle misurazioni.

## Informazioni da controllare

| Voce | Dove guardare |
| --- | --- |
| Modalità del provider con cui si ha il contratto | IPoE (IPv6) o PPPoE (IPv4)? |
| Modalità di connessione del router | Impostazioni di connessione a Internet nella pagina di amministrazione |
| Ottenimento dell'indirizzo | Compaiono indirizzo e prefisso IPv6? |
| Risultati delle misurazioni | Verifica IPv6 su siti di misurazione della velocità o pagine di test |
| Dispositivi interessati | Per ogni apparecchio usato: PC, smartphone, console di gioco e così via |

## Procedura
1. Nelle indicazioni del provider si verifica se la propria linea è compatibile con IPoE (IPv6).
2. Si apre la pagina di amministrazione del router e si controlla se la modalità di connessione è IPoE o PPPoE.
3. Se serve, si verificano le impostazioni indicate dal provider (DHCPv6-PD, passthrough IPv6 e simili).
4. Sul PC si apre il browser e si guarda una pagina di test IPv6 per vedere se la connessione è attiva.
5. Si misura via LAN con cavo e poi anche via Wi-Fi.
6. Si ripete cambiando data e ora, fascia oraria, connessione con cavo o wireless e dispositivo, annotando i risultati.

## Differenze tra IPv4 e IPv6
- IPv6 è il meccanismo creato per sopperire alla carenza di indirizzi IPv4.
- La compatibilità dipende anche dai siti e dai servizi.
- Anche con IPv6 la velocità non aumenta necessariamente: contano molto congestione, apparecchi e Wi-Fi.
- Le basi della sicurezza (password del router, aggiornamenti, cifratura del Wi-Fi) non cambiano.

## Quando non si riesce a connettersi
- Si controllano il riavvio del router e l'aggiornamento del firmware.
- Si verificano i valori di configurazione e i dispositivi consigliati dal provider.
- Si controlla se ci sono in mezzo il servizio telefonico in fibra (Hikari Denwa) o apparecchi di altri operatori.
- Si torna temporaneamente a IPv4 (PPPoE) per isolare il problema.
- Quando si cambia un'impostazione, si annota prima il valore originale per poterlo ripristinare.

## Riepilogo

Per IPv6 si controllano separatamente «contratto», «impostazioni del router» e «misurazione sul dispositivo». La velocità non si giudica da un solo risultato: si registra cambiando connessione con cavo, fascia oraria e dispositivo.

## Fonti

- NTT East «FLET'S Hikari NEXT»: [pagina](https://flets.com/flets-hikari/next/) (verificato il: 2026-12-12)
- NTT East «Misurazione della velocità Internet»: [pagina](https://web113.ntt-east.co.jp/selfcheck/internet/speed.html) (verificato il: 2026-12-12)
