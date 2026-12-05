CORREGIR

# Revisión de sonido · short 5 «GTA 6 on PC» · v1 (firma A9b, oficio SONIDO)

Pieza: `06_final/tin_y_tan_short05_v1.mp4`, sha256 `75ed375c3fe9…` (coincide), 31,000 s, audio AAC 48 kHz mono.
Revisó: diseñador de sonido, por medición (ffmpeg, numpy, `revisar_voz.py`). **Nadie oyó la pieza.**

## Bloqueo (uno)

**B1. Pico real del mp4 = −0,3 dBTP; el control 3 pide ≤ −1 dBTP.** La `mezcla_final.wav` medía −1,5 dBTP y −14,0 LUFS,
pero al codificar a AAC el pico real sube 1,2 dB (el mp4 mide −14,0 LUFS, LRA 2,9 LU, TP −0,3 dBFS). Cerca de 0 dBFS
el AAC puede recortar en reproductores y en la subida a YouTube. Corrección mínima: rehacer la mezcla con techo
≈ −2,5 dBTP en el wav (o limitador a −2 dBTP antes del AAC) y volver a medir el **mp4**, no el wav; mantener
−14 ±1 LUFS. No toca ninguna decisión de producción ni la animación.

## Lo que medí (sobre la mezcla extraída del mp4 y las pistas)

- Sincronía mp4 contra `mezcla_final.wav`: correlación 0,99998; misma duración (1 488 000 muestras).
- Mezcla: −14,0 LUFS (OK ±1). Voz −16,5 LUFS; efectos −33,6; música −38,8 (confirmado el dato de la dirección).
- Golpes (pico de `efectos.wav` y fotograma del máximo): K1 −13,0 en f87; K2 −13,0 en f129; K3 −13,0 en f211;
  K4 −13,0 en f335; K5 −12,9 en f483; K6 −13,0 en f811 (todos un fotograma antes del contacto, como pide el K−1);
  KR: `toque_regla` −22 en f700, explosión −8,0 con máximo en f702,3. Todos suenan donde deben.
- Silencio total: efectos, música y voz en −180 dBFS de f694 a f699 (mezcla). En el mp4 queda a −66 dBFS de pico
  (artefacto del AAC; inaudible). La línea 9 termina en f694 y no invade el silencio.
- Voz: las 11 líneas presentes, ninguna cortada por puerta. Cada una arranca desde silencio (−120 dB antes) y sale
  con cola decayendo (−50 a −83 dB en los últimos 30 ms o silencio previo): sin recorte de colas. Fuera de las líneas,
  la voz está en −180 dBFS (sin restos). La línea 4 no está.
- Nivel activo de voz por línea (dBFS RMS en lo hablado): L1 −15,0; L2 −13,8; L3 −15,1; L5 −14,4; L6 −15,3;
  **L7 −18,7**; L8 −15,0; L9 −15,7; L10 −15,2; L11 −12,9; L12 −15,2. L2 (otra generación) queda al mismo nivel que
  L3 (−13,8 contra −15,1): se empareja bien.
- Efectos bajo la voz (pico por tramo): cifra «about a year and a half» (f372–412) −41,9; «about a year» (f527–553)
  −41,0; L11 −40,1; L1 −34,0; L2, L3, L5 −30,0; L8 antes de la cifra (f486–527) −30,2; L6 f346–372 −29,8; L9 f600–694 −29,8.
  Cifras ≤ −32: cumple. Nombres y datos hablados: cumple, con las excepciones de «Mejoras».
- Música: −14 a −17 dBFS de pico bajo la voz y 27 a 30 dB por debajo de ella en RMS; no tapa nada. Tics de f30
  a f692 aceleran de ≈ 93 a ≈ 146 pulsos/min (gaps 20 → 12,2 f; se pidió 90 → 150); nada de música en f692–f723;
  latido lento desde f724 (primer pulso medido f730) y tic en f869. Se cumple la estructura.
- Empalme del bucle: primera muestra 0, final con cola en −62 dB RMS (últimos 30 ms), sin silencio largo ni salto;
  principio −53 dB RMS en 30 ms y −20 dBFS de pico en 100 ms (whoosh de regreso en f0); final: whoosh de ida
  decayendo a −46 dBFS en f929. Sin clic en el empalme.
- Voz por reconocedor sobre la mezcla del mp4: pasada completa devuelve las líneas 1–3, 5–7, 9–12 con el texto exacto
  y **omite la 8**, como se anticipó. Recortando f480–f546 (16,0–18,2 s): «Red Dead Redemption 2 about a year.»
  **COINCIDE: 7 palabras, 0 diferencias.** Así que la 8 está en la mezcla y se entiende. (Las otras 2 diferencias
  son solo las comillas del guion; «What?» en 30,4–31,0 es el whoosh de la firma, no voz.)

## Las decisiones juzgadas

1. Sale la línea 4: **de acuerdo** (recorte 1 de la dirección; no hay hueco de voz en f≈196–288 que lo sostenga; el dato queda en pantalla).
2. Efectos ≤ −30 bajo la voz y golpes a −13: **de acuerdo en lo medido**, con las dos excepciones de «Mejoras» (M2, M3).
   Los golpes a −13 no tapan nada porque caen un fotograma antes de que entre la voz. Explosión −8: está en el silencio previo, sin voz encima hasta f724.
3. Música «tic» a −38,8 LUFS: **de acuerdo** como elección de bajo riesgo para la voz; ver M5 (casi no se va a oír).
4. Ganancias: la de L11 (−2 dB) deja la línea en −12,9, la más fuerte del video por 1 dB: sin problema. La de L7 (+3 dB) **no alcanzó** (M1).
5. Silencio f694–699: **cumple** (ver arriba).
6. L2 de otra generación: el nivel empata; el timbre no se puede juzgar sin oído (ver Límite).
7. Reconocedor y línea 8: resuelto con la medición por tramo de arriba.

## Mejoras (no bloquean)

- **M1. L7 «Subscribe for facts, checked.» (f423–481) suena más baja:** −18,7 dBFS RMS activo frente a ≈ −15 de las demás
  (≈ 3,7 dB) y el nivel medio de sus tramos voiced es el más bajo del video (−28,5 contra −17 a −21). El reconocedor
  la entendió, pero es la invitación a suscribirse. Subirla otros ≈ +3 dB (cuidando pico) o comprimir un poco.
- **M2. L12 f859–865 (≈ «As of today»):** pico de efectos −27,5 dBFS (escurre/atrapa), 2,5 dB sobre el −30 de la decisión 2;
  dentro del ≤ −24 que da el prompt para voz no-dato. Bajar 3 dB.
- **M3. Arranque de L9 (f579–600, «Files that say…») pico −27,0; L10 (f724–766) −25,8:** vienen de `papel_rasga` (f573)
  y de la cola de la explosión, que empezaron antes de la línea y llegan a ella. Cumplen el ≤ −24 del prompt; si se
  quiere el −30, recortar la cola 3 dB.
- **M4. Dos saltos fuertes de una muestra dentro de la voz:** en 17,081 s (f512, L8) y 29,06 s (f872, L12), diferencia
  0,43 a 0,60 entre muestras contiguas. Están en `dialogo_110.wav` (la voz), no los pone la mezcla: pueden ser un
  fonema duro (p. ej. una «s» o «t») o un clic de la generación. Escuchar f510–514 y f870–874.
- **M5. Música a −38,8 LUFS (−43 dBFS RMS en el tramo de tics):** es 28 dB bajo la voz; solo se notan los picos de cada
  tic (−14 dBFS). Cumple «no tapa la voz» con holgura, pero el efecto de aceleración puede no percibirse en celular;
  el short 4 estaba en −30,2. Decisión del oído humano.
- **M6. `medidas_audio.json` no lista** `fuego_crepita` continuo, `regla_marcas` (f296–321), `tinta_sube` (f702–707)
  que pide el prompt §13; conviene dejar la tabla de eventos alineada con lo que pide el prompt (mide el pico de cada
  uno), o anotar que se descartaron.

## Límite

No oí nada: no puedo juzgar naturalidad ni acento de las voces (en particular la diferencia de timbre de la L2 con
el resto de Tin), si el golpe se siente «ligero» a −13 dBFS, si los tics se perciben, ni si los dos saltos de M4 se
oyen como clic. El reconocedor solo comprueba palabras. Antes de publicar, la escucha de una persona es obligatoria.
Corregido B1, la pieza pasa mi firma de sonido por medición, quedando pendiente esa escucha.
