# Opiniones del público · cómo entran en la historia · v1 · 2026-12-16

Cada opinión real se anota aquí, se busca su causa en el texto y se vuelve una regla de escritura. Una opinión no es una
medida: dice dónde mirar; la confirman las estadísticas del canal. Sin nombres ni datos de quien opina.

## 1. Océano (TIN-EN-L-002), antes de publicar

Dicho por el dueño el 2026-12-16 (no dijo cuántas personas opinaron): «Me dijeron que la voz la sienten muy susurada deberia
ser una voz con mas energía porque hay un punto que es cansado o no les gusta tiende a aburrir, lo otro si el objetivo es mas
informativo algo que los hubiera hecho conectar es saber el punto geografico de donde esta el hades zone, me dijeron que les
hizo recordar la fosa de las marias y les surgio la duda de cual es mas profunda, y lo otro es sobre flora y fauna con base a
profundida se que eso alarga mas el video pero el feedback considero que deberia estar.»

| Opinión | Causa en nuestro texto | Regla |
|---|---|---|
| La voz en general se siente susurrada y cansa | No hay ninguna indicación general de energía: la toma solo lleva un estilo por línea (`herramientas/voz_gemini.py`). Y las 8 líneas de Tan, el que explica, piden plano, seco, bajo, quieto o suave; ninguna pide energía | 2.1 |
| ¿Dónde queda el Hades? | Ninguna línea ni imagen ubica el lugar en el mapa | 2.2 |
| ¿Es más profunda la fosa de las Marianas? | La línea 12 dice «the deepest point ever measured» y no lo nombra, aunque es ese lugar | 2.3 |
| Falta la vida por profundidad | Las paradas muestran luz, presión y metros; ningún ser vivo | 2.4 |

## 2. Reglas de escritura (lectura del Motor: interpretación, no cita)

1. **La voz general lleva energía; el misterio se respeta.** Lo corrigió el dueño el 2026-12-16: «Ojo no es en la parte donde
   se provoca como misterio eso esta bien fue en la descripción general de la voz que me dieron ese feedback». El susurro de
   misterio se queda. Todo lo demás (presentar, explicar, conversar) se pide con energía y curiosidad, sobre todo en Tan. Cada
   línea baja nombra el momento de misterio que la justifica; si no lo tiene, sube. Antes de pedir la toma se leen los
   estilos de corrido, personaje por personaje.
   **Elegida el 2026-12-17:** la opción A de tres muestras («Elijo la A»): Tin = Puck y Tan = Kore, las voces de siempre, con
   estilos de energía en todo lo que no es misterio. El susurro no baja tanto el volumen que haya que subirlo: «que se mantenga
   el efecto pero que evite que la persona que esta viendo el video tenga que subir el volumen». Producción lo nivela solo al
   armar (`herramientas/nivelar_voz.py`; una frase más de 4 dB por debajo de la mediana no deja armar). En la v1 había 4 frases
   así; la peor, 9,7 dB abajo.
2. **Un lugar real se ubica en el mapa** la primera vez que se lo nombra: imagen de mapa y una línea corta.
3. **La comparación que el público ya trae en la cabeza se contesta en el video.** Al escribir se anota: «¿a qué les va a hacer
   acordar esto y qué van a preguntar?». Si la pregunta se responde en una línea, va adentro.
4. **En un viaje por zonas, cada zona tiene un habitante o una ausencia que sorprende.** Entra porque le pasa algo a Tin o a
   Tan (los asusta, los ilumina, les roba el lápiz), no como lista. No abre cifras nuevas: sigue habiendo una protagonista.
5. Alargar está permitido si cada segundo nuevo contesta una pregunta del público. No se alarga con pausas.

## 3. Hechos para la versión 2 del océano

- **Hades y Marianas no compiten.** La zona hadal es una franja de profundidad, desde unos 6.000 m, que existe sobre todo en
  fosas, la mayoría en el Pacífico. La fosa de las Marianas, en el Pacífico occidental, es una de ellas y tiene el punto más
  hondo medido, el abismo Challenger (≈ 10.935 m). Fuentes: NOAA, WHOI, BGS. La cantidad de fosas varía según la fuente: no se
  dice un número.
- **Flora:** la fotosíntesis acaba hacia los 200 m; más abajo no crecen plantas (hecho 1 de la hoja de hechos).

| Zona | Candidato | Estado |
|---|---|---|
| Penumbra, 200–1.000 m | Cachalote de paso, ≈ 600 m | Una fuente (NOAA Fisheries): falta la segunda |
| Medianoche, 1.000–4.000 m | Pez dragón, con luz propia | Una fuente (WHOI): falta la segunda |
| Abismo y entrada al Hades | Pulpo dumbo, filmado a 6.957 m (fosa de Java) | Dos (Guinness, Phys.org) |
| Hades | Pez caracol, filmado a 8.336 m | Dos (Univ. de Australia Occidental; Museo de Historia Natural de Londres) |
| Fondo, Challenger | Anfípodos, parecidos a camarones | Dos (National Geographic; colección de Scripps) |

La hoja de hechos general es `comercial/2026-12-09_hechos_oceano_profundo.md`; lo marcado con una fuente no se usa todavía.

## 4. Público simulado (propuesta del 2026-11-21, sin construir)

El dueño lo volvió a pedir el 2026-12-16. La propuesta existe fuera de este repositorio, en la carpeta del canal. Su límite
sigue en pie: sin calibrar con Studio encuentra fallas, no predice vistas. Las cuatro opiniones de arriba son su primera
prueba: los perfiles ven la pieza **sin conocerlas**, y se cuenta cuántas encuentran solos. Espera el sí del dueño.

### Primera prueba, 2026-12-17 (guion 1 contra guion 2, a ciegas)

8 perfiles, cada uno con peso 7. Lo hizo un solo modelo sobre el texto, sin audio ni imagen; la voz se juzgó por los estilos
pedidos. No conocía las opiniones reales.

- **Guion 1, lo que los perfiles encontraron solos:** falta de vida en el fondo (5 de 8); el Hades no se explica ni se ubica
  (5 de 8); tono apagado hacia el final, por demasiadas líneas bajas (3 de 8); Tin queda pasivo y Tan explica todo (6 de 8,
  una falla que el público real no mencionó). La duda de las Marianas la levantó el perfil que llega por búsqueda.
  **De las cuatro opiniones reales, encontró las cuatro.**
- **Notas** (de 0 a 10, promedio ponderado): terminar de ver, 6,1 → 6,5; compartir, 4,3 → 4,8. Sube sobre todo en el fan de
  naturaleza y en el que llega por búsqueda; baja en el que desliza rápido y en el que no habla inglés, por la densidad.
- **Fallas nuevas del guion 2, corregidas antes del cierre:** el Hades confundido con la zona oscura (línea 3 sin corregir);
  el récord del pez caracol mostrado a menos profundidad de la real; el mapa entrando a mitad de una frase; riesgo de pasar de
  115 s.
- **Lectura:** sirve para encontrar fallas; las notas no predicen vistas hasta calibrarlas con Studio.
