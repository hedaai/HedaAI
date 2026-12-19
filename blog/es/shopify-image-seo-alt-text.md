# SEO de imágenes en Shopify: texto alternativo, nombres de archivo y velocidad (2026)

[HedaAI Blog](README.md) · Shopify · 2026-07-29 · [Artículo original](https://hedaai.com/es/blog/shopify-image-seo-alt-text)

[English](../en/shopify-image-seo-alt-text.md) · [简体中文](../zh/shopify-image-seo-alt-text.md) · [Deutsch](../de/shopify-image-seo-alt-text.md) · **Español** · [Français](../fr/shopify-image-seo-alt-text.md) · [Italiano](../it/shopify-image-seo-alt-text.md) · [Nederlands](../nl/shopify-image-seo-alt-text.md) · [Português](../pt/shopify-image-seo-alt-text.md)

> En [HedaAI](https://hedaai.com/), el paquete estándar de 12 imágenes y textos cuesta 1 USD. Los nuevos usuarios que cumplan los requisitos reciben hasta 2 USD de saldo. El precio de un paquete personalizado depende de la cantidad de imágenes.

Las imágenes de tus productos son probablemente el elemento más pesado de tus páginas de Shopify, y uno de los activos SEO más infrautilizados. Cuando se optimizan bien, el **SEO de imágenes en Shopify** te genera tráfico desde Google Imágenes, proporciona contexto al algoritmo principal de búsqueda y mantiene las páginas lo suficientemente rápidas para posicionar y convertir. Si se descuida, arrastra silenciosamente tus Core Web Vitals y te deja tráfico gratuito sin aprovechar.

Esta guía es la versión práctica: una fórmula sencilla de texto alternativo con ejemplos, cómo nombrar los archivos antes de subirlos, objetivos de compresión para la velocidad y los ajustes de carga diferida y precarga que realmente marcan la diferencia.

## Escribe texto alternativo que comprendan los compradores (y Google)

El texto alt describe una imagen para los lectores de pantalla y para los rastreadores que no pueden "ver" los píxeles. También es una señal de posicionamiento para Google Imágenes y una pequeña pero real pista de contexto para tu página de producto. La mayoría de las tiendas lo dejan en blanco o lo saturan de palabras clave: los dos enfoques desperdician el espacio.

### Una fórmula sencilla de texto alternativo

Usa este patrón y nunca volverás a darle más vueltas de las necesarias:

**`[color/material] + [tipo de producto] + [atributo clave] + [contexto]`**

Mantenlo natural, por debajo de unos 125 caracteres, y evita rellenos como "imagen de" o "foto de": los lectores de pantalla ya anuncian que se trata de una imagen.

| Imagen | Texto alt débil | Texto alt fuerte |
|---|---|---|
| Foto principal del producto | `IMG_4821.jpg` | `botella de agua de acero inoxidable negro mate, 750ml` |
| Foto de estilo de vida | `botella al aire libre` | `mujer bebiendo de una botella aislante negra en una ruta de senderismo` |
| Foto de detalle | `primer plano` | `tapón de rosca hermético en botella aislante negra` |
| Muestra de variante | `azul` | `botella de agua aislante azul océano, 750ml` |

### Reglas de texto alternativo que importan

- **Describe lo que aparece realmente en la imagen**, no toda tu lista de palabras clave.
- **Una palabra clave natural es suficiente**: la precisión supera a la densidad.
- **Varíalo en cada imagen.** Ocho textos alt idénticos parecen spam; cada imagen muestra algo diferente, así que descríbelo.
- **Deja las imágenes decorativas en blanco** (alt vacío) para que los lectores de pantalla las omitan; esto aplica a los elementos decorativos de fondo, no a las fotos de producto.

En Shopify, editas el texto alt directamente en la sección de medios de cada producto (haz clic en la imagen y luego en "Añadir texto alt"). Las imágenes de tema y colección se configuran en el editor de temas.

## Nombra tus archivos antes de subirlos

Aquí está el error que cometen la mayoría de los vendedores: **Shopify conserva el nombre de archivo original** y no puedes renombrar limpiamente una imagen después de haberla subido. Así que `IMG_4821.jpg` vivirá en tu URL para siempre, a menos que la elimines y la vuelvas a subir. Hazlo bien desde el principio, antes de subir.

Un buen nombre de archivo refleja un buen texto alt: descriptivo, en minúsculas y con guiones como separadores:

- ✅ `bolso-bandolera-cuero-camel.jpg`
- ✅ `botella-agua-aislante-negra-750ml.webp`
- ❌ `IMG_4821.JPG`
- ❌ `final_v2_FINAL (1).png`
- ❌ `bolso_bandolera_cuero_camel.jpg` (usa guiones, no guiones bajos: Google trata los guiones como separadores de palabras)

Para un producto con varias imágenes, mantén un patrón coherente para que los archivos se ordenen de forma lógica y sean fáciles de gestionar: `nombre-producto-principal.jpg`, `nombre-producto-lateral.jpg`, `nombre-producto-detalle.jpg`, `nombre-producto-lifestyle.jpg`. Esta coherencia compensa cuando más adelante estés actualizando 200 SKUs. Para una visión completa de cómo construir un conjunto de imágenes, consulta nuestra [guía de imágenes de producto para Shopify](shopify-product-image-guide.md).

## Comprime para ganar velocidad (y mejorar los Core Web Vitals)

Las imágenes suelen representar entre el 60 y el 80% del peso de una página, por lo que ahí es donde se gana o se pierde la velocidad. Los Core Web Vitals de Google, especialmente el Largest Contentful Paint (LCP), que casi siempre corresponde a tu imagen de producto principal, afectan directamente tanto al posicionamiento como a la conversión.

Objetivos a los que apuntar:

| Factor | Objetivo | Por qué importa |
|---|---|---|
| Tamaño de archivo por imagen | Por debajo de ~200KB siempre que sea posible | Menor carga útil, LCP más rápido |
| Formato | WebP (o JPEG de alta calidad) | WebP es un ~25–35% más pequeño que JPEG |
| Dimensiones al subir | ~2048px en el lado más largo | Lo suficientemente grande para zoom, sin ser excesivo |
| Calidad JPEG | 80–85% | Visualmente sin pérdida perceptible, archivos mucho más pequeños |

Shopify ya sirve WebP responsivo y convertido automáticamente a través de su CDN, pero eso no te salva de subir una foto de 5MB tomada con el móvil: el archivo de origen sigue necesitando ser razonable. Comprime antes de subir y acumulas los ahorros.

La trampa es comprimir en exceso hasta que los bordes se pixelen y los fondos blancos se vuelven grises: la calidad es tu marca. Explicamos cómo encontrar ese equilibrio en [comprimir imágenes de Shopify sin perder calidad](compress-shopify-images-without-losing-quality.md), y las dimensiones de partida correctas en nuestra guía de [tamaños y dimensiones de imágenes de producto en Shopify](shopify-product-image-size-and-dimensions.md).

## Carga diferida y precarga de las imágenes correctas

El orden de carga es tan importante como el tamaño del archivo. Dos cambios hacen la mayor parte del trabajo:

- **Aplica carga diferida a las imágenes fuera del área visible.** Las imágenes a las que el comprador todavía no ha llegado con el scroll no deberían bloquear el renderizado inicial. La mayoría de los temas modernos de Shopify ya añaden `loading="lazy"` a las imágenes de galería y colección: comprueba que el tuyo también lo haga.
- **NO apliques carga diferida a tu imagen LCP.** La imagen de producto principal (o el banner hero) debe cargarse de inmediato, idealmente con un hint `<link rel="preload">` o con `fetchpriority="high"`. Aplicar carga diferida a tu imagen más importante es una penalización de velocidad que te inflinges tú mismo.

El principio es este: carga de forma inmediata la única imagen por encima del pliegue que define la página y aplica carga diferida a todo lo demás. Si usas un tema reciente, en la mayoría de los casos solo necesitas verificar estos valores predeterminados en lugar de editar el código Liquid a mano.

## De dónde vienen las imágenes

Todo lo anterior asume que ya tienes imágenes limpias, coherentes y bien tomadas para optimizar. Ese es el verdadero cuello de botella para la mayoría de las tiendas: nombrar los archivos y escribir el texto alt es sencillo una vez que las fotos son buenas.

[HedaAI](https://hedaai.com/) transforma tus fotos de producto existentes en un conjunto completo de 12 imágenes para e-commerce: 8 fotos principales y de galería más 4 banners estilo A+, junto con el texto del listing, sin necesidad de estudio fotográfico. Con una sola foto es suficiente; los múltiples ángulos dan mejores resultados. Destaca especialmente en las imágenes que más importan para el SEO y la conversión en Shopify: fotos principales con fondo blanco puro (tu imagen LCP), escenas de estilo de vida e infografías.

Son **$1.00 por producto** y las cuentas nuevas reciben **hasta 2 USD en créditos gratuitos**, lo que equivale a unos dos productos sin coste, para que puedas probarlo con un listing real. Una prueba gratuita te da una vista previa con marca de agua; tu primer pago elimina las marcas de agua y desbloquea las descargas en HD a 2K. Genera el conjunto, renombra cada archivo con tu patrón de palabras clave antes de subirlo, escribe el texto alt con la fórmula anterior y tus imágenes estarán optimizadas de píxel a metadatos. Consulta ejemplos reales de antes y después en nuestra [página de ejemplos](https://hedaai.com/examples), explora lo que incluye en la página de soluciones para Shopify o revisa los [precios](https://hedaai.com/).

## Conclusión

El SEO de imágenes en Shopify no es una sola configuración: es una lista de verificación corta que aplicas en cada producto: texto alt descriptivo con la fórmula, nombres de archivo con palabras clave definidos antes de subir, archivos comprimidos por debajo de ~200KB y carga diferida en todas partes excepto en tu imagen LCP. Nada lleva mucho tiempo una vez que se convierte en un hábito y, en conjunto, genera tráfico desde Google Imágenes, protege tus Core Web Vitals y crea páginas que cargan rápido y venden. Empieza con tus productos más vendidos y ve bajando.

## Frequently asked questions

### ¿Qué debe incluir el texto alternativo de una imagen de producto en Shopify?

Describe el producto tal como lo buscaría un comprador: marca, tipo de producto, atributo principal y contexto. Por ejemplo: 'botella de agua de acero inoxidable negro mate, 750ml'. Mantenlo por debajo de unos 125 caracteres y omite frases como 'imagen de'.

### ¿Afectan los nombres de archivo al SEO de Shopify?

Sí. Los nombres de archivo descriptivos con guiones, como 'bolso-bandolera-cuero-camel.jpg', dan contexto a Google y ayudan en Google Imágenes. Shopify conserva el nombre de archivo original, así que renombra los archivos antes de subirlos: no es fácil cambiarlos después.

### ¿Qué formato y tamaño de imagen debo usar en Shopify?

Sube WebP o JPEG de alta calidad, mantén cada imagen de producto por debajo de unos 200KB cuando sea posible y dimensiónala en torno a 2048px en el lado más largo. Shopify también sirve WebP responsivo de forma automática, pero empezar con un archivo comprimido mantiene las páginas rápidas.

### ¿Cómo puedo hacer que las imágenes de Shopify carguen más rápido?

Comprime antes de subir, aplica carga diferida a las imágenes fuera del área visible, precarga tu imagen de producto principal (el elemento LCP) y evita subir archivos de tamaño excesivo. Estos pasos mejoran directamente los Core Web Vitals.
