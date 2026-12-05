<!-- Copia archivada. Se edita en proyectos/2026-12-04_tin_y_tan_how_big_is_the_universe/02_prompt/prompt.md y se vuelve a archivar. -->
# Prompt de video para redes — How Big Is the Universe? What We Can Measure

<!--
Plantilla prompt_video_redes.md llenada. Los encabezados y las etiquetas en negrita son los de la plantilla.
-->

> **ESTADO (2026-12-05, versión 1):** especificación de producción del short 6 de Tin & Tan (`TIN-EN-S-006`, hueco H03 de la
> tanda 01, «primer adelanto pagado»), escrita por el director de prompts sobre `00_brief.md` (cerrado), `02_prompt/direccion.md`
> (secciones 1 a 11, ya unidas) y `perfil_emocional.md`. **Manda la dirección y, donde un oficio contradice a otro, su sección 11
> («Reconciliación entre oficios»).** Es el **primer video con los requisitos A15 a A18**: una sola cifra, documental abierto,
> un portal de otras dimensiones con cambio de técnica (cartón armado a collage) y más elaboración gráfica.
>
> **Cómo se produce:** no hay generador de video ni de imágenes. El video se dibuja por código con el motor de acción
> (`video-studio/motor_de_accion/`: escena con Tin, Tan y el rival como dibujos 2D dentro de un mundo con profundidad) y se arma
> con la voz, los sonidos y la música. Por eso todas las tomas son «edición» y, en lugar de «Prompt de keyframe» y «Prompt de
> video», cada toma trae su **frase de cámara** y su **frase de actuación** en inglés. Los bloques de identidad de los tres
> personajes están pegados tal cual en la sección 2, por si alguna vez hace falta un generador de imagen.
>
> **BLOQUEO (sección 7 de la dirección; cambio del dueño, 2026-12-05, «Cambia a collage»): el lado B es collage** (`ESTILOS_DE_DIBUJO.md`). Las hojas en collage ya existen como prueba (`canales/nostalgia-tin-y-tan/pruebas/2026-12-04_variantes_de_estilo/`: `hoja_collage_duda.png`, `hoja_collage_tan_accion.png`, `hoja_collage_tin_accion.png`, `hoja_collage_tan_poses.png`, `hoja_collage_tin_poses.png` y `hoja_collage_lado_b.png`, con los valores de este video); son poses clave de perfil, no animación. Falta probar collage en el motor de acción (producción) y que esas hojas pasen `revisar_color.py` y la revisión de fotografía. El lado B (tomas 13 a 24, desde f276) no se produce hasta entonces; el lado A (tomas 1 a 12) sí. **La reserva es el plano azul** (dirección, 3.3 y 3b, notas «Reserva: plano azul»). Los valores de fotografía del lado B (papel `#F3E9D2`, tinta `#141B33`, portal de papel cuadriculado, rampa de luz) ya están fundidos en este prompt; **el color del rival en ese lado ya está decidido** (`#FF2BD6` con contorno de tinta de 4 px; ver la nota 9).
>
> **Notas del director de prompts (contradicciones y huecos; ninguna cambia una frase de voz, un dato ni lo que el video no afirma):**
> 1. **Reconciliación.** Los choques entre fotografía, animación y sonido están resueltos en 11.a a 11.j de la dirección, cada
>    uno con su dueño: firma «sin retorno», línea de tiempo del portal, efectos bajo la voz, cifra alineada con la voz,
>    alejamiento de versión segura, «a dos» como decisión de producción, y los demás ajustes. Aquí se aplican tal cual.
> 2. **Firma «sin retorno».** El dueño decidió el 2026-12-05 («Sí, sin retorno») la variante de `FIRMA_LAPIZ_BUMERAN.md`, 4.2.
>    No hay bucle ni empalme con f0.
> 3. **Salida del rival.** La salida cumple la ficha del rival (su ficha dice «se
>    borra empezando por la cabeza»). Decidido el 2026-12-05 (canon: ficha de `@duda` versión 2 y biblia 2.2): sale como dice su ficha, se
>    borra desde la cabeza (f813–f819) y lo último de su trazo sale como humo; la variante «desde los pies» queda descartada (toma 23 y 11.b).
> 4. **Una sola cifra (A15).** «93 billion light-years» es la única cifra dicha y escrita. La comprobación a mano de la sección 14
>    recorre la voz, el texto en pantalla y los subtítulos.
> 5. **Voz:** el texto para generar es el de 2.2 de la dirección, sin cambios de palabras ni de puntuación.
> 6. **Pista `.srt`:** no se sube ninguna a YouTube (regla del dueño, 2026-11-26): los subtítulos en español van quemados en la
>    imagen y no hay `subtitulos_es.srt` en este proyecto.
> 7. **Publicación.** Título, descripción, etiquetas y ficha técnica están en `publicacion.md` y `ficha_tecnica.md` (comercial);
>    este prompt no los toca.
> 8. **Cruce y color del lado B (2026-12-05, fotografía, ya fundido).** El cruce entra por el aro (barrido, no corte) con un tono de tránsito `#9A9792` y una rampa de 14 fotogramas, f276–f289, máximo Y = 0,82 y sin blanco puro. El pedido de Tan (f290–f317) y su subtítulo quedan fuera de la rampa; solo su anticipación (f286–f289) cae en la cola. Prueba obligatoria en un teléfono real: f264–f292.
> 9. **Color del rival en el lado B (decidido el 2026-12-05, canon e investigación): `#FF2BD6` de siempre con contorno de tinta `#141B33` de 4 px, solo en la silueta exterior (no en cada hilo de la madeja; medido en `evaluacion_rival_lado_b.md`, sección 6).** Nota de reserva: si en la prueba en teléfono el rival no se distingue del papel, entra el magenta `#C4147F` por solicitud de cambio.
> 10. **Riesgo abierto:** los planos 13 a 24 quedan frontales (los recortes no tienen vista en perspectiva), frente a la lección del short 4 («cámaras nunca todas de frente»). Salidas: composición o paralaje de capas; lo decide producción tras la prueba en el motor (11.m de la dirección).
> 11. **Regla del dueño (2026-12-05):** «Recordá que no debo elegir nada yo; solo intervengo. Quien elige son las estadísticas y las investigaciones». Por eso no queda ninguna elección pendiente suya en este paquete (color y salida del rival, bloqueo del collage; detalle en 11.n de la dirección). Siguen pidiendo su sí, por regla: la voz (créditos) y publicar.

## 1. Ficha técnica

- **Proyecto:** 2026-12-04_tin_y_tan_how_big_is_the_universe
- **Tipo:** short
- **Número:** 6
- **Serie:** ninguna
- **Objetivo de aprendizaje:** no aplica
- **Generador:** ninguno: dibujo y grabación por código con el motor de acción (`motor_de_accion/`, `palitos.py`, `efectos.py`, sonidos por código) y armado con ffmpeg y `postpro.py`. Lo único que se genera es la voz (Higgsfield `seed_audio`: Kevin para Tin y Zelda para Tan)
- **Aspecto:** 9:16
- **Duración total:** 30 s (900 fotogramas a 30 f/s; tolerancia 28 a 32 s; se recalcula con la voz real)
- **Resolución de borrador:** 540x960 a 30 f/s; prueba corta de 2 a 5 s con un fotograma por pulso (render propio)
- **Resolución final:** 1080x1920 a 30 f/s, H.264, 900 fotogramas
- **Precio por segundo:** 0 (render propio; no hay servicio de pago de imagen ni de video)
- **Intentos estimados por toma:** 1
- **Código previsto:** TIN-EN-S-006 (hueco H03 de la tanda 01; primer video con A15 a A18)
- **Voz:** una generación por personaje, estimada por sonido en ≈ 2,6 a 2,8 créditos (Tin ≈ 1,7 a 1,8 y Tan ≈ 0,9 a 1,0). **Es una estimación, no una cotización, y no está aprobada:** no se genera sin el sí del dueño con el número a la vista.
- **Publicación prevista:** YouTube Shorts; fecha y hora pendientes (las proponen producción y el Manager de redes y las decide el dueño; el calendario decía 2026-12-06 y el brief la da por no realista).

## 2. Elenco

| Personaje | Papel en este video | Vestuario | Referencia que se sube |
|---|---|---|---|
| @tan | Pregunta cinco veces («How big is the universe?», «How far can we see?», «Did light travel all that way?», «And what's inside?», «And past what we can see?»), atrapa el lápiz en f10, invita a suscribirse en f290–f317, mira el paraguas que cae 6 fotogramas y lanza el lápiz al cierre. Voz: Zelda al 110 % | Base de su ficha (rodete y bufanda mostaza); `lapiz` solo en los planos de firma y desde f866; en el lado B, recorte de collage con filete de tinta de 2 px, bufanda incluida (hoja por aprobar) | personajes/tan/referencias/principal_tin_y_tan.png |
| @tin | Responde con los hechos, enfoca el telescopio (f204–f215), dibuja y clava el compás de tinta, mide con el lápiz, barre con el compás sin vencer al rival y le pasa el lápiz a Tan en f856–f866. Nunca golpea con el lápiz. Voz: Kevin al 110 % | Base de su ficha (gorra marrón, lentes, lápiz); **sin lápiz** en los planos de firma (f0–f29 y f870–f899); en el lado B, recorte de collage con filete de tinta de 2 px, lápiz incluido (hoja por aprobar) | personajes/tin/referencias/principal_tin_y_tan.png |
| @duda | El rival: la pregunta hecha cuerpo. Trepa por el borde izquierdo (f30), crece a 1,5 veces, rompe la antena y la cornisa, cae por el portal, cae corto sobre el punto de luz, baja un escalón con cada respuesta y sale hacia el papel sin dibujar. Sin nombre en pantalla, sin voz, sin boca | Versión 2: cuerpo de palitos, madeja como cabeza con rizo de pregunta sin punto y dos huecos de papel por ojos. **En la hoja Noche su línea es fucsia neón `#FF2BD6`**; en el lado B, **`#FF2BD6` con contorno de tinta `#141B33` de 4 px** (decidido el 2026-12-05; reserva `#C4147F` por solicitud de cambio); hollín cuando se chamusca | personajes/duda/referencias/hoja_v2_2026-11-26.png |

No se sube nada a un generador: las referencias son el diseño en código y solo sirven para comparar. **Las hojas de los tres en collage
existen como prueba** (`canales/nostalgia-tin-y-tan/pruebas/2026-12-04_variantes_de_estilo/`); no se piden a ningún generador y
faltan la prueba en el motor y la revisión de color y de fotografía. **Ninguna persona real aparece ni se nombra.** «La Duda» es el nombre de trabajo del equipo: no se
dice ni se escribe en el video, en la voz, en los subtítulos, en el título ni en la portada. No se nombra ninguna marca ni institución
en pantalla. Poses del motor y de las fichas: `quieto`, `guardiaBaja`, `esquiva`, `corre`, `camina`, `explica`, `senala`, `dibuja`,
`mazoAbajo` (el compás), `invita`, `pregunta`, `saluda`, `recogido`, `pensando`, `golpeDoble`; expresiones: `curiosidad`, `concentrado`,
`sorpresa`, `eureka`, `pensando`.

**Bloques de identidad, pegados tal cual de cada ficha** (para cualquier generador de imágenes, si alguna vez hace falta; el dibujo
oficial es el de código):

@tan:

```text
Tan, an original simple stick-figure character drawn in clean flat 2D vector style: a big perfectly round deep teal head with a thick dark brown-black outline, a round darker-teal hair bun on top tied with a mustard-yellow band, dot eyes with tiny eyelash flicks, short straight eyebrows, a small curved smile with soft pink cheeks, a chunky mustard-yellow knitted scarf wrapped around her neck with two ends hanging on one side, a thin straight dark stick body with rounded line ends, stick arms with small round dot hands, stick legs with small oval dark shoes. Cream paper background.
```

@tin:

```text
Tin, an original simple stick-figure character drawn in clean flat 2D vector style: a big perfectly round warm orange head with a thick dark brown-black outline, a rounded brown cap with two light seams, a small button on top and a wide light-brown brim, small round dark-rimmed glasses with tiny white glints, dot eyes, short straight eyebrows, a small curved smile with soft pink cheeks, a thin straight dark stick body with rounded line ends, stick arms with small round dot hands, stick legs with small oval dark shoes, holding a short yellow pencil with a red eraser and an orange tip. Cream paper background.
```

@duda:

```text
An original faceless stick-figure rival drawn in flat 2D: a thin stick body made of one thick line, with a torso that leans, two stick arms ending in small round dot hands and two stick legs ending in small oval feet. Its head is a large tangled scribble, one continuous thick line looping over itself into a rough round ball, with two blank oval holes where eyes would be (no pupils, no mouth, no nose, no face) and one curl of the same line rising from the top like the hook of a question mark, without the dot. Slightly taller than a regular stick figure, the scribble head wider than a normal head. Single line color, no clothes, no accessories, no text.
```

## 3. Idea en una línea

Tan pregunta de qué tamaño es el universo; Tin responde que solo se puede medir la parte que se alcanza a ver y, mientras el rival
sube por el borde y rompe la azotea, enfoca el telescopio de cartón: se abre una hoja redonda de otro mundo y los tres la cruzan hacia
un collage de papel cuadriculado donde el compás de Tin dibuja la esfera de lo observable, con una sola cifra («about ninety-three billion
light-years»). El suelo se estira bajo un punto de luz, los puntos de tinta resultan ser galaxias, y fuera de la línea no hay nada
dibujado: nadie sabe de qué tamaño es el resto. Quien lo ve debe sentir curiosidad en el arranque, asombro en el cruce y en la
esfera, y un vértigo tranquilo al final, y salir sabiendo qué parte se puede medir y que lo demás no se sabe.

## 4. Estilo global

Bloque que se pega igual al final de toda descripción de plano que se pase al motor. Lleva los dos lados.

```text
Flat 2D ink drawing: 2D stick-figure characters standing inside a real 3D world seen with depth and parallax. Two neutrals plus one accent. Side A (f0 to f275), a night rooftop made of cardboard volumes: night blue (#141B33 sky, #27304F ground, #3A4570 near blocks, #1C2444 far blocks, #5A6690 dust and moon rim, #0B0F1F shadow) and paper cream (#F3E9D2) for the outline of every body, tools and cardboard marks; cardboard #9A6A45; one cold moon light from the upper left outside the frame, hard rim lines on the left edges, long hard shadows to the right; the only warm light is a small flat fire (#FFE45C and #B81414) at a broken antenna. Side B (f276 to the end), a collage: scissor-cut paper cutouts with a white cut border (#FDFBF4) and a dot-pattern texture, very large heads, thin gray bodies, on pale squared paper (#F3E9D2, never pure white) drawn in ink #141B33, dimension lines with empty boxes (#FDFBF4 fill, ink border), grid lines in ink at 38 and 18 percent, soft cut-paper shadows always falling down and to the right (ink #141B33 at 35 percent, no hatching); blank undrawn paper is the same #F3E9D2 sheet without grid, marks, shadows or line. The crossing arrives through the compass ring with a transit tone #9A9792 and a 14-frame ramp from f276 to f289 (never above 0.82 luminance). ONE accent, cyan #4FE3FF, only on the single figure and on the key word of the cover, always inside a dark label #0B0F1F. Tin keeps his orange head (#E07A2E) and brown cap (#7A4B2A), Tan her teal head (#2F7F7A), mustard scarf and pencil (#E8B33B): identity colors, not accents; the rival is neon fuchsia #FF2BD6 with soot outline #0B0F1F on side A; on side B the rival is #FF2BD6 with a 4 px ink outline #141B33; Tin, Tan, scarf and pencil get a 2 px ink edge on the pale paper. Contact shadows #0B0F1F at 0.55 opacity on side A only. Hard-edged flat fills, no gradients. Camera: low diagonal angles on side A, straight-on table-top views on side B (the sphere drawn as rings); no shake, no zoom, no whip pan.
```

**Negativo global:**

```text
any text, number or letter inside the 3D world other than the listed on-screen texts, any second figure or number besides the one on the card, any image, photograph, logo, mission patch or typeface of a space agency or a real telescope, any real person, a portal that resembles any known fictional portal (no spinning sparks ring, no green swirl, no orange-rimmed oval, no stone ring with glyphs, no rippling water surface, no tunnel of speed lines, no black hole disc, no door or arch of light), glow, neon on the world, lens flare, camera shake, zoom, whip pan, strobing, pure white over the whole frame, firearms or firearm silhouettes, blood, red on the rival's body, brown or gray on the rival other than soot, gradients on shapes, cyan on characters, fire, smoke, portal or grid, a drawn horizon, stars, fog or a second sphere outside the sphere on side B, a mouth or pupils on the rival, extra characters, extra fingers, uppercase centered titles, photographs, blurry particle fire, a blue sheet or a blueprint look on side B, hatching under the feet, plan or perspective views on side B, cyan on bare paper outside a dark label, a cutout without scissor edge, a sudden jump to bright white at the crossing, a glowing rim on the portal
```

## 5. Escenarios

- **azotea_de_carton** (lado A, f0–f275; entorno nuevo con altura): azotea de un edificio de cartón, de noche, sin logotipos, sin texto y sin figuras humanas. Hoja Noche, paleta B (`motor_de_accion/paletas/b_noche_de_tinta.json`). Luz: la luna, fuera de cuadro arriba a la izquierda; el fuego de la antena es la única luz cálida. Horizonte de siluetas de cartón `#3A4570` y `#1C2444` con ventanas apagadas; cielo `#141B33` liso con 5 estrellas quietas como máximo. Al inicio está entero; al terminar el lado A conserva los daños (A8).
- **collage** (lado B, f276–f899): papel cuadriculado `#F3E9D2` (no es blanco puro) con tinta `#141B33`, cuadrícula de paso inicial de 60 px (24 px o más en pantalla), cotas sin número con casilla `#FDFBF4`, cajetín con la pestaña como rótulo recortado, esfera de lo observable dibujada con compás en tinta; recortes con borde de tijera `#FDFBF4` y sombra de recorte siempre abajo-derecha; sin fuego, sin hachurado, sin polvo. **papel_sin_dibujar** es el mismo `#F3E9D2` liso con el grano fijo del canal, sin cuadrícula, cotas, trazo, sombra, puntos ni estrellas: mismo tono dentro y fuera de la esfera, sin niebla.

| Pieza (nombre de catálogo) | Dónde | Qué le pasa | Queda así |
|---|---|---|---|
| `telescopio_de_carton` en su trípode | Centro, y 744–1075 en la portada | Tin lo enfoca (f204–f215) y lo orienta a ≈ 10° hacia la izquierda; abre el portal | Queda en la azotea (lado A) |
| `pestana` de cartón con dos marcas | Fondo, x 80–330, y 400–640 | Lado B: cajetín en las mismas coordenadas; tercera marca (asterisco) en f820–f823 | Tres marcas |
| `torre_de_pc_rota` | Extremo derecho del suelo, x 800–960, y 1340–1440 | Quieta desde f0 | Igual |
| `antena` | Atrás a la derecha, x 780–930, y 1250–1350 | El puño la rompe en f84; fuego pequeño en el muñón | `antena_rota` hasta f269 |
| `tanque` de agua | Atrás a la izquierda, x 60–330, y 1150–1440 | El rival se estrella en f104 y lo abolla | Abollado |
| `cornisa` | A lo ancho, y 1440–1500 | El puño la parte en f170 | Partida |
| portal | Centro ≈ (360, 1390), ø ≈ 500 px | Se abre f240–f257, tira f258–f269, aro f264–f275 (barrido), rampa de tono f276–f289 | Cruz del pivote en el punto de caída |
| esfera de lo observable | Centrada en los tres | La traza el compás f296–f340 | Queda hasta el final |
| línea de la cuadrícula | Bajo el punto de luz | Se rompe en f520 | Rota |
| puntos de tinta y galaxias | Dentro de la esfera | Saltan en f640; resultan espirales (f672) | Quedan |
| `paraguas` | Cae por x ≥ 830, y 400–520 | Cae en f570–f579 y rebota hasta f583 | Quieto |
| asterisco y cota abierta con «?» | En la línea de la esfera, costado izquierdo | Aparecen en f820–f826 | Quedan |

**Cámaras del motor:** valores de partida de fotografía (3.6 de la dirección), a probar en la vista previa; velocidad lateral máxima
≈ 8 % del ancho por segundo; el alejamiento final es una escala uniforme de 1,0 a 0,70 (versión segura, por validar, 11.f).
**Reparto del cuadro (1080x1920):** útil x 60–960, y 380–1440 (los pies pueden bajar hasta y ≈ 1650); **franja de subtítulos y
885–1105, prohibida** para caras, contactos, cifra, cota, rival y portal (todo queda entero encima, y ≤ 855, o entero debajo, y ≥
1135); tarjeta de la cifra x 360–960, y 440–840; texto de portada x 360–960, y 400–700; pasillo de la firma x 330–750, y 1100–1340 de
c −30 a f30, solo para el lápiz. Todas las coordenadas se vuelven a medir en el render, con 30 px de despeje.

## 6. Tomas

<!--
Lado B en collage (fundido de fotografía, 2026-12-05): valores en 3.3, 3.3b y 3b de la dirección; tomas 13 a 24 frontales (riesgo abierto, 11.m).
Las 24 tomas son los 24 planos de la dirección, sección 3.6, con los ajustes de 11.j (corte en f316). 900 fotogramas a 30 f/s.
Todas son «edición»: dibujo por código con el motor de acción. «f» es el fotograma desde el inicio. Los segundos de la duración son f/30.
Cada toma trae su frase de cámara en inglés (3.6) y su frase de actuación (4.9). K = fotograma de contacto; los manda animación.
-->

### Toma 1 — Firma y portada

- **Duración:** 1,00 s (30 f, f0–f29)
- **Personajes:** @tan, @tin
- **Método:** edición
- **Escenario:** azotea_de_carton, entera: telescopio al centro apuntando al cielo, pestaña con dos marcas y `torre_de_pc_rota` quietas
- **Encuadre:** general frontal de portada a la altura de los ojos; Tan a la izquierda y Tin a la derecha, de perfil, cabeza a 25°, caras de `curiosidad`, dentro de la zona útil
- **Cámara:** fija. Frase de cámara: static locked-off shot, eye level, night rooftop, a cardboard telescope at center aimed at the sky, hard cold rim light on the left edges
- **Acción:** el lápiz ya viene girando en f0, entero y nítido, en el pasillo; vuelve en 10 f y Tan lo atrapa en f10 con el brazo de firma (95°, 108°); retroceso de brazo y cuerpo. Tin sin lápiz, con su saltito. Tan inhala y pregunta con la cabeza ladeada desde f14. Frase de actuación: Tan holds her open hand still, catches the spinning pencil with a small recoil of her arm and body, and lifts her chin to ask the question
- **Audio:** sonidos de la firma `firma_whoosh_regreso`, `firma_atrapada` (f10) y `firma_chasquido`, los de siempre. Tan empieza en f14: «How big is the universe?» (termina en f62, dentro de la toma 3). Sin música
- **Texto en pantalla:** portada «How Big?» y debajo «Facts, Checked», quieta f0–f29, a la derecha de la pestaña; el cian solo en «Big?». Sin subtítulo
- **Referencia:** firma del canal (`canales/nostalgia-tin-y-tan/FIRMA_LAPIZ_BUMERAN.md`); P-006, P-004 y P-007 quietos

### Toma 2 — El rival trepa por el borde izquierdo

- **Duración:** 0,53 s (16 f, f30–f45)
- **Personajes:** @duda
- **Método:** edición
- **Escenario:** azotea_de_carton
- **Encuadre:** general bajo en tres cuartos desde la derecha; el rival se recorta contra el cielo `#141B33` (5,3:1, medido)
- **Cámara:** fija. Frase de cámara: low three-quarter wide shot from the right, static, a large ink figure hauls itself over a rooftop ledge against the night sky
- **Acción:** dos manos de punto se agarran al borde (f30–f33); asoma la madeja de lado y el rizo se dobla hacia el telescopio (f34–f37); un pie se engancha y trepa con un tirón de brazos (f38–f41); pisa la cornisa y se endereza a 1,25 (f42–f45). Torpe y curioso, no amenazante; sin voz ni texto propios. Frase de actuación: Two ink dots grab the edge of the roof, a tangled head peeks out and turns toward the telescope, then the rival hauls one foot up, stands, and swells
- **Audio:** Tan sigue en «How big is the universe?» hasta f62. `trepa_borde`: agarres en f31, f33 y f40, solo grave, −26 dBFS (−30 si bajo «universe» se oye una sílaba de más). Entran `viento_noche` y el bordón de música cerrado en f30
- **Texto en pantalla:** subtítulo desde f30: «¿De qué tamaño es el universo?»
- **Referencia:** P-005: el rival entra trepando por el borde izquierdo (sustituye a la entrada de siempre)

### Toma 3 — El rival crece

- **Duración:** 0,80 s (24 f, f46–f69)
- **Personajes:** @tan, @tin, @duda
- **Método:** edición
- **Escenario:** azotea_de_carton
- **Encuadre:** general bajo en tres cuartos desde la izquierda; ninguna cabeza del rival a menos de 1,2 R de la de Tin o la de Tan; Tan siempre a la izquierda de Tin
- **Cámara:** fija. Frase de cámara: low three-quarter wide shot from the left, static, the ink figure grows as one stick figure steps back and the other steps forward
- **Acción:** el rival crece de 1,25 a 1,5 «como gato erizado» y camina 1,9 u (f46–f69). Tan retrocede 0,45 u **hacia el fondo** (`saltito`, f44–f50) con la cabeza a 14° hacia el rival; Tin camina 1,1 u **hacia la cámara** (f50–f62) y llega a `guardiaBaja`. Nadie se cruza de lado (defecto B2 del short 4). Frase de actuación: Tan steps back one pace and turns her head to the rival; Tin walks forward and drops into a low guard
- **Audio:** Tan termina la línea 1 en f62. Resto de `trepa_borde`: `roce_suelo` muy bajo (−34) y un grave que sube 3 dB hasta f69, a −30
- **Texto en pantalla:** subtítulo «¿De qué tamaño es el universo?» hasta f62
- **Referencia:** la pregunta toma cuerpo: nadie la trae, sube sola

### Toma 4 — Golpe 1 (K84): el puño falla y rompe la antena

- **Duración:** 1,00 s (30 f, f70–f99)
- **Personajes:** @duda, @tin, @tan
- **Método:** edición
- **Escenario:** azotea_de_carton
- **Encuadre:** medio-general en tres cuartos desde la derecha; el rival no tapa la cara de Tin; carril libre de 1,1 u
- **Cámara:** fija. Frase de cámara: low three-quarter medium-wide shot from the right, static, a swung fist misses and snaps an antenna, a small flat fire starts
- **Acción:** el rival echa el brazo atrás (f71–f77), pausa quieta de 6 f (f78–f83) y **contacto K = f84**: el puño golpea el aire donde estaba Tin, que lo esquiva (f79–f83, sale al carril libre) y rompe la antena a 0,6 u del puño; chispas y fuego pequeño, la única luz cálida. Tan corre hacia ellos (f80–f90). Frase de actuación: The rival pulls its arm back and freezes for six frames, then swings and smashes the antenna; Tin steps sideways out of the line
- **Audio:** Tin empieza «We can only measure the part we can see.» en f72. `silbido_corto` f81–f83 (−32); `antena_rompe` en f83, solo de 80 a 450 Hz, **−26 dBFS** (11.d); `fuego_enciende` en f86 (−32)
- **Texto en pantalla:** subtítulo desde f72: «Solo podemos medir la parte que alcanzamos a ver.»
- **Referencia:** A1, A4 y A5 con los tiempos medidos del canal; fallo del rival contra el mundo

### Toma 5 — Golpe 2 (K104): contra el tanque

- **Duración:** 0,67 s (20 f, f100–f119)
- **Personajes:** @tin, @tan, @duda
- **Método:** edición
- **Escenario:** azotea_de_carton
- **Encuadre:** cercano en tres cuartos desde la izquierda; el tanque redondo ocupa el centro; Tin y Tan en carriles de 1,1 u
- **Cámara:** fija. Frase de cámara: low close three-quarter shot of a round water tank, static, a figure slams into it and dents it
- **Acción:** Tin y Tan empujan juntos con las manos abiertas al rival contra el tanque (**K = f104**, `empujeConjunto`); el tanque se abolla. Tan llega corriendo (2,4 u a 6 u/s, f80–f90) y Tin camina 0,6 u. Ninguno tapa la cabeza del rival ni al otro. Frase de actuación: Tan sprints in, Tin walks to her side, and both shove the rival with open hands into the water tank until it dents
- **Audio:** línea 2 sigue. `choque_madera_bajo` y cuerpo hueco del tanque en f103, paso bajo a 500 Hz, **−34 dBFS** porque cae bajo «measure» (11.d); `fuego_crepita` desde f90 (−44)
- **Texto en pantalla:** subtítulo de la línea 2
- **Referencia:** A5: choque con reacción del mundo (A8)

### Toma 6 — El rival se despega y carga; Tin mide con el lápiz

- **Duración:** 1,53 s (46 f, f120–f165)
- **Personajes:** @duda, @tan, @tin
- **Método:** edición
- **Escenario:** azotea_de_carton
- **Encuadre:** general bajo, con la cornisa recortada en primer plano; Tin explica y Tan queda en su carril
- **Cámara:** paralaje lateral lento: 0,4 u en 46 f (≈ 6 % del ancho por segundo), de izquierda a derecha. Frase de cámara: low wide shot, slow lateral drift past a cardboard ledge in the foreground, a large figure charges and the target sidesteps
- **Acción:** Tin, en `explica`, hace un círculo con el lápiz delante del ojo (f120–f135) y lo baja; el rival se despega del tanque (f110–f125), sacude la mano chamuscada (f122–f128), cede de 1,5 a 1,35 (f148–f158) y carga (f150–f169, ≥ 3 u a ≈ 4,5 u/s). Frase de actuación: Tin makes a loop with his pencil in front of his eye, then lowers it; the rival yanks its burnt fist free of the antenna
- **Audio:** la línea 2 termina en f147; Tan dice «How far can we see?» desde f156. `roce_suelo` muy bajo (−34); `silbido` f150–f155 (−32)
- **Texto en pantalla:** subtítulo de la línea 2 hasta f147 y de la línea 3 desde f156: «¿Hasta dónde alcanzamos a ver?»
- **Referencia:** reposo con micro-acción: nadie queda clavado

### Toma 7 — Golpe 3 (K170): el puño parte la cornisa

- **Duración:** 0,67 s (20 f, f166–f185)
- **Personajes:** @duda, @tan, @tin
- **Método:** edición
- **Escenario:** azotea_de_carton
- **Encuadre:** medio-general en tres cuartos desde la izquierda; Tan esquiva en su carril libre de 1,1 u
- **Cámara:** fija. Frase de cámara: low three-quarter medium-wide shot from the left, static, a fist smashes a cardboard ledge and it splits in two
- **Acción:** el rival termina la carga y su puño parte la cornisa donde estaba Tan (**K = f170**, `falloContraMundo`); Tan lo esquiva (f163–f169) mientras pregunta, sin cambiar la cara; el puño queda atascado (f171–f177). La carga termina a 0,6 u o más de Tan. Frase de actuación: The rival charges with its fist cocked; Tan sidesteps while she asks; the fist splits the roof ledge and gets stuck
- **Audio:** `choque_madera` en banda baja y `cajas_caen` bajo, en f169, **−26 dBFS** bajo «can» (11.d); sin vidrio
- **Texto en pantalla:** subtítulo «¿Hasta dónde alcanzamos a ver?» hasta f190
- **Referencia:** daño que se queda (A8): cornisa partida

### Toma 8 — Tin corre hasta el telescopio

- **Duración:** 0,60 s (18 f, f186–f203)
- **Personajes:** @tin, @tan
- **Método:** edición
- **Escenario:** azotea_de_carton
- **Encuadre:** general bajo; Tin cruza el cuadro corriendo (se desplaza de verdad, ≥ 2,4 u a 4,3–5 u/s)
- **Cámara:** fija. Frase de cámara: low wide shot, static, one figure sprints across the whole frame toward a cardboard telescope
- **Acción:** Tin corre en línea recta hasta el telescopio y frena a su lado; Tan gira la cabeza y da un paso de 0,14 u (f200). Nadie corre en el sitio. Frase de actuación: Tin sprints across the roof in a straight line to the telescope and brakes beside it
- **Audio:** `roce_suelo`: pasos graves y sordos, uno por zancada (−34). Tan termina la línea 3 en f190; Tin dice «Only as far as light has reached us.» desde f198 (hasta f259)
- **Texto en pantalla:** subtítulo de la línea 3 hasta f190 y de la línea 4 desde f198: «Solo hasta donde nos ha llegado la luz.»
- **Referencia:** carrera con arranque y frenada

### Toma 9 — El gesto del telescopio (pago activo)

- **Duración:** 0,40 s (12 f, f204–f215)
- **Personajes:** @tin
- **Método:** edición
- **Escenario:** azotea_de_carton
- **Encuadre:** detalle: la mano gira el anillo de enfoque y el ojo está pegado al ocular (gorra y mano reconocibles)
- **Cámara:** fija. Frase de cámara: close-up of a small hand turning a focus ring on a cardboard telescope, static, one eye pressed to the eyepiece
- **Acción:** Tin apoya la mano en el anillo y acerca el ojo (f204–f207), gira el anillo dos veces ≈ 30° (f208–f212) y se detiene con el ojo pegado (f213–f215); cara `concentrado`; no mira a Tan. Frase de actuación: Tin rests his hand on the focus ring, presses his eye to the eyepiece, twists the ring twice, and holds still
- **Audio:** `enfoque_clics`: f208, f210, f212 y el último, en foco, en f215, a −32 dBFS y entre palabras de la línea 4
- **Texto en pantalla:** subtítulo de la línea 4
- **Referencia:** P-006, el telescopio abre el portal (12 f activos; cae en los segundos 5 a 10, aviso 1 de 9.3 de la dirección)

### Toma 10 — Subjetivo por el ocular

- **Duración:** 0,80 s (24 f, f216–f239)
- **Personajes:** @duda
- **Método:** edición
- **Escenario:** azotea_de_carton, vista por el ocular
- **Encuadre:** subjetivo: círculo de ≈ 440 px, centro ≈ (540, 632), con cielo `#27304F`, estrellas y retícula; fuera del círculo, cielo-hoja `#141B33` sin dibujar; el rival y todo lo de fuera no se dibujan
- **Cámara:** el círculo entero se desplaza ≈ 5 % del ancho en 24 f (≈ 6 % por segundo) con el telescopio. Frase de cámara: first-person view through a telescope eyepiece, a small round field of stars with a thin crosshair, plain flat dark paper outside the circle, the circle drifts as the tube is nudged
- **Acción:** el tubo gira 12° y vuelve (f222–f234) y el círculo se mueve con él; la mano del rival entra al círculo desde f228 y solo se ve dentro (las líneas de la mano se recortan por el círculo). Frase de actuación: Tin swings the tube left and back; a neon-fuchsia hand creeps into the circle; Tan turns her head to the rival
- **Audio:** `ocular_aire`: el sonido del lado A se encierra (paso bajo a 900 Hz) y suena un tubo hueco, −36 dBFS; roces de tubo en f224 y f232; roce grave de la mano en f228
- **Texto en pantalla:** subtítulo de la línea 4
- **Referencia:** el límite es de la mirada, no del mundo: el borde del círculo se mueve con quien mira

### Toma 11 — El portal se abre

- **Duración:** 0,60 s (18 f, f240–f257)
- **Personajes:** @tin, @tan, @duda
- **Método:** edición
- **Escenario:** azotea_de_carton
- **Encuadre:** general bajo; el disco de papel cuadriculado con vuelta de cartón `#9A6A45`, borde de tijera y sombra de recorte, de ø ≈ 500 px, centro ≈ (360, 1390), de pie en el suelo delante del objetivo; debajo de la franja
- **Cámara:** fija. Frase de cámara: low wide shot, static, a flat round disc with a cardboard rim unfolds in the air in front of a telescope, drawn by a compass line, it shows pale graph paper, a faint grid appears on the floor
- **Acción:** nace el pivote y un brazo de compás traza el círculo (f240–f243); el arco se cierra con la vuelta de cartón, el borde de tijera y las marcas de registro (f244–f251); cuadrícula quieta proyectada en el suelo (f248–f257); el cielo del interior se pliega y entra el papel de tránsito `#9A9792` con su cuadrícula trazada del borde al centro (f252–f258). El rival retrocede (f240–f246) y carga (f247–f257); Tan mira a Tin (f251–f256); Tin asiente una vez (f257–f261). Frase de actuación: The rival jerks its hand back, then charges; Tan looks at Tin and Tin nods once
- **Audio:** `portal_inhala`: papel grande que se tensa, solo grave (40 a 180 Hz), de −46 a −28 dBFS, nada por encima de 250 Hz mientras hay voz; el bordón sube. La línea 4 termina en f259
- **Texto en pantalla:** subtítulo de la línea 4 hasta f259
- **Referencia:** A17: el portal es de diseño propio (3.2 de la dirección); no usa el acento ni el fucsia

### Toma 12 — El tirón y el cruce (f270)

- **Duración:** 0,60 s (18 f, f258–f275)
- **Personajes:** @duda, @tan, @tin
- **Método:** edición
- **Escenario:** azotea_de_carton
- **Encuadre:** medio-general en tres cuartos desde la derecha; Tan y Tin a ≥ 1,1 u de carril; el aro no tapa ninguna cara
- **Cámara:** fija; el aro es lo que se mueve. Frase de cámara: low three-quarter medium-wide shot from the right, static, loose debris slides straight into a round paper opening, a large figure tumbles in, two small figures nod and leap after it
- **Acción:** fuego, humo y trozos viajan en línea recta hacia el pivote (f258–f269); el rival no frena y cae dentro (f258–f263); Tan salta en f262 y Tin en f264, por decisión, sin ser arrastrados; el aro de compás `#F3E9D2` de 3 px crece desde el borde del portal y atraviesa el cuadro (f264–f275): **f270, el aro pasa por el centro**; dentro del aro, el papel de tránsito gris `#9A9792` y los recortes del collage; fuera, cartón (el aro barre, no corta; después viene la rampa de luz de f276–f289). Aterrizan: el rival en f271, Tan en f273, Tin en f275, con una cruz fina bajo los pies. Frase de actuación: The rival is pulled over the ring and falls in; Tan crouches and leaps, Tin crouches and leaps two frames later; they land with a thin cross under each foot
- **Audio:** `implosion` (−14), `silbido_caida` f258–f263 (−22), `portal_aro` f260–f269 (−14), `cruce_hoja` en f269 (**−10 dBFS**, el momento más fuerte del video) y el lado A se corta en 2 f; clics de aterrizaje en f273 y f275. **Sin voz de f260 a f289**
- **Texto en pantalla:** ninguno (sin subtítulo en f260–f289)
- **Referencia:** A6 implosión; A17: cruce con cambio de técnica; fotograma del cruce f270

### Toma 13 — Aterrizaje: el mundo se traza

- **Duración:** 0,47 s (14 f, f276–f289)
- **Personajes:** @tan, @tin, @duda
- **Método:** edición
- **Escenario:** collage
- **Encuadre:** general fijo, frontal de mesa; la hoja se traza desde el punto de caída; queda la cruz ⊕ del pivote; sin subtítulo
- **Cámara:** fija. Frase de cámara: static locked-off straight-on wide shot, flat cut-paper collage, a thin grid draws itself outward from the landing point on pale paper while three cut-out figures with big round heads and white scissor edges land, soft paper shadow falling down and to the right
- **Acción:** se dibujan suelo, cuadrícula, cotas sin número y el cajetín (la cuadrícula aparece sin moverse, de 0 a 0,35 de opacidad); **el tono de fondo sube de `#9A9792` a `#F3E9D2` en estos 14 f (rampa lineal en valor de pantalla; máximo Y 0,82; sin blanco puro)**; Tan mira sus manos (f276–f281) y luego a Tin; Tin mira el lápiz y la cuadrícula bajo sus zapatos; el rival se levanta (f271–f297). Desde aquí, «a dos» (11.g). Frase de actuación: Tan turns her hands over and stares at them, then at Tin; Tin looks at his pencil and at the grid under his shoes
- **Audio:** se abre la música (de 380 Hz a 6 kHz en 8 f) y entra `aire_seco` en f272; `trazos_mundo`: −22 dBFS que baja a −30 en f289, cortado limpio en f289. Sin voz
- **Texto en pantalla:** ninguno
- **Referencia:** A17: «el mundo se oye dibujarse»

### Toma 14 — El pedido de suscripción y el compás

- **Duración:** 0,87 s (26 f, f290–f315)
- **Personajes:** @tan, @tin, @duda
- **Método:** edición
- **Escenario:** collage
- **Encuadre:** plano medio frontal de mesa: Tan, a cámara, es el primer plano; detrás, Tin dibuja el compás y el rival se levanta
- **Cámara:** fija (el pedido no se subraya con movimiento). Frase de cámara: static straight-on medium shot, flat cut-paper collage on graph paper, one cut-out figure with a big round head gestures while the other plants the point of a drawing compass at its feet, soft paper shadow falling down and to the right
- **Acción:** **fuera de la rampa de luz (f276–f289): el subtítulo y el gesto empiezan en f290 con el papel ya pleno; solo la anticipación de Tan, f286–f289, cae en la cola de la rampa.** Tan se vuelve a la cámara, echa el cuerpo 0,09 u atrás y, con la mano abierta junto a la cara, pulsa una vez por sílaba (f290, f297, f304, f310); cabeza a 8° y cambio de apoyo en f312. Tin traza dos líneas en el aire (f280–f293), las cierra en una bisagra y clava la punta a sus pies (f294–f296); el rival camina hacia la línea (f299–f311). Frase de actuación: Tan turns to the camera, breathes in, holds an open hand beside her face and pulses it on each syllable, then nods once; Tin draws two lines in the air with his pencil, closes them at a hinge, and plants the needle point on the floor at his feet
- **Audio:** Tan: «Subscribe: facts, checked.» (f290–f317), igualada a Tin con compresión, **sin efecto propio**: efectos a −38 dBFS o menos, música en su mínimo (≥ 20 dB bajo la voz), `compas_traza` muriendo
- **Texto en pantalla:** subtítulo desde f290: «Suscríbete: datos comprobados.»
- **Referencia:** llamado a la acción único, ≈ 0,9 s, pegado al pico tras el cruce y antes de la cifra

### Toma 15 — La esfera se cierra (K318)

- **Duración:** 1,40 s (42 f, f316–f357)
- **Personajes:** @tin, @duda, @tan
- **Método:** edición
- **Escenario:** collage
- **Encuadre:** frontal de mesa, con la esfera dibujada como diagrama de anillos; Tan fuera del carril del compás; la pata va a ras de suelo y nunca cruza una cabeza
- **Cámara:** fija. Frase de cámara: static straight-on wide shot, cut-paper collage on graph paper, a drawing compass sweeps round and a thin ink wireframe sphere drawn as rings closes around three small cut-out figures, soft paper shadow falling down and to the right
- **Acción:** Tin sostiene la bisagra y el compás gira entre sus dedos (≈ 8,6° por fotograma, f296–f340); **contacto K = f318**: la pata barre al rival a la altura de las piernas, que tropieza dos pasos (f322–f332) y queda en `guardiaBaja`; el ecuador y los meridianos trazan la esfera alrededor de los tres; se traza la cota del diámetro (f344–f356) con su casilla vacía; Tin señala la casilla (f362–f368). Frase de actuación: Tin turns the compass between his fingers; its leg sweeps low across the floor and knocks the rival into two stumbling steps; Tin points at the empty box
- **Audio:** `compas_gira` (−38 hasta f317, −34 de f322 a f336, fundido de 6 f); **`compas_barrido` con el pico en f319 a −26 dBFS y cola cortada en f321** (11.d); Tin entra con «Our best estimate: about ninety-three billion light-years.» en f322; **silencio total de efectos, camas y música desde f337**
- **Texto en pantalla:** subtítulo desde f322: «La mejor estimación: unos 93 mil millones de años luz.»
- **Referencia:** medir y golpear son el mismo gesto; la cifra sale de un instrumento

### Toma 16 — La cifra

- **Duración:** 2,27 s (68 f, f358–f425)
- **Personajes:** @tin, @tan, @duda
- **Método:** edición
- **Escenario:** collage
- **Encuadre:** héroe abierto (40 a 47 % del cuadro): la esfera entera con los tres al centro; la tarjeta arriba (y ≤ 840) y los subtítulos debajo; fuera de la franja
- **Cámara:** fija. Frase de cámara: static almost symmetrical wide shot, cut-paper collage, a thin ink wireframe sphere on graph paper with three small cut-out figures at its center and a labelled dimension line above, soft paper shadow falling down and to the right
- **Acción:** la tarjeta de la cifra entra en f368–f372 cuando Tin dice «ninety» y queda quieta f373–f452 (80 f); Tin sostiene `explica` con cambios de apoyo cada 20 f; Tan mira de la cifra al rival (f380) y vuelve; el rival, quieto, a 1,1. **Nada se mueve ni cae entre f343 y f472, y no hay ningún golpe**. Frase de actuación: Tin shifts his weight every twenty frames and holds the pencil like a ruler; Tan looks from the number to the rival and back
- **Audio:** **solo la voz**: silencio de efectos, camas y música de f337 a f437 (20 f antes de «about» y 20 f después de «light-years»); la cota, la casilla que se llena y la tarjeta no suenan
- **Texto en pantalla:** la única cifra: «≈ 93 billion light-years» sobre su casilla `#0B0F1F`, con el apoyo «observable universe · model estimate»; subtítulo de la línea 6 hasta f417
- **Referencia:** A15: la única cifra, dicha y escrita; 11.e

### Toma 17 — El suelo se estira (tramo 4)

- **Duración:** 4,33 s (130 f, f426–f555)
- **Personajes:** @tan, @tin, @duda
- **Método:** edición
- **Escenario:** collage
- **Encuadre:** frontal de mesa (alzado de la hoja cuadriculada), conservando el cuerpo entero de los tres; el punto de luz entra por el borde izquierdo y recorre la hoja de izquierda a derecha
- **Cámara:** fija. Frase de cámara: static straight-on shot, flat cut-paper collage, a small point of light made of halftone dots walks across a graph-paper grid while each square slowly grows wider, soft paper shadow falling down and to the right
- **Acción:** nace el punto de luz (f440) y camina con paso parejo (f446–f540) dejando un trazo cada 10 f; **cada cuadro de la cuadrícula se ensancha** (f470–f540, los mismos, más grandes; la marca de origen va anclada y se aleja con ella); nada adelanta al punto; el rival salta y cae corto, rompe una línea de la cuadrícula (**K = f520**, `caidaCorta`); el punto llega a los pies de Tan (f544) y dos cotas sin número, la corta (f546) y la larga (f551), cierran la comparación. Los cuerpos no se estiran. Frase de actuación: Tin lays his pencil along the row of dashes, then spreads both arms as the squares widen; the rival crouches, leaps, and lands short on a grid line that snaps
- **Audio:** Tan: «Did light travel all that way?» (f426–f474). Tin: «No. Space stretched while the light was on its way.» (f482–f550). `punto_pasos` un tic cada 10 f (−36); `suelo_estira` grave descendente (−34; −40 sobre «stretched»); `linea_rota` en f519 (**−26 dBFS**)
- **Texto en pantalla:** la tarjeta de la cifra sigue hasta f452 y sale en f453–f458; subtítulos de las líneas 7 («¿La luz recorrió todo eso?») y 8 («No. El espacio se estiró mientras la luz venía en camino.»); dos cotas sin número
- **Referencia:** A18: la luz no corrió más, el suelo creció; es la idea más difícil de leer y se prueba primero

### Toma 18 — Respiro: cae el paraguas

- **Duración:** 1,47 s (44 f, f556–f599)
- **Personajes:** @tan, @tin, @duda
- **Método:** edición
- **Escenario:** collage
- **Encuadre:** general fijo con la hoja sin dibujar arriba; zona libre para la caída; sin subtítulo
- **Cámara:** fija. Frase de cámara: static straight-on wide shot, plain pale paper above a graph-paper sheet, a small cut-out umbrella falls through a torn slit in the paper and bounces once, soft paper shadow falling down and to the right
- **Acción:** una rasgadura se abre en la hoja (f566–f568); cae un paraguas de ≥ 40 px de alto (f570–f579), rebota (f580–f583) y queda quieto; **Tan lo mira 6 f (f580–f585) sin cambiar la cara**; el rival se levanta y baja a 0,9 (f551–f562). Nadie más reacciona. Frase de actuación: A tear opens in the paper; an umbrella drops, bounces once, and lies still; Tan turns her head to it for six frames without changing her face
- **Audio:** `papel_rasga` de f566 a f568 (−26), `caida_objeto` con el cuerpo del paraguas en f570–f579 (−28, sin campana), golpe hueco de madera en f579 (−22) y rebote en f583 (−30). Sin voz; el bordón al mínimo
- **Texto en pantalla:** ninguno
- **Referencia:** P-008, siembra: cae un paraguas (14 f activos); ≈ 19,0 s, casi el segundo del objeto del short 5

### Toma 19 — Golpe 4 (K640): los puntos de tinta

- **Duración:** 1,67 s (50 f, f600–f649)
- **Personajes:** @tan, @tin, @duda
- **Método:** edición
- **Escenario:** collage
- **Encuadre:** medio-general frontal de mesa; Tin y Tan a 1,4 y 1,5 u del rival, por lados opuestos; el que está del lado de la cámara pega erguido para no tapar al rival
- **Cámara:** fija. Frase de cámara: static straight-on medium-wide shot, cut-paper collage, two small cut-out figures strike together and a large scribbled figure hits a thin curved ink line, ink dots burst out, soft paper shadow falling down and to the right
- **Acción:** Tan pregunta caminando hasta su marca (f604–f631); Tin y Tan se colocan a los lados del rival; golpe doble sin armas (**K = f640**, `golpeDoble` y `despedido`): el rival choca contra la línea de la esfera por dentro y saltan 12 a 16 puntos de tinta que se quedan flotando (f640–f646). Lo que salta no es daño. Frase de actuación: Tan walks to her mark asking the question with her eyes on the ground; Tin and Tan hit the rival from both sides; ink dots scatter
- **Audio:** Tan: «And what's inside?» (f604–f631); pausa de voz f632–f645. `golpe` grave (−12) con `linea_esfera` en f639 y `tinta_salpica` f640–f646 (−16 a −30, cola bajo −26 en f644). Tin: «Galaxies. Far more than we used to think.» desde f646
- **Texto en pantalla:** subtítulos «¿Y qué hay dentro?» (f604–f631) y «Galaxias. Muchas más de las que se creía.» (desde f646)
- **Referencia:** A6 explosión: de puntos de tinta, sin blanco a pantalla completa

### Toma 20 — Un punto que es una galaxia

- **Duración:** 1,33 s (40 f, f650–f689)
- **Personajes:** @tin, @tan
- **Método:** edición
- **Escenario:** collage
- **Encuadre:** detalle: un solo punto flotante en el centro; Tin lo señala; papel `#F3E9D2` con puntos de trama `#5A6690`
- **Cámara:** empuje ×2,0 en f650–f684 con entrada y salida suaves, sin tirón (versión segura: espiral ya dibujada con un fundido de 6 f en f672, sin zoom). Frase de cámara: slow push-in on a single halftone dot until it resolves into a cut-paper spiral with fine construction lines, soft paper shadow falling down and to the right
- **Acción:** al crecer, el punto se dibuja como una espiral de líneas de construcción, dos brazos y eje punteado (f660–f672); queda 6 f; Tin lo señala (f666–f676); giro máximo 1° por fotograma para que no parpadee. Frase de actuación: Tin points at one dot while it grows into a spiral of fine lines
- **Audio:** `punto_pasos` un tic cada 18 f (−38) y `galaxia_florece` en la pausa de 8 f tras «Galaxies.» (f668–f680, −30 como máximo)
- **Texto en pantalla:** subtítulo de la línea 10
- **Referencia:** A18: lo que parecía una salpicadura es una galaxia entera, sin decir cuánto cabe

### Toma 21 — Todos los puntos son galaxias (K724)

- **Duración:** 1,53 s (46 f, f690–f735)
- **Personajes:** @tan, @tin, @duda
- **Método:** edición
- **Escenario:** collage
- **Encuadre:** alejamiento que continúa el último fotograma de la toma 20 y termina en medio-general; los puntos y el polvo de grafito son espirales
- **Cámara:** alejamiento ×0,5 en f690–f730, entrada suave y sin tirón al final. Frase de cámara: slow pull-back from a cut-paper spiral to a wide view, many small halftone dots resolve into spirals as the view widens
- **Acción:** las espirales aparecen una cada 2 a 3 f (f690–f730) sin numerarse; **K = f724**: Tan patea al rival por la espalda (`patadaPorDetras`) y lo deja junto a la línea (≈ 1,1 u); Tin fuera del carril; el rival baja a 0,85 en f731–f742. Frase de actuación: Tan kicks the rival from behind toward the line
- **Audio:** `galaxias_aparecen` de −44 a −30 dBFS, sin acentuar; `silbido_corto` en f721 y `golpe_grave` en f723 (−12); 6 f de pausa de música (f717–f725); la línea 10 termina en f714; sin voz de f715 a f739
- **Texto en pantalla:** subtítulo de la línea 10 hasta f714
- **Referencia:** A18: la cantidad se siente sin contarla

### Toma 22 — Tan pregunta hacia fuera

- **Duración:** 1,13 s (34 f, f736–f769)
- **Personajes:** @tan, @duda
- **Método:** edición
- **Escenario:** collage
- **Encuadre:** plano medio frontal de Tan, de perfil hacia la izquierda, mirando hacia fuera de la línea de la esfera; el rival sentado detrás con el rizo vuelto hacia fuera (desde f760)
- **Cámara:** fija. Frase de cámara: static medium shot, cut-paper collage, a small cut-out figure with a big round head in profile looks outward past a thin curved ink line toward blank pale paper, soft paper shadow falling down and to the right
- **Acción:** Tan pregunta con la cabeza ladeada y la mano abierta, mirando hacia fuera y no a la cámara; la pregunta es la que abre el final y apenas sube. Frase de actuación: Tan looks out past the circle and asks with an open palm; the rival sits with its curl turned to the blank paper
- **Audio:** Tan: «And past what we can see?» (f740–f781). El bordón baja de −32 a −40; no entran más parciales
- **Texto en pantalla:** subtítulo desde f740: «¿Y más allá de lo que vemos?»
- **Referencia:** F8: la pregunta queda abierta, sin teoría

### Toma 23 — Final abierto: alejamiento y salida (K790)

- **Duración:** 3,33 s (100 f, f770–f869)
- **Personajes:** @tin, @tan, @duda
- **Método:** edición
- **Escenario:** collage, con papel_sin_dibujar alrededor de la esfera
- **Encuadre:** alejamiento lento (plano de asombro, revelado): la esfera se hace un dibujo pequeño sobre una hoja sin dibujar; Tin y Tan al frente; la casilla «?» queda por debajo de la esfera, bajo la franja
- **Cámara:** alejamiento uniforme de 1,0 a 0,70 sobre el suelo (pivote en y ≈ 1650), ≈ 9 % del ancho por segundo de media: **versión segura, por validar por el director creativo con el supervisor (11.f)**. Frase de cámara: very slow pull-back, a thin curved ink line around a cut-out graph-paper sheet shrinks into a small drawing and the blank pale paper around it stays empty
- **Acción:** silencio de voz y de música de f782 a f799. **K = f790**: Tin toma el compás y lo pasa por el rival (`barridoDeCompas`, un roce: tres gotas, el rival se inclina y no se borra); Tin parpadea (f791–f796). Tin dice «Nobody knows how big the rest is.» (f800–f861). La cifra vuelve, quieta, sobre la esfera (f800–f869). **Salida del rival (f806–f819), como dice su ficha: camina hasta la línea y la cruza con el cuerpo entero (f806–f812, rizo y huecos visibles); ya sobre el papel sin dibujar se borra empezando por la cabeza (f813–f819) y lo último de su trazo sale como humo de contorno hacia el papel sin dibujar.** En el punto exacto donde cruzó queda un asterisco y entra la tercera marca en la pestaña (f820–f823); del asterisco sale una cota abierta, una línea hacia fuera que termina en el signo «?», sin punta de flecha (f826; casilla en f832; quieta f831–f869). Tin le lanza el lápiz en arco a la mano de Tan, ya en pose de firma (f856–f866), mientras el compás se deshace en gotas. Frase de actuación: Tin lifts the compass and brushes the rival's side with its leg; the rival leans, three drops fly, and it stands unharmed while Tin blinks. Tin speaks calmly; the rival stands, walks to the line and crosses it, then its body is erased from the head down and the last of its ink leaves as thin smoke toward the blank paper. Tan and Tin stand still and look at the asterisk; Tin tosses the pencil in a small arc into Tan's raised hand as his compass breaks into drops
- **Audio:** `compas_barrido` blando en f789 (−18, sin golpe) como único sonido del silencio; `humo_sale` f813–f819 (−34, pegado al borrado; el caminar f806–f812 solo suena con sus pasos, solo grave; sale si cae sobre una palabra de «Nobody knows»); `asterisco_tic` dos tics en f820 (−40, si cabe entre palabras); `trazo_de_tinta` suave en f826 (−36); `gotas` f860–f866 (−40); la quinta sola, ≥ 20 dB bajo la voz, se apaga en f862–f875
- **Texto en pantalla:** subtítulo «Nadie sabe de qué tamaño es el resto.» (f800–f861); la cifra «≈ 93 billion light-years» con su apoyo (f800–f869); «?» en la casilla abierta (desde f826); asterisco en la pestaña y en la línea
- **Referencia:** P-009: el rival sale (el desenlace no es borrarlo ni vencerlo); marca final: un asterisco, porque el tamaño total no se sabe

### Toma 24 — Cierre de firma «sin retorno»

- **Duración:** 1,00 s (30 f, f870–f899)
- **Personajes:** @tan, @tin
- **Método:** edición
- **Escenario:** collage
- **Encuadre:** encuadre final de la toma 23, fijo, sin corte visible; Tan en pose de firma (`saluda`, 95° y 108°, cabeza a 25°) con el lápiz; Tin sin lápiz; el texto de portada en su sitio (x 360–960, y 400–700) sobre un rótulo oscuro `#0B0F1F` con borde de tijera («Big?» en cian y el resto en `#F3E9D2`); el asterisco y la cota abierta siguen
- **Cámara:** fija (escala final 0,70). Frase de cámara: static locked-off shot, same framing as the end of the previous shot, a small pencil with a thin ink edge spins out of the frame to the right
- **Acción:** anticipación f873–f878, impulso hasta f882 y suelta en f882 (c −18); el lápiz vuela 17 f, con escala de 1,0 a ≈ 3,4 y giro de 330°, y sale por el borde derecho por encima de la cabeza de Tin con despeje de 50 px o más; de f895 a f899 Tan y Tin miran hacia donde se fue. **Sin bucle: f0 no es el paso siguiente del vuelo** (decisión del dueño, 2026-12-05). Frase de actuación: Tan swings her arm back and snaps it forward, releasing the pencil
- **Audio:** `firma_chasquido` y `firma_whoosh_ida` en f882; el whoosh cae a silencio en f891 (9 f de silencio al final); la quinta ya se apagó; el aire del lado B baja a cero. La voz terminó en f861
- **Texto en pantalla:** portada «How Big?» y «Facts, Checked» entra en f870 (c −30) y se queda; sin subtítulo
- **Referencia:** firma del canal, variante «sin retorno» (`FIRMA_LAPIZ_BUMERAN.md`, 4.2)

## 7. Audio

- **Voz (por generar; una sola generación por voz, sin segundos intentos):** Tan con Zelda (`b7aaea29-0c88-5925-90c0-8f66754cda53`) y Tin con Kevin (`f1373f24-3b96-433f-9a68-e595810ef608`), Higgsfield `seed_audio`, ajustes por defecto; cada línea en su propio párrafo, con las palabras y la puntuación de la tabla; se cortan por las pausas; después `atempo=1.10` (voz siempre al 110 %), −14 LUFS por personaje y armado con los fotogramas de la sección 6. **La voz es la misma en los dos lados: sin reverberación, sin filtro y sin cambio de tono al cruzar.** **Estimación de sonido: ≈ 2,6 a 2,8 créditos (Tin ≈ 1,7 a 1,8 y Tan ≈ 0,9 a 1,0); no es una cotización y no está aprobada.** La cotiza producción y se espera el sí del dueño con el número a la vista. Se compara cada línea con el guion con `revisar_voz.py` y la oye una persona.
- **Música:** ninguna descargada ni generada: **bordón en quinta por código** (`bordon_musica`: La 1 y Mi 2, de 55 y 82,4 Hz, sin tercera, timbre mate, respiración de 3 dB cada 240 f; sin melodía, sin percusión y sin pulso). Cerrado en el lado A (filtro a 380 Hz) y abierto en el lado B (filtro a 6 kHz); se llena de armónicos sin acento y termina sin resolver en la quinta sola. Silencio total de f318 a f437 y de f782 a f799. Sin licencia externa: código propio (`licencias.md`). La música la pone el dueño salvo que pida generarla.
- **Efectos:** todos por código con `numpy`, sin créditos; la lista con fotogramas y niveles está en la sección 13.

Guion de voz (inglés, exacto; los fotogramas son el plan con la voz estimada, ≈ 4,4 sílabas por segundo al 110 %):

| Quién | Texto exacto | Fotogramas | Toma |
|---|---|---|---|
| Tan | How big is the universe? | f14–f62 | 1, 2 y 3 |
| Tin | We can only measure the part we can see. | f72–f147 | 4, 5 y 6 |
| Tan | How far can we see? | f156–f190 | 6, 7 y 8 |
| Tin | Only as far as light has reached us. | f198–f259 | 8 a 12 |
| (sin voz) | el cruce y el aterrizaje | f260–f289 | 12 y 13 |
| Tan | Subscribe: facts, checked. | f290–f317 | 14 |
| Tin | Our best estimate: about ninety-three billion light-years. | f322–f417 | 15 y 16 |
| Tan | Did light travel all that way? | f426–f474 | 17 |
| Tin | No. Space stretched while the light was on its way. | f482–f550 | 17 |
| (sin voz) | respiro: cae el paraguas | f556–f599 | 18 |
| Tan | And what's inside? | f604–f631 | 19 |
| Tin | Galaxies. Far more than we used to think. | f646–f714 | 19, 20 y 21 |
| Tan | And past what we can see? | f740–f781 | 22 y 23 |
| (silencio de voz) | 18 f antes del remate | f782–f799 | 23 |
| Tin | Nobody knows how big the rest is. | f800–f861 | 23 |

## 8. Montaje

- **Orden:** Toma 1 → Toma 2 → … → Toma 24. **No hay bucle:** el cierre es «sin retorno» (decisión del dueño, 2026-12-05) y el fotograma 899 no empalma con el 0.
- **Transiciones:** corte directo. **22 cortes visibles** en f30, f46, f70, f100, f120, f166, f186, f204, f216, f240, f258, f276, f290, f316, f358, f426, f556, f600, f650, f690, f736 y f770; la toma 24 continúa el encuadre de la 23 sin corte. Cortes en el movimiento los de las tomas 4, 6, 8, 12, 15, 21 y 23; el resto, secos. **Ningún corte dentro del aro (f264–f275); el cambio de técnica lo hace el aro, no un corte.** El corte de f426 pasa por debajo de la tarjeta de la cifra, que no se mueve. Ningún golpe K cae en el primer fotograma de su plano.
- **Texto en pantalla:** se dibuja en el mismo render (portada, tarjeta de la cifra, cota y subtítulos), nunca dentro del mundo 3D. Un solo dato a la vez; el texto nunca contradice lo que se oye. Sin subtítulo en las dos portadas (f0–f29 y f870–f899) ni en los tramos sin voz de más de 12 f (f260–f289, f556–f599, f715–f739 y f782–f799). En el lado B el panel oscuro queda encendido y vacío en los huecos de 12 f o menos entre líneas (f318–f321 entre las líneas 5 y 6) y se apaga solo en los tramos sin voz de más de 12 f. Detalle en la sección 12.
- **Portada:** el fotograma 0, en 1080x1920 (`miniatura.png`). Texto «How Big?» / «Facts, Checked», a la derecha de la pestaña (x 360–960, y 400–700); el objeto del centro es el telescopio de cartón en su trípode, apuntando al cielo; Tan y Tin de perfil, dentro de la zona útil. No da la respuesta, no lleva la cifra y no usa imágenes de agencias ni de telescopios reales.
- **Formato de salida:** 1080x1920, 30 f/s, H.264, audio AAC a 48 kHz; archivo `06_final/tin_y_tan_short06_v1.mp4`. **Sin pista `.srt`:** los subtítulos en español van quemados en la imagen.

## 9. Presupuesto

| Concepto | Cantidad | Costo |
|---|---|---|
| Segundos generados (tomas × intentos) | 0 s (las 24 tomas son edición; 30 s se resuelven en el motor y en edición) | 0 |
| Keyframes | 0 | 0 |
| Remates en resolución final | 0 | 0 |
| Voz (Kevin para Tin ≈ 1,7 a 1,8 y Zelda para Tan ≈ 0,9 a 1,0; una generación por voz) | 2 generaciones, sin generar | ≈ 2,6 a 2,8 créditos: **estimación de sonido, no cotización**; sin aprobar |
| **Total estimado** | 0 créditos de imagen y de video; la voz, por cotizar y autorizar | ≈ 2,6 a 2,8 créditos |

Lo que reporta `validar_prompt.py` (2026-12-05): elenco @tan, @tin, @duda; 24 tomas, 30 s en pantalla, **0 s generados** (todo es edición), presupuesto de generación de video ~0 s con 1 intento por toma; «Listo para generar», sin errores ni avisos. El validador no ve la voz: por eso el gasto real de este video se declara aquí y en `costos.md` cuando el dueño lo autorice.

## 10. Restricciones críticas

Van al inicio de la especificación de cada plano que se pase al motor, antes de la descripción. Son las que no se negocian.

```text
CRITICAL: no text, captions, subtitles, logos or watermarks unless listed in section 12.
CRITICAL: the character looks identical in every shot (same design, colors, proportions); on side B only the line changes, never the features or the colors.
CRITICAL: hard cuts only, no morphing between shots; the change of technique happens only inside the compass ring of f264 to f275, and the light then settles on a 14-frame ramp from f276 to f289 (never pure white, luminance 0.82 at most).
CRITICAL: every figure, name or claim on screen comes from the project's facts file, with source and date.
CRITICAL: exactly one figure in the whole video, in voice and on screen: «93 billion light-years» (about); no other number, year, count, scale or coordinate, not even in words, and no numbered grid or dimension box except the one with the figure.
CRITICAL: nothing from space agencies or real telescopes on screen: no images, photographs, mission patches, logos or names; the telescope is the cardboard one of the channel.
CRITICAL: the portal is original: no spinning ring of sparks, no green swirl, no orange-rimmed oval, no stone ring with glyphs, no rippling surface, no speed-line tunnel, no black hole, no door or arch of light.
CRITICAL: the figure says estimate: voice «our best estimate», screen «model estimate»; never «exact», never «the size of the universe», never a faster-than-light claim.
CRITICAL: nothing is drawn outside the sphere on side B: no stars, no second sphere, no edge, no fog; blank paper only.
CRITICAL: no firearms or firearm silhouettes, no blood; the rival never gets red on its body, never has teeth, claws or pupils, never dies, and nobody hits it while it is down; the compass never sticks into anyone.
CRITICAL: at most 3 flashes per second; never pure white over the whole frame, the portal and the blank paper included; the crossing sweeps through the ring and never jumps.
```

### Lo que NO debe verse ni oírse

- **Ninguna otra cifra** (ni en pantalla, ni en subtítulos, ni en voz, ni en letras): ni la edad del universo, ni el número de galaxias, ni «ten times», ni años, ni el radio, ni números en la cuadrícula, en las cotas, en el cajetín ni en la pestaña. Solo «ninety-three billion light-years» y su subtítulo «93 mil millones».
- **Ninguna imagen de agencias espaciales ni de telescopios reales:** ni fotografías, ni parches de misión, ni logotipos, ni nombres. Ninguna persona real ni institución nombrada.
- **Ningún portal que recuerde al de obras ajenas:** ni anillo de chispas que gira, ni remolino verde, ni óvalo con borde naranja, ni anillo de piedra con glifos, ni superficie que ondula, ni túnel de rayas, ni agujero negro con disco, ni puerta o arco de luz. El portal es un disco de papel cuadriculado con vuelta de cartón mate (sin brillo), trazado con compás. Su sonido no es el de ninguna obra (sin chispa, sin «bwoop», sin «shimmer», sin «braam», sin coro).
- Sangre y armas de fuego; rojo sobre el rival (lo que salta es tinta); ensañamiento; miedo; nadie golpea al caído; el compás no se clava en nadie.
- **Blanco puro a pantalla completa**, el portal y el papel sin dibujar incluidos; destellos de más de 3 por segundo; temblor de cámara; partículas borrosas en el fuego.
- **Un escalón de luz brusco al cruzar:** el cruce entra por el aro y con la rampa de f276–f289; nada de corte a claro, de blanco puro ni de una vuelta del portal que brille.
- **En el lado B (collage):** hachurado bajo los pies, plano azul, vistas en planta o en perspectiva (los planos 13 a 24 son frontales), sombra que no caiga abajo-derecha, cian suelto sobre el papel (solo va dentro de un rótulo oscuro), lápiz o bufanda sin filete de tinta.
- Cualquier cosa fuera de la esfera en el lado B (estrellas, otra esfera, borde, niebla, cuadrícula, cotas); una teoría («maybe», «some say», «infinite», «multiverse»); una cifra de «tamaño del universo».
- El nombre «la Duda» en voz, texto, título o portada; boca o pupilas en el rival.
- Cian fuera de la cifra y de «Big?»; cian en personajes, rival, portal, cuadrícula, punto de luz, cota abierta, fuego o humo.
- Texto, voz o subtítulo sobre el universo del canal (telescopio, pestaña, torre rota, paraguas, asterisco, marca, salida del rival, portal): no llevan ninguno. Nadie dice «portal», «dimension» ni «other side» y nadie comenta el paraguas.
- Subtítulos de YouTube o pista `.srt`; texto dentro del mundo 3D; un dato que se mueva o cambie mientras se lee.
- Cualquier dato fuera de la sección 12.

## 11. Gancho, ritmo y cierre

- **Regla formal de la pieza:** una pregunta que se mide con un compás: un círculo trazado (el ocular, el portal, la esfera y la curva de la que sale el rival) y una sola casilla de cota que se llena una vez y queda abierta al final.
- **Rejilla de tiempo:** sin pulso musical (el bordón no tiene pulso); intervalos fijos de 1 s (30 f) para el control de ritmo, 30 intervalos que suman los 900 f. Los cortes los fija la acción (pausa, contacto y vuelo, según la dirección) y no caen sobre la rejilla.
- **Gancho (0 a 1 s):** movimiento y contraste — el lápiz ya girando en f0 y atrapado en f10, «How Big?» y «Facts, Checked» sobre una noche azul de tinta con un telescopio de cartón al centro, y la voz de Tan desde f14 con la pregunta tal como se busca; el rival trepa en f30 y en f69 mide vez y media lo que ellos; Tin responde con un límite desde f72 («We can only measure the part we can see.», antes del segundo 5).
- **Empieza en movimiento:** sí: sin intro ni logo; el lápiz gira desde el fotograma 0.
- **Motivo visual que vuelve:** el círculo trazado con compás, con su pivote en cruz (el ocular en f216, el portal en f240, la esfera en f296 y la curva de la que sale el rival en f806), y la cota de casilla (vacía en todas partes, llena una vez en f368, abierta con «?» en f826). Se repiten con las mismas formas y colores.
- **Cierre:** **«sin retorno»** (decisión del dueño, 2026-12-05): el último plano continúa el encuadre del lado B con el texto de portada; Tan lanza el lápiz en f882 y sale del cuadro por la derecha; no hay bucle. Tin sin lápiz. El video termina del otro lado del portal y no vuelve.
- **Llamado a la acción:** uno solo, de Tan: «Subscribe: facts, checked.» (f290–f317, ≈ 0,9 s), tras el cruce y antes de la cifra; sin promesa de tema futuro; no hay otro pedido en la voz ni en pantalla.

Mapa de ritmo (los tiempos al décimo de segundo; cortes por segundo = cortes que empiezan dentro del tramo, divididos por su duración):

| Tramo | Segundos | Pulso o intervalo | Cortes por segundo | Qué pasa (una acción) | Respiro |
|---|---|---|---|---|---|
| Gancho | 0,0–2,3 | 30 f | 0,9 (2 cortes) | Firma, portada, el rival trepa y crece | no |
| Pico 1 | 2,3–6,2 | 30 f | 1,0 (4 cortes) | Tres contactos (f84, f104, f170) y tres piezas rotas; nace el fuego | no |
| Subida | 6,2–8,8 | 30 f | 1,9 (5 cortes) | Carrera, gesto del telescopio, ocular y apertura del portal | no |
| Cruce | 8,8–9,2 | 12 f | 0 (sin cortes) | El aro atraviesa el cuadro; sin voz | no |
| Pico 2 (el mayor) | 9,2–14,2 | 30 f | 0,8 (4 cortes) | Mundo nuevo, pedido, compás, esfera y la cifra quieta | no |
| Pulso medio | 14,2–18,5 | 30 f | 0,2 (1 corte) | El suelo se estira; un contacto (f520) | no |
| Respiro | 18,5–20,0 | 30 f | 0,7 (1 corte) | Plano general fijo: cae el paraguas; sin voz | sí (≈ 1,5 s) |
| Pico 3 | 20,0–24,5 | 30 f | 0,7 (3 cortes) | Estallido de puntos, galaxia, patada; un acercamiento y un alejamiento | no |
| Vértigo | 24,5–29,0 | 30 f | 0,4 (2 cortes) | Alejamiento; silencio de voz de 18 f; roce del compás; sale el rival | sí (≈ 2,3 s al final) |
| Firma | 29,0–30,0 | 30 f | 0 (sin corte) | El lápiz sale del cuadro | no |

Total: 24 planos y 22 cortes visibles en 30 s (rango del canal: 8 a 25). Lo que sale se va antes de que entre lo siguiente. El movimiento se describe como mecánica (qué parte se mueve, con qué curva, en qué orden entra y sale). Tipos de plano: detalle (tomas 9 y 20), subjetivo (toma 10), héroe abierto (toma 16), revelado (tomas 11 y 23), general fijo con zona libre (toma 18). **No más de 3 destellos por segundo.** Una razón nueva para seguir con su fotograma (ningún hueco pasa de ≈ 2,7 s): f0 lápiz, f30 el rival trepa, f84 antena y fuego, f150 carga, f204 telescopio, f216 el círculo, f240 se abre el portal, f270 cruce, f296 el compás, f368 la cifra, f440 el punto de luz, f470 el suelo se estira, f520 cae corto, f566 el objeto cae, f640 estallido, f672 la galaxia, f724 patada, f770 la cámara se aleja, f806 sale el rival, f826 la cota abierta, f882 el lápiz.

### Coreografía de cada golpe (ocho contactos; tiempos medidos del canal)

Anticipación K−13 a K−7 (6 f), pausa quieta K−6 a K−1 (6 f), contacto K con salto de pose, sostén 5 f, recuperación 6 f. El rival nunca alcanza a Tin ni a Tan; tres de los ocho son fallos suyos. En el lado B las claves K caen en fotograma par y cada movimiento se anuncia con una línea de construcción.

| K | Lado | Quién pega · con qué · contra qué | Qué se ve que la voz no dice |
|---|---|---|---|
| f84 | A | Rival · puño · antena (Tin esquiva) | La respuesta que busca no lo alcanza a él; la antena se rompe y nace el fuego |
| f104 | A | Tin y Tan juntos · empujón de manos · rival contra el tanque | El mundo tiene volumen y responde |
| f170 | A | Rival · puño en carga · cornisa (Tan esquiva) | El borde de la azotea cede donde Tan estaba |
| f318 | B | Tin · pata del compás · rival, a ras de suelo | La esfera se dibuja con el mismo gesto que barre: medir y golpear son lo mismo |
| f520 | B | Rival · salto sobre el punto de luz · suelo (cae corto y rompe una línea) | El hueco entre el rival y el punto creció: el suelo se estiró; nada adelanta al punto |
| f640 | B | Tin y Tan juntos · golpe doble por lados opuestos · rival hacia la línea | Lo que salta no es daño: son galaxias |
| f724 | B | Tan · patada por la espalda · rival | La patada lo deja junto a la línea, donde saldrá |
| f790 | B | Tin · pata del compás · rival (un roce: no lo borra) | La pregunta no se vence: el barrido no hace nada |

### Efectos (fuego, humo, impactos, implosión, explosión, daños)

- **Fuego pequeño** (f84–f269): llama plana en dos tonos `#FFE45C` y `#B81414` en el muñón de la antena; única luz cálida; encoge sin apagarse y reaparecer durante el tirón del portal. **Humo** del fuego y de la salida del rival, siempre de contorno. **Choques:** tanque, cornisa, línea de la esfera, línea de la cuadrícula. **Implosión** (f258–f269): fuego, humo y trozos viajan en línea recta hacia el pivote; no tira de Tin ni de Tan. **Explosión** (f640–f646): estallido de 12 a 16 puntos de tinta que se quedan; ningún blanco a pantalla completa.
- **Daños que se quedan (A8):** lado A, antena rota, tanque abollado y cornisa partida hasta f269; lado B, la línea rota de la cuadrícula, los puntos y galaxias, el asterisco y la tercera marca hasta el final. A8 se comprueba en dos fotogramas: f263 (el último del lado A) y f869 (el último del lado B); lo firma el supervisor de continuidad.

### Firma del lápiz bumerán (variante «sin retorno»; no se toca la especificación)

- **Apertura (f0–f29, cámara de portada fija):** en f0 el lápiz está en el aire, entero y nítido, en el pasillo; vuelve en 10 f; Tan lo atrapa en f10 con el brazo de firma (95°, 108°); retroceso de brazo y cuerpo; Tin sin lápiz, con su saltito; la voz de Tan entra en f14. El rival no aparece hasta f30.
- **Cierre (f870–f899, lado B):** el texto de portada entra en f870 (c −30); anticipación f873–f878; impulso hasta f882; **suelta en f882 (c −18)**; vuelo de 17 f con escala de 1,0 a ≈ 3,4 y giro de 330°, por el borde derecho por encima de la cabeza de Tin con despeje de 50 px o más; de f895 a f899 Tan y Tin miran hacia donde se fue; silencio de 9 f al final. La voz terminó en f861 (c −39; el tope es c −17) y nada más se mueve de f870 a f899 salvo la firma. **No hay empalme con f0 ni bucle.**
- **Geometría y despejes:** la apertura se mide con `geometria_firma` sobre el fotograma 0 y el cierre con `comprobar_firma` sobre el vuelo de 4.2 (8 px o más a cualquier cabeza; 30 px o más al texto). El lápiz se dibuja como siempre, con sus sombras. Pendiente de confirmar con el director de animación: que «sin cuadrículas» (§8.2) no aplique al cierre de 4.2; si aplica, la cuadrícula se atenúa a 0,08 o menos en f870–f899.

### Conexiones del universo (hueco H03; solo qué se ve, dónde y cuándo)

Ninguna lleva voz, subtítulo ni texto. Las coordenadas las fija fotografía y son el objetivo: se miden en el render. Eventos activos: 44 f (≈ 1,5 s; tope 1,5 s y 45 f); tres pasivos al abrir (el tope); ninguna toca la franja de subtítulos, el pasillo de la firma ni sale de la zona útil.

| Qué se ve | Cuándo | Dónde (px) | Activo |
|---|---|---|---|
| El lápiz se atrapa y se lanza (la firma) | f0–f10 y f870–f899 | Pasillo de la firma | No |
| P-006: telescopio de cartón en su trípode, al centro | Quieto desde f0 | y 744–1075; a 30 px o más del texto | No |
| P-004: pestaña con dos marcas | Quieta desde f0 | x 80–330, y 400–640 | No |
| P-007: `torre_de_pc_rota` | Quieta desde f0 | x 800–960, y 1340–1440 | No |
| P-005: el rival entra trepando por el borde izquierdo | f30–f45 | Cornisa izquierda | No cuenta (sustituye a la entrada de siempre) |
| Siembra: `antena_rota` | Se rompe en f84 y queda hasta f269 | x 780–930, y 1250–1350 | No |
| **P-006, pago activo:** Tin enfoca el telescopio y se abre el portal | Gesto f204–f215 | Telescopio, centro | **Sí: 12 f** (cae en los segundos 5 a 10) |
| **P-008, siembra:** cae un paraguas; Tan lo mira | Rasgadura f566–f568, caída f570–f579, rebote f580–f583, mirada f580–f585 (≈ 19,0 s) | Rasgadura x ≥ 830, y 400–520 | **Sí: 14 f** |
| **P-009, siembra:** el rival sale (se borra desde la cabeza y su trazo sale como humo) | f806–f819 | Línea de la esfera, hacia el papel sin dibujar | **Sí: 14 f** |
| Marca final: un asterisco donde cruzó la línea | f820–f823 | Línea de la esfera, costado izquierdo, y ≈ 1230 | **Sí: 4 f** (los mismos que la fila siguiente) |
| P-004, siembra: tercera marca de la pestaña, un asterisco | f820–f823 | Cajetín del lado B, x 80–330, y 400–640 | (mismos 4 f) |
| Expediente: Tin sin lápiz en los planos de firma; el rizo del rival sin punto | Siempre | — | No |

Suma de eventos activos: 44 f. Control «se entiende solo»: quitando todo lo de esta tabla no se pierde ni una frase ni un dato. **La marca es un asterisco porque el tamaño total no se sabe.** Si producción ve exceso, el paraguas pasa a estar quieto desde el aterrizaje y la suma baja a 30 f. El objeto que cae queda a 153 f de la cifra dicha (se vuelve a medir con la voz real).

## 12. Texto en pantalla y sistema de diseño

> **Lado B en collage** (fotografía, 2026-12-05; valores y contrastes en 3.3, 3.3b y 3b de la dirección). Reserva: plano azul.

- **Tipografías:** Inter Display Medium con dígitos abiertos (`ss01`), licencia SIL Open Font License 1.1, la del canal. Texto de portada con mayúscula inicial en cada palabra; apoyo de la cifra en minúsculas; subtítulos con mayúscula inicial de oración y signos de apertura; **salvo los nombres propios, que llevan mayúscula** (en este video no hay ninguno en pantalla).
- **Paleta:** lado A: azul noche `#141B33` (fondo), apoyos `#27304F` (suelo), `#3A4570`, `#1C2444`, `#5A6690`, sombra y panel de subtítulos y de la cifra `#0B0F1F`, y papel `#F3E9D2` (línea, texto, marcas). Lado B (collage): papel `#F3E9D2` de fondo y tinta `#141B33` (los dos neutros del lado A con los papeles cambiados), rótulo oscuro `#0B0F1F`, casilla `#FDFBF4`, cuadrícula `#9E9B96` / `#CBC4B5`, trama `#5A6690`, cartón `#9A6A45`, borde de tijera `#FDFBF4` y tono de tránsito `#9A9792` (f252–f289). **Acento único: cian `#4FE3FF`, solo en la cifra «≈ 93 billion light-years» y en la palabra «Big?» de la portada, siempre dentro de un rótulo oscuro `#0B0F1F`.** Colores de personaje (no son acento): Tin `#E07A2E` con gorra `#7A4B2A`; Tan `#2F7F7A` con bufanda `#E8B33B`; rival `#FF2BD6` (lado B: `#FF2BD6` con contorno de tinta de 4 px; reserva `#C4147F` por solicitud de cambio).
- **Referencias de movimiento:** `01_referencia/` está vacía; las referencias de forma son la hoja v2 del rival, `canales/nostalgia-tin-y-tan/DESIGN.md`, la paleta B y la prueba de hoja en collage (sin aprobar).
- **Prohibido:**
  1. Mayúsculas centradas sobre degradado, y tarjetas con degradado.
  2. Animaciones lineales de posición o escala en lo vivo (solo muelle o ease-out; lineal solo en lo mecánico).
  3. Temblor de cámara, zoom de edición y partículas borrosas en el fuego.
  4. El acento cian en personajes, rival, portal, cuadrícula, punto de luz, cota abierta, fuego, humo o subtítulos.
  5. Texto sobre un personaje o sobre un contacto; una cifra que se mueva con la cámara o cambie mientras se lee; la cifra junto a un golpe.
  6. Tres capas de texto a la vez (cifra, subtítulo y portada nunca coinciden).
  7. Rótulos, carteles o numeración dentro del mundo 3D; números en las cotas, en la cuadrícula o en el cajetín.
  8. Una segunda cifra, aunque sea decorativa; una cota abierta resaltada como dato (va en línea neutra).
  9. Un portal con brillo, giro o ondulación; una cuadrícula que se desplaza rápido o que parpadea (líneas de 2 px o más, paso de 24 px o más en pantalla).
- **Márgenes seguros y escenario:** todo texto dentro del útil x 60–960 (y de 380 a 1440 para el contenido; los pies pueden bajar a y ≈ 1650); la franja y 885–1105 queda para el subtítulo; despeje de 30 px; el contenido ocupa ≈ 40 a 47 % del cuadro en el héroe abierto.
- **Texto exacto:** todo texto en pantalla es el de las dos tablas de abajo, letra por letra.
- **No afirmar:** ninguna cifra salvo «93 billion light-years» (estimación del modelo estándar, no medida directa); ni que sea el tamaño del universo; ni que algo viaje más rápido que la luz; ni una cantidad de galaxias; ni que el universo sea finito o infinito o tenga borde o centro; ninguna edad; ningún nombre de persona, agencia o telescopio.
- **Subtítulos:** español quemado, una frase corta cada vez (no de 1 a 3 palabras), panel opaco `#0B0F1F` al 100 % en la franja y 885–1105, sin palabra resaltada, texto `#F3E9D2` (15,8:1 sobre el panel); en el lado B el panel queda encendido y vacío en los huecos de 12 f o menos entre líneas (f318–f321 entre las líneas 5 y 6) para que no parpadee sobre el papel claro; ninguno en las dos portadas ni en los tramos sin voz de más de 12 f. No se sube pista `.srt`.
- **Rótulos del lado B (collage):** la cifra, su apoyo y el texto de portada final (f870–f899) van sobre un rótulo oscuro `#0B0F1F` recortado, con borde de tijera y sombra de recorte; en la portada final, x 360–960 e y 400–700, con «Big?» en cian y el resto en `#F3E9D2` (15,8:1). La «?» va en tinta sobre su casilla `#FDFBF4` (16,4:1). El cian sobre el papel daría 1,27:1: nunca va suelto.

| Texto | Entra (s) | Sale (s) | Posición (% del cuadro) | Tamaño (% del alto) |
|---|---|---|---|---|
| How Big? / Facts, Checked (portada; cian solo en «Big?») | 0,00 | 0,97 | x 33–89, y 21–36 | ≈ 4,2 (≈ 80 px a dos renglones) |
| ≈ 93 billion light-years (la cifra, sobre su casilla `#0B0F1F`, cian) | 12,27 | 15,10 | x 33–89, y 23–44 | ≈ 6,3 (≈ 120 px) |
| observable universe · model estimate (apoyo, dos renglones, papel pleno) | 12,27 | 15,10 | dentro de la tarjeta, debajo de la cifra | ≈ 1,8 (≈ 34 px) |
| ≈ 93 billion light-years con su apoyo (la cifra vuelve, quieta, más baja) | 26,67 | 29,00 | x 33–89, y 23–33 | ≈ 4,2 (≈ 80 px) |
| ? (en la casilla de la cota abierta, línea neutra) | 27,53 | 30,00 | casilla de ≈ 145 x 90 px bajo la esfera, a la izquierda del asterisco | ≈ 3,1 (≈ 60 px) |
| How Big? / Facts, Checked (portada de cierre) | 29,00 | 30,00 | x 33–89, y 21–36 | ≈ 4,2 (≈ 80 px) |

Subtítulos en español (franja y 885–1105; las 12 líneas, una por línea de voz):

| Línea | Subtítulo | Entra (s) | Sale (s) |
|---|---|---|---|
| 1 | ¿De qué tamaño es el universo? | 1,00 | 2,07 |
| 2 | Solo podemos medir la parte que alcanzamos a ver. | 2,40 | 4,90 |
| 3 | ¿Hasta dónde alcanzamos a ver? | 5,20 | 6,33 |
| 4 | Solo hasta donde nos ha llegado la luz. | 6,60 | 8,63 |
| 5 | Suscríbete: datos comprobados. | 9,67 | 10,57 |
| 6 | La mejor estimación: unos 93 mil millones de años luz. | 10,73 | 13,90 |
| 7 | ¿La luz recorrió todo eso? | 14,20 | 15,80 |
| 8 | No. El espacio se estiró mientras la luz venía en camino. | 16,07 | 18,33 |
| 9 | ¿Y qué hay dentro? | 20,13 | 21,03 |
| 10 | Galaxias. Muchas más de las que se creía. | 21,53 | 23,80 |
| 11 | ¿Y más allá de lo que vemos? | 24,67 | 26,03 |
| 12 | Nadie sabe de qué tamaño es el resto. | 26,67 | 28,70 |

En un short, todo texto queda dentro de la zona segura de `formatos.md`. Los tiempos son el plan con la voz estimada y se ajustan con la voz real.

### Color con intención

> **Lado B en collage** (fotografía, 2026-12-05; bloque JSON `lado_b` en 3b de la dirección). Reserva: plano azul.

- **Neutros (2):** lado A, azul noche `#141B33` y papel `#F3E9D2`; lado B, los mismos dos con los papeles cambiados: papel `#F3E9D2` de fondo y tinta `#141B33` (Y 0,8198 contra 0,0117; 14,1:1; sin blanco puro). **Acento (1):** cian `#4FE3FF`, solo en la cifra y en «Big?», siempre dentro de un rótulo oscuro `#0B0F1F` (12,4:1; sobre el papel daría 1,27:1).
- **Cómo ayuda al objetivo:** el ojo va primero al cian de «Big?» (curiosidad) y luego a la cifra, la única pieza oscura con acento del plano claro (el pago del video); el cruce se ve como cambio de mundo y es una razón nueva para seguir en el segundo 9, sin ser destello: entra por el aro (barrido, no corte), con un tono de tránsito `#9A9792` y una rampa de 14 f (f276–f289, máximo Y 0,82), una sola transición sin vuelta atrás.
- **Riesgos de lectura (por medir):** deslumbramiento o salida por el escalón de luz (prueba obligatoria en un teléfono real, f264–f292, con el brillo al máximo y al mínimo; `comprobar_destellos` en f236–f295); Tin sobre el papel (2,5:1), Tan (3,9:1), bufanda y lápiz (1,6:1): filete de tinta de 2 px; el rival `#FF2BD6` sobre el papel (2,65:1: contorno de tinta de 4 px; la reserva `#C4147F` da 4,64:1 y entra por solicitud de cambio si la prueba en teléfono lo pide); daltonismo (magenta contra verde azulado, 1,2:1 de luminancia: separan borde, contorno y forma); «papel sin dibujar» leído como espacio. Calculado a mano con la fórmula WCAG; el supervisor lo repite con `revisar_color.py`.

## 13. Sonido

Nadie del equipo ha oído estos sonidos (son sintéticos, por código): los valida un oído humano antes de la prueba. Voz a −14 LUFS; **ningún efecto tapa una palabra ni la cifra** (11.d): con voz encima, pico de −24 dBFS o menos, sin transitorio de 300 Hz a 4 kHz, ataque de 6 ms o más y cola cortada antes de K+2; bajo una palabra clave («measure», «No», «stretched», «Galaxies», «Nobody knows») de −34 dBFS o menos; sobre la cifra, nada. Se cuida el límite de la voz, nunca se sube ni se regenera. Los sonidos se pegan a los K de animación.

| Golpe o efecto | Segundo | A qué corte va atado | Origen y licencia |
|---|---|---|---|
| Firma: regreso del lápiz y atrapada | 0,00–0,33 (f0–f10) | Toma 1 | Los de la firma, código propio |
| `trepa_borde`: agarres de cartón en f31, f33 y f40 (−26, solo grave) | 1,03–1,33 | Toma 2 | Nuevo, código propio |
| `viento_noche` (−46) y bordón cerrado de música (≈ −32 LUFS) | desde 1,00 (f30) hasta 8,97 (f269) | Tomas 2 a 12 | Nuevo, código propio |
| `silbido_corto` y `antena_rompe` solo grave (−32 y −26) | 2,70–2,77 (f81–f83) | Toma 4: K84 | Catálogo y nuevo, código propio |
| `fuego_enciende` (−32) y `fuego_crepita` (−44) | 2,87 (f86) y desde 3,00 (f90) | Toma 4 en adelante | Catálogo y short 5, código propio |
| `choque_madera_bajo` y cuerpo del tanque (−34, bajo «measure») | 3,43 (f103) | Toma 5: K104 | Catálogo, código propio |
| `roce_suelo` y `silbido` (−34 y −32) | 3,53–5,17 (f106–f155) | Tomas 5 y 6 | Catálogo, código propio |
| `choque_madera` en banda baja y `cajas_caen` (−26, bajo «can») | 5,63 (f169) | Toma 7: K170 | Catálogo, código propio |
| `roce_suelo`: pasos de la carrera de Tin (−34) | 6,20–6,77 (f186–f203) | Toma 8 | Catálogo, código propio |
| `enfoque_clics` en f208, f210, f212 y f215 (−32) | 6,93–7,17 | Toma 9 | Nuevo, código propio |
| `ocular_aire` (−36), roces de tubo en f224 y f232, roce de la mano en f228 | 7,20–7,97 (f216–f239) | Toma 10 | Nuevo, código propio |
| `portal_inhala`: papel grande que se tensa, solo grave, de −46 a −28 | 8,00–8,63 (f240–f259) | Toma 11 y 12 | Nuevo, código propio |
| `implosion` (−14) y `silbido_caida` (−22) | 8,60–8,97 (f258–f269) | Toma 12 | Catálogo, código propio |
| `portal_aro`: lápiz que gira cada vez más rápido, de −26 a −14 | 8,67–8,97 (f260–f269) | Toma 12 | Nuevo, código propio |
| **`cruce_hoja` (−10 dBFS)**; el lado A se corta en 2 f | 8,97 (f269) | Toma 12: cruce f270 | Nuevo, código propio |
| Clics de aterrizaje (−20 o menos) | 9,10 y 9,17 (f273 y f275) | Tomas 12 y 13 | Nuevo, código propio |
| Música se abre (de 380 Hz a 6 kHz en 8 f) y entra `aire_seco` (−48) | 9,00–9,27 (f270–f278); `aire_seco` desde 9,07 (f272) | Toma 13 | Nuevo, código propio |
| `trazos_mundo` (−22 a −30) y `compas_traza` (−24 a −40) | 9,20–9,77 (f276–f293) | Tomas 13 y 14 | Nuevo, código propio |
| Pedido de Tan: ningún efecto propio, efectos a −38 o menos, música al mínimo | 9,67–10,57 (f290–f317) | Toma 14 | Nuevo, código propio |
| `compas_gira` (−38 hasta f317, −34 de f322 a f336) | 9,87–11,20 (f296–f336) | Tomas 14 y 15 | Nuevo, código propio |
| `compas_barrido`: pico en f319 a −26, cola cortada en f321 | 10,63–10,70 | Toma 15: K318 | Nuevo, código propio |
| **Silencio total de efectos, camas y música; solo la voz** | 11,23–14,57 (f337–f437) | Tomas 15 a 17 | — |
| `aire_seco` y música vuelven en fundido de 8 a 12 f | 14,60 (f438) | Toma 17 | Nuevo, código propio |
| `punto_pasos`: un tic cada 10 f, sin acelerar (−36) | 14,67–18,00 (f440–f540) | Toma 17 | Nuevo, código propio |
| `suelo_estira`: grave descendente (−34; −40 bajo «stretched»; −26 en f541–f555) | 15,67–18,00 (f470–f540) | Toma 17 | Nuevo, código propio |
| `linea_rota` (−26; −34 si cae bajo «stretched») | 17,30 (f519) | Toma 17: K520 | Nuevo, código propio |
| `papel_rasga`, `caida_objeto` del paraguas, golpe hueco de madera y rebote | 18,87–19,43 (f566–f583) | Toma 18 | Short 5 y nuevo, código propio |
| `golpe` grave con `linea_esfera` (−12) y `tinta_salpica` (−16 a −30) | 21,30 (f639) y 21,33–21,53 | Toma 19: K640 | Catálogo y nuevo, código propio |
| `galaxia_florece` (−30, en la pausa de 8 f tras «Galaxies.») | 22,27–22,67 (f668–f680) | Toma 20 | Nuevo, código propio |
| `galaxias_aparecen`: de −44 a −30, sin contarse | 23,00–24,33 (f690–f730) | Toma 21 | Nuevo, código propio |
| `silbido_corto` y `golpe_grave` (−12); pausa de música f717–f725 | 23,70 (f711 a f723: silbido en f721, golpe en f723) | Toma 21: K724 | Catálogo, código propio |
| `aire_seco` baja de −48 a −60 mientras la cámara se aleja | 25,67–26,63 (f770–f799) | Toma 23 | Nuevo, código propio |
| Silencio de música y de voz; **único sonido: `compas_barrido` blando (−18)** | 26,07–26,63 (f782–f799); barrido 26,30 (f789) | Toma 23: K790 | Nuevo, código propio |
| `humo_sale` (−34, solo grave; sale si tapa «Nobody knows»); asterisco: dos `asterisco_tic` (−40, si caben) | 27,10–27,30 (f813–f819) y 27,33 (f820) | Toma 23 | Nuevo y catálogo, código propio |
| `trazo_de_tinta` suave de la cota abierta (−36); `gotas` del compás (−40) | 27,53 (f826) y 28,67–28,87 (f860–f866) | Toma 23 | Catálogo, código propio |
| La quinta sola se apaga; el aire del lado B baja a cero | 28,73–29,17 (f862–f875) | Toma 23 | Nuevo, código propio |
| Firma de cierre: `firma_chasquido` y `firma_whoosh_ida`; silencio desde f891 | 29,40 (f882); silencio 29,70–30,00 | Toma 24 | Los de la firma, código propio |

- **Música:** `bordon_musica` por código (sección 7), sin licencia externa; no se genera nada con créditos.
- **Voz:** sí (una generación por personaje; sin el sí del dueño no se genera). Nadie del equipo ha oído nada: la lista de escucha humana está en 5.10 de la dirección.

## 14. Motor y revisión

- **Cómo se hace:** gráficos por código (fotograma a fotograma) con el motor de acción: `node render.js` sobre un guion propio de este video, la paleta `b_noche_de_tinta` con la variante `plano_collage` (papel `#F3E9D2`, tinta `#141B33`), los entornos `azotea_de_carton` y `collage` (por construir), las cabezas oficiales de `exportar_sprites.py`, el 2D de `codigo/componer.py` (cifra, cotas, asterisco, líneas de construcción) y los sonidos por código con mezcla en `postpro.py mezclar`. La tabla única de piezas por construir está en la sección 7 de la dirección. **El lado B espera las hojas aprobadas de collage.**
- **Punto de control:** antes de renderizar se presenta la lista de tomas sobre los 900 fotogramas y se espera el visto bueno; **la voz no se genera sin el sí del dueño con el número a la vista.** Con la voz real se recalcula toda la tabla de fotogramas sin mover el orden de los tramos, las distancias de 9.3 ni los fotogramas relativos de cada golpe.
- **Revisión:** `herramientas/revisar_fotogramas.py` sobre el render y su resultado en `07_revision/`. En piezas por código: prueba corta de 2 s del tramo 4 («a dos» contra «a unos»), hoja de contacto a 2 por segundo, todos los fotogramas del cruce y la rampa (f236–f295) y comprobación de medidas (zona segura, franja de subtítulos libre de caras, coordenadas de 3.0, pies a y ≈ 1650, ninguna cabeza del rival sobre una cara). Obligatorias: la prueba en un teléfono real de f264–f292 (cruce y rampa; brillo al máximo y al mínimo); `comprobar_destellos` sin avisos en f236–f295 y f640–f646; `revisar_color.py` en un fotograma de cada lado, en f270 y en f289; `comprobar_firma`; `control_encuadre.py` (E4 y E5 limpios en f236–f289); A8 en f263 y f869; A15 en cada fotograma.
- **Qué se marca:** imagen congelada, fotograma vacío, texto cortado o tapado, texto que sigue sobre el plano siguiente, elemento fuera de cuadro, tirones, demasiado tiempo sin cambio, cualquier otra cifra, cualquier imagen de agencias o de telescopios reales, un portal que recuerde a otro, algo dibujado fuera de la esfera, rojo sobre el rival, el rival que dé miedo o muera, un golpe sin su pausa de 6 f, un contacto de más de 2 f, un daño que no se quede, un efecto sobre una palabra o sobre la cifra, la cifra junto a un golpe o a un corte de la capa.
- **Vueltas:** las correcciones por código son gratis (salvo servicios de pago, que van a `costos.md`); **las de generador no se repiten sin autorización del dueño** (`generacion.md`): aquí solo hay generador en la voz, una generación por voz y sin segundos intentos.

**Pedidos vigentes del dueño (`PARAMETROS.md`, secciones 2, 7 y 8), uno por uno.** «Plan» quiere decir que el prompt lo pide y se mide en el render; ninguno está comprobado todavía.

| Pedido | Dónde está en este prompt | Estado |
|---|---|---|
| A1 pelea con los tiempos medidos | Coreografía de cada golpe (sección 11) y tomas 4, 5, 7, 15, 17, 19, 21, 23 | Plan |
| A2 aceleración y desaceleración | Anticipación lenta, pausa de 6 f y contacto en 1 f; empuje y alejamiento con entrada y salida suaves; carrera con arranque y frenada. Sin cámara lenta de edición (movería la voz) | Plan |
| A3 mundo con profundidad e interacción | Escenarios (5); el rival rompe la antena, el tanque y la cornisa; vistas con profundidad en la esfera | Plan |
| A4 fuego y humo | Tomas 4 a 12 (fuego y humo del lado A) y toma 23 (humo de la salida) | Plan |
| A5 choques | Tomas 4, 5, 7, 15, 17 y 19 | Plan |
| A6 explosión e implosión | Implosión del portal (toma 12) y estallido de puntos de tinta (toma 19), con tope de destellos | Plan |
| A7 sonidos de golpes | Sección 13: cada golpe pegado al K de animación, en K−1 | Plan; nadie los ha oído |
| A8 daños que se quedan | Escenarios (5); se comprueba en f263 y f869 | Plan |
| A9 rival con cuerpo | Hoja v2 de `@duda`, fucsia neón en la hoja Noche | Plan; hoja en collage sin aprobar |
| A10 paleta por tema | Paleta B (noche de tinta, espacio) con la variante `collage`; segunda vez seguida con esa hoja (el tope es tres) | Plan; confirmada por fotografía |
| A11 entorno por tema y catálogo al día | `azotea_de_carton` y `collage`; cada pieza nueva entra al catálogo | Por construir; producción anota el catálogo |
| A12 armas dibujadas con tinta, sin armas de fuego ni sangre | El compás de tinta (herramienta de medir; la punta no se clava en nadie) | Plan |
| A13 universo conectado | Conexiones del universo (sección 11): P-004 a P-009, 44 f activos | Plan |
| A14 escala: el Short es una página | Vertical 9:16; el rival trepa por el borde de la página y sale hacia el papel sin dibujar | Plan |
| **A15 una sola cifra** | **«93 billion light-years»** en la voz (línea 6), en la tarjeta (f368–f452 y f800–f869) y en el subtítulo de la línea 6; ninguna otra (sección 10 y comprobación abajo) | Plan; comprobado a mano |
| **A16 forma de documental abierto** | Se dice lo que se sabe, se muestra cómo y se termina en «Nobody knows» con la pregunta dibujada; el short 4 fue definición por capas y el 5, línea de tiempo | Plan |
| **A17 cambio de técnica con portal** | Cartón armado a collage; portal de diseño propio (tomas 11 y 12); cruce por el aro en f264–f275 y rampa de luz f276–f289, fotograma del cruce f270 | Plan; `comprobar_destellos` sin avisos pendiente |
| **A18 una idea visual por tramo** | Pregunta con cuerpo (rival que trepa); límite de la mirada (ocular); cifra como diámetro con ellos al centro; suelo que se estira; puntos que son galaxias; papel sin dibujar. Cada una en la columna «Qué se ve» de 9.3 y de 2.3 de la dirección | Plan |
| Firma del lápiz bumerán, «sin retorno» | Tomas 1 y 24; sección 11 | Plan; decisión del dueño, 2026-12-05 |
| Subtítulos en español dentro del video, sin pista `.srt` | Secciones 7, 8 y 12 | Plan |
| Portada que nombra al sujeto | Sección 8 y toma 1 | Plan |
| Cada dato con fuente y fecha | `comercial/2026-11-27_hechos_short6_how_big_is_the_universe.md`; fuentes en la descripción | Plan |

**Comprobación de A15 a mano (2026-12-05).** Recorridas las 12 líneas de voz, los textos en pantalla y los 12 subtítulos: la única
cifra es «ninety-three billion» (voz, línea 6), «93 billion light-years» (tarjeta, dos veces) y «93 mil millones» (subtítulo 6). Ninguna
otra cifra ni palabra de cantidad en voz, pantalla o subtítulos; el signo «≈» no es cifra. Las cotas, la cuadrícula y el cajetín no
llevan número; la casilla de la cota abierta lleva «?». **Repetida a mano el 2026-12-05 tras los cambios del collage** (valores de color, portal, rampa de luz, rótulos oscuros y subtítulos con panel encendido): los textos en pantalla y los 12 subtítulos no cambiaron y la única cifra sigue siendo los 93 mil millones de años luz (voz «ninety-three billion», tarjeta «≈ 93 billion light-years» dos veces y subtítulo «93 mil millones»); los hex, los píxeles y los fotogramas de las especificaciones no son texto del video.

**A15, repetida a mano otra vez (2026-12-05, cierre de decisiones):** recorridas voz, pantalla y subtítulos tras fijar el color y la salida del rival; las 14 apariciones de cantidad que quedan en el prompt son la misma cifra única (93 mil millones de años luz). No se tocó ninguna frase de voz ni ningún hecho.

**Pendientes de otros (no los resuelve este prompt):** prueba de collage en el motor de acción (producción) y revisión de color y de fotografía de las hojas de prueba (bloquea el lado B); validación del alejamiento 1,0 a 0,70 (director creativo con el supervisor); prueba en teléfono de f264–f292; planos 13 a 24 frontales (riesgo abierto, decide producción); `lapiz_bumeran(variante="sin_retorno")` por programar; piezas del short 5 (telescopio, `torre_de_pc_rota`, pestaña, caída de objeto); cotización y sí de la voz; fecha y hora de publicación; escucha humana de los sonidos; filtro F8 y F9 de comercial sobre el guion final.
