---
layout: post
title: "Voci da verificare quando si importano in un'app le flashcard create con l'IA"
description: "Riassumiamo la procedura per verificare in ordine, prima di importare in un'app le schede generate dall'IA: formato di esportazione, separatore, codifica dei caratteri, tag e nome del mazzo, duplicati e revisione dopo l'importazione."
category: learn
translation_key: learning-ai-flashcard-import-checklist
lang: it
permalink: /it/2026/12/12/learning-ai-flashcard-import-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-9029.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%25E3%2582%25AB%25E3%2583%25BC%25E3%2583%2589%25E3%2582%25B1%25E3%2583%25BC%25E3%2582%25B9%2F&link_type=text&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

Se si fa creare all'IA un mazzo di flashcard, l'elenco di domande e risposte torna come testo di conversazione o tabella Markdown. Incollandolo così com'è nell'app, anche titoli e frasi esplicative diventano una scheda, o le colonne si spostano a metà della risposta. Se si fissano le avvertenze generali in [Voci da verificare prima di iniziare a importare flashcard](/sns-affiliate-loop/it/2026/12/12/learning-flashcard-import-checklist/) e i mezzi di importazione e esportazione in [Come scegliere un'app per flashcard](/sns-affiliate-loop/it/2026/12/12/learning-flashcard-app-checklist/), si restringe ciò che resta da decidere.

## Decidere il formato di esportazione

Prima si verifica il formato leggibile dalla destinazione (CSV, separato da tab, JSON, Markdown ecc.), e se ce ne sono più di uno si sceglie il più semplice. Spesso bastano 4 colonne: fronte, retro, tag, nome del mazzo, con la prima riga come nomi delle colonne. Il formato deciso si scrive così com'è nell'istruzione all'IA. Specificando «prima riga front,back,tags,deck, separatore virgola, risposte che contengono virgole o a capo tra virgolette», diminuisce la quantità da correggere dopo. Si tolgono prima dell'importazione i preamboli, gli elenchi numerati, i blocchi di codice e i riepiloghi mescolati alla risposta dell'IA, e si verifica che l'inizio e la fine siano davvero schede.

## Uniformare il separatore

Il separatore si unifica in uno solo tra virgola, tab e punto e virgola. La virgola giapponese «、» non è un separatore, e la virgola a metà larghezza dentro la risposta divide le colonne in quel punto. Le virgole o i ritorni a capo dentro la risposta si proteggono racchiudendo il campo tra doppi apici o passando al separatore tab. Quando si esporta da una tabella Markdown si elimina la riga separatrice fatta solo di trattini e barre verticali, si tolgono le barre e si sposta ogni cella in una colonna. Si apre con un foglio di calcolo e si verifica che ogni riga abbia lo stesso numero di colonne.

## Verificare i caratteri corrotti

La codifica si unifica in UTF-8. Salvando con un foglio di calcolo diventa Shift_JIS (CP932) e si producono caratteri corrotti. Numeri cerchiati, wave dash, emoji, caratteri tradizionali, caratteri dipendenti dal sistema si corrompono facilmente: si aprono le prime, centrali e ultime righe e si controllano a occhio. Se c'è il BOM di UTF-8 può entrare un carattere invisibile prima del nome della colonna della prima riga, quindi se l'app non lo gradisce si risalva senza BOM.

## Aggiungere tag e nome del mazzo

I tag sono segni per filtrare dopo. Se ne mettono pochi con significato deciso - nome del materiale, capitolo, data di creazione, «IA», «da verificare» - e non si mescolano larghezza piena/metà o maiuscole/minuscole facendo oscillare la grafia. Il separatore di più tag (spazio o punto e virgola) si adatta alle specifiche dell'app. Il mazzo si fa uno per materia o materiale: dividerlo finemente per capitolo aumenta il lavoro di passaggio durante il ripasso. Per non creare nomi che differiscono da mazzi esistenti solo per maiuscole/minuscole, si controlla l'elenco prima dell'importazione.

## Non importare duplicati

Prima di importare si ordina il file e si guarda se ci sono domande uguali. Confrontando non solo le corrispondenze esatte ma ignorando spazi prima e dopo, larghezza piena e metà, presenza o assenza di punteggiatura, si trovano anche duplicati che differiscono solo nel modo di scrivere. Se si aggiunge a un mazzo esistente, prima si esporta quel mazzo e si confrontano le domande. Il trattamento dei duplicati varia per app: l'importazione testo di Anki, di default, tratta come «aggiornamento» le schede con la stessa prima colonna, rischiando di sovrascrivere le risposte esistenti. Si verifica se nella schermata di importazione si può scegliere «ignora» o «aggiungi come scheda separata», si fa una copia e se ne mettono poche in un mazzo di prova.

## Revisione

Subito dopo l'importazione si contano righe e schede per vedere se coincidono, e si aprono alcune schede dall'inizio, dal centro e dalla fine controllando corrispondenza fronte-retro, ritorni a capo, tag, nome del mazzo. Si verifica anche, cercando la stessa domanda, che i duplicati non siano aumentati. Infine si ripassano circa 5 schede e si controlla se la domanda è univoca e se la risposta coincide con il materiale originale. Per correggere, invece di farlo una per una nell'app, è meglio correggere il file originale e reimportarlo: si evitano gli stessi errori. Annotare in una riga cosa si è corretto e perché evita di ricreare le stesse schede.

## Riepilogo

- Scegliere un formato leggibile dalla destinazione e far output all'IA dopo aver deciso nomi delle colonne · separatore · virgolette
- Togliere preamboli e blocchi di codice, proteggere virgole · ritorni a capo · barre verticali con virgolette o tab e allineare il numero di colonne
- Salvare in UTF-8 e verificare numeri cerchiati · wave dash · emoji all'inizio e alla fine
- Uniformare la grafia di tag e nome del mazzo e confrontarla con l'elenco esistente senza esagerare
- Normalizzare e confrontare i duplicati prima dell'importazione, fare una copia e provare in un mazzo di prova
- Dopo l'importazione rivedere numero · duplicati · tag e correggere il file originale reimportando

## Fonti

- Anki Manual «Text Files»: [Pagina](https://docs.ankiweb.net/importing/text-files.html) (verificato il: 2026-12-13)
- RFC 4180 «Common Format and MIME Type for Comma-Separated Values (CSV) Files»: [Pagina](https://www.rfc-editor.org/rfc/rfc4180) (verificato il: 2026-12-13)
- Unicode «FAQ - UTF-8, UTF-16, UTF-32 & BOM»: [Pagina](https://www.unicode.org/faq/utf_bom.html) (verificato il: 2026-12-13)
