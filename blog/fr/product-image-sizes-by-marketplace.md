# Tailles d'Images Produit par Marketplace (2026)

[HedaAI Blog](README.md) · Guides · 2026-08-27 · [Article original](https://hedaai.com/fr/blog/product-image-sizes-by-marketplace)

[English](../en/product-image-sizes-by-marketplace.md) · [简体中文](../zh/product-image-sizes-by-marketplace.md) · [Deutsch](../de/product-image-sizes-by-marketplace.md) · [Español](../es/product-image-sizes-by-marketplace.md) · **Français** · [Italiano](../it/product-image-sizes-by-marketplace.md) · [Nederlands](../nl/product-image-sizes-by-marketplace.md) · [Português](../pt/product-image-sizes-by-marketplace.md)

> Chez [HedaAI](https://hedaai.com/), le pack standard de 12 images avec textes coûte 1 USD. Les nouveaux utilisateurs éligibles reçoivent jusqu’à 2 USD de crédit. Les autres tarifs varient selon le nombre d’images.

Chaque marketplace veut un fichier légèrement différent, et l'écart entre « accepté » et « refusé » tient souvent à 200 pixels. Ce guide est le mémo des **tailles d'images produit** que nous gardons ouvert quand nous lançons un catalogue sur plusieurs canaux — une ligne par plateforme, plus le fichier master unique qui les alimente tous.

En bref : produisez et conservez un **master carré de 2000 x 2000 px en sRGB** par prise, et exportez vers le bas selon le canal. Ne jamais agrandir, ne jamais retoucher un export — revenez toujours au master.

## La réponse qui convient presque partout

Si vous ne retenez qu'une chose :

| Réglage | Valeur | Pourquoi |
|---|---|---|
| Format | Carré 1:1 | Remplit les grilles sans recadrage |
| Résolution | 2000 x 2000 px | Atteint ou dépasse toutes les recommandations |
| Couleur | sRGB | Standard du web ; le CMJN dérive à l'upload |
| Fichier | JPEG (PNG si transparence) | Accepté partout, fichiers légers |
| Qualité | 80–90 | Visuellement sans perte, moitié moins lourd que 100 |
| Fond | Blanc pur pour l'image principale | Passe la validation partout ; valeur sûre |

Ce fichier unique est conforme sur Amazon, Shopify, eBay, Etsy, Walmart, Temu, TikTok Shop et Google Shopping. Tout ce qui suit est le détail plateforme dont vous aurez besoin quand une catégorie ou une limite coince.

## Le mémo

| Plateforme | Format | Minimum | Recommandé | Max / poids | Fond de l'image principale |
|---|---|---|---|---|---|
| Amazon | 1:1 (souple) | 500 px côté long | 1600–2000 px côté long | 10000 px | Blanc pur (RVB 255, 255, 255) |
| Shopify | 1:1 | — | 2048 x 2048 px | 4472 x 4472 px, 20 Mo | Libre ; le blanc convertit |
| eBay | 1:1 | 500 px côté long | 1600 px côté long | 12 Mo | Blanc ou très clair |
| Etsy | 1:1 (4:3 également affiché) | 1000 px | 2000 px côté court | ~1 Mo par fichier | Mis en scène ou blanc |
| Walmart | 1:1 | 1000 x 1000 px | 2000 x 2000 px | 5 Mo | Blanc pur |
| Temu | 1:1 | 800 x 800 px | 1340 x 1340 px+ | — | Blanc ou clair propre |
| TikTok Shop | 1:1 | 600 x 600 px | 800 x 800 px+ | 5 Mo | Blanc propre ou clair |
| Google Shopping | 1:1 conseillé | 100 x 100 px (250 px mode) | 800 x 800 px+ | 16 Mo | Blanc, sans texte promo |

Les plateformes révisent ces spécifications et des exceptions existent par catégorie (mode, médias, bijouterie et produits dangereux diffèrent souvent). Avant tout import en masse, la documentation vendeur fait foi.

### Amazon

Le chiffre qui compte, c'est 1600 px sur le côté le plus long : il déclenche le zoom, et le zoom est corrélé à la conversion. L'image principale exige aussi un fond blanc pur, le produit occupant environ 85 % du cadre. Toutes les règles dans nos [exigences d'images produit Amazon](amazon-product-image-requirements.md) et le [guide des tailles et résolutions d'images Amazon](amazon-image-size-and-resolution-guide.md).

### Shopify

Shopify est la plus permissive du lot, et c'est précisément pour cela que les boutiques deviennent incohérentes. Choisissez un format pour tout le catalogue et tenez-vous-y : des proportions disparates font passer une page collection pour amateur avant même la première ligne de texte. Voyez le guide des [tailles et dimensions d'images Shopify](shopify-product-image-size-and-dimensions.md).

### eBay, Etsy et Walmart

Le minimum de 500 px d'eBay est un plancher, pas une cible : 1600 px active le zoom, et c'est ce qu'attendent les acheteurs. Etsy fait bande à part avec un plafond de **poids** proche de 1 Mo : compressez soigneusement plutôt que de réduire les dimensions. Walmart est le plus strict sur l'image principale : 1000 px minimum, blanc pur, produit seul. Détails dans [exigences photo eBay](ebay-listing-photo-requirements.md), [conseils photo Etsy](etsy-product-photo-tips.md) et [exigences d'images Walmart Marketplace](walmart-marketplace-image-requirements.md).

## Tailles pour la publicité et le social

Vos créations viennent du même master, recadrées — jamais étirées.

| Emplacement | Format | Taille |
|---|---|---|
| Fil Meta | 1:1 | 1080 x 1080 px |
| Stories & Reels Meta / TikTok | 9:16 | 1080 x 1920 px |
| Instagram portrait | 4:5 | 1080 x 1350 px |
| Pinterest | 2:3 | 1000 x 1500 px |
| Google Shopping | 1:1 | 800 x 800 px+ |

Photographiez avec de la marge pour qu'un master carré survive à un recadrage 9:16. Si votre produit occupe déjà 90 % du carré, un recadrage vertical le coupe en deux. Notre guide pour [réutiliser une photo produit sur tous les canaux](repurpose-product-photos-across-channels.md) détaille l'ordre des recadrages.

## Format et compression

- **JPEG** — le choix par défaut pour la photo. Une qualité de 80 à 90 est visuellement sans perte pour une fraction du poids.
- **PNG** — uniquement en cas de vraie transparence (logos, calques). Une photo en PNG est inutilement lourde.
- **WebP / AVIF** — excellents sur votre boutique, inégaux sur les marketplaces. Restez en JPEG pour les uploads.
- **Ne réenregistrez jamais un JPEG en boucle.** Chaque enregistrement recompresse et ajoute des artefacts. Modifiez le master, exportez une fois.

Sur votre propre boutique, des fichiers surdimensionnés coûtent des conversions — voyez [compresser les images Shopify sans perte de qualité](compress-shopify-images-without-losing-quality.md).

## Un workflow master qui passe à l'échelle

1. Photographiez ou générez en **2000 x 2000 px** carré, sRGB.
2. Rangez les masters dans un dossier par référence, nommés `sku-shot-01.jpg` — des noms explicites aident le SEO images.
3. Exportez par canal depuis le master, jamais depuis un export.
4. Compressez à l'export, pas avant.
5. Quand une plateforme change ses specs, relancez tout l'export : une commande, pas une nouvelle séance photo.

## Obtenir toutes les tailles à partir d'une seule photo

Si la plupart des vendeurs finissent avec des images disparates, agrandies ou refusées, la raison est simple : ils n'ont que les photos envoyées par le fournisseur. Tout le reste est un compromis.

Avec [HedaAI](https://hedaai.com/), vous téléversez une ou plusieurs photos réelles et obtenez un set complet de 12 images e-commerce — 8 images principales et de galerie plus 4 bannières A+ — générées en haute résolution, avec la forme, la couleur et les étiquettes réelles de votre produit préservées. Elles sortent carrées et prêtes pour les marketplaces : le même set alimente Amazon, Shopify, eBay, Temu et TikTok Shop sans nouvelle séance. Les nouveaux comptes reçoivent jusqu’à 2 USD de crédits offerts (environ deux produits gratuits), puis chaque produit coûte $1.00 ; la première génération est un aperçu filigrané, et votre premier paiement retire les filigranes et débloque les téléchargements 2K HD. Voyez la [page d'exemples](https://hedaai.com/examples) et les tarifs.

## À retenir

Arrêtez d'apprendre par cœur les pixels de chaque plateforme. Gardez un master carré de 2000 px en sRGB par prise, exportez vers le bas selon le canal, compressez à l'export, et surveillez les deux specs réellement appliquées : la résolution minimale et le fond de l'image principale. Faites-le une fois et chaque nouvelle marketplace devient un export de cinq minutes plutôt qu'une séance photo.

## Frequently asked questions

### Quelle est la meilleure taille d'image produit polyvalente ?

Un carré de 2000 x 2000 px en sRGB, enregistré en JPEG avec une qualité de 80 à 90. Il atteint ou dépasse la taille recommandée sur toutes les grandes marketplaces, se réduit proprement et laisse de la marge pour recadrer sans suréchantillonner.

### Les images produit doivent-elles être carrées ou verticales ?

Carrées 1:1 pour les fiches marketplace : Amazon, Temu, TikTok Shop, Walmart et la plupart des thèmes Shopify affichent des grilles carrées. Gardez les formats verticaux 4:5 ou 9:16 pour le social et la publicité, exportés depuis le même master carré.

### La taille des images influence-t-elle le SEO et la vitesse de page ?

Oui, mais résolution et poids de fichier sont deux choses différentes. Téléversez en haute résolution pour que le zoom fonctionne, et laissez le CDN de la plateforme servir les versions réduites. Sur votre propre boutique, compressez et utilisez des formats modernes pour ne pas ralentir la page.

### 1600 px suffisent-ils pour Amazon ?

1600 px sur le côté le plus long est le seuil qui active le zoom d'Amazon : c'est donc le minimum pratique. 2000 px est la cible confortable et donne un zoom plus net sur les écrans haute densité.

### Puis-je agrandir une petite photo fournisseur pour atteindre le minimum ?

Techniquement oui, mais les modérateurs comme les acheteurs voient le résultat. Un fichier suréchantillonné paraît mou et pixellisé au zoom, ce qui est perçu comme de la mauvaise qualité. Refaites la photo ou régénérez l'image en pleine résolution.
