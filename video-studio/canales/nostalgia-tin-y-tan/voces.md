# Prueba de voces · canal Tin & Tan

> **Voces vigentes desde el 2026-12-08: Tin = Puck · Tan = Kore** (Gemini `gemini-3.8-flash-tts`, nivel gratuito).
> Decisión del dueño, textual: «aprobadas las dos» (`REGLAS_CEREBRO.md`, 2026-12-08). Lo de abajo es la historia de
> cómo se llegó: Kevin y Zelda (2026-11-21) y las voces locales del piloto (2026-12-05) quedan sin efecto.

## Vigente (2026-12-08)

| Qué | Decisión |
|---|---|
| Voces | **Tin = Puck · Tan = Kore**, de las 30 voces con nombre del modelo. No se clona ninguna voz |
| Alcance | La línea de Tin y Tan **en inglés, universo de origen**. Sin decidir: otros universos, narrador y línea infantil (que no usa este servicio) |
| Cómo se pide | Por programa (herramienta de Producción), el guion o pasaje entero en un pedido, los dos juntos, con un estilo por línea en inglés tomado de la partitura (el dueño, al oírlo: «Sí, así») |
| Condiciones del dueño | No perder automatización y que no cobren: nunca se enlaza una clave de pago; la clave gratuita vive en el entorno de su equipo, no en archivos |
| Cuota | 10 pedidos al día y 3 por minuto (leída el 2026-12-07 en la página de límites de la cuenta) |
| Velocidad | **Sin acelerar:** sin `atempo` (`ritmo_voz` 1.0). El ritmo se pide en el estilo de cada línea, con objetivo de 150 a 190 palabras por minuto; la toma de prueba dio ≈ 176. Se mide en la toma de la pieza y, si sale del rango, se corrige en edición sin volver a generar. Decisión del Motor del 2026-12-08, a quien el dueño devolvió la pregunta («Eso lo decidis vos con base a la investigación»; `REGLAS_CEREBRO.md`). El 110 % del 2026-11-21 queda como elección para Kevin y Zelda |
| Respaldo | Voz local por pasaje entero si el servicio falla o cambia; no una factura |
| Fuente | `estudios/2026-12-08_voz_de_nivel_alto_sin_costo.md`, secciones 5c a 5f; `manual/16_bancos_de_emocion.md`, B.0 |

---

# Historia de la prueba de voces

> Empezó el 2026-11-21. Decide el dueño. Instalar o pagar cualquier cosa necesita su sí.

## Qué hay hoy en la PC del dueño

Solo las voces básicas de Windows: Mark, David y Zira en inglés; Raúl y Sabina en español. No hay ninguna librería
de voz instalada.

## Candidatas

| Letra | Voz | Licencia y costo | Qué pide | Nota |
|---|---|---|---|---|
| A | **Kokoro** | código abierto, Apache 2.0; local, gratis, se puede monetizar | instalar `kokoro` y PyTorch para CPU (~1 GB) | — |
| B | **Gemini TTS** | muy natural; unos US$0,0135 por minuto pagando | una llave de API | el nivel gratis permite a Google usar los textos |
| C | Windows Mark / David | incluidas en Windows | nada | solo para comparar |
| D | **`seed_audio` de Higgsfield** (agregada por este equipo) | 0,3 créditos por frase con el plan Plus (cotizado el 2026-11-20) | nada: ya está conectada | **verificar** en los términos de Higgsfield que permite uso comercial antes de elegirla |

Fuera por ahora: **ElevenLabs**, porque pide crear una cuenta y su opción gratis no permite uso comercial.

## Método (a ciegas)

1. El mismo texto de unos 60 s (por ejemplo, el guion de la prueba de 30 s más 4 líneas) con cada voz.
2. Archivos con letras (A, B, C, D) sin decir cuál es cuál; también se mezcla el orden.
3. Mismo volumen para todas (`postpro.py normalizar`, −14 LUFS) para que no gane la que suena más fuerte.
4. El dueño escucha, elige una para Tan y una para Tin, y recién entonces se revela qué voz era cada letra.
5. La elegida se anota en la línea **Voz:** de la ficha de cada personaje y en `../README.md`.

## Prueba en curso (2026-11-21, conversación «Generador de prompts»)

El dueño pidió hacer la prueba de sonido con Tin y Tan y eligió él mismo la voz a probar, sin prueba a ciegas.

| Fecha | Personaje | Voz | Texto | Créditos | Resultado |
|---|---|---|---|---|---|
| 2026-11-21 | Tin | Arthur (`30fc8796-ceb6-4a66-b3a7-4a145ef7f346`) | — | 0 | No se generó: el dueño cambió de voz antes y denegó la generación |
| 2026-11-21 | Tin | **Kevin** (`f1373f24-3b96-433f-9a68-e595810ef608`), `seed_audio`, ajustes por defecto | Las 5 líneas de Tin del guion del casete | 2,2 | ID `6ec0447b-6c43-4766-9a35-c4852b277c2d`, 21,8 s, `pruebas/voces/tin_kevin.wav`. Motivo del dueño: «tiene una energía más encendida al hablar». **Aprobada** |
| 2026-11-21 | Tan | **Zelda** (`b7aaea29-0c88-5925-90c0-8f66754cda53`), `seed_audio`, ajustes por defecto | Las 3 líneas de Tan del guion del casete | 0,8 | ID `86027f63-40fe-4a81-bdb3-4dd4b08e5483`, 12,5 s, `pruebas/voces/tan_zelda.wav`. **Aprobada** |

- Cotización del mismo día: las 5 líneas de Tin, 2,2 créditos; las 3 líneas de Tan, 0,8 créditos (el precio depende del largo del texto, no es fijo por frase).
- Uso comercial en Higgsfield: su centro de ayuda dice que no reclama propiedad de lo generado, audio incluido, ni restringe el uso comercial, y que no depende del plan ([fuente](https://higgsfield.ai/creator-hub/help-center/account-and-privacy/who-owns-my-generations-and-can-i-use-them-commercially), visto en resumen de buscador el 2026-11-21; conviene leer los términos completos antes de publicar).
- Total gastado en la prueba de voces: 3 créditos.

## Resultado (2026-11-21) — sin efecto desde el 2026-12-08

- **Tin: Kevin. Tan: Zelda.** Decisión del dueño, textual: «Ambas voces me gustan pero para el tipo de video necesita más energía y creo que eso se logra acelerando un poco la reproducción; tómalo en cuenta para cuando se esté trabajando».
- **Regla del canal:** la voz se acelera un poco en edición, sin cambiar el tono (`atempo` de ffmpeg) y sin volver a generar. Es gratis.
- Para elegir la velocidad se armó el diálogo completo en el orden del guion, con cada voz normalizada a −14 LUFS, a cuatro velocidades: `pruebas/voces/dialogo_tin_y_tan_velocidad_100.mp3` (original, 29,9 s), `_110` (27,2 s), `_115` (26,0 s) y `_120` (24,9 s). **Elegida por el dueño el 2026-11-21: 110** («me gusta 110»). Es la velocidad fija del canal: toda voz se acelera un 10 % en edición (`atempo=1.10`) y se normaliza a −14 LUFS.
- Los cortes entre líneas se hicieron por las pausas detectadas, sin escuchar el audio: conviene comprobar al oído que ninguna línea quedó cortada.
- Por probar más adelante (cuesta créditos, necesita autorización): el modelo tiene un ajuste propio de velocidad del habla (`speech_rate`) y otro de intensidad de la expresión; podrían dar más energía que acelerar en edición.
- Las voces de Windows, Kokoro y Gemini no se probaron: el dueño eligió directamente entre las de Higgsfield.

## Revisión técnica de las voces locales (Producción, 2026-12-05) — hoy solo respaldo

Orden del Motor. Voces: Tin = Kokoro `am_fenrir` a 1,0; Tan = `af_sarah` a 0,9; suplente de Tan `af_heart` a 0,9. Sin `atempo`.
Diálogo de prueba de 6 líneas (43 palabras), generado en local, 0 créditos. **Veredicto: apta con ajuste.** Nadie la ha
oído todavía con oído humano: esto mide, no escucha (naturalidad, acento y simpatía los decide el dueño).

| Prueba | Resultado |
|---|---|
| Palabras (`revisar_voz.py`) | 43 de 43, 0 diferencias, en las ocho variantes (normal, teléfono, universo −1 y −2 semitonos; con Sarah y con Heart) |
| Altavoz de teléfono (sin nada por debajo de 450 Hz ni por encima de 6,5 kHz) | Se entiende igual. Pierde ≈ 4,4 LU: un tercio de la energía de las dos voces está por debajo de 300 Hz. Tin pierde un poco más que Tan |
| Transformación por universo (−1 y −2 semitonos, 6 % más lenta, filtro de radio 300–3400 Hz) | Se entiende igual; se hace con `rubberband` de ffmpeg, sin regenerar |
| −14 LUFS | Con una sola pasada de `loudnorm` queda en −15,3 a −15,9 (el techo de pico lo frena). Con compresor suave y limitador antes: −14,1 LUFS, pico −2,0 dB, palabras intactas |
| Artefactos | `am_fenrir` y `af_sarah`: sin recortes, sin continua, sin chasquidos (Sarah: 3 muestras fuertes en dos eses). `af_heart`: eses y tes muy duras (120 saltos de muestra > 0,5; tres ráfagas en «universe», «So» y «tiny») |
| Separación entre las dos | Mediana de tono: Tin 137 Hz, Sarah 198 Hz (6,4 semitonos en este diálogo; el Motor midió 4,6 en texto largo), Heart 210 Hz (7,3). Pero Tin sube mucho cuando se emociona (su 10 % más agudo llega a 197 Hz, la mediana de Sarah): 25 a 31 % de los tramos caen del lado del otro. El timbre casi no las separa con Sarah (+75 Hz de centroide) y sí con Heart (+327 Hz) |
| Velocidad | Sin pausas entre frases salen a ≈ 213 palabras por minuto las dos. Confirmado: sin `atempo`. Si se quiere el objetivo del estudio de voz (182 y 172), hay que bajar la velocidad de Kokoro, no subirla |
| Volumen entre líneas | Normalizadas por pico quedan disparejas: hasta 2,9 dB entre líneas de la misma voz, y Tan ≈ 2 dB por encima de Tin |

**Ajustes para que quede apta (todos gratis, en edición):**

1. Cada línea se nivela por sonoridad (LUFS), no por pico, antes de armar el diálogo; Tin y Tan a ± 1 LU.
2. La mezcla final lleva compresor suave + limitador antes de `loudnorm`; se comprueba que mida −14 ± 0,5 LUFS.
3. `af_sarah` se queda como voz de Tan. `af_heart` solo entraría con un filtro de eses (de-esser); separa mejor por timbre,
   pero suena más dura en lo que más castiga un teléfono.
4. La separación Tin/Tan no se puede dar por buena con números: el dueño debe oírlas juntas en el teléfono. Si las confunde,
   primero se baja la expresividad de Tin en las líneas altas o se transforma a Tin −1 semitono; después se prueba Heart con de-esser.

Límites: no se midieron formantes ni naturalidad; el «teléfono» es un filtro, no un teléfono real.

