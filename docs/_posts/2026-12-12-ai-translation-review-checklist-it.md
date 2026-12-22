---
layout: post
title: "Checklist di verifica prima di usare la traduzione con l'IA"
description: "Prima di passare il testo originale a una traduzione con l'IA, riassumiamo la procedura da seguire in ordine: come consegnare l'originale, indicare terminologia e stile, riscontrare nomi propri e numeri, ritradurre al contrario, rivedere le espressioni culturali e fare una verifica finale da parte di una persona."
category: ai
translation_key: ai-translation-review-checklist
lang: it
permalink: /it/2026/12/12/ai-translation-review-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1307.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20translation%20review&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---
Questo articolo contiene pubblicità di affiliazione (link a prodotti).

La traduzione con l'IA può produrre in poco tempo bozze di documenti ed e-mail, ma lascia omissioni di significato, terminologia incoerente ed espressioni innaturali. Per documenti da inviare ai partner commerciali o testi da pubblicare, decidere in anticipo l'ordine dei controlli prima dell'uso riduce le sviste. Per la scelta dello strumento è utile anche la checklist per scegliere uno strumento di scrittura con l'IA, e per la gestione delle informazioni riservate la checklist per usare in sicurezza la chat con l'IA.

## 1. Decidere scopo e lettore

- È una bozza a uso interno, un documento da inviare a un cliente o un articolo da pubblicare?
- Il lettore conosce bene il settore o lo legge per la prima volta?
- Dove sono i punti in cui un errore non è ammesso, come importi, date, condizioni contrattuali o istruzioni che riguardano la sicurezza?

Prima si decide «se serve come bozza o come prodotto finito».

## 2. Consegnare l'originale così com'è

- Consegnare senza alterare la struttura di titoli, paragrafi, tabelle ed elenchi puntati
- Aggiungere il contesto precedente e successivo e la spiegazione del significato dei termini
- Separare chiaramente istruzioni e originale, ad esempio con «Quanto segue è il testo originale»
- Per i documenti lunghi, dividere per sezioni, ma allegare ogni volta lo stesso glossario
- Non correggere di iniziativa gli errori dell'originale. Le correzioni che cambiano il significato vanno verificate con chi ha scritto il testo

Le informazioni riservate o i dati personali non vanno incollati così come sono: si sostituiscono oppure si usa uno strumento con un contratto che non prevede l'uso dei dati per l'addestramento.

## 3. Specificare terminologia e stile

- Decidere i termini da tradurre e quelli da non tradurre (nomi di prodotto, codici, URL)
- Unificare lo stesso termine con la stessa traduzione (ad esempio workspace → «workspace»)
- Specificare lo stile (formale o informale, livello di cortesia, prima persona)
- Specificare formato e notazione (mantenere il Markdown, 13 dicembre 2026, 1.000 yen)

L'API di DeepL permette di fissare l'espressione con glossari, regole di stile e memorie di traduzione, e anche Google Cloud Translation consente di indicare con un glossario la traduzione di nomi di prodotto o di parole ambigue.

Esempio di richiesta:

> Traduci in italiano il seguente testo giapponese. Il lettore è un partner commerciale estero e lo stile è quello di un documento aziendale cortese. Unifica il termine per «preventivo» con «preventivo» e quello per «consegna» con «consegna», e non modificare importi, date e codici di modello. Non tradurre URL e nomi di prodotto e, per i punti incerti, aggiungi «[da verificare]».

## 4. Riscontrare nomi propri e numeri

Non basta leggere la traduzione: la si confronta con l'originale voce per voce.

| Voce da verificare | Cosa controllare |
| --- | --- |
| Nomi di persone, aziende, prodotti | La grafia non è cambiata? Corrisponde a quella ufficiale? |
| Codici di modello, codici, URL | Sono stati tradotti o mancano simboli? |
| Importi, percentuali | Cifre, decimali, simboli di valuta, caratteri a larghezza piena e metà non sono cambiati? |
| Date, periodi | L'ordine di anno, mese e giorno, prima o dopo la scadenza, i giorni della settimana non sono sbagliati? |
| Negazioni, condizioni | «Non fare X» o «in caso di X» non si sono invertiti? |

Per i numeri si cerca lo stesso valore nell'originale e nella traduzione, mentre per nomi di persone e prodotti si verifica la grafia sul sito ufficiale.

## 5. Verificare ritraducendo al contrario

La ritraduzione consiste nel riportare la traduzione alla lingua originale e nel controllare se il significato corrisponde all'originale.

- Farla solo per i paragrafi importanti, come contratti, importi e procedure
- Controllare che soggetto, negazione, condizioni, tempi verbali e quantità non siano cambiati
- Non serve ottenere una frase identica all'originale. Si cercano gli scostamenti di significato
- Non usarla per giudicare lo stile o la naturalezza

I punti che non coincidono si ritraducono tornando all'originale, oppure si verificano con una persona.

## 6. Rivedere le espressioni culturali

- Per proverbi e modi di dire, spiegare il significato o sostituirli con un'espressione vicina
- Saluti stagionali, ricorrenze ed espressioni religiose: verificare che si adattino alla cultura del lettore
- Titoli onorifici e forme di cortesia: allinearsi alle usanze locali, anche per l'ordine dei nomi
- Metafore, battute e testi pubblicitari: non tradurli alla lettera, ma dare priorità all'intenzione
- Verificare che associazioni legate a colori, numeri o animali non abbiano un altro significato

In caso di dubbio, si fa spiegare all'IA «come arriverà questa espressione al lettore locale» e decide una persona.

## 7. Far fare la verifica finale a una persona

- Una persona che sa leggere sia l'originale sia la traduzione controlla errori di significato, omissioni e aggiunte superflue
- Verifica che terminologia e stile siano coerenti e che le espressioni non creino problemi se pubblicate o inviate
- I termini tradotti definitivamente tornano nel glossario e si registra chi ha corretto cosa

La ISO 17100:2015 è la norma che definisce i requisiti di qualità dei servizi di traduzione, e l'output grezzo della traduzione automatica ne resta fuori. La traduzione dell'IA va trattata come bozza e usata solo dopo la verifica di una persona.

## Sintesi

- Decidere scopo e lettore e usarla presupponendo la verifica finale di una persona
- Consegnare l'originale preservando struttura e contesto e specificare terminologia, stile e notazione
- Riscontrare nomi propri e numeri confrontandoli con l'originale
- Usare la ritraduzione per controllare gli scostamenti di significato, non per giudicare lo stile
- Per le espressioni culturali, vedere anche come arrivano al lettore locale

Articoli simili: [Checklist di sicurezza prima di generare immagini con l'IA](/sns-affiliate-loop/it/2026/12/12/ai-image-generation-safety-checklist/), [Cosa verificare prima di creare le note di riunione con l'IA](/sns-affiliate-loop/it/2026/12/12/ai-meeting-notes-checklist/), [Sei cose da verificare prima di scrivere un prompt per l'IA](/sns-affiliate-loop/it/2026/12/12/ai-prompt-basics-checklist/)

## Fonti

- ISO «ISO 17100:2015 Translation services — Requirements for translation services»: [Pagina](https://www.iso.org/standard/59149.html) (verificato il: 2026-12-13)
- DeepL «API Documentation»: [Pagina](https://developers.deepl.com/docs) (verificato il: 2026-12-13)
- Google Cloud «Creating and using glossaries (Advanced)»: [Pagina](https://cloud.google.com/translate/docs/advanced/glossary) (verificato il: 2026-12-13)
