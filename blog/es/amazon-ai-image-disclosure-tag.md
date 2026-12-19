# Etiqueta de IA en Imágenes de Amazon: Qué Hacer Ya

[HedaAI Blog](README.md) · Amazon · 2026-08-23 · [Artículo original](https://hedaai.com/es/blog/amazon-ai-image-disclosure-tag)

[English](../en/amazon-ai-image-disclosure-tag.md) · [简体中文](../zh/amazon-ai-image-disclosure-tag.md) · [Deutsch](../de/amazon-ai-image-disclosure-tag.md) · **Español** · [Français](../fr/amazon-ai-image-disclosure-tag.md) · [Italiano](../it/amazon-ai-image-disclosure-tag.md) · [Nederlands](../nl/amazon-ai-image-disclosure-tag.md) · [Português](../pt/amazon-ai-image-disclosure-tag.md)

> En [HedaAI](https://hedaai.com/), el paquete estándar de 12 imágenes y textos cuesta 1 USD. Los nuevos usuarios que cumplan los requisitos reciben hasta 2 USD de saldo. El precio de un paquete personalizado depende de la cantidad de imágenes.

El **22 de julio de 2026**, Amazon pidió a los vendedores identificar el material de producto que contiene personas fotorrealistas generadas íntegramente por IA. La norma está en los [requisitos oficiales de imágenes de producto](https://sellercentral.amazon.com/help/hub/reference/G1881) de Amazon (requiere acceso a Seller Central). El mecanismo es una palabra clave en los metadatos —`contains-synthetic-performer`— escrita en la imagen antes de subirla.

Si usas modelos generados por IA en tus imágenes de listado, esto te afecta ya. Hemos creado una **[herramienta gratuita de etiquetado en lote](https://hedaai.com/free-tools/contains-synthetic-performer)** que escribe la palabra clave y la verifica, íntegramente en tu navegador, sin registro y sin subir nada.

> **Sobre este artículo.** Está elaborado a partir de los [requisitos de imágenes de producto](https://sellercentral.amazon.com/help/hub/reference/G1881) de Amazon en Seller Central, del texto de la New York General Business Law § 396-b (S.8420-A / A.8887-B) y de nuestras propias pruebas sobre cómo se comporta la etiqueta en flujos de trabajo reales. Las referencias legislativas y las fechas se citan para que puedas comprobarlas. No es asesoramiento legal: la página de Amazon es la autoridad y las políticas pueden cambiar.

## La norma en un párrafo

Antes de subir una imagen que contenga un ser humano fotorrealista creado íntegramente por IA, usa un editor de metadatos compatible con IPTC para añadir la palabra clave `contains-synthetic-performer` a los **metadatos XMP** de la imagen, en el campo **`dc:subject`**. En palabras de Amazon: "If you include this metadata, Amazon will add a disclosure to inform audiences that the image includes AI-generated people, where applicable."

La página oficial cubre las **imágenes de producto**; la cobertura de prensa del anuncio informó de que el contenido A+ también entra en el alcance, así que trata igual a las personas generadas por IA en banners A+. Amazon publica además un artículo de ayuda específico, *How to tag media that contains an AI-generated person*, enlazado desde la guía de imágenes.

## Qué lo activa y qué no

Aquí es donde la mayoría se equivoca en ambas direcciones. La prueba no es "¿he usado IA?" ni "¿aparece una persona?".

| Tu imagen | ¿Etiquetar? |
|---|---|
| Un modelo generado por IA usando o llevando tu producto | **Sí** |
| Una persona generada por IA al fondo de una escena de estilo de vida | **Sí** |
| Contenido A+ o un banner con una persona generada por IA | **Sí** |
| Una foto real de una persona real, aunque esté muy retocada con IA | No |
| Un modelo real cuyo fondo fue sustituido con IA | No |
| Imágenes solo de producto, sin personas | No |
| Dibujos, ilustraciones, mascotas estilizadas | No |
| Personajes de películas, videojuegos u obras similares | No |

La línea es **fotorrealista + totalmente sintético + no es una persona real reconocible**. La ley de Nueva York define al intérprete sintético como un activo digital creado, reproducido o modificado por ordenador mediante IA generativa o un algoritmo, con la intención de dar la impresión de una interpretación humana por alguien que no es una persona identificable.

## Por qué existe la ley

Amazon no se lo inventó por su cuenta. La ley de divulgación de intérpretes sintéticos de Nueva York (**General Business Law § 396-b**, de los proyectos S.8420-A / A.8887-B) entró en vigor el **9 de junio de 2026**. Exige divulgación cuando un intérprete sintético sustituye a una persona real en publicidad comercial. Las sanciones son de **1.000 dólares por la primera infracción y 5.000 por las siguientes**, con un plazo breve para subsanar. El requisito de metadatos de Amazon es la forma en que un marketplace aplica esa ley a millones de listados.

## Tres formas de añadir la etiqueta

### 1. Una herramienta en lote (la más rápida)

Arrastra tus imágenes a nuestra **[herramienta gratuita de etiquetado](https://hedaai.com/free-tools/contains-synthetic-performer)**. Escribe la palabra clave en XMP `dc:subject`, la refleja en el campo "Etiquetas" de Windows para que puedas comprobarla en el Explorador y después vuelve a leer cada archivo de salida para confirmar que la palabra clave realmente quedó grabada. Todo se ejecuta localmente en tu navegador: las imágenes no salen de tu dispositivo. Además convierte WebP a JPG, porque Amazon no acepta WebP.

### 2. ExifTool (la más precisa)

```
exiftool -xmp:dc:subject+=contains-synthetic-performer image.jpg
```

El `+=` añade en lugar de reemplazar, así que las palabras clave existentes sobreviven. Ejecútalo sobre una carpeta para procesar un lote.

### 3. El sistema operativo (la menos fiable)

En Windows, clic derecho en el archivo → Propiedades → Detalles → escribe la palabra clave en **Etiquetas**. En macOS, abre la imagen en Vista Previa → Herramientas → Mostrar inspector → Palabras clave.

Ambas funcionan, pero ninguna escribe XMP estándar de forma consistente entre formatos, así que **verifica siempre después** en lugar de darlo por hecho.

## La parte que casi todos se saltan: etiquetar al final, verificar al final

Los metadatos son frágiles. Entre el momento en que etiquetas un archivo y el momento en que llega a Amazon, suele pasar por varios pasos: retoque, compresión, redimensionado, conversión de formato, una biblioteca de recursos, un portal de agencia. **Muchos de ellos eliminan los metadatos al exportar.**

Una regla útil salida de nuestras pruebas:

- **Elimina la etiqueta:** cualquier recodificación —herramientas de compresión, exportaciones "guardar para web", redimensionado, conversión de formato, la mayoría de apps sociales y de mensajería
- **Conserva la etiqueta:** copiar el archivo, comprimirlo en ZIP, enviarlo como adjunto, subirlo tal cual

Así que el orden importa:

1. Termina la imagen por completo: todo el retoque, redimensionado, recorte y conversión de formato
2. **Después** escribe la etiqueta
3. Verifica justo antes de subir
4. Guarda el archivo verificado como el máster desde el que subes

Si solo recuerdas una cosa de este artículo: **etiquetar no es un paso que se hace una vez al principio. Es lo último que haces antes de subir.**

## Cómo verificar

La comprobación estricta:

```
exiftool -xmp:dc:subject image.jpg
```

La salida debe contener `contains-synthetic-performer`. En Windows también puedes hacer clic derecho → Propiedades → Detalles y mirar la fila **Etiquetas**, aunque que aparezca ahí depende de tu versión de Windows y de los códecs instalados. **Amazon lee el XMP**, así que fíate más de ExifTool que del Explorador.

Nuestra herramienta gratuita hace esta comprobación por ti automáticamente: tras escribir cada archivo, vuelve a leer el XMP de la salida y solo informa de éxito cuando la palabra clave está confirmada en disco.

## Dos trampas relacionadas, ya que estás

**WebP no se acepta.** Los formatos admitidos por Amazon son JPEG (recomendado), TIFF, PNG y GIF no animado. WebP no está en la lista, así que si tu herramienta de IA exporta WebP, conviértelo a JPG: un WebP etiquetado sigue siendo una subida rechazada.

**Comprueba las dimensiones a la vez.** La especificación de Amazon es de **500 a 10.000 píxeles en el lado más largo**, y JPEG es el formato recomendado. Ya que vas a tocar todas las imágenes, es un momento barato para detectar las que se salen de ese rango. Reescalar hacia arriba solo añade desenfoque: reexporta desde el original.

## Si generas imágenes con HedaAI

Las imágenes creadas con un modelo de IA del elenco integrado reciben la etiqueta de divulgación **escrita automáticamente al descargarlas**, específicamente en el momento de la descarga, después de la marca de agua y el escalado, para que nada del proceso pueda eliminarla después. Las imágenes solo de producto, sin personas, nunca se etiquetan, y puedes desactivar el comportamiento en los ajustes de tu cuenta si etiquetas con tu propio flujo de trabajo.

## Una lista de cinco pasos

1. Averigua cuáles de tus listados activos usan personas generadas por IA
2. Arregla el origen: haz que etiquetar sea el último paso de tu flujo de imágenes, no el primero
3. Etiqueta en lote las imágenes que vas a subir
4. Verifica cada una justo antes de subir: no des por hecho que la etiqueta sobrevivió
5. Vuelve a subir los listados existentes que quieras cubrir; editar en local no cambia nada en Amazon

## Frequently asked questions

### ¿Qué exige exactamente Amazon?

La palabra clave contains-synthetic-performer escrita en los metadatos XMP de la imagen, en el campo dc:subject, antes de subirla. Amazon lee ese campo y muestra un aviso en el listado cuando corresponde.

### ¿Qué imágenes necesitan la etiqueta?

Solo las que contienen una persona fotorrealista generada íntegramente por IA y que no se basa en un humano real. Aplica a imagen principal, secundarias y contenido A+. La fotografía real (incluidas personas reales retocadas con IA), las imágenes sin personas, los dibujos e ilustraciones y los personajes de películas o videojuegos no la necesitan.

### ¿Afecta a listados que publiqué antes del anuncio?

La instrucción de Amazon se refiere al material que subes. Editar un archivo en tu ordenador no cambia nada en un listado activo: la etiqueta solo llega a Amazon mediante una subida. Si quieres cubrir listados existentes, tienes que volver a subir los archivos etiquetados.

### ¿Sobrevive la etiqueta a mi flujo de trabajo habitual?

A menudo no. La compresión, el redimensionado, la conversión de formato y muchos editores eliminan los metadatos al exportar. Copiar, comprimir en ZIP y enviar como adjunto sí los conservan. Por eso conviene etiquetar al final y verificar justo antes de subir.

### ¿Qué pasa si no etiqueto una imagen que lo requería?

La ley de fondo es la New York General Business Law § 396-b, con una multa de 1.000 dólares por la primera infracción y 5.000 por las siguientes, con un plazo breve para subsanar. La aplicación por parte de Amazon es un asunto aparte de política del marketplace.

### ¿Tengo que hacerlo a mano en cada imagen?

No. HedaAI tiene una herramienta gratuita en el navegador que etiqueta en lote y verifica cada archivo, y las imágenes generadas en HedaAI con un modelo de IA reciben la etiqueta automáticamente al descargarlas.
