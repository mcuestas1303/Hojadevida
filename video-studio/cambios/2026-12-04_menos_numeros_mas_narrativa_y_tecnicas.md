# Solicitud de cambio — menos números, más narrativa y técnicas de animación que cambian

- **Fecha:** 2026-12-04
- **Pedido del dueño, textual:** «Hay algo que necesito que modifiquemos de los videos y es cuando se presentan los
  números: en algún punto se vuelve repetitivo y un tanto aburrido. Necesito que el contenido mantenga enganchado al que
  lo está viendo. Una estadística está bien, pero para el resto hay que buscar alternativas más de suspenso, o tipo de
  documental que es inconcluso pero deja preguntas, o podría ser un hecho y reforzar más con animaciones y no tanto con
  los números. Necesito videos más pensados y elaborados a nivel gráfico; por eso les coloco a ustedes esto, porque todo
  parte del prompt. Hay que ir variando animaciones, tipos de animaciones, y podemos conectar esos elementos; por ejemplo,
  se me ocurre que haya un portal como los portales para pasar a otras dimensiones y, una vez Tin, Tan y Duda lo pasen,
  el tipo de animación cambia, etc.»
- **Quién la abre:** el Generador de prompts («todo parte del prompt»).
- **Estado:** APLICADA A LAS REGLAS el 2026-12-04; sin aplicar todavía en ningún video. El dueño eligió el portal
  **«De otras dimensiones»** (opción B). `PARAMETROS.md` pasa a 2.4 (A15 a A18; copia de la 2.3 en `versiones/`) y la regla
  2.1 de la biblia (privada) admite el portal. El short 5 no se toca. Siguen abiertas las dudas 2 y 3 del final.

## Qué pide, dicho en requisitos

| # | Requisito propuesto | Qué significa en el prompt | Cómo se comprueba |
|---|---|---|---|
| A15 | **Una cifra por video** | Como máximo una cifra protagonista, dicha con voz y puesta en pantalla. Los demás hechos se cuentan con imagen y acción: una comparación que se ve, un objeto que crece, un recorrido, una transformación. En la voz, los demás hechos van sin número («about a year» no cuenta como cifra en pantalla) | El prompt marca cuál es la cifra; `validar_prompt.py` podría contar los datos en pantalla (pendiente de producción) |
| A16 | **La forma de contar rota** | Tres formas, además de la actual: **suspenso** (la respuesta se retiene y cada golpe la acerca), **documental abierto** (se dice lo que se sabe y se termina en lo que nadie sabe, con la pregunta a la vista) y **un solo hecho** (un dato y todo el video lo demuestra con animación). No más de dos videos seguidos con la misma forma | El brief dice qué forma usa y cuál usó el video anterior |
| A17 | **La técnica de animación cambia, y el cambio tiene causa** | Dentro de un video hay al menos un cambio de técnica (cómo está dibujado el mundo y cómo se mueven los personajes), y lo provoca algo que se ve: cruzar un paso. De un video a otro la técnica de llegada no se repite | El prompt nombra la técnica de cada tramo y el fotograma del cruce |
| A18 | **Más elaboración gráfica** | Cada tramo tiene una idea visual propia que explica el hecho; no se resuelve con un texto y un golpe | Perfil emocional: cada tramo dice qué muestra la imagen que la voz no dice |

## Qué toca de lo ya definido

| Definición | Archivo | Cómo está hoy | Cómo quedaría | ¿Choca con algo? |
|---|---|---|---|---|
| Forma de explicar | `PARAMETROS.md`, sección 3 | «La que mejor responda»: tres datos, línea de tiempo, comparación, cuenta, ranking | Se añaden suspenso, documental abierto y un solo hecho; tope de una cifra por video | No. La bitácora ya decía que la mayor caída de retención cae donde Tin empieza la cuenta |
| Promesa del canal | `PARAMETROS.md`, sección 2 | «Cada dato con fuente y fecha; se dice qué se afirma y qué no» | Igual: menos números no es menos verdad. El documental abierto dice con todas las letras lo que no se sabe | No, si el final abierto nunca insinúa algo que no tiene fuente (filtros F8 y F9) |
| Formato de acción | `PARAMETROS.md`, sección 7 (A1 a A14) | Pelea, mundo con profundidad, efectos, universo | Se añaden A15 a A18 | Con la capacidad: cada técnica nueva es construcción en el motor |
| Cómo se cruza de una página a otra | Biblia del universo, 2.1 (privada) | «No hay portales luminosos, espejos ni máquinas: se pasa por un agujero, una rasgadura o un doblez» | **Decisión del dueño** (ver abajo): el paso puede seguir siendo de papel con forma de portal, o la regla se cambia | Sí: la idea del portal «de otras dimensiones» contradice esa regla tal como está escrita |
| Las tres hojas | Biblia, sección 3 | Cada hoja es una paleta; Tin y Tan idénticos en las tres | Cada hoja o cada página puede tener además **su técnica de dibujo** | Con «Tin y Tan no cambian de rasgos ni de colores en ninguna hoja»: la técnica cambia el trazo, no los rasgos |
| Gancho y golpes | `metodo/ganchos.md` | «Cada dato de Tin es un golpe» | Cada golpe es una revelación; solo una lleva cifra | No |
| Short 5 | `proyectos/2026-11-26_tin_y_tan_gta_6_on_pc/` | En producción; una cifra en pantalla («574 days») y dos duraciones dichas | **No se toca** salvo que el dueño lo pida: rehacer una pieza necesita su sí | — |
| Short 6 | `proyectos/2026-12-04_tin_y_tan_how_big_is_the_universe/` | Proyecto abierto, sin brief | Sería el primero con A15 a A18 | — |

## Propuesta del equipo

**Técnicas que se pueden hacer por código, sin créditos** (cada una es construcción nueva en el motor; el tiempo lo
estima producción):

| Técnica | Cómo se ve | Para qué tipo de hecho |
|---|---|---|
| Recorte de papel | Piezas planas con sombra, movimiento a saltos | Comparaciones, tamaños |
| Cuaderno de bocetos | Línea de lápiz que tiembla, se dibuja y se borra | Lo que no se sabe, hipótesis |
| Tinta que corre | Manchas que se abren y se secan | Tiempo, cambio lento |
| Plano técnico | Cuadrícula, cotas y líneas finas sobre azul | Medidas, máquinas, la única cifra |
| Sombras | Siluetas negras contra un papel iluminado | Suspenso |
| Tiza en pizarra | Trazo grueso con polvo sobre fondo oscuro | Explicaciones paso a paso |
| Cartón armado | Volúmenes de cartón, la técnica actual | Pelea y daños |

**El paso entre técnicas**, dos maneras:

- **A. Portal de papel (recomendada).** Un remolino de papel rasgado que gira y se abre en el fondo; al cruzarlo, Tin,
  Tan y el rival salen dibujados con la técnica del otro lado. Se ve como un portal y sigue siendo papel: no cambia la
  regla 2.1 de la biblia, y además le da sentido a lo que ya estaba sembrado (agujeros, rasgaduras, «las páginas están
  apiladas»).
- **B. Portal de otras dimensiones.** Luminoso, como en la ciencia ficción. Pide cambiar la regla 2.1 de la biblia y
  revisar el límite de destellos y el control de color; se aleja del material del canal.

**Cómo se aplicaría al short 6** («How big is the universe?»): forma de documental abierto (se termina en lo que nadie
sabe: el tamaño total); **una sola cifra**; cada escala es un tramo con su técnica y se pasa de una a otra por el portal;
el telescopio del short 5 es el objeto que abre el primer cruce.

## Qué deja de valer

Nada de lo publicado ni de lo entregado. El paquete del short 5 se queda como está.

**Costo de aplicar el cambio:** 0 créditos. Sí cuesta trabajo de producción: cada técnica y el portal son piezas nuevas
del motor, y hoy producción ya va justa con un video por semana. Lo realista es estrenar **una técnica nueva por video**,
no varias a la vez.

## Lo que no sé

- Si menos números retiene más: no hay ningún video medido sin la cuenta. El short 6 sería la primera prueba, comparado
  con el short 4 y el short 5.
- Cuánto tarda producción en construir cada técnica.
- Los datos del short 4 (publicado el 2026-11-27): no se han leído; Studio pide iniciar sesión.

## Dudas para aclarar con el dueño

1. El portal: de papel (A) o de otras dimensiones (B).
2. Si el short 5, que está en producción con el formato anterior, se deja como está.
3. Si la regla de una cifra por video es un tope fijo o una hipótesis que se mide.
