# Fisio Vet Floripa

I built this for my fiancée's veterinary physiotherapy practice: in-home rehab for dogs and cats in Florianópolis, Brazil. Website, brand assets and local search, in Portuguese and English.

**Live:** https://fisiovetfloripa.com.br

<p>
  <img src="docs/screenshots/landing.jpg" alt="Landing page: hero with booking form and Google rating" width="49%">
  <img src="docs/screenshots/blog-and-footer.jpg" alt="Blog preview and footer" width="49%">
</p>

## Design

A calm, clinical-but-warm look, built to read as a professional practice rather than a template.

![Palette](docs/palette.svg)

- **Palette.** Plum and lavender carry the brand; plum surfaces anchor the header, the method section and the footer. WhatsApp green is the only color outside the palette, and it is used only for the action.
- **Type.** Lora (serif) for headings and the signature, DM Sans for body, navigation, buttons and forms. Both are self-hosted variable fonts with metric-matched fallback faces (`size-adjust` and ascent/descent overrides measured with fontTools), so text does not shift while the fonts load.
- **Details.** Leaf-shaped photo frames, background-removed photo cutouts, a faint paw-print watermark drawn with a CSS mask and tinted per surface, a paw cursor on mouse devices, and illustrated blog covers derived from the practice's own photos.
- **Responsive.** One header row on every desktop width, a scrollable section menu on phones, and a floating WhatsApp button that carries its label at first, shrinks to an icon and steps aside when another WhatsApp button is on screen.

## Engineering

| Area | What is in place |
|---|---|
| Stack | Hand-written HTML and CSS (about 50 KB of CSS), small vanilla JavaScript enhancements, no framework, no bundler, no npm |
| Progressive enhancement | The FAQ is native `<details>`, the review carousel is native scroll-snap, and the links and the booking form work without JavaScript |
| Internationalization | Portuguese at `/`, English at `/en/`, `hreflang` pairs and localized anchors; the language switch keeps the reader on the same section |
| Local SEO | schema.org `VeterinaryCare`, `FAQPage` and `WebSite` data, service-area neighborhoods, sitemap, canonical URLs, Open Graph images for the landing pages and every post |
| AI search | `robots.txt` open to search and AI crawlers (Googlebot, Bingbot, GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot), plus an `llms.txt` summary in both languages |
| Content | A small Python static generator turns one data file into the blog pages, the landing-page preview, and the sitemap and `llms.txt` entries |
| Accessibility | Skip link, semantic landmarks, visible focus states, 44 px touch targets, contrast-checked form borders, and `prefers-reduced-motion` respected |
| Performance | Zero third-party requests, preloaded hero image with responsive WebP `srcset`, preloaded fonts |
| Privacy | No cookies or analytics; a privacy policy written for Brazil's LGPD and terms of use, both in Portuguese and English |
| Delivery | GitHub Actions deploys `site/` to GitHub Pages on every push to `main` |

## Brand assets

`identity/` holds the identity rules and a Python script that renders the WhatsApp marketing cards from code with Pillow; the logo marks (SVG, in fine and bold weights plus an app icon), photos and fonts it draws on live in the private assets repository. Every card's QR code is checked by decoding it with OpenCV after downscaling and JPEG compression, the way WhatsApp would deliver it.

## Tools

| Tool | Used for |
|---|---|
| [Claude Code](https://www.anthropic.com/claude-code) | Pair-programming the site, copy structure, refactors and reviews |
| Impeccable (design skill for Claude Code) | Design critiques with heuristic scoring, and an anti-pattern detector that runs on every UI edit |
| Headless Chrome | Screenshot checks at phone, tablet and desktop widths |
| Python, Pillow, fontTools, OpenCV | Blog generator, card renderer, fallback-font metrics, QR verification |
| GitHub Actions and Pages | Build and hosting |
| [Phosphor Icons](https://phosphoricons.com) (MIT), [Fontsource](https://fontsource.org) (OFL fonts) | Icons and font files |

## Structure

```
site/            the website (PT at /, EN at /en/, blog, legal pages)
scripts/blog/    blog data and static generator
scripts/assets   git for the private assets repository
identity/        identity rules and WhatsApp card generator
docs/            README screenshots and palette
.github/         deploy workflow
```

Photos, logos, fonts and private notes live in a private repository that mirrors these paths. The deploy workflow checks it out with a read-only deploy key and merges it into `site/` before publishing. Locally it is a second git directory over the same working tree: `scripts/assets setup` once, then `scripts/assets status`, `add`, `commit`, `push`. Without it the pages build but render without images and web fonts.

## Run locally

```sh
python3 -m http.server 8000 -d site      # preview at http://localhost:8000
python3 scripts/blog/build.py            # rebuild the blog after editing scripts/blog/posts.py
```
