# Revisión de continuidad v2 (acotada) — piloto TIN-EN-L-001 «Size Comparison of the Universe»

- **Fecha:** 2026-12-06 · **Oficio:** supervisor de continuidad · **Qué se revisó:** final armado, solo lo que cambió desde el NO de la v1.
- **Pieza:** `06_final/tin_en_l_001_size_comparison_of_the_universe_v1.mp4` · sha256 (12) `ae9ed1721c5e` (comprobado con `sha256sum`).
- **Control previo:** `control_previo.json` abierto antes de mirar: `pasa` true, `con_imagen` true, los 8 controles en pasa.

## Veredicto: APROBADO (alcance acotado)

El motivo del NO anterior (Tin cortado en el cierre) está resuelto y ninguno de los 10 cambios trae un defecto que bloquee.

## Los 10 puntos

| # | Tramo | Resultado |
|---|---|---|
| 1 | Cierre, f2372–f2516 | **Bien.** Tan sale por la derecha ≈ f2395 y Tin ≈ f2408, opacos y con sus colores; no vuelven a entrar. Las últimas bolitas de estela salen ≈ f2432. Medido sobre los fotogramas: 0 píxeles distintos del fondo en x ≥ 1700 desde f2444; 0 píxeles fuera del tono en f2480–f2516; el tono de f2485–f2516 es el mismo de f0–f5 (243, 232, 210). medible: ya lo cubre la comprobación 14 |
| 2 | Lápiz de apertura, f6–f16 | **Bien.** Pasa por encima del gancho del rival sin tocarlo (f6–f9 a tamaño completo: queda aire entre el lápiz y el gancho) y baja a la mano de Tan |
| 3 | Hoja que se corre, f6–f17 | **Bien.** Se lee como una hoja que baja por detrás de los tres y descubre el espacio; borde recto, sin salto de luz a ojo. En f6–f8 el rival sobre papel se distingue sin esfuerzo: magenta con filo claro y línea de tinta. Tin y Tan (cuerpo color papel sobre papel) se leen por su contorno oscuro. Cierro la observación del 2,19:1: no se lee como error |
| 4 | Objetos de paso | **Bien.** Telescopio: entra por arriba ≈ f210 y sale por abajo ≈ f298. Descapotable: entra por la izquierda ≈ f296 y sale por la derecha ≈ f342 (mirado en f300–f349). Marte con la camioneta: entra por la derecha ≈ f365 y sale por la izquierda ≈ f440. Sonda: solo vista en la hoja general, cerca del borde superior; no la juzgué fotograma a fotograma. Ninguno nace dentro del cuadro. Ver observación A |
| 5 | Parada 4, f816–f962 | **Bien.** El agarre es de Tan (≈ f876–f896); el rival sale hacia arriba y cae sobre negro, nunca sobre la estrella roja. Tin se queda abajo a la izquierda con el lápiz |
| 6 | Parada 8, toque de Tan f1842 | **Bien.** Se ve el contacto con su chispa entre la mano de Tan y el rival; Tin quieto a la izquierda |
| 7 | Gancho de la parada 8, f1942–f1944 | **Bien.** El rival se lee: magenta lleno con filo claro; los calcos son más oscuros y traslúcidos y no lo tapan. Las líneas del dibujo de Laniakea quedan detrás sin confundirlo |
| 8 | Remate, f2200–f2203 | **Bien.** Son dos cortes: abierto → cerrado en f2200 y cerrado → abierto en f2203. El plano cerrado dura 3 fotogramas (f2200–f2202) y se lee como acento del golpe, no como plano aparte: mismos lados, misma mirada, mismo fondo, solo cambia la escala. No hay salto de posición al volver |
| 9 | Rival bajo el telón, f2311–f2484 | **Bien.** A ojo no se lee como error: el rival queda quieto, pequeño, de pie sobre lo dibujado dentro del campo de galaxias, y se aclara junto con ellas. Tin y Tan, en cambio, no se aclaran. Coincide con «lo dibujado queda atrás» de la orden |
| 10 | Freno de Tin, ≈ f458–f500 | **Bien.** Sin estela sobre la cabeza: gorra, visera y lentes limpios. Las bolitas de f500 son de la estela de Tan |

## Las dos observaciones abiertas de la v1

- **Piernas de Tin sobre la Tierra real, f196–f226: sigue, no bloquea.** A tamaño completo (f190, f200, f210, f222) las piernas se leen por su contorno oscuro sobre tierra y nubes. medible: contraste del cuerpo de Tin contra el globo en ese tramo.
- **Bolitas en la unión f749|f750: no se aprecia salto** fotograma a fotograma en f744–f755; las bolitas se achican de forma continua. La doy por cerrada.

## Observaciones nuevas (no bloquean)

- **A.** El telescopio queda pegado al brazo del rival ≈ f242–f266 (el rival cae justo a su lado). La orden lo pide «lejos». medible: distancia mínima entre un objeto de paso y cualquier personaje.
- **B.** En el cierre, el lápiz lanzado pasa cerca del rival diminuto ≈ f2327–f2330 sin tocarlo ni cruzarlo. medible: distancia mínima lápiz–rival en todo el video.

## Lo que esta revisión no cubre

- Vi fotogramas del render sin tarjetas (`p_full2`) y dos hojas generales del video compuesto; no comprobé que `p_full2` sea el mismo render que entró en la pieza firmada.
- **Texto:** no releí tarjetas ni subtítulos a tamaño completo en esta vuelta (lectura letra por letra hecha en la v1 sobre otra composición; aquí solo el control automático de textos en pasa y la vista general). «Jupiter · 11 times wider» sigue sin «≈» por decisión escrita del Motor.
- Voz, mezcla, música, color medido, miniatura y recortes verticales.
- El resto del video fuera de los tramos listados y el video en movimiento.

## Preguntas fijas (solo lo tocado)

| Pregunta | Respuesta |
|---|---|
| ¿Movimiento antes del segundo 1? | Sí: hoja y lápiz desde f6, atrapada ≈ f16, pase a Tin ≈ f22–f26 |
| ¿Final que empalma con el inicio? | Sí: f2485–f2516 con 0 píxeles fuera del tono de f0–f5 |
| ¿Más de 3 destellos por segundo? | No, según el control de destellos del control previo; no lo volví a medir |
| Las demás | Sin cambio respecto de la v1 o no evaluadas |

**Veredicto general: APROBADO.**

## Vuelta 3 (9c3a2371982e)

2026-12-06 · Pieza recompuesta sin render nuevo · sha256 (12) `9c3a2371982e`, comprobado con `sha256sum`. Cambios declarados: la
tarjeta «Heliopause» entra en f1076 en vez de f1034 (una cifra en `codigo/video.py`, vista con `git diff`) y la línea 11 de
voz rehecha (no es de mi oficio; no la evalué). Mirado: la hoja f1026–f1158 (cada 6) y ocho fotogramas compuestos de otros
tramos (f12, f222, f882, f1242, f1842, f2202, f2406, f2514).

- **Tarjeta y sonda: bien.** La sonda cruza de izquierda a derecha por arriba y ya pasó la esquina cuando entra la tarjeta
  (primera vez visible en f1080; sale entre f1146 y f1152): en f1080 queda negro entre el borde de la tarjeta y la sonda, y
  no se tocan en ningún fotograma de la hoja. La tarjeta no tapa a Tin, a Tan ni al rival. Nada salta en el tramo.
- **Texto leído en la imagen:** «Heliopause / ≈ 19 billion km from the Sun / where Voyager 1 crossed» y «La Voyager 1 la
  cruzó a unos 19 000 millones de kilómetros del Sol.», sin errores; la misma cifra en tarjeta y subtítulo.
- **Resto: es lo aprobado.** Los fotogramas sin tarjeta ni subtítulo (f222, f1842, f2202, f2406, f2514) coinciden con el
  render revisado (0 a 77 píxeles de diferencia a 960×540, ruido de compresión); f12, f882 y f1242 solo difieren por su
  tarjeta y su subtítulo, leídos sin errores. El último fotograma sigue en el tono plano.
- **No cubierto:** la voz nueva; el control previo repetido con el control de voz (estaba corriendo; me apoyo en el de la
  carpeta, en pasa para la imagen, que no cambió); las tarjetas y subtítulos que no caen en los fotogramas listados.
- medible: que ninguna tarjeta se superponga a un objeto de paso ni a un personaje mientras está en pantalla.

**Veredicto de la vuelta 3: APROBADO.**
