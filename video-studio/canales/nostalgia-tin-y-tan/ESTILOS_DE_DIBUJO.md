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
| `papel` | Papel recortado | Recortes de cartulina sin línea, por capas con sombra; cuerpo ancho y corto | `herramientas/palitos_variantes.py` | Le gusta al dueño (2026-12-05). Hoja completa |
| `collage` | Collage | Recortes con borde blanco de tijera y trama de puntos; cabeza muy grande, cuerpo fino y gris | `herramientas/palitos_variantes.py` | Le gusta al dueño. Hoja completa |
| `neon` | Neón | Solo el tubo encendido sobre fondo oscuro; figura alta y delgada | `herramientas/palitos_variantes.py` | Le gusta al dueño. Hoja completa |
| `bloque` | Caricatura de bloque | Cabeza y cuerpo en una pieza cuadrada, patas cortas, contorno grueso | `herramientas/palitos_variantes.py` | Le gusta al dueño. Hoja completa |
| `isometrico` | Isométrico | Armados con cajas vistas desde arriba, sin línea | `herramientas/palitos_variantes.py` | Le gusta al dueño. Hoja completa; el más flojo en caras |

Hojas de los cinco nuevos: `canales/nostalgia-tin-y-tan/pruebas/2026-12-04_variantes_de_estilo/hoja_<id>_tan.png` y `hoja_<id>_tin.png`; los dos juntos en
`variante_<id>.png`. Retirado: plastilina (al dueño no le gustó).

Además hay cambios de **luz** sobre el dibujo de palitos (24 luces, plano azul, synthwave), que no son otro dibujo:
`canales/nostalgia-tin-y-tan/pruebas/2026-12-04_hojas_en_otros_estilos/`. El dueño no ha dicho cuáles valen.

## Lo que limita elegir cada estilo hoy

| Id | Vuelta | Poses dibujadas | El rival (@duda) | Motor de acción | Otros límites |
|---|---|---|---|---|---|
| `palitos` | frente, perfil, espalda | todas | sí | sí | ninguno |
| `papel` | frente, perfil, espalda | firme, gesto propio, asombro, lanzamiento | no | cuerpo de palitos con otras medidas; **sin probar** | |
| `collage` | frente, perfil, espalda | las mismas cuatro | no | igual que papel; **sin probar** | |
| `neon` | frente, perfil, espalda | las mismas cuatro | no | igual que papel; **sin probar** | fondo oscuro obligado; los colores son luz, no los de la paleta; `manual/14` aún deja fuera el neón |
| `bloque` | frente, perfil, espalda | las mismas cuatro | no | **no cabe** en el esqueleto de palitos | no tiene torso ni cuello: las jugadas de pelea no le sirven tal cual |
| `isometrico` | frente, tres cuartos al otro lado, espalda (sin perfil) | las mismas cuatro | no | **no cabe** | caras pequeñas; de los brazos en alto se ve uno |

Expresiones en los cinco nuevos: feliz, curiosidad, sorpresa y duda. Tin cambia poco (la visera le tapa las cejas).

## Qué pasa cuando el Generador elige un estilo que no es `palitos`

1. El Generador lo anota en el paquete de prompt con la estadística del motor que lo motivó.
2. Si al estilo le falta algo que el video necesita (una pose, el rival), abre un pedido al Creador de personajes
   (`plantillas/pedido_de_personaje.md`): se dibuja por código, 0 créditos.
3. Producción revisa si el estilo corre en el motor de acción; si no, lo dice antes de producir (método 2).

## Qué falta para que los cinco estén al nivel de `palitos`

- Las poses que faltan (saluda, señala, piensa, encoge, celebra, camina) y el rival en cada estilo: Creador de personajes.
- Probar papel, collage y neón en el motor de acción, y resolver bloque e isométrico: Producción.
- Revisión de color (`revisar_color.py`), del director de fotografía y del revisor de atención.
- Enmendar `manual/14_efectos_y_emocion.md` (neón y degradados): director creativo.
- Ninguno de los cinco se ha probado en un video publicado: no hay ninguna medida de cómo rinden.
