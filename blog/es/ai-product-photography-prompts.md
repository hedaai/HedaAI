# Prompts de Fotografía de Producto con IA Que Funcionan

[HedaAI Blog](README.md) · Herramientas de IA · 2026-08-29 · [Artículo original](https://hedaai.com/es/blog/ai-product-photography-prompts)

[English](../en/ai-product-photography-prompts.md) · [简体中文](../zh/ai-product-photography-prompts.md) · [Deutsch](../de/ai-product-photography-prompts.md) · **Español** · [Français](../fr/ai-product-photography-prompts.md) · [Italiano](../it/ai-product-photography-prompts.md) · [Nederlands](../nl/ai-product-photography-prompts.md) · [Português](../pt/ai-product-photography-prompts.md)

> En [HedaAI](https://hedaai.com/), el paquete estándar de 12 imágenes y textos cuesta 1 USD. Los nuevos usuarios que cumplan los requisitos reciben hasta 2 USD de saldo. El precio de un paquete personalizado depende de la cantidad de imágenes.

La mayoría de los **prompts de fotografía de producto con IA** que circulan están escritos para hacer arte, no para vender. Producen un objeto bonito que no es exactamente tu objeto: un tapón ligeramente distinto, texto inventado en la etiqueta, un logotipo que casi coincide. Para e-commerce eso es una imagen fallida, por preciosa que sea.

Esta guía te da una fórmula de cinco partes, doce prompts listos para copiar que cubren un set completo, y las reglas de fidelidad que impiden que un modelo rediseñe lo que realmente vendes.

## Por qué fallan casi todos los prompts de producto

Tres fallos explican casi todo:

1. **Describir una atmósfera en vez de una toma.** "Foto de producto preciosa, profesional, 8k" no dice nada del encuadre, el fondo ni la luz, así que el modelo lo adivina, y cada vez distinto.
2. **Generación solo con texto.** Si el modelo nunca ha visto tu producto, no puede reproducirlo: genera un producto *típico de la categoría*. Sirve para un moodboard, no para una ficha.
3. **Sin restricciones de fidelidad.** Sin instrucciones explícitas, los modelos normalizan detalles: enderezan el logotipo, limpian la etiqueta, redondean una esquina y "mejoran" el color. Cada una de esas cosas es una reclamación futura.

La solución para el 2 y el 3 es la misma: parte **de tu foto** y di qué no puede cambiar.

## La fórmula de 5 partes

Todos los prompts de abajo se construyen con los mismos cinco bloques. Rellénalos todos.

| Bloque | Qué va aquí | Ejemplo |
|---|---|---|
| 1. Sujeto | El producto exacto, materiales, color, acabado | "a matte black stainless steel water bottle with a bamboo lid" |
| 2. Toma y encuadre | Tipo de toma, ángulo, recorte | "straight-on product shot, centred, product fills 85% of the frame" |
| 3. Fondo y superficie | Dónde se apoya | "pure white seamless background, no props" |
| 4. Iluminación | Dirección, calidad, sombra | "soft large softbox from the front-left, gentle contact shadow" |
| 5. Salida | Proporción, resolución, estilo | "square 1:1, high resolution, sharp focus, commercial product photography" |

Y añade la cláusula de fidelidad: *"Reproduce the product exactly as in the reference image — do not change its shape, proportions, colour, logo, or any text on the label."*

## 12 prompts listos para copiar

Sustituye lo que va entre corchetes por tu producto. Mantén la cláusula de fidelidad en todos. **Los prompts se dejan en inglés**: los modelos de imagen responden de forma más fiable en ese idioma, así que cópialos tal cual.

**1. Imagen principal sobre fondo blanco**
> Straight-on product photo of [product] on a pure white seamless background, product centred and filling about 85% of the frame, soft even studio lighting with a subtle contact shadow, no props, no text, square 1:1, high resolution, commercial e-commerce photography.

**2. Ángulo tres cuartos**
> [Product] photographed at a 45-degree three-quarter angle on pure white, soft key light from the upper left with a gentle fill, crisp edges, slight reflection beneath, square 1:1, sharp focus throughout.

**3. Cenital / flat lay**
> Overhead flat-lay of [product] on a light neutral surface, shot from directly above, even diffused daylight, minimal negative space around the product, square 1:1.

**4. Detalle macro**
> Extreme close-up of the [material / seam / texture / control] of [product], shallow depth of field, soft directional light raking across the surface to reveal texture, neutral background, square 1:1.

**5. Escala en la mano**
> A hand holding [product] at natural scale against a plain light background, natural window light, realistic skin tones, focus on the product, no jewellery or nail polish, square 1:1.

**6. Lifestyle — en casa**
> [Product] in use on a bright kitchen counter, morning window light, soft shadows, a few out-of-focus household items in the background, warm neutral palette, square 1:1, editorial lifestyle photography.

**7. Lifestyle — exterior**
> [Product] resting on a wooden picnic table outdoors, late-afternoon golden light, shallow depth of field with a blurred park background, natural colours, square 1:1.

**8. Con modelo**
> A model using [product] in a bright minimal interior, natural pose, product clearly visible and in focus, soft daylight, neutral wardrobe that does not compete with the product, square 1:1.

**9. Base para infografía**
> [Product] centred on a clean light grey gradient background with generous empty space on the right side for feature callouts, even lighting, no text, square 1:1.

**10. Contenido de la caja**
> [Product] with all included accessories arranged neatly in a grid on a pure white background, top-down view, even lighting, consistent spacing, square 1:1.

**11. Variantes de color**
> Five units of [product] in [colours] arranged in a row on pure white, identical angle and lighting for each, even spacing, square 1:1.

**12. Toma estacional**
> [Product] styled for [season/holiday] with restrained props in a [palette] colour scheme, soft directional light, product remains the clear focal point, square 1:1.

## Reglas para que tu producto siga siendo el tuyo

El prompt es solo la mitad del trabajo. Estas reglas pesan más que la redacción:

- **Condiciona siempre con una foto real.** Una buena referencia gana a cien adjetivos.
- **Escribe los negativos que importan comercialmente.** "No alteres el logotipo, no inventes ni traduzcas texto del envase, no cambies proporciones ni color."
- **Edita, no regeneres.** Si un detalle está mal, corrige esa zona: regenerar la imagen entera vuelve a tirar los dados con todo lo que ya habías aprobado.
- **Revisa la etiqueta al 100%.** Los caracteres inventados en el envase son el artefacto de IA más común y más dañino.
- **Vigila manos y reflejos.** Las tomas con la mano y las superficies brillantes son donde los modelos aún fallan; revisa ambas antes de subir.
- **Ten un revisor de fidelidad.** Compara el resultado con la foto original, lado a lado, antes de que llegue a una ficha.

## Checklist de cumplimiento

Que la imagen venga de un modelo no la exime de las reglas:

- Imagen principal: fondo blanco puro, solo el producto, **sin texto ni marca de agua**
- La imagen debe representar el **producto real**: sin funciones ni accesorios inventados
- Si una persona fotorrealista de la imagen está **generada íntegramente por IA**, Amazon pide escribir la palabra clave `contains-synthetic-performer` en los metadatos antes de subirla. Hemos creado una [herramienta gratuita en el navegador](https://hedaai.com/free-tools/contains-synthetic-performer) que etiqueta y verifica archivos en lote.
- Comprueba tamaño y formato por plataforma: mira la [guía de tamaños de imagen](product-image-sizes-by-marketplace.md)

## Cuándo no deberías escribir prompts

Escribir prompts es una habilidad útil, pero es un medio, no el objetivo. Un set de ficha necesita ocho imágenes coherentes, todas conformes, todas reconociblemente del mismo producto: eso son ocho prompts, varias iteraciones cada uno, más recorte y control de calidad.

[HedaAI](https://hedaai.com/) elimina ese bucle. Subes una o varias fotos reales y el sistema planifica y genera el set completo —12 imágenes (8 principales y de galería más 4 banners A+) y el texto del listado— con la fidelidad del producto como restricción dura, no como una frase esperanzada en un prompt. Sin escribir prompts, sin ruleta de semillas. Las cuentas nuevas reciben hasta 2 USD en créditos gratis (unos dos productos gratis) y después cada producto cuesta $1.00; la primera generación es una vista previa con marca de agua, y tu primer pago elimina las marcas de agua y desbloquea las descargas en 2K HD.

Si quieres entender qué pasa por dentro, lee [cómo funciona la fotografía de producto con IA](how-ai-product-photography-works.md), o compara opciones en [los mejores generadores de imágenes de producto con IA](best-ai-product-image-generators.md).

## La conclusión

Un buen prompt de producto es específico en cinco puntos —sujeto, toma, fondo, luz, salida— y defensivo en uno: dile al modelo que no cambie tu producto. Parte de una foto real, edita en lugar de regenerar y revisa cada etiqueta antes de subirla. Así la IA deja de producir fotos bonitas de *un* producto y empieza a producir fotos utilizables *del tuyo*.

## Frequently asked questions

### ¿Qué hace bueno a un prompt de fotografía de producto con IA?

Cinco partes: el producto descrito con precisión, el tipo de toma y el encuadre, el fondo y la superficie, la iluminación y las especificaciones de salida. Los prompts flojos describen una atmósfera y dejan las otras cuatro al azar.

### ¿Por qué la IA cambia mi producto?

La generación solo con texto inventa un producto plausible en lugar de reproducir el tuyo. Para conservar un producto real necesitas generación condicionada por imagen —el modelo parte de tu foto— más instrucciones explícitas de no alterar forma, color, logotipo ni el texto de la etiqueta.

### ¿Puedo usar imágenes generadas con IA en Amazon?

Sí, siempre que la imagen represente fielmente el producto real y cumpla las reglas técnicas. Si la imagen contiene una persona fotorrealista generada íntegramente por IA, Amazon pide que etiquetes el archivo con la palabra clave contains-synthetic-performer antes de subirlo.

### ¿Cuántos prompts necesito por producto?

Un set completo son unas 8 imágenes, así que 8 prompts: principal, ángulo, escala, detalle, en uso, base de infografía, variantes y una toma lifestyle. Escribirlos e iterarlos a mano es la parte lenta, por eso una herramienta que planifica el set suele ser más rápida.

### ¿Debo escribir prompts negativos?

Para producto, sí. Los negativos más valiosos son de fidelidad, no de estética: no cambies el logotipo, no inventes texto en el envase, no alteres las proporciones, sin dedos de más en las tomas con la mano, sin reflejos del fotógrafo.
