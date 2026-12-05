# Evaluación del rival en el lado B (collage) — short 6

> Pedido del dueño (2026-12-05): «Evaluar si el rival A está bien». Regla del mismo día: no elige él; eligen las
> estadísticas y las investigaciones. Esto es una medición, no una opinión de gusto.
>
> **Qué se midió:** la hoja `canales/nostalgia-tin-y-tan/pruebas/2026-12-04_variantes_de_estilo/hoja_collage_lado_b.png`
> (Creador de personajes, prueba). Rival A: fucsia `#FF2BD6` con contorno de tinta `#141B33` de 4 px. Rival B: magenta
> `#C4147F` con contorno de 3 px. Papel `#F3E9D2`. Hecho por el Generador el 2026-12-05 con Pillow y numpy.
> **Qué NO es:** no es una medida en video ni en un teléfono real, ni una estadística del canal (ningún video en collage
> se ha publicado). El criterio es el de contraste de WCAG 2.1: 3:1 para elementos gráficos (1.4.11) y 4,5:1 para texto.

## 1. Contraste de los colores planos

| Par | Rival A | Rival B | Criterio |
|---|---|---|---|
| Color contra el papel | 2,65:1 | 4,63:1 | 3:1. **A solo, sin contorno, no llega** |
| Color contra su contorno de tinta | 5,32:1 | 3,04:1 | En A el contorno se distingue bien del relleno; en B, justo |
| Tinta contra el papel | 14,09:1 | 14,09:1 | El contorno es lo que dibuja la silueta en los dos |

## 2. Lo que se ve de verdad: el trazo con su contorno, a cuatro tamaños

La figura se aisló del papel (sin cuadrícula ni sombra), se redujo y se midió el contraste del trazo del cuerpo, que es
la mezcla de color y tinta que el ojo recibe.

| Tamaño de la figura | Rival A | Rival B |
|---|---|---|
| 500 px de alto (plano medio en 1080×1920) | 4,37:1 | 6,49:1 |
| 330 px (alejamiento final) | 4,37:1 | 6,49:1 |
| 170 px (miniatura del estante de Shorts) | 4,28:1 | 6,24:1 |
| 90 px (miniatura pequeña) | 4,35:1 | 6,24:1 |

**A pasa el 3:1 a todos los tamaños, con margen, y no se degrada al encoger.** B contrasta más.

## 3. Visión con deficiencia de color (simulación de Machado, severidad total)

| Tipo | A contra el papel | B contra el papel | A contra su tinta | B contra su tinta |
|---|---|---|---|---|
| Protanopía | 3,39:1 | 6,10:1 | 4,02:1 | 2,23:1 |
| Deuteranopía | 2,30:1 | 4,00:1 | 6,24:1 | 3,60:1 |
| Tritanopía | 2,80:1 | 4,46:1 | 4,99:1 | 3,13:1 |

En los tres casos la silueta la sigue dando la tinta (14:1 contra el papel). En B, para la protanopía, el contorno casi
se funde con el relleno (2,23:1): la figura se lee como una mancha oscura, sin perder la forma.

## 4. Lo que la medida deja ver y no estaba previsto

- **El contorno pesa mucho.** En A hay 0,77 píxeles de tinta por cada píxel de color (en B, 0,67), porque el contorno
  sigue cada hilo de la madeja. El color medio que llega al ojo en el trazo ya no es el fucsia neón `#FF2BD6` sino un
  magenta más apagado, cerca de `#9B248E`. A sigue leyéndose como fucsia; B se lee como vino.
- **La cabeza es lo que más se ensucia** al encoger, en los dos: los huecos de los ojos se conservan, los hilos no.

## 5. Veredicto

**El rival A está bien y se queda.**

1. Cumple el criterio de contraste para figuras a todos los tamaños medidos (≈ 4,3:1 frente al 3:1 exigido).
2. Conserva el color que identifica al rival en la hoja Noche; B lo cambia a otro tono.
3. No toca la ficha de `@duda` ni la decisión de color del 2026-11-27.

**Una corrección, que es de dibujo y no de color** (para el Creador de personajes y fotografía): el contorno de tinta va
**solo en la silueta exterior** de la cabeza y del cuerpo, no en cada hilo de la madeja. Motivo medido: es lo que apaga
el fucsia y ensucia la cabeza en tamaño pequeño. Se comprueba repitiendo la sección 2: el color medio del trazo tiene que
acercarse a `#FF2BD6` sin que el contraste baje de 3:1.

**Qué lo cambiaría:** que en la prueba en un teléfono real (f264–f292 y el alejamiento final) el rival no se distinga del
papel, o que `revisar_color.py` sobre el render dé menos de 3:1. Entonces entra B por solicitud de cambio.

## 6. Segunda medición: hoja corregida, contorno solo en la silueta (2026-12-05)

El Creador de personajes rehízo la hoja (commit `86967f5`): el contorno de tinta va solo en la silueta exterior de la
cabeza, el rizo y el cuerpo. Se midieron la hoja anterior y la nueva **con un mismo guion** (figura «frente», píxeles de
color y de tinta separados por distancia de color; el contraste es el del color medio de la figura contra el papel
`#F3E9D2`). Ese guion no es idéntico al de la sección 2, así que sus cifras no se comparan con aquellas: se comparan
entre sí, antes y después.

| Rival A (fucsia) | Hoja anterior | Hoja corregida |
|---|---|---|
| Tinta por cada píxel de color, en la cabeza | 0,87 | **0,22** |
| Color medio de la cabeza | `#B02296` | **`#D52FB5`** |
| Contraste de la cabeza contra el papel | 4,94:1 | 3,55:1 |
| Color medio del trazo del cuerpo | `#B5239A` | `#BC28A0` |
| Contraste del cuerpo a 500 y 330 px | 4,75:1 | 4,41:1 |
| Contraste del cuerpo a 170 px | 4,00:1 | 3,79:1 |
| Contraste del cuerpo a 90 px | 3,49:1 | **3,17:1** |

Rival B (reserva) en la hoja corregida: cabeza `#A81E70`, 5,65:1; cuerpo 6,46:1 y 3,98:1 a 90 px.
La simulación de daltonismo de la sección 3 no cambia: depende de los colores planos, no del dibujo.

**Resultado: la corrección cumple lo pedido.** La cabeza se acerca al fucsia de la ficha (`#FF2BD6`) y el contraste no
baja de 3:1 en ningún tamaño medido. **El rival A se queda.**

**Límite que hay que vigilar:** a 90 px de alto el cuerpo queda en 3,17:1, con poco margen. En el video el rival no baja
de ese tamaño salvo en el alejamiento final; ahí producción lo comprueba con `revisar_color.py` sobre el render y en el
teléfono. Si da menos de 3:1, primero se engrosa el contorno del cuerpo; cambiar de color pide solicitud de cambio.

**Lo que sigue sin medirse:** el render en movimiento y un teléfono real.

## 7. Lo que dijo el dueño (2026-12-05)

Textual, en la conversación del Creador de personajes: «Prefiero fucsia, pero basado en estadísticas o psicología».
Coincide con el veredicto. El fundamento está en `video-studio/cambios/2026-12-04_tin_y_tan_en_otros_estilos.md`
(contrastes medidos y cuatro reglas del manual). No hay estadística del canal que compare colores: va como hipótesis.
