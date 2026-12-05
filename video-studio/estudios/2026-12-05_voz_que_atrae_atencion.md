# Voz que atrae atención: criterios con evidencia y elección de voces — 2026-12-05

> Motor de contenido. Pedido del dueño (textual en `REGLAS_CEREBRO.md`): elegir la voz «con base a voces que atraen
> atención por aspectos psicologicos y de frecuencia de sonido», tomando en cuenta la velocidad; a él se le muestran
> las elegidas solo para opinar. Complementa `2026-12-05_alternativas_de_voz.md` (modelos, licencias y costo).
> Marcas: **L** = leído en la fuente; **2M** = de segunda mano (resumen o cita). Los umbrales de la ficha son
> **[hipótesis del equipo]** derivadas de los estudios; ninguno está validado para Shorts.

## 1. Lo que la evidencia sostiene (y con qué fuerza)

| Factor | Regla para Tin y Tan | Evidencia | Fuente | L/2M | Fuerza |
|---|---|---|---|---|---|
| Variación de tono | Rango amplio y palabras enfatizadas; nunca voz plana. Es el factor mejor respaldado | Con variación de tono mejoran atención y recuerdo frente a tono homogéneo (Rodero, Potter y Prieto 2017, cuñas con medidas fisiológicas). Jobs frente a Zuckerberg: rango 24,9 frente a 12,3 semitonos y más de 5 palabras enfatizadas por minuto frente a menos de 2 (Niebuhr et al. 2020) | https://cordis.europa.eu/article/id/190888-prosody-strategies-to-improve-attention-and-memory-of-audio-messages · https://cadernos.abralin.org/index.php/cadernos/article/view/272/262 | L | Media |
| Velocidad | 170–190 palabras por minuto; peor a 150 y a 230. Para oyentes no nativos, mitad baja del rango y subtítulos | Rodero 2016 (200 estudiantes, noticias de radio); Mozilla 2020 (voz sintética preferida a 163–177); la comprensión de no nativos cae al subir la velocidad (Conrad 1989) | https://blog.mozilla.org/en/mozilla/mozilla-research-shows-some-machine-voices-score-higher-than-humans/ | Mozilla L; Rodero y Conrad 2M | Media |
| Cambio de voz | Alternar Tin y Tan reorienta la atención cada vez y no se gasta; demasiados cambios sobrecargan | Potter 2000 y Potter et al. 2018: respuesta de orientación a los cambios de voz en radio, sin habituación | https://reference-global.com/article/10.5334/joc.43 | L (2018) | Media-alta (radio, no video corto) |
| Tono medio | Dentro de cada sexo, algo grave se juzga más competente y se recuerda mejor; muy agudo suena nervioso. No bajar artificialmente | Martín-Santana et al. 2017 (N = 987: recuerdo 0,959 con voz grave frente a 0,774 con aguda; el sexo de la voz no cambió el recuerdo); Klofstad et al. 2012; Oleszkiewicz et al. 2017 | https://www.elsevier.es/en-revista-spanish-journal-marketing-esic-377-articulo-influence-radio-spokesperson-gender-vocal-S2444969516300397 · https://pmc.ncbi.nlm.nih.gov/articles/PMC3350713 | L | Media |
| Brillo | Energía en 2–5 kHz, donde el oído es más sensible; en el altavoz del teléfono casi no sale nada por debajo de ≈ 600 Hz, así que la voz vive de sus armónicos | Curvas de igual sonoridad (ISO 226); el dato del altavoz viene de patentes, sin medición revisada | https://en.wikipedia.org/wiki/Equal-loudness_contour | L (terciaria) | Alta el oído; baja el altavoz |
| Voz sintética | Rinde algo peor que la humana; lo que reduce el rechazo es entonación y emoción, y los subtítulos estrechan la diferencia | Wang, Zhang y Jiang 2024; Kühne et al. 2020 | https://ideas.repec.org/a/eee/joreco/v81y2024ics0969698924003011.html | Resumen L | Media |
| Sonoridad | Mezcla a −14 LUFS; YouTube no sube los videos bajos | Medición de terceros (Shepherd 2019); YouTube no publica cifra | https://www.meterplugs.com/blog/2019/09/18/youtube-changes-loudness-reference-to-14-lufs.html | L | Media |

**Sin respaldo:** «frecuencias que atrapan» (432 Hz, 528 Hz): no apareció ningún estudio. «La voz grave siempre gana»: el
efecto es relativo y en voces masculinas no llegó a ser significativo para confianza. «La voz masculina capta más»: sin
efecto en recuerdo con N = 987. «Cuanto más rápido, mejor»: el reconocimiento cae a 230 palabras por minuto.

**No se pudo comprobar:** nada mide la voz en Shorts ni el efecto del primer segundo de audio en la retención; no hay
umbral de velocidad para no nativos ni datos de 13 a 17 años; varios artículos (Rodero 2016, Miller 1976, Apple 1979)
solo se leyeron por resumen.

## 2. Ficha de selección (la que se aplicó)

| # | Criterio | Tin | Tan |
|---|---|---|---|
| 1 | Tono (mediana) | 115–150 Hz | 180–215 Hz |
| 2 | Separación entre las dos voces | ≥ 5 semitonos (3–5 aceptable) | igual |
| 3 | Rango de tono (percentil 5 a 95) | 10–18 semitonos | igual |
| 4 | Velocidad | 175–195 palabras por minuto; 4,2–5,2 sílabas por segundo | 165–185; 4,0–5,0 |
| 5 | Energía en 2–5 kHz | tercio alto de las candidatas | igual |
| 6 | Perfil del Creador | joven, timbre medio-brillante, rápido, entusiasta | joven, timbre medio, clara, irónica |
| 7 | Naturalidad | sin artefactos; nota de calidad del modelo como apoyo | igual |

## 3. Medición (Kokoro, 19 voces, 0 créditos)

Primera pasada: una frase por voz (8 masculinas, 11 femeninas), medidas en `voces_locales/prueba/medidas.json` (fuera del
repositorio). Quedaron fuera por tono (`am_onyx` 91 Hz, `am_eric` 162 Hz, `af_kore`/`af_alloy`/`af_nova`/`af_sky`/
`af_nicole` ≤ 163 Hz), por voz plana (`am_adam` 7,9 st, `am_michael` 8,5, `af_bella` 7,7, `af_river` 8,0) o por
apagadas (`am_echo`, `af_aoede`: menos del 1 % de energía en 2–5 kHz).

Finalistas, con un texto de ≈ 40 palabras:

| Voz | Para | Tono | Rango | Sílabas/s a velocidad 1,0 | Energía 2–5 kHz | Lectura |
|---|---|---|---|---|---|---|
| `am_fenrir` | Tin | 147 Hz | 15,6 st | ≈ 4,3 | 4,7 % | **Elegida**: la más variada de las masculinas, tono dentro del rango |
| `am_liam` | Tin | 135 Hz | 11,3 st | ≈ 4,8 | 6,7 % | Suplente: más brillante, pero menos variada y demasiado rápida |
| `af_sarah` | Tan | 192 Hz | 12,0 st | ≈ 4,3 | 4,9 % | **Elegida**: variada y brillante |
| `af_heart` | Tan | 198 Hz | 9,2 st | ≈ 4,3 | 2,1 % | Suplente: la mejor valorada del modelo, pero más plana y más apagada en la medida |

## 4. Decisión del Motor

- **Tin = `am_fenrir` a velocidad 1,0. Tan = `af_sarah` a velocidad 0,9.** Tan va un punto más lenta que Tin: él
  entusiasta, ella clara e irónica, y la audiencia no nativa agradece la mitad baja del rango.
- **El `atempo=1,10` de la cadena actual no se aplica a estas voces.** Kokoro ya habla a ≈ 4,3 sílabas por segundo
  (equivale a ≈ 183 palabras por minuto con palabras de largo normal); acelerarlo las saca del rango.
- **Lo que no cumple del todo:** la separación entre las dos voces es de ≈ 4,6 semitonos (aceptable, no ideal). Si al
  oído se confunden, Tan pasa a `af_heart` (≈ 5,2 st) o Tin baja medio semitono.
- **Lo que falta medir antes de usarlas en un video** (Producción): escucha en altavoz de teléfono, limpieza
  (artefactos, palabras mal dichas) con `revisar_voz.py`, que aguanten la transformación por universo que pide el
  Creador (−1/−2 semitonos, más lenta, filtro de radio), y la mezcla a −14 LUFS. La naturalidad no la mide este
  estudio: la nota de calidad de cada voz en la tabla del modelo se citó de memoria y hay que confirmarla.
- **Costo:** 0 créditos por video frente a ≈ 3 de hoy; licencia Apache-2.0 (ver estudio de alternativas).
- **Cómo se sabrá si acierta:** retención y «visto frente a deslizado» del primer video con estas voces contra los
  Shorts 2 a 5; si baja, se deshace (condición Q6).
- Al dueño se le muestra la muestra de ≈ 13 s (elegidas y suplente) para que opine; no elige.

## 5. Revisión técnica de Producción (2026-12-05): APTA CON AJUSTE

Detalle en `canales/nostalgia-tin-y-tan/voces.md`. 0 créditos.
- **Palabras:** 43 de 43 bien dichas en las ocho variantes probadas (normal, teléfono, universo a −1 y −2 semitonos con
  filtro de radio).
- **Teléfono:** se entiende igual; pierde volumen porque un tercio de la energía está por debajo de 300 Hz.
- **Cambio de voz por universo:** funciona sin volver a generar, con las palabras intactas.
- **Ajuste 1:** para llegar a −14 LUFS hace falta compresor suave y limitador antes de normalizar.
- **Ajuste 2:** nivelar cada línea por sonoridad (hoy Tan queda ≈ 2 dB sobre Tin).
- **La suplente `af_heart` queda descartada salvo con corrector de eses:** tiene eses y tes muy duras.
- **Sin resolver con números — lo decide el oído del dueño en el teléfono:** cuando Tin se emociona su tono sube hasta
  el de Tan, y el timbre casi no las separa. Si se confunden: primero Tin un semitono más grave o menos expresivo en las
  líneas altas; después `af_heart` con corrector de eses.
- **Decisión del Motor:** se mantienen `am_fenrir` (1,0) y `af_sarah` (0,9) con los dos ajustes; entran en el primer
  video y se mide.

