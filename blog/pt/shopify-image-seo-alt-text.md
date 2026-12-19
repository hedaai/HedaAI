# SEO de Imagens no Shopify: Alt Text, Nomes de Arquivo e Velocidade (2026)

[HedaAI Blog](README.md) · Shopify · 2026-07-29 · [Artigo original](https://hedaai.com/pt/blog/shopify-image-seo-alt-text)

[English](../en/shopify-image-seo-alt-text.md) · [简体中文](../zh/shopify-image-seo-alt-text.md) · [Deutsch](../de/shopify-image-seo-alt-text.md) · [Español](../es/shopify-image-seo-alt-text.md) · [Français](../fr/shopify-image-seo-alt-text.md) · [Italiano](../it/shopify-image-seo-alt-text.md) · [Nederlands](../nl/shopify-image-seo-alt-text.md) · **Português**

> Na [HedaAI](https://hedaai.com/), o pacote padrão de 12 imagens com textos custa US$ 1. Novos usuários elegíveis recebem até US$ 2 de crédito. O preço de pacotes personalizados varia conforme o número de imagens.

As imagens de produto são provavelmente os elementos mais pesados das suas páginas no Shopify — e um dos ativos de SEO mais subestimados que você tem. Feito do jeito certo, o **SEO de imagens no Shopify** gera tráfego pelo Google Imagens, fornece contexto ao algoritmo de busca principal e mantém as páginas rápidas o suficiente para ranquear e converter. Feito errado, prejudica silenciosamente seus Core Web Vitals e desperdiça tráfego fácil.

Este guia é a versão prática: uma fórmula simples de alt text com exemplos, como nomear arquivos antes do upload, metas de compressão para velocidade e os ajustes de lazy loading e preload que realmente fazem diferença.

## Escreva alt text que compradores (e o Google) entendam

O alt text descreve uma imagem para leitores de tela e para crawlers que não conseguem "ver" pixels. Também é um sinal de ranqueamento para o Google Imagens e uma pista de contexto pequena, mas real, para sua página de produto. A maioria das lojas ou deixa em branco ou enche de palavras-chave — os dois caminhos desperdiçam o espaço.

### Uma fórmula simples de alt text

Use esse padrão e você nunca vai complicar demais:

**`[cor/material] + [tipo de produto] + [atributo principal] + [contexto]`**

Mantenha natural, abaixo de ~125 caracteres, e evite enchimentos como "imagem de" ou "foto de" — os leitores de tela já anunciam que é uma imagem.

| Imagem | Alt text fraco | Alt text forte |
|---|---|---|
| Foto principal do produto | `IMG_4821.jpg` | `garrafa de água térmica em aço inox preto fosco, 750ml` |
| Foto lifestyle | `garrafa fora` | `mulher bebendo de garrafa térmica preta em trilha de caminhada` |
| Foto de detalhe | `closeup` | `tampa rosqueada à prova de vazamento em garrafa térmica preta` |
| Amostra de variante | `azul` | `garrafa térmica azul oceano, 750ml` |

### Regras de alt text que importam

- **Descreva o que está realmente no quadro**, não toda a sua lista de palavras-chave.
- **Uma palavra-chave natural é suficiente** — precisão bate densidade.
- **Varie por imagem.** Oito alt texts idênticos parecem spam; cada imagem mostra algo diferente, então descreva isso.
- **Deixe imagens decorativas em branco** (alt vazio) para que leitores de tela as pulem — isso vale para elementos visuais de fundo, não para fotos de produto.

No Shopify, você edita o alt text direto na seção de mídia de cada produto (clique na imagem, depois em 'Adicionar alt text'). Imagens de tema e coleção são definidas no editor de tema.

## Nomeie seus arquivos antes do upload

Aqui está a armadilha que a maioria dos vendedores perde: **o Shopify mantém o nome original do arquivo**, e você não consegue renomear uma imagem depois do upload de forma limpa. Então `IMG_4821.jpg` fica na sua URL para sempre, a não ser que você exclua e faça o upload novamente. Acerte isso uma vez, antes do upload.

Um bom nome de arquivo reflete um bom alt text — descritivo, em minúsculas, separado por hífens:

- ✅ `bolsa-transversal-couro-caramelo.jpg`
- ✅ `garrafa-termica-preta-750ml.webp`
- ❌ `IMG_4821.JPG`
- ❌ `final_v2_FINAL (1).png`
- ❌ `bolsa_transversal_couro_caramelo.jpg` (use hífens, não underscores — o Google trata hífens como separadores de palavras)

Para um produto com várias imagens, mantenha um padrão consistente para que os arquivos se organizem logicamente e sejam fáceis de gerenciar: `nome-produto-principal.jpg`, `nome-produto-lateral.jpg`, `nome-produto-detalhe.jpg`, `nome-produto-lifestyle.jpg`. Essa consistência compensa quando você estiver atualizando 200 SKUs. Para uma visão completa sobre como montar um conjunto de imagens, veja nosso [guia de imagens de produto no Shopify](shopify-product-image-guide.md).

## Compressão para velocidade (e Core Web Vitals)

As imagens geralmente representam 60–80% do peso de uma página, então é aí que a velocidade é ganha ou perdida. Os Core Web Vitals do Google — especialmente o Largest Contentful Paint (LCP), que quase sempre é a imagem principal do produto — afetam diretamente tanto o ranqueamento quanto a conversão.

Metas a buscar:

| Parâmetro | Meta | Por que importa |
|---|---|---|
| Tamanho do arquivo por imagem | Abaixo de ~200KB sempre que possível | Payload menor, LCP mais rápido |
| Formato | WebP (ou JPEG de alta qualidade) | WebP é ~25–35% menor que JPEG |
| Dimensões no upload | ~2048px no lado mais longo | Grande o suficiente para zoom, sem desperdício |
| Qualidade JPEG | 80–85% | Visualmente sem perdas, arquivos muito menores |

O Shopify já serve WebP responsivo e autoconvertido pelo seu CDN, mas isso não evita o problema de você fazer upload de uma foto de celular de 5MB — o arquivo de origem ainda precisa ser razoável. Comprima antes do upload e você acumula as economias.

A armadilha é comprimir demais até as bordas ficarem borradas e os fundos brancos ficarem cinzas — a qualidade é a sua marca. Abordamos como encontrar esse equilíbrio em [compressão de imagens no Shopify sem perder qualidade](compress-shopify-images-without-losing-quality.md), e as dimensões iniciais corretas em nosso guia de [tamanho e dimensões de imagens de produto no Shopify](shopify-product-image-size-and-dimensions.md).

## Lazy load e preload das imagens certas

A ordem de carregamento é tão importante quanto o tamanho do arquivo. Duas mudanças fazem a maior parte do trabalho:

- **Faça lazy-load das imagens abaixo da dobra.** Imagens que o comprador ainda não rolou para ver não devem bloquear a renderização inicial. A maioria dos temas modernos do Shopify já adiciona `loading="lazy"` às imagens de galeria e coleção — confirme se o seu faz isso.
- **NÃO faça lazy-load da sua imagem LCP.** A imagem principal do produto (ou banner hero) deve carregar imediatamente, idealmente com uma dica `<link rel="preload">` ou `fetchpriority="high"`. Fazer lazy-load da sua única imagem mais importante é uma penalidade de velocidade comum e autoinfligida.

O princípio: carregue de forma eager a única imagem acima da dobra que define a página, e faça lazy-load de todo o resto. Se você estiver em um tema recente, geralmente só precisa verificar esses padrões em vez de editar o Liquid manualmente.

## De onde vêm as imagens em si

Tudo o que foi dito acima pressupõe que você já tem imagens limpas, consistentes e bem fotografadas para otimizar. Esse é o verdadeiro gargalo para a maioria das lojas — nomear e escrever alt text é fácil quando as fotos são boas.

O [HedaAI](https://hedaai.com/) transforma suas fotos de produto existentes em um conjunto completo de 12 imagens para e-commerce — 8 fotos principais e de galeria mais 4 banners no estilo A+ — junto com o texto do anúncio, sem necessidade de estúdio fotográfico. Uma foto já é suficiente; múltiplos ângulos geram resultados melhores. O HedaAI se destaca exatamente nas imagens que mais importam para SEO e conversão no Shopify: fotos principais com fundo branco puro (sua imagem LCP), cenas lifestyle e infográficos.

Custa **$1.00 por produto**, e novas contas recebem **até US$ 2 em créditos gratuitos** — cerca de dois produtos de graça — para você testar em um anúncio real. Uma geração gratuita dá uma prévia com marca d'água; seu primeiro pagamento remove as marcas d'água e desbloqueia downloads em 2K HD. Gere o conjunto, renomeie cada arquivo com seu padrão de palavras-chave antes do upload, escreva o alt text com a fórmula acima e suas imagens estão otimizadas do pixel aos metadados. Veja exemplos reais de antes e depois na nossa [página de exemplos](https://hedaai.com/examples), confira o que está incluso na página de soluções para Shopify ou veja os [preços](https://hedaai.com/).

## Conclusão

O SEO de imagens no Shopify não é uma configuração única — é um checklist curto que você executa em cada produto: alt text descritivo usando a fórmula, nomes de arquivo com palavras-chave definidos antes do upload, arquivos comprimidos abaixo de ~200KB e lazy loading em tudo, exceto na imagem LCP. Nada demora muito quando vira hábito, e juntos essas práticas geram tráfego pelo Google Imagens, protegem seus Core Web Vitals e criam páginas que carregam rápido e vendem. Comece com seus produtos mais vendidos e vá descendo.

## Frequently asked questions

### Qual deve ser o alt text de uma imagem de produto no Shopify?

Descreva o produto como um comprador pesquisaria: marca, tipo de produto, atributo principal e contexto. Exemplo: 'garrafa térmica de aço inox preto fosco, 750ml'. Mantenha abaixo de ~125 caracteres e evite 'imagem de'.

### Os nomes dos arquivos de imagem afetam o SEO do Shopify?

Sim. Nomes descritivos com hífens, como 'bolsa-transversal-couro-caramelo.jpg', dão contexto ao Google e ajudam no Google Imagens. O Shopify mantém o nome original, então renomeie antes do upload — não é possível alterar depois com facilidade.

### Qual formato e tamanho de imagem devo usar no Shopify?

Faça upload em WebP ou JPEG de alta qualidade, mantenha cada imagem abaixo de ~200KB sempre que possível e dimensione para ~2048px no lado mais longo. O Shopify já serve WebP responsivo automaticamente, mas começar com um arquivo comprimido mantém as páginas rápidas.

### Como faço as imagens do Shopify carregarem mais rápido?

Comprima antes do upload, faça lazy-load das imagens abaixo da dobra, faça preload da imagem principal do produto (o elemento LCP) e evite arquivos superdimensionados. Essas etapas melhoram diretamente os Core Web Vitals.
