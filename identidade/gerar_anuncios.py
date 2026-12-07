"""
Gerador dos anúncios da Dra. Julia Gross (identidade visual "Ameixa e lavanda").

Uso:
    pip install pillow qrcode numpy
    python gerar_anuncios.py            # gera todas as peças em saida/
    python gerar_anuncios.py parceria   # gera só uma peça

Para criar uma peça nova, copie um bloco de PECAS (lá embaixo) e mude os textos.
Cores, fontes e dados de contato ficam todos no topo deste arquivo.
"""
import math
import sys
from pathlib import Path

import numpy as np
import qrcode
from PIL import Image, ImageDraw, ImageFilter, ImageFont

AQUI = Path(__file__).resolve().parent
SAIDA = AQUI / "saida"

# ---------------------------------------------------------------- dados
NOME = "Dra. Julia Gross"
TITULO = "Médica Veterinária  ·  CRMV/SC 12253"
TELEFONE = "(41) 99654-8614"
REGIAO = "Região de Florianópolis / Sul da Ilha"
GOOGLE_URL = "https://maps.app.goo.gl/WXrHWiCMvnmarcji8"
CASOS = ["Ortopedia", "Neurologia", "Pós-operatório", "Todas as idades"]

# ---------------------------------------------------------------- paleta
FUNDO = (238, 233, 242)        # #EEE9F2 lavanda clara: fundo da peça
AMEIXA = (76, 42, 82)          # #4C2A52 cor principal: títulos, rodapé, borda, QR
TINTA = (46, 32, 50)           # #2E2032 texto principal
APAGADO = (110, 98, 114)       # #6E6272 subtítulos
LINHA = (218, 208, 224)        # #DAD0E0 contorno dos cards
RODAPE_TXT = (226, 210, 232)   # #E2D2E8 texto secundário no rodapé
BRANCO = (255, 255, 255)
ESTRELA = (245, 180, 0)        # #F5B400 estrelas

# ---------------------------------------------------------------- fontes
F = AQUI / "fontes"
REG = F / "inter/Inter-Regular.otf"
MED = F / "inter/Inter-Medium.otf"
SEMI = F / "inter/Inter-SemiBold.otf"
BOLD = F / "inter/Inter-Bold.otf"
SERIFA = F / "crimson-text/CrimsonText-Bold.ttf"
SERIFA_IT = F / "crimson-text/CrimsonText-SemiBoldItalic.ttf"
FA_SOLID = F / "font-awesome/fa-solid-900.ttf"
FA_REGULAR = F / "font-awesome/fa-regular-400.ttf"

A = AQUI / "assets"
LOGO = A / "logo/logo-veterinaria.png"
BANDEIRA_BR = A / "icones/bandeira-brasil.png"
BANDEIRA_US = A / "icones/bandeira-eua.png"


def fonte(path, size):
    return ImageFont.truetype(str(path), int(size))


# ================================================================ peças de design

def foto(c, path, recorte, caixa, borda=8):
    """Foto recortada, com borda na cor principal."""
    x0, y0, x1, y1 = caixa
    im = Image.open(path).convert("RGB").crop(recorte).resize((x1 - x0, y1 - y0), Image.LANCZOS)
    im = im.filter(ImageFilter.UnsharpMask(radius=1.2, percent=45, threshold=2))
    c.paste(im, (x0, y0))
    ImageDraw.Draw(c).rectangle([x0 - borda, y0 - borda, x1 + borda - 1, y1 + borda - 1],
                                outline=AMEIXA, width=borda)


def rotulo(d, x, y, size, texto):
    """Pílula ameixa sobre a foto (ex.: PARCERIA)."""
    f = fonte(SEMI, size)
    track = size * 0.08
    tw = sum(d.textlength(ch, font=f) for ch in texto) + (len(texto) - 1) * track
    px, py = size * 0.9, size * 0.6
    d.rounded_rectangle([x, y, x + tw + 2 * px, y + size * 1.2 + 2 * py], radius=int(size * 1.2), fill=AMEIXA)
    xx = x + px
    for ch in texto:
        d.text((xx, y + py), ch, font=f, fill=BRANCO)
        xx += d.textlength(ch, font=f) + track


def marca_dagua(c, cx, cy, size, forca=0.10):
    """Logo como marca d'água: o branco vira transparente, tinta em ameixa."""
    lg = Image.open(LOGO).convert("RGB").resize((size, size), Image.LANCZOS)
    a = np.asarray(lg).astype(np.float32)
    alpha = np.clip((255 - a.min(axis=2)) / 255 * 1.4, 0, 1) * forca * 255
    rgba = np.zeros((size, size, 4), np.uint8)
    rgba[..., :3] = AMEIXA
    rgba[..., 3] = alpha.astype(np.uint8)
    wm = Image.fromarray(rgba, "RGBA")
    c.paste(wm, (int(cx - size / 2), int(cy - size / 2)), wm)


def coracao(c, x, cy, h):
    """Coraçãozinho só de contorno."""
    f = fonte(FA_REGULAR, h * 4)
    bb = f.getbbox("")
    im = Image.new("RGBA", (bb[2] - bb[0] + 4, bb[3] - bb[1] + 4), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((-bb[0] + 2, -bb[1] + 2), "", font=f, fill=AMEIXA)
    im = im.resize((round(im.width / 4), round(im.height / 4)), Image.LANCZOS)
    c.paste(im, (round(x), round(cy - im.height / 2)), im)


def cards(d, x, y, largura, h, size, gap=14):
    """Os casos atendidos em cards brancos, grade 2x2."""
    cw = (largura - gap) / 2
    f = fonte(MED, size)
    for i, t in enumerate(CASOS):
        cx = x + (i % 2) * (cw + gap)
        cy = y + (i // 2) * (h + gap)
        d.rounded_rectangle([cx, cy, cx + cw, cy + h], radius=int(h * 0.28), fill=BRANCO, outline=LINHA, width=2)
        r = size * 0.17
        d.ellipse([cx + size * 0.75, cy + h / 2 - r, cx + size * 0.75 + 2 * r, cy + h / 2 + r], fill=AMEIXA)
        d.text((cx + size * 1.45, cy + h / 2), t, font=f, fill=TINTA, anchor="lm")
    return y + 2 * h + gap


def pin(c, x, cy, h):
    S = 4
    w = h * 0.72
    im = Image.new("RGBA", (int(w * S) + 4, int(h * S) + 4), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    W = w * S
    r = W / 2
    d.ellipse([0, 0, W, W], fill=AMEIXA)
    d.polygon([(W * 0.08, r * 1.25), (W * 0.92, r * 1.25), (r, h * S)], fill=AMEIXA)
    hr = r * 0.42
    d.ellipse([r - hr, r - hr, r + hr, r + hr], fill=FUNDO)
    im = im.resize((round(w) + 1, round(h) + 1), Image.LANCZOS)
    c.paste(im, (round(x), round(cy - h / 2)), im)
    return w


def regiao(c, d, x, y, size):
    cy = y + size * 0.62
    pw = pin(c, x, cy, size * 1.05)
    d.text((x + pw + size * 0.4, cy), REGIAO, font=fonte(SEMI, size), fill=TINTA, anchor="lm")


def bandeira(path, h):
    im = Image.open(path).convert("RGBA")
    return im.resize((round(im.width * h / im.height), h), Image.LANCZOS)


def selo_idiomas(c, d, direita, topo, size, pad):
    """Pílula 'Consultas em 🇧🇷 ou 🇺🇸'."""
    f = fonte(MED, size)
    br, us = bandeira(BANDEIRA_BR, size), bandeira(BANDEIRA_US, size)
    g = size * 0.4
    partes = [("t", "Consultas em"), ("s", g), ("i", br), ("s", g), ("t", "ou"), ("s", g), ("i", us)]

    def larg(p):
        k, v = p
        return d.textlength(v, font=f) if k == "t" else (v.width if k == "i" else v)

    w = sum(larg(p) for p in partes) + 2 * pad
    h = size * 1.25 + 2 * pad * 0.8
    d.rounded_rectangle([direita - w, topo, direita, topo + h], radius=int(h / 2), fill=BRANCO, outline=AMEIXA, width=2)
    x, cy = direita - w + pad, topo + h / 2
    for p in partes:
        k, v = p
        if k == "t":
            d.text((x, cy), v, font=f, fill=AMEIXA, anchor="lm")
        elif k == "i":
            c.paste(v, (round(x), round(cy - v.height / 2)), v)
        x += larg(p)


def estrelas(c, cx, y, size, n=5, gap=0.25):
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
        d.polygon(pts, fill=ESTRELA)
    im = im.resize((round(total) + 1, round(size) + 1), Image.LANCZOS)
    c.paste(im, (round(cx - total / 2), round(y)), im)


def qr_google(c, x, y, size, label_size):
    q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, border=2, box_size=20)
    q.add_data(GOOGLE_URL)
    q.make(fit=True)
    img = q.make_image(fill_color=AMEIXA, back_color=BRANCO).convert("RGB").resize((size, size), Image.NEAREST)
    c.paste(img, (x, y))
    st = round(label_size * 1.45)
    estrelas(c, x + size / 2, y + size + 10, st)
    ImageDraw.Draw(c).text((x + size / 2, y + size + 16 + st), "Avaliações no Google",
                           font=fonte(MED, label_size), fill=TINTA, anchor="ma")


def rodape(c, y0, grande, chamada):
    W, H = c.size
    d = ImageDraw.Draw(c)
    d.rectangle([0, y0, W, H], fill=AMEIXA)
    cy = y0 + (H - y0) // 2
    s1, s2, sp = (40, 28, 56) if grande else (30, 22, 42)
    d.text((60, cy - sp / 2 - 2), NOME, font=fonte(SERIFA, s1 * 1.3), fill=BRANCO, anchor="lm")
    d.text((60, cy + sp / 2 + 2), TITULO, font=fonte(SERIFA_IT, s2 * (1.08 if grande else 1.25)), fill=RODAPE_TXT, anchor="lm")
    ps, ls = (54, 24) if grande else (44, 19)
    d.text((W - 60, cy - ps * 0.42), chamada, font=fonte(SEMI, ls), fill=RODAPE_TXT, anchor="rb")
    d.text((W - 60, cy + ps * 0.62), TELEFONE, font=fonte(BOLD, ps), fill=BRANCO, anchor="rb")


# ================================================================ layouts

def quadrado(p):
    """1080x1080: mensagens e grupos de WhatsApp."""
    c = Image.new("RGB", (1080, 1080), FUNDO)
    marca_dagua(c, 540, 714, 470)
    foto(c, AQUI / p["foto"], p["recorte_quadrado"], (60, 60, 1020, 470))
    d = ImageDraw.Draw(c)
    if p.get("rotulo"):
        rotulo(d, 84, 84, 20, p["rotulo"])
    hf = fonte(SEMI, 46)
    d.text((58, 500), p["titulo"][0], font=hf, fill=AMEIXA)
    d.text((58, 556), p["titulo"][1], font=hf, fill=AMEIXA)
    sf = fonte(REG, 22)
    sub = " ".join(p["subtitulo"])
    d.text((60, 628), sub, font=sf, fill=APAGADO)
    coracao(c, 60 + d.textlength(sub, font=sf) + 10, 628 + 14, 22)
    fim = cards(d, 60, 676, 660, 68, 25, gap=16)
    regiao(c, d, 60, fim + 32, 29)
    selo_idiomas(c, d, 1020, 506, 24, 20)
    qr_google(c, 1020 - 236, 592, 236, 18)
    rodape(c, 950, False, p["chamada"])
    return c


def status(p):
    """1080x1920: Status do WhatsApp / Stories."""
    c = Image.new("RGB", (1080, 1920), FUNDO)
    marca_dagua(c, 540, 1388, 700)
    foto(c, AQUI / p["foto"], p["recorte_status"], (60, 60, 1020, 1028))
    d = ImageDraw.Draw(c)
    if p.get("rotulo"):
        rotulo(d, 88, 88, 26, p["rotulo"])
    hf = fonte(SEMI, 62)
    d.text((56, 1070), p["titulo"][0], font=hf, fill=AMEIXA)
    d.text((56, 1146), p["titulo"][1], font=hf, fill=AMEIXA)
    sf = fonte(REG, 30)
    d.text((60, 1262), p["subtitulo"][0], font=sf, fill=APAGADO)
    d.text((60, 1300), p["subtitulo"][1], font=sf, fill=APAGADO)
    coracao(c, 60 + d.textlength(p["subtitulo"][1], font=sf) + 14, 1300 + 19, 30)
    fim = cards(d, 60, 1370, 640, 88, 32, gap=18)
    regiao(c, d, 60, fim + 40, 34)
    selo_idiomas(c, d, 1020, 1262, 26, 22)
    qr_google(c, 1020 - 280, 1352, 280, 22)
    rodape(c, 1740, True, p["chamada"])
    return c


# ================================================================ peças
# recortes: (esquerda, topo, direita, base) em pixels da foto original

FOTO_LABRADOR = "assets/fotos/foto-principal-labrador.png"

PECAS = {
    "divulgacao": {
        "arquivo": "Divulgacao",
        "foto": FOTO_LABRADOR,
        "recorte_quadrado": (0, 295, 765, 622),
        "recorte_status": (0, 120, 765, 892),
        "rotulo": None,
        "titulo": ["Fisioterapia e Reabilitação", "para Cães e Gatos"],
        "subtitulo": ["Atendimento a domicílio,", "personalizado e acolhedor"],
        "chamada": "Agende pelo WhatsApp",
    },
    "parceria": {
        "arquivo": "Parceria",
        "foto": FOTO_LABRADOR,
        "recorte_quadrado": (0, 295, 765, 622),
        "recorte_status": (0, 120, 765, 892),
        "rotulo": "PARCERIA",
        "titulo": ["Fisioterapia e Reabilitação", "para Cães e Gatos"],
        "subtitulo": ["Atendimento a domicílio", "para os seus clientes"],
        "chamada": "Fale comigo pelo WhatsApp",
    },
}


if __name__ == "__main__":
    SAIDA.mkdir(exist_ok=True)
    escolha = sys.argv[1:] or list(PECAS)
    for chave in escolha:
        p = PECAS[chave]
        quadrado(p).save(SAIDA / f"{p['arquivo']} - Quadrado.png")
        status(p).save(SAIDA / f"{p['arquivo']} - Status.png")
        print("gerado:", p["arquivo"])
