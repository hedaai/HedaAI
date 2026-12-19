# Generate White-Background Product Images With AI (2026)

[HedaAI Blog](README.md) · AI Tools · 2026-05-18 · [Original article](https://hedaai.com/blog/how-to-generate-white-background-images-with-ai)

**English** · [简体中文](../zh/how-to-generate-white-background-images-with-ai.md) · [Deutsch](../de/how-to-generate-white-background-images-with-ai.md) · [Español](../es/how-to-generate-white-background-images-with-ai.md) · [Français](../fr/how-to-generate-white-background-images-with-ai.md) · [Italiano](../it/how-to-generate-white-background-images-with-ai.md) · [Nederlands](../nl/how-to-generate-white-background-images-with-ai.md) · [Português](../pt/how-to-generate-white-background-images-with-ai.md)

> Current offer on [HedaAI](https://hedaai.com/) — $1 per standard set of 12 images with listing copy. Eligible new users get up to $2 in credit. Custom pricing depends on image count.

The fastest way to **generate white-background product images with AI** is to start with one honest phone photo and let the model rebuild a clean studio scene around your product — no lightbox, no editing software, no full afternoon lost. The catch is that "white background" on a marketplace means pure white (RGB 255, 255, 255), with crisp edges and a believable shadow, not the off-grey your camera actually captured.

This guide walks through exactly how to get there: what a compliant white background really is, how to shoot the source photo, the step-by-step AI workflow, and the edge cases — literally — that trip most sellers up.

## What a 'pure white' background actually means

Most rejected main images aren't rejected for being ugly. They're rejected for being almost white. Amazon, Walmart, and most marketplaces want the canvas behind your product to read as a single value: RGB 255, 255, 255. A phone photo on a white desk usually lands around 240–250 with a faint colour cast — close enough to fool your eye, far enough to fail an automated check.

A genuinely compliant white-background image clears three bars at once:

- **The background is true white** (255, 255, 255), edge to edge, with no gradient or shadow creeping into the corners
- **The edges are clean** — no grey halo, no leftover fringe from the original scene, no chewed-up detail on thin parts like cables, straps, or handles
- **The product fills the frame** — most marketplaces want the product to occupy roughly 85% of the image, centred and upright

The first two are where AI saves you. The third is a framing decision you still control.

## Step by step: from phone photo to compliant image

### 1. Shoot a clean source photo

AI rebuilds the background, but it cannot invent detail your camera never captured. Give it a strong source:

- Shoot in **diffuse daylight** — near a window, not under a single yellow bulb
- Use a **plain, contrasting** surface so the product's outline is unambiguous (a dark product on a light cloth, a light product on a dark one)
- Get the **whole product in frame**, in focus, with no fingers or props overlapping the edges
- Capture **2–3 angles** if you can — front, back, and a detail shot give the model far more to work with than a single flat snap

### 2. Generate the white-background version

Upload the photo to your AI tool and ask for a pure-white-background product shot. Under the hood the model is doing three jobs: isolating the product from the original scene, replacing the background with true white, and re-lighting the product so it doesn't look pasted onto the canvas. Good tools do all three in one pass; weaker "background removers" only do the first and leave you a flat cut-out.

### 3. Inspect the edges and shadow

This is the step sellers skip, and it's the one that separates a $0 image from a converting one. Zoom to 100% and check the silhouette:

- No grey or coloured **halo** tracing the outline
- Thin features (cords, legs, transparent lids) are **intact**, not melted or blurred
- The **shadow** sits under the product, soft and short — not a hard black blob, and not absent (a floating product looks fake)

### 4. Frame to ~85% and export

Crop so the product fills about 85% of the frame, centred. Export at **2000 px on the longest side** in sRGB so the listing can enable zoom. Save a lossless master before you compress for upload.

## Marketplace specs at a glance

Different platforms enforce the white background differently. Hit the strictest target and you pass everywhere:

| Spec | Amazon | Shopify | eBay |
|---|---|---|---|
| Main background | Pure white (255, 255, 255) | Your choice (white recommended) | White or light, clutter-free |
| Longest side | 1600 px min (2000 px recommended) | 2048 px recommended | 1600 px+ recommended |
| Product fill | ~85% of frame | Consistent across catalogue | Fill the frame, minimal margin |
| Text / logos on main | Not allowed | Allowed but discouraged | Not allowed on first image |
| Color mode | sRGB | sRGB | sRGB |

For the full marketplace breakdown, see our guides for Amazon sellers, Shopify stores, and eBay listings.

## Getting clean edges and natural shadows

The two technical failures that make an AI image look "AI" are bad edges and bad shadows. Both are fixable.

### Fixing fringe and halos

Halos come from the model leaving a thin band of the original background. They're worst on busy or low-contrast source photos — which is exactly why the shoot in step 1 matters. If you see fringe, regenerate from a higher-contrast source rather than trying to paint it out by hand. One good source photo beats ten edits.

A quick test: drop the finished image onto a black canvas for a second. Any grey or coloured outline that was invisible against white will jump out immediately. If the silhouette stays crisp on black, it'll be flawless on white.

### Keeping shadows believable

A pure-white background does not mean no shadow. A product with zero contact shadow looks like a sticker; a hard, opaque shadow looks like a cut-out dropped onto white. The sweet spot is a **soft, short shadow** directly beneath the product that grounds it without competing with it. The best AI tools generate this contact shadow automatically; if yours doesn't, that's a sign it's a cut-out tool, not a re-lighting tool. As a rule of thumb, the shadow should be short enough that it never touches the edge of the frame and light enough that the white background still reads as 255 a few pixels away from the product.

### Handling tricky products

Some products fight the background:

- **Transparent or reflective items** (glassware, bottles, jewellery) need the model to preserve see-through areas instead of filling them with white
- **White-on-white products** (a white mug, a cream jar) need a faint shadow or subtle edge so the product doesn't dissolve into the canvas
- **Fine detail** (mesh, lace, cables) is where cheap background removers fail hardest — check these at 100% every time

## How HedaAI generates white-background images

[HedaAI](https://hedaai.com/) is built for exactly this job. You upload your existing product photos — one is enough, though multiple angles give cleaner results — and it generates a full set of **12 professional e-commerce images**: 8 main and gallery shots plus 4 A+ banner images, along with listing copy. The pure-white-background main image is its strongest output, with the product re-lit, edges cleaned, and a natural contact shadow added so it reads as studio work, not a cut-out.

Because it re-lights rather than just erasing the background, you keep the product's true shape, colour, and labels while skipping the photo studio entirely. It's **$1.00 per product**, and new accounts get **up to $2 in free credits** — about two products free — to try it. A free run gives you a watermarked preview so you can judge the result first; your first payment removes watermarks and unlocks 2K HD downloads. You can browse real before-and-after sets on the [examples page](https://hedaai.com/examples) or check the [pricing details](https://hedaai.com/) before you run anything.

If you're still weighing your options, our breakdowns of [how AI product photography works](how-ai-product-photography-works.md) and [AI versus a traditional studio](ai-vs-studio-product-photography.md) put the trade-offs in plain terms.

## The takeaway

A compliant white-background image isn't about luck or expensive gear — it's three things working together: true white (255, 255, 255), clean edges, and a soft contact shadow, all framed to about 85%. AI handles the hard middle (isolating, re-lighting, grounding the product) in minutes, but it can only build on the source you give it. Shoot one honest, well-lit photo, generate, inspect the edges at 100%, frame, and ship. Do that and your main image stops being the thing that gets your listing suppressed and starts being the thing that earns the click.

## Frequently asked questions

### What counts as a pure white background for product images?

A pure white background is RGB 255, 255, 255 across the entire frame, with no gradient, shadow, or colour cast in the corners. A phone photo on a white surface usually reads around 240-250, so it needs AI or editing to hit true white.

### Can AI make a compliant Amazon main image from a phone photo?

Yes. AI can isolate the product, replace the background with true white, and re-light it so it looks like a studio shot. Start with one well-lit, in-focus photo, then frame the result so the product fills about 85% of the frame at 2000 px.

### How do I avoid grey halos and fringe on AI white-background images?

Halos come from a low-contrast source photo. Shoot the product against a plainly contrasting surface in diffuse daylight, and if you still see fringe, regenerate from a cleaner source rather than painting it out by hand.

### Should a white-background product image have a shadow?

Yes, a soft, short contact shadow directly under the product. Zero shadow makes the product look like a floating sticker, while a hard black shadow looks like a cut-out. A subtle contact shadow grounds the product on the white canvas.
