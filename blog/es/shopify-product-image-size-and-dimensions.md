# Tamaño y dimensiones de imágenes de productos en Shopify (2026)

[HedaAI Blog](README.md) · Shopify · 2026-04-16 · [Artículo original](https://hedaai.com/es/blog/shopify-product-image-size-and-dimensions)

[English](../en/shopify-product-image-size-and-dimensions.md) · [简体中文](../zh/shopify-product-image-size-and-dimensions.md) · [Deutsch](../de/shopify-product-image-size-and-dimensions.md) · **Español** · [Français](../fr/shopify-product-image-size-and-dimensions.md) · [Italiano](../it/shopify-product-image-size-and-dimensions.md) · [Nederlands](../nl/shopify-product-image-size-and-dimensions.md) · [Português](../pt/shopify-product-image-size-and-dimensions.md)

> En [HedaAI](https://hedaai.com/), el paquete estándar de 12 imágenes y textos cuesta 1 USD. Los nuevos usuarios que cumplan los requisitos reciben hasta 2 USD de saldo. El precio de un paquete personalizado depende de la cantidad de imágenes.

Si quieres fotos de producto nítidas y coherentes en toda tu tienda, el **tamaño de imagen de producto en Shopify** que subas importa más que casi cualquier ajuste del tema. Súbela demasiado pequeña y las imágenes se verán borrosas en pantallas modernas; sube formas distintas y tus páginas de colección se convertirán en una cuadrícula irregular de fotos recortadas. Acierta con las dimensiones, la proporción y el formato una sola vez, y cada página de producto, colección y miniatura encajará sola automáticamente.

Esta guía cubre los tamaños exactos de píxeles que admite Shopify, la relación de aspecto en la que debes estandarizarte, las reglas de tamaño de archivo y formato, y cómo los temas recortan tus fotos — para que subas una vez y no vuelvas a pelearte con la cuadrícula.

## La respuesta rápida: sube imágenes cuadradas de 2048 x 2048 px

Si solo vas a quedarte con una cosa: **sube imágenes cuadradas de 2048 x 2048 px**. Esa única regla resuelve la mayoría de los problemas de imágenes en Shopify antes de que aparezcan.

Por qué funcionan los 2048 px:

- Son nítidos en portátiles y móviles con pantallas de alta densidad ("retina"), donde una imagen de 1024 px se vería borrosa.
- Son suficientemente grandes para que el zoom y el lightbox integrados de Shopify tengan detalle real que mostrar.
- Son suficientemente pequeños para que, tras la compresión automática de Shopify, tus páginas sigan siendo rápidas.

Shopify acepta archivos mucho más grandes, pero más grande no es mejor a partir de cierto punto — solo ralentiza tu tienda. Los 2048 px son el punto óptimo entre nitidez y velocidad de carga para la gran mayoría de tiendas.

Si tus productos realmente necesitan un detalle extremo — joyería, relojes, tejidos — puedes llegar a 2500-3000 px para que el zoom revele más. Pero para todo lo demás, superar los 2048 px añade peso a la página sin ningún beneficio visible. Resiste la tentación de subir directamente a Shopify los archivos de cámara en bruto de 6000 px; redimensiona primero.

## Especificaciones de imagen en Shopify de un vistazo

Los límites máximos de Shopify son generosos, pero los objetivos *recomendados* son los que deberías subir realmente. Aquí tienes ambos:

| Especificación | Límite de Shopify | Qué subir |
|---|---|---|
| Dimensiones máximas | 4472 x 4472 px (20 megapíxeles) | 2048 x 2048 px |
| Tamaño máximo de archivo | 20 MB | Menos de 1-2 MB tras exportar |
| Proporción recomendada | Cualquiera (el tema decide) | Cuadrada 1:1 (elige una y mantenla) |
| Formatos aceptados | JPEG, PNG, GIF, WebP, HEIC | JPEG de alta calidad (o PNG para fondo transparente) |
| Formato de entrega | WebP / AVIF automático en navegadores compatibles | Deja que Shopify convierta |
| Modo de color | RGB | sRGB |

Algunas notas que suelen confundir:

- El límite de 4472 px es un *tope*, no un objetivo. Subir archivos de 4472 px solo desperdicia ancho de banda — tu tema raramente muestra imágenes de más de ~1200-1500 píxeles CSS de ancho.
- El PNG es para logotipos y productos que necesitan fondo transparente. Para fotos normales sobre fondo blanco, el JPEG ocupa menos y se ve igual.
- El HEIC (el formato predeterminado del iPhone) se sube sin problemas, pero exportar a JPEG primero evita sorpresas.

## Relación de aspecto: elige una y no la cambies nunca

La queja más habitual con las imágenes de Shopify — "mis fotos se ven recortadas" — es casi siempre un problema de relación de aspecto, no de tamaño.

### Por qué la coherencia importa más que la proporción en sí

Los temas de Shopify muestran las imágenes de producto dentro de un marco fijo. En las páginas de colección y de producto, el tema recorta todas las imágenes a la **misma** relación de aspecto para que la cuadrícula quede alineada. Si tu catálogo mezcla fotos cuadradas, verticales y horizontales, el tema no tiene más remedio que cortarlas — y normalmente lo hace desde el centro, recortando cabezas, bordes o etiquetas.

La solución no es un ajuste mágico. Es disciplina: fotografía o genera cada imagen con la misma proporción para que el tema nunca tenga que recortar.

### Qué proporción elegir

| Proporción | Forma | Ideal para |
|---|---|---|
| 1:1 | Cuadrada | La opción segura por defecto — la mayoría de los temas están diseñados para ella; cuadrículas limpias |
| 4:5 | Retrato vertical | Ropa y productos altos; ocupa más pantalla en móvil |
| 4:3 | Apaisado horizontal | Muebles, electrónica, productos anchos |

Si tienes dudas, usa **1:1 cuadrada**. La mayoría de los temas de Shopify — incluidos Dawn y los temas gratuitos de Online Store 2.0 — están diseñados para imágenes cuadradas, así que las imágenes cuadradas te dan el resultado más predecible sin sorpresas de recorte.

### Cómo comprobar qué hace realmente tu tema

Antes de rehacer todo un catálogo, fíjate en cómo recorta tu tema actual. Abre una página de producto en escritorio y en el móvil, y luego abre una página de colección. Si la misma imagen se ve bien en la página de producto pero recortada en la cuadrícula de la colección, el tema está aplicando proporciones distintas en cada lugar. Muchos temas de Online Store 2.0 ofrecen una opción de relación de imagen en los ajustes de las secciones de producto y colección dentro del editor de temas — ponla igual a la proporción que subes (cuadrada) y el recorte desaparece. Estandarizar las subidas y el ajuste del tema en la misma proporción es la solución duradera.

## Tamaño de archivo, formato y WebP

Los archivos de imagen grandes son el silencioso asesino de la velocidad en las tiendas de Shopify, y las tiendas lentas convierten peor y posicionan peor. La buena noticia: Shopify hace la mayor parte del trabajo pesado por ti.

### Shopify convierte a WebP automáticamente

**No necesitas** convertir manualmente tus imágenes a WebP. La CDN de Shopify sirve automáticamente tus archivos JPEG o PNG en formato WebP (y AVIF en navegadores más recientes) a los visitantes cuyos navegadores lo soporten, recurriendo al formato original para el resto. Sube un JPEG limpio y de alta calidad y deja que Shopify gestione la compresión y la negociación del formato.

### Lo que tú controlas

- **Exporta con criterio.** Un JPEG de 2048 px a calidad 80-85 suele pesar menos de 1 MB y es visualmente indistinguible de calidad 100.
- **Evita el PNG para fotos.** Las fotos en PNG pueden ser 5-10 veces más grandes que el mismo JPEG sin ningún beneficio visible.
- **Recorta antes de subir.** No dependas del tema para recortar — recorta la *visualización*, no el archivo que almacenas, por lo que las subidas sobredimensionadas siguen consumiendo ancho de banda.

Para ampliar información sobre cómo hacer tomas limpias y bien iluminadas, consulta nuestros [consejos de fotografía de producto para Shopify](shopify-product-photography-tips.md) y, para detalles de configuración y temas, la [guía completa de imágenes de producto en Shopify](shopify-product-image-guide.md).

## Cómo conseguir el tamaño correcto sin estudio fotográfico

Conocer las especificaciones es sencillo; producir 8-12 imágenes coherentes, perfectamente cuadradas y bien iluminadas por producto es la parte difícil — especialmente cuando añades productos cada semana. La respuesta tradicional es un estudio fotográfico o horas en software de edición. Ninguna de las dos opciones escala.

El camino más rápido es la IA. Con [HedaAI](https://hedaai.com/), subes una foto real de tu producto (más ángulos dan mejores resultados) y obtienes un set completo de **12 imágenes profesionales para e-commerce** — 8 imágenes principales y de galería más 4 banners estilo A+ — junto con el texto del anuncio. Es especialmente eficaz en exactamente lo que necesitan las tiendas Shopify: imágenes principales con fondo blanco puro, escenas de estilo de vida e infografías de características, todo generado sin cámara ni estudio.

Un flujo de trabajo práctico:

- Haz una o varias fotos honestas de tu producto con buena luz natural.
- Genera tu set de imágenes y elige la foto principal más potente.
- Exporta a 2048 x 2048 px y sube — todas las imágenes ya comparten la misma proporción cuadrada, así que tu cuadrícula se mantiene limpia.

Las cuentas nuevas reciben **hasta 2 USD en créditos gratuitos** — suficiente para probar con unos dos productos y ver previsualizaciones con marca de agua antes de pagar. A partir de ahí son **$1,00 por producto**, y tu primer pago elimina las marcas de agua y desbloquea descargas HD en 2K. Consulta ejemplos reales de antes y después en la [página de ejemplos](https://hedaai.com/examples) o el desglose completo en [precios](https://hedaai.com/).

## Conclusión

Las reglas de imagen de Shopify se reducen a tres decisiones que tomas una sola vez: sube imágenes cuadradas de **2048 x 2048 px**, estandarízate en **una sola relación de aspecto** (1:1 es la opción segura por defecto) y usa **JPEGs de alta calidad** dejando que Shopify los convierta a WebP. Haz eso de forma coherente en todo tu catálogo y las cuadrículas recortadas, borrosas y desiguales desaparecen — dejando una tienda que se ve rápida, pulida y de confianza en cualquier pantalla.

## Frequently asked questions

### ¿Cuál es el mejor tamaño de imagen de producto para Shopify?

Sube imágenes cuadradas a 2048 x 2048 px. Shopify acepta archivos de hasta 4472 x 4472 px y 20 MB, pero las imágenes cuadradas a 2048 px ofrecen nitidez en pantallas retina sin penalizar la velocidad de carga.

### ¿Qué relación de aspecto deben tener las imágenes de producto en Shopify?

Elige una relación de aspecto y aplícala a todos tus productos. El cuadrado (1:1) es la opción más segura porque la mayoría de los temas están diseñados para ello, aunque el retrato 4:5 y el apaisado 4:3 también funcionan siempre que mantengas la coherencia en todo el catálogo.

### ¿Shopify admite imágenes WebP?

Sí. Shopify sirve automáticamente tus archivos JPEG o PNG en formato WebP a los navegadores compatibles, así que no necesitas convertirlos tú mismo. Sube JPEGs de alta calidad y deja que Shopify gestione la compresión y la entrega del formato.

### ¿Por qué mis imágenes de producto en Shopify se ven recortadas o estiradas?

Los temas recortan las imágenes a una relación de aspecto fija. Si tus fotos tienen proporciones distintas, el tema las recorta para que encajen y se pierden bordes o detalles importantes. Sube todas las imágenes con la misma relación — normalmente 1:1 — para evitar el recorte.
