# Shopify productafbeelding afmeting en resolutie (2026)

[HedaAI Blog](README.md) · Shopify · 2026-04-15 · [Origineel artikel](https://hedaai.com/nl/blog/shopify-product-image-size-and-dimensions)

[English](../en/shopify-product-image-size-and-dimensions.md) · [简体中文](../zh/shopify-product-image-size-and-dimensions.md) · [Deutsch](../de/shopify-product-image-size-and-dimensions.md) · [Español](../es/shopify-product-image-size-and-dimensions.md) · [Français](../fr/shopify-product-image-size-and-dimensions.md) · [Italiano](../it/shopify-product-image-size-and-dimensions.md) · **Nederlands** · [Português](../pt/shopify-product-image-size-and-dimensions.md)

> Bij [HedaAI](https://hedaai.com/) kost de standaardset van 12 afbeeldingen met tekst 1 USD. Nieuwe gebruikers die aan de voorwaarden voldoen krijgen tot 2 USD tegoed. De prijs van een aangepaste set hangt af van het aantal beelden.

Als je scherpe, consistente productfoto's wilt op je hele webshop, dan maakt de **Shopify productafbeelding afmeting** die je uploadt meer uit dan vrijwel elke thema-instelling. Upload je te klein, dan zien afbeeldingen er wazig uit op moderne schermen; upload je gemengde vormen, dan word je collectiepagina een rommelig grid van bijgesneden foto's. Zorg één keer dat de resolutie, verhouding en het formaat kloppen, en elke productpagina, collectie en thumbnail valt automatisch op zijn plek.

Deze gids behandelt de exacte pixelafmetingen die Shopify ondersteunt, de beeldverhouding om op te standaardiseren, regels voor bestandsgrootte en -formaat, en hoe thema's je foto's bijsnijden — zodat je één keer uploadt en nooit meer met het grid hoeft te worstelen.

## Het korte antwoord: upload 2048 x 2048 px vierkanten

Als je maar één ding onthoudt: **upload vierkante afbeeldingen van 2048 x 2048 px**. Die ene regel lost de meeste Shopify-afbeeldingsproblemen op voordat ze beginnen.

Waarom 2048 px werkt:

- Het is scherp op high-DPI ('retina') laptops en telefoons, waarbij een afbeelding van 1024 px er wazig uit zou zien.
- Het is groot genoeg dat Shopify's ingebouwde zoom en lightbox échte details kunnen tonen.
- Het is klein genoeg dat, na Shopify's automatische compressie, je pagina's snel blijven.

Shopify accepteert zonder problemen veel grotere bestanden, maar groter is na een bepaald punt niet beter — het vertraagt je webshop alleen maar. 2048 px is het ideale midden tussen scherpte en paginasnelheid voor de overgrote meerderheid van webshops.

Als je producten echt extreme detail vereisen — sieraden, horloges, stofstructuur — kun je gaan tot 2500-3000 px zodat de zoomfunctie meer onthult. Maar voor al het andere voegt meer dan 2048 px alleen paginagewicht toe zonder zichtbaar resultaat. Weersta de neiging om je ruwe camerabestanden van 6000 px rechtstreeks in Shopify te uploaden; verklein ze eerst.

## Shopify afbeeldingsspecificaties in één oogopslag

Shopify's harde limieten zijn ruim, maar de *aanbevolen* doelwaarden zijn wat je daadwerkelijk zou moeten uploaden. Hier zijn beide:

| Specificatie | Shopify-limiet | Wat te uploaden |
|---|---|---|
| Maximale resolutie | 4472 x 4472 px (20 megapixels) | 2048 x 2048 px |
| Maximale bestandsgrootte | 20 MB | Onder 1-2 MB na export |
| Aanbevolen verhouding | Vrij (thema bepaalt) | 1:1 vierkant (kies één en houd dat aan) |
| Geaccepteerd formaat | JPEG, PNG, GIF, WebP, HEIC | Kwalitatief goede JPEG (of PNG voor transparantie) |
| Geleverd formaat | Automatisch WebP / AVIF voor ondersteunde browsers | Laat Shopify converteren |
| Kleurmodus | RGB | sRGB |

Een paar opmerkingen die mensen vaak verrassen:

- Het plafond van 4472 px is een *limiet*, geen doel. Bestanden van 4472 px uploaden verspilt alleen maar bandbreedte — je thema toont afbeeldingen zelden breder dan ~1200-1500 CSS-pixels.
- PNG is voor logo's en producten die een transparante achtergrond nodig hebben. Voor gewone foto's op een witte achtergrond is JPEG kleiner en ziet het er identiek uit.
- HEIC (het standaard iPhone-formaat) uploadt prima, maar eerst exporteren naar JPEG voorkomt verrassingen.

## Beeldverhouding: kies één en wijk er nooit van af

De meest voorkomende klacht over Shopify-afbeeldingen — 'mijn foto's zien er bijgesneden uit' — is vrijwel altijd een beeldverhoudingsprobleem, geen afmetingsprobleem.

### Waarom consistentie belangrijker is dan de verhouding zelf

Shopify-thema's tonen productafbeeldingen in een vaste frame. Op collectie- en productpagina's snijdt het thema elke afbeelding bij op **dezelfde** beeldverhouding zodat het grid netjes uitlijnt. Als je catalogus vierkante, staande en liggende foto's door elkaar heeft, heeft het thema geen keus dan ze bij te snijden — en dat doet het doorgaans vanuit het midden, waarbij hoofd, randen of etiketten worden weggeknipt.

De oplossing is geen magische instelling. Het is discipline: schiet of genereer elke afbeelding op één verhouding, zodat het thema nooit hoeft bij te snijden.

### Welke verhouding te kiezen

| Verhouding | Vorm | Het beste voor |
|---|---|---|
| 1:1 | Vierkant | De veilige standaard — de meeste thema's zijn hierop gebouwd; nette grids |
| 4:5 | Staand portret | Kleding en hoge producten; vult meer van een mobiel scherm |
| 4:3 | Liggend landschap | Meubels, elektronica, brede producten |

Bij twijfel, gebruik **1:1 vierkant**. De meeste Shopify-thema's — inclusief Dawn en de gratis Online Store 2.0-thema's — zijn ontworpen rond vierkante afbeeldingen, dus vierkanten geven je het meest voorspelbare resultaat zonder bijsnijdverrassingen.

### Controleren wat je thema daadwerkelijk doet

Kijk voordat je een hele catalogus opnieuw fotografeert hoe je huidige thema bijsnijdt. Open een productpagina op desktop en op een telefoon, open daarna een collectiepagina. Als dezelfde afbeelding er goed uitziet op de productpagina maar bijgesneden in het collectiegrid, dan snijdt het thema op een andere verhouding bij op elke plek. Veel Online Store 2.0-thema's hebben een instelling voor de afbeeldingsverhouding onder de product- en collectiesecties in de thema-editor — stel die in op de verhouding die je uploadt (vierkant) en het bijsnijden stopt. Je uploads en je thema-instelling standaardiseren op dezelfde verhouding is de blijvende oplossing.

## Bestandsgrootte, formaat en WebP

Grote afbeeldingsbestanden zijn de stille moordenaar van de snelheid van een Shopify-webshop, en langzame webshops converteren slechter en ranken lager. Het goede nieuws: Shopify doet het meeste zware werk voor je.

### Shopify converteert automatisch naar WebP

Je hoeft je afbeeldingen **niet** handmatig naar WebP te converteren. Shopify's CDN levert je geüploade JPEG- of PNG-bestanden automatisch als WebP (en AVIF op nieuwere browsers) aan bezoekers wiens browsers dit ondersteunen, met een terugval naar het originele formaat voor alle anderen. Upload een schone, kwalitatief goede JPEG en laat Shopify de compressie en formaatonderhandeling regelen.

### Wat jij bepaalt

- **Exporteer verstandig.** Een JPEG van 2048 px op kwaliteit 80-85 komt doorgaans onder de 1 MB uit en is visueel niet te onderscheiden van kwaliteit 100.
- **Vermijd PNG voor foto's.** PNG-foto's kunnen 5-10 keer groter zijn dan dezelfde JPEG zonder zichtbaar voordeel.
- **Snijd bij vóór het uploaden.** Vertrouw niet op het thema om bij te snijden — het snijdt de *weergave* bij, niet het bestand dat je opslaat, dus te grote uploads kosten nog steeds bandbreedte.

Voor meer over het maken van schone, goed belichte foto's, lees onze [Shopify productfotografie tips](shopify-product-photography-tips.md), en voor instelling- en themadetails de [complete Shopify productafbeelding gids](shopify-product-image-guide.md).

## De juiste afmeting halen zonder studio

De specificaties kennen is makkelijk; 8-12 consistente, perfect vierkante, goed belichte afbeeldingen per product produceren is het moeilijke deel — zeker als je elke week nieuwe producten toevoegt. Het traditionele antwoord is een fotostudio of uren in bewerkingssoftware. Geen van beiden schaalt.

De snellere weg is AI. Met [HedaAI](https://hedaai.com/) upload je één echte foto van je product (meer hoeken geven betere resultaten) en krijg je een complete set van **12 professionele e-commerceafbeeldingen** — 8 hoofd- en galerij-afbeeldingen plus 4 A+-stijl bannerafbeeldingen — samen met advertentietekst. Het is het sterkst in precies wat Shopify-webshops nodig hebben: schone hoofdafbeeldingen op witte achtergrond, lifestyle-scènes en feature-infographics, allemaal gegenereerd zonder camera of studio.

Een praktische workflow:

- Maak één of meer eerlijke foto's van je product bij goed daglicht.
- Genereer je afbeeldingsset en kies de sterkste hoofdfoto.
- Exporteer op 2048 x 2048 px en upload — elke afbeelding deelt al dezelfde vierkante verhouding, zodat je grid netjes blijft.

Nieuwe accounts krijgen **tot 2 USD gratis tegoed** — genoeg voor ongeveer twee producten en watermerked voorbeelden voordat je betaalt. Daarna is het **$1.00 per product**, en je eerste betaling verwijdert watermerken en ontgrendelt 2K HD-downloads. Bekijk echte voor-en-na-sets op de [voorbeeldenpagina](https://hedaai.com/examples) of de volledige uitleg op [prijzen](https://hedaai.com/).

## De conclusie

Shopify's afbeeldingsregels komen neer op drie beslissingen die je één keer maakt: upload **2048 x 2048 px** vierkanten, standaardiseer op **één beeldverhouding** (1:1 is de veilige standaard), en lever **kwalitatief goede JPEG-bestanden** terwijl je Shopify laat converteren naar WebP. Doe dat consistent door je hele catalogus en de bijgesneden, wazige, onsamenhangende grids verdwijnen — en je webshop ziet er op elk scherm snel, verzorgd en betrouwbaar uit.

## Frequently asked questions

### Wat is de beste productafbeelding afmeting voor Shopify?

Upload vierkante afbeeldingen van 2048 x 2048 px. Shopify ondersteunt bestanden tot 4472 x 4472 px en 20 MB, maar 2048 px vierkanten geven je scherpe zoom op retina-schermen zonder je paginagewicht onnodig te vergroten.

### Welke beeldverhouding moeten Shopify productafbeeldingen gebruiken?

Kies één beeldverhouding en pas die toe op elk product. Vierkant (1:1) is de veiligste standaard omdat de meeste thema's hierop zijn ontworpen, maar 4:5 staand en 4:3 liggend werken ook, zolang je consistent blijft door je hele catalogus.

### Ondersteunt Shopify WebP-afbeeldingen?

Ja. Shopify converteert je geüploade JPEG- of PNG-bestanden automatisch naar WebP voor ondersteunde browsers, dus je hoeft dit niet zelf te doen. Upload kwalitatief goede JPEG-bestanden en laat Shopify de compressie en formaatconversie regelen.

### Waarom zien mijn Shopify productafbeeldingen er bijgesneden of uitgerekt uit?

Thema's snijden bij op een vaste beeldverhouding. Als je foto's verschillende verhoudingen hebben, knipt het thema ze bij en verdwijnen randen of belangrijke details. Upload elke afbeelding op dezelfde verhouding — meestal 1:1 — om bijsnijden te voorkomen.
