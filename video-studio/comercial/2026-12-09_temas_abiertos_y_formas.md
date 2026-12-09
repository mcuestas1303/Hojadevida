# Temas abiertos y repertorio de formas — Tin & Tan (Motor, 2026-12-09)

Corrección del dueño (2026-12-09): «El tema no esta limitando y en realidad se vuelve monotono […] un hecho no se explica
solo de esa manera incluso a veces ni hay q hablar». Y al proponerle abrir las búsquedas: «si inlcluso amplialas mas no
quiero nada monotono».

Estado: **propuesta del Motor, sin aprobar y sin puntuar.** Ningún tema de aquí pasó todavía las tres puertas del motor
(7b): falta Trends «Explorar», Studio, la hoja de hechos y el filtro de políticas.

## 1. En qué se basa

- Barrido del 2026-12-09 con semillas ampliadas de 37 a 109 (`comercial/semillas_barrido.json`): 16 categorías, entre
  ellas por qué, cómo funciona, qué pasaría si, qué pasó, cuerpo, dinero, vida diaria, juegos, mitos, tiempo y escala, y
  sin palabras. Salida en `comercial/barridos/2026-12-09_abierto/` (3.209 renglones de autocompletado en US, PH e IN; 46
  videos del mes; 0 fallos).
- **Qué prueba y qué no:** el autocompletado muestra la pregunta tal como la gente la escribe en YouTube; **no dice
  cuánta gente la busca**. Las vistas de «este mes» son oferta que respondió. El volumen se lee en Trends «Explorar».
- Lo leído en oferta del mes (US): «animation vs» y «stickman animation» traen videos de 2,1 a 4,3 millones en tres
  semanas (animación sin narrador); «what if earth stopped spinning» 60 mil a 335 mil; «why do we yawn» 513 mil en 5 días
  (infantil, 24 s); «gta 6 explained» 7 a 42 millones.

## 2. Repertorio de formas (cómo se cuenta un hecho)

La forma se elige por hecho y por la emoción que debe provocar. Ninguna se usa más de dos veces seguidas (A16).

| # | Forma | Cómo se cuenta | Emoción que busca |
|---|---|---|---|
| 1 | Comparación | Una cosa al lado de otra | Asombro |
| 2 | Cómo funciona | Se desarma un mecanismo, causa y efecto | Satisfacción de entender |
| 3 | Qué pasaría si | Una consecuencia que escala | Vértigo |
| 4 | El intento que falla | Tin lo intenta y la realidad lo frena | Risa |
| 5 | La apuesta | Tin cree una cosa, Tan demuestra otra | Sorpresa, «yo también lo creía» |
| 6 | Antes y después | Cómo se hacía antes de que existiera algo | Ternura, extrañeza |
| 7 | El viaje | Se recorre algo por dentro o hacia abajo | Inmersión, tensión |
| 8 | Sin palabras | El hecho se descubre en la acción; una cifra al final | Risa, asombro |
| 9 | El origen | Quién lo inventó o por qué existe | Curiosidad satisfecha |
| 10 | Día a día | Qué pasa el día 1, el 3, el 10 | Tensión creciente |
| 11 | El mapa que engaña | Lo que se ve no es lo que es | «Me engañaron toda la vida» |
| 12 | La ausencia | Por qué algo que debería existir no existe | Intriga |
| 13 | El límite | Hasta dónde aguanta un cuerpo o una cosa | Tensión, respeto |
| 14 | La receta | Cómo se fabrica algo cotidiano, paso a paso | Asco o fascinación |

## 3. Candidatos (pregunta textual del autocompletado, US, 2026-12-09)

| Pregunta escrita por la gente | Forma | Por qué Tin & Tan |
|---|---|---|
| why don't planes fly in a straight line / over the pacific | 11 · El mapa que engaña | Tin traza la recta en el mapa; Tan le pone el globo |
| what if everyone jumped at once | 3 + 8 · Qué pasaría si, sin palabras | Toda la gente salta y no pasa nada: el remate es el anticlímax |
| how did people wake up before alarm clocks | 6 · Antes y después | Oficio real de despertar gente; comedia física |
| why does the ocean get creepier the deeper you go | 7 · El viaje | Descenso con escala, luz que se apaga |
| how does the internet actually work | 7 · El viaje | Tan viaja como mensaje por el cable submarino |
| why are there no trash cans in japan | 12 · La ausencia | Tin busca dónde tirar algo y no encuentra |
| why do we yawn when someone else yawns | 8 · Sin palabras | El contagio se ve; termina con el espectador |
| what happens if you don't sleep | 10 · Día a día | Tin se deteriora día por día; revisar políticas (salud) |
| how long can you hold your breath | 13 · El límite | Tin contra el reloj y contra una foca |
| why does every mammal get 1 billion heartbeats | 5 · La apuesta | Ratón contra elefante; el hecho necesita fuente fuerte |
| how do elevators work / get stuck | 2 · Cómo funciona | Tin atrapado; Tan abre el mecanismo |
| who invented school | 9 · El origen | Tin quiere reclamarle a alguien |
| how do they make hot dogs | 14 · La receta | Tan no quiere mirar |
| how long would it take to spend a trillion dollars | 4 · El intento que falla | Tin intenta gastarlo y no puede |
| how big is the map in gta 6 | 1 · Comparación | Tendencia viva; la única comparación de la lista |

Descartados al leer: letras de canciones, personas reales, tarot, sucesos violentos y todo lo que sea de menores o de
personajes ajenos con derechos.

## 4. Qué falta antes de ordenar

1. Trends «Explorar» de los 15 (a mano; es lo que da el volumen) y puntuación con `puntuar_tema.py`.
2. Estadísticas del canal en Studio (las pasa el dueño o Keter).
3. Hoja de hechos por tema con fuente; filtro de políticas (5b).
4. Decisión del dueño sobre cómo se produce (`costos/2026-12-09_reinvestigacion_produccion_en_masa.md`).

## 4b. Medición de los 15 (2026-12-09; visto del dueño: «Medí los 15»)

Dos lecturas. **Oferta:** YouTube «este mes», US, por vistas (`comercial/barridos/2026-12-09_quince/youtube.tsv`).
**Búsqueda:** Trends «Explorar», búsqueda de YouTube, US, 90 días, leído a mano en cuatro grupos de cinco términos
cortos con «why do we yawn» como término común. Trends da un índice relativo dentro de cada grupo, no un número de
búsquedas; con preguntas tan específicas casi todo queda entre 0 y 3, es decir, **por debajo de lo que Trends
distingue**. No se puntuó con `puntuar_tema.py`: faltan M, H, P y E de cada tema.

| Tema | Oferta del mes (mejores videos) | Trends (promedio 90 días) | Lectura |
|---|---|---|---|
| Océano profundo | 5,16 M; 1,75 M; 640 mil (2 a 3 semanas, videos de 29 min) | «deep ocean» 42, estable | **Señal fuerte y estable** |
| Mapa de GTA 6 | Tema GTA 6: 7 a 91 M; específico del mapa 2,6 M | «gta 6 map» 11; pico 100 el 19-11, hoy 9 | **Fuerte pero cayendo**; caduca pronto |
| Cómo funciona internet | 793 mil y 642 mil (animación 3D, 3 semanas y 8 días) | 3 | **Señal media**; la oferta animada responde |
| Cómo funcionan los ascensores | 1,07 M (infantil, 32 s) | 0 | Media; el público que respondió es infantil |
| Aguantar la respiración | 740 mil; 280 mil | 1 | Media |
| Cómo se hacen los hot dogs | 0,6 a 1,7 M, pero de cocina y cata, no de fábrica | 0 | Dudosa: la oferta es otro género |
| No dormir | 0,5 a 2,4 M, casi nada responde la pregunta | «no sleep» 77 (término genérico, no sirve) | Sin lectura limpia; además tema de salud |
| Basureros en Japón | 80 mil | 1 | Débil |
| Aviones en línea recta | 19 mil; 6 mil | 0 | Débil |
| Quién inventó la escuela | 3,5 mil el específico | 0 | Débil |
| Mil millones de latidos | 5 videos con 6 a 12 vistas | 0 | **Hay oferta y nadie la mira** |
| Gastar un billón | 24 a 435 vistas | «trillion dollars» 3 | **Hay oferta y nadie la mira** |
| Todos saltan a la vez | Sin videos este mes | 1 | Sin dato: nadie lo hizo este mes |
| Antes del despertador | Sin videos este mes | 1 | Sin dato |
| Bostezo contagioso | Sin videos este mes («why do we yawn»: 513 mil, infantil, 24 s) | 0 a 1 | Sin dato |

**Orden que resulta, con lo medido:** 1) océano profundo (El viaje); 2) cómo funciona internet (El viaje); 3) mapa de
GTA 6 (Comparación), solo si sale en días; 4) aguantar la respiración (El límite); 5) ascensores (Cómo funciona).
Salen de la lista por ahora: latidos y gastar un billón. Los tres «sin dato» no se descartan ni se aprueban: nadie
publicó sobre ellos este mes, así que la demanda no se puede leer por oferta.

**Límites:** una sola lectura, un solo país en la oferta, sin estadísticas del canal (Studio) y sin hoja de hechos.
Los videos que responden en «océano profundo» son largos de casi 30 minutos y con animales; no prueba que un video
corto de palitos rinda igual.

## 5. Qué implica para la producción

La biblioteca de acciones se diseña para el repertorio entero: caminar, señalar, caer, empujar, esperar, asustarse,
bostezar, cavar, contar con los dedos. La forma «sin palabras» no usa voz: quita el paso que tumbó la versión 1 del
piloto, pero exige que la animación sola se entienda; eso no está probado.
