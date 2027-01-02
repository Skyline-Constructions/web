# Genera las entradas del 2-ene-2027 y las agrega a tools/blog/posts.json
import json, pathlib
P = pathlib.Path(__file__).with_name("posts.json")
posts = json.loads(P.read_text(encoding="utf-8"))
slugs = {p["slug"] for p in posts}

def a(href, txt, ext=False):
    return f'<a href="{href}" target="_blank" rel="noopener">{txt}</a>' if ext else f'<a href="{href}">{txt}</a>'

IPCO = "https://www.ecuadorencifras.gob.ec/documentos/web-inec/Estadisticas_Economicas/IPCO/2026/noviembre/1_IPCO_BOLETIN_NOV_2026.pdf"
EXP = "https://www.expreso.ec/quito/constructores-ven-cautela-ordenanza-regula-areas-quito-280808.html"
PRI = "https://www.primicias.ec/quito/colapso-tumbaco-expone-auge-construcciones-permisos-quito-han-suspendido-800-obras-15-meses-118961/"

NEW = [
{
"slug": "ipco-noviembre-2026-costo-construccion-sube-6-por-ciento",
"date": "2027-01-02",
"cat": "Noticias",
"title": "Costo de construir en Ecuador sube 6,08 % en un año: qué dice el IPCO de noviembre de 2026",
"seo_title": "IPCO noviembre 2026: construir en Ecuador cuesta 6,08 % más",
"desc": "El índice IPCO del INEC llegó a 325,81 puntos en noviembre de 2026 en Ecuador, con alza anual de 6,08 %. Qué materiales suben y qué implica en tu obra.",
"img": "estructura",
"keywords": "IPCO noviembre 2026, precios de la construcción Ecuador, costo de construir en Quito, precio acero cemento Ecuador, presupuesto de obra 2027",
"related": ["/services/gestion-proyectos/", "/services/socio-inmobiliario/", "/zonas/quito/"],
"sources": [["INEC, Boletín IPCO N.º 320, noviembre 2026", IPCO]],
"body": f"""<p>El Índice de Precios de la Construcción (IPCO) del INEC se ubicó en <strong>325,81 puntos</strong> en noviembre de 2026 (dato provisional), frente a 323,94 en octubre. Eso representa un alza de <strong>0,58 % en el mes</strong> y de <strong>6,08 % en los últimos doce meses</strong> (en octubre la variación anual fue de 5,52 %), según el Boletín N.º 320 ({a(IPCO,'INEC',True)}). En octubre el índice ya había subido 2,22 % en un solo mes.</p>
<h2>Qué materiales subieron en noviembre</h2>
<ul>
<li><strong>Acero en barras:</strong> +0,97 % mensual a nivel nacional.</li>
<li><strong>Cemento Portland:</strong> +0,74 % mensual.</li>
<li><strong>Hormigón premezclado:</strong> +0,88 % mensual.</li>
<li><strong>Tubos y accesorios de hierro o acero:</strong> +1,92 % mensual.</li>
<li><strong>Tubos y accesorios de cobre:</strong> +6,36 %, y <strong>tubos de PVC para alcantarillado:</strong> +5,81 %, las mayores alzas del mes.</li>
<li><strong>Bloques de hormigón en Pichincha:</strong> +3,97 %; <strong>ladrillos comunes de arcilla en Manabí:</strong> +5,29 %, un dato relevante para obras en <a href="/zonas/manta/">Manta</a>.</li>
</ul>
<p>En sentido contrario, los productos de vidrio (mosaicos) bajaron 6,41 % y el acetileno 4,62 %. El INEC aclara que estos índices no son aplicables directamente al reajuste de precios de contratos.</p>
<h2>Qué significa en dólares para un proyecto</h2>
<p>Como referencia ilustrativa: si el componente de materiales y mano de obra de una obra se presupuestó en <strong>USD 200.000</strong> hace un año y su composición siguiera al índice general, hoy costaría cerca de <strong>USD 212.160</strong>, es decir, unos <strong>USD 12.160 más</strong>. Cada proyecto tiene su propia mezcla de insumos, por eso el cálculo real se hace rubro por rubro.</p>
<h2>Cómo proteger el presupuesto de tu obra en 2027</h2>
<ul>
<li><strong>Presupuesto con fecha y fuente.</strong> Un presupuesto sin fecha de precios pierde vigencia en pocos meses cuando el índice sube 6 % al año.</li>
<li><strong>Compras planificadas de acero y hormigón.</strong> Programar los rubros estructurales según el cronograma reduce la exposición a alzas sucesivas.</li>
<li><strong>Control de cambios.</strong> Cada modificación al diseño durante la obra se paga a precios nuevos; definir bien la arquitectura antes de construir es la medida más efectiva.</li>
<li><strong>Dirección profesional del proyecto.</strong> Nuestro servicio de {a('/services/gestion-proyectos/','dirección de proyectos')} controla costo, plazo y calidad con reportes periódicos al propietario.</li>
</ul>
<h2>Si tienes un terreno y no quieres asumir solo el riesgo de costos</h2>
<p>En el modelo de {a('/services/socio-inmobiliario/','socio estratégico')}, el propietario aporta el terreno y Skyline aporta la ingeniería, la arquitectura, las finanzas, el marketing y las ventas, con ganancia compartida al vender según contrato. Si quieres revisar tu caso en <a href="/zonas/quito/">Quito</a> u otra ciudad, escríbenos por WhatsApp al +593 96 300 2600.</p>"""
},
{
"slug": "licencia-construccion-quito-lmu-20-regularizacion-areas-guia",
"date": "2027-01-02",
"cat": "Dirección de proyectos",
"title": "Licencia de construcción en Quito: regularización de áreas, IRM y LMU-20 antes de construir en tu terreno",
"seo_title": "Licencia de construcción en Quito: IRM, LMU-20 y áreas",
"desc": "Guía para propietarios de terrenos en Quito: regularizar excedentes de superficie, obtener el IRM y la LMU-20, y evitar suspensiones y multas de la AMC.",
"img": "persona-planos",
"keywords": "licencia de construcción Quito, LMU-20 Quito, IRM Quito, regularización de excedentes de superficie, permiso de construcción Quito 2027, dirección de proyectos Quito",
"related": ["/services/gestion-proyectos/", "/services/socio-inmobiliario/", "/zonas/quito/"],
"sources": [["Expreso, 4-may-2026", EXP], ["Primicias, 30-mar-2026", PRI]],
"body": f"""<p>Antes de excavar el primer metro en un terreno de <a href="/zonas/quito/">Quito</a>, el propietario necesita que la superficie de su lote esté en orden y que el proyecto tenga licencia. Saltarse esos pasos no ahorra tiempo: según el Municipio, entre el 1 de enero de 2025 y el 26 de marzo de 2026 se suspendieron <strong>817 obras</strong> en las diez administraciones zonales, y el <strong>73 %</strong> de esas suspensiones fue por no tener la licencia LMU-20 ({a(PRI,'Primicias',True)}).</p>
<h2>Paso 1: que el área de la escritura coincida con el catastro</h2>
<p>Es frecuente que el catastro municipal registre un área y la escritura otra. Para corregirlo existe la regularización de excedentes o diferencias de superficie, que es un paso previo al Informe de Regulación Metropolitana (IRM) y a la Licencia Metropolitana Urbanística. Con la ordenanza aprobada por el Concejo Metropolitano en 2026, que actualiza reglas vigentes desde 2007, el trámite pasa de <strong>60 a 90 días</strong> a un <strong>máximo de 30 días</strong>, y el levantamiento planimétrico puede ser firmado por un profesional autorizado ({a(EXP,'Expreso',True)}).</p>
<h2>Paso 2: el IRM define qué puedes construir</h2>
<p>El IRM indica el uso de suelo, la altura permitida, los retiros y el coeficiente de ocupación del lote. Es el documento que determina si un terreno admite una casa, un edificio de departamentos o un proyecto comercial, y por lo tanto su potencial de desarrollo. Ningún diseño debería empezar sin él.</p>
<h2>Paso 3: la LMU-20 para intervenciones mayores</h2>
<ul>
<li>Se tramita con los planos arquitectónicos y de ingenierías firmados por profesionales.</li>
<li>El diseño estructural debe cumplir la Norma Ecuatoriana de la Construcción (NEC).</li>
<li>La obra debe contar además con un plan de seguridad para los trabajadores: el <strong>27 %</strong> de las suspensiones registradas se debió a su ausencia.</li>
<li>Construir sin licencia expone a sellos, suspensión y multas a la constructora de hasta <strong>USD 24.000</strong>, según la Agencia Metropolitana de Control.</li>
</ul>
<h2>Cuánto tiempo debes prever</h2>
<p>La Cámara de la Industria de la Construcción (Camicon) calificó la nueva ordenanza como un buen paso, pero advirtió que en Quito una licencia puede tardar hasta un año. Por eso conviene incluir los trámites en el cronograma del proyecto desde el inicio y no tratarlos como un requisito de último momento.</p>
<h2>Cómo te acompaña Skyline</h2>
<p>Nuestro servicio de {a('/services/gestion-proyectos/','dirección de proyectos')} coordina la regularización, el IRM, los diseños y la licencia, y luego controla la obra. Si tienes un terreno y prefieres desarrollarlo en un proyecto conjunto, el modelo de {a('/services/socio-inmobiliario/','socio estratégico')} permite que aportes el lote mientras Skyline aporta la ingeniería, la arquitectura, las finanzas, el marketing y las ventas, con ganancia compartida al vender según contrato. Escríbenos por WhatsApp al +593 96 300 2600.</p>"""
},
]

for n in NEW:
    assert len(n["seo_title"]) <= 65, (n["slug"], len(n["seo_title"]))
    assert 140 <= len(n["desc"]) <= 160, (n["slug"], len(n["desc"]))
    if n["slug"] not in slugs:
        posts.append(n)
P.write_text(json.dumps(posts, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("ok", len(posts))
