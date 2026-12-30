#!/usr/bin/env python3
"""Publica las entradas de tools/blog/posts.json en la web de Skyline.
Uso: python3 tools/blog/build_blog.py   (desde la raíz del repo)
- Crea blog/<slug>/index.html con la plantilla de una entrada existente.
- Agrega la tarjeta al índice /blog/ y actualiza las 3 últimas en la portada.
- Agrega la URL al sitemap.xml y regenera /blog/feed.xml (RSS).
- Imprime las URL nuevas (para IndexNow / Search Console).
"""
import json, re, html, pathlib, datetime
ROOT = pathlib.Path(__file__).resolve().parents[2]
BASE = "https://www.skylineconstructions.build"
TPL = ROOT / "blog/credito-hipotecario-ecuador-2026-opciones/index.html"
TPL_SLUG = "credito-hipotecario-ecuador-2026-opciones"
posts = json.loads((ROOT / "tools/blog/posts.json").read_text(encoding="utf-8"))
posts.sort(key=lambda p: p["date"], reverse=True)
LABEL = {"/services/socio-inmobiliario/": ("Socio estratégico", "Socio estratégico para tu terreno: un proyecto con ganancia compartida", "masterplan"),
 "/services/gestion-proyectos/": ("Dirección de proyectos", "Dirección y gerencia de proyectos de construcción en Quito y Ecuador", "equipo-obra"),
 "/services/corretaje/": ("Corretaje", "Corretaje inmobiliario en Quito, Manta y Tonsupa: venta y arriendo", "venta"),
 "/monteza/": ("Monteza Residences", "Departamentos en preventa en Quito norte: Monteza Residences", "monteza/fachada-a"),
 "/zonas/quito/": ("Zonas", "Constructora y socio inmobiliario en Quito", "quito"),
 "/zonas/ibarra/": ("Zonas", "Constructora y proyectos inmobiliarios en Ibarra", "masterplan-negro"),
 "/zonas/ambato/": ("Zonas", "Constructora y proyectos inmobiliarios en Ambato", "planos"),
 "/zonas/manta/": ("Zonas", "Constructora en Manta: proyectos frente al mar", "torre-tarde"),
 "/zonas/tonsupa/": ("Zonas", "Proyectos inmobiliarios y corretaje en Tonsupa", "terrazas")}
esc = lambda s: html.escape(s, quote=True)

def card(href, cat, title, img, txt):
    return (f'<a class="card" href="{href}"><div class="ph"><img src="/assets/img/{img}-sm.webp" alt="{esc(title)}" loading=lazy decoding=async></div>'
            f'<div class="body"><span class="cat">{esc(cat)}</span><h3>{esc(title)}</h3><p>{esc(txt[:128])}…</p></div></a>')

def post_card(p):
    return card(f"/blog/{p['slug']}/", p["cat"], p["title"], p["img"], p["desc"])

tpl = TPL.read_text(encoding="utf-8")
new_urls = []
for p in posts:
    out = ROOT / "blog" / p["slug"] / "index.html"
    url = f"{BASE}/blog/{p['slug']}/"
    if out.exists():
        continue
    s = tpl
    head, rest = s.split("</head>", 1)
    head = re.sub(r"<title>.*?</title>", f"<title>{esc(p['seo_title'])}</title>", head)
    head = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + esc(p["desc"]), head)
    head = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + esc(p["seo_title"]), head)
    head = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + esc(p["desc"]), head)
    head = head.replace('<meta property="og:type" content="website">', '<meta property="og:type" content="article">')
    head = head.replace(f"/blog/{TPL_SLUG}/", f"/blog/{p['slug']}/")
    head = re.sub(r'(og:image" content=")[^"]*', lambda m: m.group(1) + f"{BASE}/assets/img/{p['img']}.webp", head)
    ld = {"@context": "https://schema.org", "@type": "NewsArticle" if p["cat"] == "Noticias" else "Article",
          "headline": p["title"][:110], "description": p["desc"], "datePublished": p["date"], "dateModified": p["date"],
          "inLanguage": "es-EC", "keywords": p.get("keywords", ""),
          "author": {"@type": "Organization", "name": "Equipo Skyline Constructions", "url": BASE + "/nosotros/"},
          "publisher": {"@type": "Organization", "name": "Skyline Constructions", "logo": {"@type": "ImageObject", "url": BASE + "/assets/logo/skyline-icono-app.png"}},
          "image": f"{BASE}/assets/img/{p['img']}.webp", "mainEntityOfPage": url,
          "about": [LABEL[r][0] for r in p.get("related", []) if r in LABEL],
          "citation": [u for _, u in p.get("sources", [])]}
    head = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>", head, count=1, flags=re.S)
    if 'application/rss+xml' not in head:
        head += f'<link rel="alternate" type="application/rss+xml" title="Skyline Constructions · Blog" href="{BASE}/blog/feed.xml">'
    s = head + "</head>" + rest
    d = datetime.date.fromisoformat(p["date"]).strftime("%d/%m/%Y")
    s = re.sub(r'(<div class="crumbs"><a href="/">Inicio</a> / <a href="/blog/">Conocimiento</a> / )[^<]*', lambda m: m.group(1) + esc(p["cat"]), s, count=1)
    s = re.sub(r'(<section class="phero">.*?<span class="kicker">)[^<]*', lambda m: m.group(1) + esc(p["cat"]), s, count=1, flags=re.S)
    s = re.sub(r'(<h1[^>]*>).*?(</h1>)', lambda m: m.group(1) + esc(p["title"]) + m.group(2), s, count=1, flags=re.S)
    s = re.sub(r'(</h1><p class="lead">).*?(</p>)', lambda m: m.group(1) + esc(p["desc"]) + m.group(2), s, count=1, flags=re.S)
    s = re.sub(r'Equipo Skyline · \d\d/\d\d/\d{4}', f'Equipo Skyline · <time datetime="{p["date"]}">{d}</time>', s, count=1)
    s = re.sub(r'<img class="cover" src="[^"]*" alt="[^"]*">', f'<img class="cover" src="/assets/img/{p["img"]}.webp" alt="{esc(p["title"])}">', s, count=1)
    src = "".join(f'<li><a href="{u}" target="_blank" rel="noopener nofollow">{esc(n)}</a></li>' for n, u in p.get("sources", []))
    rel = " · ".join(f'<a href="{r}">{esc(LABEL[r][0])}</a>' for r in p.get("related", []) if r in LABEL)
    body = (p["body"] + (f'<h2>Fuentes</h2><ul class="fuentes">{src}</ul>' if src else "")
            + f'<p class="meta">Servicios relacionados: {rel}</p>'
            + '<p class="meta">Contenido informativo. Precios, tasas y condiciones pueden cambiar: confírmalos con la entidad o con un asesor antes de decidir. Oficina en Quito, Ecuador.</p>')
    s = re.sub(r'(<section class="sec"><article class="wrap art">).*?(<div class="note">)', lambda m: m.group(1) + body + m.group(2), s, count=1, flags=re.S)
    s = re.sub(r'<div class="note">.*?</div></article>', '<div class="note">¿Quieres aplicarlo a tu caso? Escríbenos por WhatsApp al +593 96 300 2600 o agenda una asesoría gratuita: te respondemos con números, sin compromiso.</div></article>', s, count=1, flags=re.S)
    cards = "".join(card(r, LABEL[r][0], LABEL[r][1], LABEL[r][2], LABEL[r][1]) for r in p.get("related", [])[:3] if r in LABEL)
    s = re.sub(r'(<h2 style="margin-bottom:28px">Sigue leyendo.</h2><div class="cards">).*?(</div></div></section><section class="citaband">)', lambda m: m.group(1) + cards + m.group(2), s, count=1, flags=re.S)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(s, encoding="utf-8")
    new_urls.append(url)

# Índice del blog: tarjetas nuevas al inicio
bi = ROOT / "blog/index.html"; b = bi.read_text(encoding="utf-8")
add = "".join(post_card(p) for p in posts if f'href="/blog/{p["slug"]}/"' not in b)
b = b.replace('<section class="sec"><div class="wrap"><div class="cards">', '<section class="sec"><div class="wrap"><div class="cards">' + add, 1)
if 'application/rss+xml' not in b:
    b = b.replace("</head>", f'<link rel="alternate" type="application/rss+xml" title="Skyline Constructions · Blog" href="{BASE}/blog/feed.xml"></head>', 1)
bi.write_text(b, encoding="utf-8")

# Portada: 3 últimas entradas
hi = ROOT / "index.html"; h = hi.read_text(encoding="utf-8")
latest = "".join(post_card(p) for p in posts[:3])
h = re.sub(r'(<h2>Aprende antes de invertir\.</h2></div><p class="lead">[^<]*</p></div>\n?<div class="cards">).*?(</div></div></section>)', lambda m: m.group(1) + latest + m.group(2), h, count=1, flags=re.S)
h = h.replace("Guías de compra, ingeniería, normativa y mercado inmobiliario de Quito, escritas por nuestro equipo.", "Noticias, guías y análisis del mercado inmobiliario y de la construcción en Quito, Ibarra, Ambato, Manta y Tonsupa, actualizados cada semana.")
if 'application/rss+xml' not in h:
    h = h.replace("</head>", f'<link rel="alternate" type="application/rss+xml" title="Skyline Constructions · Blog" href="{BASE}/blog/feed.xml"></head>', 1)
hi.write_text(h, encoding="utf-8")

# Sitemap
sm = ROOT / "sitemap.xml"; x = sm.read_text(encoding="utf-8"); today = datetime.date.today().isoformat()
for p in posts:
    u = f"{BASE}/blog/{p['slug']}/"
    if u not in x:
        x = x.replace("</urlset>", f"<url><loc>{u}</loc><lastmod>{p['date']}</lastmod><changefreq>monthly</changefreq><priority>0.7</priority></url>\n</urlset>")
for u in (f"{BASE}/", f"{BASE}/blog/"):
    x = re.sub(r"(<loc>" + re.escape(u) + r"</loc>\s*<lastmod>)[^<]*", lambda m: m.group(1) + today, x)
sm.write_text(x, encoding="utf-8")

# RSS
items = "".join(f"<item><title>{esc(p['title'])}</title><link>{BASE}/blog/{p['slug']}/</link><guid>{BASE}/blog/{p['slug']}/</guid>"
                f"<pubDate>{datetime.datetime.fromisoformat(p['date']+'T08:00:00-05:00').strftime('%a, %d %b %Y %H:%M:%S -0500')}</pubDate>"
                f"<category>{esc(p['cat'])}</category><description>{esc(p['desc'])}</description></item>" for p in posts[:30])
(ROOT / "blog/feed.xml").write_text('<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>Skyline Constructions · Blog</title>'
    f'<link>{BASE}/blog/</link><description>Noticias y guías de construcción, inversión inmobiliaria y proyectos en Quito, Ibarra, Ambato, Manta y Tonsupa.</description><language>es-EC</language>{items}</channel></rss>', encoding="utf-8")
print("\n".join(new_urls))

# Carrusel principal con las noticias más recientes
import runpy; runpy.run_path(str(ROOT / "tools/blog/showcase.py"))
