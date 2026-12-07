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

**Recomendación:** prueba de 10–15 s con Kevin y Zelda (1,2 créditos, una sola generación) al lado de la misma prueba
con Kokoro (gratis). El dueño oye las dos y decide.

**Puerta propuesta en el método 2 (paso nuevo, antes de la medida en seco):** la voz va antes del render porque el
largo de cada línea fija los tiempos. Se arma `05_audio/prueba_de_voz.wav` (gancho + una parada, 10–15 s) y el dueño la
oye. Su sí se guarda en `05_audio/voz_escuchada.json` con el sha256 de la prueba, las voces y la velocidad.
`control_de_voz.py` da NO PASA si falta ese registro o si las voces de la pieza no son las de la prueba; con eso
`control_previo.py` no llega a LISTO PARA EL RENDER. La firma de sonido sigue midiendo niveles; la emoción la firma el
dueño una vez por molde de voz, no por video.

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
