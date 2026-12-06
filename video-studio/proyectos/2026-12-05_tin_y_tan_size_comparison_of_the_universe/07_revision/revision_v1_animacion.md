# Revisión de animación v1 — piloto TIN-EN-L-001 «Size Comparison of the Universe»

- **Fecha:** 2026-12-06 · **Oficio:** director de animación (revisión combinada de tres oficios; veredicto propio).
- **Pieza:** `06_final/tin_en_l_001_size_comparison_of_the_universe_v1.mp4` · sha256 (12) `ae9ed1721c5e` (comprobado con `sha256sum`).
- **Control previo:** `control_previo.json` con los 8 controles en pasa. Parto de `revision_v2_continuidad.md`; no repito sus 10 puntos.

## Veredicto: APROBADO

Ninguna actuación se lee como otra cosa ni está fuera de carácter, y el reparto es el de la orden y `JUGADAS.md`.

## Qué miré

Video compuesto completo, un fotograma cada 12 (f0–f2508, 11 hojas), y a detalle sobre el render: apertura f0–f30, despegue f186–f300, parada 4 f816–f962, remate f2196–f2211 fotograma a fotograma, cola f2300–f2516. Medí el alto del rival (píxeles fucsia) en 24 fotogramas.

## Hallazgos

| Tramo | Resultado |
|---|---|
| Apertura f6–f30 | Bien. Tan atrapa el lápiz (≈ f16) y se lo pasa a Tin a la vista (f22–f27); brazo extendido, pose legible |
| Parada 1, f128 y f224 | Bien. Toque de Tan con salto y estela; gancho de Tin con anticipación (carrera f180–f216, agachado f216), contacto con chispa y calcos en f228; pega con la mano libre, el lápiz va en la otra |
| Vuelo 1 → 2, f288–f500 | Bien. Estela de bocanadas que se alarga y se acorta; el rival despedido no la lleva. Tin frena sin estela sobre la cabeza |
| Parada 2, f522 y f622 | Bien. El rival empuja (brazo a Tan, f528), Tan aguanta y lo coloca con chispa (f624) |
| Parada 3, f692 | Bien. Único gancho de las paradas 2 y 3; el rival gira despedido (f708–f720) y se endereza (f732) |
| Parada 4, f862–f900 | Bien. El agarre es de Tan: se acerca, lo sujeta (f876–f896) y lo suelta hacia arriba; el rival gira y cae de pie sobre negro. Tin quieto con el lápiz, no agarra |
| Parada 5, f1160 | Bien. Gancho con salto, calcos y giro del rival (f1176–f1188) |
| Parada 6, f1200–f1379 | Bien. Sin golpe. Tin al borde de la nube con el lápiz mientras los puntos aparecen; el rival crece (alto medido 275 → 281 → 289 → 338 px entre f1100 y f1340) |
| Parada 7, f1476, f1486, f1548 | Bien. Dos toques de Tan que el rival aguanta sin moverse y gancho de Tin que lo despide girando (f1560–f1584). Se cuentan tres |
| Parada 8, f1692–f1842 | Bien. Tan saca y sostiene la lámina, Tin traza; toque de Tan en f1842 (ya visto por continuidad) |
| Parada 9, f1940 | Bien. Gancho con calcos; el rival sale girando y se desinfla (311 px en f1990, 216 en f2030, 205 desde f2100) |
| Remate f2200 | Bien. Anticipación f2196–f2199, contacto con chispa en el plano cerrado f2200–f2202, rival despedido hacia el campo de galaxias con estela de puntos, girando; queda de pie, diminuto y quieto desde ≈ f2244 |
| Salida f2300–f2408 | Bien. Tin pasa el lápiz a Tan (f2304), Tan lo lanza (f2316–f2340, sale arriba a la derecha), los dos arrancan con estela y salen por la derecha, opacos |

## Observaciones (no bloquean)

- **A1. El rival sigue crecido durante las paradas 7 y 8.** Medido: 330–338 px de alto desde f1340 hasta f1930 (base 275). La orden (sección 3, fila 7) dice que al terminar la 7 queda «otra vez de su tamaño» y el prompt (toma 10) dice «sale despedido ya muy pequeño»; la receta pone el desinflado en la parada 9 y la pieza sigue a la receta. No se lee como error, pero los tres documentos no dicen lo mismo: el Motor debe decidir cuál vale y corregir los otros dos. Si decidiera que vale la orden, hay que rehacer fotogramas (≈ f1548–f1944). medible: alto del rival por parada contra la orden.
- **A2. Quietud en el segundo 2.** Entre f54 y f100 (1,5 s) no pasa nada: los tres de pie sobre la Tierra, sin voz ni texto (entre f70 y f90 cambian 1 552 píxeles de 2 millones). Es el tramo donde se decide si el espectador se queda. medible: píxeles que cambian por ventana de 30 f en los primeros 5 s.
- **A3. Poses sostenidas largas.** Tin y el rival repiten la misma pose de pie en f972–f1150 (≈ 6 s, parada 5) y Tan repite la misma pose de planeo en casi todas las paradas. Hay mecido, pero en fotos fijas se ve como una sola pose. Para el siguiente video: una segunda pose de espera por personaje. medible: variación de pose por personaje en ventanas de más de 60 f.
- **A4.** El telescopio pegado al rival (f240–f266) ya está en pendientes (continuidad A); lo confirmo en f240, f252 y f264.

## Lo que esta firma no cubre

- El movimiento real entre fotogramas (no puedo reproducir video): aceleración, mecido, si el plano cerrado de 3 fotogramas del remate se siente como golpe o como parpadeo.
- Sonido, texto, color medido, miniatura y recortes verticales.
- No comprobé que `p_full2` sea el render exacto que entró en la pieza; las hojas compuestas sí salen de la pieza.

## Vuelta 2 (9c3a2371982e) — APROBADO

Pieza `9c3a2371982e` (sha comprobado con `sha256sum`). Único cambio de imagen: la tarjeta `heliopausa` entra en f1076 (`git diff` de `codigo/video.py`: una cifra). Comparé 30 fotogramas compuestos nuevos contra los de la primera vuelta (f30 a f2280): 27 idénticos; solo difieren f1044, f1056 y f1068, que es donde antes estaba la tarjeta. Miré además f30, f702, f1074, f1080, f1950 y f2400 y la hoja f1026–f1158. Los fotogramas del motor son los mismos: la actuación no cambió y vale todo lo dicho arriba, con sus observaciones y sus límites. La línea 11 de voz rehecha no toca la imagen (no la oí; es de sonido).
