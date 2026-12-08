# 08 · Audio

El sonido carga la mitad de la emoción y es lo más barato del proyecto. Se diseña con la tabla del cap. 01.

## Capas

| Capa | Fuente | Herramienta | Costo |
|---|---|---|---|
| Voz | grabada por el dueño, o TTS | `seed_audio` (TTS por defecto), `create_voice` para fijar la voz de un personaje, `voice_change` para convertir una voz grabada | 0,3 por frase |
| Labios | si el personaje habla en cuadro | `sync_so` sobre la toma ya aprobada | 3,6 por segundo |
| Música | la pone el dueño (regla actual) o se genera | ElevenLabs Music v2 en Higgsfield (0,77 por 12 s); `suno_music` no está en la cuenta | bajo |
| Efectos | biblioteca libre o generados | `mirelo_text_to_audio` (0,25 por segundo) | bajo |
| Ambiente | generado o biblioteca libre | `mirelo_text_to_audio` | bajo |

**Narradora en off antes que labios:** una voz en off no exige sincronizar labios (ahorra `sync_so`). Es la opción
por defecto de la serie infantil hasta que el dueño decida otra cosa.

## Voces del elenco

Cada personaje con voz tiene **un** ID de voz anotado en su `ficha.md` (línea **Voz:**). Se crea una vez y se
reutiliza; cambiar de voz entre videos rompe la identidad igual que cambiar de cara.

| Personaje | Voz (propuesta, por aprobar) |
|---|---|
| Tiky | aguda, curiosa, frases de 2–4 palabras, ritmo lento para bebés |
| Lumi | cálida, pausada, media-grave, nombra las cosas con claridad |
| Spike | seria, monótona, segura de sí (el humor sale del contraste con su aspecto) |

## Prompts de audio

**Voz (seed_audio):** el texto exacto, con la puntuación que marque las pausas («¿Lo… ves?»). Para bebés, frases
cortas y repetidas.

**Efecto:** qué suena + material + duración + intensidad.
`soft cartoon boing of a rubber toy landing on grass, short, 1 second, gentle`

**Música:** género + tempo (BPM) + instrumentos + emoción + estructura con tiempos.
`playful children's ukulele and glockenspiel, 95 BPM, major key, warm and calm, steady loop, no drums, 30 seconds`
`minimal electro-house, 120 BPM, minor key, quiet intro for 5 seconds then a clear beat drop at second 6`

## Mezcla

- **Fondo de música (decisión de diseño de sonido, 2026-12-08): excepción de la pieza TIN-EN-L-001 v2, no norma todavía.** La
  música del canal sigue siendo percusión a 120 pulsos por minuto, pero en las piezas con partitura lleva debajo un **fondo
  sostenido** hecho por código (0 créditos, con lo que ya tiene `sonido_canal.py`): una nota grave tenida con su quinta, sin
  melodía, a unos 6 dB por debajo de la percusión, que se agacha con la voz igual que ella y calla solo en los silencios escritos.
  Motivo: la percusión sola deja cero digital entre golpes (piloto v1: 25 % del tiempo callado) y ninguna referencia medida usa
  pulso y vacío. Se activa por video en `sonido(K, L)` (`"fondo": true`); los cortos ya publicados no cambian. **Pasa a norma del
  canal** si la versión 2 cumple el tope de sonido callado y el dueño, al oírla, no la objeta; si no, se retira y se anota por
  qué. Nadie la ha oído: es hipótesis. El código ya está en `sonido_canal.py` (`pista_fondo()`, 2026-12-08; por defecto apagado):
  nota de 110 Hz con quinta, octava y un armónico, nivel fijado 6 dB bajo la percusión medida; `fondo_realce` lo sube en un tramo.
- **Voz de Tin y Tan (dueño, 2026-12-08):** Gemini `gemini-3.8-flash-tts`, nivel gratuito, Tin = Puck y Tan = Kore, con
  `herramientas/voz_gemini.py`: guion entero en un pedido, estilo por línea desde `partitura.json`, 10 pedidos al día, respaldo
  local. Sustituye a Kevin y Zelda y a las voces locales del piloto. La línea infantil no usa este servicio.
- **Sonido callado (tope de arranque, hipótesis del Motor, 2026-12-07):** la mezcla no pasa del 5 % del tiempo bajo −60 dBFS ni de 1,5 s seguidos, fuera de los silencios escritos. `sonido_canal.py` lo mide y avisa. Motivo: el piloto TIN-EN-L-001 callaba el 25 % porque la música del canal es pulso y vacío; las referencias medidas callan 1–9 %, y las que callan más lo hacen dentro de un ambiente, no en cero digital.
- Voz siempre por encima: la música **se agacha** cuando hay voz (`postpro.py mezclar` lo hace solo, con ducking).
- **Separación voz–música: una sola norma (2026-12-06).** Se mide **mientras hay voz**, con la música ya agachada: la música
  queda de **13 a 19 LU por debajo de la voz**. `herramientas/sonido_canal.py` la mide en cada mezcla
  (`separacion_voz_musica_lu` en `medidas_audio.json`) y avisa si se sale. Es lo que miden las piezas hechas con ese
  programa (piloto `TIN-EN-L-001`: 18,6 LU; sin el agachado, 14,5) y es **hipótesis: nadie la ha validado al oído**. La
  cifra anterior de este manual (música 8 LU bajo la voz) queda retirada: ninguna pieza del canal se mezcló así.
- **Sin voz, la música no sube sola:** en el piloto quedó a −30 LUFS también en los silencios de voz, 14 LU bajo la voz.
  Si un tramo sin voz debe sentirse lleno, lo pide la partitura (música arriba en ese tramo); no se arregla en la mezcla.
- Voz de −16 a −12 LUFS de corto plazo; efectos según la acción.
- Final a −14 LUFS integrados, picos bajo −1 dBTP (`postpro.py normalizar`).
- En infantil: sin golpes fuertes ni sonidos estridentes; volumen parejo.

## Derechos

No se usa música, voces ni efectos con derechos de terceros. En TikTok y Reels se puede usar la música licenciada de
la propia app **dentro de la app**, al publicar; en YouTube, solo la Biblioteca de Audio o música propia.
