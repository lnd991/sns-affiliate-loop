---
layout: post
title: "Cambiare l'assegnazione dei tasti per lavorare meglio — procedura di remap da provare uno alla volta"
description: "Quando si cambia il ruolo di un tasto scomodo o inutilizzato: riepiloghiamo in ordine la copia dell'assegnazione originale, la scelta dello strumento, il controllo dei conflitti con le scorciatoie, le attenzioni con il layout giapponese e la preparazione al ripristino."
category: device
translation_key: keyboard-remap-checklist
lang: it
permalink: /it/2026/12/12/keyboard-remap-checklist/
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-899.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/dp/B01HGGWZMG/?tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Premere per sbaglio lo stesso tasto, sentire affaticato solo il mignolo, avere tasti inutilizzati che danno fastidio. In questi casi è utile il «remap», cioè cambiare l'assegnazione dei tasti. Tuttavia, cambiando tutto insieme non si capisce più la causa: si cambia e si prova un tasto alla volta.

## 1. Restringere a un solo tasto problematico

Scrivi in una riga la situazione concreta, per esempio «volevo premere Caps Lock e ho premuto Shift» o «il tasto di conversione è troppo lontano». Se hai dolore, rivedi non solo i tasti ma anche la posizione della tastiera e le pause.

## 2. Annotare l'assegnazione originale

Conserva in appunti o screenshot nome e ruolo dei tasti prima della modifica. Se si tratta di impostazioni per singola applicazione, annota anche quale applicazione.

## 3. Verificare se bastano le impostazioni del sistema operativo

Su macOS si può cambiare il comportamento di Control o Option da «Impostazioni di Sistema» → «Tastiera» → «Scorciatoie da tastiera» → «Tasti modificatori»; la guida ufficiale riporta l'esempio di impostare Caps Lock su Control. Si ripristina con «Ripristina impostazioni predefinite».

Su Windows molti tasti non si possono cambiare solo con le impostazioni del sistema: si usano gli strumenti descritti più avanti.

## 4. Scegliere lo strumento

- Impostazioni del sistema operativo: cambiare solo ciò che è supportato, come i tasti modificatori. Non serve software aggiuntivo
- Keyboard Manager di Microsoft PowerToys: su Windows permette di riassegnare tasti, scorciatoie e testo. È possibile anche specificare la singola applicazione
- Firmware della tastiera stessa: se il modello lo supporta, si configura indipendentemente dal PC collegato. Verifica modelli supportati e metodo nelle indicazioni del produttore

Il Keyboard Manager di PowerToys è attivo solo mentre PowerToys è in esecuzione. Chiudendolo la riassegnazione non si applica: è anche un modo per ripristinare.

## 5. Globale o per singola applicazione?

Lo stesso tasto ha significati diversi a seconda dell'applicazione. PowerToys può riassegnare per applicazione specificando il nome del processo. Prima prova in modo globale, e solo quando un'applicazione crea problemi separa le impostazioni: così non si moltiplicano le configurazioni.

## 6. Controllare i conflitti con le scorciatoie

Elenca le combinazioni che usi di frequente prima e dopo la modifica: copia, incolla, annulla, salva, cambio finestra, cambio lingua di input, attivazione/disattivazione dell'IME e così via. Su Windows Ctrl+Space è l'IME cinese, Windows+slash è la riconversione, Windows+Space cambia la lingua di input. Spostando i tasti modificatori queste combinazioni possono diventare difficili da premere.

Inoltre non si possono riassegnare combinazioni riservate dal sistema come Windows+L o Ctrl+Alt+Del, né i tasti Fn. Nei giochi la riassegnazione può non funzionare, e anche la documentazione ufficiale ne sconsiglia l'uso. Per organizzare le operazioni frequenti puoi consultare anche [come memorizzare le scorciatoie da tastiera](/sns-affiliate-loop/it/2026/12/12/keyboard-shortcut-learning/).

## 7. Con il layout giapponese, controllare prima i tasti IME

Il layout giapponese ha tasti che non esistono in quello inglese: Hankaku/Zenkaku (mezza larghezza/larghezza intera), Muhenkan (nessuna conversione), Henkan (conversione), Katakana/Hiragana, Eisū (alfanumerico) ecc. L'attivazione dell'IME e la conversione dipendono da questi tasti e dalle impostazioni IME: cambiandone il ruolo si può non riuscire più a inserire il giapponese.

Controlla prima l'assegnazione attuale nelle impostazioni di Microsoft IME e, se cambi, parti da tasti non legati all'IME. Anche con il layout inglese le operazioni dell'IME giapponese non sono necessariamente sugli stessi tasti. Anche il classico «Caps Lock su Ctrl» non si applica così com'è al layout giapponese, perché in alcuni modelli il Caps Lock si trova sulla posizione del tasto Eisū. Confronta la stampa reale con il nome del tasto riconosciuto dal sistema operativo. Se vuoi rivedere il layout prima di cambiare tastiera, i punti di controllo sono nella [scelta del layout della tastiera: controlli prima dell'acquisto](/sns-affiliate-loop/it/2026/12/12/keyboard-layout-selection-checklist/).

## 8. Ordine di prova e ripristino

In un'applicazione che non crea problemi se si rompe, come il Blocco note, digita in giapponese con l'IME attivo e disattivato, verifica le scorciatoie più usate, le impostazioni dopo il riavvio e il risultato dopo una settimana di utilizzo.

Prepara il ripristino per ogni strumento: su macOS «Ripristina impostazioni predefinite», su PowerToys eliminate o disattivate la configurazione, per il firmware conservate il file di configurazione prima di scriverlo. Alla schermata di accesso il Keyboard Manager non funziona: prima di cambiare tasti usati per la password, assicurati di poter usare un'altra tastiera o la tastiera sullo schermo.

## Fonti

- Microsoft Learn «Riassegnare tasti e scorciatoie con PowerToys Keyboard Manager»: [Pagina](https://learn.microsoft.com/ja-jp/windows/powertoys/keyboard-manager) (verificato il: 2026-12-12)
- Apple «Modificare il comportamento dei tasti modificatori sul Mac»: [Pagina](https://support.apple.com/ja-jp/guide/mac-help/mchlp1011/mac) (verificato il: 2026-12-12)
- Microsoft «Scorciatoie da tastiera di Windows»: [Pagina](https://support.microsoft.com/ja-jp/windows/keyboard-shortcuts-in-windows-dcc61a57-8ff0-cffe-9796-cb9706c75eec) (verificato il: 2026-12-12)
