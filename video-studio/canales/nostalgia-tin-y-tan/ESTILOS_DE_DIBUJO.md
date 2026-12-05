# Tin & Tan · catálogo de estilos de dibujo

> **Regla del dueño (2026-12-05), textual:** «eso lo decide el Generador de prompts con base a los estilos disponibles y
> las estadísticas que arrojó el motor».
> Este archivo es la primera mitad de esa decisión: **los estilos disponibles**, en qué estado está cada uno y qué limita
> su uso. La otra mitad, las estadísticas, la arroja el motor. **Aquí no se dice cuándo usar cada uno**: eso lo elige el
> Generador de prompts en cada video.
> Lo mantiene el Creador de personajes. Última actualización: 2026-12-05.

## Lo que no cambia en ningún estilo

- **Tan:** cabeza verde azulado, rodete, bufanda mostaza con una punta que cuelga, pestañas.
- **Tin:** cabeza naranja, gorra marrón con visera y botón, lentes redondos, lápiz amarillo.
- Sus colores (decisión del dueño, 2026-11-26) y la firma del lápiz bumerán (lanza Tan; Tin va sin lápiz).

## Estilos disponibles

| Id | Estilo | Qué es | Con qué se dibuja | Estado |
|---|---|---|---|---|
| `palitos` | Palitos (el de siempre) | Línea de tinta gruesa sobre papel | `herramientas/palitos.py` 1.4 | **Oficial.** Hojas completas, todas las poses, rival incluido, probado en el motor de acción |
| `papel` | Papel recortado | Recortes de cartulina sin línea, por capas con sombra; cuerpo ancho y corto | `herramientas/palitos_variantes.py` | Le gusta al dueño (2026-12-05). Hojas completas |
| `collage` | Collage | Recortes con borde blanco de tijera y trama de puntos; cabeza muy grande, cuerpo fino y gris | `herramientas/palitos_variantes.py` | Le gusta al dueño. Hoja completa |
| `neon` | Neón | Solo el tubo encendido sobre fondo oscuro; figura alta y delgada | `herramientas/palitos_variantes.py` | Le gusta al dueño. Hoja completa |
| `bloque` | Caricatura de bloque | Cabeza y cuerpo en una pieza cuadrada, patas cortas, contorno grueso | `herramientas/palitos_variantes.py` | Le gusta al dueño. Hoja completa |
| `isometrico` | Isométrico | Armados con cajas vistas desde arriba, sin línea | `herramientas/palitos_variantes.py` | Le gusta al dueño. Hoja completa; el más flojo en caras |

Hojas de los cinco nuevos, en `canales/nostalgia-tin-y-tan/pruebas/2026-12-04_variantes_de_estilo/`: `hoja_<id>_<tan|tin>.png` (vuelta, gesto, asombro,
expresiones, lápiz bumerán), `hoja_<id>_<tan|tin>_poses.png` (saluda, señala, piensa, encoge, celebra, camina),
`hoja_<id>_duda.png` (el rival) y, en papel, collage y neón, `hoja_<id>_<tan|tin>_accion.png`. Los dos juntos:
`variante_<id>.png`. Retirado: plastilina (al dueño no le gustó).

Además hay cambios de **luz** sobre el dibujo de palitos (24 luces, plano azul, synthwave), que no son otro dibujo:
`canales/nostalgia-tin-y-tan/pruebas/2026-12-04_hojas_en_otros_estilos/`. El dueño no ha dicho cuáles valen.

## Lo que limita elegir cada estilo hoy

| Id | Vuelta | Poses de la hoja de `palitos.py` | Poses de acción | El rival (@duda) | Motor de acción | Otros límites |
|---|---|---|---|---|---|---|
| `palitos` | frente, perfil, espalda | todas | las del banco del motor | sí | sí | ninguno |
| `papel` | frente, perfil, espalda | todas | sí (hoja de acción) | sí | cuerpo de palitos con otras medidas; **sin probar** | |
| `collage` | frente, perfil, espalda | todas | sí (pedido del short 6) | sí | igual que papel; **sin probar** | el color del rival sobre papel claro lo propone fotografía y lo aprueba el dueño; hoy va en tinta `#1E1E1E` |
| `neon` | frente, perfil, espalda | todas | sí | sí, en fucsia neón `#FF2BD6` | igual que papel; **sin probar** | fondo oscuro obligado; los colores son luz; `manual/14` aún deja fuera el neón |
| `bloque` | frente, perfil, espalda | todas | **no** | sí | **no cabe** en el esqueleto de palitos | no tiene torso ni cuello; el rival es la madeja con patas y brazos (interpretación del Creador, sin aprobar) |
| `isometrico` | frente, tres cuartos al otro lado, espalda (sin perfil) | todas; «piensa» y «señala» se leen poco | **no** | sí; el rizo se ve poco | **no cabe** | caras pequeñas; de los brazos en alto se ve uno |

- **Expresiones** en los cinco: feliz, curiosidad, sorpresa, duda y «arriba» (mira hacia arriba). Tin cambia poco: la
  visera le tapa las cejas.
- **Poses de acción** (papel, collage, neón; de perfil, mirando a la derecha, se espejan): camina, corre, salta, aterriza,
  empuja, golpea con herramienta larga, patada; de frente: señala, mira hacia arriba y el lanzamiento del lápiz «sin
  retorno» (solo Tan). Son poses clave, no animación: los intermedios los hace producción.
- **El rival** en cada estilo: frente, perfil, espalda, guardia, golpe, patada, recibe, caído, crecida y borrándose. Las
  hojas no están a escala (va al 78 % para caber); en escena mide ≈ 1,25 veces a Tin y Tan.

## Qué pasa cuando el Generador elige un estilo que no es `palitos`

1. El Generador lo anota en el paquete de prompt con la estadística del motor que lo motivó.
2. Si al estilo le falta algo que el video necesita (una pose, un objeto), abre un pedido al Creador de personajes
   (`plantillas/pedido_de_personaje.md` o una entrada en `COORDINACION.md`): se dibuja por código, 0 créditos.
3. Producción revisa si el estilo corre en el motor de acción; si no, lo dice antes de producir (método 2).

## Qué falta para que los cinco estén al nivel de `palitos`

- Poses de acción en bloque e isométrico (piden otro armado, no solo otra pose).
- Probar papel, collage y neón en el motor de acción, y resolver bloque e isométrico: Producción.
- Revisión de color (`revisar_color.py`), del director de fotografía y del revisor de atención.
- Enmendar `manual/14_efectos_y_emocion.md` (neón y degradados): director creativo.
- Ninguno de los cinco se ha probado en un video publicado: no hay ninguna medida de cómo rinden.
- El sí del dueño a las hojas del rival en cada estilo (su ficha solo aprueba la hoja v2 de palitos).

## Collage con otra paleta: lado B del short 6 (2026-12-05)

`celda_collage` acepta `papel`, `borde`, `tinta`, `rival` (color), `contorno` y `filete`. Con los valores de la dirección del
short 6 sale `pruebas/2026-12-04_variantes_de_estilo/hoja_collage_lado_b.png`: Tin y Tan con filete de tinta en bufanda y
lápiz, y el rival en dos colores (`#FF2BD6` con contorno de 4 px, o `#C4147F` con contorno de 3 px). **El dueño eligió el fucsia con contorno
(2026-12-05);** el fundamento está en `cambios/2026-12-04_tin_y_tan_en_otros_estilos.md`. Es prueba, no diseño oficial.
