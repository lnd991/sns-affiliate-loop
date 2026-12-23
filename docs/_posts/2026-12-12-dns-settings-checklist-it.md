---
layout: post
title: "Procedura per verificare le impostazioni DNS quando un sito non si apre o è lento"
description: "Un solo sito non si apre, dopo aver cambiato Wi-Fi non ci si connette, solo la prima visualizzazione è lenta. In questi casi si sospetta il DNS e si verificano la registrazione dei valori attuali, il confronto con nslookup, la cancellazione della cache e il cambio temporaneo del DNS con ripristino."
category: network
translation_key: dns-settings-checklist
lang: it
permalink: /it/2026/12/12/dns-settings-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-926.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/dp/B0CDWRJ32Q/?tag=loopbg-22"
affiliate_advertiser: "Amazon"
---
Questo articolo contiene pubblicità di affiliazione (link a prodotti).

Quando un sito web non si apre o è lento, non è saggio cambiare subito il DNS. Il DNS è il meccanismo che converte i nomi di dominio in indirizzi IP. Prima si stabilisce se la causa è il DNS, la connessione o il sito.

## Segnali che fanno sospettare il DNS

- Si apre un solo sito: possibile guasto di quel sito o cache. Se gli altri si aprono, sospettare il sito.
- Non si apre nulla: il DNS del dispositivo, il router o la connessione.
- Solo subito dopo aver cambiato Wi-Fi: impostazioni DNS per rete o effetto della VPN.
- Solo la prima visualizzazione è lenta: possibile risoluzione del nome o cache.
- Il contenuto è pesante: sospettare anche connessione o server. Per come misurarla, vedi la [checklist preliminare alla misurazione della velocità della rete domestica](/sns-affiliate-loop/it/2026/12/12/home-network-speed-test-checklist/).

## Verificare le impostazioni DNS attuali

Su Windows eseguire `ipconfig /all` nel prompt dei comandi e guardare «Server DNS». Si può controllare anche in Impostazioni > Rete e Internet > adattatore > «Assegnazione del server DNS», e si possono elencare con `Get-DnsClientServerAddress` in PowerShell.

Su macOS: «Impostazioni di Sistema» > «Rete» > servizio > «Dettagli» > «DNS».

Annotare i valori insieme a uno screenshot. Se restano impostazioni manuali, VPN o il «DNS sicuro» del browser, i valori possono essere sovrascritti.

## Chi ha la precedenza tra router e sistema operativo

Il DNS impostato manualmente sul dispositivo di solito ha la precedenza su quello distribuito dal router. Le impostazioni del router influenzano tutti i dispositivi, e VPN o DoH (DNS over HTTPS) del browser possono sovrascrivere ulteriormente. Cambiare un punto alla volta e annotare. Per il lato router, vedere anche la [checklist da verificare prima di cambiare le impostazioni DNS del router](/sns-affiliate-loop/2026/12/12/router-dns-settings-checklist/).

## Confrontare con nslookup

`nslookup example.com` interroga il DNS attuale, `nslookup example.com 8.8.8.8` confronta con un altro DNS.

- Entrambi uguali: non è detto che la causa sia il DNS.
- Fallisce solo quello attuale: problema del DNS attuale o del percorso.
- Entrambi falliscono: possibile problema del dominio o della connessione.
- Sempre lento: la risoluzione del nome è lenta.

Annotare i messaggi di errore (timed out, Nonexistent domain ecc.).

## Passare temporaneamente a un DNS pubblico

Per isolare il problema si possono provare 8.8.8.8 o 1.1.1.1. Registrare i valori originali e provare su un solo dispositivo. Se i siti si aprono, è probabile che la causa sia il DNS; ma prima di continuare a usarlo, verificare l'informativa sulla privacy del fornitore e l'impatto su sistemi aziendali, posta e VPN, poi ripristinare al termine.

## Svuotare la cache DNS

Su Windows si svuota con `ipconfig /flushdns` e si verifica con `ipconfig /displaydns`. Su macOS, dopo aver cambiato le impostazioni, riconnettersi alla rete o riavviare e verificare.

## Cosa verificare prima di cambiare

- Cosa si vuole risolvere
- I valori prima della modifica e come ripristinarli
- La gamma di dispositivi interessati
- Le impostazioni consigliate dal provider
- L'impatto su sistemi aziendali, posta e VPN

Cambiare senza uno scopo, solo perché «sembra più veloce», rende impossibile risalire alla causa.

## Avvertenze di sicurezza

Il DoH cifra le richieste in HTTPS e previene l'intercettazione. Tuttavia, se il browser usa il proprio DoH, sembra che le impostazioni DNS del sistema operativo non funzionino. Con un DNS pubblico i nomi interrogati vengono trasmessi, quindi leggere l'informativa del fornitore su come vengono gestiti i registri. è anche importante non installare alla leggera strumenti di «accelerazione DNS».

## Potrebbe essere un guasto del sito o del provider

Se è un solo sito, consultare le informazioni sui guasti di quel sito e provare con un'altra connessione come il tethering. Se non si apre nulla, consultare le informazioni sui guasti del provider e riavviare il router una sola volta. Anziché ripetere l'inizializzazione, annotare i risultati dell'isolamento e contattare l'assistenza.

## Riepilogo

- Isolare dal sintomo se si tratta del DNS
- Registrare i valori attuali prima di cambiarli
- Confrontare con un altro DNS tramite nslookup
- Ripristinare il DNS dopo un cambio temporaneo
- Attenzione alle sovrascritture di DoH e VPN

## Fonti

- JPNIC «Che cos'è il DNS»: [Pagina](https://www.nic.ad.jp/ja/basics/beginners/dns.html) (verificato il: 2026-12-12)
- Apple «Modificare le impostazioni DNS sul Mac»: [Pagina](https://support.apple.com/ja-jp/guide/mac-help/mh14127/mac) (verificato il: 2026-12-12)
- Microsoft «ipconfig»: [Pagina](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-commands/ipconfig) (verificato il: 2026-12-12)
- Microsoft «nslookup»: [Pagina](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-commands/nslookup) (verificato il: 2026-12-12)
- Microsoft «Get-DnsClientServerAddress»: [Pagina](https://learn.microsoft.com/ja-jp/powershell/module/dnsclient/get-dnsclientserveraddress) (verificato il: 2026-12-12)
- Microsoft «Proteggere il client DNS tramite HTTPS (DoH) in Windows Server 2022»: [Pagina](https://learn.microsoft.com/ja-jp/windows-server/networking/dns/doh-client-support) (verificato il: 2026-12-12)
