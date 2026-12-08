"""Builds the blog from posts.py: the index, one page per post, the four-post preview on the
landing page, and the blog entries in sitemap.xml and llms.txt. Run: python3 scripts/blog/build.py"""
import json, math, os, re, sys
from urllib.parse import quote

sys.path.insert(0, os.path.dirname(__file__))
from posts import POSTS

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "site")
BASE = "https://gpulga.github.io/julia/"
MONTHS = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]
WA = "https://wa.me/5548992106721?text="
INTRO = "Orientações sobre reabilitação, cuidados em casa e qualidade de vida para cães e gatos."

landing = open(f"{ROOT}/index.html").read()
SPRITE = "\n".join(re.search(r'<symbol id="%s".*?</symbol>' % i, landing, re.S).group(0)
                   for i in ("i-whatsapp-logo", "i-whatsapp-fill", "i-instagram-logo", "i-google-logo", "i-map-pin", "i-house-line"))


def words(post):
    text = " ".join(b[1] if isinstance(b[1], str) else " ".join(b[1]) for b in post["body"])
    return len(re.sub(r"<[^>]+>", "", text).split())


POSTS.sort(key=lambda x: x["date"], reverse=True)
for p in POSTS:
    y, m, d = map(int, p["date"].split("-"))
    p["date_pt"] = f"{d} de {MONTHS[m - 1]} de {y}"
    p["min"] = max(1, math.ceil(words(p) / 200))
    p["url"] = f"{BASE}blog/{p['slug']}/"


def wa_link(text):
    return WA + quote(text, safe="")


def og(post):
    """Share image: JPEG copy of the cover (WhatsApp and social previews), written by illustrate.py."""
    return f"blog/og/{post['slug']}.jpg"


def head(title, desc, canonical, p, jsonld, og_img, preload_img=None):
    ld = "\n".join(f'  <script type="application/ld+json">\n{json.dumps(j, ensure_ascii=False, indent=2)}\n  </script>' for j in jsonld)
    pre = f'\n  <link rel="preload" as="image" href="{preload_img}">' if preload_img else ""
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <meta name="theme-color" content="#4C2A52">
  <link rel="canonical" href="{canonical}">

  <meta property="og:type" content="article">
  <meta property="og:url" content="{canonical}">
  <meta property="og:locale" content="pt_BR">
  <meta property="og:site_name" content="Fisio Vet Floripa">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:image" content="{BASE}img/{og_img}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="800">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:image" content="{BASE}img/{og_img}">

  <link rel="icon" href="{p}favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="{p}apple-touch-icon.png">
  <link rel="preload" as="font" type="font/woff2" href="{p}fonts/dm-sans-latin.woff2" crossorigin>
  <link rel="preload" as="font" type="font/woff2" href="{p}fonts/lora-latin.woff2" crossorigin>
  <link rel="stylesheet" href="{p}css/style.css">{pre}
{ld}
</head>
<body>
<a class="skip-link" href="#conteudo">Pular para o conteúdo</a>

<svg xmlns="http://www.w3.org/2000/svg" style="display:none">
{SPRITE}
</svg>
"""


def header(p, current):
    cur = ' aria-current="page"' if current == "index" else ' aria-current="true"'
    return f"""
<div class="topbar">
  <div class="wrap topbar__inner">
    <ul class="topbar__info" role="list" aria-label="Contato">
      <li><a href="{wa_link(GREETING)}" rel="noopener" target="_blank"><svg class="icon" aria-hidden="true"><use href="#i-whatsapp-logo"/></svg>(48) 99210-6721<span class="visually-hidden"> (abre em nova aba)</span></a></li>
      <li class="topbar__more"><svg class="icon" aria-hidden="true"><use href="#i-map-pin"/></svg>Florianópolis, SC</li>
      <li class="topbar__more topbar__visit"><svg class="icon" aria-hidden="true"><use href="#i-house-line"/></svg>Atendimento a domicílio com horário marcado</li>
    </ul>
    <div class="topbar__social">
      <a href="https://www.instagram.com/juliagrossvet/" rel="noopener" target="_blank" aria-label="Instagram (abre em nova aba)"><svg class="icon" aria-hidden="true"><use href="#i-instagram-logo"/></svg></a>
      <a href="https://maps.app.goo.gl/WXrHWiCMvnmarcji8" rel="noopener" target="_blank" aria-label="Avaliações no Google (abre em nova aba)"><svg class="icon" aria-hidden="true"><use href="#i-google-logo"/></svg></a>
    </div>
  </div>
</div>
<header class="site-header">
  <div class="wrap site-header__inner">
    <a class="brand" href="{p}" aria-label="Fisio Vet Floripa, M.V. Julia Gross, início">
      <img src="{p}img/logo-mark-light.svg" alt="" width="66" height="44">
      <span class="signature">
        <span class="signature__name">Fisio Vet Floripa</span>
        <span class="signature__title">M.V. Julia Gross</span>
      </span>
    </a>
    <nav class="nav" aria-label="Seções">
      <a href="{p}#servicos">Serviços</a>
      <a href="{p}#como-funciona">Como funciona</a>
      <a href="{p}#sobre">Sobre</a>
      <a href="{p}#regiao">Região</a>
      <a href="{p}#duvidas">Dúvidas</a>
      <a class="nav__blog" href="{p}blog/"{cur}>Blog</a>
    </nav>
    <nav class="lang-switch" aria-label="Idioma">
      <a href="{p}" hreflang="pt-BR" lang="pt-BR" aria-current="page">PT<span class="visually-hidden"> · Português</span></a>
      <a href="{p}en/" hreflang="en" lang="en">EN<span class="visually-hidden"> · English</span></a>
    </nav>
    <a class="btn btn--small btn--whatsapp" href="{wa_link(GREETING)}" rel="noopener" target="_blank"><svg class="icon" aria-hidden="true"><use href="#i-whatsapp-logo"/></svg>WhatsApp<span class="visually-hidden"> (abre em nova aba)</span></a>
  </div>
</header>
"""


def cta(p, message):
    return f"""
  <section class="section cta cta--text" aria-labelledby="contato-title">
    <div class="wrap">
      <div class="stack">
        <h2 id="contato-title">Vamos conversar sobre o seu pet?</h2>
        <p>Me conte o que está acontecendo. Respondo pelo WhatsApp e combinamos a primeira avaliação na sua casa.</p>
        <div class="cta__action">
          <a class="btn btn--whatsapp" href="{wa_link(message)}" rel="noopener" target="_blank"><svg class="icon" aria-hidden="true"><use href="#i-whatsapp-logo"/></svg>Conversar pelo WhatsApp<span class="visually-hidden"> (abre em nova aba)</span></a>
          <p class="cta__number">WhatsApp (48) 99210-6721</p>
        </div>
      </div>
    </div>
  </section>
"""


def footer(p, message):
    return f"""
<footer class="site-footer">
  <div class="wrap site-footer__inner">
    <div class="brand">
      <img src="{p}img/logo-mark-light.svg" alt="" width="72" height="48">
      <div class="signature signature--footer">
        <span class="signature__name">Fisio Vet Floripa</span>
        <span class="signature__title">M.V. Julia Gross · CRMV/SC 12253</span>
      </div>
    </div>
    <p>Fisioterapia e reabilitação para cães e gatos a domicílio, em Florianópolis.</p>
    <nav class="social" aria-label="Redes">
      <a href="https://www.instagram.com/juliagrossvet/" rel="noopener" target="_blank" aria-label="Instagram (abre em nova aba)"><svg class="icon" aria-hidden="true"><use href="#i-instagram-logo"/></svg></a>
      <a href="https://maps.app.goo.gl/WXrHWiCMvnmarcji8" rel="noopener" target="_blank" aria-label="Avaliações no Google (abre em nova aba)"><svg class="icon" aria-hidden="true"><use href="#i-google-logo"/></svg></a>
    </nav>
  </div>
  <nav class="wrap site-footer__nav" aria-label="Rodapé"><a href="{p}#servicos">Serviços</a><a href="{p}#como-funciona">Como funciona</a><a href="{p}#sobre">Sobre</a><a href="{p}#regiao">Região</a><a href="{p}#duvidas">Dúvidas</a><a href="{p}blog/">Blog</a></nav>
  <div class="wrap site-footer__legal">
    <p>© 2026 M.V. Julia Gross. Todos os direitos reservados. · <a href="{p}privacidade/">Política de privacidade</a> · <a href="{p}termos/">Termos de uso</a></p>
    <p><a href="{wa_link(GREETING)}" rel="noopener" target="_blank">WhatsApp (48) 99210-6721<span class="visually-hidden"> (abre em nova aba)</span></a> · Florianópolis, SC</p>
  </div>
</footer>

<a class="whatsapp-float" href="{wa_link(message)}" rel="noopener" target="_blank" aria-label="Conversar pelo WhatsApp (abre em nova aba)"><svg aria-hidden="true"><use href="#i-whatsapp-fill"/></svg></a>
</body>
</html>
"""


def img(p, post, cls="", lazy=True, alt=True):
    a = post["alt"] if alt else ""
    load = ' loading="lazy"' if lazy else ' fetchpriority="high"'
    return f'<img src="{p}img/{post["image"]}" width="{post["w"]}" height="{post["h"]}"{load} alt="{a}" style="object-position: {post["pos"]}">'


def mini(p, post, level="h3"):
    return f"""<li class="post-mini">
          <div class="post-media">{img(p, post, alt=False)}</div>
          <div>
            <{level}><a href="{p}blog/{post['slug']}/">{post['title']}</a></{level}>
            <p class="post-meta">{post['min']} min de leitura</p>
          </div>
        </li>"""


GREETING = "Olá, Julia! Vim pelo site e gostaria de agendar uma avaliação."
PUBLISHER = {"@type": "VeterinaryCare", "@id": BASE + "#practice", "name": "M.V. Julia Gross · Fisioterapia Veterinária", "url": BASE, "logo": BASE + "img/logo.png"}
AUTHOR = {"@type": "Person", "name": "Julia Gross", "honorificPrefix": "M.V.", "jobTitle": "Médica Veterinária", "url": BASE + "#sobre"}

# ---------- blog index ----------
p = "../"
rows = "\n".join(f"""      <li class="post-row">
        <div class="post-media">{img(p, post, alt=False)}</div>
        <div class="post-row__text">
          <h2><a href="{post['slug']}/">{post['title']}</a></h2>
          <p class="post-meta">Por Julia Gross · <time datetime="{post['date']}">{post['date_pt']}</time> · {post['min']} min de leitura</p>
          <p>{post['excerpt']}</p>
        </div>
      </li>""" for post in POSTS)
blog_ld = [{
    "@context": "https://schema.org", "@type": "Blog", "@id": BASE + "blog/#blog", "name": "Blog · M.V. Julia Gross",
    "description": INTRO, "url": BASE + "blog/", "inLanguage": "pt-BR", "publisher": PUBLISHER,
    "blogPost": [{"@type": "BlogPosting", "headline": x["title"], "url": x["url"], "datePublished": x["date"], "image": BASE + "img/" + x["image"], "author": AUTHOR} for x in POSTS],
}, {
    "@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Início", "item": BASE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": BASE + "blog/"}]}]
html = head("Blog · Fisioterapia Veterinária | Fisio Vet Floripa",
            "Artigos da M.V. Julia Gross sobre fisioterapia veterinária: pós-operatório, pets idosos, cinesioterapia, eletroterapia e laserterapia, e o atendimento a domicílio.",
            BASE + "blog/", p, blog_ld, og(POSTS[0]))
html += header(p, "index")
html += f"""
<main id="conteudo">
  <section class="section section--white blog-index">
    <div class="wrap">
      <div class="page-head">
        <h1>Blog</h1>
        <p class="lead">{INTRO}</p>
      </div>
      <ol class="post-rows" role="list">
{rows}
      </ol>
    </div>
  </section>
{cta(p, GREETING)}
</main>
"""
html += footer(p, GREETING)
os.makedirs(f"{ROOT}/blog", exist_ok=True)
open(f"{ROOT}/blog/index.html", "w").write(html)


# ---------- posts ----------
def render_body(blocks):
    out = []
    for kind, val in blocks:
        if kind in ("p", "h2"):
            out.append(f"<{kind}>{val}</{kind}>")
        else:
            items = "\n".join(f"            <li>{i}</li>" for i in val)
            out.append(f"<{kind}>\n{items}\n          </{kind}>")
    return "\n          ".join(out)


p = "../../"
for i, post in enumerate(POSTS):
    others = [POSTS[(i + k) % len(POSTS)] for k in (1, 2, 3)]
    msg = f"Olá, Julia! Vim pelo site, li o artigo \"{post['short']}\" e gostaria de agendar uma avaliação."
    ld = [{
        "@context": "https://schema.org", "@type": "BlogPosting", "@id": post["url"] + "#post",
        "headline": post["title"], "description": post["excerpt"], "image": [BASE + "img/" + post["image"]],
        "datePublished": post["date"], "dateModified": post["date"], "inLanguage": "pt-BR", "wordCount": words(post),
        "mainEntityOfPage": post["url"], "author": AUTHOR, "publisher": PUBLISHER, "isPartOf": {"@id": BASE + "blog/#blog"},
    }, {
        "@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Início", "item": BASE},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": BASE + "blog/"},
            {"@type": "ListItem", "position": 3, "name": post["short"], "item": post["url"]}]}]
    html = head(f"{post['title']} | Fisio Vet Floripa", post["excerpt"], post["url"], p, ld, og(post), preload_img=f"{p}img/{post['image']}")
    html += header(p, "post")
    related = "\n        ".join(mini(p, o) for o in others)
    html += f"""
<main id="conteudo">
  <article class="section section--white article">
    <div class="wrap article__wrap">
      <nav class="breadcrumb" aria-label="Trilha">
        <ol>
          <li><a href="{p}">Início</a></li>
          <li><a href="../">Blog</a></li>
          <li aria-current="page">{post['short']}</li>
        </ol>
      </nav>
      <h1>{post['title']}</h1>
      <p class="article__meta">Por Julia Gross · <time datetime="{post['date']}">{post['date_pt']}</time> · {post['min']} min de leitura</p>
      <figure class="article__cover">{img(p, post, lazy=False)}</figure>
      <div class="prose">
          {render_body(post['body'])}
      </div>
      <div class="signature sign-off article__author">
        <img class="sign-off__seal" src="{p}img/vet-symbol-seal.png" width="52" height="52" loading="lazy" alt="">
        <span class="signature__name">M.V. Julia Gross</span>
        <span class="signature__title">Fisioterapia Veterinária · CRMV/SC 12253</span>
      </div>
      <p class="article__note">Este conteúdo é informativo e não substitui a avaliação de um médico veterinário.</p>
    </div>
  </article>

  <section class="section related" aria-labelledby="related-title">
    <div class="wrap">
      <h2 id="related-title">Leia também</h2>
      <ul class="post-list" role="list">
        {related}
      </ul>
      <p class="blog-more"><a href="../">Todos os artigos</a></p>
    </div>
  </section>
{cta(p, msg)}
</main>
"""
    html += footer(p, msg)
    os.makedirs(f"{ROOT}/blog/{post['slug']}", exist_ok=True)
    open(f"{ROOT}/blog/{post['slug']}/index.html", "w").write(html)

# ---------- landing preview ----------
p = ""
preview = f"""<section id="blog" class="section section--compact" aria-labelledby="blog-title">
    <div class="wrap blog-band">
      <div class="blog-band__intro">
        <h2 id="blog-title">Blog</h2>
        <p>{INTRO}</p>
        <p class="blog-more"><a class="btn" href="blog/">Ver todos os artigos</a></p>
      </div>
      <ul class="post-list post-list--grid" role="list">
        {chr(10).join('        ' + mini(p, x) for x in POSTS[:4]).strip()}
      </ul>
    </div>
  </section>

  """
t = landing
# The band sits after the closing call to action, so the last ask is not crowded by five exits.
t = re.sub(r'  <section id="blog".*?</section>\n\n', '', t, flags=re.S)
a = '\n</main>'
assert t.count(a) == 1
t = t.replace(a, '\n  ' + preview.rstrip() + '\n' + a)
open(f"{ROOT}/index.html", "w").write(t)

# ---------- sitemap ----------
sm = open(f"{ROOT}/sitemap.xml").read()
sm = re.sub(r'\s*<url>\s*<loc>https://gpulga\.github\.io/julia/blog/.*?</url>', '', sm, flags=re.S)
entries = [(BASE + "blog/", POSTS[0]["date"], [BASE + "img/" + x["image"] for x in POSTS])] + [(x["url"], x["date"], [BASE + "img/" + x["image"]]) for x in POSTS]
add = "".join(f"\n  <url>\n    <loc>{u}</loc>\n    <lastmod>{d}</lastmod>" + "".join(f"\n    <image:image>\n      <image:loc>{im}</image:loc>\n    </image:image>" for im in ims) + "\n  </url>" for u, d, ims in entries)
sm = sm.replace("\n</urlset>", add + "\n</urlset>")
open(f"{ROOT}/sitemap.xml", "w").write(sm)

# ---------- llms.txt ----------
ll = open(f"{ROOT}/llms.txt").read()
ll = re.sub(r"\n## Blog \(Portuguese\)\n.*?(?=\n## |\Z)", "", ll, flags=re.S).rstrip("\n") + "\n"
ll += "\n## Blog (Portuguese)\n\n" + "\n".join(f"- [{x['title']}]({x['url']}): {x['excerpt']}" for x in POSTS) + "\n"
open(f"{ROOT}/llms.txt", "w").write(ll)

for x in POSTS:
    print(x["slug"], words(x), "words", x["min"], "min")
