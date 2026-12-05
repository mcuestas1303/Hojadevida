# Firmas de los oficios — prueba de empalme sobre imágenes reales del espacio (2026-12-05)

Lo lee `herramientas/puerta_de_presentacion.py`. **No es una pieza terminada:** es una prueba de mecanismo de 7,5 s (224 fotogramas),
muda, sin firma del lápiz, subtítulos, voz ni datos (orden del Motor de contenido: «producir o integrar», motor 9g). Los oficios
aprueban que se le muestre al dueño, no que se publique. Pieza: `06_final/prueba_empalme_espacio.mp4` (no va al repositorio).

| Oficio | Pieza (sha256, 12 primeros) | Veredicto | Informe | Fecha |
|---|---|---|---|---|
| animacion | `90aef2c2682e` | APROBADO | `revision_v2_animacion.md` | 2026-12-05 |
| fotografia | `90aef2c2682e` | APROBADO | `revision_v2_fotografia.md` | 2026-12-05 |
| sonido | `90aef2c2682e` | APROBADO | `revision_v2_sonido.md` | 2026-12-05 |
| edicion | `90aef2c2682e` | APROBADO | `revision_v2_edicion.md` | 2026-12-05 |
| continuidad | `90aef2c2682e` | APROBADO | `revision_v2_continuidad.md` | 2026-12-05 |

**Historia:** la primera versión no pasó continuidad (`revision_v1_continuidad.md`): el rival cruzaba sobre la Tierra, quedaba un
calco fantasma, la camioneta medía ≈ 0,25 cabezas y se veía el recuadro de la imagen del sistema solar; los otros oficios anotaron
un tramo muerto y la galaxia entrando por fundido. Corregido eso, el dueño pidió que la camioneta gire sobre sí («animalo por lo
menos q esté dando vueltas como cualquier objeto en el espacio»). Continuidad volvió a decir NO sobre esa versión por dos
apariciones de un fotograma (camioneta y galaxia). La versión firmada las hace entrar por movimiento desde fuera del cuadro.

**Control automático previo a las firmas** (`herramientas/control_empalme.py`, PASA sobre esta versión): borde de imagen 0 de 255
en las tres paradas, 0 cruces sobre un astro, guiño 37 fotogramas entre 0,6 y 1,2 cabezas, contraste mínimo 4,33:1, ninguna
aparición de golpe (la mayor: 0,19 % del cuadro; tope 0,25 %). Control de destellos: PASA.

**Límites de estas firmas:** todos revisaron hojas de fotogramas, no el video en movimiento, y cada uno vio solo parte de las
hojas. Anotado sin bloquear: el sistema solar se ve tenue (solo se le cortó el punto negro: regla 0.1, no se falsea la imagen);
de ≈ f148 a f169 (0,7 s) el cuadro es casi todo negro (para un video final, acortar a ≈ 0,4 s o adelantar la galaxia); la cabeza
del rival roza el borde superior en f58–f63; el rival es diminuto desde f189.
