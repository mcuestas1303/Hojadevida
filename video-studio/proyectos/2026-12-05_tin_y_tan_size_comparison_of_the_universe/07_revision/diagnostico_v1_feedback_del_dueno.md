# Diagnóstico del piloto v1 tras el feedback del dueño (2026-12-06)

Pedido del Motor (commit 1f30d6a; método `MOTOR_DE_CONTENIDO.md`, 9b.2). Pieza medida: `9c3a2371982e`, 2517 fotogramas a
30 por segundo (83,9 s). Todo se midió sobre el render y la línea de tiempo ya hechos: 0 créditos, sin render nuevo.

## a) Qué hace que «se vea cortado»

**No son cortes de cámara ni empalmes entre bloques.** En los 2516 pasos de fotograma a fotograma hay un solo salto
brusco de imagen: f2202→f2203 (el corte de cámara del cierre, 14 % del cuadro). Los bloques empalman sin salto.

**Es el arranque y frenada: ráfagas muy cortas de acción entre poses congeladas.** Medido como la parte del cuadro que
cambia de un fotograma al siguiente (a 320×180, umbral 12/255):

- 56,4 s de 83,9 (67 %) tienen menos del 2 % del cuadro en movimiento, en tramos de 1 s o más.
- Hay 53 ráfagas de movimiento; la mediana dura 0,2 s. La imagen pasa de quieta a movida o al revés 106 veces: una
  cada 0,8 s. Eso es lo que se lee como «cortado»: golpe, congelado, golpe, congelado.
- 13 golpes en 84 s: 1,5 por cada 10 s. Entre golpe y golpe pasan casi siempre 9 a 10 s (f224→f522, f878→f1160,
  f1160→f1476, f1548→f1842, f1940→f2200) y después del último hay 10,5 s sin ninguno.

Tramos peores (los tres personajes en la misma pose; solo se mueve un objeto chico o el humo):

| Fotogramas | Dura | Qué se ve |
|---|---|---|
| f52–f120 | 2,3 s | Nada cambia justo después del gancho (ya anotado en pendientes) |
| f296–f472 | 5,9 s | **Paso de Marte:** Tin y Tan fijos en pose de vuelo, el rival de pie; cruzan el descapotable, la camioneta y Marte (71 a 227 px de ancho en 1920) |
| f488–f602 | 3,8 s | Llegada a Júpiter |
| f962–f1159 | 6,6 s | Heliopausa: los tres idénticos mientras cruza la sonda |
| f1248–f1397 | 5,0 s | Nube de Oort |
| f2206–f2516 | 10,3 s | Cierre |

**Quién lo provocó.** Animación (Producción): el banco tiene una sola pose de espera por personaje y el vuelo es una
pose fija (ya observado por animación v1, A3, y dejado como no bloqueante). El Motor: 6–7 s por parada con una sola
jugada. El método: ningún control mide cuánto tiempo está quieta la imagen; las cinco firmas lo vieron y pasó.

Es una lectura de las medidas; el dueño no dijo en qué fotogramas lo vio cortado. La voz suma al efecto: líneas de 3 a
4 palabras separadas por silencios.

## b) Tramos sin voz (más de 1,5 s)

La voz ocupa 40,9 s de 83,9 (49 %). Silencios de voz:

| Fotogramas | Dura | Dónde |
|---|---|---|
| f48–f100 | 1,7 s | Tras el gancho |
| **f125–f520** | **13,2 s** | **De la Tierra a Júpiter: telescopio, descapotable, camioneta y Marte (f361–f461) pasan sin una palabra** |
| f900–f960 | 2,0 s | Tras la estrella gigante |
| f1150–f1200 | 1,7 s | Tras la heliopausa |
| f1327–f1390 | 2,1 s | Nube de Oort |
| f1474–f1565 | 3,0 s | «Count the hits» → Vía Láctea |
| f2087–f2150 | 2,1 s | Antes de la luz más antigua |
| f2194–f2258 | 2,1 s | Corte de cámara del cierre |
| f2308–f2517 | 7,0 s | Cierre (firma del lápiz) |

Suma: 34,9 s. Nueve tramos pasan el tope de 1,5 s que propone 9b.2; sin contar el cierre, ocho.

## c) Voz con emoción

**Lo que da el motor local (Kokoro, 0 créditos):** 19 voces en inglés instaladas (11 de mujer, 8 de hombre) y la
velocidad. No tiene mando de emoción ni de énfasis: la entonación sale del texto y la puntuación. Cambiar de voz o
acelerar no da el «boom». El piloto usó `am_fenrir` y `af_sarah` por orden del Motor.

**Lo que el dueño ya aprobó y no se usó en el piloto:** Kevin (Tin) y Zelda (Tan), `seed_audio` de Higgsfield, con
`atempo` 1,10 (`canales/nostalgia-tin-y-tan/voces.md`, 2026-11-21; de Kevin dijo: «tiene una energía más encendida al
hablar»). Ya está conectado, no pide instalar nada. Cotizado hoy: 30 palabras (≈ 12 s) = **1,2 créditos**. Un guion de
≈ 170 palabras: ≈ 7 créditos. Saldo: 856 créditos.

**Otras, que piden algo del dueño:**

| Opción | Qué pide | Costo | Estado |
|---|---|---|---|
| Gemini TTS (acepta indicación de tono en el texto) | Una llave de API que crea el dueño | ≈ US$0,0135 por minuto (`voces.md`, sin revisar hoy) | Sin probar; el nivel gratis deja a Google usar los textos |
| ElevenLabs | Crear cuenta y plan pago (el gratis no permite uso comercial) | Sin cotizar | Descartada antes por eso |
| Modelo local expresivo | Instalar; la máquina no tiene tarjeta gráfica | 0 créditos, lento | Sin probar |

**Recomendación (RETIRADA el mismo día, ver c2):** prueba de 10–15 s con Kevin y Zelda (1,2 créditos, una sola generación) al lado de la misma prueba
con Kokoro (gratis). El dueño oye las dos y decide.

**Puerta propuesta en el método 2 (paso nuevo, antes de la medida en seco):** la voz va antes del render porque el
largo de cada línea fija los tiempos. Se arma `05_audio/prueba_de_voz.wav` (gancho + una parada, 10–15 s) y el dueño la
oye. Su sí se guarda en `05_audio/voz_escuchada.json` con el sha256 de la prueba, las voces y la velocidad.
`control_de_voz.py` da NO PASA si falta ese registro o si las voces de la pieza no son las de la prueba; con eso
`control_previo.py` no llega a LISTO PARA EL RENDER. La firma de sonido sigue midiendo niveles; la emoción la firma el
dueño una vez por molde de voz, no por video.

## c2) Corrección: la recomendación de voz no tenía medida detrás

El dueño dijo que no a la prueba: «Te dije que no porque no habías hecho la investigación». Tenía razón: propuse a
Kevin y Zelda por una frase suya de noviembre, sin medir nada. Hecha la medida (0 créditos, `herramientas/medir_voz.py`,
las medidas de `estudios/2026-12-06_voz_medidas_de_la_emocion.md`, sección 3.3; el medidor da los mismos números que
el estudio del 12-05 en las cinco voces comparadas), la recomendación no se sostiene:

| Voz | Rango de tono (semitonos) | Desviación de tono | Variación de intensidad (dB; p95−p10) | Pausas (% del tiempo) | Brillo (dB) |
|---|---|---|---|---|---|
| Tin, Kokoro `am_fenrir` (12 líneas del piloto, mediana) | 13,4 | 4,45 | 4,4; 12,8 | 0 dentro de la línea | −7,0 |
| Tin, Kevin `seed_audio` (5 líneas seguidas, 21 s) | 14,0 | 4,79 | 5,1; 14,4 | 24 | −10,2 |
| Tan, Kokoro `af_sarah` (10 líneas del piloto, mediana) | 13,5 | 4,31 | 4,5; 13,5 | 0 dentro de la línea | −6,9 |
| Tan, Zelda `seed_audio` (3 líneas seguidas, 12 s) | 9,0 | 3,05 | 5,9; 17,3 | 39 | −10,4 |

Qué dicen (es lectura de medidas; los textos no son los mismos y nadie lo ha validado al oído):

1. **Dentro de cada línea, Kokoro no es más plana de tono que las voces de pago.** Zelda mueve el tono menos que
   `af_sarah`. Cambiar de motor no garantiza el «boom».
2. **Lo plano del piloto está entre líneas: todas suenan igual.** En Tan, el rango de tono cambia 0,7 semitonos de una
   línea a otra, la variación de intensidad 0,3 dB y el registro 0,9 semitonos: la pregunta del gancho, la duda y la
   llamada a suscribirse salen con la misma energía. En Tin, 2,5, 0,4 y 1,7.
3. **Kevin y Zelda se distinguen por intensidad y pausas, no por tono:** más diferencia entre lo fuerte y lo suave
   (14–17 dB frente a 13) y pausas (24–39 % del tiempo). El piloto cortó cada línea al ras y la soltó sola.
4. **Parte es del guion y del montaje, no del motor:** líneas de 3 a 4 palabras, sin pausa interna, todas con la misma
   forma (pregunta corta de Tan, dato de Tin).

Límites: el medidor es de autocorrelación simple y puede saltar de octava (las líneas 02 y 14 de Tin dan 180 Hz y la
11 da 20,6 semitonos: sospechosas). Ninguna medida tiene corte validado; solo informan.

Qué sigue, según el orden del estudio (5.5) y sin créditos: grabar el neutro de Tin y de Tan con Kokoro, generar las
fichas del banco con dos o tres escrituras y medir si algo se mueve respecto al neutro. Lo arranca el Motor con la
partitura emocional; Producción pone el medidor y las generaciones locales.

### Corrección a c2 (mismo día, al ajustar el medidor)

Una línea con menos de ≈ 1,5 s de voz no da una medida de tono fiable, y **16 de las 22 líneas del piloto no llegan**
(las diez de Tan duran 0,7 a 1,2 s de voz). Las cifras de Tan de arriba (0,7 semitonos, 0,3 dB, 0,9 semitonos entre
líneas) salen de líneas no medibles: no se sostienen como medida. Con las seis líneas medibles de Tin el resultado se
mantiene (el rango de tono cambia 0,5 semitonos de una línea a otra). Lo que sí queda firme: líneas tan cortas no dejan
medir ni dan lugar a que la voz se mueva. El nivel de cada línea (`nivel_db`) solo se puede comparar sobre la salida
cruda del motor; los archivos del piloto están recortados.

Medida tramo por tramo de toda la pieza: `herramientas/partitura_medida.py` (el piloto quedó como caso fallido en
`herramientas/casos_fallidos/2026-12-06_piloto_universo_v1_partitura/`). Mezcla: la música queda 18,6 LU bajo la voz
mientras hay voz y a −30 LUFS en los silencios de voz (14 LU bajo la voz): en los 13,2 s sin voz no sube nada.

## d) Costo de una versión 2

**Se conserva:** los fondos reales y las láminas, los personajes, la paleta, las tarjetas, las jugadas del banco, el
montaje y todos los controles. **No se conserva ningún fotograma:** con ritmo y guion nuevos cambia el tiempo de cada
cuadro, así que se renderiza todo otra vez.

**Hay que construir (método y banco, no solo el video):**

1. Segunda pose de espera y vuelo con movimiento por personaje.
2. Control de imagen quieta (tope de segundos con menos del 2 % del cuadro en movimiento) y golpes por 10 s, con su
   caso fallido: el v1.
3. Tope de silencio de voz en `control_de_voz.py`, con su caso fallido: el v1.
4. Cruce de tarjetas contra objetos en `control_de_textos.py` (deuda ya anotada).
5. La puerta de la prueba de voz.

| Concepto | Estimado |
|---|---|
| Créditos | 0 con Kokoro; ≈ 8,5 con Kevin y Zelda (1,2 de la prueba + ≈ 7 del guion). Una generación por pieza |
| Máquina | ≈ 2,5 a 3 h: 4 a 6 medidas en seco (≈ 3,5 min cada una), un render largo (≈ 1,9 s por fotograma: 60 a 80 min para 60–84 s de video), control con imagen (15 min), mezcla y composición (25 min) |
| Firmas | Cinco oficios completos, porque hay escenas y poses nuevas: 300 a 480 k (el v1 costó 116 k continuidad, 264 k animación+fotografía+edición, 104 k sonido). Cada vuelta corta de corrección: ≈ 35 k |
| Trabajo de Producción (guion del motor, poses, controles) | Sin medida propia; el v1 se fue en vueltas que estos controles evitan |

Depende de la orden nueva del Motor: la duración y el número de golpes cambian el render y la voz en proporción.
