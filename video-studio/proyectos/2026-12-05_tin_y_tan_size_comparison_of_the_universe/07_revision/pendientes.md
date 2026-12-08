# Observaciones abiertas del piloto TIN-EN-L-001

Las lee `herramientas/control_previo.py`. Una por línea; «bloquea» frena el siguiente render. Al resolver una se marca `- [x]` con la fecha y cómo.

- [x] 2026-12-06 · Cierre: Tin cortado f2397–f2516 (continuidad v1). Resuelto en el guion; comprobación 14.
- [x] 2026-12-06 · Estela de Tin sobre su cabeza f469–f478. Resuelto: frena sin estela.
- [x] 2026-12-06 · Lápiz sobre la cabeza del rival f6–f10. Resuelto: llega por encima; comprobación 12.
- [x] 2026-12-06 · Tarjeta de Júpiter sin «≈»: el Motor decidió que queda como la fuente.
- [x] 2026-12-06 · Agarre de la parada 4: es de Tan (Motor). Resuelto en el guion.
- [x] 2026-12-06 · Fundido de apertura f6–f14 sin contraste para el rival (control de imagen, render 2). Resuelto: la hoja de papel se corre hacia abajo (f6–f17) en vez de fundirse (un fundido de 1 fotograma daba salto de luz); comprobación 17 y control de destellos; se rehicieron solo f6–f17 (el render es reproducible: f5 y f18 en adelante salieron idénticos).
- [x] 2026-12-06 · «Aparición» en f2203: es el corte de cámara del remate. El control de imagen ahora exime los cortes de cámara; continuidad lo mira a ojo.
- [x] 2026-12-06 · Gancho de la parada 8, f1942–f1944: daba 2,64–2,94:1 porque la medida contaba el filo suavizado del rival como fondo; corregida la medida, da 3,12:1. Continuidad lo mira igual.
- [x] 2026-12-06 · Apertura f6–f8: el rival está sobre el papel (antes de que la hoja baje) con 2,19:1 durante 3 fotogramas; lo separa la línea de tinta (Motor, 2026-12-05). Continuidad v2 lo miró a ojo: se distingue, no se lee como error.
- [x] 2026-12-06 · Cierre f2311–f2484: el rival, lejos y pequeño, se va con las galaxias bajo el telón de papel. Continuidad v2 lo miró a ojo: se lee como diseño, no como error.
- [ ] Tin pega el gancho de f196–f226 con las piernas sobre el globo real de la Tierra: falta medir el contraste de ese tramo (continuidad v1, observación 6). Continuidad v2: sigue, a ojo se lee por el contorno; no frena.
- [x] 2026-12-06 · Unión f749|f750: tres bolitas de la estela de Tin cambian de sitio (continuidad v1, observación 7; menor). Continuidad v2: no se aprecia salto en f744–f755.
- [ ] Telescopio pegado al brazo del rival ≈ f242–f266; la orden lo pide «lejos». Medible: distancia mínima entre objeto de paso y personaje (continuidad v2, observación A; menor).
- [ ] Cierre ≈ f2327–f2330: el lápiz lanzado pasa cerca del rival diminuto sin tocarlo. Medible: distancia mínima lápiz–rival (continuidad v2, observación B; menor).
- [ ] Texto de tarjetas y subtítulos de la pieza ae9ed1721c5e: continuidad v2 no lo releyó a tamaño completo (la lectura letra por letra es de la v1, sobre la composición anterior); queda por confirmar que el texto no cambió.
- [x] 2026-12-06 · Resuelto en la pieza 9c3a2371982e (la tarjeta entra en f1076; edición, vuelta 2). Era **bloquea** · Tarjeta «Heliopause» tapa la mitad superior de la sonda Voyager en f1036–f1070 (edición v1). Arreglo en edición: la tarjeta entra en f1076; se recompone y cambia el sha. Medible: caja de cada tarjeta contra objetos de paso e ilustraciones del dato.
- [x] 2026-12-06 · Texto de tarjetas y subtítulos de la pieza ae9ed1721c5e: edición v1 lo leyó letra por letra a 960 px (10 tarjetas, portada y 22 subtítulos): sin errores.
- [x] 2026-12-06 · Resuelto por el Motor: vale la receta (sigue crecido en la 7 y la 8 y vuelve a su tamaño con el gancho de la 9; orden enmendada, commit 6b50702). Era: El rival sigue crecido en las paradas 7 y 8 (330–338 px de alto en f1340–f1930; base 275): la orden (fila 7) dice «otra vez de su tamaño», el prompt «ya muy pequeño» y la receta lo desinfla en la 9. El Motor decide cuál vale y corrige los otros (animación v1, A1). Medible: alto del rival por parada.
- [ ] f54–f100: 1,5 s sin voz, texto ni acción justo después del gancho (animación v1, A2; edición v1, E2). Medible: píxeles que cambian por ventana de 30 f en los primeros 5 s.
- [ ] Poses de espera repetidas (Tin y el rival iguales en f972–f1150; Tan siempre en el mismo planeo): falta una segunda pose de espera por personaje (animación v1, A3).
- [ ] Piernas de Tin sobre la Tierra real f194–f226: medido a mano, mediana 3,35:1 a 4,27:1 y 28–44 % del contorno bajo 3:1; se lee por el contorno. Falta que lo mida la herramienta sobre imagen real (fotografía v1, F3).
- [ ] La dirección 3b declara un solo acento (fucsia) y las tarjetas llevan cian de la paleta B: escribirlo en 3b (fotografía v1, F1).
- [ ] Fondo real del sistema solar casi negro en f948–f1210: puede no verse en un celular. Medible: luminancia media de cada fondo integrado (fotografía v1, F2).
- [ ] Miniatura: es el fotograma 30 con el subtítulo en español quemado y el título chico; decidir una miniatura propia antes de publicar (edición v1, E1).
- [ ] f1950: los pies del rival despedido bajo el borde de la tarjeta «Laniakea» (edición v1, E3; menor).
- [ ] Tarjeta «The Sun» entra en f694 y el Sol en ≈ f716 (edición v1, E4; menor).
- [ ] `revisar_texto.py codigo/video.py --idioma en` lee 0 textos: no revisa las tarjetas (edición v1, E5).
- [ ] Tarjeta de Laniakea: el Motor decidió (2026-12-06) que diga «about 500 million light-years across». Se corrige en la próxima pasada que toque tarjetas y antes de la entrega al Manager (cambia el sha: vuelta corta de firmas). La voz no lleva la cifra: bien.
- [ ] `revisar_color.py --help` falla en la consola de Windows por codificación (cp1252); el color de la pieza no quedó medido con la herramienta (fotografía v1).
- [x] 2026-12-06 · resuelto (línea rehecha; sonido v2: revision_v2_sonido.md) · bloquea · Sonido v1: «Oort» (línea 11, f1200–f1264) se oye «Oot» en la voz sola y en la mezcla (Whisper local). Rehacer solo esa línea con Kokoro (0 créditos, escritura fonética «ort» para la síntesis) y remezclar, o que una persona escuche `05_audio/voz_11_tin.wav` y confirme (sonido, revision_v1_sonido.md).
- [ ] Sonido v1: cinco golpes dentro de una línea de voz (f521, f691, f877, f1939 y sus despegues) quedan a −30 dBFS, 17 dB bajo los demás; puede no sentirse el contacto. Decide una escucha (sonido, observación 1).
- [ ] Sonido v1: el soplo de los vuelos (f290–f510, f2346–f2454) está a ≈ −49 dBFS, ≈ 20 dB bajo la música; puede no oírse. Decide una escucha (sonido, observación 2).
- [ ] Sonido v1: cierre con cero digital de f2454 a f2517 (2,1 s); se mide en la curva f2310–f2517 (sonido, observación 5).
- [ ] Sonido v1: firma del lápiz al cierre, whoosh f2318; comprobar contra la imagen en qué fotograma sale el lápiz de la mano de Tan (sonido, observación 4).

## Versión 2 (2026-12-08)

- [x] bloquea · Antes del render largo: render corto del tramo 10 con su fondo real y sus láminas, y sobre él `control_de_destellos.py` y `control_empalme.py`; resultado al Motor. La prueba del cruce fue sobre el negro del espacio y sin láminas. (Motor, 2026-12-08) Hecho el 2026-12-08: destellos y empalme PASA en la segunda pasada (doblez de 26 fotogramas; moneda por delante de la hoja); cambios bruscos en el tope (3 de 3), se mide otra vez en seco con la pieza.
- [x] bloquea · Visto bueno del Creador de personajes a la técnica «trazo de cuaderno» de Tin, Tan y el rival después del cruce. (Producción, 2026-12-08) El cuerpo ya pasó; sus tres condiciones (cabezas de la hoja clara, bufanda, rival en tinta) están en el motor y en la partitura; falta que cierre con los fotogramas nuevos. Cerrado: el Creador dio PASA de identidad en imagen fija y su único arreglo (huecos del rival en el color de la hoja) quedó en el motor; en movimiento se mira en la prueba corta del tramo 10.
- [ ] Tramo 13 (sujeto a 15 % del alto): animación y fotografía miran en su firma si la doble línea se lee; si no, se sube el tamaño o se engrosa el trazo, no se quita la técnica. (Motor, 2026-12-08)

