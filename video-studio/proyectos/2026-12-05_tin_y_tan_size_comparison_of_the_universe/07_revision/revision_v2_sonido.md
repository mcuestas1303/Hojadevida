# Revisión de sonido v2 (acotada a la línea 11) — TIN-EN-L-001

- **Fecha:** 2026-12-06 · **Oficio:** diseñador de sonido · **Gasto:** 0 créditos (solo medición).
- **Pieza:** `06_final/tin_en_l_001_size_comparison_of_the_universe_v1.mp4` · sha256 (12) `9c3a2371982e`, comprobado con `sha256sum`.
- **Motivo:** la v1 pedía cambios por «Oort» (se oía «Oot»). El dueño escuchó la línea 11 anterior y pidió rehacerla; se rehízo con Kokoro local.

## Veredicto: APROBADO (alcance acotado)

| Punto | Medida | Estado |
|---|---|---|
| Audio del mp4 = mezcla nueva | AAC 48 kHz, 83,900 s, 2517 f; diferencia contra `mezcla_final.wav` −58,8 dB, sin desfase | pasa |
| Sonoridad y pico (en el mp4) | −14,5 LUFS (meta −14 ±1); pico real ≤ −1,8 dBTP (medido en la mezcla; sin cambio) | pasa |
| Línea 11 en la voz sola | `revisar_voz.py`: «The Oort cloud predicted far beyond.» COINCIDE, 6 palabras, 0 diferencias | pasa |
| Línea 11 en la mezcla | por tramos (40,0–42,1 s): «The Oort cloud predicted far beyond.»; la 12 «Nobody has seen it.» a continuación | pasa |
| Bordes de la línea 11 | primera muestra 0; entra desde −47 dBFS (0–10 ms) a −31 (10–20 ms): sin clic; termina en cero digital tras decaer; silencio interno máx. 80 ms; nivel activo −20,2 dBFS (v1: −20 a −21,5) | pasa |
| Pisa con la 12 | línea 11 f1200–f1264 (archivo termina ≈ f1262), la 12 empieza en f1290; 26 f de hueco | pasa |
| Nada más cambió | misma duración (4 027 200 muestras); comparado con el audio del mp4 anterior, la diferencia grande está solo en 40,0–42,1 s (f1200–f1264). Fuera de ahí quedan restos de −50 a −80 dB bajo la señal (recodificación AAC) y, en 76,2–76,5 s, un desfase de 1 muestra de la voz de la línea 22 con residuo de −44 dB; no audible | pasa |

## No cubre

Nadie ha oído la pieza nueva; yo tampoco. El reconocedor confirma que «Oort» ya se reconoce, no que suene natural. El oído humano sobre la línea 11 nueva sigue siendo del dueño si quiere confirmarlo. Las observaciones no bloqueantes de `revision_v1_sonido.md` siguen abiertas y no cambian (golpes a −30 dBFS bajo voz, soplo bajo, cero digital final). No revisé la tarjeta «Heliopause» en f1076 (edición).
