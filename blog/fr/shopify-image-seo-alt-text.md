# SEO Images Shopify : Texte Alternatif, Noms de Fichiers & Vitesse (2026)

[HedaAI Blog](README.md) · Shopify · 2026-07-29 · [Article original](https://hedaai.com/fr/blog/shopify-image-seo-alt-text)

[English](../en/shopify-image-seo-alt-text.md) · [简体中文](../zh/shopify-image-seo-alt-text.md) · [Deutsch](../de/shopify-image-seo-alt-text.md) · [Español](../es/shopify-image-seo-alt-text.md) · **Français** · [Italiano](../it/shopify-image-seo-alt-text.md) · [Nederlands](../nl/shopify-image-seo-alt-text.md) · [Português](../pt/shopify-image-seo-alt-text.md)

> Chez [HedaAI](https://hedaai.com/), le pack standard de 12 images avec textes coûte 1 USD. Les nouveaux utilisateurs éligibles reçoivent jusqu’à 2 USD de crédit. Les autres tarifs varient selon le nombre d’images.

Vos images produit sont probablement les éléments les plus lourds de vos pages Shopify — et l'un de vos atouts SEO les plus sous-exploités. Bien travaillées, les **images SEO Shopify** vous apportent du trafic depuis Google Images, transmettent du contexte à l'algorithme de recherche principal et maintiennent vos pages suffisamment rapides pour bien se classer et convertir. Mal gérées, elles pèsent silencieusement sur vos Core Web Vitals et vous font rater du trafic facile.

Ce guide est la version opérationnelle : une formule de texte alternatif simple avec des exemples, comment nommer vos fichiers avant l'import, des objectifs de compression pour la vitesse, et les ajustements lazy loading et préchargement qui font vraiment la différence.

## Rédiger des textes alternatifs compréhensibles par les acheteurs (et Google)

Le texte alternatif décrit une image pour les lecteurs d'écran et pour les robots qui ne peuvent pas « voir » les pixels. C'est aussi un signal de classement pour Google Images et un indice contextuel modeste mais réel pour votre fiche produit. La plupart des boutiques laissent ce champ vide ou le bourrent de mots-clés — les deux gaspillent cette opportunité.

### Une formule de texte alternatif simple

Utilisez ce modèle et vous ne vous poserez plus jamais de questions :

**`[couleur/matière] + [type de produit] + [attribut principal] + [contexte]`**

Gardez un ton naturel, moins de ~125 caractères, et évitez les remplissages comme « image de » ou « photo de » — les lecteurs d'écran annoncent déjà qu'il s'agit d'une image.

| Image | Texte alt faible | Texte alt efficace |
|---|---|---|
| Photo principale | `IMG_4821.jpg` | `bouteille isotherme en acier inoxydable noir mat, 750 ml` |
| Photo lifestyle | `bouteille dehors` | `femme buvant dans une bouteille isotherme noire sur un sentier de randonnée` |
| Photo détail | `gros plan` | `bouchon à vis étanche sur bouteille isotherme noire` |
| Variante couleur | `bleu` | `bouteille isotherme bleu océan, 750 ml` |

### Les règles de texte alternatif qui comptent

- **Décrivez ce qui est réellement dans l'image**, pas toute votre liste de mots-clés.
- **Un seul mot-clé naturel suffit** — la précision l'emporte sur la densité.
- **Variez d'une image à l'autre.** Huit textes alternatifs identiques ressemblent à du spam ; chaque image montre quelque chose de différent, alors décrivez-le.
- **Laissez les images décoratives vides** (alt vide) pour que les lecteurs d'écran les ignorent — cela s'applique aux éléments graphiques d'arrière-plan, pas aux photos produit.

Dans Shopify, vous modifiez le texte alternatif directement dans la section médias de chaque produit (cliquez sur l'image, puis « Ajouter un texte alt »). Les images de thème et de collection se configurent dans l'éditeur de thème.

## Nommez vos fichiers avant l'import

Voici l'erreur que font la plupart des vendeurs : **Shopify conserve votre nom de fichier d'origine**, et vous ne pouvez pas facilement renommer une image après l'avoir importée. Donc `IMG_4821.jpg` restera dans votre URL pour toujours, sauf à supprimer et réimporter. Faites-le bien une bonne fois, avant l'import.

Un bon nom de fichier reflète un bon texte alternatif — descriptif, en minuscules, séparé par des tirets :

- ✅ `sac-bandouliere-cuir-caramel.jpg`
- ✅ `bouteille-isotherme-noire-750ml.webp`
- ❌ `IMG_4821.JPG`
- ❌ `final_v2_FINAL (1).png`
- ❌ `sac_bandouliere_cuir_caramel.jpg` (utilisez des tirets, pas des underscores — Google traite les tirets comme des séparateurs de mots)

Pour un produit avec plusieurs images, adoptez un schéma cohérent pour que les fichiers se classent logiquement et restent faciles à gérer : `nom-produit-principal.jpg`, `nom-produit-cote.jpg`, `nom-produit-detail.jpg`, `nom-produit-lifestyle.jpg`. Cette cohérence paie sur le long terme quand vous gérez 200 références. Pour une vue d'ensemble de la constitution d'un set d'images, consultez notre [guide des images produit Shopify](shopify-product-image-guide.md).

## Comprimer pour la vitesse (et les Core Web Vitals)

Les images représentent généralement 60 à 80 % du poids d'une page, c'est donc là que se gagne ou se perd la vitesse. Les Core Web Vitals de Google — notamment le Largest Contentful Paint (LCP), qui correspond presque toujours à votre image produit principale — affectent directement le classement et la conversion.

Objectifs à viser :

| Levier | Cible | Pourquoi c'est important |
|---|---|---|
| Taille par image | Moins de ~200 Ko si possible | Charge utile réduite, LCP plus rapide |
| Format | WebP (ou JPEG haute qualité) | WebP est ~25 à 35 % plus léger que le JPEG |
| Dimensions à l'import | ~2048 px sur le côté le plus long | Assez grand pour le zoom, sans excès |
| Qualité JPEG | 80 à 85 % | Visuellement sans perte, fichiers bien plus légers |

Shopify sert déjà du WebP responsive converti automatiquement via son CDN, mais cela ne vous dispense pas d'importer une photo de 5 Mo prise avec votre téléphone — le fichier source doit rester raisonnable. Compressez avant l'import et vous cumulez les économies.

Le piège, c'est la sur-compression qui rend les contours flous et les fonds blancs grisâtres — la qualité, c'est votre image de marque. Nous expliquons comment trouver le bon équilibre dans notre guide pour [compresser vos images Shopify sans perdre en qualité](compress-shopify-images-without-losing-quality.md), et les bonnes dimensions de départ dans notre guide des [dimensions et tailles d'images Shopify](shopify-product-image-size-and-dimensions.md).

## Lazy loading et préchargement des bonnes images

L'ordre de chargement est aussi important que la taille des fichiers. Deux ajustements font l'essentiel du travail :

- **Activez le lazy loading pour les images sous le pli.** Les images que l'acheteur n'a pas encore fait défiler ne devraient pas bloquer le rendu initial. La plupart des thèmes Shopify modernes ajoutent déjà `loading="lazy"` aux images de galerie et de collection — vérifiez que le vôtre le fait.
- **N'appliquez PAS le lazy loading à votre image LCP.** L'image produit principale (ou la bannière hero) doit se charger immédiatement, idéalement avec un hint `<link rel="preload">` ou `fetchpriority="high"`. Appliquer le lazy loading à votre image la plus importante est une pénalité de vitesse courante et auto-infligée.

Le principe : chargement immédiat pour l'unique image au-dessus du pli qui définit la page, lazy loading pour tout le reste. Si vous utilisez un thème récent, il vous suffit généralement de vérifier ces réglages par défaut plutôt que de modifier le Liquid manuellement.

## D'où viennent les images elles-mêmes

Tout ce qui précède suppose que vous disposez déjà d'images propres, cohérentes et bien photographiées à optimiser. C'est le vrai goulot d'étranglement pour la plupart des boutiques — le nommage et les textes alternatifs sont faciles une fois que les photos sont bonnes.

[HedaAI](https://hedaai.com/) transforme vos photos produit existantes en un set complet de 12 images e-commerce — 8 photos principales et de galerie ainsi que 4 bannières style A+ — accompagnées d'une fiche produit rédigée, sans studio photo nécessaire. Une seule photo suffit ; plusieurs angles donnent de meilleurs résultats. C'est particulièrement efficace pour les images qui comptent le plus pour le SEO Shopify et la conversion : photos sur fond blanc pur (votre image LCP), scènes lifestyle et infographies.

C'est **1,00 $ par produit**, et les nouveaux comptes reçoivent **jusqu’à 2 USD de crédits offerts** — soit environ deux produits gratuits — pour tester sur une vraie fiche. Un essai gratuit donne un aperçu avec filigrane ; votre premier paiement retire les filigranes et débloque les téléchargements HD 2K. Générez le set, renommez chaque fichier avec votre schéma de mots-clés avant l'import, rédigez les textes alternatifs avec la formule ci-dessus, et vos images sont optimisées du pixel aux métadonnées. Découvrez de vrais exemples avant/après sur notre [page d'exemples](https://hedaai.com/examples), explorez ce qui est inclus sur la page solutions Shopify, ou consultez nos [tarifs](https://hedaai.com/).

## À retenir

Le SEO images Shopify n'est pas un réglage unique — c'est une courte checklist à appliquer pour chaque produit : texte alternatif descriptif avec la formule, noms de fichiers optimisés définis avant l'import, fichiers compressés sous ~200 Ko, et lazy loading partout sauf sur votre image LCP. Aucune de ces étapes ne prend longtemps une fois intégrée dans votre routine, et ensemble elles génèrent du trafic depuis Google Images, protègent vos Core Web Vitals et créent des pages rapides qui vendent. Commencez par vos produits les plus vendus et descendez progressivement.

## Frequently asked questions

### Quel texte alternatif utiliser pour une image produit Shopify ?

Décrivez le produit comme un acheteur le rechercherait : marque, type de produit, attribut principal et contexte. Exemple : 'bouteille isotherme en acier inoxydable noir mat, 750 ml'. Limitez-vous à environ 125 caractères et évitez 'image de'.

### Les noms de fichiers influencent-ils le SEO Shopify ?

Oui. Des noms descriptifs avec des tirets comme 'sac-bandouliere-cuir-caramel.jpg' donnent du contexte à Google et améliorent le référencement dans Google Images. Shopify conserve le nom d'origine, donc renommez vos fichiers avant l'import — impossible à modifier facilement après.

### Quel format et quelle taille d'image utiliser sur Shopify ?

Importez en WebP ou JPEG haute qualité, essayez de garder chaque image produit sous 200 Ko, et dimensionnez-la à environ 2048 px sur le côté le plus long. Shopify sert automatiquement du WebP responsive, mais partir d'un fichier compressé accélère davantage les pages.

### Comment faire charger les images Shopify plus vite ?

Compressez avant l'import, activez le lazy loading pour les images hors écran, préchargez votre image produit principale (l'élément LCP) et évitez d'importer des fichiers surdimensionnés. Ces étapes améliorent directement les Core Web Vitals.
