# Dirección del video — Tin & Tan, piloto largo: «Size Comparison of the Universe»

Dirección corta, a propósito: en el piloto se mide cuánto cuesta el paquete (`costos/sistematizacion.md` dice que la
dirección era el paso más caro del Generador). Lo que antes se repetía aquí vive ahora en un solo sitio:

| Qué | Dónde está |
|---|---|
| Guion, tarjetas, bloques, guiños, piezas y recortes (ejecutable) | `../receta.json` |
| Tomas en prosa, estilo, texto en pantalla, restricciones | `prompt.md` |
| Dato → jugada → consecuencia, apertura y cierre | `comercial/2026-12-05_orden_piloto_universo.md`, secciones 3 y 4 |
| Emoción por elemento | `perfil_emocional.md` |
| Objetivos y rúbrica | `ficha_tecnica.md` |
| Coreografía por fotograma y sonido | Producción (campos `accion` y `sonido` de la receta) |

## 1. Objetivo y público — director-creativo

Entrar al Programa de socios lo antes posible (dueño, 2026-11-23). El piloto prueba el segundo peldaño: un largo 16:9
que suma horas y cuatro recortes verticales que suman vistas y suscriptores y remiten al largo. Público: el que mide
la API (mayoría hombres de 25 a 44 años; EE. UU. primero). No hay largo medido: este es la línea de base.

## 2. Emoción, arco y gancho — director-creativo

Curiosidad (pregunta en el primer segundo) → asombro que crece por escala (cada parada vuelve punto a la anterior) →
tensión en la parada 6 (lo que nadie ha visto; el rival crece) → descarga en el combo de la 7 → vértigo tranquilo y
silencio (la luz más antigua; el cuadro vuelve al tono del principio).

Reglas del guion, que no se mueven:

1. Tan pregunta en cinco palabras o menos; Tin responde en doce o menos. 22 líneas, 129 palabras.
2. Tres cifras dichas (líneas 6, 10 y 15), una por bloque y ninguna en el último. Lo demás, en tarjeta.
3. «Wider», nunca «bigger», para la estrella; «from the Sun» para la heliopausa; nunca «this is» sobre la ilustración
   de la Vía Láctea; «mapped in 2014» para Laniakea; «from Earth» en la frase final.
4. La línea 14 («Count the hits.») es de construcción: es la primera que se quita si la voz no cabe.
5. El universo del canal se muestra, no se narra: ninguna línea explica la apertura ni el cierre.

## 3. Cámara y luz — director-de-fotografia

16:9 a todo lo ancho: los vuelos largos cruzan el cuadro. Razón de tamaño en pantalla entre paradas de 6 a 8 como
mucho: la cifra real la dan la voz o la tarjeta, no la geometría. Personajes siempre sobre negro o sobre zona medida,
nunca sobre la parte clara de una imagen integrada. Sin destello de lente ni brillo sobre los personajes. Nunca blanco
puro a cuadro completo; como mucho 3 destellos por segundo.

## 3b. Color con intención — director-de-fotografia (valida director-creativo)

Dos neutros y un acento: negro del espacio y tinta clara `#F3E9D2` (personajes, tarjetas, y el tono plano que abre y
cierra); acento único fucsia `#FF2BD6` (el rival: lo único que no pertenece al lugar, por eso se sigue con el ojo).
Las imágenes integradas traen su propio color y por eso van reducidas, a medio cuadro o de inserto: el acento no
compite. La Nube de Oort va en tinta y a puntos, nunca fucsia: es hipótesis, no rival. Se mide con `revisar_color.py`
sobre el render; el contraste del rival sobre cada fondo integrado lo mide Producción (decide si la parada 10 se
integra o se produce).

## 4. Actuación y coreografía — director-de-animacion

Canon de `personajes/JUGADAS.md`: Tan abre y coloca; Tin cierra con la mano libre; el rival estorba (empuja en la 2,
aguanta en la 4, crece en la 6) y nunca remata; un solo remate, en la 10. Ocho momentos de golpe; en la 6 no hay.
Estados al empezar y terminar cada bloque: en la receta. Poses de vuelo y las tres acciones nuevas del rival: hoja del
Creador (`canales/nostalgia-tin-y-tan/pruebas/2026-12-05_piloto_universo_creador/`). El lápiz: Tan lo atrapa y se lo
pasa a Tin a la vista (apertura); Tin lo lleva en vuelo y traza con él (parada 6); en cada frontera de corte hace el
relevo por el aire (sección 9); desde la llamada lo lleva Tan, que lo lanza en el cierre.

## 5. Sonido — disenador-de-sonido

De Producción. Pedidos del guion: ninguna música ni efecto tapa una cifra dicha; silencio de voz desde el final de la
línea 22; el plano final no lleva golpe ni subida.

## 6. Montaje y salida — editor-de-video

Un solo vuelo continuo; recortes según `recortes` de la receta. Cada recorte empieza en su primer fotograma con
movimiento y con la pregunta de su primera línea en el primer segundo; los recortes 1 a 3 terminan en impacto o en
pregunta abierta, el 4 termina con el cierre del largo.

## 7. Entorno, ruta de producción y presupuesto — jefe-de-produccion

Código, 0 créditos; piezas que se producen o se integran: tabla `piezas` de la receta; licencias en `../licencias.md`.

## 8. Publicación y medición — director-creativo

`../publicacion.md`. Se mide: retención y porcentaje visto del largo (primera línea de base), tráfico del largo que
llega desde los recortes, suscriptores por pieza, y retención de cada recorte contra el short 4.

## 9. Firma del lápiz, portada y control «se entiende solo»

Firma: completa en el largo (apertura y cierre). En los recortes va «dentro de la acción» (`FIRMA_LAPIZ_BUMERAN.md`
4.4; dueño, 2026-12-05): relevo del lápiz por el aire en cada frontera de corte, sin toma añadida (`firma_en_recortes`
de la receta). Portada: dos renglones, «Size Comparison» / «of the Universe». Control: cada recorte
se mira sin el resto; lo firma continuidad.

## 10. Sin resolver (con de quién depende)

| Qué | De quién depende |
|---|---|
| Medidas del relevo del lápiz en las fronteras de corte | Creador con Producción; se anotan en `FIRMA_LAPIZ_BUMERAN.md` 4.4 |
| Parada 10: integrar o producir | Producción, con la medida de contraste |
| Línea de crédito exacta de cada imagen integrada | Creador, al descargar cada recurso |
| Publicar y cuándo | El dueño; lo ejecuta el Manager |
