"""
Generates the WhatsApp marketing cards for M.V. Julia Gross ("Plum and lavender" identity).

Usage:
    pip install pillow qrcode numpy
    python generate_cards.py               # renders every card into output/
    python generate_cards.py partnership   # renders a single card

To add a card, copy a block in PIECES (at the bottom) and change the copy.
Colors, fonts and contact data all live at the top of this file.
"""
import math
import sys
from pathlib import Path

import numpy as np
import qrcode
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
OUTPUT_DIR = HERE / "output"

# ---------------------------------------------------------------- data
NAME = "M.V. Julia Gross"
CREDENTIAL = "Fisioterapia Veterinária  ·  CRMV/SC 12253"
PHONE = "(48) 99210-6721"
REGION = "Região de Florianópolis / Sul da Ilha"
GOOGLE_URL = "https://maps.app.goo.gl/WXrHWiCMvnmarcji8"
CASES = ["Ortopedia", "Neurologia", "Pós-operatório", "Todas as idades"]

# ---------------------------------------------------------------- palette
BACKGROUND = (238, 233, 242)        # #EEE9F2 light lavender: card background
PLUM = (76, 42, 82)          # #4C2A52 primary: headings, footer, photo border, QR
INK = (46, 32, 50)           # #2E2032 body text
MUTED = (110, 98, 114)       # #6E6272 subtitles
LINE = (218, 208, 224)        # #DAD0E0 card outline
FOOTER_TEXT = (226, 210, 232)   # #E2D2E8 secondary text in the footer
WHITE = (255, 255, 255)
STAR = (245, 180, 0)        # #F5B400 stars

# ---------------------------------------------------------------- fonts
FONT_DIR = HERE / "fonts"
REGULAR = FONT_DIR / "inter/Inter-Regular.otf"
MEDIUM = FONT_DIR / "inter/Inter-Medium.otf"
SEMIBOLD = FONT_DIR / "inter/Inter-SemiBold.otf"
BOLD = FONT_DIR / "inter/Inter-Bold.otf"
SERIF = FONT_DIR / "crimson-text/CrimsonText-Bold.ttf"
SERIF_ITALIC = FONT_DIR / "crimson-text/CrimsonText-SemiBoldItalic.ttf"
FA_SOLID = FONT_DIR / "font-awesome/fa-solid-900.ttf"
FA_REGULAR = FONT_DIR / "font-awesome/fa-regular-400.ttf"

ASSETS = HERE / "assets"
LOGO = ASSETS / "logo/veterinary-logo.png"
FLAG_BR = ASSETS / "icons/flag-brazil.png"
FLAG_US = ASSETS / "icons/flag-usa.png"


def font(path, size):
    return ImageFont.truetype(str(path), int(size))


# ================================================================ building blocks

def photo(c, path, crop_box, box, border=8):
    """Cropped photo with a border in the primary color."""
    x0, y0, x1, y1 = box
    im = Image.open(path).convert("RGB").crop(crop_box).resize((x1 - x0, y1 - y0), Image.LANCZOS)
    im = im.filter(ImageFilter.UnsharpMask(radius=1.2, percent=45, threshold=2))
    c.paste(im, (x0, y0))
    ImageDraw.Draw(c).rectangle([x0 - border, y0 - border, x1 + border - 1, y1 + border - 1],
                                outline=PLUM, width=border)


def label(d, x, y, size, text):
    """Plum pill over the photo (e.g. PARCERIA)."""
    f = font(SEMIBOLD, size)
    track = size * 0.08
    tw = sum(d.textlength(ch, font=f) for ch in text) + (len(text) - 1) * track
    px, py = size * 0.9, size * 0.6
    d.rounded_rectangle([x, y, x + tw + 2 * px, y + size * 1.2 + 2 * py], radius=int(size * 1.2), fill=PLUM)
    xx = x + px
    for ch in text:
        d.text((xx, y + py), ch, font=f, fill=WHITE)
        xx += d.textlength(ch, font=f) + track


def watermark(c, cx, cy, size, strength=0.10):
    """Logo as a watermark: white becomes transparent, ink becomes plum."""
    lg = Image.open(LOGO).convert("RGB").resize((size, size), Image.LANCZOS)
    a = np.asarray(lg).astype(np.float32)
    alpha = np.clip((255 - a.min(axis=2)) / 255 * 1.4, 0, 1) * strength * 255
    rgba = np.zeros((size, size, 4), np.uint8)
    rgba[..., :3] = PLUM
    rgba[..., 3] = alpha.astype(np.uint8)
    wm = Image.fromarray(rgba, "RGBA")
    c.paste(wm, (int(cx - size / 2), int(cy - size / 2)), wm)


def heart(c, x, cy, h):
    """Small outline heart."""
    f = font(FA_REGULAR, h * 4)
    bb = f.getbbox("")
    im = Image.new("RGBA", (bb[2] - bb[0] + 4, bb[3] - bb[1] + 4), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((-bb[0] + 2, -bb[1] + 2), "", font=f, fill=PLUM)
    im = im.resize((round(im.width / 4), round(im.height / 4)), Image.LANCZOS)
    c.paste(im, (round(x), round(cy - im.height / 2)), im)


def cards(d, x, y, width, h, size, gap=14):
    """Treated conditions as white cards in a 2x2 grid."""
    cw = (width - gap) / 2
    f = font(MEDIUM, size)
    for i, t in enumerate(CASES):
        cx = x + (i % 2) * (cw + gap)
        cy = y + (i // 2) * (h + gap)
        d.rounded_rectangle([cx, cy, cx + cw, cy + h], radius=int(h * 0.28), fill=WHITE, outline=LINE, width=2)
        r = size * 0.17
        d.ellipse([cx + size * 0.75, cy + h / 2 - r, cx + size * 0.75 + 2 * r, cy + h / 2 + r], fill=PLUM)
        d.text((cx + size * 1.45, cy + h / 2), t, font=f, fill=INK, anchor="lm")
    return y + 2 * h + gap


def pin(c, x, cy, h):
    S = 4
    w = h * 0.72
    im = Image.new("RGBA", (int(w * S) + 4, int(h * S) + 4), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    W = w * S
    r = W / 2
    d.ellipse([0, 0, W, W], fill=PLUM)
    d.polygon([(W * 0.08, r * 1.25), (W * 0.92, r * 1.25), (r, h * S)], fill=PLUM)
    hr = r * 0.42
    d.ellipse([r - hr, r - hr, r + hr, r + hr], fill=BACKGROUND)
    im = im.resize((round(w) + 1, round(h) + 1), Image.LANCZOS)
    c.paste(im, (round(x), round(cy - h / 2)), im)
    return w


def region(c, d, x, y, size):
    cy = y + size * 0.62
    pw = pin(c, x, cy, size * 1.05)
    d.text((x + pw + size * 0.4, cy), REGION, font=font(SEMIBOLD, size), fill=INK, anchor="lm")


def flag(path, h):
    im = Image.open(path).convert("RGBA")
    return im.resize((round(im.width * h / im.height), h), Image.LANCZOS)


def language_badge(c, d, right, top, size, pad):
    """Language pill: 'Consultas em 🇧🇷 ou 🇺🇸'."""
    f = font(MEDIUM, size)
    br, us = flag(FLAG_BR, size), flag(FLAG_US, size)
    g = size * 0.4
    parts = [("t", "Consultas em"), ("s", g), ("i", br), ("s", g), ("t", "ou"), ("s", g), ("i", us)]

    def part_width(p):
        k, v = p
        return d.textlength(v, font=f) if k == "t" else (v.width if k == "i" else v)

    w = sum(part_width(p) for p in parts) + 2 * pad
    h = size * 1.25 + 2 * pad * 0.8
    d.rounded_rectangle([right - w, top, right, top + h], radius=int(h / 2), fill=WHITE, outline=PLUM, width=2)
    x, cy = right - w + pad, top + h / 2
    for p in parts:
        k, v = p
        if k == "t":
            d.text((x, cy), v, font=f, fill=PLUM, anchor="lm")
        elif k == "i":
            c.paste(v, (round(x), round(cy - v.height / 2)), v)
        x += part_width(p)


def stars(c, cx, y, size, n=5, gap=0.25):
    S = 4
    total = n * size + (n - 1) * size * gap
    im = Image.new("RGBA", (int(total * S) + 4, int(size * S) + 4), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    R, r = size * S / 2, size * S / 2 * 0.42
    for i in range(n):
        ox, oy = i * size * (1 + gap) * S + R, R * 1.05
        pts = []
        for k in range(10):
            ang = -math.pi / 2 + k * math.pi / 5
            rad = R if k % 2 == 0 else r
            pts.append((ox + rad * math.cos(ang), oy + rad * math.sin(ang)))
        d.polygon(pts, fill=STAR)
    im = im.resize((round(total) + 1, round(size) + 1), Image.LANCZOS)
    c.paste(im, (round(cx - total / 2), round(y)), im)


def qr_google(c, x, y, size, label_size):
    q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, border=2, box_size=20)
    q.add_data(GOOGLE_URL)
    q.make(fit=True)
    img = q.make_image(fill_color=PLUM, back_color=WHITE).convert("RGB").resize((size, size), Image.NEAREST)
    c.paste(img, (x, y))
    st = round(label_size * 1.45)
    stars(c, x + size / 2, y + size + 10, st)
    ImageDraw.Draw(c).text((x + size / 2, y + size + 16 + st), "Avaliações no Google",
                           font=font(MEDIUM, label_size), fill=INK, anchor="ma")


def footer(c, y0, large, cta):
    W, H = c.size
    d = ImageDraw.Draw(c)
    d.rectangle([0, y0, W, H], fill=PLUM)
    cy = y0 + (H - y0) // 2
    s1, s2, sp = (40, 28, 56) if large else (30, 22, 42)
    d.text((60, cy - sp / 2 - 2), NAME, font=font(SERIF, s1 * 1.3), fill=WHITE, anchor="lm")
    d.text((60, cy + sp / 2 + 2), CREDENTIAL, font=font(SERIF_ITALIC, s2 * (1.08 if large else 1.25)), fill=FOOTER_TEXT, anchor="lm")
    ps, ls = (54, 24) if large else (44, 19)
    d.text((W - 60, cy - ps * 0.42), cta, font=font(SEMIBOLD, ls), fill=FOOTER_TEXT, anchor="rb")
    d.text((W - 60, cy + ps * 0.62), PHONE, font=font(BOLD, ps), fill=WHITE, anchor="rb")


# ================================================================ layouts

def square(p):
    """1080x1080: WhatsApp chats and groups."""
    c = Image.new("RGB", (1080, 1080), BACKGROUND)
    watermark(c, 540, 714, 470)
    photo(c, HERE / p["photo"], p["crop_square"], (60, 60, 1020, 470))
    d = ImageDraw.Draw(c)
    if p.get("label"):
        label(d, 84, 84, 20, p["label"])
    hf = font(SEMIBOLD, 46)
    d.text((58, 500), p["title"][0], font=hf, fill=PLUM)
    d.text((58, 556), p["title"][1], font=hf, fill=PLUM)
    sf = font(REGULAR, 22)
    sub = " ".join(p["subtitle"])
    d.text((60, 628), sub, font=sf, fill=MUTED)
    heart(c, 60 + d.textlength(sub, font=sf) + 10, 628 + 14, 22)
    bottom = cards(d, 60, 676, 660, 68, 25, gap=16)
    region(c, d, 60, bottom + 32, 29)
    language_badge(c, d, 1020, 506, 24, 20)
    qr_google(c, 1020 - 236, 592, 236, 18)
    footer(c, 950, False, p["cta"])
    return c


def status(p):
    """1080x1920: WhatsApp Status / Stories."""
    c = Image.new("RGB", (1080, 1920), BACKGROUND)
    watermark(c, 540, 1388, 700)
    photo(c, HERE / p["photo"], p["crop_status"], (60, 60, 1020, 1028))
    d = ImageDraw.Draw(c)
    if p.get("label"):
        label(d, 88, 88, 26, p["label"])
    hf = font(SEMIBOLD, 62)
    d.text((56, 1070), p["title"][0], font=hf, fill=PLUM)
    d.text((56, 1146), p["title"][1], font=hf, fill=PLUM)
    sf = font(REGULAR, 30)
    d.text((60, 1262), p["subtitle"][0], font=sf, fill=MUTED)
    d.text((60, 1300), p["subtitle"][1], font=sf, fill=MUTED)
    heart(c, 60 + d.textlength(p["subtitle"][1], font=sf) + 14, 1300 + 19, 30)
    bottom = cards(d, 60, 1370, 640, 88, 32, gap=18)
    region(c, d, 60, bottom + 40, 34)
    language_badge(c, d, 1020, 1262, 26, 22)
    qr_google(c, 1020 - 280, 1352, 280, 22)
    footer(c, 1740, True, p["cta"])
    return c


# ================================================================ cards
# crop boxes: (left, top, right, bottom) in original photo pixels

LABRADOR_PHOTO = "assets/photos/main-labrador.png"

PIECES = {
    "promo": {
        "file": "promo",
        "photo": LABRADOR_PHOTO,
        "crop_square": (0, 295, 765, 622),
        "crop_status": (0, 120, 765, 892),
        "label": None,
        "title": ["Fisioterapia e Reabilitação", "para Cães e Gatos"],
        "subtitle": ["Atendimento a domicílio,", "personalizado e acolhedor"],
        "cta": "Agende pelo WhatsApp",
    },
    "partnership": {
        "file": "partnership",
        "photo": LABRADOR_PHOTO,
        "crop_square": (0, 295, 765, 622),
        "crop_status": (0, 120, 765, 892),
        "label": "PARCERIA",
        "title": ["Fisioterapia e Reabilitação", "para Cães e Gatos"],
        "subtitle": ["Atendimento a domicílio", "para os seus clientes"],
        "cta": "Fale comigo pelo WhatsApp",
    },
}


if __name__ == "__main__":
    OUTPUT_DIR.mkdir(exist_ok=True)
    selected = sys.argv[1:] or list(PIECES)
    for key in selected:
        p = PIECES[key]
        square(p).save(OUTPUT_DIR / f"{p['file']}-square.png")
        status(p).save(OUTPUT_DIR / f"{p['file']}-status.png")
        print("generated:", p["file"])
