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
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
OUTPUT_DIR = HERE / "output"

# ---------------------------------------------------------------- data
NAME = "M.V. Julia Gross"
CREDENTIAL = "Fisioterapia Veterinária  ·  CRMV/SC 12253"
PHONE = "(48) 99210-6721"
REGION = "Região de Florianópolis / Sul da Ilha"
GOOGLE_URL = "https://maps.app.goo.gl/WXrHWiCMvnmarcji8"
SITE = "fisiovetfloripa.com.br"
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
FLAG_BR = ASSETS / "icons/flag-brazil.png"
FLAG_US = ASSETS / "icons/flag-usa.png"


# Layouts are written in 1080-wide design units; the cards render at K times that size
# (2160x2160 and 2160x3840), so text, icons and the QR code stay sharp when zoomed or printed.
K = 2


def k(v):
    return v * K


def font(path, size):
    return ImageFont.truetype(str(path), int(size))


# ================================================================ building blocks

def leaf_mask(w, h, big, small, inset=0):
    """The site's 'leaf' shape: large round corners top-left and bottom-right, small ones on the others."""
    S = 4
    m = Image.new("L", (w * S, h * S), 0)
    d = ImageDraw.Draw(m)
    i = inset * S
    radii = {"tl": big, "tr": small, "br": big, "bl": small}
    x0, y0, x1, y1 = i, i, w * S - i, h * S - i
    d.rectangle([x0, y0, x1, y1], fill=255)
    for corner, r in radii.items():
        r = max(1, (r - inset) * S)
        cx = x0 if corner in ("tl", "bl") else x1 - 2 * r
        cy = y0 if corner in ("tl", "tr") else y1 - 2 * r
        # clear the corner square, then put the quarter circle back
        sx = x0 if corner in ("tl", "bl") else x1 - r
        sy = y0 if corner in ("tl", "tr") else y1 - r
        d.rectangle([sx, sy, sx + r, sy + r], fill=0)
        d.ellipse([cx, cy, cx + 2 * r, cy + 2 * r], fill=255)
    return m.resize((w, h), Image.LANCZOS)


def photo(c, path, crop_box, box, big):
    """Cropped photo in the leaf shape, with a thin plum outline set off from it (as on the site)."""
    x0, y0, x1, y1 = (round(v) for v in box)
    w, h = x1 - x0, y1 - y0
    small, gap, line = k(18), k(12), k(3)
    im = Image.open(path).convert("RGB").crop(crop_box).resize((w, h), Image.LANCZOS)
    im = im.filter(ImageFilter.UnsharpMask(radius=1.2 * K, percent=40, threshold=2))
    c.paste(im, (x0, y0), leaf_mask(w, h, big, small))
    o = gap + line
    ring = ImageChops.subtract(
        leaf_mask(w + 2 * o, h + 2 * o, big + o, small + o),
        leaf_mask(w + 2 * o, h + 2 * o, big + o, small + o, inset=line),
    )
    c.paste(Image.new("RGB", ring.size, PLUM), (x0 - o, y0 - o), ring)


def label(d, right, y, size, text):
    """Plum pill over the photo's top-right corner (e.g. PARCERIA)."""
    f = font(SEMIBOLD, size)
    track = size * 0.08
    tw = sum(d.textlength(ch, font=f) for ch in text) + (len(text) - 1) * track
    px, py = size * 0.9, size * 0.6
    x = right - tw - 2 * px
    d.rounded_rectangle([x, y, x + tw + 2 * px, y + size * 1.2 + 2 * py], radius=int(size * 1.2), fill=PLUM)
    xx = x + px
    for ch in text:
        d.text((xx, y + py), ch, font=f, fill=WHITE)
        xx += d.textlength(ch, font=f) + track


# One paw from the site's paw-pattern.svg (100-unit box): four toes and the pad.
TOES = [(22, 40, 9, 12, -25), (39.5, 22, 9.5, 13, -8), (60.5, 22, 9.5, 13, 8), (78, 40, 9, 12, 25)]
PAD = [((50, 48), (38, 48), (24, 62), (23, 74)), ((23, 74), (22, 85), (30, 90), (38, 88)),
       ((38, 88), (43, 87), (46, 85), (50, 85)), ((50, 85), (54, 85), (57, 87), (62, 88)),
       ((62, 88), (70, 90), (78, 85), (77, 74)), ((77, 74), (76, 62), (62, 48), (50, 48))]
# The site's 640-unit tile: translate (x, y), rotation, scale. Rotation is around the paw's center.
PAWS = [(40, 50, -20, 0.92), (300, 30, 15, 0.6), (500, 150, 25, 1.0), (170, 300, -35, 0.76),
        (420, 400, 10, 0.84), (60, 500, 30, 0.66), (300, 540, -10, 0.54)]


def _paw_shapes():
    """The paw as polygons in its 100-unit box."""
    shapes = []
    for cx, cy, rx, ry, rot in TOES:
        a = math.radians(rot)
        pts = []
        for i in range(48):
            th = 2 * math.pi * i / 48
            ex, ey = rx * math.cos(th), ry * math.sin(th)
            pts.append((cx + ex * math.cos(a) - ey * math.sin(a), cy + ex * math.sin(a) + ey * math.cos(a)))
        shapes.append(pts)
    pad = []
    for p0, p1, p2, p3 in PAD:
        for i in range(16):
            s = i / 16
            u = 1 - s
            pad.append(tuple(u ** 3 * p0[j] + 3 * u * u * s * p1[j] + 3 * u * s * s * p2[j] + s ** 3 * p3[j] for j in (0, 1)))
    shapes.append(pad)
    return shapes


def paws(c, tile, strength=0.06):
    """The site's paw watermark, tiled over the whole card in plum at low opacity."""
    W, H = c.size
    S = 2
    m = Image.new("L", (W * S, H * S), 0)
    d = ImageDraw.Draw(m)
    unit = tile / 640 * S
    shapes = _paw_shapes()
    for ty in range(0, math.ceil(H / tile) + 1):
        for tx in range(0, math.ceil(W / tile) + 1):
            for px, py, rot, sc in PAWS:
                a = math.radians(rot)
                ctr = 50 * sc  # rotation center, as in the SVG: rotate(r, 50*s, 50*s) after scale(s)
                for shape in shapes:
                    pts = []
                    for x, y in shape:
                        x, y = x * sc - ctr, y * sc - ctr
                        x, y = x * math.cos(a) - y * math.sin(a) + ctr, x * math.sin(a) + y * math.cos(a) + ctr
                        pts.append(((tx * 640 + px + x) * unit, (ty * 640 + py + y) * unit))
                    d.polygon(pts, fill=255)
    m = m.resize((W, H), Image.LANCZOS).point(lambda v: round(v * strength))
    c.paste(Image.new("RGB", (W, H), PLUM), (0, 0), m)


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
        d.rounded_rectangle([cx, cy, cx + cw, cy + h], radius=int(h * 0.28), fill=WHITE, outline=LINE, width=k(2))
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


def site(c, d, x, y, size):
    """Globe icon and the site address, aligned with the region line above it."""
    cy = y + size * 0.62
    f = font(FA_SOLID, size * 0.95)
    gw = d.textlength("\uf0ac", font=f)
    d.text((x + (size * 0.76 - gw) / 2, cy), "\uf0ac", font=f, fill=PLUM, anchor="lm")
    d.text((x + size * 0.76 + size * 0.4, cy), SITE, font=font(SEMIBOLD, size), fill=PLUM, anchor="lm")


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
    d.rounded_rectangle([right - w, top, right, top + h], radius=int(h / 2), fill=WHITE, outline=PLUM, width=2 * K)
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
    stars(c, x + size / 2, y + size + k(10), st)
    ImageDraw.Draw(c).text((x + size / 2, y + size + k(16) + st), "Avaliações no Google",
                           font=font(MEDIUM, label_size), fill=INK, anchor="ma")


def footer(c, y0, large, cta):
    W, H = c.size
    d = ImageDraw.Draw(c)
    d.rectangle([0, y0, W, H], fill=PLUM)
    cy = y0 + (H - y0) // 2
    s1, s2, sp = (k(v) for v in ((40, 28, 56) if large else (30, 22, 42)))
    m = k(60)
    d.text((m, cy - sp / 2 - k(2)), NAME, font=font(SERIF, s1 * 1.3), fill=WHITE, anchor="lm")
    d.text((m, cy + sp / 2 + k(2)), CREDENTIAL, font=font(SERIF_ITALIC, s2 * (1.08 if large else 1.25)), fill=FOOTER_TEXT, anchor="lm")
    ps, ls = (k(v) for v in ((54, 24) if large else (44, 19)))
    d.text((W - m, cy - ps * 0.42), cta, font=font(SEMIBOLD, ls), fill=FOOTER_TEXT, anchor="rb")
    d.text((W - m, cy + ps * 0.62), PHONE, font=font(BOLD, ps), fill=WHITE, anchor="rb")


# ================================================================ layouts

def square(p):
    """1080x1080 design (rendered at K times): WhatsApp chats and groups."""
    c = Image.new("RGB", (k(1080), k(1080)), BACKGROUND)
    paws(c, k(560))
    photo(c, HERE / p["photo"], p["crop_square"], (k(76), k(76), k(1004), k(452)), big=k(120))
    d = ImageDraw.Draw(c)
    if p.get("label"):
        label(d, k(984), k(96), k(20), p["label"])
    hf = font(SEMIBOLD, k(46))
    d.text((k(58), k(498)), p["title"][0], font=hf, fill=PLUM)
    d.text((k(58), k(554)), p["title"][1], font=hf, fill=PLUM)
    sf = font(REGULAR, k(22))
    sub = " ".join(p["subtitle"])
    d.text((k(60), k(624)), sub, font=sf, fill=MUTED)
    heart(c, k(60) + d.textlength(sub, font=sf) + k(10), k(624 + 14), k(22))
    bottom = cards(d, k(60), k(668), k(660), k(64), k(25), gap=k(14))
    region(c, d, k(60), bottom + k(24), k(28))
    site(c, d, k(60), bottom + k(70), k(28))
    language_badge(c, d, k(1020), k(504), k(24), k(20))
    qr_google(c, k(1020 - 236), k(588), k(236), k(18))
    footer(c, k(950), False, p["cta"])
    return c


def status(p):
    """1080x1920 design (rendered at K times): WhatsApp Status / Stories."""
    c = Image.new("RGB", (k(1080), k(1920)), BACKGROUND)
    paws(c, k(640))
    photo(c, HERE / p["photo"], p["crop_status"], (k(76), k(76), k(1004), k(1004)), big=k(240))
    d = ImageDraw.Draw(c)
    if p.get("label"):
        label(d, k(980), k(104), k(26), p["label"])
    hf = font(SEMIBOLD, k(62))
    d.text((k(56), k(1062)), p["title"][0], font=hf, fill=PLUM)
    d.text((k(56), k(1138)), p["title"][1], font=hf, fill=PLUM)
    sf = font(REGULAR, k(30))
    d.text((k(60), k(1250)), p["subtitle"][0], font=sf, fill=MUTED)
    d.text((k(60), k(1288)), p["subtitle"][1], font=sf, fill=MUTED)
    heart(c, k(60) + d.textlength(p["subtitle"][1], font=sf) + k(14), k(1288 + 19), k(30))
    bottom = cards(d, k(60), k(1356), k(640), k(84), k(32), gap=k(18))
    region(c, d, k(60), bottom + k(36), k(34))
    site(c, d, k(60), bottom + k(92), k(34))
    language_badge(c, d, k(1020), k(1250), k(26), k(22))
    qr_google(c, k(1020 - 280), k(1340), k(280), k(22))
    footer(c, k(1740), True, p["cta"])
    return c


# ================================================================ cards
# crop boxes: (left, top, right, bottom) in original photo pixels

# Julia with a black dog on the peanut ball, the site's hero photo since 13/12/2026 (Julia asked for it on the cards).
PHOTO = "assets/photos/garden-peanut-ball-original.jpg"

PIECES = {
    "promo": {
        "file": "promo",
        "photo": PHOTO,
        "crop_square": (0, 960, 3120, 2224),
        "crop_status": (90, 800, 3030, 3740),
        "label": None,
        "title": ["Fisioterapia e Reabilitação", "para Cães e Gatos"],
        "subtitle": ["Atendimento a domicílio,", "personalizado e acolhedor"],
        "cta": "Agende pelo WhatsApp",
    },
    "partnership": {
        "file": "partnership",
        "photo": PHOTO,
        "crop_square": (0, 960, 3120, 2224),
        "crop_status": (90, 800, 3030, 3740),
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
