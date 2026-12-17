---
layout: post
title: "Checklist per verificare se la connessione éｨ IPv6"
description: "Cosa controllare quando si usa IPv6 (IPoE) su una linea in fibra: impostazioni del router, modalité del provider, misurazione della velocité, differenze rispetto a IPv4 e ordine delle verifiche."
category: network
translation_key: ipv6-connection-checklist
lang: it
permalink: /it/2026/12/12/ipv6-connection-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-743.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIGBC+FG2VSI+50+6MC8W1"
affiliate_advertiser: "GMOとくとくBB"
---

Questo articolo contiene pubblicità di affiliazione (link a prodotti).

Sentire ﾂｫcompatibile IPv6ﾂｻ non significa che la comunicazione avvenga davvero in IPv6. Si controllano separatamente le indicazioni del router e i risultati delle misurazioni.

## Informazioni da controllare

| Voce | Dove guardare |
| --- | --- |
| Modalité del provider con cui si ha il contratto | IPoE (IPv6) o PPPoE (IPv4)? |
| Modalité di connessione del router | Impostazioni di connessione a Internet nella pagina di amministrazione |
| Ottenimento dell'indirizzo | Compaiono indirizzo e prefisso IPv6? |
| Risultati delle misurazioni | Verifica IPv6 su siti di misurazione della velocité o pagine di test |
| Dispositivi interessati | Per ogni apparecchio usato: PC, smartphone, console di gioco e coséｬ via |

## Procedura
1. Nelle indicazioni del provider si verifica se la propria linea éｨ compatibile con IPoE (IPv6).
2. Si apre la pagina di amministrazione del router e si controlla se la modalité di connessione éｨ IPoE o PPPoE.
3. Se serve, si verificano le impostazioni indicate dal provider (DHCPv6-PD, passthrough IPv6 e simili).
4. Sul PC si apre il browser e si guarda una pagina di test IPv6 per vedere se la connessione éｨ attiva.
5. Si misura via LAN con cavo e poi anche via Wi-Fi.
6. Si ripete cambiando data e ora, fascia oraria, connessione con cavo o wireless e dispositivo, annotando i risultati.

## Differenze tra IPv4 e IPv6
- IPv6 éｨ il meccanismo creato per sopperire alla carenza di indirizzi IPv4.
- La compatibilité dipende anche dai siti e dai servizi.
- Anche con IPv6 la velocité non aumenta necessariamente: contano molto congestione, apparecchi e Wi-Fi.
- Le basi della sicurezza (password del router, aggiornamenti, cifratura del Wi-Fi) non cambiano.

## Quando non si riesce a connettersi
- Si controllano il riavvio del router e l'aggiornamento del firmware.
- Si verificano i valori di configurazione e i dispositivi consigliati dal provider.
- Si controlla se ci sono in mezzo il servizio telefonico in fibra (Hikari Denwa) o apparecchi di altri operatori.
- Si torna temporaneamente a IPv4 (PPPoE) per isolare il problema.
- Quando si cambia un'impostazione, si annota prima il valore originale per poterlo ripristinare.

## Riepilogo

Per IPv6 si controllano separatamente ﾂｫcontrattoﾂｻ, ﾂｫimpostazioni del routerﾂｻ e ﾂｫmisurazione sul dispositivoﾂｻ. La velocité non si giudica da un solo risultato: si registra cambiando connessione con cavo, fascia oraria e dispositivo.

## Fonti

- NTT East ﾂｫFLET'S Hikari NEXTﾂｻ: [pagina](https://flets.com/flets-hikari/next/) (verificato il: 2026-12-12)
- NTT East ﾂｫMisurazione della velocité Internetﾂｻ: [pagina](https://web113.ntt-east.co.jp/selfcheck/internet/speed.html) (verificato il: 2026-12-12)
