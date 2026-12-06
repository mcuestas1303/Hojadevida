# Firmas de los oficios — prueba del bloque A del piloto del universo (2026-12-05)

Lo lee `herramientas/puerta_de_presentacion.py`. **No es una pieza terminada ni se presenta como tal:** es una prueba de mecanismo de
≈ 10 s (312 fotogramas, 16:9), muda. Por el plan de firmas del Motor, en los bloques A, C, D y E firma solo continuidad; animación,
fotografía, sonido y edición firman una vez sobre el piloto armado, salvo el oficio al que un bloque le estrena un mecanismo.
Con menos de cinco firmas la puerta no pasa: así debe ser. Pieza: `06_final/prueba_bloque_a_lado_a_lado.mp4` (no va al repositorio).

| Oficio | Pieza (sha256, 12 primeros) | Veredicto | Informe | Fecha |
|---|---|---|---|---|
| continuidad | `e8f8c02366ea` | APROBADO | `revision_v2_continuidad.md` | 2026-12-05 |
| fotografia | `e8f8c02366ea` | APROBADO | `revision_v2_fotografia.md` | 2026-12-05 |

**Historia:** continuidad dijo NO a la primera versión (`revision_v1_continuidad.md`, sha `6052a273cad5`): el empuje se leía golpe a
la cara y el rival recibía el gancho doblado. La segunda cambia el empuje y el toque (`toque` en `jugadas2.js`) y suma la
comprobación 11 a `control_de_personajes.py`.

**Controles automáticos previos** (PASAN): `control_de_personajes.py`, once comprobaciones (empuja f24: mano a 10 px; coloca f136: mano
a 12 px; gancho f228: mano a 8 px); control de destellos.

**Límites:** se revisaron hojas de fotogramas, no el video en movimiento. Nueve observaciones no bloqueantes en el informe.

**Fotografía** firmó aquí porque el bloque estrena real ↔ dibujado y `transforma`. Vio las hojas 00, 01, 04, 06 y 07 y el comparativo
de la estela; **no vio f80–f159 ni f200–f239** (lo tomó del informe de continuidad) ni fotogramas a tamaño nativo. Anotó para el
piloto: la regla «2 neutros + 1 acento» no se cumple al pie de la letra al final (fucsia del rival y amarillo del Sol compiten: hay
que elegir un acento y atenuar el otro), Júpiter le gana en brillo a los personajes, personajes chicos para teléfono (plano más
cerca en los momentos clave), Tierra final de ≈ 5 px. Estela: recomienda color papel algo traslúcido, porque el azul pizarra es el
tono de la Tierra dibujada; la elección es del dueño.
