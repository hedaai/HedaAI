# Dimensioni Immagini Prodotto per Ogni Marketplace (2026)

[HedaAI Blog](README.md) · Guide · 2026-08-27 · [Articolo originale](https://hedaai.com/it/blog/product-image-sizes-by-marketplace)

[English](../en/product-image-sizes-by-marketplace.md) · [简体中文](../zh/product-image-sizes-by-marketplace.md) · [Deutsch](../de/product-image-sizes-by-marketplace.md) · [Español](../es/product-image-sizes-by-marketplace.md) · [Français](../fr/product-image-sizes-by-marketplace.md) · **Italiano** · [Nederlands](../nl/product-image-sizes-by-marketplace.md) · [Português](../pt/product-image-sizes-by-marketplace.md)

> Su [HedaAI](https://hedaai.com/) il set standard di 12 immagini con testi costa 1 USD. I nuovi utenti idonei ricevono fino a 2 USD di credito. Il prezzo dei set personalizzati dipende dal numero di immagini.

Ogni marketplace vuole un file leggermente diverso, e la differenza tra "accettato" e "rifiutato" spesso è di 200 pixel. Questa guida è il prontuario delle **dimensioni immagini prodotto** che teniamo aperto quando lanciamo un catalogo su più canali: una riga per piattaforma, più il file master unico che le alimenta tutte.

In breve: scatta e conserva un **master quadrato da 2000 x 2000 px in sRGB** per ogni ripresa ed esporta verso il basso per ciascun canale. Mai ingrandire, mai modificare un export — torna sempre al master.

## La risposta che va bene quasi ovunque

Se ricordi una cosa sola:

| Impostazione | Valore | Perché |
|---|---|---|
| Proporzione | 1:1 quadrata | Riempie le griglie senza tagli |
| Risoluzione | 2000 x 2000 px | Raggiunge o supera ogni raccomandazione |
| Colore | sRGB | Standard del web; il CMYK sposta i colori al caricamento |
| Formato | JPEG (PNG se serve trasparenza) | Accettato ovunque, file leggeri |
| Qualità | 80–90 | Visivamente senza perdite, circa metà del peso di 100 |
| Sfondo | Bianco puro per l'immagine principale | Supera la revisione ovunque; default sicuro |

Questo singolo file è conforme su Amazon, Shopify, eBay, Etsy, Walmart, Temu, TikTok Shop e Google Shopping. Tutto il resto è il dettaglio per piattaforma che serve quando una categoria o un limite ti blocca.

## Il prontuario

| Piattaforma | Proporzione | Minimo | Consigliato | Max file / peso | Sfondo immagine principale |
|---|---|---|---|---|---|
| Amazon | 1:1 (flessibile) | 500 px lato lungo | 1600–2000 px lato lungo | 10000 px | Bianco puro (RGB 255, 255, 255) |
| Shopify | 1:1 | — | 2048 x 2048 px | 4472 x 4472 px, 20 MB | A scelta; il bianco converte |
| eBay | 1:1 | 500 px lato lungo | 1600 px lato lungo | 12 MB | Bianco o molto chiaro |
| Etsy | 1:1 (mostra anche 4:3) | 1000 px | 2000 px lato corto | ~1 MB per file | Ambientato o bianco |
| Walmart | 1:1 | 1000 x 1000 px | 2000 x 2000 px | 5 MB | Bianco puro |
| Temu | 1:1 | 800 x 800 px | 1340 x 1340 px+ | — | Bianco o chiaro pulito |
| TikTok Shop | 1:1 | 600 x 600 px | 800 x 800 px+ | 5 MB | Bianco pulito o chiaro |
| Google Shopping | 1:1 preferito | 100 x 100 px (250 px abbigliamento) | 800 x 800 px+ | 16 MB | Bianco, senza testo promozionale |

Le piattaforme rivedono queste specifiche e le eccezioni di categoria esistono (abbigliamento, media, gioielleria e merci pericolose spesso differiscono). Prima di qualsiasi caricamento massivo, la documentazione per i venditori fa testo.

### Amazon

Il numero che conta è 1600 px sul lato lungo: attiva lo zoom, e lo zoom è correlato alla conversione. L'immagine principale richiede anche sfondo bianco puro con il prodotto che occupa circa l'85% dell'inquadratura. Regole complete nei nostri [requisiti immagini prodotto Amazon](amazon-product-image-requirements.md) e nella [guida a dimensioni e risoluzione delle immagini Amazon](amazon-image-size-and-resolution-guide.md).

### Shopify

Shopify è la più permissiva del gruppo, ed è proprio per questo che i negozi diventano disomogenei. Scegli una proporzione per tutto il catalogo e mantienila: proporzioni discordanti fanno sembrare amatoriale una pagina collezione prima ancora che si legga una parola. Vedi la guida a [dimensioni e misure delle immagini su Shopify](shopify-product-image-size-and-dimensions.md).

### eBay, Etsy e Walmart

Il minimo di 500 px di eBay è un pavimento, non un obiettivo: 1600 px attiva lo zoom ed è ciò che gli acquirenti si aspettano. Etsy è l'anomalia con un tetto di **peso** intorno a 1 MB, quindi comprimi con attenzione invece di ridurre le dimensioni. Walmart è la più severa sull'immagine principale: minimo 1000 px, bianco puro, solo prodotto. Dettagli in [requisiti fotografici eBay](ebay-listing-photo-requirements.md), [consigli fotografici per Etsy](etsy-product-photo-tips.md) e [requisiti immagini Walmart Marketplace](walmart-marketplace-image-requirements.md).

## Misure per adv e social

I tuoi creativi nascono dallo stesso master, ritagliati — mai stirati.

| Posizionamento | Proporzione | Dimensione |
|---|---|---|
| Feed Meta | 1:1 | 1080 x 1080 px |
| Storie e Reels Meta / TikTok | 9:16 | 1080 x 1920 px |
| Instagram verticale | 4:5 | 1080 x 1350 px |
| Pinterest | 2:3 | 1000 x 1500 px |
| Google Shopping | 1:1 | 800 x 800 px+ |

Scatta con margine, così un master quadrato sopravvive a un ritaglio 9:16. Se il prodotto occupa già il 90% del quadrato, il taglio verticale lo dimezza. La nostra guida su [come riutilizzare una foto prodotto su tutti i canali](repurpose-product-photos-across-channels.md) spiega l'ordine dei ritagli.

## Formato e compressione

- **JPEG** — lo standard per la fotografia. Qualità 80–90 è visivamente identica a una frazione del peso.
- **PNG** — solo quando serve vera trasparenza (loghi, sovrapposizioni). Una foto in PNG è inutilmente enorme.
- **WebP / AVIF** — ottimi sul tuo sito, irregolari sui marketplace. Per i caricamenti resta su JPEG.
- **Non risalvare un JPEG più volte.** Ogni salvataggio ricomprime e aggiunge artefatti. Modifica il master ed esporta una volta.

Sul tuo negozio i file troppo pesanti sono un costo di conversione reale — vedi [come comprimere le immagini Shopify senza perdere qualità](compress-shopify-images-without-losing-quality.md).

## Un workflow con master che scala

1. Scatta o genera a **2000 x 2000 px** quadrato, sRGB.
2. Archivia i master in una cartella per SKU, con nomi tipo `sku-shot-01.jpg`: i nomi descrittivi aiutano la SEO delle immagini.
3. Esporta per canale dal master, mai da un export.
4. Comprimi in fase di export, non prima.
5. Quando una piattaforma cambia le specifiche, rilancia l'intero export: un comando, non un nuovo shooting.

## Ottenere ogni misura da una sola foto

Il motivo per cui la maggior parte dei venditori finisce con immagini disomogenee, ingrandite o rifiutate è semplice: hanno solo le foto inviate dal fornitore. Tutto ciò che viene dopo è un compromesso.

Con [HedaAI](https://hedaai.com/) carichi una o più foto reali e ottieni un set completo di 12 immagini e-commerce — 8 immagini principali e di galleria più 4 banner A+ — generate ad alta risoluzione, con forma, colore ed etichette reali del prodotto preservati. Escono quadrate e pronte per i marketplace, così lo stesso set alimenta Amazon, Shopify, eBay, Temu e TikTok Shop senza rifare le foto. I nuovi account ricevono fino a 2 USD di credito gratuito (circa due prodotti gratis), poi ogni prodotto costa $1.00; la prima generazione è un'anteprima con filigrana, e il primo pagamento rimuove le filigrane e sblocca i download in 2K HD. Vedi la [pagina esempi](https://hedaai.com/examples) e i prezzi.

## In sintesi

Smetti di imparare a memoria i pixel di ogni piattaforma. Conserva un master quadrato da 2000 px in sRGB per ogni scatto, esporta verso il basso per canale, comprimi in export e controlla le due specifiche che vengono davvero applicate: risoluzione minima e sfondo dell'immagine principale. Fallo bene una volta e ogni nuovo marketplace diventa un export di cinque minuti invece di un nuovo shooting.

## Frequently asked questions

### Qual è la dimensione migliore per un'immagine prodotto universale?

Un quadrato da 2000 x 2000 px in sRGB, salvato in JPEG con qualità 80–90. Raggiunge o supera la dimensione consigliata su ogni grande marketplace, si riduce in modo pulito e lascia margine per ritagliare altre proporzioni senza ingrandire.

### Le immagini prodotto devono essere quadrate o verticali?

Quadrate 1:1 per le inserzioni sui marketplace: Amazon, Temu, TikTok Shop, Walmart e la maggior parte dei temi Shopify mostrano griglie quadrate. Tieni i ritagli verticali 4:5 o 9:16 per social e advertising, esportati dallo stesso master quadrato.

### Le dimensioni delle immagini influiscono su SEO e velocità della pagina?

Sì, ma risoluzione e peso del file sono cose diverse. Carica in alta risoluzione perché lo zoom funzioni e lascia che il CDN della piattaforma serva le versioni ridotte. Sul tuo sito comprimi e usa formati moderni, così le immagini grandi non rallentano la pagina.

### 1600 px bastano per Amazon?

1600 px sul lato lungo è la soglia che attiva lo zoom di Amazon, quindi è il minimo pratico. 2000 px è l'obiettivo comodo e offre uno zoom più nitido sugli schermi ad alta densità.

### Posso ingrandire una piccola foto del fornitore per raggiungere il minimo?

Tecnicamente sì, ma sia i revisori sia gli acquirenti se ne accorgono. I file ingranditi appaiono morbidi e pixelati nello zoom, e questo viene letto come bassa qualità. Meglio rifare la foto o rigenerare l'immagine a piena risoluzione.
