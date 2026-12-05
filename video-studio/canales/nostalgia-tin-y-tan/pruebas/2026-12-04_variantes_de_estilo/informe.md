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

La firma sigue la especificación del canal (`FIRMA_LAPIZ_BUMERAN.md`): lanza Tan y Tin va sin lápiz.

## Límites

- **Isométrico no tiene perfil:** la vuelta es frente, tres cuartos al otro lado y espalda. Sus caras son las que menos
  se parecen (quedan pequeñas y torcidas por la perspectiva) y de los brazos en alto se ve uno solo.
- **Tin no tiene cejas** (la visera las tapa): sus expresiones salen de la boca y las pupilas, y cambian poco.
- **Neón:** los colores son luz; se reconocen por el tono, no son los hexadecimales de la paleta.
- **Poses:** solo firme, el gesto propio, asombro y el lanzamiento. Faltan las demás de `palitos.py` (saluda, señala,
  piensa, encoge, celebra, camina).
- **Motor de acción:** bloque e isométrico no caben en el esqueleto de palitos; pedirían otro armado (producción).
- **@duda** no está redibujado en ninguno de los cinco.
- No pasaron por el director de fotografía, `revisar_color.py` ni el revisor de atención.
