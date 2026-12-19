# Tamaños de Imagen de Producto por Marketplace (2026)

[HedaAI Blog](README.md) · Guías · 2026-08-27 · [Artículo original](https://hedaai.com/es/blog/product-image-sizes-by-marketplace)

[English](../en/product-image-sizes-by-marketplace.md) · [简体中文](../zh/product-image-sizes-by-marketplace.md) · [Deutsch](../de/product-image-sizes-by-marketplace.md) · **Español** · [Français](../fr/product-image-sizes-by-marketplace.md) · [Italiano](../it/product-image-sizes-by-marketplace.md) · [Nederlands](../nl/product-image-sizes-by-marketplace.md) · [Português](../pt/product-image-sizes-by-marketplace.md)

> En [HedaAI](https://hedaai.com/), el paquete estándar de 12 imágenes y textos cuesta 1 USD. Los nuevos usuarios que cumplan los requisitos reciben hasta 2 USD de saldo. El precio de un paquete personalizado depende de la cantidad de imágenes.

Cada marketplace quiere un archivo ligeramente distinto, y la diferencia entre "aceptado" y "rechazado" suele ser de 200 píxeles. Esta guía es la chuleta de **tamaños de imagen de producto** que tenemos abierta cuando lanzamos un catálogo en varios canales: una fila por plataforma, más el archivo máster único que los alimenta a todos.

La versión corta: fotografía y guarda un **máster cuadrado de 2000 x 2000 px en sRGB** por toma, y exporta hacia abajo según el canal. Nunca reescales hacia arriba, nunca edites una exportación: vuelve siempre al máster.

## La respuesta que vale para casi todo

Si solo recuerdas una cosa:

| Ajuste | Valor | Por qué |
|---|---|---|
| Proporción | 1:1 cuadrado | Llena las cuadrículas sin recortes |
| Resolución | 2000 x 2000 px | Cumple o supera todas las recomendaciones |
| Color | sRGB | El estándar web; CMYK cambia el color al subir |
| Formato | JPEG (PNG si necesitas transparencia) | Aceptado en todas partes, archivos ligeros |
| Calidad | 80–90 | Visualmente sin pérdidas, la mitad de peso que 100 |
| Fondo | Blanco puro para la principal | Pasa la revisión en todos lados; valor seguro |

Ese único archivo cumple en Amazon, Shopify, eBay, Etsy, Walmart, Temu, TikTok Shop y Google Shopping. Lo que viene es el detalle por plataforma que necesitas cuando una categoría o un límite te aprieta.

## La chuleta

| Plataforma | Proporción | Mínimo | Recomendado | Máximo / peso | Fondo de la principal |
|---|---|---|---|---|---|
| Amazon | 1:1 (flexible) | 500 px lado largo | 1600–2000 px lado largo | 10000 px | Blanco puro (RGB 255, 255, 255) |
| Shopify | 1:1 | — | 2048 x 2048 px | 4472 x 4472 px, 20 MB | El que quieras; el blanco convierte |
| eBay | 1:1 | 500 px lado largo | 1600 px lado largo | 12 MB | Blanco o muy claro |
| Etsy | 1:1 (también se ve 4:3) | 1000 px | 2000 px lado corto | ~1 MB por archivo | Ambientado o blanco |
| Walmart | 1:1 | 1000 x 1000 px | 2000 x 2000 px | 5 MB | Blanco puro |
| Temu | 1:1 | 800 x 800 px | 1340 x 1340 px+ | — | Blanco o claro limpio |
| TikTok Shop | 1:1 | 600 x 600 px | 800 x 800 px+ | 5 MB | Blanco limpio o claro |
| Google Shopping | 1:1 preferido | 100 x 100 px (250 px moda) | 800 x 800 px+ | 16 MB | Blanco, sin texto promocional |

Las plataformas revisan estas especificaciones y hay excepciones por categoría (moda, medios, joyería y mercancías peligrosas suelen diferir). Antes de cualquier carga masiva, la documentación de vendedor manda.

### Amazon

1600 px en el lado más largo es el número que importa: activa el zoom, y el zoom se correlaciona con la conversión. La imagen principal también necesita fondo blanco puro con el producto ocupando en torno al 85% del encuadre. Reglas completas en [requisitos de imágenes de Amazon](amazon-product-image-requirements.md) y la [guía de tamaño y resolución de imágenes de Amazon](amazon-image-size-and-resolution-guide.md).

### Shopify

Shopify es la más permisiva del grupo, y por eso mismo las tiendas acaban descoordinadas. Elige una proporción para todo el catálogo y mantenla: las proporciones desiguales hacen que una página de colección parezca aficionada antes de que nadie lea una palabra. Mira la guía de [tamaños y dimensiones de imagen en Shopify](shopify-product-image-size-and-dimensions.md).

### eBay, Etsy y Walmart

El mínimo de 500 px de eBay es un suelo, no un objetivo: 1600 px activa el zoom y es lo que espera el comprador. Etsy es la rara del grupo con un tope de **peso** cercano a 1 MB, así que comprime con cuidado en lugar de reducir dimensiones. Walmart es la más estricta con la principal: mínimo 1000 px, blanco puro, solo producto. Detalles en [requisitos de fotos de eBay](ebay-listing-photo-requirements.md), [consejos de fotos para Etsy](etsy-product-photo-tips.md) y [requisitos de imágenes de Walmart Marketplace](walmart-marketplace-image-requirements.md).

## Tamaños para anuncios y redes

Tus creatividades salen del mismo máster, recortadas, nunca estiradas.

| Ubicación | Proporción | Tamaño |
|---|---|---|
| Feed de Meta | 1:1 | 1080 x 1080 px |
| Stories y Reels de Meta / TikTok | 9:16 | 1080 x 1920 px |
| Instagram vertical | 4:5 | 1080 x 1350 px |
| Pinterest | 2:3 | 1000 x 1500 px |
| Google Shopping | 1:1 | 800 x 800 px+ |

Fotografía con aire alrededor para que un máster cuadrado sobreviva a un recorte 9:16. Si tu producto ya ocupa el 90% del cuadrado, el recorte vertical lo parte por la mitad. Nuestra guía sobre [reutilizar una foto de producto en todos los canales](repurpose-product-photos-across-channels.md) explica el orden de recorte.

## Formato y compresión

- **JPEG**: el estándar para fotografía. Calidad 80–90 es visualmente idéntica a una fracción del peso.
- **PNG**: solo cuando necesitas transparencia real (logos, superposiciones). Una foto en PNG pesa muchísimo sin motivo.
- **WebP / AVIF**: excelentes en tu tienda, desiguales en marketplaces. Para subir, quédate con JPEG.
- **Nunca reguardes un JPEG una y otra vez.** Cada guardado recomprime y añade artefactos. Edita el máster y exporta una vez.

En tu propia tienda, los archivos enormes son un coste real de conversión: mira [cómo comprimir imágenes de Shopify sin perder calidad](compress-shopify-images-without-losing-quality.md).

## Un flujo de trabajo con máster que escala

1. Fotografía o genera a **2000 x 2000 px** cuadrado, sRGB.
2. Guarda los másteres en una carpeta por SKU, con nombres tipo `sku-shot-01.jpg`: los nombres descriptivos ayudan al SEO de imágenes.
3. Exporta por canal desde el máster; nunca desde otra exportación.
4. Comprime al exportar, no antes.
5. Cuando una plataforma cambie sus especificaciones, relanza la exportación completa: un comando, no una sesión de fotos.

## Obtener todos los tamaños de una sola foto

La razón por la que la mayoría acaba con imágenes descoordinadas, reescaladas o rechazadas es simple: solo tienen las fotos que mandó el proveedor. Todo lo demás es un apaño.

Con [HedaAI](https://hedaai.com/) subes una o varias fotos reales y obtienes un set completo de 12 imágenes de e-commerce —8 principales y de galería más 4 banners A+— generadas en alta resolución y conservando la forma, el color y las etiquetas reales de tu producto. Salen cuadradas y listas para el marketplace, así que el mismo set alimenta Amazon, Shopify, eBay, Temu y TikTok Shop sin repetir fotos. Las cuentas nuevas reciben hasta 2 USD en créditos gratis (unos dos productos gratis) y después cada producto cuesta $1.00; la primera generación es una vista previa con marca de agua, y tu primer pago elimina las marcas de agua y desbloquea las descargas en 2K HD. Mira la [página de ejemplos](https://hedaai.com/examples) y los precios.

## La conclusión

Deja de memorizar píxeles plataforma por plataforma. Guarda un máster cuadrado de 2000 px en sRGB por toma, exporta hacia abajo según el canal, comprime al exportar y vigila las dos especificaciones que de verdad se hacen cumplir: la resolución mínima y el fondo de la imagen principal. Hazlo bien una vez y cada nuevo marketplace pasa a ser una exportación de cinco minutos en lugar de una sesión de fotos.

## Frequently asked questions

### ¿Cuál es el mejor tamaño de imagen de producto para todo?

Un cuadrado de 2000 x 2000 px en sRGB guardado como JPEG con calidad 80–90. Cumple o supera el tamaño recomendado en todos los grandes marketplaces, se reduce sin perder nitidez y deja margen para recortar a otras proporciones sin reescalar.

### ¿Las imágenes de producto deben ser cuadradas o verticales?

Cuadradas 1:1 para los marketplaces: Amazon, Temu, TikTok Shop, Walmart y la mayoría de temas de Shopify muestran cuadrículas cuadradas. Deja los verticales 4:5 o 9:16 para redes y anuncios, exportados desde el mismo máster cuadrado.

### ¿El tamaño de imagen afecta al SEO y a la velocidad de la página?

Sí, pero resolución y peso del archivo son cosas distintas. Sube una imagen de alta resolución para que funcione el zoom y deja que el CDN de la plataforma sirva versiones reducidas. En tu propia tienda, comprime y usa formatos modernos para que las imágenes no ralenticen la página.

### ¿1600 px es suficiente para Amazon?

1600 px en el lado más largo es el umbral que activa el zoom de Amazon, así que es el mínimo práctico. 2000 px es el objetivo cómodo y da un zoom más nítido en pantallas de alta densidad.

### ¿Puedo reescalar una foto pequeña del proveedor para llegar al mínimo?

Técnicamente sí, pero tanto los revisores como los compradores lo notan. Los archivos reescalados se ven blandos y pixelados al ampliar, y eso se lee como baja calidad. Es mejor volver a fotografiar el producto o regenerar la imagen a resolución completa.
