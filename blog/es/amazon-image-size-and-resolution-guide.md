# Guía de tamaño de imágenes en Amazon 2026: zoom desde 1600 px, objetivo 2000 px

[HedaAI Blog](README.md) · Amazon · 2026-03-19 · [Artículo original](https://hedaai.com/es/blog/amazon-image-size-and-resolution-guide)

[English](../en/amazon-image-size-and-resolution-guide.md) · [简体中文](../zh/amazon-image-size-and-resolution-guide.md) · [Deutsch](../de/amazon-image-size-and-resolution-guide.md) · **Español** · [Français](../fr/amazon-image-size-and-resolution-guide.md) · [Italiano](../it/amazon-image-size-and-resolution-guide.md) · [Nederlands](../nl/amazon-image-size-and-resolution-guide.md) · [Português](../pt/amazon-image-size-and-resolution-guide.md)

> En [HedaAI](https://hedaai.com/), el paquete estándar de 12 imágenes y textos cuesta 1 USD. Los nuevos usuarios que cumplan los requisitos reciben hasta 2 USD de saldo. El precio de un paquete personalizado depende de la cantidad de imágenes.

Si solo vas a recordar dos números sobre el **tamaño de imagen en Amazon**, que sean 1600 y 2000. Por debajo de 1600 píxeles en el lado más largo, Amazon no activa el zoom, y el zoom es una de las palancas de confianza más importantes que tienes. Sube a 2000 píxeles y superarás ese umbral con margen sin perder nitidez.

Esta guía te da las especificaciones exactas que Amazon aplica y recomienda: umbrales de resolución, dimensiones máximas, proporción y formatos de archivo aceptados, junto con los valores por defecto que mantienen tus imágenes nítidas, con zoom y de carga rápida.

## Los números que realmente importan

La mayoría de los consejos sobre "tamaño de imagen en Amazon" entierran los dos umbrales que determinan si tus fotos funcionan. Aquí van primero:

- **Mínimo 1600 px (lado más largo)** — el umbral para activar el zoom al pasar el cursor. Por debajo de este valor, los compradores no pueden examinar el detalle.
- **Objetivo 2000 px (lado más largo)** — supera el umbral de zoom con comodidad y se ve nítido en pantallas retina sin disparar el peso de la página.

Todo lo demás —dimensiones máximas, proporción, formato— son límites que debes respetar pero en los que raramente tendrás que pensar demasiado. Llega a 2000 px cuadrado en JPEG y habrás cumplido las normas y satisfecho al comprador al mismo tiempo.

## Tabla de especificaciones completa: tamaño, resolución y formato

Aquí tienes todo en un solo lugar. Estas especificaciones cubren las categorías de producto estándar; algunas categorías especializadas (ropa, libros, multimedia) tienen sus propias normas, así que confirma siempre en la guía de estilo de tu categoría.

| Especificación | Requisito / Recomendación |
|---|---|
| Mínimo (lado más largo) | 1000 px para subir; **1600 px para activar el zoom** |
| Recomendado (lado más largo) | **2000 px** para zoom nítido y pantallas retina |
| Máximo (lado más largo) | 10 000 px (límite estricto) |
| Proporción | 1:1 cuadrado recomendado para imagen principal y galería |
| Formato de archivo | **JPEG (.jpg) preferido**; también TIFF (.tif), PNG (.png), GIF (.gif) |
| Modo de color | sRGB o CMYK (usa sRGB para consistencia en pantalla) |
| Perfil de color | RGB 255, 255, 255 blanco para el fondo de la imagen principal |
| Nombre de archivo | Identificador de producto + extensión (p. ej. `B0XXXXXXXX.jpg`) |
| Tamaño de archivo | Mantén por debajo de ~10 MB; los archivos grandes ralentizan tu página |

### Por qué 1600 px es un límite estricto, no una sugerencia

El zoom es lo más cerca que un comprador puede estar de sostener tu producto. Cuando una imagen mide 1600 px o más, Amazon activa la lupa para que los compradores puedan inspeccionar costuras, puertos, texturas y etiquetas. Por debajo de 1600 px, esa lupa desaparece: el comprador se queda mirando una imagen estática pequeña y tiene muchas más probabilidades de abandonar o comprar a un competidor cuyas fotos sí se amplían.

### Por qué 2000 px es el objetivo más seguro

Si 1600 px es el suelo, ¿por qué subir a 2000? Por margen. Una imagen a 2000 px se mantiene perfectamente nítida dentro de la ventana de zoom y en pantallas de teléfono y portátil con alta densidad de píxeles, donde un archivo de 1600 px puede verse difuso. Los píxeles adicionales prácticamente no aumentan el tiempo de carga con una compresión razonable, y te preparan para el futuro a medida que las pantallas siguen siendo más densas.

## Proporción y encuadre

Amazon recomienda el formato **1:1 cuadrado** para la imagen principal y las de galería, y hay una razón práctica: la cuadrícula de búsqueda está diseñada para cuadrados. Sube una imagen vertical 3:4 o una horizontal 16:9 y Amazon la rellena con espacio en blanco para ajustarla a la miniatura cuadrada, lo que hace que tu producto se vea más pequeño que el de un competidor que ocupa el encuadre de lado a lado.

El formato cuadrado también encaja con la **regla del 85% de relleno** en la imagen principal: el producto debe ocupar al menos el 85% del encuadre. Un recorte cuadrado facilita alcanzar esa proporción de relleno de forma natural, en lugar de luchar contra los márgenes vacíos. Para profundizar en el encuadre y las reglas del fondo blanco, consulta nuestra guía sobre [las mejores prácticas para la imagen principal en Amazon](amazon-main-image-best-practices.md).

Los módulos de contenido A+ son la excepción: esos banners son anchos (estilo 16:9) y siguen sus propias reglas de dimensiones. Las desglosamos en la guía de [especificaciones de imágenes para el contenido A+ de Amazon](amazon-a-plus-content-image-specs.md).

## Formato de archivo y color: los pequeños detalles que dan problemas

El formato y el modo de color rara vez reciben atención hasta que los colores cambian o una subida falla. Las reglas rápidas:

- **Usa JPEG (.jpg)** para fotos de producto: es el formato preferido y ofrece la mejor relación calidad-tamaño. El PNG está bien, pero genera archivos más grandes; resérvalo para gráficos con bordes definidos o transparencia que aplanarás antes de subir.
- **Usa el modo de color sRGB.** Amazon acepta CMYK, pero los archivos CMYK pueden cambiar en pantalla porque los navegadores y los teléfonos renderizan sRGB. Exporta en sRGB y lo que ves es lo que verá el comprador.
- **Blanco puro significa blanco puro.** El fondo de la imagen principal debe ser RGB 255, 255, 255, no 'casi blanco'. Un fondo de estudio ligeramente grisáceo es la razón más común por la que una imagen principal parece poco profesional o recibe una advertencia.
- **Mantén los archivos en un tamaño razonable.** Existe un límite de 10 000 px, pero un JPEG a 2000 px de unos pocos megabytes carga rápido y amplía de forma limpia. Los archivos sobredimensionados solo ralentizan tu listing.

## Cómo cumplir estas especificaciones sin un estudio fotográfico

Conocer los números es la parte fácil. Producir ocho imágenes nítidas, del tamaño correcto y con fondo blanco para cada producto es el trabajo duro, especialmente si lanzas con frecuencia y una sesión de fotos consume días y presupuesto que preferirías invertir en otra cosa.

Aquí es donde la IA cambia el cálculo. Con [HedaAI](https://hedaai.com/), subes una foto real de tu producto (varios ángulos dan mejores resultados) y obtienes un conjunto completo de **12 imágenes para e-commerce** — 8 fotos principales y de galería más 4 imágenes de banner A+ — junto con el texto del listing. El resultado está diseñado según las especificaciones de Amazon: imágenes principales con fondo blanco puro, escenas de estilo de vida e infografías, todo generado en resolución HD que supera el umbral de zoom de 1600 px con margen. Sin estudio, sin equipo de iluminación, sin redimensionado manual.

El precio es **$1.00 por producto** y las cuentas nuevas reciben **hasta 2 USD en créditos gratuitos** — aproximadamente dos productos gratis — para probarlo. Una ejecución gratuita te da una vista previa con marca de agua para que puedas valorar la calidad antes de pagar; tu primer pago elimina las marcas de agua y desbloquea las descargas en 2K HD. Consulta los resultados reales en la [página de ejemplos](https://hedaai.com/examples) o revisa los [detalles de precios](https://hedaai.com/) antes de procesar tu primer producto.

Un flujo de trabajo limpio:

- Haz 1–3 fotos honestas con buena luz natural
- Genera tu conjunto de imágenes y elige la mejor imagen principal
- Confirma que es cuadrada, a 2000 px, con fondo blanco y relleno al 85%
- Súbela — y reutiliza las fotos de estilo de vida en tu listing de Amazon y otros canales

## Conclusión

El tamaño de imagen en Amazon se reduce a dos números y algunas restricciones: alcanza **2000 px en el lado más largo** para superar el **umbral de zoom de 1600 px**, mantenlo **cuadrado**, exporta en **JPEG con sRGB** sobre un **fondo blanco puro** para la imagen principal y no superes el límite de 10 000 px. Consigue eso y el zoom se activa, tu producto llena la cuadrícula y los compradores obtienen el detalle de primer plano que genera confianza: la mecánica silenciosa detrás de un listing que convierte. Ya que estás, asegúrate de rellenar todos los espacios disponibles: aquí te explicamos [cuántas imágenes necesita un listing de Amazon](how-many-images-for-an-amazon-listing.md).

## Frequently asked questions

### ¿Cuál es el tamaño de imagen óptimo para Amazon?

Sube imágenes a 2000 px en el lado más largo. Supera con margen el umbral de zoom de 1600 px y ofrece a los compradores un detalle nítido al ampliar, que es una de las señales de confianza más potentes de un listing.

### ¿En qué consiste la regla de los 1600 px de Amazon?

Amazon solo activa el zoom al pasar el cursor cuando la imagen mide al menos 1600 px en su lado más largo. Por debajo de 1600 px, los compradores no pueden ampliar para examinar el detalle, y los listings sin zoom convierten sistemáticamente peor.

### ¿Cuál es el tamaño máximo de imagen que permite Amazon?

Amazon limita las imágenes a 10 000 px en el lado más largo. En la práctica, nadie necesita tanto: 2000 px es el punto óptimo entre calidad, zoom y carga rápida de página.

### ¿Qué proporción deben tener las imágenes en Amazon?

Amazon recomienda el formato cuadrado 1:1 para la imagen principal y las de galería. El encuadre cuadrado rellena la cuadrícula de miniaturas de forma limpia; las imágenes con otra proporción aparecen con franjas blancas y se ven más pequeñas en los resultados de búsqueda.

### ¿Qué formato de archivo prefiere Amazon?

JPEG (.jpg) es el formato preferido y el más adecuado para fotografías. Amazon también acepta TIFF, PNG y GIF, en modo de color sRGB o CMYK. Usa sRGB para mantener los colores consistentes en todas las pantallas.
