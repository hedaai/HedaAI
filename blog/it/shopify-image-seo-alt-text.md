# SEO Immagini Shopify: Alt Text, Nomi File e Velocità (2026)

[HedaAI Blog](README.md) · Shopify · 2026-07-29 · [Articolo originale](https://hedaai.com/it/blog/shopify-image-seo-alt-text)

[English](../en/shopify-image-seo-alt-text.md) · [简体中文](../zh/shopify-image-seo-alt-text.md) · [Deutsch](../de/shopify-image-seo-alt-text.md) · [Español](../es/shopify-image-seo-alt-text.md) · [Français](../fr/shopify-image-seo-alt-text.md) · **Italiano** · [Nederlands](../nl/shopify-image-seo-alt-text.md) · [Português](../pt/shopify-image-seo-alt-text.md)

> Su [HedaAI](https://hedaai.com/) il set standard di 12 immagini con testi costa 1 USD. I nuovi utenti idonei ricevono fino a 2 USD di credito. Il prezzo dei set personalizzati dipende dal numero di immagini.

Le immagini dei prodotti sono probabilmente gli elementi più pesanti delle tue pagine Shopify — e uno degli asset SEO più trascurati che possiedi. Gestite correttamente, la **SEO delle immagini Shopify** ti porta traffico da Google Immagini, fornisce contesto all'algoritmo di ricerca principale e mantiene le pagine abbastanza veloci da posizionarsi e convertire. Gestite male, abbassano silenziosamente i tuoi Core Web Vitals e ti fanno perdere traffico facile.

Questa guida è la versione pratica: una semplice formula per l'alt text con esempi, come rinominare i file prima del caricamento, obiettivi di compressione per la velocità, e le ottimizzazioni di lazy loading e preload che fanno davvero la differenza.

## Scrivi un alt text che comprenda sia gli acquirenti che Google

L'alt text descrive un'immagine per i lettori di schermo e per i crawler che non possono "vedere" i pixel. È anche un segnale di ranking per Google Immagini e un piccolo ma reale indizio contestuale per la tua pagina prodotto. La maggior parte dei negozi lo lascia vuoto o lo riempie di keyword — entrambi gli approcci sprecano lo spazio.

### Una semplice formula per l'alt text

Usa questo schema e non ci penserai mai più:

**`[colore/materiale] + [tipo di prodotto] + [attributo chiave] + [contesto]`**

Mantienilo naturale, sotto i ~125 caratteri, e salta i filler come "immagine di" o "foto di" — i lettori di schermo già annunciano che si tratta di un'immagine.

| Immagine | Alt text debole | Alt text forte |
|---|---|---|
| Foto principale del prodotto | `IMG_4821.jpg` | `borraccia termica in acciaio inox nero opaco, 750ml` |
| Foto lifestyle | `borraccia fuori` | `donna che beve da una borraccia termica nera su un sentiero di montagna` |
| Foto di dettaglio | `primo piano` | `tappo a vite ermetico su borraccia termica nera` |
| Variante colore | `blu` | `borraccia termica blu oceano, 750ml` |

### Le regole dell'alt text che contano

- **Descrivi ciò che è effettivamente nel frame**, non l'intera lista di keyword.
- **Una keyword naturale è sufficiente** — l'accuratezza batte la densità.
- **Varia il testo per ogni immagine.** Otto alt text identici sembrano spam; ogni immagine mostra qualcosa di diverso, quindi descrivilo.
- **Lascia vuoto l'alt per le immagini decorative** (alt vuoto) così i lettori di schermo le saltano — si applica agli elementi grafici di sfondo, non alle foto dei prodotti.

In Shopify, puoi modificare l'alt text direttamente nella sezione media di ogni prodotto (clicca sull'immagine, poi "Aggiungi alt text"). Le immagini di tema e collezione si impostano nell'editor del tema.

## Rinomina i file prima di caricarli

Ecco l'errore che la maggior parte dei venditori commette: **Shopify mantiene il nome file originale**, e non puoi rinominare facilmente un'immagine dopo il caricamento. Quindi `IMG_4821.jpg` resterà nel tuo URL per sempre a meno che tu non elimini e ricarichi il file. Fallo bene una volta sola, prima del caricamento.

Un buon nome file rispecchia un buon alt text — descrittivo, in minuscolo, con trattini:

- ✅ `borsa-tracolla-pelle-tan.jpg`
- ✅ `borraccia-termica-nera-750ml.webp`
- ❌ `IMG_4821.JPG`
- ❌ `final_v2_FINAL (1).png`
- ❌ `borsa_tracolla_pelle_tan.jpg` (usa i trattini, non gli underscore — Google tratta i trattini come separatori di parole)

Per un prodotto con più immagini, mantieni uno schema coerente così i file si ordinano in modo logico e rimangono facili da gestire: `nome-prodotto-principale.jpg`, `nome-prodotto-lato.jpg`, `nome-prodotto-dettaglio.jpg`, `nome-prodotto-lifestyle.jpg`. La coerenza paga quando aggiorni 200 SKU. Per un quadro completo sulla creazione di un set di immagini, consulta la nostra [guida alle immagini prodotto Shopify](shopify-product-image-guide.md).

## Comprimi per la velocità (e i Core Web Vitals)

Le immagini sono solitamente il 60–80% del peso di una pagina, quindi è lì che si vince o si perde sulla velocità. I Core Web Vitals di Google — in particolare il Largest Contentful Paint (LCP), che è quasi sempre l'immagine principale del prodotto — influenzano direttamente sia il posizionamento che la conversione.

Obiettivi da raggiungere:

| Parametro | Obiettivo | Perché è importante |
|---|---|---|
| Dimensione file per immagine | Sotto i ~200KB dove possibile | Payload ridotto, LCP più veloce |
| Formato | WebP (o JPEG di alta qualità) | Il WebP è ~25–35% più leggero del JPEG |
| Dimensioni al caricamento | ~2048px sul lato più lungo | Abbastanza grande per lo zoom, non inutilmente enorme |
| Qualità JPEG | 80–85% | Visivamente senza perdite, file molto più piccoli |

Shopify già serve WebP responsive e convertito automaticamente tramite il suo CDN, ma questo non ti salva dal caricare una foto da 5MB scattata con lo smartphone — il file sorgente deve essere ragionevole. Comprimi prima del caricamento e sommi i risparmi.

La trappola è comprimere troppo finché i bordi diventano sgranati e gli sfondi bianchi diventano grigi — la qualità è il tuo brand. Spieghiamo come trovare il giusto equilibrio in [comprimi le immagini Shopify senza perdere qualità](compress-shopify-images-without-losing-quality.md), e le dimensioni di partenza corrette nella nostra guida alle [dimensioni delle immagini prodotto Shopify](shopify-product-image-size-and-dimensions.md).

## Lazy load e preload delle immagini giuste

L'ordine di caricamento è importante quanto la dimensione del file. Due modifiche fanno la maggior parte del lavoro:

- **Lazy-load per le immagini sotto la piega.** Le immagini verso cui l'acquirente non ha ancora scorso non dovrebbero bloccare il rendering iniziale. La maggior parte dei temi Shopify moderni aggiunge già `loading="lazy"` alle immagini della galleria e della collezione — verifica che il tuo lo faccia.
- **NON applicare il lazy-load all'immagine LCP.** L'immagine principale del prodotto (o il banner hero) dovrebbe caricarsi immediatamente, idealmente con un hint `<link rel="preload">` o `fetchpriority="high"`. Il lazy loading della tua immagine più importante è una penalità di velocità comune e autoinflitta.

Il principio: carica subito l'unica immagine above the fold che definisce la pagina, lazy-load tutto il resto. Se stai usando un tema recente, di solito devi solo verificare questi valori predefiniti piuttosto che modificare manualmente il Liquid.

## Da dove vengono le immagini stesse

Tutto quanto sopra presuppone che tu abbia già immagini pulite, coerenti e ben scattate da ottimizzare. Questo è il vero collo di bottiglia per la maggior parte dei negozi — la denominazione e l'alt text sono semplici una volta che le foto sono buone.

[HedaAI](https://hedaai.com/) trasforma le tue foto prodotto esistenti in un set completo di 12 immagini e-commerce — 8 foto principali e di galleria più 4 banner in stile A+ — insieme al copy per il listing, senza bisogno di uno studio fotografico. Basta una foto; più angolazioni danno risultati migliori. È più efficace proprio sulle immagini che contano di più per la SEO e la conversione su Shopify: foto principali su sfondo bianco puro (la tua immagine LCP), scene lifestyle e infografiche.

Costa **$1.00 per prodotto**, e i nuovi account ricevono **fino a 2 USD di crediti gratuiti** — circa due prodotti gratis — così puoi testarlo su un annuncio reale. Una prova gratuita ti dà un'anteprima con filigrana; il primo pagamento rimuove le filigrane e sblocca i download in 2K HD. Genera il set, rinomina ogni file con il tuo schema di keyword prima del caricamento, scrivi l'alt text con la formula sopra, e le tue immagini sono ottimizzate dal pixel ai metadati. Guarda i set prima e dopo sulla nostra [pagina esempi](https://hedaai.com/examples), scopri cosa è incluso nella pagina soluzioni Shopify, o consulta i [prezzi](https://hedaai.com/).

## Il punto chiave

La SEO delle immagini Shopify non è un'unica impostazione — è una breve checklist da eseguire su ogni prodotto: alt text descrittivi con la formula, nomi file ricchi di keyword impostati prima del caricamento, file compressi sotto i ~200KB, e lazy loading ovunque tranne che per l'immagine LCP. Nessuno di questi passaggi richiede molto tempo una volta che diventa un'abitudine, e insieme portano traffico da Google Immagini, proteggono i tuoi Core Web Vitals e creano pagine veloci che vendono. Inizia con i tuoi prodotti più venduti e scendi in ordine.

## Frequently asked questions

### Quale dovrebbe essere l'alt text per un'immagine prodotto Shopify?

Descrivi il prodotto come lo cercherebbe un acquirente: brand, tipo di prodotto, attributo chiave e contesto. Esempio: 'borraccia termica in acciaio inox nero opaco, 750ml'. Mantienilo sotto i ~125 caratteri e ometti 'immagine di'.

### I nomi dei file immagine influenzano la SEO di Shopify?

Sì. Nomi file descrittivi con trattini come 'borsa-tracolla-pelle-tan.jpg' forniscono contesto a Google e aiutano in Google Immagini. Shopify mantiene il nome file originale, quindi rinomina i file prima di caricarli — non puoi cambiarli facilmente dopo.

### Quale formato e dimensione delle immagini devo usare su Shopify?

Carica WebP o JPEG di alta qualità, mantieni ogni immagine prodotto sotto i ~200KB dove possibile e dimensionala a circa 2048px sul lato più lungo. Shopify serve anche WebP responsive automaticamente, ma partire da un file compresso mantiene le pagine veloci.

### Come faccio a far caricare le immagini Shopify più velocemente?

Comprimi prima del caricamento, applica il lazy loading alle immagini sotto la piega, precarica l'immagine principale del prodotto (l'elemento LCP) ed evita di caricare file sovradimensionati. Questi passaggi migliorano direttamente i Core Web Vitals.
