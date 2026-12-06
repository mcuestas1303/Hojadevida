# Consumo por video

Registro de lo que cuesta producir cada video, para estimar el siguiente. Pedido del dueño
(2026-11-21): «necesito que quede registrado aproximadamente cuánto se consumiría del límite
con la generación del video para ir estimando costos».

Se gastan dos límites distintos y se anotan los dos:

| Límite | En qué se mide | De dónde sale el dato | Qué no se sabe desde aquí |
|---|---|---|---|
| **Créditos de Higgsfield** | Créditos | Cotización antes de generar y `costos.md` de cada proyecto | El saldo exacto: la conexión no lo entrega. Último saldo anotado por el dueño: unos 888 créditos el 2026-11-09 |
| **Uso de Claude** | Tokens de los agentes del equipo (miles = k) | Lo que reporta cada agente al terminar | Qué porcentaje del límite del plan de Claude representa: eso solo se ve en la app (Configuración → Uso). La conversación principal también consume y no se puede medir desde dentro |

Cómo se usa: al terminar cada fase se anota aquí lo gastado. Antes de empezar un video nuevo se
mira el más parecido y se toma su total como estimación. Cuando el dueño anote cuánto subió su
medidor de uso de Claude durante un video, se agrega en la columna «% del límite de Claude» y
desde entonces la estimación se puede dar en porcentaje.

## Resumen

| Video | Tipo | Créditos gastados | Créditos que faltan (estimado) | Tokens de agentes | % del saldo de créditos (sobre 888) | % del límite de Claude |
|---|---|---|---|---|---|---|
| Hola, granja (cap. 1, 88 s, generador de video) | Capítulo infantil 16:9 | 7,5 | 44 en borrador + 88 en final = 132 | 885 k hasta la definición de clips | 0,8 % gastado; 15,7 % al terminar | sin dato |
| Tin y Tan: casete y lápiz (unos 30 s, dibujado con código) | Short 9:16 | 4,8 | 0 previstos | 558 k hasta el video v1 y su ficha; +160 k del prompt v2 (dos pasadas del director de prompts) | 0,3 % | sin dato |
| Tin y Tan: la espera de GTA 6 (26,5 s, dibujado con código) | Short 9:16 | 3,2 (voz) | 0 previstos | 57 k de investigación + 126 k del prompt + 74 k de color + 359 k de montaje, render y dos vueltas de revisión | sin dato | sin dato |

Lectura rápida:

- Un capítulo hecho con generador de video cuesta sobre todo **créditos**: unos 1,6 créditos por segundo de video terminado (0,5 en borrador + 1 en final + keyframes).
- Un video dibujado con código casi no cuesta créditos (solo la voz: unos 0,1 créditos por segundo de voz) y cuesta sobre todo **uso de Claude**.
- El primer video de una serie cuesta mucho más uso de Claude que los siguientes, porque incluye definir personajes, lugar, reglas y plantillas. Lo que sigue reutiliza todo eso.

## Hola, granja — detalle

Créditos (ver `proyectos/2026-11-20_hola_granja/costos.md`):

| Pieza | Créditos | Estado |
|---|---|---|
| 5 keyframes (1 descartado) | 7,5 | Gastado |
| 16 clips en borrador, 88 s a 480p | 44 | Cotizado, sin autorizar |
| 16 clips finales, 88 s a 720p | 88 | Cotizado |
| Voz en tres idiomas y música | sin cotizar | Falta decidir cómo se hacen |

Uso de Claude, por fase del manual (tokens que reportó cada agente):

| Fase | Trabajo | Tokens |
|---|---|---|
| 4 | Ficha pedagógica y su corrección | 57 k |
| 4 | Guion: primera versión y dos reescrituras | 54 k |
| 4 | Revisión del guion: tres vueltas | 64 k |
| 4 | Paquete de publicación en español | 127 k |
| 4 | Voz en inglés y portugués | 29 k |
| 4 | Decisiones de idioma de la pedagoga y revisión de la psicóloga | 154 k |
| 5 | Prompt de video | 60 k |
| 6 | Definición de dos keyframes | 72 k |
| 6 | Opinión sobre el encuadre | 34 k |
| 6 | Restricciones críticas y definición de los 16 clips | 119 k |
| 6 | Revisión de la definición de clips | 117 k |
| | **Total del capítulo hasta aquí** | **885 k** |

Faltan: generación por etapas, revisión de cada clip, montaje, rúbrica y publicación.

Trabajo de una sola vez para toda la serie (no se repite en cada capítulo):

| Trabajo | Tokens |
|---|---|
| Estrategia de monetización, primera versión | 164 k |
| Estrategias de TikTok e Instagram | 312 k |
| Evaluación del VPN y vías desde El Salvador | 183 k |
| Estudio de la biblioteca de prompts | 150 k |
| Estrategia de monetización con fuentes oficiales | sin dato (no se recuperó la cifra) |

## Tin y Tan: casete y lápiz — detalle

| Pieza | Créditos | Estado |
|---|---|---|
| Voz de Tin (Kevin), 21,8 s | 2,2 | Gastado |
| Voz de Tin v2, líneas 4, 5, 6 y 8 en pulgadas y pies (autorizada por el dueño; la generó producción) | 1,8 | Gastado |
| Voz de Tan (Zelda), 12,5 s | 0,8 | Gastado |
| Imagen | 0 | Se dibuja con código |
| Música y efectos | 0 previstos | Con código; si hubiera que generarlos, se cotiza antes |

| Fase | Trabajo | Tokens |
|---|---|---|
| 3 | Carpeta, brief, línea de tiempo de la voz (conversación principal) | sin medir |
| 5 | Prompt del video (16 tomas, 30 s) | 131 k |

| 6 y 7 | Dibujo, audio, render y dos vueltas de revisión con código (20 min de trabajo) | 274 k |
| 4 | Ficha de publicación en el formato del publicador | 153 k |
| | **Total hasta el video renderizado y su ficha** | **558 k** |

Faltan: revisión del equipo de producción, escucha del audio, ajustes y publicación.

## Trabajo de estudio que no es de un video (2026-11-21)

| Qué | Tokens de agentes | Créditos |
|---|---|---|
| Radar de tendencias, primera versión (comercial) | sin anotar al entregarse | 0 |
| Estudio de títulos (comercial), 64 consultas | 223 k | 0 |
| Color con intención en el prompt del short 2 (director de prompts) | 74 k | 0 |
| Short 2: firmas del equipo (sonido 110 k, supervisor 358 k, fotografía 71 k), perfil emocional 219 k, montaje y cinco renders 559 k | ≈ 1,3 M | 0 |
| Plan para entrar al Programa de socios (comercial) | 173 k | 0 |
| Biblioteca de efectos y prueba técnica de profundidad (4 renders) | 324 k | 0 |
| Investigación: capítulo 14, efectos y emoción | 293 k | 0 |
| Short 3 (Jensen Huang y la tarjeta de 1999): análisis de temáticas en dos vueltas 305 k; prompt, perfil emocional y ficha 352 k | 657 k | 0 gastados; 3,7 cotizados de voz |
| Short 3 (regreso de Jensen Huang): prompt de la noticia 390 k; firma del lápiz bumerán 222 k; montaje y tres renders 1,06 M; supervisor en dos vueltas 596 k | ≈ 2,3 M | 3,7 (voz de Tan 1,1 y de Tin 2,6) |
| Short 4 (What Is GTA 6 / GTA 7): brief, dirección y prompt (agentes) + construcción en el motor de acción, composición, sonido y controles (una bifurcación; tokens sin medir) | sin medir | 3,1 (voz de Tin 2,6 y de Tan 0,5) |
| Short 4, versión 2 (encuadre: cámaras, techo, acción secundaria, dos renders completos y controles; una bifurcación, tokens sin medir) | sin medir | 0 |
| Short 5 (GTA 6 on PC): animática v0 a v5 en el motor, cadena de un comando, control ampliado y capa común del canal (tokens sin medir); voz | sin medir | 2,9 (voz de Tin 2,1 y de Tan 0,7; la de Tin salió sin su primera línea, regenerada aparte por 0,1) |
| Short 5: voz real colocada en la animática v5, render (930 f en 1 212 s), composición en paleta de noche, sonido y video v1; herramientas comunes ampliadas | sin medir | 0 |
| Short 5: v2 (un render de 930 f, composición y sonido) y dos rondas de firma de los cinco oficios | ≈ 1,3 M (agentes: v1 ≈ 0,66 M; v2 ≈ 0,61 M, casi todo relectura del contexto de cada agente) | 0 |
| Prueba de empalme sobre imágenes reales (7,5 s): tres vueltas de firma (565 k medidos; 341 k se fueron en dos «no» de continuidad que hoy ve un programa); código y 7 renders sin medir. **Queda en el banco de trabajo:** paradas con imagen real y objetos de paso que giran en `jugadas2.js`; `control_empalme.py` | 565 k + sin medir | 0 |
| Piloto del universo, adelanto antes del bloque B: formato 16:9 opcional en el motor (`FORMATO=16x9`; el vertical sale idéntico, 6 fotogramas comparados), `control_de_forma.py` con cuentas y color plano, revisión técnica de las voces locales. **Reutilizable:** los tres | sin medir (conversación principal) | 0 |

| Piloto del universo, parte del Creador: hoja de vuelo y acciones del rival (2,5 min de máquina), cinco guiños y siete dibujos del espacio (15 s), seis recursos bajados y medidos (1,14 GB). **Reutilizable:** `herramientas/cuaderno_espacio.py` (un dibujo nuevo es una función corta), poses `flota`, `despedido`, `empuja` y `aguanta` del rival, banco `entornos_reales/` con contraste medido por zonas, discos y mapas de `entornos_dibujados/espacio/` | sin medir (conversación principal) | 0 |

| Piloto del universo, paquete del Generador (2026-12-05): receta ejecutable, prompt de 15 tomas, brief, dirección corta, ficha, publicación del largo y de 4 recortes, licencias; perfil emocional por agente. **Reutilizable:** la receta como molde de largo por bloques (bloques, recortes, guiños, piezas produce/integra), la dirección corta que remite a la receta en vez de repetirla, 9 términos de astronomía en el glosario, los títulos ya filtrados. **Lo que más costó:** las dos vueltas de revisión de la orden, no la escritura | agente 114 k (medido); conversación principal sin medir | 0 |

| Piloto del universo, bloque B (pelea sin suelo y viaje con llegada, 9 s en 16:9): 7 renders completos (≈ 58 min de máquina, ≈ 2 s por fotograma) y 4 medidas en seco; dos vueltas de continuidad, las dos «no» (vuelta 1: seis motivos, 234 k; vuelta 2: los seis resueltos y uno nuevo, el gancho de Tin no conecta). Sin otras firmas ni puerta. **Lo que costó el «no»:** 234 k de la primera vuelta más un render; cinco de sus seis motivos los ve hoy un programa. **Reutilizable:** `control_de_personajes.py` (7 comprobaciones, sirve en seco), jugadas sin suelo, `despedidoPorEscalas` con llegada y seguidores, lápiz de Tin en el esqueleto 2, calibración de tamaño del rival (`calibra_tamano.js`), hojas de contacto 16:9 sin deformar. **Falta volver control:** que el golpe conecte (estrella y puño tocando al que recibe) | 234 k (vuelta 1, medido) + vuelta 2 y conversación principal sin medir | 0 |
| Piloto del universo, bloque B, tercer intento (autorizado por el dueño a través del Motor; tope 2,6 pruebas): «golpe conecta» y «mano del lápiz fuera de la cara» sumados a `control_de_personajes.py` (9 comprobaciones), gancho en el aire que el motor coloca solo bajo el mentón del que recibe, 5 medidas en seco, 2 tandas de fotogramas sueltos y **un** render completo (≈ 9 min; ≈ 25 min más de máquina en medidas). Continuidad APROBÓ (96 k) y después animación, fotografía, sonido y edición (60 k + 59 k + 47 k + 67 k); puerta de presentación: PASA sobre `185abce6eca6`. **Total del bloque:** 8 renders completos, tres vueltas de continuidad (≈ 410 k) y cuatro firmas (≈ 232 k); ≈ 2,6 pruebas, en el tope. **Reutilizable:** el control completo (cualquier golpe de fuerza 2 o 3 de cualquier pieza queda medido), `MEDIDAS2.ganchoAire`, poses de vuelo con el lápiz fuera de la cara, despedido que vuela a unos. **Sin probar:** audio, movimiento real (se firmó sobre hojas), relevo del lápiz y los bloques A, C, D y E | ≈ 328 k (agentes); conversación principal sin medir | 0 |
| Piloto del universo, bloque A (lado a lado, real ↔ dibujado, crecer y `transforma`, ≈ 10 s en 16:9): 2 renders completos (≈ 12 min de máquina) y 6 medidas en seco o tandas sueltas (≈ 43 min); continuidad dijo NO a la primera (121 k: el empuje se leía golpe a la cara y el toque dejaba al rival doblado hasta el gancho) y APROBÓ la segunda (116 k) sobre `e8f8c02366ea`. **Total del bloque:** ≈ 1,0 pruebas más la firma única de fotografía por `transforma` (tope del Motor: 1,3). **Lo que costó el «no»:** 121 k y un render; hoy lo ve un programa (comprobación 11, «nadie se ensaña»). **Reutilizable:** `toque` (empuja con dos manos abiertas, coloca con toque de fuerza 1; el que recibe vuelve a guardia), `lamina` real o dibujada con `gesto`, `crece`, `quedaEnElAire`, `espacio`, `estela` de vuelo, y el control con 11 comprobaciones. **Sin probar:** audio, movimiento real (se firmó sobre hojas), el color definitivo de la estela (lo elige el dueño) | 237 k (continuidad, medido) + fotografía y conversación principal sin medir | 0 |
| Piloto del universo, bloque C (apertura en tono plano, relevo del lápiz, remate y cierre, ≈ 11 s en 16:9): 2 renders completos (≈ 16 min) y 6 medidas de fotogramas sueltos (≈ 34 min); continuidad dijo NO a la primera (127 k: el rival giraba y saltaba al quedar en reposo; restos de estela sobre el tono plano final) y APROBÓ la segunda, acotada, sobre `5e8b0f3629a4`. **Lo que costó el «no»:** 127 k y un render; hoy lo ven dos programas (comprobación 13 y restos a tamaño completo en `control_de_forma.py`). **Reutilizable:** `lapizSuelto` (el lápiz en el aire, anclado a las manos), `papel` (tono plano pegado a la cámara o como telón en el mundo), consecuencia `quedaAtras`, poses del relevo, comprobaciones 12 y 13. **Sin probar:** audio, movimiento real, firma de los otros cuatro oficios (van sobre el piloto armado) | 228 k (continuidad, medido: 127 k + 101 k); conversación principal sin medir | 0 |
| Piloto del universo, bloque E y piloto armado (84 s en 16:9, 2517 fotogramas, 10 paradas, 22 líneas de voz, 10 tarjetas): cinco medidas completas en seco (≈ 48 min de máquina cada una) y parciales, **un** render largo (80 min, ≈ 1,9 s por fotograma), mezcla y composición (≈ 25 min); un agente de exploración (176 k) y continuidad sobre `e6a01b517571` (174 k; pronóstico 130–150 k): **NO**, por un solo motivo, el cierre: Tin queda cortado por el borde derecho de f2397 a f2516 y el tono plano final no queda limpio. **Total del piloto a esta altura:** ≈ 6,5 pruebas (tope 6,5), 0 créditos; faltan cuatro firmas y la corrección del cierre, que piden otro render largo. **Lo que costó el «no»:** 174 k y 80 min de máquina; lo habría visto un programa: `control_de_personajes.py` exime a quien tiene salida declarada sin exigir que termine fuera del cuadro, y no se corrió `control_de_forma.py` porque el piloto no tiene `forma.json`. **Reutilizable:** `control_de_textos.py`, `une_voces.py`, composición y sonido en 16:9, agarre y suelta, anillo de tinta en lo real, `--laminas` en el control de empalme | exploración 176 k y continuidad 174 k (medidos); conversación principal sin medir |
| Piloto del universo, arreglo del piloto armado (dueño, 2026-12-06: «arreglalo… sistematices»): ciclo nuevo (medida en seco de 3,5 min, `control_previo.py`), **un** render largo (81 min) y 19 fotogramas rehechos sin otro render; el control con imagen encontró cuatro cosas después del render (fundido de apertura, corte de cámara contado como aparición, contraste informado de a un fallo, destellos medidos recién al componer) y cada una quedó como comprobación o caso de prueba (≈ 6 pasadas de 12 min: ≈ 1,2 h que el ciclo siguiente ya no paga); continuidad acotada APROBÓ sobre `ae9ed1721c5e` (116 k; la primera, completa, costó 174 k). 0 créditos. Sin las otras cuatro firmas: la puerta no pasa. | continuidad 116 k (medido); conversación principal sin medir | 0 |
| Piloto del universo, firmas del piloto armado (dueño: «Si», «Rehace la linea»): revisión combinada de animación, fotografía y edición (264 k) y sonido (104 k) sobre `ae9ed1721c5e`; edición y sonido pidieron un cambio cada una (tarjeta sobre la sonda; «Oort» sonaba «Oot»); línea 11 rehecha con la voz local, tarjeta movida, remezcla y recomposición sin render; vuelta corta de los cinco retomando a los mismos agentes (≈ 35 k) sobre `9c3a2371982e`: **la puerta PASA**. **Lo que enseña:** retomar al mismo agente para la vuelta corta cuesta ≈ 10–12 k por oficio, no otra firma entera; el control de voz por línea (2 min) habría evitado la segunda vuelta de sonido. | firmas 403 k (medido); conversación principal sin medir | 0 |
