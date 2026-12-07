# Voz de nivel alto sin costo (estudio del Motor)

> **Fecha de lectura:** 2026-12-07 (se anota junto a las entradas del 2026-12-08 de `REGLAS_CEREBRO.md`).
> **Pedido del dueño:** «No hay q buscar una alternativa para llegar a ese nivel de voz sin costo». La vara es la prueba
> que oyó en ElevenLabs (un pasaje entero en una sola toma, voz de narrador de biblioteca).
> **Qué es esto:** lectura en la web hecha por un ayudante del Motor, con un extractor automático. **Nada se instaló,
> nada se probó, no se abrió ninguna cuenta.** Las cifras hay que confirmarlas a ojo en la fuente antes de decidir.
> Amplía y corrige `estudios/2026-12-05_alternativas_de_voz.md`.
> Marcas: **[L]** leído ese día en la fuente · **[2]** de segunda mano · **[J]** juicio, sin dato.

## 1. Lo que importa para decidir

1. **Ningún modelo local con licencia libre iguala hoy a la voz más nueva de ElevenLabs.** El mejor con licencia
   limpia queda cerca de la generación anterior de ElevenLabs [L, tabla de la sección 2].
2. **El plan gratuito de ElevenLabs no sirve para publicar**, ni con atribución: «The free plan does not include a
   commercial license and cannot be used for any commercial purpose» [L]. Lo generado en esa prueba se queda de vara.
3. **Lo más cercano a ese nivel a costo cero está en la nube**, en dos servicios con nivel gratuito: Speechify (API) y
   Gemini (Google AI Studio). Los dos quedan por encima de la generación anterior de ElevenLabs en la tabla a ciegas.
   Los dos piden que el dueño abra la cuenta y acepte los términos.
4. **Parte de lo «cortado» del piloto no es el motor sino el método:** se generó frase por frase. Pasar la voz local
   actual (Kokoro) a pasaje entero por personaje es gratis y no instala nada nuevo; su techo de calidad es bajo.
5. **Sin medir:** qué modelo de ElevenLabs usó la voz que oyó el dueño. Si fue el más nuevo, la distancia con lo local
   es grande.

## 2. Calidad, medida por terceros

Artificial Analysis, arena de voz a ciegas, 109 modelos, puntos Elo [L]. La página no da fecha de corte y mide frases
sueltas, no un pasaje ni un diálogo. https://artificialanalysis.ai/text-to-speech/arena?tab=leaderboard

| Puesto | Modelo | Elo | ¿Se puede usar gratis y publicar? |
|---|---|---|---|
| 2 y 4 | Eleven v4 Turbo / Eleven v4 | 1346 / 1339 | No (de pago) |
| 6 | Speechify Simba 3.5 | 1298 | Nivel gratuito de la API con uso comercial; falta saber si incluye este modelo |
| 8 | Gemini 3.8 Flash TTS | 1286 | Nivel gratuito; los términos no prohíben el uso comercial |
| 9 | Fish Audio Drama 3 | 1281 | Dudoso, y no cabe en un equipo normal |
| 12 | Gemini 3.8 Flash-Lite TTS | 1267 | Igual que el puesto 8 |
| 24 | Eleven v3 | 1194 | No (de pago) |
| 27 | Ming-3.0-tts 0.5B | 1180 | Sí: licencia MIT, local |
| 51 | Phonon 31M (inglés) | 1105 | Sí: Apache 2.0, local, corre en un portátil |
| 72 | **Kokoro 82M** (la del piloto) | 1060 | Sí |
| 85 | Azure Neural | 1034 | No mejora a Kokoro |
| 90 | Chatterbox | 1022 | Sí, pero retirado y con marca de agua |

Sin puesto en esa tabla: Dia, Dia2, Orpheus, Sesame CSM, Qwen3-TTS, Maya1, Kyutai. La tabla de TTS Arena de Hugging
Face no se pudo leer.

## 3. Servicios con nivel gratuito

| Servicio | Nivel gratuito | ¿Canal que monetiza? | Fuente |
|---|---|---|---|
| **Speechify (API)** | 500 000 caracteres al mes, sin tarjeta [L] | **Sí**: «The first 500,000 characters each month are free, commercial use included» [L]. Ojo: su aplicación «Studio» es otra cosa y no da ese derecho [2] | https://speechify.ai/text-to-speech-api |
| **Gemini (Google AI Studio)** | Gratis en sus modelos de voz Flash y Flash-Lite [L]; cuota sin publicar, en foros se habla de 10 pedidos al día [2] | **No lo prohíbe** [L]. En el nivel gratuito Google usa lo enviado para mejorar sus productos | https://aistudio.google.com/docs/pricing · https://aistudio.google.com/docs/terms |
| Azure Speech | 500 000 caracteres al mes [L] | Sin restricción a la vista; términos sin leer. No mejora la calidad | https://azure.microsoft.com/en-us/pricing/details/cognitive-services/speech-services/ |
| ElevenLabs | 10 000 créditos al mes [L] | **No** [L] | https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform.md |
| Cartesia | 20 000 créditos al mes [L] | **No**: uso comercial desde 5 dólares al mes [L] | https://cartesia.ai/pricing |
| Edge TTS (acceso no oficial) | — | Sin licencia clara; descartado | — |

Sin verificar: OpenAI, Hume, Resemble. PlayHT cerró [2].

## 4. Modelos locales con licencia que permite publicar

| Modelo | Licencia | Equipo que pide | Lo que aporta | Voces |
|---|---|---|---|---|
| **Kokoro v1** | Apache 2.0 | Procesador | Ya se usa. Trozos de hasta unos 510 fonemas; sin emoción ni etiquetas | 54 con nombre |
| **Phonon 31M** | Apache 2.0 | Portátil, sin tarjeta | Sube de puesto sobre Kokoro; parte el texto por frases (la entonación no se arrastra) | Unas 100 |
| **Ming-3.0-tts 0.5B** | MIT | **Sin publicar** (probado por sus autores solo en tarjetas enormes) | Emoción explícita y 14 etiquetas; el mejor puesto con licencia limpia | Dos inglesas incluidas; voz por descripción |
| **Qwen3-TTS** | Apache 2.0 el código | 6 a 8 GB de memoria gráfica [2] | Estilo por instrucción escrita; pasajes largos | Dos inglesas, masculinas; voz por descripción |
| Dia2 | Apache 2.0 | Tarjeta reciente | Dos personajes en una misma toma, hasta 2 minutos | Cambian si no se fijan con un clip |
| Orpheus 3B | Apache 2.0 | Sin publicar | Etiquetas de risa, suspiro | Ocho con nombre |
| Chatterbox | MIT | Liviano | Retirado desde agosto de 2026; marca de agua inaudible; pide clip de referencia | — |

**No sirven para un canal que monetiza:** F5-TTS, XTTS-v2, Fish Speech / OpenAudio, Higgs Audio v3, Breeze TTS 2,
IndexTTS-2 (licencias no comerciales o con permiso aparte) y VibeVoice (Microsoft lo desaconseja para uso real y mete
un aviso audible).

**Equipos del estudio:** el portátil donde corre el Motor tiene procesador de dos núcleos y tarjeta antigua: solo le
caben Kokoro y Phonon. El PC de escritorio (GTX 1070 Ti, 8 GB) es el único candidato para Ming o Qwen3-TTS, y las
versiones nuevas de PyTorch ya no admiten esa tarjeta [2]. Nadie ha publicado pruebas en ese equipo.

**Clonar voces:** fuera. Ninguna voz de biblioteca de ElevenLabs se usa como clip de referencia. La vía limpia es una
voz incluida o una voz creada por descripción escrita.

## 5. Orden recomendado por el Motor

1. **Hoy, sin instalar ni abrir nada:** Producción genera la voz local actual por **pasaje entero por personaje**
   (no frase por frase) y se mide con la misma vara. Dice cuánto del problema era el método.
2. **Prueba de oído con el mismo pasaje del piloto** en los dos servicios gratuitos: Speechify (API) y Gemini.
   Necesita que el dueño abra cada cuenta. Antes de publicar nada con ellos, leer completos sus términos.
3. **Camino sin depender de nadie:** Ming-3.0-tts o Qwen3-TTS en el PC de escritorio. Es instalar un programa nuevo:
   necesita el sí del dueño, y no hay garantía de que corra en esa tarjeta.
4. **Se cambia de voz solo si gana a ciegas** contra la actual, y si aguanta la transformación de voz de los universos
   (condiciones de la sección 6b del estudio del 2026-12-05).

## 5b. Primera prueba en Gemini (2026-12-07, con la cuenta de Google del dueño, 0 dólares)

Hecha por el Motor en Google AI Studio, pantalla de texto a voz, sin clave de API ni tarjeta. Modelo que mostró la
página: `gemini-3.8-flash-tts` [L]. Mismo pasaje que la prueba de ElevenLabs (Júpiter a la heliopausa, 262 caracteres).

| Prueba | Cómo | Resultado |
|---|---|---|
| Narrador | Un bloque, una voz de la casa («Fola») | Generó; 21 s |
| **Diálogo** | Ocho bloques alternados, dos voces de la casa («Fola» pregunta, «Rami» responde), **una sola generación** | Generó; 21 s. **Confirmado: hace dos personajes en una misma toma** |

**Lo que falta:** el Motor no puede oírlas (no se bajó ningún archivo): **el juicio de oído es del dueño**. Sin medir
pausas ni entonación. Sin probar: estilo por bloque, etiquetas de expresión, voz diseñada por descripción, la cuota
diaria real y si una voz se mantiene idéntica de un video a otro. Las voces «Fola» y «Rami» fueron las que la página
puso por defecto, no una elección para Tin y Tan.

**Juicio del dueño (2026-12-08):** «Llega al nivel» (cita en `REGLAS_CEREBRO.md`).

## 5c. Condiciones de Gemini leídas en sus páginas (2026-12-07; no es revisión legal)

Fuentes: https://aistudio.google.com/docs/terms (vigentes desde el 2026-03-23) ·
https://aistudio.google.com/docs/speech-generation · https://aistudio.google.com/docs/rate-limits

| Asunto | Lo que dice [L] | Qué implica |
|---|---|---|
| Uso comercial | No hay prohibición. «Google won't claim ownership over that content». El servicio es «for professional or business purposes, not for consumer use» | Se puede publicar; la responsabilidad del uso es del estudio |
| Datos en el nivel gratuito | Google usa lo enviado y lo generado para mejorar sus productos; revisores humanos pueden leerlo. «Do not submit sensitive, confidential, or personal information» | **Ningún secreto de universo ni dato personal va en un texto de voz** antes de publicarse el video |
| **Menores** | «You also will not use the Services as part of a website, application, or other service … directed towards or is likely to be accessed by individuals under the age of 18» | Lectura dudosa para un video. **La línea infantil no usa Gemini** hasta aclararlo; la decide el dueño con la psicóloga y el experto en reglas del canal |
| Personajes por toma | Hasta **2** con voces de la casa | Tin y Tan caben; un narrador además de ellos va en otra toma |
| Voces | 30 con nombre, más una biblioteca ampliada | Hay de dónde elegir sin clonar a nadie |
| Dirección | Estilo por turno y etiquetas dentro del texto (pausa corta, risa) | Sirve a la partitura emocional: una emoción por tramo |
| Salida | WAV, 24 kHz, mono | — |
| Cuota gratuita | **No publicada** para los modelos de voz; se ve por cuenta en https://aistudio.google.com/rate-limit | Sin esto no se sabe cuántos videos al día aguanta |
| Sin leer | La política de usos prohibidos, la marca de agua, el largo máximo por pedido, las reglas para espectadores de Europa | Pendiente antes de publicar |

**Riesgo de fondo:** un nivel gratuito cambia sin aviso. La voz local por pasaje entero queda como respaldo.

## 5d. Automatización, cobro y primera pareja de voces (2026-12-07)

El dueño puso dos condiciones: no perder automatización y que no cobren (cita en `REGLAS_CEREBRO.md`).

- **Cobro:** la prueba se hizo con la página diciendo «No API key selected», sin tarjeta. La misma página ofrece
  «Link a Paid Key» para ver más voces: **eso no se hace**. Sin clave de pago enlazada no hay a qué cobrar [J: así lo
  muestra la página; la regla exacta de facturación no se leyó].
- **Automatización:** el mismo modelo se llama por programa (API) con hasta dos voces por pedido y estilo por turno
  [L, sección 5c]. Falta: que el dueño cree una clave **gratuita**, que Producción escriba el programa, y comprobar la
  cuota gratuita de esa vía (sin publicar). Hasta entonces la página es solo para probar.
- **Voces estables:** se probaron voces de la lista de 30 con nombre documentada para la API, no de la biblioteca
  ampliada (parte de ella pide clave de pago).
- **Pareja A generada** (mismo pasaje, una toma, 21 s): Tan = «Kore» (firme, tono medio), Tin = «Puck» (animado, tono
  medio). Elegidas por su descripción escrita contra el perfil de la sección 6b del estudio del 2026-12-05; **el Motor
  no las oyó**. Otras de la lista por probar: para Tan, «Leda» (juvenil, tono alto) y «Zephyr» (brillante, tono alto).

**Juicio del dueño (2026-12-08):** «aprobadas las dos» (Tan = Kore, Tin = Puck).

## 5e. Primera generación por programa (2026-12-07, clave gratuita del dueño, 0 dólares)

La clave la creó el dueño y vive como variable de su usuario de Windows (`GEMINI_API_KEY`); no está en ningún archivo
ni en el repositorio. Prueba del Motor con un programa de un solo uso (fuera del repositorio):

| Qué | Resultado |
|---|---|
| Llamada | `POST https://generativelanguage.googleapis.com/v1beta/interactions`, modelo `gemini-3.8-flash-tts`, ocho turnos con `speech_metadata` (quién habla y un estilo por línea), dos voces en `speech_config.speakers` |
| Respuesta | Audio WAV en 8,9 s; 24 kHz mono; 1,1 MB |
| Duración | 23,1 s (las mismas ocho frases en el piloto: 15,7 s de voz en ocho archivos repartidos en 21 s) |
| Pausas entre frases | Once, de 0,24 a 0,74 s; ninguna de 1 s o más |
| Consumo que informa el servicio | 68 fichas de texto y 578 de audio |
| Texto dicho | Oído con Whisper por tramos de 4 s: 50 palabras reconocidas, el contenido coincide a grandes rasgos. **Sin comprobar palabra por palabra** (el corte por tramos parte frases): eso lo hace `revisar_voz.py` en Producción |

**Lo que confirma:** la voz aprobada se genera sin página y sin manos, con un estilo por línea que puede salir de la
partitura. **Lo que no:** la cuota diaria (una sola llamada no la muestra), si la voz sale idéntica en dos llamadas,
el control fino del ritmo, y si el estilo escrito se oye como se pidió (juicio de oído del dueño).

**Juicio del dueño (2026-12-08):** a si los estilos por línea sonaban como quería: «Sí, así».

## 5f. Cuota gratuita, leída en la página de límites de la cuenta (2026-12-07)

Página «Límite de frecuencia» de AI Studio, nivel gratuito [L]. Leída en un proyecto del dueño; el límite es **por
proyecto y por modelo**. Sin comprobar que el proyecto nuevo de la clave muestre lo mismo.

| Modelo de voz | Pedidos por minuto | Fichas de entrada por minuto | **Pedidos por día** |
|---|---|---|---|
| Gemini 3.8 Flash TTS (el aprobado) | 3 | 10 000 | **10** |
| Gemini 3.8 Flash Lite TTS | 3 | 10 000 | 10 |
| Gemini 3.1 Flash TTS | 3 | 10 000 | 10 |
| Gemini 2.5 Flash TTS | 3 | 10 000 | 10 |

**Qué implica para producir en masa:**
- El tope real son **10 pedidos al día** con el modelo aprobado. El diálogo de prueba (8 líneas, 23 s) gastó 68
  fichas de entrada: por tamaño, el guion entero de un video cabe de sobra en un pedido.
- Regla de diseño: **un pedido por video** (o por pasaje largo), nunca uno por frase. Eso coincide con lo que pide la
  vara de la voz (toma continua) y da hasta unos 10 videos al día **si ninguno se repite**. Cada reintento gasta uno.
- **Sin comprobar:** cuánto audio admite un solo pedido (la documentación no lo dice); si el modelo «Lite» suena igual
  con las mismas voces (daría otros 10 al día); a qué hora se renueva (la documentación general dice medianoche del
  Pacífico).
- Antes de generar se revisa el texto (tope de palabras, hechos, ortografía): un error de guion no debe costar un
  pedido.

## 6. Lo que no se pudo comprobar

Qué modelo entrega el nivel gratuito de Speechify, cuántas voces trae y si pide atribución; la cuota real de Gemini y
si hace dos personajes en una misma toma (juicio del ayudante, sin confirmar); los requisitos reales de Ming y de
Qwen3-TTS; los términos completos de cada servicio (se leyeron resúmenes, no es revisión legal); cómo cambia la
entonación de Kokoro entre trozos. Los niveles gratuitos cambian sin aviso: ninguna producción debe depender de uno
solo.
