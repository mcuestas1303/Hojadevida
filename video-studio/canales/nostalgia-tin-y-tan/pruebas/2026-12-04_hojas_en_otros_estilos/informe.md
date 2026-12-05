# Prueba: hojas de Tin y Tan en otros estilos de luz (2026-12-04)

- **Pidió:** el dueño, en la conversación del Creador de personajes. Textual: «Necesito que revises los estilos de
  grabación y luz de videos que le he pasado a Kether porque quiero que armes los sheets de Tin y Tan en otros estilos».
- **Estado:** PRUEBA, sin aprobar. Ninguna de estas hojas es diseño oficial ni entra a `personajes/*/referencias/`
  hasta que el dueño diga cuáles valen.
- **Costo:** 0 créditos. Todo es código: `herramientas/palitos_estilos.py` sobre el dibujo oficial (`palitos.py` 1.4).
- **Se rehace con:** `python video-studio/herramientas/palitos_estilos.py <carpeta> [estilo…]`.

## Qué se revisó (lo que Keter guardó en el Cerebro)

| Fuente (reel) | Qué trae | Nodo del Cerebro |
|---|---|---|
| rourke, `DfXaQcyoaJ5` | 34 estilos de luz para nombrar en el prompt | `reglas-de-produccion-de-video-edicion-de-musica-y-estilos-de-luz` |
| kevin.rf99, `DffUyWKxD_X` | 10 estilos de una misma escena (holograma, neón, papel recortado, isométrico, plano azul, térmica, anime, Matrix, acuarela, plastilina) | `editar-y-animar-video-con-claude-lote-de-ideas-de-edicion-con-claude` |
| happygen607, `DgLkBjIMsEp` | 9 estilos de animación (isométrico, papel recortado, synthwave, diagrama, caricatura explicativa…) | `video-con-codigo-herramientas-lote-4-diciembre` |
| happygen607, `DgLkBi3s-rT` | 12 movimientos de cámara con láminas de referencia | el mismo |
| ari.weiss, `Df9ySSHxwwV` | Robby Müller: filmar con la luz que ya está en el lugar | `reglas-de-produccion-de-video` |

Todos esos nodos están marcados «por confirmar» en el Cerebro: son consejos de autor, sin datos propios. **No se
volvieron a ver los reels**; se trabajó con lo que Keter dejó escrito.

## Qué no cambia

Rasgos, medidas, poses y **colores de Tin y Tan** (decisión del dueño, 2026-11-26: conservan sus colores en todas las
paletas). Cambian solo el fondo, el color de la línea (clara sobre fondo oscuro, como ya hace la hoja B del motor) y lo
que la luz hace encima.

## Las seis hojas

| Archivo | Estilo de luz del catálogo | De dónde sale | Para qué temas serviría (hipótesis del Creador) | Defecto visto |
|---|---|---|---|---|
| `tin_y_tan_neon.png` | neon + low key | rourke; kevin.rf99 | noche, tecnología, juegos; es la hoja B del motor llevada a la hoja de personaje | Los ojos pasan a ser claros; se leen, pero cambian de carácter |
| `tin_y_tan_contraluz.png` | golden hour + rim | rourke | cierres, temas de viaje o de fin de algo | A media sombra el naranja de Tin se acerca al marrón: es el que más se aleja del color de identidad |
| `tin_y_tan_persianas.png` | venetian blinds (noir) + low key | rourke | misterio, «qué pasó con…», investigación | En las franjas oscuras las cejas y los lentes casi se pierden; en video las franjas tendrían que moverse despacio |
| `tin_y_tan_papel.png` | high key + soft | rourke; papel recortado de kevin.rf99 y happygen607 | es la más cercana a la hoja A; da profundidad sin cambiar nada | Ninguno que frene; la sombra es el efecto R3 de `manual/14` |
| `tin_y_tan_plano_azul.png` | flat | plano azul de kevin.rf99; diagrama de happygen607 | «cómo funciona», especificaciones, datos técnicos | El azul del fondo y el verde azulado de Tan están cerca; la línea blanca los separa |
| `tin_y_tan_pantalla.png` | screen glow + practical | rourke; la luz del lugar de ari.weiss | juegos, consolas, aplicaciones: la fuente de luz es el objeto del video | La línea gris azulada baja el contraste de la cara; las figuras lejos de la pantalla quedan apagadas |

## Lo que queda fuera y por qué

- **Luces de retrato** (Rembrandt, butterfly, split, loop, broad, short): modelan una cara con volumen. Tin y Tan son
  planos; no hay mejilla donde caiga el triángulo de luz.
- **Monochrome red:** rojo saturado sobre todo el cuadro; choca con el límite de destellos y cambiaría los colores de
  identidad.
- **Strobe:** límite de 3 destellos por segundo (`manual/12`).
- **Isométrico, plastilina, anime, acuarela, térmica, Matrix, holograma:** no son luz, son otro dibujo. Hacerlos sería
  rediseñar a los personajes, no iluminarlos. Si el dueño quiere alguno, es un pedido de variación aparte.
- **Los 12 movimientos de cámara** son de grabación, no de hoja de personaje: son de producción (método 2).

## Dudas para el dueño

1. ¿Cuáles de las seis valen como hojas oficiales? Las que apruebe pasan a `personajes/tin/` y `personajes/tan/` y a
   la carpeta de Drive.
2. `manual/14` (sección de lo que no se usa) dejó fuera el neón y los degradados cuando el canal era papel y años 70. La
   hoja B «Noche de tinta» ya rompió eso con su sí. Si aprueba neón, contraluz o pantalla, hay que enmendar ese renglón.
3. ¿Quiere además alguno de los estilos que son otro dibujo (isométrico, plastilina, anime…)?

## Lo que falta antes de usarlas en un video

Revisión del director de fotografía y de `revisar_color.py` (regla de 2 neutros + 1 acento), y pasar la luz elegida al
motor de acción, que es de producción. Esta prueba solo muestra cómo se ven los personajes.
