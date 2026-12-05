# Alternativas para abaratar la voz de los Shorts (estudio del Motor)

> **Fecha:** 2026-12-05 · **Pedido del dueño:** «hay que buscar alternativas para loopear la voz y bajar el costo por
> video sin perder la calidad». Candidato 8 de `costos/sistematizacion.md`.
> **Qué es esto:** lectura en la web de licencias, precios y políticas. **Nada se instaló ni se probó**: ningún dato de
> calidad o de velocidad está comprobado en el equipo del dueño. Probar o instalar necesita su sí.
> Marcas: **[L]** leído hoy en la fuente · **[2]** de segunda mano · **[M]** conocimiento general, sin leer hoy.

## 1. Lo que importa para decidir

1. **Hay voces locales con licencia que permite uso comercial y costo cero por video** (Kokoro, Chatterbox, Qwen3-TTS).
   Falta saber lo único que cuenta: si suenan igual de bien que la voz actual. Eso solo lo dice una prueba a ciegas.
2. **Las de pago más baratas cuestan centavos de dólar por Short** (≈ 0,005 a 0,04 dólares por 30 s). No se pudo comparar
   con Higgsfield porque no se tiene el precio en dólares de un crédito.
3. **Varias de las más conocidas no se pueden usar en un canal que monetiza:** XTTS-v2, F5-TTS y Fish Audio S2-Pro tienen
   licencia no comercial.
4. **YouTube no pone reparo a la voz sintética; lo pone a la plantilla.** La política de monetización no menciona voz
   sintética, pero sí excluye «AI-generated content made with generic or unoriginal templates giving the impression of
   mass production». Permite una serie con los mismos personajes si cada video tiene «a distinct storyline, focus, or
   concept», y la misma intro y cierre. **Esto pesa sobre toda la producción por tandas, no solo sobre la voz** (motor
   9d, condición Q4).
5. **No hay que declarar contenido sintético** en este caso: la obligación es para contenido realista; dos muñecos de
   palitos con voces que no imitan a nadie quedan fuera.

## 2. Voces locales (gratis por video)

Calidad: Artificial Analysis Speech Arena, modelos de pesos abiertos, leída el 2026-12-05 (puntos Elo). La tabla de TTS
Arena de Hugging Face no cargó.

| Modelo | Calidad | Licencia (código / pesos) | ¿Uso comercial? | Equipo | Voz fija y control | Instalar en Windows | Fuente |
|---|---|---|---|---|---|---|---|
| **Kokoro-82M** | 1060 [L] | Apache-2.0 / Apache-2.0 [L] | Sí | Corre en procesador [2] | 54 voces con nombre; las femeninas inglesas tienen nota A, las masculinas llegan a C+; solo se controla la velocidad [L] | Fácil [L] | https://huggingface.co/hexgrad/Kokoro-82M |
| **Chatterbox** | 1022 [L] | MIT / MIT [L] | Sí | Memoria no publicada; la versión Nano corre en procesador [L] | Controla emoción y ritmo; la voz se fija con un clip de referencia [L] | Media; Windows sin documentar. **Retirado desde agosto de 2026, sin mantenimiento**; marca el audio con una marca de agua inaudible [L] | https://github.com/resemble-ai/chatterbox |
| **Qwen3-TTS** | Sin dato en la tabla | Apache-2.0 el repositorio; pesos sin confirmar [L] | Probable; confirmar | Sin dato | Dos voces inglesas prefijadas, las dos masculinas; crea voz desde una descripción; emoción por instrucción [L] | Media [L] | https://github.com/QwenLM/Qwen3-TTS |
| **Pocket TTS** | Sin dato | MIT / CC-BY-4.0; cada voz, su licencia (sin leer) [L] | Con atribución; voces sin verificar | Solo procesador [L] | 26 voces; sin control de emoción | La más fácil: programa para Windows [L] | https://github.com/kyutai-labs/pocket-tts |
| Piper | Inferior [M] | GPL-3.0; cada voz, la suya [L] | Depende de la voz; las inglesas más usadas quedan fuera [L] | Procesador | Voces fijas | Fácil | https://github.com/OHF-Voice/piper1-gpl |
| Dia 1.6B | Sin dato | Apache-2.0 [L] | Sí | ≈ 4,4 a 7,9 GB de memoria gráfica [L] | La voz cambia en cada ejecución si no se fija semilla o clip [L] | Media | https://github.com/nari-labs/dia |
| Orpheus | Sin dato | Apache-2.0 [L] | Sí | Poco práctico en Windows [M] | Ocho voces con nombre y etiquetas de risa o suspiro [L] | Difícil | https://github.com/canopyai/Orpheus-TTS |
| XTTS-v2 | 917 [L] | Licencia pública de Coqui [L] | **No** | — | — | — | https://huggingface.co/coqui/XTTS-v2 |
| F5-TTS | Sin dato | MIT / CC-BY-NC [L] | **No** | — | — | — | https://github.com/SWivid/F5-TTS |
| Fish Audio S2-Pro | 1107 [L] | Licencia de investigación [L] | **No** sin licencia aparte | — | — | — | https://huggingface.co/fishaudio/s2-pro |
| Fish Audio Drama 3 | 1281, primero [L] | Licencia comunitaria [L] | Sí con ingresos anuales bajo 500 000 dólares [L] | Casi seguro no cabe en 8 GB [M] | Etiquetas de emoción | Sin verificar | https://github.com/fishaudio/fish-speech |

**Aviso sobre el PC de escritorio (GTX 1070 Ti):** las versiones nuevas de PyTorch ya no admiten esa generación de
tarjetas; haría falta fijar una versión anterior [2]. Nadie ha publicado pruebas de estos modelos en esa tarjeta.

## 3. Servicios de pago (30 s ≈ 450 caracteres)

| Servicio | Precio | 30 s de voz | Fuente |
|---|---|---|---|
| Gemini Flash-Lite TTS | 6 dólares por millón de fichas de audio hasta el 2026-12-31; 12 desde 2027; tiene nivel gratuito [L] | ≈ 0,0045 (0,009 en 2027) | https://aistudio.google.com/docs/pricing |
| OpenAI tts-1 / tts-1-hd | 15 / 30 dólares por millón de caracteres [L] | ≈ 0,007 / 0,014 | https://developers.openai.com/api/docs/pricing |
| Amazon Polly (neuronal / generativa) | 16 / 30 dólares por millón de caracteres [L] | ≈ 0,007 / 0,014 | https://aws.amazon.com/polly/pricing/ |
| ElevenLabs (Flash / Multilingual) | 0,04 / 0,08 dólares por mil caracteres; licencia comercial desde el plan de 6 dólares al mes [L] | ≈ 0,018 / 0,036 | https://elevenlabs.io/pricing/api |
| Google Cloud TTS | De 4 a 160 dólares por millón de caracteres según la voz [2] | ≈ 0,002 a 0,07 | https://cloud.google.com/text-to-speech/pricing |

Los términos de uso comercial de OpenAI, Google, AWS y Azure **no se leyeron**. Crear una cuenta o una clave en
cualquiera de ellos es del dueño.

## 4. Políticas de YouTube (fuentes oficiales, leídas el 2026-12-05)

| Qué dice | Fuente |
|---|---|
| Desde el 2025-07-15 la política de «contenido repetitivo» se llama «contenido no auténtico» e incluye lo repetitivo o producido en masa | https://support.google.com/youtube/answer/1311392 |
| Permitido: serie con los mismos personajes si cada video tiene «a distinct storyline, focus, or concept», y la misma intro y cierre | misma página |
| No permitido: contenido de IA con plantillas genéricas que den impresión de producción en masa | misma página |
| La declaración de contenido sintético obliga solo para contenido realista; lo animado o claramente no realista no la requiere | https://support.google.com/youtube/answer/14328491 |

## 5. Riesgos y controles

- **Clonar voces de terceros está fuera.** Los modelos que fijan la voz con un clip de referencia necesitan un clip
  propio o con licencia. Usar como referencia un audio de la voz actual depende de los términos de Higgsfield (sin leer).
- **Que la voz sea la misma en todos los videos:** voces con nombre, o el mismo clip y la misma semilla; anotar modelo,
  versión, voz y parámetros por personaje.
- **Controles automáticos posibles (subirían la voz al nivel 3 del inventario):** transcribir el audio y compararlo
  con el texto exacto; medir duración, silencios y sonoridad. `revisar_voz.py` ya existe: lo amplía Producción.

## 6. Recomendación del Motor

1. **Primero, lo que no necesita instalar nada** (ya en marcha): voces de la tanda en un solo lote, tope de palabras
   cumplido antes de generar y las dos líneas fijas generadas una vez.
2. **Después, una prueba a ciegas** con cinco guiones reales: la voz actual contra **Kokoro** (la más simple; su punto
   débil son las voces masculinas) y contra una segunda (**Qwen3-TTS** o **Chatterbox**). Mismo texto, misma sonoridad,
   orden al azar, sin etiquetas; escuchan el dueño y al menos dos oficios. Se mide además el error de transcripción.
3. **Solo se cambia si la alternativa empata o gana a ciegas** (condición Q1). Si ninguna pasa, la salida barata es un
   servicio de pago de centavos por video, que necesita cuenta y el sí del dueño.
4. **Necesita el sí del dueño:** instalar Kokoro y una segunda voz en el PC para la prueba (0 créditos, 0 dólares).

## 6b. Perfil de voz y condiciones de la prueba (Creador de personajes, 2026-12-05)

El dueño pidió revisar la voz con el Creador «porque debemos adecuarlo a la historia base de tin y tan».

| Personaje | Perfil de origen | No debe sonar a |
|---|---|---|
| Tin | Hombre joven, timbre medio y brillante, rápido, entusiasta: el que se lanza primero | Ardilla o niño, robot, locutor de anuncio, acento imitado de un pueblo real, voz de una persona real |
| Tan | Mujer joven, timbre medio, clara, con ironía: la que comprueba | Lo mismo |
| El rival | No tiene voz ni boca, en ningún universo | — |

- **Regla de los portales** (`personajes/universos/UNIVERSOS.md`): al cruzar es otro Tin y otra Tan, y lo primero que
  cambia es la voz. La voz de cada universo se haría a 0 créditos transformando la de origen.
- **Por eso la candidata tiene que pasar dos pruebas, no una:** (1) empatar o ganar a ciegas a las voces actuales
  (Kevin y Zelda, aceleradas un 10 %); (2) **aguantar la transformación**: bajarla 1 o 2 semitonos, frenarla o pasarla
  por un filtro de radio sin que se rompa.
- **Candidatas de Kokoro que encajan con el perfil** (a elegir de oído, no por la nota publicada): para Tan, `af_heart`
  y `af_bella`; para Tin, `am_puck`, `am_michael` y `am_fenrir` (las masculinas son el punto débil de Kokoro: si
  ninguna sirve para Tin, la prueba se repite con Pocket TTS o con una voz de pago solo para él).
- El Creador no recomienda generar una voz nueva por universo: costaría créditos y firma.

## 7. Lo que no se pudo comprobar

Calidad real de cada voz frente a la actual; rendimiento en la GTX 1070 Ti; la tabla de TTS Arena; los precios de Azure
y de Google Cloud en su página; los términos comerciales de los servicios de pago; las licencias de las voces de Pocket
TTS y de los pesos de Qwen3-TTS; el precio en dólares de un crédito de Higgsfield.
