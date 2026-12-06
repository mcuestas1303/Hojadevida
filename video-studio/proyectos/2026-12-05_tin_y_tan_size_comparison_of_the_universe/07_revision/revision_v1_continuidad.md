# Revisión de continuidad — piloto armado TIN-EN-L-001 «Size Comparison of the Universe», v1

- **Fecha:** 2026-12-06 · **Oficio:** supervisor de continuidad · **Qué se revisó:** final armado (video con tarjetas y subtítulos).
- **Pieza:** `06_final/tin_en_l_001_size_comparison_of_the_universe_v1.mp4` · sha256 (12) `e6a01b517571` (comprobado con `sha256sum`).
- 16:9, 2517 fotogramas a 30 fps (83,9 s), 0 créditos.

## Veredicto: NO

Un hallazgo bloquea (el cierre). No firmo en `firmas.md`. Todo lo demás que se pidió juzgar está bien o queda como
observación. El arreglo es de código (0 créditos): rehacer solo la cola (≈ f2372–f2516) y volver a componer; la pieza
cambia de sha, así que se firma sobre la nueva.

## Hallazgos

| # | Fotogramas | Qué se ve | Contra qué | Gravedad |
|---|---|---|---|---|
| 1 | **f2397–f2516** (120 f, ≈ 4 s; incluye los 32 f del tono plano, f2485–f2516) | **Tin no termina de salir.** Queda cortado por el borde derecho hasta el último fotograma: el brazo de atrás y una tajada de la cabeza (naranja, gorra y contorno) en x 1783–1919, y 558–661. No está quieto: **vuelve a entrar** (celdas fuera según `eventos.json`: 93 de 109 en f2405, 71 en f2485, 60 en f2509). El último fotograma tiene ≈ 3 300 píxeles que no son del tono plano; f0–f5 tienen 0. Tan sí sale entera (f2392). Está igual en el render del motor sin tarjetas (`p_full`), o sea que viene del guion, no de la composición | Orden, sección 4: el cuadro se llena del **mismo tono plano de la apertura**, «sin centro, sin punto»; Tin y Tan «salen por su propio vuelo o quedan chicos». Empalme del final con el inicio. Personaje cortado por el borde y casi sin cambio durante 4 s. La prueba del bloque C se aprobó justamente con «tono plano f306–f335 sin restos» | **Bloquea** |
| 2 | f469–f478 (10 f) | Al frenar antes de la parada 2, las bolitas de la estela de Tin lo alcanzan y le pasan **por delante de la cabeza**: tapan la gorra, la visera (del mismo color papel) y los lentes | Objeto que se funde con el personaje; rasgos de identidad tapados. No hay voz ni tarjeta en ese tramo | Observación (se corrige en la misma vuelta, 0 créditos: estela por detrás de la cabeza o cortada al frenar) |
| 3 | f6–f10 | El lápiz que regresa entra **por delante de la cabeza del rival** (cuatro fotogramas encima del garabato) antes de llegar a la mano de Tan en f16 | `FIRMA_LAPIZ_BUMERAN.md` 4.4: «el lápiz no atraviesa al rival ni lo toca»; el lápiz es herramienta, nunca arma. Producción ya lo tenía anotado como pendiente («llega desde el lado del rival») | Observación (misma vuelta si se toca la apertura; si no, queda anotado) |
| 4 | f596–f656 | Tarjeta «Jupiter · 11 times wider than Earth» sin «≈», mientras la del Sol sí lo lleva («≈ 109»). 11 es redondeo de un valor con decimales | Regla de cifras («≈» en todo número aproximado). La frase es la literal de la fuente en la orden y viene de la receta | Observación con decisión pendiente: la resuelve por escrito el Generador (dejarla literal o «≈ 11»). No la cambio yo |
| 5 | f878 | El agarre de la parada 4 lo hace **Tin** con la mano libre. La receta dice eso; la tabla de la orden (fila 4) y `personajes/JUGADAS.md` dicen que el agarre es de Tan | Tres documentos que no dicen lo mismo | Observación: que el Motor deje escrito cuál manda. En pantalla se lee bien y el lápiz sigue en la otra mano |
| 6 | f196–f226 | Tin baja y pega el gancho con las piernas **sobre el globo real de la Tierra** (nubes claras). Se distingue por el contorno oscuro | Dirección, sección 3: personajes sobre negro o zona medida, nunca sobre la parte clara de una imagen integrada | Observación (no vi una medida de contraste de ese tramo) |
| 7 | f749\|f750 | En la unión, tres bolitas de la estela de Tin cambian de sitio de un fotograma al otro. Posición, mirada y lado no saltan | Unión entre bloques | Observación menor |

## Lo que está bien (visto)

- **Identidad de Tin y Tan**, de f6 a su salida: cabeza naranja con gorra marrón, visera y lentes; cabeza verde azulado con
  rodete, y bufanda mostaza; mismos tamaños entre sí; cuerpo color papel con contorno (paleta B). Lápiz amarillo siempre en
  la mano de delante de Tin entre f26 y f2303; los ganchos (f224, f692, f1160, f1548, f1940) y el remate (f2200) pegan con
  la otra mano.
- **Rival:** mismo muñeco magenta de garabato con gancho arriba de principio a fin; crece en la parada 6, se achica desde
  la 9 y tras el remate queda diminuto dentro del campo dibujado, sin borrarse (f2220–f2480). Nunca remata.
- **Estelas:** color papel en todos los vuelos de Tin y Tan; ninguna en el rival despedido (solo el calco de 3–4 f del golpe).
- **Lado y mirada:** Tan arriba a la izquierda, Tin abajo al centro, rival a la derecha y el objeto de cada parada a la
  derecha, en todo el video. Uniones 1379\|1380, 1979\|1980 y 2039\|2040 sin salto visible; 749\|750, solo el hallazgo 7.
- **Firma de entrada:** tono plano f0–f5 (0 píxeles distintos), lápiz en el aire desde f6, Tan lo atrapa en f16 y se lo pasa
  a Tin a la vista en f22–f25; portada «Size Comparison / of the Universe» f7–f54; pregunta en el primer segundo.
- **Firma de salida:** Tin se lo pasa a Tan (f2304–f2307), Tan lo lanza y el lápiz sale del cuadro por arriba a la derecha
  (≈ f2340), antes de la rampa a papel.
- **(a) Tarjeta de la Vía Láctea (f1580–f1676): no pisa al rival.** El gancho de la cabeza del rival queda por debajo del
  borde inferior de la tarjeta en f1580, f1584, f1590, f1600, f1640; el aire es poco (unas decenas de píxeles) pero hay.
- **(b) Marte (f376–f472):** Tin pasa **por encima**, nunca por delante; entre su cabeza y el disco queda negro y la
  camioneta. El óxido (≈ 178, 107, 81, con casquete y manchas, casi el doble de ancho que la cabeza) no se confunde con el
  naranja de Tin (≈ 223, 123, 49). Marte sale antes de que Tin baje.
- **Texto, leído letra por letra en la imagen:** las 10 tarjetas y las 22 líneas de subtítulos en español, sin errores de
  ortografía, tildes ni mayúsculas (Tierra, Júpiter, Sol, Voyager 1, Nube de Oort, Vía Láctea, Andrómeda, Grupo Local,
  Laniakea). Cifras iguales en tarjeta y subtítulo: «≈ 109» / «unas 109»; «≈ 19 billion km» / «unos 19 000 millones de
  kilómetros»; «more than 100,000» / «más de 100 000». La aproximación en palabras en el subtítulo sigue el uso de los
  shorts anteriores («Casi 12»). Etiquetas presentes: «illustration», «predicted · never observed», «ESO, Nov 21, 2024»,
  «as mapped in 2014», «NASA says about 92», «where Voyager 1 crossed».
- **Línea editorial y elenco:** solo Tin, Tan y el rival; ninguna persona, marca, logotipo ni texto ajeno. Los tres objetos
  de paso (telescopio f196–f268, descapotable f292–f340, camioneta sobre Marte f376–f472) van sin rótulo y en planos distintos.
- La voz no afirma borde, infinito ni «afuera» en ningún subtítulo; la frase final es «desde la Tierra».

## Preguntas fijas

| Pregunta | Respuesta |
|---|---|
| ¿Movimiento antes del segundo 1? | Sí: lápiz en vuelo desde f6, atrapada en f16. No hay corte: es un solo vuelo continuo, por dirección |
| ¿Plano héroe cerca de la mitad? | Sí: Nube de Oort trazada a puntos, f1204–f1370 |
| ¿Picos y respiros? | Sí: ocho momentos de golpe y la parada 6 sin golpe |
| ¿Final que empalma con el inicio? | **No**: el último fotograma lleva el resto de Tin (hallazgo 1) |
| ¿Cada corte con su sonido? | No evaluado |
| ¿Algo genérico? | No |
| ¿Más de 3 destellos por segundo? | No, según `medidas_composicion.json` (1 cambio brusco, f7). No lo volví a medir |
| ¿Todo con licencia? | No evaluado (no abrí `licencias.md`) |

## Qué miré

Las 2 hojas de `analisis_v1`; 2517 fotogramas del mp4 reducidos a 960 px, en hojas cada 3 a 13 fotogramas de todo el video;
fotograma a fotograma en f468–f479 y en las cuatro uniones (3 antes y 3 después); recortes a resolución completa de la
apertura (f6–f28), el gancho de f224, Marte, la tarjeta de la Vía Láctea, el borde derecho del cierre, las 10 tarjetas y un
fotograma de cada subtítulo. `eventos.json` del render y el guion solo para confirmar lo visto.

## No evaluado (no se da por bueno)

- Voz, timbre, pronunciación, sincronía de voz y golpes, música, el silencio de f2194–f2199 y la mezcla.
- Relectura de las fuentes de cada cifra.
- `revisar_texto.py`, `revisar_color.py` y contraste: no los corrí. `control_de_forma.py` no figura entre los controles
  pasados sobre este render; el hallazgo 1 es de los que ese control mide.
- Duración exacta del plano final (≈ 207 f) y razón de tamaño entre paradas.
- El pase de mano a mano de f2304–f2307 lo vi solo en tamaño reducido; la medida del salto la tomo del motor.
- Miniatura, los cuatro recortes verticales y su control «se entiende solo».
- El video en movimiento: todo esto son fotogramas.

## Para la segunda vuelta

1. Que Tin salga entero por su vuelo antes del tono plano y que f2485–f2516 queden con 0 píxeles fuera del tono.
2. Estela de Tin por detrás de la cabeza en f469–f478.
3. Respuesta escrita a los hallazgos 4 y 5.
4. Aviso al dueño del control: `control_de_personajes.py` dio por bueno «nadie cortado por el borde» con Tin cortado 120
   fotogramas, porque la salida declarada no tiene fin. Conviene que exija que quien sale quede 100 % fuera.

La segunda revisión se acota a lo tocado (cola desde f2372, f460–f500 y lo que cambie de texto) más las uniones.

**Veredicto general: CAMBIOS (NO).**
