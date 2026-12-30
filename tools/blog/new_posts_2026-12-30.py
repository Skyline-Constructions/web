# Genera las entradas del 30-dic-2026 y las agrega a tools/blog/posts.json
import json, pathlib
P = pathlib.Path(__file__).with_name("posts.json")
posts = json.loads(P.read_text(encoding="utf-8")) if P.exists() else []
slugs = {p["slug"] for p in posts}

def a(href, txt, ext=False):
    return f'<a href="{href}" target="_blank" rel="noopener">{txt}</a>' if ext else f'<a href="{href}">{txt}</a>'

NEW = [
{
"slug": "biess-cierra-2026-con-551-millones-en-hipotecarios",
"date": "2026-12-30",
"cat": "Noticias",
"title": "BIESS cierra 2026 con USD 551 millones en créditos hipotecarios: qué cambia para comprar vivienda en 2027",
"seo_title": "BIESS 2026: USD 551 millones en hipotecarios y qué significa para comprar vivienda en 2027 | Skyline",
"desc": "El BIESS desembolsó USD 551,44 millones en 8.919 créditos hipotecarios en 2026, 19 % más que en 2025. Qué significa para quien quiere comprar departamento en Quito en 2027.",
"img": "hero-casa",
"keywords": "BIESS 2026, crédito hipotecario Ecuador 2027, comprar departamento Quito, Credicasa 2,99",
"related": ["/services/corretaje/", "/monteza/", "/zonas/quito/"],
"sources": [["TC Televisión, 29-dic-2026", "https://tctelevision.com/lo-ultimo/noticias/ano-de-la-construccion-biess-desembolsa-mas-de-usd-551-millones-en-creditos-hipotecarios/"], ["Rankia, tarifario BIESS nov-2026", "https://www.rankia.co/blog/inversion-finanzas-ecuador/7564834-prestamo-hipotecario-biess"]],
"body": f"""<p>El Banco del IESS (BIESS) cerró el llamado Año de la Construcción con <strong>USD 551,44 millones</strong> desembolsados en préstamos hipotecarios, un <strong>19 % más</strong> que en 2025 (USD 87,52 millones adicionales). Fueron <strong>8.919 operaciones</strong>, un promedio de 33 créditos por día, según el Boletín 038 del 28 de diciembre de 2026 ({a('https://tctelevision.com/lo-ultimo/noticias/ano-de-la-construccion-biess-desembolsa-mas-de-usd-551-millones-en-creditos-hipotecarios/','TC Televisión',True)}).</p>
<h2>Qué productos impulsaron el crecimiento</h2><p>El BIESS destacó dos líneas: el Plan <strong>Credicasa</strong>, con tasa de 2,99 % para primera vivienda nueva, y la compra de <strong>vivienda terminada</strong> desde 5,99 % según plazo y monto, ambas sin garante ni codeudor. Según el tarifario de noviembre de 2026, Credicasa financia hasta USD 65.000 a 30 años; las demás líneas van de 5,99 % a 8,74 % nominal según tipo de vivienda, monto y plazo ({a('https://www.rankia.co/blog/inversion-finanzas-ecuador/7564834-prestamo-hipotecario-biess','Rankia',True)}).</p>
<h2>Qué significa para ti si compras en 2027</h2><ul><li><strong>Hay más crédito disponible y más competencia por las mejores unidades.</strong> Cuando el financiamiento crece, los departamentos bien ubicados y con precio de preventa se venden primero.</li><li><strong>Precalifica antes de reservar.</strong> Saber cuánto te presta el BIESS o tu banco te evita reservar una unidad que luego no puedes cerrar.</li><li><strong>Combina pago directo e hipoteca.</strong> Cuanto más pagas durante la obra sin intereses, menos financias y menos intereses pagas a 20 o 25 años.</li></ul>
<h2>Cómo aplica en Monteza Residences</h2><p>En {a('/monteza/','Monteza Residences')}, en San Isidro del Inca (norte de Quito), las suites parten de <strong>USD 55.350</strong> y los departamentos de 3 dormitorios de <strong>USD 95.325</strong>. Reservas con el 5 %, completas una entrada sugerida del 20 % y el saldo lo pagas en hasta <strong>36 cuotas sin intereses</strong> durante la construcción, o lo financias con crédito hipotecario (BIESS, Pichincha, Pacífico u otras entidades), sujeto a aprobación de la entidad. Confirma siempre si tu unidad y tu perfil califican para cada producto.</p>
<h2>Checklist rápido para 2027</h2><ul><li>Revisa tu historial en el buró de crédito.</li><li>Precalifica en el BIESS y en al menos un banco.</li><li>Compara tasa, plazo, seguros y costo total, no solo la tasa nominal.</li><li>Suma gastos de cierre: avalúo, notaría, registro y seguros.</li></ul>
<p>¿Quieres saber qué unidad encaja con tu crédito? Nuestro equipo de {a('/services/corretaje/','corretaje inmobiliario')} te acompaña desde la precalificación hasta la firma.</p>"""
},
{
"slug": "salario-basico-500-2027-nuevos-topes-vis-vip",
"date": "2026-12-30",
"cat": "Noticias",
"title": "Salario básico de USD 500 en 2027: nuevos topes de vivienda VIS (USD 89.000) y VIP (USD 114.500)",
"seo_title": "Salario básico 2027 USD 500: nuevos topes VIS USD 89.000 y VIP USD 114.500 | Skyline",
"desc": "Desde enero de 2027 el salario básico sube a USD 500 y con él los topes de vivienda VIS (hasta USD 89.000) y VIP (USD 89.005 a USD 114.500) con tasa subsidiada.",
"img": "venta",
"keywords": "salario básico 2027, VIS 2027, VIP 2027, Miti-Miti 2027, vivienda de interés público Quito",
"related": ["/monteza/", "/services/corretaje/", "/zonas/ambato/"],
"sources": [["Vistazo, 25-dic-2026", "https://www.vistazo.com/negocios/economia/2026-12-25-credito-miti-miti-ecuador-nuevos-montos-comprar-vivienda-AL11384334"], ["Teleamazonas, 23-nov-2026", "https://www.teleamazonas.com/actualidad/noticias/economia/noboa-anuncia-salario-basico-unificado-ecuador-subira-usd-500-133907/"]],
"body": f"""<p>El salario básico unificado (SBU) sube de <strong>USD 482 a USD 500</strong> desde el 1 de enero de 2027, según anunció el presidente Daniel Noboa el 23 de noviembre de 2026 ({a('https://www.teleamazonas.com/actualidad/noticias/economia/noboa-anuncia-salario-basico-unificado-ecuador-subira-usd-500-133907/','Teleamazonas',True)}). Como los topes de la vivienda con tasa subsidiada se calculan en salarios básicos, también suben los precios de las viviendas que califican.</p>
<h2>Los nuevos topes en dólares</h2><ul><li><strong>Vivienda de Interés Social (VIS):</strong> hasta <strong>USD 89.000</strong> (178 SBU).</li><li><strong>Vivienda de Interés Público (VIP):</strong> de <strong>USD 89.005 a USD 114.500</strong> (de 178,01 a 229 SBU).</li></ul><p>Fuente: {a('https://www.vistazo.com/negocios/economia/2026-12-25-credito-miti-miti-ecuador-nuevos-montos-comprar-vivienda-AL11384334','Vistazo, 25 de diciembre de 2026',True)}.</p>
<h2>Por qué te conviene saberlo</h2><p>Un tope más alto significa que más departamentos nuevos pueden entrar en los programas con tasa subsidiada, como el crédito Miti-Miti. Para el comprador, eso puede bajar la cuota mensual de forma importante frente a un crédito hipotecario a tasa de mercado. Para el constructor, abre un segmento de demanda más amplio.</p>
<h2>Qué revisar antes de comprar</h2><ul><li>Que el proyecto y la unidad estén calificados para VIS o VIP: no basta con que el precio esté dentro del tope.</li><li>Que tú cumplas los requisitos de ingresos y de primera vivienda del programa.</li><li>El precio final con parqueadero y bodega, porque suma al valor de la vivienda.</li></ul>
<h2>Departamentos dentro de estos rangos en Quito norte</h2><p>En {a('/monteza/','Monteza Residences')}, en San Isidro del Inca, las suites parten de <strong>USD 55.350</strong> y los departamentos de 3 dormitorios de <strong>USD 95.325</strong>, con reserva del 5 % y saldo en hasta 36 cuotas sin intereses o crédito hipotecario. Pregúntanos qué opciones de financiamiento aplican a cada unidad: la calificación depende del programa y de la entidad.</p>
<p>¿Buscas en Ambato, Ibarra o la costa? Nuestro equipo de {a('/services/corretaje/','corretaje inmobiliario')} te ayuda a filtrar opciones por presupuesto y crédito.</p>"""
},
{
"slug": "construccion-ecuador-factura-6206-millones-2026",
"date": "2026-12-30",
"cat": "Noticias",
"title": "La construcción factura USD 6.206 millones en Ecuador en 2026 (+17,1 %): Quito concentra USD 2.288 millones",
"seo_title": "Construcción en Ecuador 2026: ventas de USD 6.206 millones (+17,1 %) y Quito lidera | Skyline",
"desc": "Las ventas del sector de la construcción llegaron a USD 6.206 millones entre enero y septiembre de 2026, 17,1 % más que en 2025. Quito facturó USD 2.288 millones. Qué implica para quien va a construir.",
"img": "aerea-obra",
"keywords": "construcción Ecuador 2026, ventas sector construcción, gerencia de proyectos Quito, dirección de obra",
"related": ["/services/gestion-proyectos/", "/services/socio-inmobiliario/", "/zonas/quito/"],
"sources": [["Diligence Diario, 16-dic-2026 (SRI / MarketWatch)", "https://www.diligence.ec/p/diligence-diario-16-de-diciembre-5de"]],
"body": f"""<p>El sector de la construcción vendió <strong>USD 6.206 millones</strong> entre enero y septiembre de 2026, un <strong>17,1 % más</strong> que en el mismo período de 2025, según cifras del SRI recopiladas por MarketWatch Ecuador ({a('https://www.diligence.ec/p/diligence-diario-16-de-diciembre-5de','Diligence',True)}).</p>
<h2>Dónde crece la obra</h2><ul><li><strong>Quito:</strong> USD 2.288 millones (+17,1 %).</li><li><strong>Guayaquil:</strong> USD 1.488 millones (+10,8 %).</li><li><strong>Daule:</strong> USD 301 millones (+53,3 %), el crecimiento más rápido entre los cinco mayores cantones.</li><li>Cuenca (+30 %), Samborondón (+29,1 %) y Portoviejo (+63,8 %) también superan el promedio nacional.</li></ul><p>Quito y Guayaquil concentran el 61 % de la facturación nacional.</p>
<h2>Más obra también significa más riesgo de sobrecostos</h2><p>Cuando la actividad sube, también se tensan la disponibilidad de mano de obra calificada, los plazos de proveedores y los precios de algunos materiales. En ese escenario, un proyecto sin dirección profesional tiende a perder control de costo y plazo. Las tres causas más frecuentes que vemos en obra son:</p><ul><li>Presupuestos sin análisis de precios unitarios ni reserva para imprevistos.</li><li>Compras de materiales tarde, al precio del día.</li><li>Cambios de diseño durante la obra sin control de su impacto en costo y plazo.</li></ul>
<h2>Qué hace una dirección de proyectos profesional</h2><p>Nuestra {a('/services/gestion-proyectos/','dirección y gerencia de proyectos de construcción')} cubre planificación, presupuesto, cronograma, compras, control de calidad según la NEC y reportes periódicos al propietario. El objetivo es simple: que sepas cada semana cuánto llevas invertido, cuánto falta y si el plazo se cumple.</p>
<h2>¿Tienes un terreno y no quieres construir solo?</h2><p>Si eres propietario de un terreno en Quito, Ibarra o Ambato, puedes desarrollarlo como {a('/services/socio-inmobiliario/','socio estratégico de Skyline')}: tú aportas el terreno y nosotros la experiencia en ingeniería, arquitectura, finanzas, marketing y ventas, en un proyecto conjunto con ganancia compartida al vender, según contrato.</p>"""
},
{
"slug": "precio-metro-cuadrado-quito-manta-2026",
"date": "2026-12-30",
"cat": "Mercado",
"title": "Precio del metro cuadrado en Quito y Manta 2026: USD 1.258 en Quito, USD 2.021 en el centro-norte y USD 1.590 en Manta",
"seo_title": "Precio del m² en Quito y Manta 2026: centro-norte USD 2.021, Manta USD 1.590 | Skyline",
"desc": "Quito tiene 562 proyectos y 20.300 unidades en oferta a un promedio de USD 1.258 por m²; el centro-norte llega a USD 2.021 y Manta a USD 1.590. Cómo leer estos precios antes de comprar.",
"img": "quito",
"keywords": "precio metro cuadrado Quito 2026, precio m2 Manta, departamentos en preventa Quito norte, mercado inmobiliario Quito",
"related": ["/monteza/", "/services/corretaje/", "/zonas/manta/"],
"sources": [["Notimercio, 13-nov-2026 (estudio MarketWatch, jul-2026)", "https://notimercio.ec/2026/11/13/quito-concentra-562-proyectos-inmobiliarios-y-manta-registra-el-mayor-precio-por-metro-cuadrado/"], ["Ekos, 18-nov-2026", "https://ekosnegocios.com/articulo/quito-lidera-el-desarrollo-inmobiliario-en-ecuador-con-562-proyectos-en-oferta"]],
"body": f"""<p>Quito es la ciudad con más oferta inmobiliaria nueva del país: <strong>562 proyectos</strong> y alrededor de <strong>20.300 unidades</strong>, con un precio promedio ponderado de <strong>USD 1.258 por m²</strong>, según el estudio de MarketWatch actualizado a julio de 2026 ({a('https://notimercio.ec/2026/11/13/quito-concentra-562-proyectos-inmobiliarios-y-manta-registra-el-mayor-precio-por-metro-cuadrado/','Notimercio',True)}).</p>
<h2>El precio cambia mucho según el sector</h2><ul><li><strong>Centro-norte de Quito:</strong> USD 2.021 por m², el valor más alto de la capital, con unidades de 79 m² en promedio.</li><li><strong>Sur de Quito:</strong> USD 769 por m².</li><li><strong>Cumbayá–Tumbaco:</strong> precio promedio por vivienda de USD 173.421, con 116 m² en promedio.</li><li><strong>Manta:</strong> USD 1.590 por m², el promedio más alto entre las ciudades analizadas, con 2.008 unidades en oferta.</li><li><strong>Guayaquil:</strong> USD 1.391 por m².</li></ul>
<h2>Cómo leer estos números</h2><p>El precio por m² es útil para comparar, pero no decide solo. Compara siempre el <strong>precio total</strong> con parqueadero y bodega, el plan de pagos, la alícuota estimada, la calidad de los acabados y la trayectoria de la constructora. Un departamento algo más caro por m² con un buen plan de pagos sin intereses puede costarte menos en total que uno barato financiado al 9 %.</p>
<h2>Manta: la demanda de la Sierra</h2><p>Parte de la demanda en Manta viene de compradores de Quito y Ambato que buscan una segunda vivienda cerca de la playa, lo que eleva el promedio por m². Si buscas en la costa, revisa nuestra guía de {a('/zonas/manta/','proyectos y corretaje en Manta')}.</p>
<h2>Una alternativa en el norte de Quito</h2><p>En San Isidro del Inca, {a('/monteza/','Monteza Residences')} ofrece suites desde <strong>USD 55.350</strong> y departamentos de 3 dormitorios desde <strong>USD 95.325</strong>, con reserva del 5 % y saldo en hasta 36 cuotas sin intereses. ¿Quieres comparar con otras opciones? Nuestro {a('/services/corretaje/','corretaje inmobiliario')} lo hace contigo, con números.</p>"""
},
{
"slug": "tengo-un-terreno-socio-estrategico-quito-ibarra-ambato",
"date": "2026-12-30",
"cat": "Socio estratégico",
"title": "Tengo un terreno en Quito, Ibarra o Ambato: cómo desarrollarlo con un socio estratégico en 2027",
"seo_title": "Tengo un terreno en Quito, Ibarra o Ambato: cómo desarrollarlo con un socio estratégico | Skyline",
"desc": "Si tienes un terreno y no quieres construir solo, un socio estratégico aporta ingeniería, arquitectura, finanzas, marketing y ventas en un proyecto conjunto con ganancia compartida. Así funciona, paso a paso.",
"img": "masterplan",
"keywords": "socio estratégico terreno, tengo un terreno qué hago, desarrollar terreno Quito, terreno Ibarra, terreno Ambato, alianza con constructora",
"related": ["/services/socio-inmobiliario/", "/zonas/ibarra/", "/zonas/ambato/"],
"sources": [["Diligence Diario, 16-dic-2026 (SRI / MarketWatch)", "https://www.diligence.ec/p/diligence-diario-16-de-diciembre-5de"]],
"body": f"""<p>Muchos propietarios tienen un terreno bien ubicado en Quito, Ibarra o Ambato, pero no el tiempo, el equipo técnico ni la estructura comercial para convertirlo en un proyecto. La figura de <strong>socio estratégico</strong> resuelve eso: el propietario aporta el terreno y la constructora aporta la experiencia para diseñar, construir y vender, en un <strong>proyecto conjunto con ganancia compartida</strong> al vender, según lo que se pacte en el contrato.</p>
<h2>El contexto: un sector que se mueve</h2><p>Las ventas de la construcción en Ecuador sumaron USD 6.206 millones entre enero y septiembre de 2026, 17,1 % más que en 2025 ({a('https://www.diligence.ec/p/diligence-diario-16-de-diciembre-5de','Diligence',True)}). Hay demanda, pero un proyecto solo tiene éxito si el producto, el precio y la venta están bien pensados desde el inicio.</p>
<h2>Cómo funciona el modelo, paso a paso</h2><ol><li><strong>Diagnóstico del terreno:</strong> informe de regulación municipal, metros construibles, uso de suelo y entorno.</li><li><strong>Estudio de factibilidad:</strong> qué producto conviene (casas, departamentos, locales), cuántas unidades, a qué precio y en qué plazo se venden.</li><li><strong>Acuerdo de asociación:</strong> aportes de cada parte, forma de reparto de la ganancia, plazos y garantías, revisados por abogados.</li><li><strong>Diseño y permisos:</strong> arquitectura, ingenierías y aprobación municipal.</li><li><strong>Comercialización y obra:</strong> preventa, construcción con dirección profesional y entrega.</li><li><strong>Liquidación:</strong> al vender, se reparte la ganancia según el contrato.</li></ol>
<h2>Qué aporta Skyline</h2><ul><li>Ingeniería y arquitectura, con diseño bajo la NEC.</li><li>Finanzas: presupuesto, flujo de caja y estructura del proyecto.</li><li>Marketing y ventas: marca del proyecto, campañas y equipo comercial.</li><li>{a('/services/gestion-proyectos/','Dirección de proyectos')} durante toda la obra.</li></ul>
<h2>Qué preguntas hacer antes de asociarte</h2><ul><li>¿Qué proyectos ha construido y entregado la constructora?</li><li>¿Cómo se valora el terreno y cómo se reparte la ganancia?</li><li>¿Qué pasa si el proyecto se retrasa o no se vende al ritmo esperado?</li><li>¿Cómo vas a recibir información del avance y de las cuentas?</li></ul>
<p>Un proyecto conjunto no es un producto financiero ni garantiza un rendimiento: su resultado depende del mercado y de la ejecución. Por eso empezamos siempre con un análisis de factibilidad sin costo. Conoce el modelo de {a('/services/socio-inmobiliario/','socio estratégico de Skyline')} o revisa cómo trabajamos en {a('/zonas/ibarra/','Ibarra')} y {a('/zonas/ambato/','Ambato')}.</p>"""
},
{
"slug": "manta-tonsupa-segunda-vivienda-playa-2027",
"date": "2026-12-30",
"cat": "Mercado",
"title": "Manta y Tonsupa en 2027: qué revisar antes de comprar una segunda vivienda en la playa",
"seo_title": "Comprar departamento en Manta o Tonsupa en 2027: guía de segunda vivienda | Skyline",
"desc": "Manta tiene unas 1.800 unidades frente al mar y unos diez proyectos en construcción, con un promedio de USD 1.590 por m². Lo que debes revisar antes de comprar en Manta o Tonsupa.",
"img": "torre-tarde",
"keywords": "departamentos Manta 2027, departamentos Tonsupa, segunda vivienda playa Ecuador, corretaje Manta, precio m2 Manta",
"related": ["/zonas/manta/", "/zonas/tonsupa/", "/services/corretaje/"],
"sources": [["El Universo, Manta frente al mar", "https://www.eluniverso.com/noticias/ecuador/departamentos-frente-al-mar-en-manta-nota/"], ["Notimercio, 13-nov-2026 (MarketWatch)", "https://notimercio.ec/2026/11/13/quito-concentra-562-proyectos-inmobiliarios-y-manta-registra-el-mayor-precio-por-metro-cuadrado/"]],
"body": f"""<p>La costa sigue atrayendo a compradores de la Sierra. En Manta, el precio promedio llega a <strong>USD 1.590 por m²</strong>, con 2.008 unidades en oferta según MarketWatch (julio de 2026), en parte por la demanda de segunda vivienda de compradores de Quito y Ambato ({a('https://notimercio.ec/2026/11/13/quito-concentra-562-proyectos-inmobiliarios-y-manta-registra-el-mayor-precio-por-metro-cuadrado/','Notimercio',True)}). La ciudad cuenta con al menos 1.800 departamentos en unos 20 edificios del borde costero y alrededor de diez proyectos en construcción ({a('https://www.eluniverso.com/noticias/ecuador/departamentos-frente-al-mar-en-manta-nota/','El Universo',True)}).</p>
<h2>Manta o Tonsupa: perfiles distintos</h2><ul><li><strong>Manta:</strong> ciudad con aeropuerto, centros comerciales y servicios todo el año. Conviene si buscas vivir parte del año o alquilar con más continuidad.</li><li><strong>Tonsupa (Atacames):</strong> destino de playa cercano a Quito por carretera, con demanda concentrada en feriados y temporada. Conviene si priorizas descanso familiar y uso propio.</li></ul>
<h2>Checklist antes de comprar en la playa</h2><ul><li><strong>Diseño sísmico y estructura:</strong> la costa es zona de alta sismicidad; pide memoria estructural y cumplimiento de la NEC.</li><li><strong>Salitre y mantenimiento:</strong> carpintería, herrajes y equipos deben resistir ambiente marino; pregunta por la alícuota real.</li><li><strong>Servicios básicos:</strong> agua, alcantarillado y energía de respaldo en temporada alta.</li><li><strong>Documentos:</strong> licencia de construcción, fideicomiso o garantías, y promesa de compraventa clara.</li><li><strong>Uso para alquiler:</strong> si piensas alquilar, revisa el reglamento del edificio; no asumas ingresos que no estén verificados.</li></ul>
<h2>Cómo te ayudamos</h2><p>Nuestro {a('/services/corretaje/','corretaje inmobiliario')} filtra opciones en {a('/zonas/manta/','Manta')} y {a('/zonas/tonsupa/','Tonsupa')} según tu presupuesto, crédito y uso, y revisa la documentación antes de que firmes. Si tienes un terreno en la costa, también puedes evaluarlo como socio estratégico.</p>"""
},
]

added = 0
for p in NEW:
    if p["slug"] not in slugs:
        posts.append(p); added += 1
P.write_text(json.dumps(posts, ensure_ascii=False, indent=1), encoding="utf-8")
print("added", added, "total", len(posts))
