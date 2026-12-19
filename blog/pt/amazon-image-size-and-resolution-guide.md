# Guia de Tamanho de Imagem Amazon 2026: 1600px para Zoom, Meta de 2000px

[HedaAI Blog](README.md) · Amazon · 2026-03-19 · [Artigo original](https://hedaai.com/pt/blog/amazon-image-size-and-resolution-guide)

[English](../en/amazon-image-size-and-resolution-guide.md) · [简体中文](../zh/amazon-image-size-and-resolution-guide.md) · [Deutsch](../de/amazon-image-size-and-resolution-guide.md) · [Español](../es/amazon-image-size-and-resolution-guide.md) · [Français](../fr/amazon-image-size-and-resolution-guide.md) · [Italiano](../it/amazon-image-size-and-resolution-guide.md) · [Nederlands](../nl/amazon-image-size-and-resolution-guide.md) · **Português**

> Na [HedaAI](https://hedaai.com/), o pacote padrão de 12 imagens com textos custa US$ 1. Novos usuários elegíveis recebem até US$ 2 de crédito. O preço de pacotes personalizados varia conforme o número de imagens.

Se você precisar guardar apenas dois números sobre **tamanho de imagem na Amazon**, que sejam 1600 e 2000. Abaixo de 1600 pixels no lado mais longo, a Amazon não ativa o zoom — e o zoom é um dos maiores recursos de geração de confiança que você tem. Faça upload a 2000 pixels e você supera esse limite com folga enquanto mantém os detalhes nítidos.

Este guia traz as especificações exatas que a Amazon exige e recomenda — limites de resolução, dimensões máximas, proporção e formatos de arquivo aceitos — além dos padrões práticos que mantêm suas imagens nítidas, com zoom ativado e de carregamento rápido.

## Os números que realmente importam

A maioria dos conteúdos sobre "tamanho de imagem na Amazon" esconde os dois limites que determinam se suas fotos funcionam de verdade. Veja-os primeiro:

- **Mínimo de 1600 px (lado mais longo)** — o limite para desbloquear o zoom ao passar o mouse. Abaixo disso, o comprador simplesmente não consegue inspecionar os detalhes.
- **Meta de 2000 px (lado mais longo)** — supera o limite de zoom com folga e fica nítido em telas retina sem aumentar o peso da página.

Todo o resto — dimensões máximas, proporção, formato — são restrições que você deve respeitar, mas raramente precisa pensar muito. Acerte os 2000 px quadrados em JPEG e você terá satisfeito tanto as regras quanto o comprador ao mesmo tempo.

## Tabela completa de especificações: tamanho, resolução e formato

Aqui está tudo em um só lugar. Estas especificações cobrem as categorias de produtos padrão; algumas categorias especializadas (moda, livros, mídia) têm suas próprias regras, então sempre confirme no guia de estilo da sua categoria.

| Especificação | Requisito / Recomendação |
|---|---|
| Mínimo (lado mais longo) | 1000 px para upload; **1600 px para ativar o zoom** |
| Recomendado (lado mais longo) | **2000 px** para zoom nítido e telas retina |
| Máximo (lado mais longo) | 10.000 px (limite rígido) |
| Proporção | Quadrado 1:1 recomendado para imagem principal e galeria |
| Formato de arquivo | **JPEG (.jpg) preferido**; também TIFF (.tif), PNG (.png), GIF (.gif) |
| Modo de cor | sRGB ou CMYK (use sRGB para consistência em tela) |
| Perfil de cor | Fundo branco RGB 255, 255, 255 para a imagem principal |
| Nome do arquivo | Identificador do produto + extensão (ex.: `B0XXXXXXXX.jpg`) |
| Tamanho do arquivo | Mantenha abaixo de ~10 MB; arquivos grandes deixam a página lenta |

### Por que 1600 px é um limite absoluto, não uma sugestão

O zoom é a forma mais próxima que um comprador tem de segurar o seu produto. Quando uma imagem tem 1600 px ou mais, a Amazon ativa a lupa para que os compradores possam inspecionar costuras, portas, texturas e rótulos. Fique abaixo de 1600 px e essa lupa desaparece — o comprador fica olhando para uma imagem estática pequena e tem muito mais chance de desistir ou comprar de um concorrente cujas fotos permitem zoom.

### Por que 2000 px é o alvo mais seguro

Se 1600 px é o mínimo, por que fazer upload a 2000? Margem de segurança. Uma imagem de 2000 px permanece extremamente nítida dentro da janela de zoom e em telas de celular e notebook com alta densidade de pixels, onde um arquivo de 1600 px pode parecer embaçado. Os pixels extras custam quase nada em tempo de carregamento com uma compressão razoável e garantem que você esteja preparado para telas cada vez mais densas.

## Proporção e enquadramento

A Amazon recomenda o formato **quadrado 1:1** para imagens principais e de galeria, e há um motivo prático: a grade de busca foi criada para quadrados. Faça upload de uma imagem alta em 3:4 ou larga em 16:9 e a Amazon vai adicionar bordas em branco para encaixar na miniatura quadrada — fazendo seu produto parecer menor do que o de um concorrente que preenche o quadro de borda a borda.

O formato quadrado também combina bem com a **regra dos 85% de preenchimento** na imagem principal: o produto deve ocupar pelo menos 85% do quadro. Um recorte quadrado torna esse preenchimento natural em vez de uma batalha contra margens vazias. Para uma análise mais detalhada sobre enquadramento e as regras de fundo branco, veja nosso guia de [melhores práticas para imagem principal na Amazon](amazon-main-image-best-practices.md).

Os módulos de A+ Content são a exceção — esses banners são largos (estilo 16:9) e seguem suas próprias regras de dimensão. Detalhamos tudo isso no guia de [especificações de imagem para A+ Content da Amazon](amazon-a-plus-content-image-specs.md).

## Formato de arquivo e cor: os detalhes pequenos que causam problema

Formato e modo de cor raramente recebem atenção — até as cores mudarem ou o upload ser rejeitado. As regras rápidas:

- **Use JPEG (.jpg)** para fotos de produto — é o formato preferido e oferece a melhor relação entre qualidade e tamanho de arquivo. PNG é aceitável, mas gera arquivos maiores; reserve-o para gráficos com bordas nítidas ou transparência que você vai remover antes do upload.
- **Use o modo de cor sRGB.** A Amazon aceita CMYK, mas arquivos CMYK podem ter cores alteradas na tela porque navegadores e celulares renderizam em sRGB. Exporte em sRGB e o que você vê é o que o comprador verá.
- **Branco puro significa branco puro.** O fundo da imagem principal precisa ser RGB 255, 255, 255 — não 'quase branco'. Um fundo de estúdio levemente acinzentado é o motivo mais comum para uma imagem principal parecer pouco profissional ou ser reprovada.
- **Mantenha os arquivos em tamanho razoável.** Há um limite de 10.000 px, mas um JPEG de 2000 px com alguns megabytes carrega rápido e amplia com nitidez. Arquivos muito grandes só deixam seu anúncio mais lento.

## Como atingir essas especificações sem um estúdio

Conhecer os números é a parte fácil. Produzir oito imagens nítidas, com tamanho correto e fundo branco para cada produto é o trabalho duro — especialmente se você lança produtos com frequência e uma sessão de fotos consome dias e orçamento que você preferiria investir em outro lugar.

É aqui que a IA muda o jogo. Com o [HedaAI](https://hedaai.com/), você faz upload de uma foto real do seu produto (múltiplos ângulos geram resultados melhores) e recebe um conjunto completo de **12 imagens para e-commerce** — 8 fotos principais e de galeria mais 4 imagens de banner A+ — junto com o texto do anúncio. O resultado já é criado conforme as especificações da Amazon: imagens principais com fundo branco puro, cenas de lifestyle e infográficos, todos gerados em resolução HD que supera com folga o limite de 1600 px para zoom. Sem estúdio, sem equipamento de iluminação, sem redimensionamento manual.

O preço é de **$1,00 por produto**, e novas contas recebem **até US$ 2 em créditos gratuitos** — cerca de dois produtos grátis — para experimentar. Uma geração gratuita mostra uma prévia com marca d'água para que você avalie a qualidade antes de pagar; seu primeiro pagamento remove as marcas d'água e desbloqueia os downloads em 2K HD. Veja conjuntos reais de antes e depois na [página de exemplos](https://hedaai.com/examples) ou confira os [detalhes de preço](https://hedaai.com/) antes de gerar seu primeiro produto.

Um fluxo de trabalho eficiente:

- Tire 1 a 3 fotos honestas com boa iluminação natural
- Gere seu conjunto de imagens e escolha a imagem principal mais forte
- Confirme que está quadrada, com 2000 px, fundo branco e 85% de preenchimento
- Faça o upload — e reutilize as fotos de lifestyle em seu anúncio na Amazon e em outros canais

## Conclusão

O tamanho de imagem na Amazon se resume a dois números e algumas regras: atinja **2000 px no lado mais longo** para superar o **limite de 1600 px para zoom**, mantenha o formato **quadrado**, exporte em **JPEG com sRGB** em um **fundo branco puro** para a imagem principal e fique abaixo do limite de 10.000 px. Acerte esses pontos e o zoom será ativado, seu produto preencherá a grade e os compradores terão o nível de detalhe que gera confiança — a mecânica silenciosa por trás de um anúncio que converte. Enquanto estiver nisso, certifique-se de preencher todos os slots disponíveis: veja [quantas imagens um anúncio na Amazon precisa](how-many-images-for-an-amazon-listing.md).

## Frequently asked questions

### Qual é o melhor tamanho de imagem para a Amazon?

Faça upload de imagens com 2000 px no lado mais longo. Isso supera com folga o limite de 1600 px da Amazon para ativar o zoom e garante detalhes nítidos quando o comprador aproxima a imagem — um dos maiores sinais de confiança em um anúncio.

### O que é a regra dos 1600px da Amazon?

A Amazon só ativa o zoom ao passar o mouse quando a imagem tem pelo menos 1600 px no lado mais longo. Abaixo disso, o comprador não consegue inspecionar os detalhes, e anúncios sem zoom convertem consistentemente pior.

### Qual é o tamanho máximo de imagem permitido pela Amazon?

A Amazon limita as imagens a 10.000 px no lado mais longo. Na prática, ninguém precisa disso — 2000 px é o ponto ideal entre qualidade, zoom e carregamento rápido da página.

### Qual proporção deve ter as imagens na Amazon?

A Amazon recomenda o formato quadrado 1:1 para imagens principais e da galeria. Quadros quadrados preenchem a grade de miniaturas de forma limpa; imagens fora dessa proporção ficam com bordas em branco e parecem menores nos resultados de busca.

### Qual formato de arquivo a Amazon prefere?

JPEG (.jpg) é o formato preferido e o melhor para fotos. A Amazon também aceita TIFF, PNG e GIF, nos modos de cor sRGB ou CMYK. Use sRGB para manter as cores consistentes em diferentes telas.
