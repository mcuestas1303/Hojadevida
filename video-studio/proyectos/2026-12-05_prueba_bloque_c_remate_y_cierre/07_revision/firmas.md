# Firmas de los oficios — prueba del bloque C del piloto del universo (2026-12-05)

Lo lee `herramientas/puerta_de_presentacion.py`. **No es una pieza terminada ni se presenta como tal:** prueba de mecanismo de ≈ 11 s
(336 fotogramas, 16:9), muda. Por el plan de firmas del Motor aquí firma solo continuidad; los otros cuatro oficios firman sobre el
piloto armado. Pieza: `06_final/prueba_bloque_c_remate_y_cierre.mp4` (no va al repositorio).

| Oficio | Pieza (sha256, 12 primeros) | Veredicto | Informe | Fecha |
|---|---|---|---|---|
| continuidad | `5e8b0f3629a4` | APROBADO | `revision_v2_continuidad.md` | 2026-12-05 |

**Historia:** NO a la primera (`revision_v1_continuidad.md`, sha `c67ceacebb06`): el rival giraba y saltaba al quedar en reposo y
quedaban restos de estela sobre el tono plano final. Segundo intento autorizado por el Motor, con revisión acotada a lo tocado.

**Controles automáticos previos** (PASAN): `control_de_personajes.py`, trece comprobaciones; control de forma (tono plano f0–f5 y
f306–f335 sin restos, 1 remate, 3 planos); destellos.

**Límites:** se revisaron hojas y fotogramas, no el video en movimiento; la segunda vuelta no abrió la última hoja (f320–f335), solo
la midió.
