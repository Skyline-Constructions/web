# Blog y noticias de Skyline Constructions

1. Agrega cada entrada nueva a `tools/blog/posts.json` (campos: slug, date AAAA-MM-DD, cat, title, seo_title ≤ 65 caracteres, desc 140-160, img (nombre en assets/img sin .webp, debe existir también -sm.webp), keywords, related (2-3 de: /services/socio-inmobiliario/, /services/gestion-proyectos/, /services/corretaje/, /monteza/, /zonas/quito/, /zonas/ibarra/, /zonas/ambato/, /zonas/manta/, /zonas/tonsupa/), sources [[nombre, url]], body en HTML con h2, listas y enlaces internos).
2. Ejecuta `python3 tools/blog/build_blog.py`: crea las páginas, el índice /blog/, las 3 tarjetas de la portada, el carrusel principal (3 noticias más recientes intercaladas con servicios), sitemap.xml y blog/feed.xml.
3. Commit y push a main. GitHub Pages publica en 1-2 min y el workflow `.github/workflows/indexnow.yml` avisa a Bing/Yandex.

Reglas: cifras solo de fuentes abiertas y citadas; socio estratégico = proyecto conjunto con ganancia compartida al vender, según contrato (nunca "maximizar dinero" ni rentabilidad garantizada); Monteza en San Isidro del Inca (nunca "Amagasí"), suites desde USD 55.350, 3 dormitorios desde USD 95.325, reserva 5 %, entrada sugerida 20 %, saldo hasta 36 cuotas sin intereses o crédito hipotecario; solo "Quito, Ecuador", sin nombres de socios; WhatsApp +593 96 300 2600.
