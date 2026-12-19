# Tamanho e Dimensões das Imagens de Produto no Shopify (2026)

[HedaAI Blog](README.md) · Shopify · 2026-04-16 · [Artigo original](https://hedaai.com/pt/blog/shopify-product-image-size-and-dimensions)

[English](../en/shopify-product-image-size-and-dimensions.md) · [简体中文](../zh/shopify-product-image-size-and-dimensions.md) · [Deutsch](../de/shopify-product-image-size-and-dimensions.md) · [Español](../es/shopify-product-image-size-and-dimensions.md) · [Français](../fr/shopify-product-image-size-and-dimensions.md) · [Italiano](../it/shopify-product-image-size-and-dimensions.md) · [Nederlands](../nl/shopify-product-image-size-and-dimensions.md) · **Português**

> Na [HedaAI](https://hedaai.com/), o pacote padrão de 12 imagens com textos custa US$ 1. Novos usuários elegíveis recebem até US$ 2 de crédito. O preço de pacotes personalizados varia conforme o número de imagens.

Se você quer fotos de produto nítidas e consistentes em toda a sua loja, o **tamanho de imagem de produto no Shopify** que você envia importa mais do que praticamente qualquer configuração de tema. Envie imagens muito pequenas e elas ficam borradas nas telas modernas; envie formatos misturados e as páginas de coleção viram uma grade irregular de fotos recortadas. Acerte as dimensões, a proporção e o formato uma vez, e cada página de produto, coleção e miniatura se encaixa automaticamente.

Este guia cobre os tamanhos exatos de pixel suportados pelo Shopify, a proporção para padronizar, as regras de tamanho de arquivo e formato, e como os temas recortam suas fotos — para você fazer o upload uma vez e nunca mais brigar com a grade.

## A resposta direta: envie imagens quadradas de 2048 x 2048 px

Se você for lembrar de uma coisa só: **envie imagens quadradas de 2048 x 2048 px**. Essa regra resolve a maioria dos problemas de imagem no Shopify antes mesmo de começarem.

Veja por que 2048 px funciona:

- É nítido em laptops e celulares com tela de alta resolução ("retina"), onde uma imagem de 1024 px ficaria embaçada.
- É grande o suficiente para que o zoom e o lightbox nativos do Shopify tenham detalhes reais para mostrar.
- É pequeno o suficiente para que, após a compressão automática do Shopify, suas páginas continuem rápidas.

O Shopify aceita arquivos muito maiores, mas maior não é sempre melhor — só deixa sua loja mais lenta. O ponto ideal entre nitidez e velocidade de página para a grande maioria das lojas é 2048 px.

Se seus produtos realmente precisam de detalhes extremos — joias, relógios, trama de tecido — você pode ir até 2500-3000 px para que o zoom revele mais. Mas para todo o resto, passar de 2048 px adiciona peso à página sem ganho visual perceptível. Evite enviar seus arquivos brutos de câmera com 6000 px diretamente para o Shopify; redimensione primeiro.

## Especificações de imagem do Shopify em resumo

Os limites técnicos do Shopify são generosos, mas os alvos *recomendados* são os que você deve seguir de verdade. Veja os dois:

| Especificação | Limite do Shopify | O que enviar |
|---|---|---|
| Dimensões máximas | 4472 x 4472 px (20 megapixels) | 2048 x 2048 px |
| Tamanho máximo do arquivo | 20 MB | Abaixo de 1-2 MB após a exportação |
| Proporção recomendada | Qualquer uma (o tema decide) | 1:1 quadrado (escolha uma e mantenha) |
| Formatos aceitos | JPEG, PNG, GIF, WebP, HEIC | JPEG de alta qualidade (ou PNG para transparência) |
| Formato de entrega | WebP / AVIF automático para navegadores compatíveis | Deixe o Shopify converter |
| Modo de cor | RGB | sRGB |

Alguns pontos que costumam confundir:

- O teto de 4472 px é um *limite*, não um alvo. Enviar arquivos de 4472 px só desperdiça banda — seu tema raramente exibe imagens com mais de ~1200-1500 pixels CSS.
- PNG é para logos e produtos que precisam de fundo transparente. Para fotos comuns em fundo branco, JPEG é menor e visualmente idêntico.
- HEIC (o formato padrão do iPhone) é aceito sem problemas, mas exportar para JPEG antes evita surpresas.

## Proporção: escolha uma e nunca quebre

A reclamação mais comum sobre imagens no Shopify — "minhas fotos parecem cortadas" — quase sempre é um problema de proporção, não de tamanho.

### Por que a consistência importa mais do que a proporção em si

Os temas do Shopify exibem as imagens de produto dentro de um quadro fixo. Nas páginas de coleção e de produto, o tema recorta todas as imagens para a **mesma** proporção, para que a grade fique alinhada. Se o seu catálogo mistura fotos quadradas, em retrato e em paisagem, o tema não tem escolha a não ser cortá-las — e geralmente corta pelo centro, eliminando cabeças, bordas ou etiquetas.

A solução não é uma configuração mágica. É disciplina: fotografe ou gere todas as imagens em uma proporção só, para que o tema nunca precise recortar.

### Qual proporção escolher

| Proporção | Formato | Ideal para |
|---|---|---|
| 1:1 | Quadrado | O padrão mais seguro — a maioria dos temas é desenvolvida para ele; grades limpas |
| 4:5 | Retrato alto | Roupas e produtos altos; ocupa mais espaço em telas de celular |
| 4:3 | Paisagem larga | Móveis, eletrônicos, produtos largos |

Na dúvida, use **1:1 quadrado**. A maioria dos temas do Shopify — incluindo o Dawn e os temas gratuitos do Online Store 2.0 — é desenvolvida em torno de imagens quadradas, então o formato quadrado oferece o resultado mais previsível sem surpresas de recorte.

### Como verificar o que o seu tema realmente faz

Antes de refazer um catálogo inteiro, veja como o seu tema atual recorta. Abra uma página de produto no computador e no celular, depois abra uma página de coleção. Se a mesma imagem parece boa na página do produto, mas cortada na grade da coleção, o tema está aplicando proporções diferentes em cada lugar. Muitos temas do Online Store 2.0 expõem uma configuração de proporção de imagem nas seções de produto e coleção no editor de tema — ajuste-a para corresponder à proporção que você envia (quadrada) e o recorte para. Padronizar seus uploads e as configurações do tema na mesma proporção é a solução definitiva.

## Tamanho de arquivo, formato e WebP

Arquivos de imagem grandes são o vilão silencioso da velocidade de lojas no Shopify, e lojas lentas convertem menos e rankeiam pior. A boa notícia: o Shopify faz a maior parte do trabalho pesado por você.

### O Shopify converte para WebP automaticamente

Você **não** precisa converter suas imagens para WebP manualmente. A CDN do Shopify serve automaticamente seus arquivos JPEG ou PNG enviados como WebP (e AVIF em navegadores mais novos) para visitantes cujos navegadores suportam esses formatos, com fallback para o formato original nos demais. Envie um JPEG limpo e de alta qualidade e deixe o Shopify cuidar da compressão e da negociação de formato.

### O que você controla

- **Exporte com critério.** Um JPEG de 2048 px com qualidade 80-85 geralmente fica abaixo de 1 MB e é visualmente indistinguível de qualidade 100.
- **Evite PNG para fotos.** Fotos em PNG podem ser 5 a 10 vezes maiores do que o mesmo JPEG sem nenhum benefício visual.
- **Recorte antes de enviar.** Não dependa do tema para recortar — ele recorta a *exibição*, não o arquivo que você armazena, então uploads superdimensionados ainda consomem banda.

Para uma visão mais ampla sobre como fotografar imagens limpas e bem iluminadas, veja nossas [dicas de fotografia de produto para Shopify](shopify-product-photography-tips.md) e, para detalhes de configuração e tema, o [guia completo de imagens de produto para Shopify](shopify-product-image-guide.md).

## Como acertar o tamanho certo sem um estúdio

Conhecer as especificações é fácil; produzir 8 a 12 imagens consistentes, perfeitamente quadradas e bem iluminadas por produto é a parte difícil — especialmente quando você está adicionando produtos toda semana. A resposta tradicional é um estúdio fotográfico ou horas em softwares de edição. Nenhuma dessas opções escala.

O caminho mais rápido é a IA. Com o [HedaAI](https://hedaai.com/), você envia uma foto real do seu produto (mais ângulos geram resultados melhores) e recebe um conjunto completo de **12 imagens profissionais para e-commerce** — 8 fotos principais e de galeria mais 4 banners no estilo A+ — junto com a descrição do produto. É especialmente eficiente no que as lojas Shopify precisam: imagens principais com fundo branco puro, cenas de lifestyle e infográficos com destaque de características, tudo gerado sem câmera nem estúdio.

Um fluxo de trabalho prático:

- Tire uma ou mais fotos honestas do seu produto com boa luz natural.
- Gere seu conjunto de imagens e escolha a melhor foto principal.
- Exporte em 2048 x 2048 px e envie — todas as imagens já compartilham a mesma proporção quadrada, mantendo a grade limpa.

Novas contas recebem **até US$ 2 em créditos gratuitos** — suficiente para testar cerca de dois produtos e ver as pré-visualizações com marca d'água antes de pagar. Depois disso, são **$1,00 por produto**, e o primeiro pagamento remove as marcas d'água e desbloqueia downloads em HD 2K. Veja conjuntos reais de antes e depois na [página de exemplos](https://hedaai.com/examples) ou o detalhamento completo em [preços](https://hedaai.com/).

## Conclusão

As regras de imagem do Shopify se resumem a três decisões que você toma uma vez: envie imagens **quadradas de 2048 x 2048 px**, padronize em **uma proporção** (1:1 é o padrão mais seguro) e use **JPEGs de alta qualidade** deixando o Shopify converter para WebP. Faça isso de forma consistente em todo o catálogo e as grades cortadas, borradas e desiguais desaparecem — deixando uma loja que parece rápida, profissional e confiável em qualquer tela.

## Frequently asked questions

### Qual é o melhor tamanho de imagem de produto para o Shopify?

Envie imagens quadradas de 2048 x 2048 px. O Shopify aceita arquivos de até 4472 x 4472 px e 20 MB, mas imagens de 2048 px oferecem nitidez no zoom em telas retina sem deixar a página pesada.

### Qual proporção devo usar nas imagens de produto do Shopify?

Escolha uma proporção e aplique em todos os produtos. A proporção quadrada (1:1) é a mais segura, pois a maioria dos temas é desenvolvida para ela, mas 4:5 no retrato e 4:3 na paisagem também funcionam, desde que você mantenha consistência em todo o catálogo.

### O Shopify suporta imagens WebP?

Sim. O Shopify converte automaticamente seus arquivos JPEG ou PNG enviados para WebP nos navegadores compatíveis, então você não precisa converter manualmente. Envie JPEGs de alta qualidade e deixe o Shopify cuidar da compressão e da entrega do formato.

### Por que as imagens de produto no Shopify aparecem cortadas ou esticadas?

Os temas recortam as imagens para uma proporção fixa. Se suas fotos têm proporções diferentes, o tema as corta para encaixar e detalhes importantes podem ser eliminados. Envie todas as imagens na mesma proporção — geralmente 1:1 — para evitar o recorte.
