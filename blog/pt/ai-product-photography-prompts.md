# Prompts de Fotografia de Produto com IA Que Funcionam

[HedaAI Blog](README.md) · Ferramentas de IA · 2026-08-29 · [Artigo original](https://hedaai.com/pt/blog/ai-product-photography-prompts)

[English](../en/ai-product-photography-prompts.md) · [简体中文](../zh/ai-product-photography-prompts.md) · [Deutsch](../de/ai-product-photography-prompts.md) · [Español](../es/ai-product-photography-prompts.md) · [Français](../fr/ai-product-photography-prompts.md) · [Italiano](../it/ai-product-photography-prompts.md) · [Nederlands](../nl/ai-product-photography-prompts.md) · **Português**

> Na [HedaAI](https://hedaai.com/), o pacote padrão de 12 imagens com textos custa US$ 1. Novos usuários elegíveis recebem até US$ 2 de crédito. O preço de pacotes personalizados varia conforme o número de imagens.

A maioria dos **prompts de fotografia de produto com IA** que circulam foi escrita para fazer arte, não para vender. Eles produzem um objeto bonito que não é bem o seu objeto — uma tampa levemente diferente, texto inventado no rótulo, um logotipo quase igual. Para e-commerce isso é uma imagem inútil, por mais bonita que seja.

Este guia traz uma fórmula de cinco partes, doze prompts prontos para copiar cobrindo um conjunto completo de anúncio, e as regras de fidelidade que impedem um modelo de redesenhar aquilo que você realmente vende.

## Por que a maioria dos prompts de produto falha

Três falhas explicam quase tudo:

1. **Descrever um clima em vez de uma tomada.** "Linda foto de produto, profissional, 8k" não diz nada sobre enquadramento, fundo ou luz — então o modelo chuta, e chuta diferente toda vez.
2. **Geração apenas por texto.** Se o modelo nunca viu seu produto, ele não consegue reproduzi-lo: gera um produto *típico da categoria*. Serve para moodboard, não para anúncio.
3. **Nenhuma restrição de fidelidade.** Sem instruções explícitas, os modelos normalizam detalhes: endireitam o logotipo, arrumam o rótulo, arredondam um canto e "melhoram" a cor. Cada uma dessas coisas é uma reclamação futura.

A solução para os itens 2 e 3 é a mesma: trabalhe **a partir da sua foto** e diga o que não pode mudar.

## A fórmula de 5 partes

Todos os prompts abaixo usam os mesmos cinco blocos. Preencha todos.

| Bloco | O que entra | Exemplo |
|---|---|---|
| 1. Sujeito | O produto exato, materiais, cor, acabamento | "a matte black stainless steel water bottle with a bamboo lid" |
| 2. Tomada e enquadramento | Tipo de foto, ângulo, corte | "straight-on product shot, centred, product fills 85% of the frame" |
| 3. Fundo e superfície | Onde ele está apoiado | "pure white seamless background, no props" |
| 4. Iluminação | Direção, qualidade, sombra | "soft large softbox from the front-left, gentle contact shadow" |
| 5. Saída | Proporção, resolução, estilo | "square 1:1, high resolution, sharp focus, commercial product photography" |

Depois acrescente a cláusula de fidelidade: *"Reproduce the product exactly as in the reference image — do not change its shape, proportions, colour, logo, or any text on the label."*

## 12 prompts prontos para copiar

Troque a parte entre colchetes pelo seu produto. Mantenha a cláusula de fidelidade em todos. **Os prompts ficam em inglês** — os modelos de imagem respondem de forma mais confiável nesse idioma, então copie e cole como está.

**1. Imagem principal em fundo branco**
> Straight-on product photo of [product] on a pure white seamless background, product centred and filling about 85% of the frame, soft even studio lighting with a subtle contact shadow, no props, no text, square 1:1, high resolution, commercial e-commerce photography.

**2. Ângulo três-quartos**
> [Product] photographed at a 45-degree three-quarter angle on pure white, soft key light from the upper left with a gentle fill, crisp edges, slight reflection beneath, square 1:1, sharp focus throughout.

**3. Vista de cima / flat lay**
> Overhead flat-lay of [product] on a light neutral surface, shot from directly above, even diffused daylight, minimal negative space around the product, square 1:1.

**4. Detalhe macro**
> Extreme close-up of the [material / seam / texture / control] of [product], shallow depth of field, soft directional light raking across the surface to reveal texture, neutral background, square 1:1.

**5. Escala na mão**
> A hand holding [product] at natural scale against a plain light background, natural window light, realistic skin tones, focus on the product, no jewellery or nail polish, square 1:1.

**6. Lifestyle — em casa**
> [Product] in use on a bright kitchen counter, morning window light, soft shadows, a few out-of-focus household items in the background, warm neutral palette, square 1:1, editorial lifestyle photography.

**7. Lifestyle — ao ar livre**
> [Product] resting on a wooden picnic table outdoors, late-afternoon golden light, shallow depth of field with a blurred park background, natural colours, square 1:1.

**8. Com modelo**
> A model using [product] in a bright minimal interior, natural pose, product clearly visible and in focus, soft daylight, neutral wardrobe that does not compete with the product, square 1:1.

**9. Base para infográfico**
> [Product] centred on a clean light grey gradient background with generous empty space on the right side for feature callouts, even lighting, no text, square 1:1.

**10. O que vem na caixa**
> [Product] with all included accessories arranged neatly in a grid on a pure white background, top-down view, even lighting, consistent spacing, square 1:1.

**11. Variações de cor**
> Five units of [product] in [colours] arranged in a row on pure white, identical angle and lighting for each, even spacing, square 1:1.

**12. Foto sazonal**
> [Product] styled for [season/holiday] with restrained props in a [palette] colour scheme, soft directional light, product remains the clear focal point, square 1:1.

## Regras que mantêm o seu produto intacto

O prompt é só metade do trabalho. Estas regras pesam mais do que a redação:

- **Sempre condicione a uma foto real.** Uma referência decente vale mais que cem adjetivos.
- **Escreva os negativos que importam comercialmente.** "Não altere o logotipo, não invente nem traduza texto da embalagem, não mude proporções ou cor."
- **Edite, não regenere.** Se um detalhe saiu errado, corrija aquela região: regenerar o quadro inteiro joga os dados de novo em tudo que você já tinha aprovado.
- **Confira o rótulo em 100%.** Caracteres inventados na embalagem são o artefato de IA mais comum — e o mais prejudicial.
- **Fique de olho em mãos e reflexos.** Fotos com a mão e superfícies brilhantes ainda são onde os modelos erram; inspecione as duas antes do upload.
- **Mantenha uma revisão de fidelidade.** Compare o resultado lado a lado com a foto original antes de ele chegar perto de um anúncio.

## Checklist de conformidade

Ter vindo de um modelo não isenta a imagem das regras:

- Imagem principal: fundo branco puro, só o produto, **sem texto nem marca d'água**
- A imagem precisa representar o **produto real** — nada de recursos ou acessórios inventados
- Se uma pessoa fotorrealista na imagem for **inteiramente gerada por IA**, a Amazon pede que a palavra-chave `contains-synthetic-performer` seja escrita nos metadados antes do upload. Criamos uma [ferramenta gratuita no navegador](https://hedaai.com/free-tools/contains-synthetic-performer) que marca e verifica arquivos em lote.
- Confira tamanho e formato por plataforma — veja o [guia de tamanhos de imagem](product-image-sizes-by-marketplace.md)

## Quando você não deveria escrever prompt algum

Escrever prompts é uma habilidade que vale ter, mas é meio, não fim. Um conjunto completo exige oito imagens consistentes, todas em conformidade, todas reconhecíveis como o mesmo produto — isso são oito prompts, várias iterações cada um, mais recorte e controle de qualidade.

O [HedaAI](https://hedaai.com/) elimina esse ciclo. Você envia uma ou mais fotos reais e ele planeja e gera o conjunto inteiro — 12 imagens (8 principais e de galeria mais 4 banners A+) e o texto do anúncio — com fidelidade ao produto como restrição rígida, e não como uma frase esperançosa no prompt. Sem escrever prompt, sem roleta de seed. Contas novas ganham até US$ 2 em créditos gratuitos (cerca de dois produtos grátis) e depois cada produto custa $1.00; a primeira geração é uma prévia com marca d'água, e o primeiro pagamento remove as marcas d'água e libera downloads em 2K HD.

Para entender o que acontece por baixo, leia [como funciona a fotografia de produto com IA](how-ai-product-photography-works.md), ou compare as opções em [melhores geradores de imagens de produto com IA](best-ai-product-image-generators.md).

## Conclusão

Bons prompts de produto são específicos em cinco pontos — sujeito, tomada, fundo, luz, saída — e defensivos em um: diga ao modelo para não mudar o seu produto. Comece de uma foto real, edite em vez de regenerar e inspecione cada rótulo antes do upload. Assim a IA deixa de produzir fotos bonitas de *um* produto e passa a produzir fotos utilizáveis *do seu*.

## Frequently asked questions

### O que faz um bom prompt de fotografia de produto com IA?

Cinco partes: o produto descrito com precisão, o tipo de tomada e o enquadramento, o fundo e a superfície, a iluminação e as especificações de saída. Prompts fracos descrevem só um clima e deixam as outras quatro por conta da sorte.

### Por que a IA muda o meu produto?

Geração apenas por texto inventa um produto plausível em vez de reproduzir o seu. Para preservar um produto real você precisa de geração condicionada por imagem — o modelo parte da sua foto — mais instruções explícitas de não alterar forma, cor, logotipo ou o texto do rótulo.

### Posso usar imagens geradas por IA na Amazon?

Sim, desde que a imagem represente fielmente o produto real e cumpra as regras técnicas. Se a imagem contiver uma pessoa fotorrealista gerada inteiramente por IA, a Amazon pede que você marque o arquivo com a palavra-chave contains-synthetic-performer antes do upload.

### Quantos prompts preciso por produto?

Um conjunto completo tem cerca de 8 imagens, ou seja, 8 prompts: principal, ângulo, escala, detalhe, em uso, base de infográfico, variantes e uma foto lifestyle. Escrever e iterar isso à mão é a parte lenta, por isso uma ferramenta que planeja o conjunto costuma ser mais rápida.

### Devo escrever prompts negativos?

Para produto, sim. Os negativos mais valiosos são de fidelidade, não de estética: não altere o logotipo, não invente texto na embalagem, não mude as proporções, sem dedos a mais nas fotos com a mão, sem reflexo do fotógrafo.
