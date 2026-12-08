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

<!-- impeccable:design-map -->
Name: Fisio Vet Floripa
Colors: primary: plum #4C2A52; secondary: whatsapp #15803D; tertiary: star #F5B400; neutral: lavender #EEE9F2; primary: plum-deep #3C2041; secondary: whatsapp-deep #116B33; neutral: lilac #E2D2E8 (+5 more in the sidecar)
Fonts: Lora (display, headline, title-index, title, quote, signature-name, signature-title, numeral); DM Sans (lead, body, button, nav, label, caption)
Spacing: space-1 4px, space-2 8px, space-3 12px, space-4 16px, space-5 24px, space-6 32px, space-7 48px, space-8 64px, space-9 96px, gutter 24px
Radius: field 10px, card 14px, thumb 18px, photo 24px, pill 999px
North Star: "The Embrace"
Rules:
- The Green Means WhatsApp Rule. Green appears only on controls that open WhatsApp or book a visit.
- The Star Is Only for Stars Rule. Gold is used for the Google rating stars and nowhere else.
- The Ink Reads, Plum Speaks Rule. Running text is Ink; Plum carries headings, links, icons and structure.
- The Signature Rule. Lora is her voice: headings, her name, numerals, quotes, neighborhood names.
- The One Uppercase Rule. Uppercase with wide tracking is reserved for the hero kicker.
- The Only Floating Things Rule. Static cards and sections never carry a shadow.
- The One Embrace Rule. The leaf with its offset ring belongs to the hero, the About cut-outs and the promise card.
Elevation:
- Header lift: 0 6px 24px rgba(46, 32, 50, .22)
- Floating pill: 0 8px 24px rgba(46, 32, 50, .28)
- Booking glow: 0 6px 18px rgba(21, 128, 61, .25)
- Hover lift: 0 14px 32px rgba(46, 32, 50, .14)
Don't:
- Don't add badges, ornaments, decorative gradients or emoji; nothing that reads as AI-generated.
- Don't use cream backgrounds or generic blue and green palettes.
- Don't use green on anything that does not open WhatsApp, or gold on anything but the rating stars.
- Don't use the leaf shape or the offset ring outside the hero, the About cut-outs and the promise card.
- Don't set headings in DM Sans or buttons in Lora, and don't bring the cards' Inter and Crimson Text onto the site.
- Don't put shadows on static cards or sections.
- Don't add uppercase labels beyond the hero kicker.
Do:
- Do set running text in Ink (#2E2032) and reserve Plum (#4C2A52) for headings, links, icons, rules and focus.
- (+7 more)
Map: identity/README.md
Map: site/fonts/
Full: .impeccable/design-full.md (read a section when you need its detail)
