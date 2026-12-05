# Revisión de los nueve reels que Keter sumó el 2026-12-05

- **Pidió:** el dueño, en la conversación del Creador de personajes («Sí, revísalos»). Nota suya sobre el primero,
  textual: «Mas opciones de edición y estilos de video combina el cartón de tin tan con escenarios reales».
- **Estado:** revisión, sin dibujar nada. 0 créditos.
- **Fuente:** Drive «Canal YouTube - Entregas / 2026-12-04 Estilos de luz y grabación (Keter)»,
  https://drive.google.com/drive/folders/1AaQx7zclMdgRVjcyc62-qHSGkRVHkaoX, `LEEME.md`, sección «Lo sumado el 2026-12-05».
- **Qué vi:** leí los nueve informes de Keter enteros y vi la primera hoja de cada reel, las hojas 01 a 03 de
  sam.john.creates y `laminas.jpg` de mokothecreator. **No vi** las segundas y terceras hojas de los otros ocho ni la
  hoja 04 de sam.john.creates. Nadie escuchó el audio (Keter no tiene WhisperX). No vi ningún reel corriendo.
- **Estadísticas:** ninguna del canal dice que alguno de estos recursos funcione. Todo lo que sigue es hipótesis.

## Qué trae cada reel y a quién le toca

| Reel | Qué es | Qué sirve para Tin y Tan | De quién es |
|---|---|---|---|
| sam.john.creates `Df2LedmCsjm` | 20 clips en 16:9; 16 mezclan dibujo o recorte con imagen real | **Es el del pedido.** Clips 16 y 17: un caballo dibujado y monstruos caminan a escala junto a una persona real, con sol duro. Clip 14: persona pasada a recorte blanco con contorno. Clip 04: gráfico pegado a un muro real | Creador (las figuras), Producción (la mezcla) |
| annderrey `DfDOvols8DU` | 10 efectos con un presentador 2D plano de línea negra | El más cercano a lo que ya son. La profundidad sale de capas: cosas detrás y delante de la cabeza, y acercamientos. Sin luz | Producción (edición); Creador entrega las capas |
| mokothecreator `DfNuXaXMpUf` | Cómo armar la lámina de personaje para IA | Tres paneles sobre gris medio: frente y espalda de cuerpo entero, y primer plano de cara. Sin rótulos dentro | Creador |
| aitwone `DeK5wWVsQ9B` | Una escena vuelta a filmar desde otros ángulos con Seedance 2.5 | La tabla «segundo → ángulo». Pide vistas de tres cuartos y cenital, que Tin y Tan no tienen | Producción; las vistas, Creador |
| lmksilv `Df1VfeVAbWO` | 20 planos de 0,8 s en blanco y negro con grano | Silueta negra a contraluz y contrapicado. Un palito ya es una silueta | Producción (fotografía y edición) |
| melikazaghari `DgIICGSof2F` | 6 efectos de Cardboard sobre una persona | Negativo y silueta plana, alternados en corte seco con la toma normal | Producción (edición) |
| zadonsky00 `DgXsSEixcO5` | 13 presets de After Effects sobre una silueta recortada | Corte en franjas, halo, relleno plano. Varios piden volumen y no aplican | Producción (edición) |
| zadonsky00 `DggJSPYoRZb` | 14 pósteres de una misma cara | El armado de cartel: título enorme, etiqueta «NN / 14», fondo plano. Sirve para miniaturas | Comercial y Producción |
| sferro21 `DfWFRchsUzV` | 9 marcos gráficos de Arcads | Grilla de recortes, borde de calcomanía, noticiero. Marcos para presentar, no dibujo | Producción (edición) |

## Lo que cambia para el Creador de personajes

1. **Tin y Tan sobre escenarios reales.** Las hojas de hoy van pegadas a su fondo. Para ponerlos en una foto o un clip
   real hacen falta las figuras con fondo transparente y la sombra del piso en capa aparte, para girarla según el sol
   de la toma. `palitos.py` ya dibuja sobre transparente; `palitos_variantes.py`, no. Solicitud:
   `cambios/2026-12-05_tin_y_tan_en_escenarios_reales.md`.
2. **Capas sueltas.** Los efectos de annderrey (salir del marco, órbita, titulares detrás de la cabeza) piden cabeza,
   cuerpo y accesorios por separado. Sale del mismo trabajo del punto 1.
3. **Lámina de tres paneles sobre gris.** Solo sirve si Tin y Tan pasan por un generador de video (por ejemplo, para
   cambiar el ángulo como aitwone). Mientras se dibujen por código, no hace falta. No la hice.
4. **Vistas de tres cuartos y cenital.** Siguen sin existir. Las de tres cuartos ya estaban pendientes del sí del
   dueño (`../2026-12-04_hojas_en_otros_estilos/informe.md`, «Lo que falta»); la cenital es nueva.

## Lo que no encaja o choca con algo ya decidido

- **Siluetas de un solo color** (silueta roja, relleno blanco, negro pleno de lmksilv, rayos X): Tin y Tan dejan de
  tener sus colores. Choca con la decisión del dueño del 2026-11-26, igual que la luz 22 (rojo monocromo). Valen como
  destello de uno o dos cuadros, no como aspecto de un video.
- **Mapa de normales, collage de profundidad, dinero dentro del cuerpo, desenfoque de detalle:** piden volumen o
  profundidad de campo. Un dibujo plano no los tiene.
- **Mapeo de cara, visión de máquina, desenfoque por franjas:** dependen de una cara con facciones.
- **Neón y contorno brillante:** ya existe como estilo de dibujo (`ESTILOS_DE_DIBUJO.md`, neón). No suma nada nuevo.
- **Collage con borde de calcomanía:** ya existe (collage y papel recortado).

## Dudas

- **«Cartón»:** lo leí como «la caricatura de Tin y Tan», porque los clips que más se parecen (16 y 17) son dibujos
  animados en lugares reales. Keter lo leyó también como cartón de recortar (clip 20, papel rasgado). Las dos lecturas
  llevan a la misma prueba; cambia solo si la figura lleva borde de recorte. El estilo lo elige el Generador.
- **De dónde sale la toma real:** un clip del dueño o material con licencia libre, anotado en `licencias.md`. No hay
  ninguna toma en el repositorio.
- **Varias herramientas de los reels son de pago o por créditos** (Higgsfield, Arcads; Cardboard no lo dice). Nada de
  eso se instaló ni se probó.
