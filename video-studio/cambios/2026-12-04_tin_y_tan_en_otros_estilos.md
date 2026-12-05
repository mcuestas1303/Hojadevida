# Solicitud de cambio: Tin y Tan redibujados en otros estilos (2026-12-04)

- **Pidió:** el dueño, en la conversación del Creador de personajes. Textual: «Ok ahorita que ya tenés los otros
  estilos cambia a Tin y Tan con base a los estilos; es como que si surgieran más de un tipo de sheets; parecerían
  otros personajes, pero ya sabemos que es Tin y Tan pero con otros estilos».
- **Estado:** cinco estilos con el visto bueno del dueño; plastilina retirada. Hojas completas presentadas el
  2026-12-05, a la espera de su sí. El diseño oficial sigue siendo `palitos.py`.
- **Costo:** 0 créditos. Todo es código (`herramientas/palitos_variantes.py`).

## Qué cambia

El dibujo: proporciones, material y trazo. Hasta ahora solo había cambiado la luz sobre el mismo dibujo
(`cambios` no abierto; prueba en `canales/nostalgia-tin-y-tan/pruebas/2026-12-04_hojas_en_otros_estilos/`).

## Qué no cambia

- El diseño oficial sigue siendo `herramientas/palitos.py` 1.4. No se tocó.
- Los rasgos que los hacen reconocibles: **Tan**, cabeza verde azulado, rodete, bufanda mostaza con una punta que
  cuelga, pestañas; **Tin**, cabeza naranja, gorra marrón con visera y botón, lentes redondos, lápiz amarillo.
- Sus colores (decisión del dueño, 2026-11-26). En neón pasan a luz, pero cada rasgo conserva su tono.

## Qué toca de lo ya definido, si el dueño aprueba alguna variante

| Qué | Efecto | Quién |
|---|---|---|
| `personajes/tin/ficha.md` y `personajes/tan/ficha.md` | Añadir la variante en «Variaciones permitidas», con su hoja en `referencias/` y en Drive | Creador de personajes |
| Hoja completa de la variante (vueltas, expresiones, poses, firma del lápiz bumerán) | Hoy solo hay una pose de frente por personaje | Creador de personajes, 0 créditos |
| `motor_de_accion/` | El motor mueve palitos con esqueleto. Bloque e isométrico **no** caben en ese esqueleto: piden otro armado | Producción |
| `PARAMETROS.md` del canal | Decir cuándo se usa cada estilo (¿por tema?, ¿por formato?) | Dueño decide; Generador lo escribe |
| `manual/14_efectos_y_emocion.md` | Dejó fuera neón y degradados; hay que enmendarlo si se aprueban neón o plastilina | Director creativo |
| `@duda` | El rival tendría que redibujarse en la misma variante | Creador de personajes |

## Dudas para el dueño

1. ¿Cuáles de las seis variantes valen para seguir?
2. ¿Para qué las quiere: un estilo por video o por tema, o cambiar el aspecto del canal entero?

## Decisión del dueño (2026-12-05)

Textual: «el único que no me gusta es el de plastilina; los demás me gustan».

- **Plastilina: retirada.** Se borró su hoja y su código.
- **Papel recortado, collage, neón, caricatura de bloque e isométrico: siguen.** A cada uno se le dibujó la hoja
  completa de Tan y la de Tin (vuelta, dos poses, cuatro expresiones y el lápiz bumerán): diez hojas en
  `canales/nostalgia-tin-y-tan/pruebas/2026-12-04_variantes_de_estilo/`, 0 créditos.
- **Sigue sin responder:** para qué se usan (un estilo por video o tema, o el aspecto del canal). Hasta que lo diga, las
  hojas no entran a `personajes/*/referencias/` ni cambia ninguna ficha.

## Quién elige el estilo (2026-12-05)

A la pregunta de para qué se usan, el dueño respondió, textual: «El estilo lo debe definir el motor», y lo precisó:
«De hecho eso no se decide acá; eso lo decide el Generador de prompts con base a los estilos disponibles y las
estadísticas que arrojó el motor».

- El estilo de cada video lo elige el **Generador de prompts**, con el catálogo de estilos disponibles y las
  estadísticas del motor. No lo elige el Creador ni se elige a mano.
- El Creador entrega el catálogo `canales/nostalgia-tin-y-tan/ESTILOS_DE_DIBUJO.md` y dibuja lo que falte cuando se lo pidan.
- Falta, y no es del Creador: el paso en `metodo/1_generador_de_prompts.md` donde se elige el estilo (Generador) y
  probar los estilos en el motor de acción (Producción). Pasado por `COORDINACION.md`.

## Completar los cinco estilos (2026-12-05)

El dueño, textual: «Sí, complétalos». Se añadieron a los cinco estilos las seis poses que faltaban de `palitos.py` y el
rival; y, a pedido del Generador para el short 6, las poses de acción en los estilos de palitos (papel, collage, neón).
Detalle y límites: `canales/nostalgia-tin-y-tan/pruebas/2026-12-04_variantes_de_estilo/informe.md`. La ficha de `@duda`
no se tocó: sus hojas en otros estilos esperan el sí del dueño.

## Collage del lado B del short 6 (2026-12-05)

Fotografía cerró la paleta del lado B y pidió hojas con esos valores (dirección del short 6, sección 3b, C.8). Hecha
`hoja_collage_lado_b.png`, 0 créditos. **Duda para el dueño:** color del rival sobre papel claro, ¿el fucsia de siempre
`#FF2BD6` con contorno de tinta, o el magenta profundo `#C4147F` que propone fotografía? Si no responde, se produce con el fucsia.

## Decisión del dueño: el rival sigue en fucsia sobre papel claro (2026-12-05)

Textual: «Prefiero fucsia, pero basado en estadísticas o psicología».

**Queda:** `#FF2BD6` con contorno de tinta `#141B33` de 4 px (opción A de `hoja_collage_lado_b.png`). El magenta
`#C4147F` queda de reserva: entra solo por solicitud de cambio si el render o la prueba en teléfono dan menos de 3:1.

**Estadísticas:** no hay ninguna que compare un color con otro. El rival no ha salido en dos colores en videos
publicados y Studio no mide por color. Por eso va como hipótesis con su medición, no como hecho.

**Medido el 2026-12-05 con `revisar_color.py --contraste`:**

| Par | Fucsia `#FF2BD6` | Magenta `#C4147F` |
|---|---|---|
| Relleno sobre el papel `#F3E9D2` | 2,6:1 (no pasa solo) | 4,6:1 |
| Contorno de tinta sobre el relleno | 5,3:1 | 3,0:1 |
| Contorno de tinta sobre el papel | 14,1:1 | 14,1:1 |
| Contra la cabeza de Tan `#2F7F7A` | 1,5:1 | 1,2:1 |
| Tono · saturación · brillo | 312° · 0,83 · 1,00 | 324° · 0,90 · 0,77 |

**Psicología (del manual del estudio, con sus fuentes):**

1. **Reconocimiento:** el mismo color en todas las piezas hace que se reconozca antes de leer (`manual/13`, tabla de
   objetivos, «recordación»). El rival fue fucsia en el short 5 y en el lado A de este; si cambia de color al cruzar el
   portal, puede leerse como otro personaje.
2. **Efecto de aislamiento** (von Restorff; `manual/14`, R33): lo que se distingue se recuerda más. Sobre papel crema y
   tinta, el fucsia a brillo pleno es lo único encendido del cuadro; el magenta es más oscuro y se acerca a la tinta.
3. **Saturación y brillo altos dan energía** (`manual/13`, sección 3): encaja con un rival que pelea.
4. **Fluidez de procesamiento** (`manual/14`, R27): lo que se ve claro se procesa mejor. El relleno fucsia no llega solo
   (2,6:1), pero el borde sí: la tinta separa 14,1:1 del papel y 5,3:1 del relleno. En el magenta el contorno casi se
   funde con el relleno (3,0:1) y la madeja pierde sus hilos.
5. **Aviso** (`manual/13`, sección 1; Elliot y Maier, 2014): el significado del color depende del contexto; esto es una
   hipótesis, no una ley.

**Riesgo que queda** (lo advirtió fotografía): sobre papel claro el fucsia deja de verse «neón» y puede vibrar contra la
trama de puntos. Se mira en la primera hoja de fotogramas del lado B; si el rival se pierde, primero se engrosa el
contorno; el magenta de reserva entra solo si aun así da menos de 3:1.

**Medición del Generador sobre la hoja corregida** (contorno solo en la silueta; `evaluacion_rival_lado_b.md` del short 6,
secciones 6 y 7): cabeza 3,55:1 contra el papel, cuerpo 4,41:1 y 3,17:1 a 90 px de alto, que es el punto más justo.

**Cómo se mide:** retención en el tramo en que entra el rival y comentarios que lo nombren, short 6 contra short 5. Un
solo video no aísla el color; es un indicio. Revisión con la regla de cada 5 videos (`PARAMETROS.md`).
