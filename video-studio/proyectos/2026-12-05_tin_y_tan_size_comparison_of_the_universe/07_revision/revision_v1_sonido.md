# Revisión de sonido v1 — piloto TIN-EN-L-001 «Size Comparison of the Universe»

- **Fecha:** 2026-12-06 · **Oficio:** diseñador de sonido · **Gasto:** 0 créditos (solo medición; nada generado ni remezclado).
- **Pieza:** `06_final/tin_en_l_001_size_comparison_of_the_universe_v1.mp4` · sha256 (12) `ae9ed1721c5e`, comprobado con `sha256sum`.
- **Audio dentro del mp4:** AAC 48 kHz mono, 83,900 s (igual que `05_audio/mezcla_final.wav`). Restado de la mezcla: diferencia −58,7 dB, sin desfase (correlación en lag 0); es la misma mezcla.

## Veredicto: CAMBIOS

Un solo punto bloquea: la palabra «Oort» de la línea 11 no la reconoce el reconocedor como dicha («Oot», «Ouit»), ni en la mezcla ni en la voz sola. Todo lo demás pasa. Es el caso de la lección de la voz de Juan (control 3: palabra mal pronunciada = NO PASA). Yo no puedo oír; por eso no firmo.

Cómo se arregla (0 créditos, Kokoro local): volver a sintetizar solo la línea 11 de Tin con la escritura fonética que dé «ort» (por ejemplo «Ort Cloud» solo para la síntesis; el texto en pantalla sigue «Oort»), comprobar con `revisar_voz.py` que se oiga «Oort/ort», rehacer la línea de tiempo y remezclar con `sonido_canal.py`. Eso cambia el sha256 de la pieza, así que las firmas de los otros oficios vuelven a pedirse sobre la pieza nueva. Alternativa sin cambiar nada: que una persona escuche `05_audio/voz_11_tin.wav` (1,3 s); si suena «ort» (o «urt»), yo firmo sobre esta misma pieza.

## Medidas

| Medida | Valor | Meta | Estado |
|---|---|---|---|
| medible: sonoridad integrada de la mezcla en el mp4 | −14,5 LUFS | −14 ±1 | pasa |
| medible: pico real | −1,8 dBTP | ≤ −1 | pasa |
| medible: pico de muestra / recortes (>0,999) | −3,0 dBFS / 0 muestras | sin recorte | pasa |
| medible: rango de sonoridad (LRA) | 14,5 LU | informativo | alto, por el silencio previo al remate y las pausas; ver observación 5 |
| medible: voz / música / efectos (medidas_audio.json) | −16 / −30 / −34,6 LUFS | voz manda | pasa |
| medible: voz sobre música durante las 22 líneas | +14,1 a +20,1 dB (la mayoría +15 a +17) | música agachada | pasa |
| medible: música dentro de líneas vs fuera | −29,3 vs −30,4 dBFS rms | sin ducking marcado | la música ya es baja; no tapa |
| medible: efectos dentro de las líneas | ≤ −48 dBFS rms (tope −30 de pico) | no tapa cifras | pasa |
| medible: nivel por línea (rms activo) | Tin −18,7 a −21,5 · Tan −20,4 a −21,6 dBFS | parejo | pasa (≈ 3 dB de rango; media Tin–Tan ≈ 0,5 dB) |
| medible: bordes de cada línea (30 ms) | entran desde −50 a −90 dBFS y suben en 10–30 ms; salen a −41 a −51 dBFS | sin cortes ni clics | pasa en las 22 |
| medible: silencio interno más largo | 170 ms (línea 18); el resto ≤ 100 ms | sin silencio largo | pasa |
| medible: solapes en la línea de tiempo | ninguno; hueco mínimo 4 f entre f1 de la 15 y f0 de la 16 (≈ 6 f reales) | sin pisarse | pasa |
| medible: silencio total antes del remate | mezcla en cero exacto de f2192,97 a f2199,00 (6 f) | f2194–f2199 | pasa, y es un poco más largo |
| medible: voz en el primer segundo | línea 1 «How big is everything?» desde f8 (0,27 s); whoosh f6 y atrapada f16 | gancho hablado en el primer segundo | pasa |
| medible: cierre | línea 22 termina f2308; sin voz hasta el final; música a 0 en f2440; soplo hasta f2454; fundido de 0,25 s, sin clic; cero digital de f2454 a f2517 (2,1 s) | silencio de voz, cola limpia | pasa |

## Sincronía de golpes (efectos.wav, transitorio contra la lista)

El transitorio de cada golpe cae exactamente en el fotograma **K−1** (0,01 f de error de la lista de eventos), es decir, −1 f respecto de la lista del encargo, dentro de ±1 f. Es la regla del propio `sonido_canal.py` («el contacto K−1 / K no se calla»). Medidos: toque1 127, gancho1 223, empuja 521, coloca2 621, gancho3 691, agarre 877, gancho5 1159, jab1 1475, jab2 1485, gancho7 1547, toque8 1841, gancho9 1939, remate 2199 (golpe grave) y 2202 (remate). Pausa de efectos en K−6…K−2: efectos en cero en los 12 golpes con pausa. Firma del lápiz: whoosh f6, atrapada f16, chasquido f2316, whoosh f2318 (en sus fotogramas). Vuelos: soplo continuo en f290–f510 y en f2346–f2454, a ≈ −49 dBFS rms.

## Voz contra el guion (sherpa-onnx + Whisper small.en, local, sin conexión; `revisar_voz.py`)

- Mezcla completa: las 22 líneas están, en orden y sin palabra perdida. El comparador del script marca «FALTA» la línea 19 y parte de la 20 solo porque su transcripción corrida las omitió; el análisis por tramos las oye enteras («Subscribe for facts checked. What's the farthest light?», 66,0–69,6 s). Comprobado también con la línea 19 sola: coincide, 4 palabras, 0 diferencias.
- Diferencias reales: «Oort» se oye «Oot» (voz sola, línea 11) y «Oot» / «Ouit» (en la mezcla) → **bloquea** (arriba). «Laniakea» se oyó «Laniakia» y «neighbor» «neighbour»: variantes de escritura del reconocedor, no se toman como error.
- Los «buzzing», «static» y «beep» del reconocedor entre líneas son los tics de la percusión; no se oyen como palabras.

## Texto de la voz contra los subtítulos (`codigo/video.py`, `LINEAS`)

Las 22 líneas en inglés coinciden con `linea_de_tiempo.json` y con lo reconocido (salvo «Oort»). Cada subtítulo en español corresponde a su línea y a su cifra (109 veces; 19 000 millones de km; 100 000 años luz; 2014). Medible: coincidencia texto a texto fuente→línea de tiempo. No cubre el subtítulo quemado en la imagen: no lo leí sobre los fotogramas (eso es de edición y continuidad; ver pendientes).

## Observaciones que no bloquean

1. Cinco golpes caen dentro de una línea de voz y quedan a −30 dBFS de pico (empuja 521, gancho3 691, agarre 877, gancho9 1939 y sus despegues), unos 17 dB por debajo de los demás golpes (−13). Cumple «ningún efecto tapa una cifra», pero el oído puede no sentir ese contacto. Lo decide una escucha.
2. El soplo de los vuelos (−49 dBFS rms) queda unos 20 dB bajo la música; puede no oírse. Lo decide una escucha.
3. Los golpes entran en K−1, no en K; está dentro de ±1 f, pero si se prefiere el contacto exacto se mueve un fotograma en `sonido_canal.py`.
4. Firma del cierre: chasquido f2316 y whoosh f2318 (15 f). La nota de continuidad pone el lápiz lanzado ≈ f2327–f2330; no verifiqué contra la imagen cuándo sale de la mano de Tan.
5. Los últimos 2,1 s (f2454–f2517) son cero digital. El perfil emocional ya anota el riesgo de que el silencio se lea como «ya terminó»; se mide en f2310–f2517.
6. Tan debía ir a 0,9 de velocidad; no medí la velocidad de habla (no hay referencia de palabras por segundo en este informe).

## Qué NO cubre esta firma (solo un oído humano)

Nadie ha oído esta pieza, yo tampoco. No verificado: dicción y acento reales de Tin y Tan, naturalidad y entonación de las preguntas (que suenen a pregunta), si el golpe se siente en el contacto, si el soplo se percibe, si la música molesta o suena a algo ajeno, si las cifras se entienden a la primera, si el silencio final se siente como calma o como vacío, y la pronunciación real de «Oort», «Laniakea» y «heliopause». El reconocedor puede «arreglar» una palabra mal dicha; que coincida no prueba que suene bien.
