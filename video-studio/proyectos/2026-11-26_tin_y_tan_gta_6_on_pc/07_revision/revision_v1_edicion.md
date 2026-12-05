CORREGIR

# Revisión de edición — short 5 «GTA 6 on PC», v1 (método 2, paso A9b)

Pieza: `06_final/tin_y_tan_short05_v1.mp4`, sha256 `75ed375c3fe9…` (coincide), 930 f, 31,0 s. Oficio: edición. Fecha: 2026-12-05.
Ningún archivo del proyecto fue modificado; solo este.

## Qué medí

- Formato (ffprobe): 1080×1920, 30/30 f/s, h264 High yuv420p, aac LC 48 kHz **mono**, duración de video 31,000 s = audio 31,000 s, 930 f. Pasa.
- Audio (ebur128): integrado −14,0 LUFS (pasa); true peak −0,3 dBTP; LRA 2,9 LU. Principio y final del audio casi en cero (pico 0,003 y 0,0008): el bucle de audio no hace clic.
- Subtítulos y datos: medí por fotograma (panel opaco `#0B0F1F` en la franja del subtítulo y en la del dato) y lo crucé con las 8 hojas de contacto y el `.srt` de trabajo.
- Firma y bucle: extraje los fotogramas 0, 3, 6, 9, 12, 18, 905, 915, 920, 925, 929 y los comparé; diferencia media absoluta entre f929 y f0: 4,3 de 255.

## Resultado por punto

| Punto | Resultado |
|---|---|
| Formato técnico | Pasa. Aviso: audio mono (ver mejoras). |
| Texto de los subtítulos | Pasa: los 11 son los del prompt (el de la línea 4 sale por decisión documentada). Sin errores. |
| Entradas y salidas con la voz | Pasa salvo dos (bloqueos 1 y 2). Entradas: f30, 90, 132, 288, 338, 423, 486, 600 (línea 9, espera como debe), 724, 768, 814. Salidas 3–5 f después de la voz. |
| Nunca dos a la vez | Pasa. El 6→7 se entrega en f423 y el 7→8 en f485/486, sin solape. |
| Sin subtítulo en portada f0–f29 y f900–f929 | Pasa (primero en f30, último termina en f888). |
| Sin subtítulo f554–f599 | Pasa (el 8 termina en f546; el 9 empieza en f600). |
| Sin subtítulo f695–f727 | **FALLA** (bloqueos 1 y 2). |
| Subtítulos no tapan caras ni acción | Pasa: franja y ≈ 1440–1490, sobre suelo o muebles. Roce menor con las piernas de Tin en f438–f444 (no cara). |
| Datos: texto letra por letra | Pasa: «GTA 6 on PC: / not announced / as of Dec 5, 2026»; «out on: / PlayStation 5 / Xbox Series X\|S»; «GTA 5 → PC / 574 days / Sep 17, 2013 → Apr 14, 2015»; «Red Dead Redemption 2 → PC / ≈ 1 year / Oct 26, 2018 → Nov 5, 2019»; «'GTA 6 for PC' files: / not from Rockstar»; «some carry malware / Malwarebytes, Aug 24, 2026 / Huntress, Sep 9, 2026»; «GTA 6 on PC: / no official date / as of Dec 5, 2026»; portada «GTA 6 PC? / Facts, Checked» (inicio y cierre). |
| Un dato a la vez, quieto ≥ 30 f | Pasa. Ventanas: f93–204, f217–296, f375–569 (tarjeta 1 y luego 2, un solo dato que crece), f655–696, f731–798, f817–890. Quieto mínimo ≈ 40 f (archivos). |
| Nunca tres capas | Pasa: máximo dato + subtítulo; portada sin subtítulo. |
| Dato junto al pico f700–f732 | **FALLA por 1–2 f** (bloqueo 3). |
| Sello | «as of Dec 5, 2026» presente en las dos placas, igual a `FECHA_SELLO`. Provisional: se relee y cambia el día de publicar (no bloquea la presentación, sí la publicación). |
| Hueco de la línea 4 (f197–f287) | Aceptable. La tarjeta «out on: PlayStation 5 / Xbox Series X\|S» entra en f216 y se queda hasta f299, así que el dato se lee mientras no hay voz ni subtítulo. El audio ahí está a −30/−40 dB (casi mudo, 3 s). Se lee como pausa del golpe, no como error; ver mejora 2. |
| Firma al inicio | Pasa: f0 mano de Tan vacía, f6 el lápiz llega con desenfoque de movimiento, f9–f12 lo atrapa. Regresa a la mano. |
| Firma al cierre | Pasa: f905 lápiz en la mano, f915–f920 Tan lo lanza, f925–f929 mano vacía, igual que f0. |
| Empalme del bucle | Pasa: f929 y f0 son el mismo plano (Tan a la izquierda, Tin a la derecha, mano vacía), el audio llega a casi cero. La portada de cierre entra en f900 por una barrida con desenfoque y no hay corte seco. |
| Ritmo | Pasa: cortes densos en los golpes, respiros en f576–f599 (sin texto) y f300–f324 (primer plano de Tin). Sin fotogramas muertos en las hojas. |

## Bloqueos (lista mínima; todo se arregla en `codigo/video.py` y en el `.srt`, sin tocar animación ni voz)

1. **Subtítulo de la línea 9 sale tarde.** Medido: el panel está hasta f697 (el `.srt` lo cierra en 23,267 s = f698); la regla pide nada en f695–f727, y el prompt (sección 12) lo cierra en 23,13 s = f694. Hojas: f696 todavía lo muestra. Corrección: salida en f694.
2. **Subtítulo de la línea 10 entra antes de tiempo.** Medido: entra en f724 (`.srt` 24,133 s). El prompt lo pone en 24,27 s = f728, y la ventana prohibida llega hasta f727. Corrección: entrada en f728 (la voz ya suena desde f724; 4 f de retraso, imperceptible). Con 1 y 2 el pico f700–f732 queda sin subtítulo.
3. **Dato «some carry malware» entra en f731 y la ventana del pico termina en f732.** Medido: panel visible desde f731 (hoja f732 ya lo muestra completo). Viene de la tabla del prompt (24,33 s = f730). Corrección: entrada en f733 (a 9 f de la voz de la línea 10, aún sincronizado) y ajustar `datos()` en `video.py`; si el supervisor prefiere mantener f730 por la tabla, debe dejarlo escrito como excepción.

Tras corregir: regenerar el video, volver a medir los tres puntos y regenerar el `.srt` de trabajo (`02_prompt/subtitulos_es.srt`) con las mismas salidas y entradas.

## Mejoras que no bloquean

1. Salto de línea feo en el subtítulo de la línea 9: «…ser “GTA / 6 para PC” no son de Rockstar.» (separa «GTA» de «6»). Mejor «…que dicen ser / “GTA 6 para PC” no son de Rockstar.» Igual en la línea 8: «Red Dead Redemption / 2: cerca de un año.» (partir antes de «Red Dead Redemption 2:»).
2. El audio se queda casi mudo en f197–f287 (−30/−40 dB) y en f540–f578 (−33/−36 dB): son pausas de golpe, pero 3 s sin voz ni música audible en un Short. Un golpe de música o un efecto de transición bajo (≤ −30 dBFS bajo voz, como pide el prompt) en f212 y f250 acortaría la sensación de hueco. Revisión de sonido decide.
3. Silencio digital total (−180 dB) en f885–f914 antes del lápiz. En el bucle, un silencio absoluto de 1 s puede sentirse como corte de audio en el reproductor; una cola de ambiente baja ayudaría. Revisión de sonido.
4. True peak −0,3 dBTP: sube el riesgo de recorte tras la recodificación de YouTube; −1,0 dBTP es más seguro sin cambiar los −14 LUFS.
5. Audio mono: válido, pero los shorts anteriores del canal conviene compararlos (si son estéreo, duplicar el canal por consistencia).
6. La tarjeta de medidas se entrega sin «about a year and a half» (decisión del equipo ya documentada; difiere de la tabla del prompt en la fila de f374). Dejar la decisión escrita en el prompt para que la próxima revisión no la vea como desvío.
7. El subtítulo roza las piernas de Tin en f438–f444; no tapa la cara. Si se toca `video.py`, subir la franja 20–30 px en esos fotogramas no hace falta; solo queda anotado.

## Pendiente de otras firmas (fuera de mi oficio)

Nadie ha oído el audio (lo dice la línea de tiempo); la mezcla la firma sonido. Color de acento cian junto a marcas (ΔE) queda pendiente del supervisor según la sección 3b del prompt.
