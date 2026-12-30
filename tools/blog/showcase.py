#!/usr/bin/env python3
"""Reconstruye el carrusel principal (#novedades) de la portada:
servicios clave intercalados con las 3 noticias más recientes de tools/blog/posts.json.
Lo llama build_blog.py; también puede ejecutarse solo."""
import json, re, html, pathlib, datetime
ROOT = pathlib.Path(__file__).resolve().parents[2]
esc = lambda t: html.escape(t, quote=True)
static = json.loads((ROOT / "tools/blog/showcase_static.json").read_text(encoding="utf-8"))
posts = sorted(json.loads((ROOT / "tools/blog/posts.json").read_text(encoding="utf-8")), key=lambda p: p["date"], reverse=True)
WA = "https://wa.me/593963002600?text="

def words(t):
    return " ".join(f'<span class="w"><span style="--d:{k*55}ms">{esc(w)}</span></span>' for k, w in enumerate(t.split()))

def slide(label, img, cat, title, desc, btns, dim):
    return (f'<article class="sc-slide" role="group" aria-roledescription="diapositiva" aria-label="{{N}}: {esc(label)}" aria-hidden="true">'
            f'<img class="sc-media sc-img" data-src="/assets/img/{img}.webp" alt="" aria-hidden="true"><div class="sc-veil"></div>'
            f'<div class="wrap sc-in"><span class="sc-cat">{esc(cat)}</span><h2 class="sc-t">{words(title)}</h2><p class="sc-d">{esc(desc)}</p>'
            f'<div class="btns">{btns}</div><div class="sc-dim" aria-hidden="true"><i></i><span>{esc(dim)}</span><i></i></div></div></article>', label)

def news(p, short):
    d = datetime.date.fromisoformat(p["date"]).strftime("%d.%m.%Y")
    t = p["title"].split(":")[0] if len(p["title"]) > 70 else p["title"]
    a, l = slide(short, p["img"], ('Noticias · Actualidad Ecuador' if p['cat'] == 'Noticias' else f'Análisis · {p["cat"]}'), t, p["desc"],
                 f'<a class="btn btn-oro" href="/blog/{p["slug"]}/">Leer la noticia</a><a class="btn btn-line" href="/blog/">Ver todas las noticias</a>',
                 f"{d} · Actualidad del sector")
    return a.replace('class="sc-slide"', 'class="sc-slide sc-news"', 1), l

def fix_static(a, label):
    a = a.replace(' class="sc-slide on"', ' class="sc-slide"')
    a = re.sub(r'aria-label="\d+ de \d+: [^"]+"', f'aria-label="{{N}}: {esc(label)}"', a, count=1)
    if 'aria-hidden="true"><img' not in a and 'aria-hidden="true"><video' not in a:
        a = a.replace('aria-label="{N}: ' + esc(label) + '"', 'aria-label="{N}: ' + esc(label) + '" aria-hidden="true"', 1)
    return a, label

socio = static["Socio inmobiliario"].replace("Servicio · Socio inmobiliario", "Servicio · Socio estratégico")
S = [fix_static(static["Monteza Residences"], "Monteza")]
if posts: S.append(news(posts[0], "Noticia"))
S.append(fix_static(socio, "Socio"))
S.append(slide("Dirección", "servicios/gestion-proyectos", "Servicio · Dirección de proyectos",
               "Tu obra, con costo y plazo bajo control.",
               "Planificación, presupuesto, compras, calidad según la NEC y reportes semanales: sabes cuánto llevas invertido y cuánto falta.",
               '<button type="button" class="btn btn-oro" data-serv="Gestión de proyectos">Cotizar la dirección de mi obra</button><a class="btn btn-line" href="/services/gestion-proyectos/">Cómo trabajamos</a>',
               "Quito · Ibarra · Ambato · Manta · Tonsupa"))
if len(posts) > 1: S.append(news(posts[1], "Mercado"))
S.append(slide("Corretaje", "servicios/vende-tu-propiedad", "Servicio · Corretaje inmobiliario",
               "Vende o arrienda tu propiedad con respaldo profesional.",
               "Precio de mercado con datos, fotos y video profesionales, campañas digitales y acompañamiento legal hasta la firma.",
               '<button type="button" class="btn btn-oro" data-serv="Venta y arriendo de tu propiedad">Valorar mi propiedad gratis</button><a class="btn btn-line" href="/services/corretaje/">Ver el servicio</a>',
               "Venta · Arriendo · Quito, Manta y Tonsupa"))
if len(posts) > 2: S.append(news(posts[2], "Actualidad"))
S.append(fix_static(static["Construcción digital"], "BIM"))
S.append(fix_static(static["Compra segura"], "Confianza"))

n = len(S)
arts = []
for k, (a, lab) in enumerate(S):
    a = a.replace("{N}", f"{k+1} de {n}")
    if k == 0:
        a = a.replace('class="sc-slide', 'class="sc-slide on', 1).replace(' aria-hidden="true"><video', '><video', 1).replace(' aria-hidden="true"><img class="sc-media', '><img class="sc-media', 1)
        a = a.replace('data-src="/assets/img/', 'src="/assets/img/', 1) if 'sc-img" data-src' in a and "<video" not in a else a
    arts.append(a)
dots = "".join(f'<button type="button" class="sc-dot{" on" if k == 0 else ""}" aria-label="Ir a {esc(lab)}"><span class="sc-n">{k+1:02d}</span><span class="sc-l">{esc(lab)}</span><span class="sc-bar"><i></i></span></button>' for k, (_, lab) in enumerate(S))

idx = ROOT / "index.html"; s = idx.read_text(encoding="utf-8")
sec = re.search(r'<section class="showcase".*?</section>', s, re.S).group(0)
head = sec[:sec.index("<article")]
ui = sec[sec.rindex("</article>") + len("</article>"):]
ui = re.sub(r'<div class="sc-dots">.*?</div><div class="sc-btns">', lambda m: f'<div class="sc-dots">{dots}</div><div class="sc-btns">', ui, count=1, flags=re.S)
ui = re.sub(r'<span class="sc-count"><b>01</b> / \d+</span>', f'<span class="sc-count"><b>01</b> / {n:02d}</span>', ui)
s = s.replace(sec, head + "".join(arts) + ui, 1)
idx.write_text(s, encoding="utf-8")
print("showcase slides:", n)

# Franja "Ahora en Skyline": noticias recientes + servicios
s = idx.read_text(encoding="utf-8")
items = ['<a href="/monteza/"><b>Preventa abierta</b>Monteza Residences en San Isidro del Inca, Quito norte</a>']
items += [f'<a href="/blog/{p["slug"]}/"><b>{"Noticia" if p["cat"] == "Noticias" else "Nuevo artículo"}</b>{esc(p["title"].split(":")[0] if len(p["title"]) > 80 else p["title"])}</a>' for p in posts[:4]]
items += ['<a href="/services/socio-inmobiliario/"><b>Socio estratégico</b>Tú aportas el terreno, nosotros el proyecto: ganancia compartida</a>',
          '<a href="/services/gestion-proyectos/"><b>Dirección de proyectos</b>Costo y plazo de tu obra bajo control</a>',
          '<a href="/services/corretaje/"><b>Corretaje</b>Venta y arriendo en Quito, Manta y Tonsupa</a>',
          '<a href="/seguridad/"><b>Seguridad</b>Conoce nuestros canales oficiales</a>']
s = re.sub(r'(<div class="ticker"[^>]*>.*?<div class="tk-r">).*?(</div></div></div>)', lambda m: m.group(1) + "<i></i>".join(items) + "<i></i>" + m.group(2), s, count=1, flags=re.S)
idx.write_text(s, encoding="utf-8")
print("ticker items:", len(items))
