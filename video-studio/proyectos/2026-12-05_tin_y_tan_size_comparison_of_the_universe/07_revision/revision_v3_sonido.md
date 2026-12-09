# Revisión de sonido v3 · TIN-EN-L-001 «Size Comparison of the Universe» (segundo render de la v2)

- **Pieza:** `06_final/tin_en_l_001_size_comparison_of_the_universe_v2.mp4` · sha256 `610700880ba1…` (comprobado: coincide) · 88,4 s, 30 f/s, 2652 fotogramas
- **Fecha:** 2026-12-08 · **Revisa:** diseñador de sonido · **Créditos gastados:** 0 (no se generó ni se remezcló nada; el audio se extrajo del mp4 a la carpeta temporal, no al repositorio)
- **Veredicto: APROBADO con observaciones** (ningún hallazgo grave: sin recorte, sin desincronía > 3 fotogramas, voz entendible por cifras, −14,1 LUFS y −1,8 dBTP)
- **Alcance:** medí el audio que está dentro del mp4 y las pistas separadas (`voz_montada`, `musica`, `efectos`). **No escuché nada.** Queda sin verificar por oído: el timbre de los 8 efectos nuevos, si cada golpe «se siente», si el remate sorprende, si el cierre emociona, si la sibilancia de la voz es áspera. Eso lo decide una persona que oye. El reconocedor de voz sobre la mezcla no se corrió (no está instalado aquí).

## 1. Audio real del mp4

| Medida | Resultado | Tope | Estado |
|---|---|---|---|
| Códec / canales / muestreo | AAC, 1 canal (mono), 48 000 Hz, 88,400 s | igual a la mezcla | pasa |
| LUFS integrado (mp4) | −14,1 (ebur128) | −14 ±1 | pasa |
| Pico real (mp4) | −1,8 dBTP (la mezcla `.wav`: −1,9) | ≤ −1 | pasa; 0,1 dB más por el AAC |
| Rango de volumen (LRA) | 5,8 LU | informativo | — |
| Coincidencia mp4 vs `mezcla_final.wav` | retardo 0 muestras; correlación 0,99994 | — | es la misma mezcla |
| Recorte | pico de muestra 0,809 (−1,84 dBFS); 0 muestras > 0,999 | 0 | pasa |
| Cero digital | una sola racha: 66,685–67,063 s (f2000,5–f2011,9, 0,378 s) = el silencio escrito f2000–f2012. Ninguna otra racha ≥ 1 ms | solo el escrito | pasa |
| Entrada y salida del silencio | baja en ≈ 12 ms (−44, −76, −87 dB) y sale con el ataque del remate | — | sin clic |
| Sonido callado (ventanas de 20 ms < −60 dBFS fuera del escrito) | 1 ventana de 4420 = 0,02 % (en 88,38 s, el último suspiro del cierre); más largo 0,02 s | ≤ 5 % y ≤ 1,5 s | pasa |
| Cola del cierre | −32 dBFS (rms) hasta 87,8 s, baja a −43 en 88,2 s y −55 en los últimos 50 ms; última muestra 1·10⁻⁶ (no es cero) | sin cero digital | pasa (resuelve el pendiente del cero de 2,1 s de la v1) |
| Clics | 56 candidatos por salto de segunda diferencia. Los de amplitud baja (−50 dBFS) caen cada 0,5 s sobre «.001/.160/.660 s»: son los pulsos de percusión. Los de amplitud alta (13,30 · 20,55 · 37,02 · 44,05 s) existen igual en la pista de voz sola y no en efectos ni música: consonantes sibilantes de la toma, no clics de montaje. Ninguno cae en un corte de línea | ninguno de montaje | pasa |

Sin verificar por oído: la sibilancia llega a −4,4 dBFS de pico en la mezcla y al mayor salto entre muestras (1,2 a los 79,67 s, línea 20); puede sonar áspera en un parlante chico.

## 2. Sincronía: eventos del render contra el sonido

Método: el transitorio se midió en la pista de efectos (resolución 0,02 fotogramas) en la ventana de cada evento y se confirmó dentro del mp4 ajustando voz + música + efectos por mínimos cuadrados con el efecto desplazado ±4 fotogramas: el mejor ajuste cae en 0,0 f (resolución ±0,17 f) en todos los casos donde el efecto explica ≥ 77 % del tramo; donde la voz lo tapa (explica < 50 %) el mp4 no permite medir aparte y vale la alineación de la pista (retardo mezcla ↔ mp4 = 0 muestras). «Desfase» = fotograma del pico del transitorio − fotograma de `eventos.json`. Para los silbidos y barridos que suben de a poco se da también el arranque (> 10 % de su pico en la banda alta), que no es un golpe.

| # | Evento (f) | Sonido que suena | Desfase del golpe | Nota |
|---|---|---|---|---|
| 1 | golpe 205 | golpe | +0,06 f (2 ms) | bajo la voz (línea 2); mp4 sin medir aparte |
| 2 | golpe_grave 265 | golpe_grave | +0,07 f | en pausa de voz, mp4: lag 0 |
| 3 | despegue 268 | despegue (silbido 400→2600 Hz) | arranca +1,3 f; pico +4,2 f | subida; arranca dentro de los 3 f tras el golpe, como diseñado |
| 4 | empuje 437 | empuje | +0,05 f | pausa de voz |
| 5 | golpe 501 | golpe | +0,05 f | mp4 lag 0 (explica 61 %) |
| 6 | empuje 553 | empuje | +0,05 f | bajo la voz |
| 7 | golpe 625 | golpe | +0,05 f | mp4 lag 0 (68 %) |
| 8 | golpe_grave 663 | golpe_grave | +0,07 f | bajo la voz |
| 9 | despegue 666 | despegue | arranca +1,4 f; pico +5,3 f | — |
| 10 | empuje 867 | golpe_grave (el evento se llama «empuje»; suena el golpe grave) | +0,06 f | pausa de voz |
| 11 | onda 896 | onda_corta (nuevo) | +0,03 f arranque; pico +0,5 f | mp4 lag 0 (98 %) |
| 12 | despegue 990 | caida (silbido 2600→500 Hz; el evento se llama «despegue») | arranca +0,8 f; pico +3,5 f | revisar contra la imagen que la caída sea lo que se ve en f990 |
| 13 | golpe 1099 | golpe | +0,05 f | bajo la voz |
| 14 | golpe_grave 1189 | golpe_grave | +0,07 f | bajo la voz |
| 15 | despegue 1192 | despegue | arranca +1,2 f; pico +4,6 f | — |
| 16 | golpe 1569 | golpe_agudo | +0,04 f | mp4 lag 0 (98 %) |
| 17 | golpe 1579 | golpe_doble | +0,01 f el primero; el segundo golpe +0,57 f (19 ms después) | mp4 lag 0 (97 %); es el doble del jab, no un desfase |
| 18 | golpe_grave 1613 | golpe_grave | +0,06 f | mp4 lag 0 (91 %) |
| 19 | despegue 1616 | despegue | arranca +1,2 f; pico +4,8 f | mp4 lag 0 (91 %) |
| 20 | golpe 1701 | golpe | +0,05 f | bajo la voz |
| 21 | golpe_grave 1751 | golpe_grave | +0,06 f | bajo la voz |
| 22 | despegue 1754 | despegue | arranca +1,3 f; pico +4,6 f | bajo la voz |
| 23 | golpe_grave 2011 | remate (un solo sonido) | el sonido cae en f2012,05: **+1,05 f (35 ms) después** del evento | fin exacto del silencio total; mp4 lag 0 (92 %) |
| 24 | remate 2014 | el mismo remate de f2012 | el sonido llega **−1,95 f (65 ms) antes** que este evento | ver observación 1 |
| 25 | choque 2022 | choque_contra_la_hoja (nuevo) | +0,07 f | mp4 lag 0 (100 %) |
| 26 | implosion 2023 | implosion | arranque suave (barrido que crece): pico a −0,93 f respecto de f2023 por solape con el choque de f2022 | mp4 lag 0 (100 %) |
| 27 | firma_lanza 2491 | firma_whoosh_ida | arranca f2491 (+0,1 f; > 10 % en +1,7 f); máximo en f2497–f2499; termina en f2505 | f2505 es el primer fotograma con el lápiz fuera de cuadro (`lapiz_suelto`) |

Peor desfase de un golpe: **2 fotogramas (65 ms) en el remate, y solo contra el evento «remate» de f2014**. El límite grave es > 3 f: no se supera.

**Firma del lápiz.** Al abrir: whoosh de regreso arranca en f6 (máximo f9–f12, termina f18), atrapada en f16 (+0,04 f; mp4 lag 0, explica 77 %), chasquido en f22 (+0,03 f). Al cerrar: chasquido de relevo en f2318 (+0,03 f; mp4 lag 0, 99 %) y whoosh de lanzamiento f2491–f2505 (14 f, 0,47 s), que termina exactamente cuando el lápiz sale. Con el bombo de f2490 (último pulso fuerte, pico −6,7 dBFS) justo un fotograma antes. Resuelve el pendiente «whoosh de la firma al cierre».

## 3. Niveles de los efectos (nuevos y pendientes viejos)

Cifras: pico del efecto dentro del mp4 (ajuste local, ±2 dB) frente al nivel rms de la voz y de la música en la misma ventana de 120 ms. «Bajo la voz» = voz > −35 dBFS en ese momento.

**Golpes con voz encima (los 5 golpes del pendiente viejo, a −30 dBFS en la v1).** Ahora salen a ≈ −19 dBFS de pico (el tope de la v2 era −20): 11 a 4 dB **por debajo del rms de la voz** y ≈ 20 dB por debajo de su pico. f205 −6,6 dB · f501 −4,2 · f663 −9,4 · f1099 −6,6 · f1189 −11,5 · f1569 −5,1 · f1701 −6,6 · f1751 −6,0; sobre la voz: golpe_doble f1579 +2,1 · golpe_grave f1613 +0,5. Estos 10 son los más cercanos al riesgo de «no se siente»; contra la música quedan +12 a +19 dB, así que algo se nota. **Pueden no sentirse bajo la voz: lo decide el oído.**
Los golpes en pausa de voz (f265 −11, f437 −17, f625 −17, f867 −17, f896 −15, f2012 −8, f2022 −11 dBFS de pico) están 18 a 50 dB sobre la voz y 18 a 26 dB sobre la música: se oirán.

**Los 8 efectos nuevos.**

| Efecto (nuevo) | Dónde | Pico en la mezcla | Frente a voz | Frente a música | Juicio por cifras |
|---|---|---|---|---|---|
| onda_corta | f896 | −15,0 dBFS | sin voz | +17 dB | se oye |
| moneda | f1850 | −19,0 | sin voz | +12 dB | se oye |
| moneda_apoya | f2036 | −9,9 | sin voz (la voz entra en f2043) | +18 dB | se oye |
| choque_contra_la_hoja | f2022 | −11,0 | sin voz | +16 dB | se oye |
| doblez_de_papel | f1884–f1910 | −25,2 | −12 dB bajo la voz (línea 16) | +12 dB | débil; textura bajo la voz, puede pasar inadvertido |
| trazo_de_lapiz (×10) | f1269–f1332, cada 7 f | −26 a −30 | 9 de 10 bajo la voz (línea 11), −5 a −19 dB | −6 a +11 dB | **puede no oírse** como golpes sueltos (solo se oye entre palabras) |
| paso_en_papel (×21) | f2084–f2212 cada 7 f | −25 a −35 | 14 bajo la voz (línea 17), −25 a 0 dB | −10 a +9 dB | **puede no oírse** bajo la voz; los 6 pasos tras ella (f2191–f2212, −25 a −28 dBFS) quedan a −4 a +9 dB de la música |
| suspiro | f2204 (hasta f2219) | −25,4 | sin voz | **−4 dB** bajo el rms de la música de esa ventana | **puede no oírse**: el pulso de percusión lo tapa |

**Pendientes viejos.** Cero digital al cierre: resuelto (sección 1). Whoosh de la firma al cierre: resuelto y medido (sección 2); en el plano final queda ≈ +4 a +9 dB sobre el fondo (pico −14 dBFS frente a la cama de −23), se oye por cifras. Golpes dentro de la línea de voz: subieron de −30 a ≈ −19 dBFS (arriba); sigue pidiendo oído. «Soplo de los vuelos» (v1, ≈ −49 dBFS): el equivalente de la v2 es `subida` en f1873, con **pico −38 dBFS, −22 dB bajo la voz y −14 dB bajo la música: no se oirá**; los silbidos de f255 y f493 (−19 y −23 dBFS) sí compiten con la voz (siguiente punto).

**La voz sobre todo.** Los efectos nunca superan el pico de la voz (peor margen −9,5 dB, atrapada de f16). Superan su rms en 6 momentos, donde la voz está en un tramo flojo: atrapada f16 (+1,1 dB; la voz de la línea 1 empieza en f8), silbido f255 (+0,9; cola de la línea 2), silbido_sube f651 (+5,0; hueco entre líneas 5 y 6), silbido_sube f1739 (+4,9; línea 15), golpe_doble f1579 (+2,1), golpe_grave f1613 (+0,5). Son transitorios de ≤ 100 ms; sin escucha no puedo decir si tapan una sílaba.

**Separación voz/música por tramo** (ajuste lineal por tramo, residuo ≈ −12 a −18 dB: precisión ±1,5 dB; la norma del proyecto es 13 a 19 LU): tramo 1 16,0 · 2 16,2 · 3 16,5 · 4 17,2 · 5 16,7 · 6 16,9 · 7 14,7 · 8 **12,5** · 9 16,4 · 10 13,3 · 11 13,3 · 12 13,2. El tramo 8 (f1440–f1660) queda en el borde bajo, a ≈ 0,5 LU de la norma, dentro de mi error de medida; se reporta, no bloquea. Voz −16,0 LUFS contra la música sola −29,7 LUFS (global 16,6 LU, medida del motor).

**Volumen por tramo** (LUFS del mp4): 1 −13,7 · 2 −13,3 · 3 −13,1 · 4 −12,2 · 5 −13,2 · 6 −13,2 · 7 −15,4 · 8 −16,6 · 9 −13,0 · 10 −16,3 · 11 −15,7 · 12 −15,8 · 13 (cierre sin voz) −29,6. Los tramos 8 y 10 están ≈ 2,5 LU bajo el promedio y 4,4 LU bajo el tramo 4: no es parejo (es contenido de adultos, no se exige parejo).

## 4. Voz: colocación de las 20 líneas

- Las 20 líneas empiezan y terminan dentro de su tramo (entra ≥ inicio del tramo, sale ≤ fin; márgenes de 2 a 5 f en los bordes). Ninguna cruza una frontera.
- **Sin solapes ni choques entre líneas:** hueco mínimo 8 f (267 ms) entre líneas consecutivas (4→5, 5→6, 9→10, 11→12…), 45 f (1,5 s) en el remate (línea 16 → 17), 33 f entre las líneas 17 y 18.
- **Sin voz suelta:** fuera de las ventanas de las líneas, el fotograma de voz más alto es −44,8 dBFS (f2272–f2273, f147–f148, f1333–f1334, f2441: colas naturales de 1 a 2 f al borde de una línea).
- **Cortes sin chasquido:** el final de cada línea decae suave (p. ej. línea 4: f531 −21, f532 −25, f533 −38, f534 −58, f535 −85, f536 cero dBFS; línea 17: −27, −40, −60, −77); ninguna termina en un cero seco en pleno nivel.
- Silencio de voz de la línea 16 → 17 de 1,5 s (el escrito) y silencio de voz del plano final (f2445–f2652, 6,9 s) respetados.
- Sin reevaluar la toma (aprobada por el dueño el 2026-12-08: sobra «they're», «Laniakea» suena distinto). Sin verificar por oído que cada corte caiga justo después de la última palabra (línea 18 va a 0,85 con atempo; es la excepción ya escrita).

## Observaciones (todas menores; ninguna bloquea)

1. **Remate (f2012 / f2014).** El sonido del remate cae en f2012, 1 fotograma después del `golpe_grave` del evento (f2011) y 2 fotogramas antes del evento `remate` (f2014). Si el contacto visible está en f2011–f2012 es exacto; si el golpe visible está en f2014 suena 65 ms antes («el golpe suena en su fotograma, nunca antes»). Está bajo el tope de 3 f. Lo decide quien mire el fotograma f2011–f2014 (continuidad/animación): no hay forma de comprobarlo desde el audio.
2. **Efectos que pueden no oírse** (por cifras): `subida` f1873 (−38 dBFS), `trazo_de_lapiz` ×10, `paso_en_papel` bajo la voz (14 de 21), `suspiro` f2204 (−4 dB bajo la música) y los 10 golpes bajo la voz (4 a 11 dB bajo el rms de la voz). Los tres primeros son de textura: si no se oyen, no cambia el sentido de la pieza; los golpes bajo la voz son los únicos que cargan emoción y piden una escucha.
3. **La firma al abrir** (atrapada f16) llega al nivel de la voz de la línea 1 (+1,1 dB sobre su rms, −9,5 dB bajo su pico), 8 f después de que empieza «If our galaxy»; puede comerse una consonante. Una escucha lo confirma.
4. **Tramo 8 de la separación** voz/música 12,5 LU (borde de la norma 13 a 19, dentro del error de medida).
5. **Nombres de evento y sonido que no coinciden** (empuje 867 → golpe_grave; despegue 990 → caida): vienen de la partitura; falta comprobarlo contra la imagen.
6. Sibilancia de la toma a −4,4 dBFS de pico (resuelta por el limitador: pico real −1,8 dBTP). Solo se juzga por oído.

## Qué no medí y por qué
Timbre, «sentir» el golpe, emoción de la música, aspereza de la voz, si la entrada del remate sorprende: requieren oír. El reconocedor palabra por palabra de la mezcla no se corrió (no instalado); la voz ya la aprobó el dueño por escucha. Esta revisión no edita `firmas.md`; la firma de sonido sobre `610700880ba1` la anota quien la gestiona, con esta revisión como respaldo.
