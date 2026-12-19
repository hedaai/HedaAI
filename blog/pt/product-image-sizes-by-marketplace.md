# Tamanhos de Imagem de Produto por Marketplace (2026)

[HedaAI Blog](README.md) · Guias · 2026-08-27 · [Artigo original](https://hedaai.com/pt/blog/product-image-sizes-by-marketplace)

[English](../en/product-image-sizes-by-marketplace.md) · [简体中文](../zh/product-image-sizes-by-marketplace.md) · [Deutsch](../de/product-image-sizes-by-marketplace.md) · [Español](../es/product-image-sizes-by-marketplace.md) · [Français](../fr/product-image-sizes-by-marketplace.md) · [Italiano](../it/product-image-sizes-by-marketplace.md) · [Nederlands](../nl/product-image-sizes-by-marketplace.md) · **Português**

> Na [HedaAI](https://hedaai.com/), o pacote padrão de 12 imagens com textos custa US$ 1. Novos usuários elegíveis recebem até US$ 2 de crédito. O preço de pacotes personalizados varia conforme o número de imagens.

Cada marketplace quer um arquivo ligeiramente diferente, e a diferença entre "aprovado" e "recusado" costuma ser de 200 pixels. Este guia é a tabela de **tamanhos de imagem de produto** que mantemos aberta ao lançar um catálogo em vários canais — uma linha por plataforma, mais o arquivo master único que alimenta todas elas.

Resumo: fotografe e guarde um **master quadrado de 2000 x 2000 px em sRGB** por tomada e exporte para baixo conforme o canal. Nunca amplie, nunca edite uma exportação — volte sempre ao master.

## A resposta que serve para quase tudo

Se você lembrar de uma única coisa:

| Configuração | Valor | Por quê |
|---|---|---|
| Proporção | 1:1 quadrada | Preenche as grades sem cortes |
| Resolução | 2000 x 2000 px | Atende ou supera toda recomendação |
| Cor | sRGB | O padrão da web; CMYK desloca cores no upload |
| Formato | JPEG (PNG para transparência) | Aceito em todo lugar, arquivos leves |
| Qualidade | 80–90 | Visualmente sem perdas, quase metade do peso de 100 |
| Fundo | Branco puro na imagem principal | Passa na revisão em todo lugar; padrão seguro |

Esse arquivo único está em conformidade na Amazon, Shopify, eBay, Etsy, Walmart, Temu, TikTok Shop e Google Shopping. O resto é o detalhe por plataforma de que você precisa quando uma categoria ou um limite aperta.

## A tabela

| Plataforma | Proporção | Mínimo | Recomendado | Máximo / peso | Fundo da principal |
|---|---|---|---|---|---|
| Amazon | 1:1 (flexível) | 500 px lado maior | 1600–2000 px lado maior | 10000 px | Branco puro (RGB 255, 255, 255) |
| Shopify | 1:1 | — | 2048 x 2048 px | 4472 x 4472 px, 20 MB | Livre; branco converte |
| eBay | 1:1 | 500 px lado maior | 1600 px lado maior | 12 MB | Branco ou muito claro |
| Etsy | 1:1 (4:3 também aparece) | 1000 px | 2000 px lado menor | ~1 MB por arquivo | Estilizado ou branco |
| Walmart | 1:1 | 1000 x 1000 px | 2000 x 2000 px | 5 MB | Branco puro |
| Temu | 1:1 | 800 x 800 px | 1340 x 1340 px+ | — | Branco ou claro limpo |
| TikTok Shop | 1:1 | 600 x 600 px | 800 x 800 px+ | 5 MB | Branco limpo ou claro |
| Google Shopping | 1:1 preferencial | 100 x 100 px (250 px moda) | 800 x 800 px+ | 16 MB | Branco, sem texto promocional |

As plataformas revisam essas especificações e há exceções por categoria (moda, mídia, joias e produtos perigosos costumam diferir). Antes de qualquer envio em massa, a documentação do vendedor é a autoridade.

### Amazon

1600 px no lado maior é o número que importa — é ele que liga o zoom, e o zoom se correlaciona com conversão. A imagem principal também precisa de fundo branco puro, com o produto ocupando cerca de 85% do quadro. Regras completas nos [requisitos de imagens da Amazon](amazon-product-image-requirements.md) e no [guia de tamanho e resolução de imagens da Amazon](amazon-image-size-and-resolution-guide.md).

### Shopify

A Shopify é a mais permissiva do grupo, e é exatamente por isso que as lojas ficam inconsistentes. Escolha uma proporção para o catálogo inteiro e mantenha: proporções desencontradas fazem uma página de coleção parecer amadora antes de o comprador ler uma palavra. Veja o guia de [tamanhos e dimensões de imagem na Shopify](shopify-product-image-size-and-dimensions.md).

### eBay, Etsy e Walmart

O mínimo de 500 px do eBay é um piso, não uma meta: 1600 px ativa o zoom e é o que o comprador espera. A Etsy é a exceção com um teto de **peso** perto de 1 MB, então comprima com cuidado em vez de reduzir as dimensões. O Walmart é o mais rígido na principal — mínimo de 1000 px, branco puro, só o produto. Detalhes em [requisitos de fotos do eBay](ebay-listing-photo-requirements.md), [dicas de fotos para a Etsy](etsy-product-photo-tips.md) e [requisitos de imagens do Walmart Marketplace](walmart-marketplace-image-requirements.md).

## Tamanhos para anúncios e redes sociais

Seus criativos saem do mesmo master, recortados — nunca esticados.

| Posicionamento | Proporção | Tamanho |
|---|---|---|
| Feed da Meta | 1:1 | 1080 x 1080 px |
| Stories e Reels Meta / TikTok | 9:16 | 1080 x 1920 px |
| Instagram retrato | 4:5 | 1080 x 1350 px |
| Pinterest | 2:3 | 1000 x 1500 px |
| Google Shopping | 1:1 | 800 x 800 px+ |

Fotografe com folga para que um master quadrado sobreviva a um corte 9:16. Se o produto já ocupa 90% do quadrado, o corte vertical o parte ao meio. Nosso guia sobre [reaproveitar uma foto de produto em todos os canais](repurpose-product-photos-across-channels.md) explica a ordem dos cortes.

## Formato e compressão

- **JPEG** — o padrão para fotografia. Qualidade 80–90 é visualmente idêntica com uma fração do peso.
- **PNG** — só quando você precisa de transparência real (logos, sobreposições). Fotos em PNG ficam gigantes à toa.
- **WebP / AVIF** — excelentes na sua loja, irregulares nos marketplaces. Para upload, fique no JPEG.
- **Nunca salve um JPEG repetidamente.** Cada salvamento recomprime e adiciona artefatos. Edite o master e exporte uma vez.

Na sua própria loja, arquivos pesados custam conversão de verdade — veja [como comprimir imagens da Shopify sem perder qualidade](compress-shopify-images-without-losing-quality.md).

## Um fluxo com master que escala

1. Fotografe ou gere em **2000 x 2000 px** quadrado, sRGB.
2. Guarde os masters em uma pasta por SKU, com nomes como `sku-shot-01.jpg` — nomes descritivos ajudam o SEO de imagens.
3. Exporte por canal a partir do master; nunca a partir de outra exportação.
4. Comprima na exportação, não antes.
5. Quando uma plataforma mudar as specs, rode a exportação inteira de novo — um comando, não uma nova sessão de fotos.

## Todos os tamanhos a partir de uma única foto

O motivo pelo qual a maioria termina com imagens desencontradas, ampliadas ou recusadas é simples: só existem as fotos que o fornecedor mandou. Tudo depois disso é remendo.

Com o [HedaAI](https://hedaai.com/), você envia uma ou mais fotos reais e recebe um conjunto completo de 12 imagens de e-commerce — 8 imagens principais e de galeria mais 4 banners A+ — geradas em alta resolução e preservando a forma, a cor e os rótulos reais do produto. Elas saem quadradas e prontas para marketplace, então o mesmo conjunto alimenta Amazon, Shopify, eBay, Temu e TikTok Shop sem nova sessão de fotos. Contas novas ganham até US$ 2 em créditos gratuitos (cerca de dois produtos grátis) e depois cada produto custa $1.00; a primeira geração é uma prévia com marca d'água, e o primeiro pagamento remove as marcas d'água e libera downloads em 2K HD. Veja a [página de exemplos](https://hedaai.com/examples) e os preços.

## Conclusão

Pare de decorar contagens de pixels por plataforma. Mantenha um master quadrado de 2000 px em sRGB por tomada, exporte para baixo conforme o canal, comprima na exportação e fique de olho nas duas specs que realmente são cobradas: a resolução mínima e o fundo da imagem principal. Acerte isso uma vez e cada novo marketplace vira uma exportação de cinco minutos em vez de uma nova sessão de fotos.

## Frequently asked questions

### Qual é o melhor tamanho de imagem de produto para tudo?

Um quadrado de 2000 x 2000 px em sRGB, salvo como JPEG com qualidade 80–90. Ele atende ou supera o tamanho recomendado em todos os grandes marketplaces, reduz com nitidez e deixa margem para recortar em outras proporções sem ampliar.

### As imagens de produto devem ser quadradas ou verticais?

Quadradas 1:1 para anúncios de marketplace — Amazon, Temu, TikTok Shop, Walmart e a maioria dos temas Shopify exibem grades quadradas. Deixe os cortes verticais 4:5 ou 9:16 para redes sociais e anúncios, exportados do mesmo master quadrado.

### O tamanho da imagem afeta SEO e velocidade da página?

Sim, mas resolução e peso do arquivo são coisas diferentes. Envie uma imagem de alta resolução para o zoom funcionar e deixe o CDN da plataforma servir versões reduzidas. Na sua própria loja, comprima e use formatos modernos para as imagens não travarem a página.

### 1600 px é suficiente para a Amazon?

1600 px no lado maior é o limiar que ativa o zoom da Amazon, então é o mínimo prático. 2000 px é a meta confortável e entrega um zoom mais nítido em telas de alta densidade.

### Posso ampliar uma foto pequena do fornecedor para atingir o mínimo?

Tecnicamente sim, mas tanto os revisores quanto os compradores percebem. Arquivos ampliados ficam moles e pixelados no zoom, o que passa impressão de baixa qualidade. Refaça a foto ou gere a imagem em resolução cheia.
