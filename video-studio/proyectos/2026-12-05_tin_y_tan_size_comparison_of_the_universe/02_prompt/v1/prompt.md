# Prompt de video para redes — Size Comparison of the Universe

Paquete del Generador de prompts para el piloto largo de Tin & Tan. La orden es
`comercial/2026-12-05_orden_piloto_universo.md` (v1.0); la hoja ejecutable es `../receta.json` (guion, tarjetas,
bloques, guiños, piezas y recortes). Este prompt dice lo mismo en prosa, toma por toma. **Si este texto y la receta
no coinciden, manda la receta y se avisa al Generador.** Los fotogramas son objetivos a 30 f/s: el motor los recalcula
con la voz real. La coreografía fina (campo `accion`) y el sonido son de Producción.

**Orden de construcción (orden, sección 12):** primero la pelea en vuelo (tomas 2 a 13), después lo demás.

## 1. Ficha técnica

- **Proyecto:** 2026-12-05_tin_y_tan_size_comparison_of_the_universe
- **Tipo:** otro
- **Número:** —
- **Serie:** ninguna
- **Objetivo de aprendizaje:** no aplica
- **Generador:** ninguno: dibujo por código con el motor de acción (`motor_de_accion/`, `FORMATO=16x9`), imágenes integradas de dominio público o CC BY y voz local con Kokoro (Tin `am_fenrir` a 1,0; Tan `af_sarah` a 0,9)
- **Aspecto:** 16:9
- **Duración total:** 84 s (objetivo 2 517 fotogramas a 30 f/s; tolerancia 80 a 88 s; se recalcula con la voz real)
- **Resolución de borrador:** 960x540 a 30 f/s
- **Resolución final:** 1920x1080 a 30 f/s, H.264
- **Precio por segundo:** 0 (render propio y voz local; 0 créditos)
- **Intentos estimados por toma:** 1
- **Código previsto:** TIN-EN-L-001 (primer largo del canal); recortes verticales TIN-EN-S-007 a TIN-EN-S-010
- **Publicación:** la decide el dueño después de ver el piloto; la hace el Manager de redes

## 2. Elenco

| Personaje | Papel en este video | Vestuario | Referencia que se sube |
|---|---|---|---|
| @tan | Pregunta (nueve líneas de cinco palabras o menos). Atrapa el lápiz al abrir y se lo pasa a Tin a la vista; abre y coloca al rival con toques de fuerza 1; pide la suscripción en vuelo; recibe el lápiz de Tin y lo lanza al cerrar | Base, paleta del espacio (tinta clara sobre negro) | personajes/tan/referencias/ y `canales/nostalgia-tin-y-tan/pruebas/2026-12-05_piloto_universo_creador/hoja_vuelo_y_acciones_del_rival.jpg` |
| @tin | Responde (trece líneas de doce palabras o menos). Lleva el lápiz en vuelo y nunca golpea con él: cierra cada salto con la mano libre; traza la Nube de Oort a puntos; da el único remate | Base, paleta del espacio | personajes/tin/referencias/principal_tin_y_tan.png y la misma hoja de vuelo |
| @duda | El rival. Estorba: empuja (parada 2), aguanta (parada 4), crece hasta 1,5 (parada 6). Nunca remata y no se borra: al final queda pequeño, quieto y atrás. Sin nombre en pantalla ni en voz | Fucsia `#FF2BD6` sobre negro, contorno solo en la silueta exterior | personajes/duda/referencias/hoja_v2_2026-11-26.png y la misma hoja de vuelo |

Poses de la hoja del Creador: Tin y Tan `vuela`, `vuela_sube`, `planea`; el rival `flota`, `despedido`, `empuja`, `aguanta`, `recibe`, y crece en tres tamaños (1,25 → 1,375 → 1,5; Tin = 1). Qué pose va en cada parada: `poses.por_parada` de la receta. En el espacio actúan sobre el negro, nunca encima del astro. Después del remate nadie toca al rival.

Objetos: `lapiz` (herramienta, nunca arma; cambia de mano siempre a la vista) y `sonda_con_disco_dorado` (parada 5; ilustra el dato).

## 3. Idea en una línea

Tin y Tan persiguen a la duda hacia afuera, golpe a golpe, y en cada parada lo anterior se vuelve un punto: quien mira
ve cuánto mide todo sin oír una lista de cifras y termina en silencio frente a lo más lejano que se alcanza a ver.

## 4. Estilo global

La pieza se dibuja por código; este bloque fija el aspecto para el motor y para cualquier pieza que produzca el Creador.

```text
Hand-drawn stick figures in notebook ink style flying through real space. Characters are flat, opaque, bold-outlined
and always readable at phone size. Backgrounds are either real astronomy imagery (public domain or CC BY, credited) or
flat to-scale discs and dotted ink drawings produced for the piece; a produced drawing never imitates a photograph.
Black space, no lens flare, no glow on characters. One accent colour: the rival's magenta #FF2BD6. Data cards in
Inter, light ink on dark, aligned to a grid. 16:9, 1920x1080, 30 fps. Opening and closing frame: flat paper tone
#F3E9D2, no border, no texture, no lines.
```

**Negativo global:**

```text
pure white full-screen frame, more than 3 flashes per second, logos, brand names, real people, flags, watermark,
text not listed in section 12, photo-realistic characters, gradient cards, pencil used as a weapon, the rival erased or
exploding, a visible edge or wall of the universe, a centre point or light burst in the final shot
```

## 5. Escenarios

- **tono_plano:** cuadro lleno de `#F3E9D2`, sin borde, textura, rayas ni margen. Solo en la apertura (f0–f5) y al final del cierre.
- **espacio_cercano:** negro con la Tierra abajo (se integra NASA SVS 4550), luego Júpiter y el Sol como discos a escala producidos.
- **espacio_estelar:** la estrella gigante producida; el sistema solar con heliopausa (se integra NASA SVS 4790, sin el rótulo de fecha); la Nube de Oort a puntos, en tinta, nunca fucsia.
- **espacio_galactico:** Vía Láctea (se integra ESO eso1339g, transformada, con «illustration»); Grupo Local producido con Andrómeda de inserto (ESA/Hubble heic2501a); Laniakea a trazos de cuaderno.
- **campo_profundo:** universo observable (ESA/Webb weic2209a reducido, o producido si no pasa el contraste que mide Producción).

**Real y dibujado (orden, sección 13):** lo real es «donde estamos» (fondo integrado, sin personajes encima); lo dibujado es «la comparación que se pone al lado». Se pasa de uno a otro con un gesto a la vista (Tan saca y coloca la lámina, o Tin la traza con el lápiz), nunca por corte seco: pasos 1 → 2, 4 → 5 y 7 → 8 (`real_y_dibujado` en la receta). La voz nunca dice «this is» sobre lo dibujado.

En todos: los tres personajes ocupan todo el ancho del 16:9; los vuelos largos cruzan el cuadro, no se quedan en la columna central.

## 6. Tomas

Cada toma es una parada o un tramo. «Voz» remite al número de línea de la receta. La jugada es la de la orden
(sección 3); Producción la baja a fotogramas con el banco.

### Toma 1 — Apertura y relevo del lápiz

- **Duración:** 3 s
- **Personajes:** @tan, @tin, @duda
- **Método:** edición
- **Escenario:** tono_plano que abre a espacio_cercano
- **Encuadre:** plano general, frontal
- **Cámara:** fija
- **Acción:** f0–f5 cuadro lleno del tono plano; f6 el lápiz entra volando; f7 portada («Size Comparison» / «of the Universe»); Tan atrapa el lápiz y se lo pasa a Tin a la vista. El rival ya está en cuadro al terminar. Ningún guiño.
- **Audio:** Tan, línea 1, desde f8: "How big is everything?"
- **Referencia:** —

### Toma 2 — Parada 1: la Tierra

- **Duración:** 6 s
- **Personajes:** @tan, @tin, @duda
- **Método:** edición
- **Escenario:** espacio_cercano
- **Encuadre:** plano general; la Tierra abajo, ellos sobre el negro
- **Cámara:** sigue el despegue hacia arriba
- **Acción:** jab de colocación de Tan (fuerza 1) y gancho ascendente de Tin con la mano libre (fuerza 3): el rival sale despedido y la Tierra queda abajo. Tarjeta «tierra». En el despegue, lejos y arriba a la derecha, pasa el telescopio dorado de espejo hexagonal (guiño E9, 45 f como mínimo, lejos de la tarjeta).
- **Audio:** Tin, línea 2: "Start with Earth."
- **Referencia:** —

### Toma 3 — Tramo de la Tierra a Júpiter

- **Duración:** 7,6 s
- **Personajes:** @tan, @tin, @duda
- **Método:** edición
- **Escenario:** espacio_cercano
- **Encuadre:** plano general de vuelo, el rival por delante
- **Cámara:** travelling lateral que acompaña el vuelo
- **Acción:** los tres vuelan; no hay golpe. En el primer tercio cruza por el fondo, de izquierda a derecha y por debajo de la línea de vuelo, un descapotable rojo con maniquí (guiño E2). Después de al menos 2 s de aire, en el último tercio y en otro plano, pasa un Marte pequeño con una camioneta angular y un banderín genérico dibujados a lápiz, estilo cuaderno (guiño E3). Los dos de fondo y de paso; ninguno recibe golpes, ninguno lleva marca, logotipo, nombre ni bandera.
- **Audio:** Tan, línea 3, al final del tramo: "Is Jupiter bigger?"
- **Referencia:** —

### Toma 4 — Parada 2: Júpiter

- **Duración:** 3,4 s
- **Personajes:** @tan, @tin, @duda
- **Método:** edición
- **Escenario:** espacio_cercano
- **Encuadre:** plano general; la Tierra y Júpiter lado a lado, a escala
- **Cámara:** fija
- **Acción:** paso de lo real a lo dibujado, a la vista: Tan saca la lámina con la Tierra y Júpiter dibujados a escala y la coloca en el cuadro (nunca corte seco). El rival empuja a Tan; Tan aguanta y lo coloca entre los dos discos (fuerza 1 contra 1, sin gancho). La Tierra junto a Júpiter es una canica. Tarjeta «jupiter».
- **Audio:** Tin, línea 4: "Jupiter is much wider than Earth."
- **Referencia:** —

### Toma 5 — Parada 3: el Sol

- **Duración:** 5 s
- **Personajes:** @tan, @tin, @duda
- **Método:** edición
- **Escenario:** espacio_cercano
- **Encuadre:** plano general que se abre hasta que cabe el Sol
- **Cámara:** alejamiento
- **Acción:** gancho ascendente de Tin con la mano libre (el único golpe de las paradas 2 y 3): al abrirse el cuadro, Júpiter se vuelve un punto junto al Sol. Tarjeta «sol» alineada con la cifra dicha. Aquí termina el recorte 1, en el impacto.
- **Audio:** Tan, línea 5: "And the Sun?" · Tin, línea 6: "The Sun is about 109 times wider than Earth."
- **Referencia:** —

### Toma 6 — Parada 4: una estrella gigante

- **Duración:** 7 s
- **Personajes:** @tan, @tin, @duda
- **Método:** edición
- **Escenario:** espacio_estelar
- **Encuadre:** plano general; el Sol como punto junto al disco de la estrella
- **Cámara:** alejamiento corto y fija
- **Acción:** agarre y suelta: el rival aguanta el primer agarre; Tan lo aparta al segundo y lo suelta hacia afuera (la jugada es de Tan: Tin lleva el lápiz). Tarjeta «estrella» con su fuente y su fecha. Primer cuadro del recorte 2: los tres en vuelo, el rival por delante, el Sol ya en cuadro.
- **Audio:** Tan, línea 7: "Is any star bigger?" · Tin, línea 8: "One giant star is far wider than the Sun."
- **Referencia:** —

### Toma 7 — Parada 5: la heliopausa

- **Duración:** 7 s
- **Personajes:** @tan, @tin, @duda
- **Método:** edición
- **Escenario:** espacio_estelar
- **Encuadre:** plano general sobre el sistema solar con la burbuja
- **Cámara:** travelling hacia afuera
- **Acción:** paso de lo dibujado a lo real, a la vista: la lámina de la estrella se aparta al soltar Tan al rival a través de ella y detrás queda el sistema solar real. Gancho ascendente con salto de Tin (mano libre): el rival cruza la línea que no se ve; a su lado pasa la sonda con disco dorado. Tarjeta «heliopausa» alineada con la cifra dicha.
- **Audio:** Tan, línea 9: "How far is the heliopause?" · Tin, línea 10: "Voyager 1 crossed it about 19 billion kilometers from the Sun."
- **Referencia:** —

### Toma 8 — Parada 6: la Nube de Oort

- **Duración:** 7 s
- **Personajes:** @tan, @tin, @duda
- **Método:** edición
- **Escenario:** espacio_estelar
- **Encuadre:** plano general muy abierto
- **Cámara:** fija, con deriva lenta
- **Acción:** sin golpe. Tin traza la nube a puntos con el lápiz mientras vuelan; el trazo queda en tinta, punteado, como hipótesis. El rival crece hasta 1,5 porque ahí nadie responde. Tarjeta «oort» a puntos. Aquí termina el recorte 2, en pregunta abierta.
- **Audio:** Tin, línea 11: "The Oort Cloud. Predicted, far beyond." · Tan, línea 12: "Nobody has seen it."
- **Referencia:** —

### Toma 9 — Parada 7: la Vía Láctea

- **Duración:** 8 s
- **Personajes:** @tan, @tin, @duda
- **Método:** edición
- **Escenario:** espacio_galactico
- **Encuadre:** plano general; la galaxia a medio cuadro sobre negro, los tres sobre el negro
- **Cámara:** sigue el combo y se abre con el tercer toque
- **Acción:** combo en el aire: el rival crecido aguanta dos toques de Tan (fuerza 1 y 1) y cae con el de Tin (fuerza 3, mano libre); sale despedido ya muy pequeño. Tarjeta «via_lactea» con «illustration». Recorte 3 completo hasta la toma 11.
- **Audio:** Tan, línea 13: "How wide is our galaxy?" · Tin, línea 14: "Count the hits." · Tin, línea 15: "The Milky Way is more than 100,000 light-years across."
- **Referencia:** —

### Toma 10 — Parada 8: el Grupo Local

- **Duración:** 6 s
- **Personajes:** @tan, @tin, @duda
- **Método:** edición
- **Escenario:** espacio_galactico
- **Encuadre:** plano general con galaxias como puntos; inserto breve de Andrómeda sin personajes encima
- **Cámara:** fija
- **Acción:** paso de lo real a lo dibujado, a la vista: Tan sostiene una lámina y Tin traza en ella con el lápiz el punto de la Vía Láctea y el de Andrómeda; el inserto real de Andrómeda entra dentro de la lámina. Tan frena al rival y lo coloca (jab, fuerza 1) entre la Vía Láctea y Andrómeda, lado a lado. Tarjeta «grupo_local».
- **Audio:** Tan, línea 16: "Is our galaxy alone?" · Tin, línea 17: "No. Andromeda is a neighbor in the Local Group."
- **Referencia:** —

### Toma 11 — Parada 9: Laniakea

- **Duración:** 6 s
- **Personajes:** @tan, @tin, @duda
- **Método:** edición
- **Escenario:** espacio_galactico
- **Encuadre:** plano general muy abierto sobre los trazos de corrientes
- **Cámara:** alejamiento
- **Acción:** gancho ascendente de Tin con la mano libre (el único golpe de las paradas 8 y 9): las dos galaxias quedan como un trazo dentro de una corriente. Tarjeta «laniakea». Aquí termina el recorte 3, en el impacto.
- **Audio:** Tin, línea 18: "Both sit in Laniakea, a supercluster mapped in 2014."
- **Referencia:** —

### Toma 12 — Llamada en vuelo

- **Duración:** 2 s
- **Personajes:** @tan, @tin, @duda
- **Método:** edición
- **Escenario:** espacio_galactico
- **Encuadre:** plano medio de Tan, los otros dos al fondo
- **Cámara:** acompaña el vuelo
- **Acción:** Tan atrapa el lápiz que él mismo lanzó al terminar la parada 9, mira a cámara y pide la suscripción sin detenerse; al terminar lo lanza corto y lo vuelve a atrapar al empezar la parada 10.
- **Audio:** Tan, línea 19: "Subscribe for facts, checked."
- **Referencia:** —

### Toma 13 — Parada 10: el universo observable y el remate

- **Duración:** 7 s
- **Personajes:** @tan, @tin, @duda
- **Método:** edición
- **Escenario:** campo_profundo
- **Encuadre:** plano general; cámara de impacto en el remate
- **Cámara:** fija, con un solo acercamiento de impacto
- **Acción:** el único remate de la pieza: Tin, con la mano libre, golpe de fuerza 3. El rival no se borra ni estalla: queda diminuto dentro de lo dibujado. Tarjeta «observable». Primer cuadro del recorte 4: Tin armando el remate.
- **Audio:** Tan, línea 20: "What's the farthest light?" · Tin, línea 21: "The oldest light in the universe."
- **Referencia:** —

### Toma 14 — El rival queda atrás

- **Duración:** 2 s
- **Personajes:** @tan, @tin, @duda
- **Método:** edición
- **Escenario:** campo_profundo
- **Encuadre:** plano general
- **Cámara:** empieza el alejamiento, al mismo ritmo que seguirá
- **Acción:** el rival termina de quedarse quieto, pequeño y atrás antes de que empiece la rampa. Después de la línea 22, silencio de voz hasta el corte.
- **Audio:** Tin, línea 22: "That's as far as we can see from Earth."
- **Referencia:** —

### Toma 15 — Cierre: vuelta al tono plano

- **Duración:** 6,9 s
- **Personajes:** @tan, @tin
- **Método:** edición
- **Escenario:** campo_profundo que se llena de tono_plano
- **Encuadre:** plano general
- **Cámara:** alejamiento continuo al mismo ritmo
- **Acción:** desde que la última parada sale de cuadro (objetivo ≈ 207 fotogramas): lo dibujado queda atrás y el cuadro se llena, en una sola rampa lenta, del tono plano de la apertura. Sin centro, punto ni destello; sin texto ni tarjeta. Tan lanza el lápiz dentro del plano y se pierde. Tin y Tan siguen opacos y con sus colores hasta el último cuadro en que se ven; salen por su vuelo o quedan chicos, nunca borrados. Corte en movimiento. Sin pantalla final. El rival no entra.
- **Audio:** sin voz
- **Referencia:** —

**Firma del lápiz en los recortes (`FIRMA_LAPIZ_BUMERAN.md` 4.4; dueño, 2026-12-05):** en cada frontera que es punto de
corte (f749–750, f1379–1380, f1979–1980 y f2039–2040) el lápiz hace un relevo por el aire dentro de la acción: Tin se
lo pasa a Tan a la vista, Tan lo lanza hacia adelante, lo atrapa al empezar el bloque siguiente y se lo pasa a Tin a
la vista (desde la llamada se lo queda Tan). Así cada recorte abre con el lápiz en el aire y cierra con el lápiz
saliendo, sin ninguna toma añadida. El lápiz no golpea a nadie, no pasa por delante de una tarjeta y no tapa una cifra
dicha. Detalle: `firma_en_recortes` de la receta. El largo conserva su firma completa al abrir y al cerrar.

## 7. Audio

- **Voz:** Kokoro, local, 0 créditos. Tin `am_fenrir` a 1,0 (13 líneas) y Tan `af_sarah` a 0,9 (9 líneas); 22 líneas, 129 palabras. Las eligió el equipo con la revisión técnica de Producción.
- **Música:** la decide y la hace Producción por código; ninguna música ajena.
- **Efectos:** de Producción. Pedido del guion: silencio de voz desde el final de la línea 22 hasta el corte; ningún efecto tapa una cifra dicha (líneas 6, 10 y 15). Estela de vuelo: bocanadas color papel en los pies de Tin y de Tan mientras vuelan por su cuenta, desde el despegue de la parada 1; el rival no la lleva; con un soplo continuo y bajo (`receta.json`, `estela_de_vuelo`).

## 8. Montaje

- **Orden:** Toma 1 → Toma 2 → … → Toma 15, en un solo vuelo continuo.
- **Transiciones:** corte directo o continuidad de movimiento; ningún fundido salvo la rampa final.
- **Texto en pantalla:** portada, tarjetas de dato y subtítulos en español, puestos en composición.
- **Formato de salida:** 1920x1080 a 30 f/s. Recortes en 1080x1920: se reencuadran desde el largo según `recortes` de la receta, con posición propia de subtítulos; cada recorte dura menos de 3 min y enlaza el largo como «video relacionado».

## 9. Presupuesto

| Concepto | Cantidad | Costo |
|---|---|---|
| Segundos generados (tomas × intentos) | 0 | 0 créditos |
| Keyframes | 0 | 0 créditos |
| Voz local | 22 líneas | 0 créditos |
| **Total estimado** | | 0 créditos; el costo es de tokens y tiempo (`costos.md`) |

## 10. Restricciones críticas

```text
CRITICAL: only the text listed in section 12 appears on screen; no logos, brand names, real people, flags or watermarks.
CRITICAL: the characters look identical in every shot (same design, colours, proportions) and stay opaque to the last frame.
CRITICAL: the pencil is a tool, never a weapon; it changes hands only on screen; Tin strikes with his free hand.
CRITICAL: one finishing blow in the whole piece; the rival is never erased and never lands a finishing blow.
CRITICAL: every figure, name or claim on screen comes from the facts file, with source and date; three spoken figures only.
CRITICAL: never a pure white full-screen frame; never more than 3 flashes per second.
CRITICAL: the background winks are never named in voice, subtitles, cards, title, cover or description.
```

## 11. Gancho, ritmo y cierre

- **Regla formal de la pieza:** un solo vuelo hacia afuera en el que cada golpe es un salto de escala y lo anterior se vuelve un punto.
- **Rejilla de tiempo:** cuatro bloques sobre 2 517 fotogramas: apertura 0–89; B1 90–749; B2 750–1379; B3 1380–1979; llamada 1980–2039; B4 2040–2517.
- **Gancho (0 a 1 s):** movimiento — el lápiz entra en el tono plano en f6, portada en f7 y la pregunta de Tan desde f8.
- **Empieza en movimiento:** sí: sin intro ni logo.
- **Motivo visual que vuelve:** el punto: cada cosa enorme termina siendo un punto junto a la siguiente.
- **Cierre:** el cuadro vuelve al tono plano del primer fotograma en una sola rampa lenta; corte en movimiento, sin pantalla final.
- **Llamado a la acción:** uno solo, hablado y en vuelo (línea 19), antes de la parada 10.

Mapa de ritmo:

| Tramo | Segundos | Pulso o intervalo | Cortes por segundo | Qué pasa (una acción) | Respiro |
|---|---|---|---|---|---|
| Apertura | 0,0–3,0 | 1 | menos de 1 | lápiz, portada y pregunta | no |
| B1, paradas 1 a 3 | 3,0–25,0 | 3 paradas | menos de 1 | Tierra, Júpiter y Sol; dos momentos de golpe | sí: el tramo de vuelo de 7,6 s |
| B2, paradas 4 a 6 | 25,0–46,0 | 3 paradas | menos de 1 | estrella, heliopausa y nube a puntos; dos golpes | sí: la parada 6 no tiene golpe |
| B3, paradas 7 a 9 | 46,0–66,0 | 3 paradas | menos de 1 | combo, vecina y corriente; tres momentos de golpe | no |
| Llamada | 66,0–68,0 | 1 | menos de 1 | suscripción en vuelo y relevo del lápiz | no |
| B4, parada 10 y cierre | 68,0–83,9 | 1 parada | menos de 1 | remate, frase segura, silencio y rampa | sí: todo el plano final |

Ocho momentos de golpe en total; en la parada 6 no hay ninguno. Dos filas seguidas no repiten jugada y consecuencia.
**No más de 3 destellos por segundo.**

## 12. Texto en pantalla y sistema de diseño

- **Tipografías:** Inter Display (SIL Open Font License 1.1)
- **Paleta:** negro del espacio; tinta clara `#F3E9D2` para personajes y tarjetas; acento único `#FF2BD6` (rival); tono plano de apertura y cierre `#F3E9D2`. Medidas de contraste: las toma Producción con `revisar_color.py`.
- **Referencias de movimiento:** hoja de vuelo del Creador (ver elenco)
- **Prohibido:** tarjetas con degradado, mayúsculas centradas sobre la imagen, tarjeta encima de un personaje, tarjeta junto a un guiño, cifra en pantalla que la fuente no dice, rótulo de fecha de la imagen integrada, texto sobre el plano final, animaciones lineales
- **Márgenes seguros y escenario:** 5 % por lado en 16:9; cada tarjeta debe caber también en la columna central que se reencuadra a 9:16 o tener posición propia en el recorte
- **Texto exacto:** todo texto en pantalla es el de la tabla de abajo, letra por letra
- **No afirmar:** universo infinito; borde o «the edge»; que hay algo afuera; que el final es un lugar; «the largest star»; que la Voyager 1 salió del Sistema Solar; que la Nube de Oort se ha visto; que la imagen de la Vía Láctea es una foto; «the oldest thing»
- **Subtítulos:** español, quemados, los de la columna `es` de la receta; los `.srt` no se suben

| Texto | Entra (s) | Sale (s) | Posición (% del cuadro) | Tamaño (% del alto) |
|---|---|---|---|---|
| Size Comparison / of the Universe | 0,2 | 2,5 | centro, 50 y 40 | 9 |
| Earth / 12,756 km wide | con la línea 2 | fin de la parada 1 | la fija Producción, lejos del guiño E9 | 4 |
| Jupiter / 11 times wider than Earth (sin «≈» a propósito: frase literal de su fuente) | con la línea 4 | fin de la parada 2 | la fija Producción | 4 |
| The Sun / ≈ 109 times wider than Earth | con la línea 6 | fin de la parada 3 | la fija Producción | 4 |
| WOH G64 / roughly 2,000 times the size of our Sun / ESO, Nov 21, 2024 | con la línea 8 | fin de la parada 4 | la fija Producción | 4 |
| Heliopause / ≈ 19 billion km from the Sun / where Voyager 1 crossed | con la línea 10 | fin de la parada 5 | la fija Producción | 4 |
| Oort Cloud / predicted · never observed | con la línea 11 | fin de la parada 6 | la fija Producción | 4 |
| Milky Way / more than 100,000 light-years across / illustration | con la línea 15 | fin de la parada 7 | la fija Producción | 4 |
| Local Group / nearly 10 million light-years | con la línea 17 | fin de la parada 8 | la fija Producción | 4 |
| Laniakea / about 500 million light-years across / as mapped in 2014 | con la línea 18 | fin de la parada 9 | la fija Producción | 4 |
| Observable universe / more than 90 billion light-years across / NASA says about 92 | con la línea 21 | antes de la línea 22 | la fija Producción | 4 |

## 13. Sonido

| Golpe o efecto | Segundo | A qué corte va atado | Origen y licencia |
|---|---|---|---|
| Ocho momentos de golpe | los fija Producción con la voz real | paradas 1, 3, 4, 5, 7, 9 y 10 (la 7 lleva tres toques) | por código, propio |
| Soplo continuo de vuelo | mientras Tin o Tan vuelan; lo fija Producción | tramos de vuelo entre paradas; se apaga en la rampa final | por código, propio |
| Silencio de voz | desde el final de la línea 22 | toma 15 | — |

- **Música:** de Producción, por código
- **Voz:** sí

## 14. Motor y revisión

- **Cómo se hace:** gráficos por código (fotograma a fotograma) sobre imágenes integradas; ningún generador de video.
- **Punto de control:** Producción arma por bloques; el control automático (`control_de_forma.py`: 10 paradas, 1 remate, plano final ≈ 207 f, tono plano medido) pasa antes de pedir firmas, y firma primero continuidad.
- **Revisión:** `revisar_fotogramas.py` y la puerta de presentación sobre la pieza terminada.
- **Qué se marca:** imagen congelada, fotograma vacío, texto cortado o tapado, personaje fuera de cuadro en 16:9 o en el reencuadre a 9:16, guiño junto a una tarjeta, lápiz que cambia de mano fuera de cuadro, blanco puro.
- **Vueltas:** las correcciones por código son gratis; rehacer una pieza ya presentada necesita el sí del dueño.
