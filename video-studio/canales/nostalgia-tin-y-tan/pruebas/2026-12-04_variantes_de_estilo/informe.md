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
