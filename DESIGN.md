---
name: Fisio Vet Floripa
description: Website of M.V. Julia Gross, in-home veterinary physiotherapy in Florianópolis. Plum and lavender, warm and serene.
colors:
  plum: "#4C2A52"
  plum-deep: "#3C2041"
  lavender: "#EEE9F2"
  lilac: "#E2D2E8"
  white: "#FFFFFF"
  ink: "#2E2032"
  muted: "#6E6272"
  line: "#DAD0E0"
  field-line: "#8F8194"
  whatsapp: "#15803D"
  whatsapp-deep: "#116B33"
  star: "#F5B400"
typography:
  display:
    fontFamily: "Lora, Georgia, serif"
    fontSize: "clamp(2.4rem, 4.8vw, 4rem)"
    fontWeight: 600
    lineHeight: 1.02
    letterSpacing: "-0.015em"
  headline:
    fontFamily: "Lora, Georgia, serif"
    fontSize: "clamp(2.15rem, 4vw, 3.4rem)"
    fontWeight: 600
    lineHeight: 1.05
    letterSpacing: "-0.01em"
  title-index:
    fontFamily: "Lora, Georgia, serif"
    fontSize: "clamp(1.75rem, 2.9vw, 2.35rem)"
    fontWeight: 600
    lineHeight: 1
    letterSpacing: "-0.015em"
  title:
    fontFamily: "Lora, Georgia, serif"
    fontSize: "1.5rem"
    fontWeight: 600
    lineHeight: 1.15
    letterSpacing: "0em"
  quote:
    fontFamily: "Lora, Georgia, serif"
    fontSize: "1.3rem"
    fontWeight: 400
    lineHeight: 1.35
  signature-name:
    fontFamily: "Lora, Georgia, serif"
    fontSize: "1.45rem"
    fontWeight: 700
    lineHeight: 1.15
  signature-title:
    fontFamily: "Lora, Georgia, serif"
    fontSize: "0.98rem"
    fontWeight: 600
    lineHeight: 1.15
  numeral:
    fontFamily: "Lora, Georgia, serif"
    fontSize: "2.2rem"
    fontWeight: 600
    lineHeight: 1
  lead:
    fontFamily: "DM Sans, Arial, sans-serif"
    fontSize: "1.15rem"
    fontWeight: 400
    lineHeight: 1.55
  body:
    fontFamily: "DM Sans, Arial, sans-serif"
    fontSize: "17px"
    fontWeight: 400
    lineHeight: 1.6
  button:
    fontFamily: "DM Sans, Arial, sans-serif"
    fontSize: "17px"
    fontWeight: 600
    lineHeight: 1.2
  nav:
    fontFamily: "DM Sans, Arial, sans-serif"
    fontSize: "0.92rem"
    fontWeight: 500
    lineHeight: 1.6
  label:
    fontFamily: "DM Sans, Arial, sans-serif"
    fontSize: "0.8rem"
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: "0.12em"
  caption:
    fontFamily: "DM Sans, Arial, sans-serif"
    fontSize: "0.85rem"
    fontWeight: 500
    lineHeight: 1.45
rounded:
  field: "10px"
  card: "14px"
  thumb: "18px"
  photo: "24px"
  pill: "999px"
spacing:
  space-1: "4px"
  space-2: "8px"
  space-3: "12px"
  space-4: "16px"
  space-5: "24px"
  space-6: "32px"
  space-7: "48px"
  space-8: "64px"
  space-9: "96px"
  gutter: "24px"
components:
  button-primary:
    backgroundColor: "{colors.plum}"
    textColor: "{colors.white}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: "0 24px"
    height: "48px"
  button-primary-hover:
    backgroundColor: "{colors.plum-deep}"
  button-whatsapp:
    backgroundColor: "{colors.whatsapp}"
    textColor: "{colors.white}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: "0 24px"
    height: "48px"
  button-whatsapp-hover:
    backgroundColor: "{colors.whatsapp-deep}"
  button-whatsapp-small:
    backgroundColor: "{colors.whatsapp}"
    textColor: "{colors.white}"
    rounded: "{rounded.pill}"
    padding: "0 16px"
    height: "40px"
  button-whatsapp-booking:
    backgroundColor: "{colors.whatsapp}"
    textColor: "{colors.white}"
    rounded: "{rounded.pill}"
    padding: "0 24px"
    height: "56px"
  input-field:
    backgroundColor: "{colors.lavender}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.field}"
    padding: "0 12px"
    height: "48px"
  input-field-focus:
    backgroundColor: "{colors.white}"
  card-booking:
    backgroundColor: "{colors.white}"
    textColor: "{colors.ink}"
    rounded: "{rounded.card}"
    padding: "24px"
  card-testimonial:
    backgroundColor: "{colors.white}"
    textColor: "{colors.ink}"
    typography: "{typography.quote}"
    rounded: "{rounded.card}"
    padding: "24px"
  card-signs:
    backgroundColor: "{colors.lavender}"
    textColor: "{colors.ink}"
    rounded: "{rounded.card}"
    padding: "32px 48px"
  card-promise:
    backgroundColor: "{colors.lilac}"
    textColor: "{colors.ink}"
    padding: "48px 64px"
  chat-bubble:
    backgroundColor: "{colors.lilac}"
    textColor: "{colors.ink}"
    padding: "12px 16px"
  header:
    backgroundColor: "{colors.plum}"
    textColor: "{colors.lilac}"
    typography: "{typography.nav}"
  nav-pill-blog:
    backgroundColor: "{colors.lilac}"
    textColor: "{colors.plum-deep}"
    rounded: "{rounded.pill}"
    padding: "6px 16px"
  nav-pill-blog-hover:
    backgroundColor: "{colors.white}"
  topbar:
    backgroundColor: "{colors.lilac}"
    textColor: "{colors.plum-deep}"
    typography: "{typography.caption}"
    height: "32px"
  rating-pill:
    backgroundColor: "{colors.white}"
    textColor: "{colors.ink}"
    rounded: "{rounded.pill}"
    padding: "0 16px 0 12px"
    height: "48px"
  whatsapp-float:
    backgroundColor: "{colors.whatsapp}"
    textColor: "{colors.white}"
    rounded: "{rounded.pill}"
    size: "62px"
  band-plum:
    backgroundColor: "{colors.plum}"
    textColor: "{colors.lilac}"
  footer:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.lilac}"
---

# Design System: Fisio Vet Floripa

## Overview

**Creative North Star: "The Embrace"**

The site is built around one gesture: a plum ring that opens around Julia with a patient in her arms, the way her care surrounds a pet at home. That ring, drawn as an outline offset from a soft leaf-shaped photo, is the system's signature. It appears at the hero, around the cut-out photos in About, and once more around the promise card at the end of How it works. Everything else stays quiet so those moments can hold.

The mood is warm and serene. Lavender paper, plum ink, a serif that reads like her own signature, and real photos of her at work. Clinical credibility comes from structure, not coldness: services read as a typographic index on hairline rules, credentials as a ruled list, the visit as numbered italic steps. Density is calm and generous (96px between sections, 17px body at 1.6 line height), closer to a well-set letter than a clinic brochure.

Color works in bands rather than effects. Lavender is the ground, white marks the reference sections, plum holds the in-home visit and the closing call, and a near-black ink closes the page. A sparse paw watermark tiles behind the hero and the coloured bands at 5 to 9 percent. Motion has one authored moment (the ring opening) and a small hover vocabulary; everything is visible without it.

This DESIGN.md covers the website. The WhatsApp cards share the palette but use their own type pairing (Inter and Crimson Text) and are governed by `identity/README.md`.

**Key Characteristics:**
- Plum and lavender, with WhatsApp green reserved for booking actions
- Lora for her voice (headings, name, numerals, quotes, neighborhoods), DM Sans for everything functional
- Leaf-shaped photos with an offset plum ring, kept for a few moments only
- Lists as hairline rows under a 2px plum rule, not grids of cards
- Flat colour bands; shadows only on things that float
- Real photographs of Julia and her patients, never illustration or stock

## Colors

A two-hue world: a deep, slightly red plum over a cool lavender, with every neutral tinted toward the same violet.

### Primary
- **Plum** (`plum`): the brand's ink. Headings, links, icons, the 2px index rules, photo rings, focus outlines, selection, form accent and caret. Also the background of the header, the How it works band and the closing call to action.
- **Plum Deep** (`plum-deep`): hover and pressed state of plum buttons; text on lilac pills and on the top strip, where plum alone would sit too light against the lilac.

### Secondary
- **WhatsApp Green** (`whatsapp`, hover `whatsapp-deep`): the colour of booking. Every button that opens WhatsApp or sends the booking message, plus the floating WhatsApp button. White text on it passes AA (5:1).

### Tertiary
- **Google Star** (`star`): the five rating stars over the hero photo and in the reviews summary. Nothing else.

### Neutral
- **Lavender** (`lavender`): page background and the default ground of every section. Also the fill of form fields and the "signs" panel inside white sections.
- **Light Lilac** (`lilac`): the palette's lightest tint. Top contact strip, blog pill in the nav, chat bubble, promise card, and secondary text on plum and ink (nav links, paragraphs in plum bands, footer text).
- **White** (`white`): reference sections (Services, About), cards (booking form, reviews), the rating pill, and primary text on plum.
- **Ink** (`ink`): body text everywhere on light grounds, and the footer background.
- **Muted** (`muted`): subtitles, helper text, captions, FAQ answers, the italic signature title.
- **Line** (`line`): 1px hairlines between rows and around cards; top and bottom edge of white sections.
- **Field Line** (`field-line`): borders of form inputs only (3.7:1 on white, 3.1:1 on lavender).

### Named Rules
**The Green Means WhatsApp Rule.** Green appears only on controls that open WhatsApp or book a visit. It is never decoration, never a success state, never an icon tint elsewhere.

**The Star Is Only for Stars Rule.** Gold is used for the Google rating stars and nowhere else.

**The Ink Reads, Plum Speaks Rule.** Running text is Ink; Plum carries headings, links, icons and structure. Plum is never the colour of a paragraph on a light ground.

## Typography

**Display Font:** Lora (with a metric-matched Georgia fallback)
**Body Font:** DM Sans (with a metric-matched Arial fallback, then system-ui)

**Character:** Lora is the serif of her signature, soft and literate, set at 600 with slightly tight tracking for headings. DM Sans is plain and friendly, carrying the menu, buttons, forms and every functional word. Both are self-hosted variable WOFF2 (weights 400 to 700, latin and latin-ext) in `site/fonts/`, with size-adjusted fallbacks so lines do not reflow when the fonts arrive.

### Hierarchy
- **Display** (`display`): page h1. On the landing hero it is capped smaller (clamp 2.3rem to 3.3rem from 701px up, 2.2rem at 600px and below) and limited to about 15em wide. Balanced wrapping.
- **Headline** (`headline`): section h2s. Article pages use a smaller step (clamp 2.2rem to 3.4rem for the article h1, 1.6rem to 2rem for prose h2).
- **Title Index** (`title-index`): the service names in the conditions index, set large and tight so the list reads as a table of contents.
- **Title** (`title`): h3 subheads. Panel heads such as "Signs" and "For vets" step up to 1.6rem.
- **Quote** (`quote`): review quotes, in Lora regular.
- **Signature** (`signature-name` over `signature-title`, the title in italic): the brand or her name over an italic title line, the way she signs her cards. Header, footer, the end of About and the promise card.
- **Numeral** (`numeral`, italic): step numbers in How it works; also the 5,0 rating figure at display size.
- **Lead** (`lead`): the hero paragraph and section intros, max about 30 to 34em.
- **Body** (`body`): 17px, 16px at 600px and below. Paragraphs cap at 34 to 36em. Blog prose is 1.0625rem in a 44rem column.
- **Label** (`label`): the hero kicker, uppercase with a 28px plum rule before it. The only uppercase text on the site.
- **Caption** (`caption`): top strip, preview captions, review sources, meta lines.

### Named Rules
**The Signature Rule.** Lora is her voice: headings, her name, numerals, quotes, neighborhood names. DM Sans does the work: body, menu, buttons, forms, labels. A heading is never set in DM Sans and a button is never set in Lora.

**The One Uppercase Rule.** Uppercase with wide tracking is reserved for the hero kicker. Everything else is sentence case.

## Layout

A single centred column of 1120px maximum with 24px gutters (20px at 600px and below). Sections are full-width colour bands with 96px vertical padding (64px at 600px and below, 64px for the compact blog band). The spacing scale is 4, 8, 12, 16, 24, 32, 48, 64, 96.

Inside a section the default composition is two balanced columns with a 64px gap: section heads put the h2 on the left and the intro on the right, aligned to the bottom. The hero splits 6:5 (headline and text left, photo right from the top); About splits 7:5 with the photo pair on the right. In Services the intro aligns with the description column of the index below it, so heading, rows and text read as one table.

Lists are rows, not card grids: conditions (icon, name, description in three columns), steps, credentials, FAQ, neighborhoods (five columns on desktop, two on small screens) and blog entries all sit on 1px hairlines. The resource list and gallery are the only three-column grids; the middle gallery photo drops 64px to break the row.

Companion elements stay in view on large screens: the How it works photo is sticky on screens at least 961px wide and 820px tall, the About photo pair and the FAQ call to action are sticky beside long content.

**Responsive:**
- **≤1100px / ≤1040px:** header gaps and nav size tighten so brand, links, language switch and WhatsApp keep one row.
- **≤960px:** every split collapses to one column; the nav moves under the brand as a horizontally scrolling row with a fade at the right edge; About photos move above the text.
- **≤700px:** the hero stacks headline, photo, text; the hero photo becomes square; the conditions index drops to icon plus name, description below.
- **≤600px:** the header stops being sticky and hides its WhatsApp button (the floating one remains); the gallery and reviews become horizontal snap carousels that bleed to the screen edge; the rating pill moves to the photo's bottom left.

Menu jumps land with the heading just under the sticky header (`scroll-padding-top` 88px, sections offset by their own padding).

## Elevation & Depth

The system is flat. Depth comes from tonal bands (lavender, white, plum, ink) and from 1px hairlines, not from lifting surfaces. Shadows are reserved for elements that physically float above the page, and they are tinted with Ink, never pure black.

### Shadow Vocabulary
- **Header lift** (`box-shadow: 0 6px 24px rgba(46, 32, 50, .22)`): the sticky plum header over scrolling content.
- **Floating pill** (`box-shadow: 0 8px 24px rgba(46, 32, 50, .28)`): the Google rating pill over the hero photo; the floating WhatsApp button uses .3.
- **Booking glow** (`box-shadow: 0 6px 18px rgba(21, 128, 61, .25)`): the green send button inside the booking form, the one call to action allowed to glow.
- **Hover lift** (`box-shadow: 0 14px 32px rgba(46, 32, 50, .14)`): a review card on hover, with a 4px rise.

### Named Rules
**The Only Floating Things Rule.** Static cards and sections never carry a shadow. If it does not overlap other content or respond to a pointer, it is flat.

## Shapes

Three shape families, used deliberately:

- **Soft rectangles** for working surfaces: 10px on form fields, 14px on cards and panels, 18px on thumbnails and the chat bubble (whose bottom-right corner tightens to 4px, like a sent message), 24px on photographs.
- **Pills** (999px) for every button, the language switch, the blog link in the nav, the rating pill and the floating WhatsApp button (a 62px circle that widens into a labelled pill).
- **The leaf** (`border-radius: 34% 18px 34% 18px / 26% 18px 26% 18px`), with a 2px plum outline offset 10px (6px on small screens). Used for the hero photo and the cut-out photos in About. The promise card is its sibling: `120px 18px 120px 18px` (72px on tablets) with a lilac ring on the plum band.

Rules are part of the form language: a 2px plum rule opens the conditions index and the blog list; 1px Line hairlines separate rows. Icons are Phosphor (regular weight, MIT, 256 viewBox) in a single inline sprite, filled with `currentColor`, usually plum, at 24px (28 to 48px in the resource and conditions lists).

### Named Rules
**The One Embrace Rule.** The leaf with its offset ring belongs to the hero, the About cut-outs and the promise card. Any other photo gets 24px corners; a ring appears elsewhere only as a hover response.

## Components

### Buttons
Soft and sure: pill-shaped, solid, no outline variants on light grounds.
- **Shape:** full pill (999px), 48px minimum height, 24px side padding, 2px border in the fill colour.
- **Primary (plum):** plum fill, white DM Sans 600. Used for neutral actions such as "See all posts".
- **WhatsApp:** green fill, white text, WhatsApp glyph before the label. The default for every booking or contact action. In the booking form it grows to 56px, 1.05rem bold, with the booking glow; in the header it is the 40px small size.
- **Hover:** fill deepens (plum to plum deep, green to green deep) over .15s; the icon inside tilts -12° and scales 1.1.
- **Active:** scales to .97.
- **Focus:** 3px outline offset 3px, Ink on light grounds, white on plum.

### Booking form
The hero card that composes the WhatsApp message.
- **Container:** white card, 1px Line border, 14px corners, 24px padding, two-column grid (one column at 960px and below).
- **Labels:** DM Sans 600 at .9rem above the field; "(optional)" in muted regular.
- **Fields:** lavender fill, 1px Field Line border, 10px corners, 48px tall, 16px text (prevents zoom on iOS). On focus the field turns white with a plum outline offset 1px.
- **Live preview:** as the visitor types, a lilac chat bubble on the right shows the message being built, with a blinking plum caret on the line being typed.

### Cards / Containers
- **Review card:** white, 1px Line border, 14px corners, 24px padding, quote in Lora, source in caption size with the Google glyph. Hover: lifts 4px, scales 1.02, border turns lilac, hover-lift shadow.
- **Signs panel:** lavender block inside a white section, 14px corners, 32px by 48px padding, a two-column list of short signs each led by an 8px plum dot.
- **Promise card:** lilac on the plum band, leaf-sibling corners, lilac ring offset 10px, title in Lora up to 3rem, closed by her signature. Its ring opens once when it scrolls into view.

### Navigation
- **Top strip:** lilac, 32px tall, caption-size plum-deep text with plum icons: phone, city and the in-home visit note on the left, Instagram and Google on the right. The visit note drops out at 960px, the city at 600px.
- **Header:** sticky plum bar with the logo mark and the signature in white and lilac. Section links are lilac DM Sans 500; hover or current turns them white with a 2px underline that grows in from the left (.32s). The blog link is a lilac pill with plum-deep text that turns white on hover. The PT/EN switch is a pill track with a 1px translucent white border; the current language is a white pill with plum text.
- **Mobile:** links move into a scrolling row under the brand, separated by a 1px translucent rule.
- **Footer:** ink background, lilac text, brand and signature in white, social icons in 44px round targets, legal line under a faint lilac hairline.

### Conditions index (signature component)
One row per area of care: a 48px plum icon, the name in Lora `title-index`, the description in body text, on a 1px hairline. On hover a 2px plum line draws across the row from the left, the icon tilts -8°, and the name slides 10px right.

### Leaf photo with ring (signature component)
The hero photo: 4:5, leaf corners, 2px plum ring offset 10px. On load the ring opens from the photo's edge over .8s (`cubic-bezier(.16, 1, .3, 1)`), then the white rating pill rises into the top-right corner (5,0 in Lora plum, five gold stars). This is the site's one authored motion.

### Steps
Numbered rows on the plum band: italic Lora numeral in white at 2.2rem in a 40px column, step title in white DM Sans, description in lilac, rows separated by translucent white hairlines.

### Floating WhatsApp button
A 62px green circle fixed bottom right (58px on phones) with an Ink-tinted floating shadow; a wider labelled pill variant exists. It steps aside (fades and drops 12px) while the hero or the closing contact section, which carry their own WhatsApp buttons, are on screen.

### Motion
One vocabulary, gated behind `(hover: hover)` and `prefers-reduced-motion: no-preference`: icons tilt toward the action, arrows nudge the way they point, stars pop in sequence, underlines settle. The house easing is `cubic-bezier(.16, 1, .3, 1)`; colour changes take .15s. Under reduced motion the ring fades instead of opening and nothing moves. On mouse devices the cursor is a small paw; text fields keep the text caret.

## Do's and Don'ts

### Do:
- **Do** set running text in Ink (#2E2032) and reserve Plum (#4C2A52) for headings, links, icons, rules and focus.
- **Do** make every booking or contact action a green WhatsApp pill, at least 48px tall (56px in the booking form).
- **Do** present services, steps, credentials, FAQ and neighborhoods as rows on 1px Line hairlines under a 2px plum rule.
- **Do** use real photographs of Julia with patients, 4:5, with 24px corners.
- **Do** keep a visible focus ring everywhere: 3px outline offset 3px, plum on light grounds, white on plum and ink.
- **Do** keep touch targets at 44px or more, extending small links with an invisible hit area when needed.
- **Do** put hover motion behind `(hover: hover)` and `prefers-reduced-motion: no-preference`, using `cubic-bezier(.16, 1, .3, 1)`.
- **Do** draw icons from the Phosphor sprite, regular weight, one colour via `currentColor`.

### Don't:
- **Don't** add badges, ornaments, decorative gradients or emoji; nothing that reads as AI-generated.
- **Don't** use cream backgrounds or generic blue and green palettes.
- **Don't** use green on anything that does not open WhatsApp, or gold on anything but the rating stars.
- **Don't** use the leaf shape or the offset ring outside the hero, the About cut-outs and the promise card.
- **Don't** set headings in DM Sans or buttons in Lora, and don't bring the cards' Inter and Crimson Text onto the site.
- **Don't** put shadows on static cards or sections.
- **Don't** add uppercase labels beyond the hero kicker.
