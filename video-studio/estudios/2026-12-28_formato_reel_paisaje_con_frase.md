# Formato para replicar: reel de paisaje con frase de reflexión

Motor, 2026-12-28. Pedido del dueño relayado por Keter, textual: «Pasaselo al motor porq si es para
replicar, me comento quien hace esos videos q solo usa un video con un paisaje natural o un paisaje
bonito y usa un plantilla de motivación o reflexión de tik tok studio que tenga muchas vistas,
elimina el nombre del creador y publica».

## Qué es (lo que vio Keter en la página de referencia)

- Reel vertical de un paisaje (atardecer, árboles, flores, lago) con una frase de reflexión encima,
  letra blanca o amarilla con borde o resplandor; el texto entra por partes.
- Duraciones vistas: 21,6 s, 25 s y 1:30.
- 15 reels recientes: de 280 a 6,1 mil vistas, la mitad con 2,6 mil o menos. Orienta, no prueba.
- Los tres de más vistas: uno de esperanza («los giros de la vida»), uno de bendición y deseo,
  uno de dominio propio («si no aprendes a calmarte…»).

## Cambio del dueño (2026-12-28): sí lleva plantilla de tendencia

Textual, relayado por Keter: «Si quiero q use plantilla de tik tok studio porq quiero q use las plantillas q estén en el
top 10 trend entonces necesito que co figuramos la selección de una plantilla en el top trend de motivación o reflexión,
la seleccion de un video del banco de videos y la publicación».

Esto reemplaza la versión anterior de esta ficha («no se usa plantilla ajena»). Las plantillas son de **CapCut** (las
mismas que ofrece TikTok). Detalle del top 10, con sus ids: nodo del Cerebro
`plantillas-de-capcut-elegir-las-de-tendencia-y-usarlas`.

## Cambio del dueño (2026-12-29): se arma con herramientas propias; TikTok/CapCut solo para consultar

Textual, en la conversación de Producción: «armalo con nuestras herramientas pero usa las mismas frases de las pantillas
la idea es que usemos lo que esta en apogeo en las plantillas de tik tok es decir tik tok solo te va a servir para
consultar». Esto reemplaza el paso 3 y los «Sin computadora» y «Decisión del Motor» de abajo: **nadie abre CapCut para
armar** y el dueño no hace pasos en el celular.

Flujo vigente de cada reel:

1. **Motor:** elige la plantilla en tendencia (paso 1) y anota su título, sus **frases tal cual** (se corrige solo la
   ortografía) y su tempo.
2. **Motor:** elige clip de Pexels/Pixabay (paso 2) y pista sin Content ID (regla de música); marca el tramo del clip sin
   gente.
3. **Producción:** llena la ficha JSON y arma con `herramientas/reel_frases.py` (guía: `plantillas/reel_frases.md`);
   tipografía, color y movimiento son del estudio. ≈ 10 min, 0 créditos. Revisión de los cinco oficios y puerta.
4. **Manager:** publica con el sí del dueño a cada pieza.

REEL-PAI-001 quedó así (Producción, commit 4b52022): frases de «No es suerte» («Tu ganas» corregido a «Tus ganas»), clip
31405817 tramo 0–11 s (después sale gente) estirado a 16 s, pista 575881 desde su segundo 3,87, −14,2 LUFS, puerta
PASA. Ya presentado al dueño.

## El flujo, en tres pasos

### Paso 1 · Elegir la plantilla (Motor, cada semana)

1. Fuente: las secciones Motivación y Reflexión de la web de plantillas de CapCut.
2. Filtro: pide **1 clip**, **9:16**, texto en español, y de preferencia marcada «uso comercial».
3. Orden: **usos por día de vida**, no usos totales (una plantilla vieja siempre gana en totales).
   Desde la segunda semana: usos de esta semana menos los de la anterior (la tendencia real).
4. Se descarta la que ya se usó en las últimas 7 piezas de la cuenta (una semana con ritmo diario), para no repetir.
5. Se toma la primera que pase el filtro. La lista queda anotada con fecha, usos y id.

Top del 2026-12-28 (por usos por día): «Te fe, no prisa» (576), «Tú solo sonríe» (400), «Dios concede» (369).

### Paso 2 · Elegir el clip del banco (Motor elige, Producción baja)

1. Bancos: Pexels o Pixabay (uso comercial libre, sin crédito), o un clip propio. Nunca un clip bajado de Facebook,
   TikTok o Instagram.
2. El clip **hace juego con el tema de la frase** de la plantilla:

| Tema de la plantilla | Paisaje |
|---|---|
| Fe, esperanza, «no prisa» | amanecer, luz que entra entre nubes, camino |
| Sonreír, amor propio | flores, campo con sol, agua clara |
| Dios, bendición | cielo abierto, montaña, rayos de sol |
| Vida, tiempo, «una vez se vive» | atardecer, tren o camino largo, olas |

3. Vertical o recortable a 9:16, al menos 1080 × 1920, sin gente reconocible ni logos, igual o más largo que la plantilla.
4. Se anota el enlace del clip y su licencia en la ficha de la pieza.

### Paso 3 · Aplicar la plantilla y publicar

1. **Aplicar la plantilla en CapCut lo hace una persona** (no hay API oficial y la licencia prohíbe entrar con robots).
   Quién lo hace: pendiente del dueño.
2. Antes de exportar se borra el tramo final con el logo, como indica la ayuda de CapCut. Nada de borradores de marca
   externos.
3. **Música:** se cambia **siempre**, porque se publica en Instagram y Facebook y la licencia de CapCut solo cubre sus
   sonidos comerciales en CapCut y TikTok. La pista libre (Pixabay, con licencia guardada) se elige **antes de armar**:
   el texto de la plantilla puede ir a ritmo con la música original, así que se busca una del mismo tempo (sin probar).
4. **Publica el Manager de redes**, con el sí del dueño a cada pieza, en **Instagram y Facebook**: el mismo video
   vertical sirve para las dos redes.
5. Medida: vistas a 7 días por plantilla y por tema. Con 5 piezas se revisa qué tema rinde.

Costo: **0 créditos** (no hay generación con IA).

## Primera pieza: REEL-PAI-001 (prueba en meca_trading)

Dueño, relayado por Keter, textual: «Las que ya tengo» y «me gustaria probemos el modelo en la de meca_trading y luego
abrimos una nueva». La prueba va en Instagram; Facebook no tiene página nombrada (sin confirmar).

| Pieza | Elección del Motor | Por qué |
|---|---|---|
| Plantilla | **«No es suerte»**, id 7681836662057405712, 1 clip, 9:16, 16 s | Es la más nueva del top (≈ 335 usos por día con pocos meses de vida: la que más está creciendo ahora). Corrección del 2026-12-28: la cuenta está vacía, sin público de trading, así que ese ya no es motivo. Regla: entre las 5 primeras gana la que más crece; cuando la cuenta tenga público medido, la que mejor calce con él. |
| Paisaje | Amanecer con un camino o sendero que sube una montaña; luz cálida que entra de a poco. Vertical, ≥ 1080 × 1920, ≥ 16 s, sin gente reconocible ni logos. Búsqueda en Pexels: «sunrise mountain trail vertical», «mountain path sunrise». | El camino que sube dice «se llega paso a paso», no por suerte; el amanecer abre esperanza. |
| Música | Sin Content ID (regla de música, abajo); piano o cuerdas inspiradoras, calma que crece; ≈ 16 s útiles; mismo tempo que la pista original de la plantilla (se mide escuchándola en la web de CapCut). Licencia guardada. | La licencia de CapCut no cubre Instagram; el tempo igual evita que el texto quede a destiempo. |

Producción propone 3 clips y 3 pistas con enlace y licencia; el Motor elige uno de cada uno. Bajarlos necesita el
permiso del dueño en la conversación de Producción. El paso en CapCut lo hace el dueño desde el celular (propuesto
por Keter, sin objeción; no es un sí textual).

**Elección del Motor (2026-12-28), sobre la propuesta de Producción:**

- **Clip:** Pexels 31405817, «breathtaking mountain sunrise over rocky peaks», 1080 × 1920, 17 s, amanecer dorado sobre
  picos de roca. Es el único que Producción revisó a ojo sin gente y cubre los 15,2 s de la plantilla sin estirarlo. No
  tiene sendero: la idea pasa de «se sube paso a paso» a «la luz llega a la cima». Sirve igual para «No es suerte».
  Licencia de Pexels: uso comercial, sin atribución.
- **Pista:** Pixabay 613749, «Up From Ash (Inspiring Piano)», de leberch, ≈ 140 BPM (la plantilla está en ≈ 138), la
  que más crece en los primeros 20 s (de −21,7 a −16,9 dB). Licencia de contenido de Pixabay: uso comercial, sin
  atribución.
- ~~Pista 613749~~ **descartada por el dueño** (2026-12-28, relayado por Keter): a «¿Descargamos el paisaje de Pexels y
  buscamos otra música sin Content ID?», textual: «Sí, hacelo». El clip ya tiene el sí para bajarse; la pista nueva se
  le presenta antes de bajarla.

- **Pista elegida (Motor, 2026-12-28):** Pixabay 575881, «Motivational Rise Inspiring Push», de alex-morgan, ≈ 69,5 BPM
  (139,5 en doble; la plantilla está en ≈ 138), la que más crece (de −29,5 a −12,4 dB en 20 s). Sin «Content ID» en
  su ficha (Producción leyó el HTML entero). Licencia de contenido de Pixabay. Se baja desde el celular del dueño (ver «Sin computadora»). Reserva: Pixabay 645067, «Uplifting», de AtlasAudio.

**Regla de música (desde REEL-PAI-001): «sin Content ID» es filtro al elegir, no un cambio después.** Orden de búsqueda:
1. Pixabay, solo pistas **sin** la marca «Content ID Registered» en su ficha.
2. Mixkit (licencia de música de Mixkit, se revisa la ficha de cada pista).
3. Freesound, solo CC0.
Además del filtro: tempo cercano al de la plantilla (± 5 BPM o su mitad/doble) y que crezca en los primeros 20 s. Se
guarda enlace, licencia y la captura de la ficha que muestra que no tiene Content ID.

**Sin computadora (dueño, 2026-12-28, en la conversación de Producción), textual:** «Hay necesidad de descargarlos? la
idea de tiktok studio era que los pasos sean automaticos y la menor cantidad de pasos si comenzamos a bajar videos a la
compu lo volvemos menos automatico y necesitariamos mas pasos». Producción no baja nada; todo se hace en el celular del
dueño. Pasos de cada reel (el Motor le deja preparados los tres enlaces: plantilla, clip y pista):

1. En el celular, abrir el enlace de Pexels del clip y tocar «Descargar».
2. Abrir el enlace de la pista de Pixabay y tocar «Descargar».
3. Abrir el enlace de la plantilla en CapCut y cargar el clip.
4. Cambiar la música por la pista de Pixabay y borrar el tramo final con el logo.
5. Exportar y pasarle el video al Manager.

No se usa la música de CapCut ni la de TikTok Studio, aunque diga «uso comercial»: su licencia solo vale dentro de CapCut y
TikTok, y el reel va a Instagram. Tampoco los clips de la biblioteca de CapCut, porque su licencia fuera de CapCut no está
comprobada. Pexels y Pixabay sí sirven en cualquier red.

**Prueba en CapCut web (Producción, 2026-12-28):** la plantilla «No es suerte» no abre en el editor web («Couldn't
edit this template»): solo funciona en la app del celular. El clip y la pista quedaron bajados con el sí del dueño en
`Banco de recursos externos/reel_paisaje_pai001/`, con su `licencias.md`; la pista está recortada a 16 s.

**Decisión del Motor:** REEL-PAI-001 lo arma el dueño en el celular con los 5 pasos (camino a). Así se mide cuánto tarda
el armado a mano, que es el dato que falta para decidir el ritmo diario. No se cambia de plantilla para que abra en la web
(la regla es elegir por tendencia, no por dónde abre). Manejar CapCut con Claude, desde la web o con scrcpy en el
teléfono, choca con lo que leyó Keter en su licencia («prohíbe entrar con robots»): lo decide el dueño, y hasta entonces
Producción no opera CapCut.

**Ritmo (dueño, 2026-12-28, relayado por Keter):** a «¿Arrancamos con 2 videos por semana, y solo en Instagram durante
la prueba?», textual: «diario». Un reel por día en meca_trading. Facebook: no contestado; no se prepara nada para
Facebook. REEL-PAI-001 va primero y solo: mide cuánto tarda el armado y si la plantilla sirve. El resto de la semana no se
prepara antes de ver ese resultado. Propuesta de Keter, sin el sí del dueño: tandas de 7 (7 plantillas, 7 paisajes y 7
pistas) armadas y aprobadas en una sentada, con prueba de 14 días.

**Con los carruseles:** con un reel diario no se puede evitar que coincidan con los 2 carruseles por semana. Esos días van
separados por al menos 6 horas y cada pieza se lee por separado. La cuenta empieza vacía (0 publicaciones, 2
seguidores), así que no hay semana previa para comparar: reels y carruseles se leen cada uno contra su propio
promedio.

**Medición:** en meca_trading corre el experimento de carruseles del Manager. Los reels se miden aparte (vistas a 7 días
y alcance a no seguidores, solo de los reels). La cuenta está vacía (0 publicaciones, 2 seguidores; cuenta de creador
desde el 2026-12-28): casi todo lo que se vea vendrá de recomendaciones. Pocas vistas en 14 días no prueban que el
formato falle; lo que más dice es el alcance a no seguidores y el tiempo de reproducción de cada reel.

**Programar:** el dueño preguntó, textual: «Podrias dejarlos preparados y luego solo los vas subiendo o quedan
programados». La tanda aprobada se programa (Instagram permite hasta 75 días antes en cuentas profesionales; sin probar
en esta cuenta). Programa el Manager.

## Abierto

- **Redes: Instagram y Facebook** (dueño, 2026-12-28, relayado por Keter, textual: «En instagran y facebook»).
- **Qué cuentas exactamente** (nuevas o las que ya tiene) y **quién aplica la plantilla en CapCut:** sin respuesta del
  dueño (Keter se lo pregunta). Sin eso no se arma nada.
- Sin probar: ninguna plantilla se usó todavía; no se sabe si dejan cambiar la frase ni si las del top traen la marca de uso comercial.
- Medida: con las primeras piezas se compara vistas a 7 días por tema de frase (esperanza,
  bendición, dominio propio). Sin medida, no se decide cuál rinde.
- Publica solo el Manager de redes, con el sí del dueño a cada pieza.
