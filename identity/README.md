# Visual identity · Dra. Julia Gross

In-home physiotherapy and rehabilitation for dogs and cats in Florianópolis, Brazil.

This folder holds the identity rules, the source assets and a script that renders the WhatsApp marketing cards from code. Card copy is in Portuguese, the language of her clients.

The binary assets (`assets/`, `fonts/`, `examples/`) and `copy/messages.md` are kept in a private repository and appear here once it is set up (see the root README).

## Contents

| Path | What it is |
| --- | --- |
| `examples/` | The four rendered cards (promo and partnership, square and Status) |
| `generate_cards.py` | Renders the cards. Copy, colors and contact data live at the top of the file |
| `assets/photos/` | Original photos of Julia with patients |
| `assets/logo/` | Logo files (the cards no longer use the veterinary logo as a watermark) |
| `assets/icons/` | Brazil and USA flags |
| `fonts/` | Inter, Crimson Text and Font Awesome, with their licenses |
| `copy/messages.md` | Messages sent along with the cards |

## Rendering the cards

Requires Python 3.

```
pip install -r requirements.txt
python generate_cards.py
```

Images are written to `output/`. To render a single card: `python generate_cards.py partnership`.

To add a card, copy one of the blocks in `PIECES` at the end of the file, give it a new key and change the copy. Phone, region, treated conditions and license number are set once at the top of the file and apply to every card.

## Identity rules

### Reading order

1. **Photo** of Julia with a patient, with an 8 px plum border
2. **What she does**, as the headline: "Fisioterapia e Reabilitação para Cães e Gatos"
3. A light subtitle about the service, with an outline heart
4. **Treated conditions** as white cards in a 2×2 grid
5. **Region** in bold, with a pin
6. Right column: language pill ("Consultas em 🇧🇷 ou 🇺🇸"), Google QR code, five stars and "Avaliações no Google"
7. **Plum footer**: name and license on the left as a signature, WhatsApp on the right

Purpose comes before the name: the service is read first, and the name closes the card as a signature.

### Colors: plum and lavender

| Name | Hex | Use |
| --- | --- | --- |
| Lavender | `#EEE9F2` | Background |
| Plum | `#4C2A52` | Headings, footer, photo border, QR code, icons |
| Ink | `#2E2032` | Body text, region, card text |
| Muted | `#6E6272` | Subtitles |
| Line | `#DAD0E0` | Card outlines |
| Light lilac | `#E2D2E8` | Secondary text in the footer |
| White | `#FFFFFF` | Cards, pill, QR background, footer name |
| Star | `#F5B400` | The five stars only |

### Typography

- **Cards (WhatsApp pieces):** **Inter** for body text (SemiBold for headings and region, Medium for cards and the pill, Regular for subtitles, Bold for the phone number) and **Crimson Text** for the signature (Bold "Dra. Julia Gross", SemiBold Italic "Médica Veterinária · CRMV").
- **Website:** **Lora** (500 to 700) for headings, the name and license in the signature, step numbers (italic) and neighborhood names; **DM Sans** (400 to 700) for body text, the menu, buttons and forms. Both are self-hosted variable WOFF2 files in `site/fonts/`.
- **Name on the website (since 07/12):** brand "Fisio Vet Floripa" with "M.V. Julia Gross" below it, in the header and footer; "Dra." is no longer used on the site. English running text still says "Dr. Julia Gross". The WhatsApp cards still sign "Dra. Julia Gross" until they are regenerated.
- **Font Awesome** (Regular) for the outline heart.

### Elements

- **Paws**: the site's paw pattern (`site/img/paw-pattern.svg`) tiled over the card in plum at about 6% opacity, as on the site's hero.
- **Photo**: the site's "leaf" shape (large round corners top-left and bottom-right, small ones on the others) with a thin plum outline set off from the photo, like the site's hero photo.
- **Site line**: globe icon and `fisiovetfloripa.com.br` under the region line.
- **Size**: cards render at twice the 1080-wide design (2160x2160 and 2160x3840) so text, icons and the QR code stay sharp.
- **Language pill**: white pill with a plum outline, Brazilian flag before the US flag.
- **Label** (partnership cards only): plum "PARCERIA" pill over the corner of the photo.
- **QR code**: plum on white, linking to her Google Maps profile. Verified to scan after WhatsApp compression.

### Keep it simple

- No decorative badges, arcs or textures
- No cream backgrounds or generic blue and green palettes
- Cards instead of running lists
- Single-weight icons: the heart stays alone, outline only

## Formats

| Format | Size | Use |
| --- | --- | --- |
| Square | 1080 × 1080 | Chats and groups |
| Status | 1080 × 1920 | WhatsApp Status |

When sending on WhatsApp, tap **HD** before sending so the small text and the QR code stay sharp.
