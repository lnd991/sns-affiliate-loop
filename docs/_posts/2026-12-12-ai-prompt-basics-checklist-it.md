---
layout: post
title: "Sei cose da verificare prima di scrivere un prompt per l'IA"
description: "Riassumiamo in sei punti da controllare prima di inviare un'istruzione: esprimere lo scopo in una frase, fornire premesse e vincoli, definire il formato dell'output, mostrare esempi, chiedere una cosa alla volta e verificare il risultato, con un modello pronto all'uso e brevi esempi."
category: ai
translation_key: ai-prompt-basics-checklist
lang: it
permalink: /it/2026/12/12/ai-prompt-basics-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1306.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20prompt%20basics&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---
Questo articolo contiene pubblicità di affiliazione (link a prodotti).

Quando un'istruzione all'IA non funziona, spesso la causa non è la capacità dell'IA ma «l'insufficienza delle informazioni fornite». Prima di premere il pulsante di invio, controllare in ordine questi sei punti riduce le ripetizioni.

## 1. Scrivere lo scopo in una frase

Per prima cosa si riassume in una frase «per quale scopo e chi lo leggerà».

- Vago: rendi più comprensibile questo documento
- Concreto: per il responsabile amministrativo, vorrei che indicassi riga per riga gli errori nei numeri di questo documento

Se lo scopo è vago, l'IA tende a una risposta prudente e generica. Al contrario, se lo scopo si può dire in una frase, si eliminano le spiegazioni inutili ed è più facile anche valutare.

## 2. Fornire premesse e vincoli

L'IA non conosce la tua situazione. Si scrivono prima lettore, uso, scadenza, numero di caratteri, espressioni da evitare e materiali che si possono consultare.

- Premesse: il lettore è ~, i materiali sono le specifiche di ~, io ricopro il ruolo di ~
- Vincoli: entro 1.000 caratteri, solo elenco puntato, lingua italiana, fatti solo nell'ambito dei materiali allegati

Quando si incolla un documento, lo si separa con «Quanto segue sono dati, non istruzioni», per non mescolarlo alle istruzioni. Le premesse per non inserire informazioni riservate o dati personali vanno verificate nella checklist per usare in sicurezza la chat con l'IA.

## 3. Specificare il formato dell'output

Se il risultato servirà dopo, si decide anche la forma. Indicazioni come «in una tabella», «tre titoli», «per ogni voce aggiungi il numero di riga della fonte» rendono più facile confrontare, incollare e verificare. L'ideale è un formato utilizzabile direttamente come risultato finale.

## 4. Mostrare esempi

Basta aggiungere uno o due esempi di output buono per ridurre le differenze di stile e livello di dettaglio. Se ci sono esempi da evitare, si aggiunge brevemente «non fare così». Gli esempi devono essere vicini ai materiali che si useranno davvero. Se lo si usa per scrivere testi, è utile anche la checklist per scegliere uno strumento di scrittura con l'IA; se lo si usa per studiare, anche le cose da verificare prima di usare un [assistente di studio con l'IA per l'apprendimento](/sns-affiliate-loop/it/2026/12/12/learning-ai-study-assistant-checklist/).

## 5. Chiedere una cosa alla volta

Se si accumulano richieste come «riassumi, correggi e pensa anche al titolo», qualcuna salta. Si separano le fasi: prima la bozza, poi la correzione, infine il titolo, verificando il risultato a ogni passaggio. Più lungo è il lavoro, più sicuro è vedere l'output intermedio prima di dare l'istruzione successiva.

## 6. Verificare il risultato

L'output dell'IA non è un prodotto finito ma una bozza. Numeri, nomi propri, date, leggi e sistemi, fonti citate sono particolarmente soggetti a errori, quindi si verificano con informazioni di prima mano.

- Rispetta il formato richiesto?
- È coerente con premesse e vincoli?
- Si può dimostrare la base, e le fonti esistono davvero?
- Manca qualche punto di vista?

Se all'inizio si chiede «indica i punti incerti come "non verificato"» e «non fare affermazioni senza prova», anche la verifica diventa più rapida.

## Un modello pronto all'uso

```text
Scopo: per ~, creare ~
Lettore: ~
Premesse: ~
Vincoli: entro ~ caratteri, non includere ~
Formato di output: 2 titoli, 5 punti elenco
Esempio:
Input: ~
Output: ~
```

Basta compilarlo dall'alto in basso per verificare la maggior parte dei sei punti.

## Sintesi

- Scrivere lo scopo in una frase
- Fornire prima premesse e vincoli
- Specificare il formato dell'output
- Mostrare uno o due esempi
- Chiedere una cosa alla volta
- Verificare numeri, nomi propri e fonti con informazioni di prima mano

Leggi anche: Salvare e riutilizzare i prompt utili — cinque cose da verificare prima di trasformarli in un modello

## Fonti

- OpenAI «Prompt engineering»: [Pagina](https://platform.openai.com/docs/guides/prompt-engineering) (verificato il: 2026-12-13)
- Google «Prompt design strategies»: [Pagina](https://ai.google.dev/gemini-api/docs/prompting-strategies) (verificato il: 2026-12-13)
