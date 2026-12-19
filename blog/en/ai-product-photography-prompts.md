# AI Product Photography Prompts That Actually Work

[HedaAI Blog](README.md) · AI Tools · 2026-08-29 · [Original article](https://hedaai.com/blog/ai-product-photography-prompts)

**English** · [简体中文](../zh/ai-product-photography-prompts.md) · [Deutsch](../de/ai-product-photography-prompts.md) · [Español](../es/ai-product-photography-prompts.md) · [Français](../fr/ai-product-photography-prompts.md) · [Italiano](../it/ai-product-photography-prompts.md) · [Nederlands](../nl/ai-product-photography-prompts.md) · [Português](../pt/ai-product-photography-prompts.md)

> Current offer on [HedaAI](https://hedaai.com/) — $1 per standard set of 12 images with listing copy. Eligible new users get up to $2 in credit. Custom pricing depends on image count.

Most **AI product photography prompts** you find online are written for art, not for selling. They produce a beautiful object that is not quite your object — a slightly different bottle cap, invented text on the label, a logo that almost matches. For e-commerce that is a failed image, however pretty it is.

This guide gives you a five-part formula, twelve copy-paste prompts covering a full listing set, and the fidelity rules that stop a model from redesigning the thing you actually sell.

## Why most product prompts fail

Three failure modes account for nearly everything:

1. **Describing a mood instead of a shot.** "Beautiful product photo, professional, 8k" tells the model nothing about framing, background, or light — so it guesses, differently, every time.
2. **Text-only generation.** If the model has never seen your product, it cannot reproduce it. It produces a *category-typical* product. Fine for a mood board, useless for a listing.
3. **No fidelity constraints.** Without explicit instructions, models normalise details: they straighten a logo, tidy a label, round a corner, and "improve" the colour. Each of those is a customer complaint waiting to happen.

The fix for #2 and #3 is the same: work **from your photo**, and say what must not change.

## The 5-part prompt formula

Every prompt below is built from the same five slots. Fill them all.

| Slot | What goes in it | Example |
|---|---|---|
| 1. Subject | The exact product, materials, colour, finish | "a matte black stainless steel water bottle with a bamboo lid" |
| 2. Shot & framing | Shot type, angle, crop | "straight-on product shot, centred, product fills 85% of the frame" |
| 3. Background & surface | Where it sits | "pure white seamless background, no props" |
| 4. Lighting | Direction, quality, shadow | "soft large softbox from the front-left, gentle contact shadow" |
| 5. Output spec | Ratio, resolution, style | "square 1:1, high resolution, sharp focus, commercial product photography" |

Then add the fidelity clause: *"Reproduce the product exactly as in the reference image — do not change its shape, proportions, colour, logo, or any text on the label."*

## 12 copy-paste prompts for a full listing set

Replace the bracketed part with your product. Keep the fidelity clause on every one.

**1. White-background main image**
> Straight-on product photo of [product] on a pure white seamless background, product centred and filling about 85% of the frame, soft even studio lighting with a subtle contact shadow, no props, no text, square 1:1, high resolution, commercial e-commerce photography.

**2. Three-quarter hero angle**
> [Product] photographed at a 45-degree three-quarter angle on pure white, soft key light from the upper left with a gentle fill, crisp edges, slight reflection beneath, square 1:1, sharp focus throughout.

**3. Top-down flat lay**
> Overhead flat-lay of [product] on a light neutral surface, shot from directly above, even diffused daylight, minimal negative space around the product, square 1:1.

**4. Macro detail**
> Extreme close-up of the [material / seam / texture / control] of [product], shallow depth of field, soft directional light raking across the surface to reveal texture, neutral background, square 1:1.

**5. In-hand scale shot**
> A hand holding [product] at natural scale against a plain light background, natural window light, realistic skin tones, focus on the product, no jewellery or nail polish, square 1:1.

**6. Lifestyle — home**
> [Product] in use on a bright kitchen counter, morning window light, soft shadows, a few out-of-focus household items in the background, warm neutral palette, square 1:1, editorial lifestyle photography.

**7. Lifestyle — outdoor**
> [Product] resting on a wooden picnic table outdoors, late-afternoon golden light, shallow depth of field with a blurred park background, natural colours, square 1:1.

**8. On-model**
> A model using [product] in a bright minimal interior, natural pose, product clearly visible and in focus, soft daylight, neutral wardrobe that does not compete with the product, square 1:1.

**9. Infographic base plate**
> [Product] centred on a clean light grey gradient background with generous empty space on the right side for feature callouts, even lighting, no text, square 1:1.

**10. What's in the box**
> [Product] with all included accessories arranged neatly in a grid on a pure white background, top-down view, even lighting, consistent spacing, square 1:1.

**11. Colour variants**
> Five units of [product] in [colours] arranged in a row on pure white, identical angle and lighting for each, even spacing, square 1:1.

**12. Seasonal hero**
> [Product] styled for [season/holiday] with restrained props in a [palette] colour scheme, soft directional light, product remains the clear focal point, square 1:1.

## Rules that keep your product intact

The prompt is only half the job. These rules matter more than wording:

- **Always condition on a real photo.** One decent reference beats a hundred adjectives.
- **State the negatives that matter commercially.** "Do not alter the logo, do not invent or translate text on the packaging, do not change proportions or colour."
- **Edit, don't regenerate.** If one detail is wrong, fix that region — regenerating the whole frame rerolls everything you already approved.
- **Check the label at 100%.** Invented characters on packaging are the most common — and most damaging — AI artefact.
- **Watch hands and reflections.** Hand shots and glossy surfaces are where models still fail; inspect both before uploading.
- **Keep a fidelity reviewer.** Compare the output side by side with the original photo before it goes near a listing.

## Marketplace-safe checklist

Compliance is not optional just because the image came from a model:

- Main image: pure white background, product only, **no text or watermark**
- The image must represent the **real product** — no invented features or accessories
- If a photorealistic person in the image is **entirely AI-generated**, Amazon asks you to write the `contains-synthetic-performer` keyword into the file's metadata before upload. We built a [free browser tool](https://hedaai.com/free-tools/contains-synthetic-performer) that tags and verifies files in bulk.
- Check size and format per platform — see the [product image size guide](product-image-sizes-by-marketplace.md)

## When you shouldn't write prompts at all

Prompting is a skill worth having, but it is a means, not the goal. For a full listing set you need eight consistent images, each compliant, each recognisably the same product — that is eight prompts, several iterations apiece, plus cropping and QA.

[HedaAI](https://hedaai.com/) removes that loop. You upload one or more real photos and it plans and generates the whole set — 12 images (8 main and gallery shots plus 4 A+ banners) and listing copy — with product fidelity enforced as a hard constraint rather than a hopeful sentence in a prompt. No prompt writing, no seed roulette. New accounts get up to $2 in free credits (about two products free), then $1.00 per product; the first run is a watermarked preview and your first payment removes watermarks and unlocks 2K HD downloads.

If you want to understand what happens under the hood, read [how AI product photography works](how-ai-product-photography-works.md), or compare the field in [best AI product image generators](best-ai-product-image-generators.md).

## The takeaway

Good product prompts are specific in five places — subject, shot, background, light, output — and defensive in one: tell the model not to change your product. Start from a real photo, edit rather than regenerate, and inspect every label before upload. Do that and AI stops producing pretty pictures of *a* product and starts producing usable pictures of *yours*.

## Frequently asked questions

### What makes a good AI product photography prompt?

Five parts: the product described precisely, the shot type and framing, the background and surface, the lighting, and the output spec. Most weak prompts describe a mood and leave the other four to chance.

### Why does AI change my product?

Text-only generation invents a plausible product rather than reproducing yours. To keep a real product intact you need image-conditioned generation — the model works from your photo — plus explicit instructions not to alter shape, colour, logo or label text.

### Can I use AI-generated product images on Amazon?

Yes, as long as the image accurately represents the real product and meets the technical rules. If the image contains a photorealistic person generated entirely by AI, Amazon asks you to tag the file with the contains-synthetic-performer keyword before uploading.

### How many prompts do I need for one product?

A full listing set is roughly 8 images, so 8 prompts — main, angle, scale, detail, in-use, infographic base, variants and a lifestyle hero. Writing and iterating those by hand is the slow part, which is why an end-to-end tool that plans the set is usually faster.

### Should I write negative prompts?

For product work, yes. The most valuable negatives are about fidelity, not aesthetics: do not change the logo, do not invent text on the packaging, do not alter proportions, no extra fingers on hand shots, no reflections of a photographer.
