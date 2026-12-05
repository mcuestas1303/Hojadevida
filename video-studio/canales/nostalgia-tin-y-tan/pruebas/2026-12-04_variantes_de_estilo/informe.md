# Tin y Tan redibujados en otros estilos (2026-12-04 y 2026-12-05)

- **Pidió:** el dueño. Solicitud: `video-studio/cambios/2026-12-04_tin_y_tan_en_otros_estilos.md`.
- **Decisión del dueño (2026-12-05), textual:** «el único que no me gusta es el de plastilina; los demás me gustan».
  Plastilina se retiró. Los otros cinco tienen ya su hoja completa.
- **Estado:** hojas completas presentadas, a la espera del sí del dueño. El diseño oficial sigue siendo
  `herramientas/palitos.py` 1.4; nada de esto entró a `personajes/*/referencias/`.
- **Costo:** 0 créditos. Se rehace con
  `python video-studio/herramientas/palitos_variantes.py <carpeta> [papel collage neon bloque isometrico]`.
- **Diferencia con** `../2026-12-04_hojas_en_otros_estilos/`: allá era el mismo dibujo con otra luz; aquí cambia el dibujo.

## Lo que se mantiene en los cinco

Tan: cabeza verde azulado, rodete, bufanda mostaza con punta que cuelga, pestañas y cejas.
Tin: cabeza naranja, gorra marrón con visera y botón, lentes redondos y lápiz amarillo.

## Los estilos

| Estilo | Qué cambia | De dónde sale |
|---|---|---|
| Papel recortado | Recortes de cartulina sin línea, por capas, cada una con su sombra. Cuerpo ancho y corto | «Paper cutout» de happygen607 `DgLkBjIMsEp` y kevin.rf99 |
| Collage | Recortes con borde blanco de tijera y trama de puntos; cabeza muy grande, cuerpo fino y gris | Collage tipo «Vox» de mr.pynk `Df9uo26uQqj` |
| Neón | Solo el tubo encendido, sin relleno; figura alta y muy delgada | Luz 20 (neón) de ninodirector `DgDaJPvRdzc` |
| Caricatura de bloque | Cabeza y cuerpo en una sola pieza cuadrada, patas cortas, contorno grueso | «Cartoon Explainer» de happygen607 |
| Isométrico | Armados con cajas vistas desde arriba, tres tonos por cara, sin línea | «Isometric» de happygen607 |

## Los archivos (por cada estilo)

| Archivo | Qué trae |
|---|---|
| `variante_<estilo>.png` | Los dos juntos, cada uno con su gesto |
| `hoja_<estilo>_tan.png` | Tan: frente, perfil, espalda, pregunta, asombro; cabezas feliz, curiosidad, sorpresa y duda; lanza el lápiz bumerán |
| `hoja_<estilo>_tin.png` | Tin: frente, perfil, espalda, explica, asombro; las mismas cuatro cabezas; sin lápiz, mirando el vuelo |
| `hoja_<estilo>_<tan o tin>_poses.png` | Saluda, señala, piensa, encoge, celebra y camina (las que faltaban de `palitos.py`) |
| `hoja_<estilo>_duda.png` | El rival: frente, perfil, espalda, guardia, golpe, patada, recibe, caído, crecida y borrándose |
| `hoja_<estilo>_<tan o tin>_accion.png` | Solo papel, collage y neón: camina, corre, salta, aterriza, empuja, golpea con herramienta larga, patada, señala, mira hacia arriba y (Tan) el lanzamiento «sin retorno» |

La firma sigue la especificación del canal (`FIRMA_LAPIZ_BUMERAN.md`): lanza Tan y Tin va sin lápiz.

## Segunda tanda (2026-12-05)

- **El dueño dijo «Sí, complétalos»** a completar poses y rival en los cinco estilos.
- **El Generador pidió para el short 6** (collage al otro lado del portal, decisión del dueño: «Cambia a collage»): la
  hoja del rival en collage y las poses de acción de Tin y de Tan. Hechas; valen también para papel y neón.

## Tercera tanda: collage con los valores del lado B del short 6 (2026-12-05)

- **Pidió:** el director de fotografía, por el Generador (`proyectos/2026-12-04_tin_y_tan_how_big_is_the_universe/02_prompt/direccion.md`,
  sección 3b, C.8).
- **Archivo:** `hoja_collage_lado_b.png`. Papel `#F3E9D2`, tinta `#141B33`, borde de tijera `#FDFBF4`.
- **Tin y Tan:** sus colores de siempre; la bufanda y el lápiz llevan filete de tinta de 2 px.
- **El rival, dos opciones para que el dueño elija viéndolas:** A, el fucsia de siempre `#FF2BD6` con contorno de tinta de
  4 px (2,65:1 sobre el papel; no necesita aprobación); B, magenta profundo `#C4147F` con contorno de 3 px (4,64:1;
  propuesta de fotografía). **Se queda la A** (dueño: «Prefiero fucsia, pero basado en estadísticas o psicología»; medición del Generador en `proyectos/2026-12-04_tin_y_tan_how_big_is_the_universe/02_prompt/evaluacion_rival_lado_b.md` y fundamento en `cambios/2026-12-04_tin_y_tan_en_otros_estilos.md`); la B queda de reserva. Las razones de contraste son las de la dirección; no las medí yo.
- **Límites:** los grosores están medidos en la hoja (celda de 350 px de ancho); en el video dependen del tamaño de la
  figura. El contorno va solo en la silueta exterior (corrección pedida por el Generador tras medir: con contorno en cada hilo el fucsia se apagaba). La trama de puntos oscurece un poco el
  relleno. No pasó por `revisar_color.py`.
- **Se rehace con:** `python video-studio/herramientas/palitos_variantes.py <carpeta> collage --lado_b`.

## Límites

- **Isométrico no tiene perfil:** la vuelta es frente, tres cuartos al otro lado y espalda. Sus caras son las que menos
  se parecen, de los brazos en alto se ve uno solo, y «piensa» y «señala» casi no se distinguen. El rizo del rival se ve poco.
- **Bloque e isométrico no tienen poses de acción** y no caben en el esqueleto de palitos del motor de acción.
- **El rival en bloque** es la madeja con patas, brazos, manos y pies (no tiene torso, como Tin y Tan en ese estilo): es
  una interpretación mía de «manos, pies y cuerpo» y el dueño no la ha visto.
- **El rival en collage** va en tinta `#1E1E1E`; el color sobre papel claro lo está proponiendo fotografía.
- **Las hojas del rival no están a escala:** va al 78 % para caber; en escena mide ≈ 1,25 veces a Tin y Tan.
- **Tin no tiene cejas** (la visera las tapa): sus expresiones cambian poco.
- **Neón:** los colores son luz; se reconocen por el tono, no son los hexadecimales de la paleta.
- **Las poses de acción son poses clave**, no animación; ninguna se ha probado en movimiento.
- No pasaron por el director de fotografía, `revisar_color.py` ni el revisor de atención.
