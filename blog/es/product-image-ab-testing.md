# Test A/B de Imágenes de Producto: Guía para Vendedores

[HedaAI Blog](README.md) · Optimización de fichas · 2026-08-31 · [Artículo original](https://hedaai.com/es/blog/product-image-ab-testing)

[English](../en/product-image-ab-testing.md) · [简体中文](../zh/product-image-ab-testing.md) · [Deutsch](../de/product-image-ab-testing.md) · **Español** · [Français](../fr/product-image-ab-testing.md) · [Italiano](../it/product-image-ab-testing.md) · [Nederlands](../nl/product-image-ab-testing.md) · [Português](../pt/product-image-ab-testing.md)

> En [HedaAI](https://hedaai.com/), el paquete estándar de 12 imágenes y textos cuesta 1 USD. Los nuevos usuarios que cumplan los requisitos reciben hasta 2 USD de saldo. El precio de un paquete personalizado depende de la cantidad de imágenes.

Muchos vendedores reescriben bullets durante semanas y nunca tocan la imagen que decide si alguien llega a leerlos. El **test A/B de imágenes de producto** es el experimento con más palanca de una ficha: la imagen principal es el único activo que afecta al ratio de clics en la búsqueda *y* a la conversión en la página.

Esta guía cubre qué probar primero, las tres formas prácticas de montar un test, cuánto tráfico necesitas de verdad y cómo leer el resultado sin engañarte.

## Por qué los tests de imagen ganan a los de copy

Quien escanea resultados de búsqueda decide en mucho menos de un segundo, sobre una miniatura. En ese momento no hay una sola palabra de tu texto que sea legible. Por eso las mayores mejoras medidas en marketplaces vienen de la imagen principal, y por eso conviene ser sistemático en lugar de cambiar fotos por intuición.

Se miden dos cosas, y pueden moverse en direcciones opuestas:

- **Ratio de clics (CTR)**: cuánta gente pulsa tu miniatura en la búsqueda
- **Ratio de conversión (CVR)**: cuántos de esos compran al llegar

Una imagen principal muy contrastada y con mucho zoom suele subir el CTR y bajar el CVR. Solo la combinación —unidades o ingresos por **sesión**, no por clic— te dice si has ganado dinero. Los principios que este playbook pone a prueba están en [imágenes de producto que convierten](product-images-that-convert.md).

## Qué probar, por orden de prioridad

| Prioridad | Test | Pregunta típica |
|---|---|---|
| 1 | Imagen principal | Solo producto sobre blanco vs. con pista de escala o contexto |
| 2 | Segunda imagen | Lifestyle vs. infografía en el primer deslizamiento |
| 3 | Orden de la galería | ¿Mover la foto de escala al puesto 3 reduce devoluciones? |
| 4 | Estilo de infografía | Muchos textos vs. un solo beneficio grande |
| 5 | Casting del lifestyle | Con modelo vs. solo producto; qué perfil |
| 6 | Fondo | Blanco puro vs. gris muy claro o degradado |

Prueba **una variable cada vez**. Si cambias el recorte, el fondo y la sombra a la vez, ganar no te enseña nada reutilizable en el siguiente SKU. El objetivo de un test es una lección repetible, no una foto con suerte.

Buenas hipótesis para empezar con la principal:

- Llenar más el encuadre (85% del marco vs. un producto pequeño flotando en blanco)
- Cambiar el ángulo: frontal vs. tres cuartos
- Añadir una pista de escala legítima donde la categoría lo permita
- Mostrar el producto con su envase vs. sin él
- Encabezar con el color más vendido en lugar del color "estrella"

## Tres formas de montar el test

### 1. Manage Your Experiments de Amazon

La herramienta A/B nativa de Amazon reparte a los compradores entre dos versiones de un elemento de la ficha e informa de la diferencia. Admite imagen principal, título, bullets, descripción y contenido A+.

- **Requisitos**: vendedores con marca registrada y tráfico suficiente en el ASIN
- **Duración**: normalmente entre ocho y diez semanas
- **Ventaja**: tráfico real del marketplace, compras reales, sin adivinar atribución
- **Límite**: no todos los ASIN califican y solo puedes tener un experimento por ASIN a la vez

Es la opción más limpia cuando calificas. Comprueba la elegibilidad en Seller Central antes de planificar un calendario alrededor.

### 2. Un split test en Shopify

En tu tienda controlas la página, así que tienes más opciones y más responsabilidad. Usa una app específica de test A/B que reparta el tráfico a nivel de tema o de ficha y mida pedidos, no un redireccionamiento casero. Dos reglas:

- Reparte **usuarios**, no sesiones, y mantén a cada usuario en una sola variante
- Mide **ingresos por visitante** como métrica principal; el añadir al carrito es un indicador auxiliar, no el objetivo

Si tu tienda tiene poco tráfico, no hagas tests en la web: pasarás dos meses midiendo ruido. Prueba con anuncios.

### 3. El test proxy con creatividades (el más rápido)

La señal más barata y rápida es lanzar ambas imágenes como creatividad en una campaña de social o shopping de pago, con todo lo demás idéntico. Consigues una lectura direccional en días en vez de meses, por el coste de un presupuesto pequeño.

- **Mide bien**: CTR y coste por clic; la conversión solo si hay volumen
- **Ojo**: la audiencia de anuncios no es la de búsqueda en marketplace, tómalo como pista fuerte, no como prueba
- **Mejor uso**: reducir tres imágenes candidatas a una, que luego pruebas en serio en la ficha

Para la parte creativa, mira [cómo hacer imágenes de producto para anuncios](product-images-for-ads.md).

## Cuánto tráfico necesitas

| Conversión base | Efecto a detectar | Sesiones por variante (aprox.) |
|---|---|---|
| 10% | +20% relativo | ~3.000 |
| 10% | +10% relativo | ~11.000 |
| 5% | +20% relativo | ~6.500 |
| 2% | +20% relativo | ~17.000 |

Cifras orientativas para un test estándar de dos variantes; el número exacto depende de tu varianza, pero la forma de la tabla es la lección: **los efectos pequeños necesitan mucho tráfico.** Si tu ficha recibe 200 sesiones semanales, no puedes detectar una mejora del 10%: prueba cambios grandes o usa el proxy con anuncios.

## Leer el resultado sin engañarte

- **No mires y pares.** Revisar a diario y detener el test en cuanto una variante va por delante es la forma más común de publicar la imagen perdedora. Fija la fecha de fin antes de empezar.
- **Compara periodos comparables.** Prime Day, Black Friday, un vídeo viral o una rotura de stock dominan cualquier efecto de imagen. Anota cualquier anomalía dentro de la ventana.
- **Juzga por ingresos por sesión** y revisa devoluciones un mes después. Una imagen que promete de más genera devoluciones que nunca aparecen en el test.
- **Un empate también es un resultado.** Significa que la imagen no es tu cuello de botella: pasa al precio, las reseñas o la oferta.
- **Anótalo.** Una línea por test: hipótesis, variantes, fechas, métrica, resultado. Tras diez tests tendrás reglas propias de tu categoría que valen más que cualquier artículo.

## Producir variantes lo bastante rápido para testear

La razón por la que la mayoría no prueba imágenes es el coste de producción. Repetir sesión de estudio por variante significa cientos de dólares y semanas de plazo por test, así que el segundo test nunca llega.

Con [HedaAI](https://hedaai.com/) subes una o varias fotos reales y obtienes un set completo de 12 imágenes de e-commerce —8 principales y de galería más 4 banners A+— en minutos, conservando la forma, el color y las etiquetas reales de tu producto. Eso te da varias candidatas legítimas a imagen principal desde la misma foto de origen, así que una variante cuesta un par de minutos en lugar de una jornada de rodaje. Las cuentas nuevas reciben hasta 2 USD en créditos gratis (unos dos productos gratis) y después cada producto cuesta $1.00; la primera generación es una vista previa con marca de agua, y tu primer pago elimina las marcas de agua y desbloquea las descargas en 2K HD. Mira la [página de ejemplos](https://hedaai.com/examples) y los precios.

Si el test te dice que la imagen actual es el problema, nuestra [checklist de auditoría de imágenes](why-your-amazon-listing-isnt-converting.md) es un buen sitio para encontrar la siguiente hipótesis.

## La conclusión

Prueba primero la imagen principal, cambia una variable cada vez, deja correr al menos dos semanas completas y juzga por ingresos por sesión en lugar de por clics. Usa la herramienta de experimentos de Amazon donde califiques, un split test con app en Shopify si tienes tráfico real, y las creatividades de anuncios como filtro rápido en el resto de casos. El valor que se acumula no es una foto ganadora, sino la lista de reglas que construyes sobre a qué responden tus compradores.

## Frequently asked questions

### ¿Qué debo probar primero en una ficha?

La imagen principal, siempre. Es el único activo que afecta al ratio de clics en la búsqueda y a la conversión en la página, así que es el que más mueve los ingresos totales. Después la segunda imagen, y luego el orden de la galería.

### ¿Cuánto tráfico necesito para fiarme de un test de imagen?

Como regla, apunta a varios cientos de conversiones por variante, o a varios miles de sesiones por variante en productos con conversión baja. Por debajo de eso, el ruido normal entre semanas es mayor que el efecto que intentas medir.

### ¿Cuánto debe durar un test A/B de imágenes?

Al menos dos semanas completas para que ambas variantes vean el mismo patrón de días laborables y fin de semana, y más si el tráfico es escaso. La herramienta de experimentos de Amazon suele correr entre ocho y diez semanas. Nunca pares un test antes de tiempo porque va ganando.

### ¿Puedo hacer test A/B sin el Registro de Marcas de Amazon?

Con la herramienta nativa no, porque exige registro de marca y suficiente tráfico. La alternativa práctica es probar las mismas dos imágenes como creatividad en Meta o TikTok, o hacer un antes y después limpio en la ficha manteniendo constantes el precio y la publicidad.

### ¿Más clics significa siempre más ingresos?

No. Una imagen llamativa puede subir los clics y bajar la conversión, o atraer compradores que devuelven. Juzga un test de imagen por unidades o ingresos por sesión, no solo por clics, y revisa la tasa de devoluciones un mes después.
