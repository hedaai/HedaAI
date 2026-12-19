# Etichetta IA sulle Immagini Amazon: Cosa Fare Adesso

[HedaAI Blog](README.md) · Amazon · 2026-08-23 · [Articolo originale](https://hedaai.com/it/blog/amazon-ai-image-disclosure-tag)

[English](../en/amazon-ai-image-disclosure-tag.md) · [简体中文](../zh/amazon-ai-image-disclosure-tag.md) · [Deutsch](../de/amazon-ai-image-disclosure-tag.md) · [Español](../es/amazon-ai-image-disclosure-tag.md) · [Français](../fr/amazon-ai-image-disclosure-tag.md) · **Italiano** · [Nederlands](../nl/amazon-ai-image-disclosure-tag.md) · [Português](../pt/amazon-ai-image-disclosure-tag.md)

> Su [HedaAI](https://hedaai.com/) il set standard di 12 immagini con testi costa 1 USD. I nuovi utenti idonei ricevono fino a 2 USD di credito. Il prezzo dei set personalizzati dipende dal numero di immagini.

Il **22 luglio 2026** Amazon ha chiesto ai venditori di identificare i contenuti di prodotto che includono persone fotorealistiche generate interamente dall'IA. La regola si trova nei [requisiti ufficiali per le immagini prodotto](https://sellercentral.amazon.com/help/hub/reference/G1881) di Amazon (serve l'accesso a Seller Central). Il meccanismo è una parola chiave nei metadati — `contains-synthetic-performer` — scritta nell'immagine prima del caricamento.

Se usi modelle o modelli generati dall'IA nelle immagini delle tue inserzioni, la cosa ti riguarda già ora. Abbiamo creato uno **[strumento gratuito di etichettatura in blocco](https://hedaai.com/free-tools/contains-synthetic-performer)** che scrive la parola chiave e la verifica, interamente nel tuo browser, senza registrazione e senza caricare nulla.

> **Su questo articolo.** È compilato dai [requisiti per le immagini prodotto](https://sellercentral.amazon.com/help/hub/reference/G1881) di Amazon in Seller Central, dal testo del New York General Business Law § 396-b (S.8420-A / A.8887-B) e dai nostri test su come si comporta l'etichetta nei flussi di lavoro reali. Riferimenti normativi e date sono citati perché tu possa verificarli. Non è consulenza legale: la pagina di Amazon fa fede e le policy possono cambiare.

## La regola in un paragrafo

Prima di caricare un'immagine che contiene una persona fotorealistica creata interamente dall'IA, usa un editor di metadati compatibile IPTC per aggiungere la parola chiave `contains-synthetic-performer` ai **metadati XMP** dell'immagine, nel campo **`dc:subject`**. Nelle parole di Amazon: "If you include this metadata, Amazon will add a disclosure to inform audiences that the image includes AI-generated people, where applicable."

La pagina ufficiale copre le **immagini prodotto**; la stampa che ha riportato l'annuncio ha indicato che rientrano anche i contenuti A+, quindi tratta allo stesso modo le persone IA nei banner A+. Amazon pubblica inoltre un articolo di aiuto dedicato, *How to tag media that contains an AI-generated person*, collegato dalla guida alle immagini.

## Cosa la attiva — e cosa no

È qui che la maggior parte dei venditori sbaglia in entrambe le direzioni. Il criterio non è "ho usato l'IA" e non è "c'è una persona".

| La tua immagine | Etichettare? |
|---|---|
| Una modella generata dall'IA che indossa o usa il tuo prodotto | **Sì** |
| Una persona generata dall'IA sullo sfondo di una scena lifestyle | **Sì** |
| Un contenuto A+ o un banner con una persona generata dall'IA | **Sì** |
| Una foto vera di una persona vera, anche molto ritoccata con l'IA | No |
| Una modella reale con lo sfondo sostituito dall'IA | No |
| Immagini del solo prodotto, senza persone | No |
| Cartoni, illustrazioni, mascotte stilizzate | No |
| Personaggi di film, videogiochi o opere simili | No |

Il discrimine è **fotorealistico + interamente sintetico + non una persona reale riconoscibile**. La legge dello Stato di New York definisce il performer sintetico come un asset digitale creato, riprodotto o modificato al computer con IA generativa o un algoritmo software, con l'intento di dare l'impressione di un'interpretazione umana da parte di qualcuno che non è una persona identificabile.

## Perché esiste questa legge

Amazon non se l'è inventata da sola. La legge di New York sulla divulgazione dei performer sintetici (**General Business Law § 396-b**, dai disegni di legge S.8420-A / A.8887-B) è entrata in vigore il **9 giugno 2026**. Richiede una divulgazione quando un performer sintetico sostituisce una persona reale nella pubblicità commerciale. Le sanzioni sono di **1.000 dollari per la prima violazione e 5.000 per quelle successive**, con una breve finestra per rimediare. Il requisito sui metadati di Amazon è il modo in cui un marketplace rende operativa quella legge su milioni di inserzioni.

## Tre modi per aggiungere l'etichetta

### 1. Uno strumento in blocco (il più rapido)

Trascina le immagini nel nostro **[strumento gratuito di etichettatura](https://hedaai.com/free-tools/contains-synthetic-performer)**. Scrive la parola chiave in XMP `dc:subject`, la rispecchia nel campo "Tag" di Windows così puoi controllarla in Esplora file, e poi rilegge ogni file di output per confermare che la parola chiave sia davvero arrivata. Tutto gira in locale nel browser: le immagini non lasciano il tuo dispositivo. Converte anche WebP in JPG, perché Amazon non accetta WebP.

### 2. ExifTool (il più preciso)

```
exiftool -xmp:dc:subject+=contains-synthetic-performer image.jpg
```

Il `+=` aggiunge invece di sostituire, così le parole chiave esistenti sopravvivono. Eseguilo su una cartella per elaborare un intero blocco.

### 3. Il sistema operativo (il meno affidabile)

Su Windows: clic destro sul file → Proprietà → Dettagli → scrivi la parola chiave in **Tag**. Su macOS: apri l'immagine in Anteprima → Strumenti → Mostra inspector → Parole chiave.

Entrambi funzionano, ma nessuno dei due scrive XMP standard in modo coerente fra i formati, quindi **verifica sempre dopo** invece di darlo per scontato.

## La parte che quasi tutti saltano: etichetta per ultimo, verifica per ultimo

I metadati sono fragili. Tra il momento in cui etichetti un file e il momento in cui arriva ad Amazon, di solito passa per diversi passaggi — ritocco, compressione, ridimensionamento, conversione di formato, una libreria di asset, un portale di agenzia. **Molti di questi eliminano i metadati in esportazione.**

Una regola pratica emersa dai nostri test:

- **Elimina l'etichetta:** qualsiasi ricodifica — strumenti di compressione, esportazioni "salva per il web", ridimensionamento, conversione di formato, la maggior parte delle app social e di messaggistica
- **Mantiene l'etichetta:** copiare il file, comprimerlo in ZIP, inviarlo come allegato, caricarlo così com'è

Quindi l'ordine conta:

1. Finalizza completamente l'immagine — tutto il ritocco, il ridimensionamento, il taglio, la conversione di formato
2. **Poi** scrivi l'etichetta
3. Verifica subito prima di caricare
4. Conserva il file verificato come master da cui caricare

Se da questo articolo ricordi una cosa sola: **etichettare non è un passaggio da fare una volta all'inizio. È l'ultima cosa che fai prima del caricamento.**

## Come verificare

Il controllo rigoroso:

```
exiftool -xmp:dc:subject image.jpg
```

L'output deve contenere `contains-synthetic-performer`. Su Windows puoi anche fare clic destro → Proprietà → Dettagli e guardare la riga **Tag**, anche se la sua comparsa dipende dalla versione di Windows e dai codec installati. **Amazon legge l'XMP**, quindi fidati di ExifTool più che di Esplora file.

Il nostro strumento gratuito esegue questo controllo per te in automatico: dopo aver scritto ogni file rilegge l'XMP dall'output e segnala il successo solo quando la parola chiave è confermata su disco.

## Due trappole collegate, già che ci sei

**Il WebP non è accettato.** I formati supportati da Amazon sono JPEG (consigliato), TIFF, PNG e GIF non animata. Il WebP non è in elenco, quindi se il tuo strumento IA esporta WebP, converti in JPG: un WebP etichettato resta comunque un caricamento rifiutato.

**Controlla le dimensioni nello stesso passaggio.** La specifica di Amazon è **da 500 a 10.000 pixel sul lato lungo**, e JPEG è il formato consigliato. Dato che stai comunque toccando ogni immagine, è un momento economico per intercettare quelle fuori intervallo. Ingrandire aggiunge solo sfocatura: riesporta dalla sorgente.

## Se generi immagini con HedaAI

Le immagini prodotte con una modella IA del cast integrato ricevono l'etichetta di divulgazione **scritta automaticamente al download** — proprio al momento del download, dopo filigrana e upscaling, così nulla nella pipeline può rimuoverla in seguito. Le immagini del solo prodotto, senza persone, non vengono mai etichettate, e puoi disattivare il comportamento nelle impostazioni dell'account se etichetti con il tuo flusso di lavoro.

## Una checklist in cinque passi

1. Individua quali delle tue inserzioni online usano persone generate dall'IA
2. Sistema la causa: rendi l'etichettatura l'ultimo passaggio del tuo flusso immagini, non il primo
3. Etichetta in blocco le immagini che stai per caricare
4. Verifica ciascuna subito prima del caricamento — non dare per scontato che l'etichetta sia sopravvissuta
5. Ricarica i file per le inserzioni esistenti che vuoi coprire; le modifiche locali da sole non cambiano nulla su Amazon

## Frequently asked questions

### Che cosa richiede esattamente Amazon?

La parola chiave contains-synthetic-performer scritta nei metadati XMP dell'immagine, nel campo dc:subject, prima del caricamento. Amazon legge quel campo e mostra un avviso nell'inserzione dove pertinente.

### Quali immagini vanno etichettate?

Solo quelle che contengono una persona fotorealistica generata interamente dall'IA e non basata su un essere umano reale. Vale per immagine principale, immagini secondarie e contenuti A+. La fotografia reale (comprese persone reali ritoccate con IA), le immagini senza persone, i cartoni e le illustrazioni e i personaggi di film o videogiochi non ne hanno bisogno.

### Riguarda anche le inserzioni pubblicate prima dell'annuncio?

L'indicazione di Amazon riguarda i file che carichi. Modificare un file sul tuo computer non cambia nulla in un'inserzione già online: l'etichetta arriva ad Amazon solo tramite un caricamento. Se vuoi coprire inserzioni esistenti devi ricaricare i file etichettati.

### L'etichetta sopravvive al mio flusso di lavoro abituale?

Spesso no. Compressione, ridimensionamento, conversione di formato e molti editor eliminano i metadati in esportazione. Copiare, comprimere in ZIP e inviare come allegato li conservano. Per questo conviene etichettare per ultimo e verificare subito prima del caricamento.

### Cosa succede se non etichetto un'immagine che lo richiedeva?

La norma di riferimento è il New York General Business Law § 396-b, che prevede 1.000 dollari per la prima violazione e 5.000 per le successive, con una breve finestra per rimediare. L'applicazione da parte di Amazon è una questione separata di policy del marketplace.

### Devo farlo a mano per ogni immagine?

No. HedaAI ha uno strumento gratuito nel browser che etichetta in blocco e verifica ogni file, e le immagini generate con HedaAI usando una modella IA ricevono l'etichetta automaticamente al download.
