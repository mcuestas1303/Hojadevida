# Revisión de sonido v4 · TIN-EN-L-001 «Size Comparison of the Universe» · pieza armada por partes

- **Pieza:** `06_final/tin_en_l_001_size_comparison_of_the_universe_v2.mp4` · sha256 `2fe6e91d2bd3…` (comprobado) · 88,4 s, 2652 f a 30 f/s
- **Fecha:** 2026-12-09 · **Revisa:** diseñador de sonido · 0 créditos; el audio se extrajo a la carpeta temporal, no se regeneró ni se remezcló nada
- **Veredicto: APROBADO con observaciones.** Sin recorte, sin desincronía > 3 f, −14,2 LUFS, −1,9 dBTP, separación 13,2–18,1 LU.
- **Alcance:** medí el audio del mp4 y las pistas de `05_audio/`. **No escuché nada** (nadie ha oído esta pieza).

## 1. Audio del mp4
| Medida | Resultado | Tope | Estado |
|---|---|---|---|
| Formato | AAC mono, 48 kHz, 88,400 s | — | pasa |
| Sonoridad integrada | −14,2 LUFS (LRA 5,9) | −14 ±1 | pasa |
| Pico real | −1,9 dBTP (pico de muestra −3,3 dBFS), 0 muestras > 0,999 | ≤ −1 | pasa |
| mp4 contra `mezcla_final.wav` (13:23 de hoy) | retardo 0, correlación 0,99995 | misma mezcla | pasa: el audio del mp4 es el de la mezcla nueva |
| Cero digital | única racha 66,686–67,063 s = f2000,6–f2011,9 (0,377 s): el silencio escrito f2000–f2012 | solo el escrito | pasa |
| Sonidos dentro de f2000–f2012 | ninguno (pistas y mezcla a 0,0) | ninguno | pasa; el remate entra en f2012 |
| Sonido callado | 1 ventana de 20 ms de 4420 (0,02 %), la del último instante | ≤ 5 % y ≤ 1,5 s | pasa |
| Cola | −38 → −65 dBFS en los últimos 200 ms; salto máximo entre muestras 0,001; sin cero seco | sin clic | pasa |

## 2. Eventos contra `render_v2c/eventos.json`
Los 27 eventos son idénticos (nombre y fotograma) a los de `render_v2b` y a los de `medida_en_seco.json`. Cada uno tiene su sonido en su fotograma en `medidas_audio.json` y el pico del transitorio en la pista de efectos cae a +0,04…+0,07 f de él (golpes, empuje, choque), +0,5 f (onda, golpe doble: es su segundo golpe) y +3,2…+3,8 f para los silbidos y la firma que suben de a poco (arrancan en su fotograma; el máximo llega después, como se diseñó). El mp4 y la mezcla están alineados a 0 muestras, así que el desfase de la pista es el del video. Las excepciones son las ya conocidas: `golpe_grave` f2011 y `remate` f2014 suenan con un solo remate en f2012 (+1 f y −2 f; bajo el tope de 3 f). Que el contacto visible esté en f2011–f2012 o en f2014 lo decide quien mire esos fotogramas. Nombres que no coinciden y vienen de la partitura: empuje 867 → golpe_grave, despegue 990 → caida.

## 3. Fuego (llamas en f686 y f772)
- `medidas_audio.json` trae `fuego_crece` en **f686 y f772** (en el seco estaban en f693 y f797): ya entran con las llamas. En la pista de efectos el fuego sube desde el fotograma 686 (−42 dBFS en f687, −32 en f691) y desde f772 (−45 en f773, −37 en f775): sin retraso.
- Nivel contra la voz, medido en el mp4: el pico del fuego queda **9,0 dB bajo el rms de la voz en f686** (−19,8 frente a −10,8 dBFS) y **12,8 dB en f772** (−22,9 frente a −10,1). El «−8 dB» que declara `medidas_audio.json` es la cifra de diseño; en f686 se confirma (−9,0), en f772 queda ≈ 5 dB más bajo (−12,8). En rms de 0,5 s son −21 y −26 dB bajo la voz, y contra la música −2 y −4 dB (f686) y +9 dB (f772): el de f686 es discreto, el de f772 casi no se distingue de la percusión. Nunca tapa la voz. Si se oye o no como fuego lo dice el oído.

## 4. Separación voz/música y volumen por tramo
Separación (`medidas_audio.json`): T1 17,8 · T2 17,3 · T3 16,6 · T4 18,0 · T5 16,2 · T6 18,1 · T7 15,3 · T8 15,2 · T9 17,8 · T10 14,3 · T11 15,8 · T12 15,4 (norma 13–19; global 16,9). Mi estimación independiente sobre el mp4 (±1,5 dB) da 13,2–17,2: coincide en el orden, con T11 y T12 en 13,3 y 13,2, en el borde bajo de la norma pero dentro. Sonoridad por tramo (LUFS del mp4): −13,8 · −13,3 · −13,2 · −12,3 · −13,4 · −13,2 · −15,4 · −16,8 · −13,0 · −16,3 · −16,0 · −15,8 · cierre sin voz −29,7.

## 5. Voz
Pista de voz idéntica a la de la v2 aprobada (misma `voz_montada.wav`); las 20 líneas siguen dentro de su tramo, hueco mínimo 8 f, silencio de voz de la línea 16→17 y del plano final respetados. No se reevaluó la toma.

## Observaciones (menores)
1. **Golpes bajo la voz subieron de nivel** respecto de la v2 firmada: pico a −0,4 dB (f1751), −0,9 (f1701), −1,8 (f1579), −2,1 (f1613), −2,5 (f501), −2,7 (f1099), −2,9 (f205) del rms de la voz y ≈ 15 dB bajo su pico. Ninguno la supera; la firma de apertura (whoosh f6 −2,2 dB, atrapada f16 −2,4) y silbido_sube f651 (−3,0) están igual de cerca. Sin oído no sé si se comen una consonante.
2. **Pueden no oírse:** `subida` f1873 (pico −39 dBFS), `suspiro` f2204 (−21,1 dBFS contra música −21,3), el fuego de f772 (arriba).
3. **Remate:** sonido en f2012 frente a eventos en f2011 y f2014 (arriba).
4. T11 y T12 con 13,2–13,3 LU de separación, en el borde de la norma.

## No se pudo comprobar
Nada se ha oído: timbre y verosimilitud del fuego y de los 8 efectos nuevos; si los golpes que subieron tapan una sílaba o se sienten; sibilancia de la voz (hasta −4,4 dBFS de pico en la mezcla); emoción del remate y del cierre; si el contacto del remate está en f2011, f2012 o f2014. El reconocedor de voz sobre la mezcla no se corrió. No se midió el desfase de cada transitorio contra el contacto visible, solo contra el fotograma del evento.
