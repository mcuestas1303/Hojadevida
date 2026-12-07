# 16 · Bancos de emoción: voz, música y efectos, expresión y pose

> **Pedido del dueño, textual (2026-12-06):** «tendría que haber una especie de banco de emociones, pero en las voces […]
> o más allá de un banco de emociones, tratar de entender cómo debe de variar la tonalidad a nivel de frecuencia o la
> medida que necesites evaluar para poder obtener esas sensaciones y esas reacciones en el público». Lo mismo para la
> música y los efectos, y para la gesticulación de los personajes. Calidad de estudio, «siempre con una lógica de
> producción en masa».
>
> **Qué es este capítulo:** el diseño de tres bancos con la misma forma, para que un programa los pueda leer. Un banco
> es un activo que se reutiliza: se llena una vez, se firma, y cada video solo lo cita desde su partitura emocional
> (`plantillas/partitura_emocional.md`).
>
> **Qué no es:** no hay ninguna entrada llena ni firmada todavía. No se generó audio ni imagen, no se instaló nada y no
> se gastaron créditos. Este capítulo es solo diseño.
>
> **De dónde sale cada cosa:** de los estudios del 2026-12-06 y de las medidas del repositorio. Cada cifra lleva su
> archivo y su sección. Abreviaturas: **voz** = `estudios/2026-12-06_voz_medidas_de_la_emocion.md` · **música** =
> `estudios/2026-12-06_musica_y_efectos_medidas_y_banco.md` · **gestic** =
> `estudios/2026-12-06_gesticulacion_y_actuacion_de_personajes.md` · **emo01** y **emo06** = `estudios/2026-12-06_emociones_01…`
> y `…_06…` · **nicho** = `estudios/2026-12-06_psicologia_del_nicho.md` · **diag** = el diagnóstico del piloto
> (`proyectos/2026-12-05_tin_y_tan_size_comparison_of_the_universe/07_revision/diagnostico_v1_feedback_del_dueno.md`).
>
> **Sellos:** **[investigación]**, **[oficio]** y **[hipótesis del equipo]**, como en el capítulo 14. Donde un estudio
> marca algo como hipótesis o «sin comprobar», aquí se conserva la marca.

## 0. Lo que hay que saber antes de usar un banco

1. **Los estudios dan direcciones, casi nunca números.** Dicen «sube», «baja» o «más variable» frente a una voz o una música neutra; no dicen «a partir de tanto hay entusiasmo» (voz §0.1; música §0, advertencia 1). Por eso las entradas guardan **direcciones** y un hueco «por calibrar». Los números llegan cuando una persona aprueba o rechaza piezas reales.
2. **Todo se mide contra el neutro, no contra un número fijo.** En voz, el neutro es una lectura aprobada de cada personaje en cada motor (voz §3.3 y §5.1). Sin neutro no hay banco de voz.
3. **Lo plano del piloto está entre líneas, no dentro de cada línea.** En Tan, de una línea a la siguiente el rango de tono cambia 0,7 semitonos, la variación de intensidad 0,3 dB y el registro 0,9 semitonos; en Tin, 2,5, 0,4 y 1,7 (diag, c2, punto 2). Por eso cada banco tiene dos medidas: la de la entrada sola y la del **contraste con el tramo anterior**. **[Corrección de Producción, 2026-12-06: 16 de las 22 líneas del piloto duran menos de 1,5 s de voz y no son medibles, las diez de Tan entre ellas; las cifras de Tan entre líneas no se sostienen como medida. Con las seis medibles de Tin el rango cambia 0,5 semitonos entre líneas. Lo firme: líneas tan cortas no dejan medir ni mover la voz.]**
4. **Medir no es oír ni ver.** Un programa descarta lo plano; no prueba que el público sienta lo buscado. Con actores profesionales el oyente acierta la emoción en torno a 55–65 % (voz §0.6 y §6). La última palabra es de una persona.
5. **Un banco reutiliza materiales, no videos.** Si dos videos seguidos suenan o se mueven igual de principio a fin, el banco está mal usado (música §7.2) y choca con la política de contenido no auténtico de YouTube (música §7.5).

---

## A. Reglas comunes a los tres bancos

### A.1 Identificador de cada entrada

| Banco | Forma del identificador | Ejemplo | Qué significa |
|---|---|---|---|
| Voz | `VOZ-Exx-n` | `VOZ-E14-3` | Perfil de voz de la emoción E14 a intensidad 3. Vale para todo personaje; cada personaje guarda su calibración dentro de la entrada |
| Voz, neutro | `VOZ-NEU-<personaje>` | `VOZ-NEU-tan` | La lectura de referencia del personaje en un motor. Es la primera entrada que se llena |
| Música | `MUS-Exx-n` | `MUS-E02-4` | Pista por capas para la emoción E02; la intensidad se consigue con las capas activas |
| Efectos | `SFX-<tipo>-n` | `SFX-GOLPE-2` | Efecto por tipo de golpe o de gesto; `n` es el número de toma o variante |
| Silencio | `SFX-SIL-n` | `SFX-SIL-2` | Un silencio con función: también es una entrada (sección C.4) |
| Expresión y pose | `GES-<personaje>-Exx-n` | `GES-tin-E05-4` | Cara, pose, transición y tiempo de ese personaje para E05 a intensidad 4 |
| Pose sin emoción | `GES-<personaje>-<uso>-n` | `GES-tan-ESPERA-2` | Poses de espera, de vuelo y de escucha (sección D.4) |

- **`Exx` es la emoción del catálogo de 38**, numerada en el orden de emo01 §2: E01 alegría … E12 deseo (familia 02), E13 miedo … E25 decepción (familia 03), E26 ternura … E38 melancolía agridulce (familia 04). **La numeración definitiva E01–E38 la fija `manual/15_manual_de_emociones.md`.** Comprobado el 2026-12-06: la lista de A.2 coincide con la de ese capítulo; si alguna vez difieren, manda él.
- **`n` en voz, música y gesto es la intensidad 1–5.** Si hace falta más de una variante del mismo nivel, se añade una letra: `GES-tin-E05-4b`. El estudio de gesto pide dos o tres variantes de pose por emoción (gestic §3.3 y §8.1).
- La plantilla de la partitura ya usa esta forma (`VOZ-E00-3`, `MUS-E00-3`, `GES-tin-E00-3`, `SFX-…`) en su sección 6. `E00` es el marcador de la plantilla, no una emoción.

### A.2 Lista provisional de identificadores (orden de emo01 §2)

- **Familia 02 (alegres y de energía):** E01 alegría · E02 entusiasmo · E03 diversión y humor · E04 sorpresa · E05 asombro · E06 apreciación estética · E07 admiración · E08 triunfo y orgullo · E09 interés y curiosidad · E10 anticipación · E11 satisfacción · E12 deseo, antojo.
- **Familia 03 (tensión y desagradables):** E13 miedo · E14 suspenso, tensión · E15 ansiedad · E16 horror · E17 ira e indignación · E18 asco · E19 tristeza · E20 vergüenza ajena · E21 envidia · E22 confusión · E23 aburrimiento · E24 culpa · E25 decepción.
- **Familia 04 (cálidas, sociales y de calma):** E26 ternura · E27 conmoverse · E28 amor, afecto · E29 empatía y compasión · E30 nostalgia · E31 pertenencia · E32 gratitud · E33 esperanza · E34 inspiración y elevación · E35 alivio · E36 calma · E37 confianza · E38 melancolía agridulce.

E23 (aburrimiento) y E25 (decepción) son lo que el video debe evitar (emo01 §2, filas 23 y 25): no se llenan como
objetivo de voz ni de música; en gesto solo sirven para la actuación de un personaje, nunca como tono del video
(gestic §7.2).

### A.3 Intensidad 1–5

Es la misma escala de la partitura (`plantillas/partitura_emocional.md`, sección 2): **1 calma · 2 atención · 3 interés
activo · 4 excitación · 5 pico**. Una entrada no tiene que existir en los cinco niveles: cada emoción se llena en los
niveles que su naturaleza permite (la calma vive en 1–2; el triunfo, en 4–5). Qué cambia al subir de nivel:

- **Voz:** cuánto se aleja del neutro cada medida (sección B). Qué tanto es «un nivel» está por calibrar.
- **Música:** cuántas capas suenan, y con ellas la sonoridad y la densidad de ataques (sección C).
- **Gesto:** amplitud, velocidad y permanencia a la vez. Excepción con respaldo: **la tristeza no gana con más amplitud**; sube con más lentitud, menos braceo y más hundimiento (gestic §8.4: investigación para la excepción, hipótesis del equipo para la escala).

### A.4 Ficha mínima: campos que llevan las tres

| Campo | Qué se escribe | Obligatorio |
|---|---|---|
| `id` | Como en A.1 | sí |
| `emocion`, `intensidad` | `Exx` y 1–5 (los efectos llevan `tipo` y las emociones para las que sirven) | sí |
| `que_se_busca` | La sensación en el público, en una frase, y en qué tipo de tramo se usa | sí |
| `no_debe_parecer` | La confusión vecina que hay que evitar (calma → aburrida; entusiasmo → gritona; picardía → sarcasmo hiriente: voz §5.2) | sí |
| `objetivo` | Las medidas con su dirección (↑ ↓ ↔) y su intervalo, o «por calibrar» | sí |
| `contraste` | Qué debe cambiar frente al tramo anterior | sí |
| `fuente` | Código de fuente del estudio (V1…, F16…, G3…) o «hipótesis del equipo» | sí |
| `como_se_obtiene` | Cómo se pide al motor, cómo se sintetiza o cómo se dibuja | sí |
| `apto_para` | acción · infantil · anuncio | sí |
| `tipo_de_video` (solo voz, desde el 2026-12-08) | diálogo de personajes · narrador · promocional · infantil (B.0) | sí en voz |
| `origen` y `licencia` | De dónde sale, licencia, crédito exigido, prueba y fecha (A.5) | sí |
| `creo`, `fecha` | Qué oficio la creó | sí |
| `medida` | Programa, versión y resultado obtenido | sí |
| `visto_u_oido_por` | La persona que la escuchó o la vio, la fecha y su frase textual. Un agente no oye | sí para firmar |
| `firmas` | Oficio, veredicto, sha256 (12 primeros) del archivo, fecha | sí para citarla |
| `estado` | `borrador` · `medida` · `firmada` · `retirada` | sí |

### A.5 Licencia y origen

- **Nada entra al banco sin ficha de licencia con prueba y fecha** (música §9.1, regla 12; música §7.6, punto 1).
- **Origen propio primero:** la síntesis por código del estudio no tiene tercero (música §7.4, última fila). Kokoro es local y Apache-2.0 (`estudios/2026-12-05_alternativas_de_voz.md` §2).
- **El campo `licencia` bloquea lo no comercial:** una pista CC BY-NC no entra en un canal que monetiza; una CC BY entra solo con su crédito escrito (música §7.4 y §7.6, punto 2).
- **Nada de clonar voces de terceros.** Un motor que fija la voz con un clip de referencia necesita un clip propio o con licencia (`2026-12-05_alternativas_de_voz.md` §5). La voz no debe sonar a una persona real (ídem, §6b).
- **Ningún pedido nombra artistas ni obras reales** («que suene a tal película»): es riesgo legal y de política (música §7.6, punto 6).
- **Audio generado con IA:** lleva la marca `generado_con_ia: true` en la ficha, porque cambia lo que se puede hacer con la pieza (sección C.6).

### A.6 Quién crea, quién firma

Propuesta, con la misma mecánica de `motor_de_accion/banco/firmas.md`: cada parte se firma **una vez**, una fila por
oficio sobre el sha256 (12 primeros) del archivo; si el archivo cambia, cambia el sha y se firma de nuevo; y una parte
solo entra después de haber pasado en un video real. Hoy ese archivo de firmas no tiene ninguna fila.

| Banco | La crea | La mide | La firma | Quién la oye o la ve |
|---|---|---|---|---|
| Voz | Diseñador de sonido, con el texto del director creativo | Producción, con `herramientas/medir_voz.py` | Diseñador de sonido (medidas) y director creativo (emoción buscada) | **El dueño**, a ciegas y en el teléfono (voz §5.5, paso 4). La emoción la firma él una vez por molde de voz, no por video (diag, c, puerta propuesta) |
| Música y efectos | Diseñador de sonido | `herramientas/sonido_canal.py` (`medidas_audio.json`) y `ffmpeg` | Diseñador de sonido y editor; continuidad revisa la licencia | Una persona con nombre en el campo «oído» (música §7.1) |
| Expresión y pose | **Creador de personajes** (único que crea o cambia una expresión o una pose) | Hoy no hay programa (D.6) | Director de animación y supervisor de continuidad; en infantil decide la psicóloga | El dueño aprueba la hoja del personaje, como hasta ahora |

Los controles automáticos **no firman**: informan o bloquean. La firma es de una persona.

### A.7 Con qué programa se mide y qué diría PASA / NO PASA

| Banco | Programa hoy | Qué hace hoy | Veredicto hoy | Veredicto cuando haya calibración |
|---|---|---|---|---|
| Voz | `herramientas/medir_voz.py` | Mide por línea tono, rango, desviación, intensidad, pausas, velocidad y brillo; resume cuánto cambian de una línea a otra | **Solo informa** (lo dice su propia cabecera: «no hay cortes validados») | NO PASA si la línea no se aleja del neutro en la dirección de su entrada, o si no cambia nada frente al tramo anterior |
| Voz (palabras) | `herramientas/control_de_voz.py` | Compara cada línea con su texto | PASA / NO PASA, solo de palabras | Igual, más tope de silencio y registro de escucha (B.6) |
| Música y efectos | `herramientas/sonido_canal.py`, `postpro.py`, `ffmpeg ebur128` | Sonoridad y pico de mezcla, voz, música y efectos; silencio antes del remate | Informa en `medidas_audio.json` | NO PASA según las medidas M1–M10 de música §6.2, con cortes por calibrar |
| Expresión y pose | Ninguno para actuación (`control_de_personajes.py` mide golpes y siluetas en pelea: gestic §8.5) | — | — | Avisos de los 11 controles de D.6 |

**Regla de dos niveles [hipótesis del equipo]** (voz §3.3): mientras no haya calibración, el programa **informa**; dice
NO PASA solo cuando los cortes salgan de piezas aprobadas y rechazadas por una persona. Con unas 10 de cada lado por
personaje se fija el corte entre las dos nubes (voz §3.3).

### A.8 Cómo se cita desde la partitura emocional

1. Cada fila de la partitura (un tramo) lleva **una sola emoción** `Exx` y su intensidad.
2. En sus columnas de voz, de música y efectos, y de gesto va **un identificador del banco**, no un adjetivo libre (voz §5.4, punto 1).
3. En `02_prompt/partitura.json` son los campos `voz.banco`, `sonido.musica`, `sonido.efectos`, `sonido.silencio_s` y `gesto` (plantilla, sección 6).
4. La regla 9 de la plantilla ya lo exige: entre un tramo y el siguiente cambia al menos una cosa de la voz (rango, intensidad, registro o velocidad) **según el banco**.
5. Una entrada en estado `borrador` o `medida` se puede citar solo en una prueba; una pieza que se presenta cita entradas `firmada`.
6. Lo que la persona apruebe o rechace vuelve a la entrada (voz §5.4, punto 6): así se fijan los cortes con el tiempo.

Pendientes que este capítulo no resuelve: (a) la plantilla pone `"fps": 24` en su ejemplo y el canal trabaja a 30
(`sonido_canal.py`, `FPS = 30`; diag, cabecera); (b) el programa `herramientas/partitura_medida.py` que cruzaría
partitura y medidas todavía no existe (plantilla, sección 6); (c) dónde viven los archivos del banco: el estudio de voz
propuso `canales/nostalgia-tin-y-tan/banco_de_voz.md` y el de música `banco/sonido/indice.json`, ninguno creado. Como
los bancos deben servir a varios canales, conviene un solo lugar; lo decide Producción.

---

## B. Banco de voz

> **Ajustes de Producción (2026-12-06, `COORDINACION.md`), aceptados por el Motor:** (a) `medir_voz.py` iguala el pico
> de cada archivo y hoy no mide si una línea sale más fuerte que otra: el nivel se mide sobre la salida cruda del motor,
> antes de recortar y normalizar; (b) una línea con menos de ≈ 1,5 s de voz no da tono fiable: neutro y variantes se
> graban con frases de 2 a 4 s y el medidor avisa «no medible» por debajo; (c) el acento se prueba de dos maneras (marca
> y palabra en mayúsculas), comparando la misma frase con y sin marca; (d) las parejas para escucha se le mandan al dueño
> por la conversación de Producción, no por el repositorio. **Motor y voz de cada personaje quedan en `null` hasta que
> el dueño decida** (las fichas nombran una voz y el piloto usó otra). **Dónde viven los bancos:**
> `video-studio/bancos/{voz,sonido,pose}/`, un JSON por entrada; ningún audio ni imagen en el repositorio (van a Drive;
> la entrada guarda sha256 y medidas); el código de poses sigue en `motor_de_accion/banco/`.
>
> **Cambio del 2026-12-08 (puerta de métodos, B.0):** el dueño decidió motor y voces para Tin y Tan en inglés. Lo que
> este capítulo dice de Kokoro (`am_fenrir`, `af_sarah`, marca de acento) queda como **respaldo local**, no como camino
> principal.

### B.0 Voces vigentes, tipo de video y forma de pedir (2026-12-08)

Decisiones del dueño, textuales en `REGLAS_CEREBRO.md` (2026-12-08); medidas y condiciones en
`estudios/2026-12-08_voz_de_nivel_alto_sin_costo.md`, 5c a 5f.

| Qué | Hoy |
|---|---|
| Motor | Gemini `gemini-3.8-flash-tts`, nivel gratuito. Nunca una clave de pago |
| Voces | **Tin = Puck · Tan = Kore** («aprobadas las dos»). Fichas: `personajes/tin/ficha.md`, `personajes/tan/ficha.md` |
| Para qué valen | La línea de Tin y Tan en inglés, universo de origen |
| **Sin decidir** (`motor` y `voz` siguen en `null`) | Otros universos, narrador, promocional y línea infantil. La infantil **no usa este servicio** hasta que el dueño aclare la cláusula sobre menores |
| Respaldo | Kokoro local por pasaje entero, si el servicio falla o se acaba la cuota |

**Campo nuevo: `tipo_de_video`.** El dueño pidió que la voz se elija según el tipo de video («dependiendo del tipo de
video voces de narradores o promocionales»). Cada entrada dice para qué tipo vale: `dialogo_de_personajes` ·
`narrador` · `promocional` · `infantil`. Hoy solo el primero tiene voz decidida; una entrada de otro tipo no se puede
firmar. No sustituye a `apto_para` (acción · infantil · anuncio), que dice en qué línea de contenido cabe la emoción:
`tipo_de_video` dice **quién habla y cómo se le pide**.

**Forma de pedir** (aprobada por el dueño al oírla: «Sí, así»):

1. **El guion o el pasaje entero en un solo pedido**, los dos personajes en la misma toma (el servicio admite dos
   voces por toma: un narrador además de Tin y Tan iría en otra). Nunca una frase por pedido: la cuota es de 10
   pedidos al día y la toma tiene que oírse sin costuras.
2. **Un estilo por línea, en inglés, de dos a cuatro palabras** («curious, leaning in»), que sale de la partitura
   (`voz.estilo`). La entrada del banco guarda ese estilo en `como_se_obtiene.gemini.estilo`: es lo único que el
   servicio lee de la emoción. Entre una línea y la siguiente cambia al menos una cosa del estilo.
3. **Cada línea dura 2 s o más de voz**; por debajo no se puede medir ni mover.
4. **El texto se revisa antes de generar** (`revisar_texto.py` y hoja de hechos) y no lleva secretos del universo ni
   datos personales: en el nivel gratuito lo lee Google.
5. **La toma no se recorta al ras, no se reordena ni se pega con otra.** Los tiempos de cada línea se sacan de la toma.

**Lo que esto cambia en las entradas:** el objetivo de B.2 (direcciones frente al neutro) sigue valiendo y se mide
igual; cambia el «cómo se obtiene». **Hipótesis sin medir:** que un estilo escrito mueva las seis medidas de B.1 en la
dirección pedida, y que la voz salga igual de un pedido a otro. El neutro de cada personaje (`VOZ-NEU-tin`,
`VOZ-NEU-tan`) hay que volver a tomarlo con estas voces; los de Kokoro no sirven para compararlas.

### B.1 Qué guarda una entrada

No guarda un audio modelo ni una «melodía» de la emoción: la forma de la curva de tono no identifica la emoción
(voz §0.3, fuente V3). Guarda **cuánto y hacia dónde se separa del neutro del personaje**, y cómo se pide eso al motor.

Las seis medidas del objetivo son las de voz §3.3, tal como las calcula hoy `medir_voz.py`:

| Medida | Campo en `medir_voz.py` | Qué delata |
|---|---|---|
| Tono medio (registro) | `f0_mediana_hz`, comparado con el neutro en semitonos | Si la línea sube o baja de registro. Vigila que Tin no invada el registro de Tan (voz §6) |
| Rango y variación de tono | `rango_f0_st`, `desviacion_f0_st` | Voz plana. Es la medida con más respaldo (voz §3.3, fuente V1) |
| Variación de intensidad | `intensidad_desv_db`, `intensidad_p95_p10_db` | Volumen parejo de principio a fin. Se mide **antes** del compresor y de `loudnorm`, que la aplastan |
| Velocidad | `silabas_por_s` (necesita el texto) | Si la línea corre o frena |
| Pausas | `pausas`, `pausa_pct` | Frases de corrido, o la pausa antes del dato que falta |
| Brillo | `brillo_db` (energía de 1–5 kHz frente a 50–1000 Hz) | Voz apagada frente a voz proyectada |

### B.2 Objetivo por emoción, relativo al neutro de cada voz

**Cómo leerla.** ↑ sube · ↓ baja · ↔ parecido · (↑) evidencia débil · **?** sin dato en lo leído. Son **direcciones**;
ningún número está fijado. El emparejamiento entre las emociones del catálogo y las categorías de los estudios es
**[hipótesis del equipo]** (voz §2 y §6). Las emociones que comparten perfil van juntas en una fila y se dice cuál tiene
fuente y cuál lo hereda.

| Perfil | Emociones | Tono medio | Rango y variación | Intensidad | Velocidad | Pausas | Brillo | Fuente · confianza |
|---|---|---|---|---|---|---|---|---|
| **P1 Energía alta y agradable** | E01, E02 con fuente; E08 lo hereda [hipótesis] | ↑ | ↑ más variable | ↑ y más variable | (↑) | ? | (↑) | voz §2 (V1, V2, V5, V7) · alta para E01–E02 |
| **P2 Suspenso narrado** | E14; E10 lo hereda [hipótesis] (emo01 §2: misma espera con signo distinto) | ↑ hacia el final | ↑, a veces ↓ | ↑ hacia el final | **↓** | más y más largas antes del dato [hipótesis] | ↑ | voz §2 y §5.3 (V11, de segunda mano) · **sin comprobar** |
| **P3 Miedo en quien habla** | E13, E15 | ↑ | sube el tono sin ganar variación (voz §2.1) | ↑ | ↑ | ? | ↑ | voz §2 (V1) · alta para miedo |
| **P4 Sorpresa** | E04 | salto al inicio [hipótesis] | (↑) | salto al inicio [hipótesis] | ? | pausa corta después [hipótesis] | ? | voz §2 y §5.3 · **sin fuente leída** |
| **P5 Asombro** | E05; E06 y E07 lo heredan [hipótesis] | una sola palabra en el punto más alto [hipótesis] | ? | ↔ o ↓ [hipótesis] | ↓ [hipótesis] | ↑ [hipótesis] | ? | voz §2, aviso 1, y §5.3 · **sin perfil en lo leído** |
| **P6 Humor y picardía** | E03 | ↑ (**no** bajarlo: bajar es sarcasmo) | ↑ | ↑ | ↓ en la palabra del remate | pausa antes del remate [hipótesis] | ? | voz §2 (V6, V7) · media |
| **P7 Alivio** | E35 | ↑ leve | ? | ↑ leve | más rápido que el interés | arranque con soplo [hipótesis] | ? | voz §2 (V7) · baja |
| **P8 Calma y calidez** | E36 con fuente; E11, E26, E28, E31, E32, E37 lo heredan [hipótesis] | ↔; ↓ en ternura | **igual o mayor que el neutro** [hipótesis] | ↓ | ↓ | ? | ? | voz §2 y §5.3 (V7, V1) · baja-media |
| **P9 Curiosidad** | E09 | ? | ? | ? | ? | ? | ? | voz §0.4: «poca y de estudios sueltos» · **sin perfil** |
| **P10 Ira** | E17 | ↑ | ↑ | ↑ | ↑ | ? | ↑ | voz §1.2 (V1) · alta. Fuera de la línea del canal como tono (emo01 §5.1) |
| **P11 Tristeza** | E19; E27, E29, E30, E38 sin dato propio | ↓ | ↓ | ↓ | ↓ | ? | ↓ | voz §1.2 (V1) · alta para E19 |
| **Sin perfil** | E12, E16, E18, E20, E21, E22, E24, E33, E34 | ? | ? | ? | ? | ? | ? | ningún dato en lo leído: no se llenan |
| **No se llenan** | E23, E25 | — | — | — | — | — | — | son lo que hay que evitar (emo01 §2) |

Tres avisos que salen de los estudios y que cada entrada debe llevar en `no_debe_parecer`:

1. **La calma se confunde con el aburrimiento si se cae el rango.** Poco rango, poca variación y habla lenta es el perfil del aburrimiento (voz §1.2, fuente V1). La calma baja velocidad y volumen pero **conserva movimiento de tono** [hipótesis del equipo, apoyada en V1].
2. **Suspenso no es miedo.** El miedo acelera; el suspenso narrado frena (voz §2, aviso 3; sin comprobar).
3. **Más energía no asegura que se oiga alegría.** La euforia se confunde con otras emociones de activación alta (voz §1.2, fuente V2).

Orden de magnitud, de **un solo estudio** con actores (voz §2.1, fuente V8; no son objetivos): la alegría quedó
≈ 6 semitonos sobre el neutro, con el doble de desviación de tono y ≈ 2 dB más; la ternura, casi al tono del neutro,
≈ 3 dB por debajo y más lenta. Ese cálculo es del propio estudio de voz sobre las medias del artículo.

### B.3 La medida entre líneas (contraste de un tramo al siguiente)

Es la respuesta directa a lo que el dueño oyó como «plano».

- **Qué se mide:** cuánto cambian **rango de tono, variación de intensidad, registro y velocidad** de un tramo al siguiente (propuesta de Producción: diag, c2; voz §3.3, «el control de diálogo mira el conjunto»).
- **Contra qué se compara:** contra la partitura. Si la intensidad de la partitura sube de un tramo a otro y la voz no cambia en ninguna de las cuatro, el tramo está plano (voz §5.4, punto 5).
- **Punto de partida medido** (diag, c2): en el piloto, Tan cambió 0,7 semitonos de rango, 0,3 dB de variación de intensidad y 0,9 semitonos de registro entre líneas; Tin, 2,5, 0,4 y 1,7. Esos valores son el **caso fallido** de referencia: lo que ya se sabe que suena igual. No son un corte validado. **[Corrección de Producción, 2026-12-06: 16 de las 22 líneas del piloto duran menos de 1,5 s de voz y no son medibles, las diez de Tan entre ellas; las cifras de Tan entre líneas no se sostienen como medida. Con las seis medibles de Tin el rango cambia 0,5 semitonos entre líneas. Lo firme: líneas tan cortas no dejan medir ni mover la voz.]**
- **Qué aporta el motor y qué el guion:** dentro de cada línea, Kokoro no fue más plana de tono que las voces de pago medidas; parte de lo plano es del guion y del montaje (líneas de 3 a 4 palabras, sin pausa interna, todas con la misma forma: diag, c2, puntos 1 y 4). El banco de voz no arregla un guion donde todas las líneas tienen la misma forma.
- **Límite del medidor:** es de autocorrelación simple y puede saltar de octava; el propio diagnóstico marca tres líneas de Tin como sospechosas (diag, c2, «Límites»).

### B.4 Esquema de ejemplo (voz)

Los valores `null` y «por calibrar» son huecos reales: hoy no hay ninguno medido.

```json
{
  "id": "VOZ-E14-3", "emocion": "E14", "intensidad": 3,
  "que_se_busca": "Que el público espere el dato",
  "no_debe_parecer": "miedo (acelerado) ni aburrimiento (sin rango)",
  "objetivo": {
    "tono_medio": {"direccion": "sube_hacia_el_final", "intervalo_st": null},
    "rango_tono": {"direccion": "sube", "intervalo_st": null},
    "variacion_intensidad": {"direccion": "sube_hacia_el_final", "intervalo_db": null},
    "velocidad": {"direccion": "baja", "intervalo_silabas_s": null},
    "pausas": {"direccion": "sube", "lugar": "antes_del_dato"},
    "brillo": {"direccion": "sube", "intervalo_db": null}
  },
  "contraste": {"cambia_respecto_al_tramo_anterior": ["velocidad", "pausas"], "minimo": "por calibrar"},
  "fuente": ["voz §2 (V11, sin comprobar)", "hipótesis del equipo"],
  "tipo_de_video": "dialogo_de_personajes",
  "como_se_obtiene": {
    "gemini": {"estilo": "slow, holding back", "texto": "frase partida en dos, pausa antes del dato", "pedido": "guion o pasaje entero"},
    "kokoro": {"respaldo": true, "velocidad": "un punto abajo", "texto": "frase partida en dos, pausa antes del dato", "marca_de_acento": "por probar"},
    "edicion": {"pausa_anadida_s": null, "ganancia_db": null}
  },
  "ejemplo_de_linea": "And right behind it... something bigger.",
  "calibracion": {
    "tin": {"motor": "gemini-3.8-flash-tts", "voz": "Puck", "neutro": "VOZ-NEU-tin", "medidas_aprobadas": null},
    "tan": {"motor": "gemini-3.8-flash-tts", "voz": "Kore", "neutro": "VOZ-NEU-tan", "medidas_aprobadas": null}
  },
  "apto_para": ["accion"], "origen": "voz generada por el estudio con un servicio (nivel gratuito)", "generado_con_ia": true,
  "licencia": {"tipo": "términos del servicio (estudio del 2026-12-08, 5c; no es revisión legal)", "credito": null, "prueba": null, "fecha": "2026-12-07"},
  "creo": "disenador-de-sonido", "medida": {"programa": "medir_voz.py", "resultado": null},
  "visto_u_oido_por": null, "firmas": [], "estado": "borrador"
}
```

La línea de ejemplo y el «cómo se pide» son los de voz §5.3 y son **[hipótesis del equipo]**; el estilo escrito para
Gemini es un ejemplo, no una entrada medida. Las voces vigentes son Puck y Kore (B.0). `am_fenrir` y `af_sarah` son las
que eligió el Motor y usó la versión 1 del piloto: hoy, respaldo (`estudios/2026-12-05_voz_que_atrae_atencion.md`
§4; diag, c).

### B.5 Orden de construcción: primero lo que cuesta cero

> **2026-12-08:** el orden de abajo se escribió para la voz local. Con las voces de B.0 el paso 2 (neutro) y el 4
> (medir cada entrada) se hacen con Puck y Kore, **dentro de un pasaje entero** y contando los pedidos del día; el
> paso 3 (marca de acento de Kokoro) pasa a ser del respaldo; los pasos 6 y 7 (de pago) quedan cerrados por el dueño:
> la voz no se paga.

Es el orden de voz §5.5, con lo que el diagnóstico añadió.

| Paso | Qué se hace | Costo | Necesita el sí del dueño |
|---|---|---|---|
| 1 | Validar el medidor de tono contra las medidas del 2026-12-05. Ya hecho en parte: `medir_voz.py` dio los mismos números en las cinco voces comparadas (diag, c2). Falta protegerlo de los saltos de octava | 0 créditos | no |
| 2 | Grabar el **neutro** de Tin y de Tan con la voz local y anotar sus medidas: entradas `VOZ-NEU-tin` y `VOZ-NEU-tan` | 0 créditos | no para generar en local; **sí** para darlo por neutro: lo aprueba él al oírlo |
| 3 | Probar la **marca de acento** que existe en el código del conversor de texto a fonemas de Kokoro: `[palabra](+1)`, `(-1)`, `(+2)`, `(0.5)`. No está documentada ni probada; no se sabe cuánto cambia el sonido (voz §4, fila de Kokoro, y §7.10). Es la primera prueba: si mueve el tono de la palabra marcada, es la palanca de énfasis que falta | 0 créditos | no |
| 4 | Generar cada entrada en dos o tres escrituras distintas, con y sin la marca, y **medir**: ¿se mueve algo frente al neutro y frente a la línea anterior? Esto dice si la voz local puede con el banco | 0 créditos | no |
| 5 | Escucha del dueño, **a ciegas y en el teléfono**: neutro frente a cada variante. Lo que apruebe entra en la entrada con sus medidas y su frase | 0 créditos | es su escucha |
| 6 | **Solo si la voz local no se mueve:** probar los dos ajustes sin probar de `seed_audio` (velocidad del habla e intensidad de la expresión) | **Pide créditos.** Referencia cotizada el 2026-12-06: 30 palabras (≈ 12 s) = 1,2 créditos; un guion de ≈ 170 palabras, ≈ 7 (diag, c) | **sí, y no está dado** |
| 7 | **Solo si lo anterior no alcanza:** un motor con estilo (por instrucción o por estilo y grado) solo para las líneas de emoción alta. Riesgo: que el cambio de voz se note (voz §4, lectura 3) | **Pide cuenta nueva y dinero.** Precios de hoy sin cotizar (voz §4 y §7.12) | **sí, y no está dado**; crear la cuenta es del dueño |

Avisos para no repetir un error ya cometido: el dueño dijo que no a una prueba de voz de pago porque no había
investigación detrás (diag, c2). **Ninguna prueba de pago se propone sin medidas del paso 4 que la justifiquen.** Y
rige la regla del medidor: la voz se diseña desde la investigación; no se prueba una voz «a ver si gusta»
(cabecera de `medir_voz.py`).

Instalar un programa de medida más fino (Praat o parselmouth, openSMILE, librosa) **no se propone**: ninguno está
instalado, instalar necesita el sí del dueño, y la licencia de openSMILE dice que su versión abierta no se puede usar
en un producto comercial (voz §3.1). Las medidas de B.1 salen con lo que ya hay.

### B.6 Qué le falta a `medir_voz.py` y a `control_de_voz.py` para volverse control

**`medir_voz.py` hoy** mide una línea sola y, con `--proyecto`, resume por personaje la mediana y la desviación entre
líneas de tono, rango, desviación, variación de intensidad, velocidad y brillo, más el registro entre líneas. Termina
con «solo informa». Le falta:

1. **Leer el neutro.** No compara con `VOZ-NEU-<personaje>`: la medida «nivel de tono frente al neutro» (voz §3.3, medida 3) no existe.
2. **Leer el banco y la partitura.** No sabe qué entrada pide cada línea. Hace falta el campo que hereda la emoción del tramo; el estudio propuso `"emocion_voz"` en `linea_de_tiempo.json` (voz §5.4, punto 2) y la plantilla ya trae `voz.banco` en `partitura.json`. Hay que elegir uno.
3. **Contraste entre tramos vecinos.** Hoy da la dispersión de todas las líneas del personaje, no el cambio de un tramo al siguiente comparado con el cambio de intensidad de la partitura.
4. **Lugar de las pausas.** Cuenta pausas y su porcentaje, pero no dice en qué palabra cae cada una (voz §3.3, medida 6).
5. **Variación de intensidad entre líneas con las dos medidas.** El resumen usa la desviación, no la diferencia entre percentiles que sí da por línea.
6. **Defensa contra saltos de octava** y aviso cuando una línea es sospechosa.
7. **Medir antes del compresor y de la normalización,** y anotar motor, voz y velocidad de cada línea.
8. **Veredicto.** Dos niveles: informa hoy; NO PASA solo con cortes sacados de voces aprobadas (voz §3.3).
9. Solo lee WAV de 16 bits.

**`control_de_voz.py` hoy** compara palabras: lo dice su cabecera («no juzga acento, entonación ni mezcla»). Le falta:

1. **Tope de silencio de voz**, con su caso fallido: el piloto, que tuvo nueve tramos sin voz de más de 1,5 s, uno de
   13,2 s (diag, b y d.3).
2. **Registro de la prueba de voz escuchada:** NO PASA si falta el sí del dueño sobre la prueba, o si las voces de la pieza no son las de la prueba (diag, c, «Puerta propuesta»).
3. **Llamar a `medir_voz.py`** y sumar su veredicto cuando exista.

---

## C. Banco de música y efectos

### C.1 Qué guarda una entrada de música

Una **pista por capas** a tempo y tonalidad fijos, no una canción cerrada. Las señales musicales suman casi en línea
recta y se pueden mover por separado (música §2.1, fuente F16, alta): por eso se puede diseñar por palancas. Las
medidas de cada entrada son las de música §7.1: pulsos por minuto y fotogramas por pulso, modo, tonalidad, registro,
sonoridad de corto plazo, brillo y densidad de ataques; puntos de corte y de bucle; y las capas, cada una en su archivo.

- **Intensidad por capas** [hipótesis del equipo] (música §7.2): respiro, 1–2 capas; subida, 3; ráfaga, todas; remate, silencio y acorde. Techo: cinco capas a la vez (música §4.2, fuente F23, alta).
- **Tempo que cae en fotograma entero:** a 30 fotogramas por segundo, 90, 100, 112,5, 120, 150 y 180 pulsos por minuto dan 20, 18, 16, 15, 12 y 10 fotogramas por pulso (música §1.2; es aritmética, no cita). El canal ya usa 120 (`sonido_canal.py`, cabecera).
- **En la música que el estudio sintetiza, tempo y modo se conocen por construcción: se anotan, no se estiman** (música §6.1).

### C.2 Entradas por emoción

Dirección de cada medida según música §2.2. ◆ = respaldo directo en F16 o F17; ◇ = extrapolación del equipo desde la
emoción vecina (vale como hipótesis). **Ninguna fuente abierta dio pulsos por minuto por emoción** (música §0 y §10.1).

| Emoción | Tempo | Modo | Registro | Dinámica | Articulación | Timbre | Respaldo |
|---|---|---|---|---|---|---|---|
| E01, E02 Alegría, entusiasmo | ↑ | mayor | ↑ agudo | ↑ en F17; sin efecto en F16 | staccato | brillante | ◆ F16, F17 |
| E03 Humor, picardía | ↑ | mayor ? | ↑ ? | → | staccato | ? | ◇ |
| E04 Sorpresa | ↑ | mayor | ↑ agudo | ↑ | staccato | brillante | ◆ F17 |
| E05 Asombro (y E06, E07) | ? | ? | ? | ? | ? | ? | ◇ **sin fuente abierta** |
| E08 Triunfo | ↑ | no significativo | no significativo | ↑ | staccato | brillante | ◆ F17 (como «poder») |
| E09 Curiosidad | → ? | ? | ? | ↓ ? | staccato ligero ? | ? | ◇ sin fuente abierta |
| E13, E14, E15 Miedo, suspenso | ↑ en F17; casi nulo en F16 | menor (pesa poco) | ↓ grave | ↑ algo | staccato en F17 | oscuro en F17 | ◆ F16, F17 |
| E17 Ira, combate | ↑ | menor | ↓ grave | ↑ | staccato | ? | ◆ F17 |
| E19 Tristeza | ↓ | menor | ↓ en F17 | ↓ | legato | oscuro | ◆ F16, F17 |
| E26 Ternura | ↓ ? | mayor ? | ? | ↓ ? | legato ? | suave ? | ◇ |
| E33, E34 Esperanza, inspiración | → que crece | mayor ? | ↑ que sube ? | ↑ creciente ? | ? | ? | ◇ |
| E35 Alivio | sin fila propia en el estudio. Lo que hay: las armonías que **resuelven** dan tensión y alivio (música §2.3, F19, media); el alivio depende del tiempo, no de una palanca suelta (música §2.1, F18) | | | | | | **[hipótesis del equipo]**: se construye como resolución de la entrada de suspenso, no como pista aparte |
| E36 Calma | ↓ | mayor (pesa poco) | ↓ en F17; ↑ leve en F16 | ↓ | legato | oscuro, apagado | ◆ F16, F17 |
| Las demás | — | — | — | — | — | — | sin fila en el estudio: no se llenan |

Lo que la tabla **no** resuelve y cada entrada debe avisar en `no_debe_parecer` (música §2.2):

- **Sorpresa, alegría y triunfo comparten casi todas las palancas.** La música sola no las separa; las separa el momento y la imagen [hipótesis del equipo].
- **Miedo e ira también se confunden;** calma y tristeza solo se separan por el modo.
- **Para ira, triunfo o picardía la música sola no alcanza** (música §2.1, fuentes F17 y F19).
- **La música marca la estructura; el efecto marca el golpe.** Imitar cada golpe con la música solo en humor e infantil (música §1.3 y §9.1, regla 3) [hipótesis del equipo].

### C.3 Efectos por tipo de golpe o de gesto

Un efecto no se guarda por emoción sino **por tipo**, con las emociones para las que sirve. Ficha de música §7.1:
duración del ataque, pico, brillo, cola; ataque, cuerpo y cola por separado; fotograma del ataque dentro del archivo; y
**3–5 tomas para no repetir**. `sonido_canal.py` ya tiene un diccionario `SONIDOS` sintetizado por código (0 créditos);
su cabecera avisa: «Nadie ha oído estos sonidos: los valida un oído humano». Ninguno está firmado.

| Tipo (`SFX-…`) | Para qué | Qué existe hoy en `sonido_canal.py` | Qué falta |
|---|---|---|---|
| `GOLPE` | Contacto: suena en el fotograma del contacto, nunca adelantado (música §9.1, regla 4) | `golpe`, `golpe_agudo`, `golpe_grave`, `golpe_doble`, `empuje`, `atrapa` | Capas separadas (grave, cuerpo, ataque, cola) y ficha |
| `REMATE` | El golpe más fuerte: **uno solo por video** (música §9.1, regla 6) | `remate`, `explosion`, `cola_explosion`, `implosion` | Cola larga como archivo aparte |
| `ANTICIPA` | «Whoosh» o carga justo antes del impacto (música §4.3, F29) | `silbido`, `silbido_corto`, `silbido_sube`, `despegue` | Tomas variadas |
| `SUBIDA` | Crea la expectativa antes de la revelación | `subida` | Variantes de largo |
| `CAIDA` | Algo cae o se desinfla; remate cómico | `caida`, `silbido_caida`, `caida_objeto`, `cajas_caen` | — |
| `MATERIAL` | Cada material suena siempre igual (música §4.5) | `choque_madera` y variantes, `choque_suelo`, `choque_pilar`, `postes_caen`, `vidrio_grieta`, `farol_choque`, `persiana_choque` | Tabla material → sonido |
| `PASOS_Y_ROCE` | Pasos, ropa, bufanda: lo que da peso | `roce_suelo`, `paquete_desliza` | **Casi todo.** Un video con buenos golpes y sin pasos ni ambiente tiene un oficio de cuatro (música §8.2) |
| `AMBIENTE` | Fondo largo del lugar | `fuego_enciende`, `fuego_crece`, `chispas`, `grieta_abre`, `gotas` | Ambientes del espacio y de cada entorno |
| `DATO` | Marca la entrada de una tarjeta o de una cifra | `asterisco_tic`, `campanilla_caja`, `toque_regla` | Decidir uno por canal |
| `GESTO` | Sonidos del gesto: suspiro de alivio, risa, soplo. El alivio y el triunfo se reconocen por sonidos de la voz (gestic §2.2, G3) | — | **Todo.** Es pedido nuevo |
| `FIRMA` | Los cuatro sonidos del lápiz bumerán en sus fotogramas fijos | `firma_whoosh_regreso`, `firma_atrapada`, `firma_chasquido`, `firma_whoosh_ida` | Firmarlos una vez |

Regla de coherencia [hipótesis del equipo] (música §4.5): acción con palitos = exagerado pero consistente; infantil =
suave, redondo, sin sustos (`manual/08_audio.md`, «Mezcla»); anuncio = lo que sirva al producto.

### C.4 El silencio también es una entrada

El silencio agranda el golpe sin gastar nivel (música §4.3, F29, media) y es norma del canal. Va al banco con su
duración y su medida, para que la partitura lo cite igual que un sonido.

| Entrada | Qué es | Medida | De dónde sale |
|---|---|---|---|
| `SFX-SIL-1` Pausa del golpe | Nada de efectos de K−6 a K−1 | hueco medible bajo el umbral de silencio en esa ventana | `sonido_canal.py`, cabecera y `pausas()`; música §9.1, regla 5 |
| `SFX-SIL-2` Silencio total antes del remate | Callan efectos **y música** | 9–15 fotogramas (300–500 ms) como corte de partida [hipótesis] (música §6.2, M9). El programa hoy mide 6 fotogramas (`pausas()`, comentario «v4 (S6)») | música §9.1, regla 6. **Las dos cifras no coinciden: pendiente** |
| `SFX-SIL-3` Silencio antes del dato | La música baja y no hay golpes en el tramo del dato | proporción de voz, música sola y silencio (emo06 §11, M10) | emo06 §12, regla 3 («dato o pico, no los dos») [hipótesis del equipo] |

Un silencio escrito a propósito es lo único que permite un tramo sin voz (plantilla, sección 2, columna «Voz»).

### C.5 Mezcla y la separación voz–música: **pendiente, no resuelto**

- **Hay dos normas internas y no coinciden** (música §5): `manual/08_audio.md` pide voz de −16 a −12 LUFS de corto plazo y música de −24 a −20 debajo de la voz (≈ **8 LU** de separación); `sonido_canal.py` trabaja con voz a −14 LUFS y música a ≈ −30 (≈ **16 LU**). Ninguna sale de una norma externa: las dos son **[hipótesis del equipo]**.
- **Este capítulo no elige.** Queda pendiente fijar una sola, medirla mientras hay voz (música §6.2, M10) y escribirla en los dos sitios. Hasta entonces las entradas de música llevan `separacion_voz_lu: null`.
- Lo que sí está fijo: entrega a −14 LUFS integrados y pico bajo −1 dBTP (`manual/08_audio.md`, «Mezcla»). El −14 es convención del oficio, sin página oficial de YouTube leída (música §5 y §10.8).
- **El contraste no puede depender solo del nivel.** Con «volumen estable» encendido en el teléfono, parte de la diferencia entre respiro y ráfaga puede aplastarse: tiene que venir también de la densidad, el registro y el silencio [hipótesis del equipo] (música §5).

**Medida entre tramos** (igual que en voz): la ráfaga supera al respiro vecino en ≥ 3 LU; entre el tramo más suave y el
más fuerte del video, ≥ 6 LU; la ráfaga tiene ≥ 2 veces los ataques por segundo del respiro; el golpe cae a 1 fotograma
(33 ms) o menos del contacto y nunca adelantado más de 1 fotograma. **Todos son cortes de partida y todos son
[hipótesis del equipo]** (música §6.2, M3, M4, M6 y M8).

### C.6 Límites de licencia y de premios

| Límite | Qué dice la fuente | Consecuencia en el banco |
|---|---|---|
| **Premios de sonido** | Las obras cuya banda sonora final use audio creado con modelos generativos **no son elegibles** en los Golden Reel, salvo usos acotados sobre audio propio; voces, música o sonidos enteramente sintéticos por IA descalifican (música §8.1, F57, alta) | La entrada marca `generado_con_ia`. Una pieza candidata a premio cita solo entradas con esa marca en `false` |
| **Síntesis por código propio** | Que la síntesis con numpy no sea «modelo generativo» es **lectura del equipo**: hay que confirmarla con la organización antes de inscribir (música §8.2) | No darlo por hecho |
| **Voz** | Una voz sintética es audio de IA: una pieza con voz generada no entra a ese premio | Decisión del dueño si algún día se busca; no cambia el banco |
| **Eleven Music** | En los planes estándar **está prohibido crear una «biblioteca de música»**; excluye cine, televisión, radio y juegos de estudio; el usuario responde de revisar derechos (música §7.4, F55, alta) | **No se llena el banco con esa herramienta** mientras no se pregunte si un banco interno cae en esa definición: no se comprobó (música §7.6, punto 4) |
| **Declaración en YouTube** | La música generada por IA figura entre lo que se declara en Studio (música §7.5, F49). Releer antes de publicar | Otro uso de la marca `generado_con_ia` |
| **Reclamaciones** | YouTube solo responde por su propia Biblioteca de audio (música §7.4, F46) | Guardar prueba de licencia con fecha |
| **Anuncios** | Varias licencias cambian para publicidad; los Golden Reel no admiten anuncios (música §7.6, punto 7, y §8.1) | El campo `apto_para` se revisa por cliente |

Esto no es asesoría legal (música §7.6, punto 8).

### C.7 Esquemas de ejemplo (música, efecto y silencio)

```json
{
  "id": "MUS-E14-3", "emocion": "E14", "intensidad": 3, "funcion": "anticipa",
  "que_se_busca": "Sostener la espera antes del dato",
  "no_debe_parecer": "ira (se confunden: rapido, grave, menor)",
  "objetivo": {
    "tempo_ppm": 120, "fotogramas_por_pulso": 15, "modo": "menor", "tonalidad": null, "registro": "grave",
    "dinamica": "sube_algo", "articulacion": "staccato", "timbre": "oscuro",
    "sonoridad_corto_plazo_lufs": null, "brillo_hz": null, "ataques_por_s": null, "separacion_voz_lu": null
  },
  "contraste": {"respecto_al_tramo_anterior": "por calibrar"},
  "capas": [{"nombre": "bajo", "archivo": null}, {"nombre": "percusion", "archivo": null}],
  "capas_activas_por_intensidad": {"2": ["bajo"], "3": ["bajo", "percusion"]},
  "bucle": {"inicio_f": null, "fin_f": null}, "puntos_de_corte_f": [],
  "fuente": ["música §2.2 (F16, F17)"], "como_se_obtiene": "síntesis por código (sonido_canal.py)",
  "apto_para": ["accion"], "origen": "propio", "generado_con_ia": false,
  "licencia": {"tipo": "propia", "credito": null, "prueba": null, "fecha": null},
  "creo": "disenador-de-sonido", "medida": {"programa": "sonido_canal.py + ffmpeg ebur128", "resultado": null},
  "visto_u_oido_por": null, "firmas": [], "estado": "borrador"
}
```

```json
[
  {
    "id": "SFX-GOLPE-2", "tipo": "GOLPE", "sirve_para": ["E02", "E08", "E17"],
    "que_se_busca": "Contacto seco que se siente en su fotograma",
    "no_debe_parecer": "el remate (solo uno pesa más que todos)",
    "objetivo": {"ataque_ms": null, "pico_dbfs": -13, "brillo_hz": null, "cola_ms": null, "fotograma_del_ataque": 0},
    "capas": {"grave": null, "cuerpo": null, "ataque": null, "cola": null}, "tomas": ["golpe_agudo"],
    "fuente": ["música §4.3 y §4.4"], "como_se_obtiene": "síntesis por código (sonido_canal.py, SONIDOS['golpe_agudo'])",
    "apto_para": ["accion"], "origen": "propio", "generado_con_ia": false,
    "licencia": {"tipo": "propia", "credito": null, "prueba": null, "fecha": null},
    "medida": {"programa": "sonido_canal.py", "resultado": null},
    "visto_u_oido_por": null, "firmas": [], "estado": "borrador"
  },
  {
    "id": "SFX-SIL-2", "tipo": "SIL", "que_se_busca": "Que el remate pese sin subir el nivel",
    "objetivo": {"callan": ["efectos", "musica"], "ventana_f": null, "pico_maximo_en_el_silencio": null},
    "fuente": ["música §6.2 (M9)", "sonido_canal.py, pausas()"], "estado": "borrador"
  }
]
```

El pico de −13 dBFS del ejemplo es el que hoy declara `SONIDOS['golpe_agudo']` en `sonido_canal.py`. El tempo de 120 es
el del canal. Todo lo demás está en `null` porque no se ha medido.

---

## D. Banco de expresión y pose

> **Corrección del Creador de personajes (2026-12-06, `COORDINACION.md`, commit 1ca83f1), aceptada por el Motor:**
> columna y hombros **sí existen** en el esqueleto 2 del motor de acción (`col`, `hom`), que es el que anima; faltan
> solo en `palitos.py`, que dibuja las hojas. Las marcas de «falta» de esta sección valen para la hoja, no para el video.
> Cambios al plan de la primera tanda: las poses se escriben una vez como datos del esqueleto 2 y la hoja se dibuja desde
> ahí (formato y lugar: a acordar con Producción); las caras van en `palitos.py` y faltan cinco (sorpresa suave, ojos
> cerrados suaves, calma, suspenso, parpadeo); orden: primero espera, vuelo y escucha, después las nueve emociones; se
> aprueba el nivel alto y una variante por emoción, y el nivel medio sale de escalar; los ciclos (vuelo con movimiento,
> respiración) los anima Producción a partir de poses clave y límites. La hoja nueva la ve el dueño antes de entrar al
> elenco. Tin y Tan: sin gasto. Tiky, Lumi y avatares: piden gasto y el sí del dueño; sin cotizar.

**Regla de oficio:** crear o cambiar una expresión o una pose es trabajo del **Creador de personajes**. Este banco **lista
pedidos**; no dibuja nada ni cambia ninguna ficha. Una entrada `GES-…` sin hoja aprobada del Creador queda en `borrador`.

### D.1 Qué guarda una entrada

**Emoción = preajuste de mandos + intensidad 1–5 + transición de entrada** (gestic §8.1, punto 5). La entrada apunta a:
la expresión (por su nombre estable), la pose (con dos o tres variantes), la transición con nombre (`mira_y_va`,
`doble_toma`, `se_desinfla`, `rebote`, `congela`, `se_encoge`, `amaga_y_corta`: gestic §8.1, punto 3), el tiempo
(fotogramas de entrada y de permanencia) y la mirada.

### D.2 Qué existe hoy y qué falta, por personaje

| Personaje | Existe hoy (comprobado en su ficha y en `referencias/`) | Falta (son **pedidos** al Creador) |
|---|---|---|
| **Tin** (palitos, con cara mínima) | 8 expresiones: `feliz`, `nostalgia`, `curiosidad`, `pensando`, `concentrado`, `sorpresa`, `risa`, `eureka`. 9 poses: `parado`, `saluda`, `senala`, `piensa`, `pregunta`, `explica`, `encoge`, `celebra`, `camina`. Hojas `expresiones.png` y `poses.png`. Inclinación de cabeza hasta ±25°. En pelea y vuelo: poses de vuelo y tres permisos de deformación | (1) Todas las expresiones desagradables y casi todas las sociales: las 8 de hoy son agradables o neutras. (2) Columna, hombros, ladeo y avance de cabeza: el torso es recto. (3) Tres poses gemelas: `parado`, `celebra`, `encoge`. (4) Intensidad, mezcla y transiciones con nombre. (5) Mirada y parpadeo como mandos. (6) Tabla emoción → cara + pose + tiempo. (7) Hoja de reacciones a dúo (gestic §8.3) |
| **Tan** (palitos, con cara mínima) | Las mismas expresiones y poses de Tin (su ficha lo dice). Bufanda con muelle, que sirve de segundo canal (gestic §6.1) | Lo mismo que Tin. Además, cuidar que las pestañas no se lean como cejas de enojo (fallo ya corregido en su ficha) |
| **Tiky** (infantil; sin cejas, sin manos) | En `referencias/` solo `3d_principal.png`. Hay prompts de hojas de 8 emociones en otra rama, pero **no constan como variación aprobada** (gestic §8.3) | (1) Las hojas de emoción aprobadas y guardadas. (2) Resolver el choque entre esos prompts y la ficha: piden puño o ala al mentón, y la ficha dice que las alas «nunca» son manos. (3) Qué hace el **copete** en cada emoción. (4) Dos niveles de intensidad, permanencia mínima y la versión «tierna, no de miedo» de enojo y susto como norma escrita. (5) Poses de cuerpo entero. (6) Guía de mirada y parpadeo |
| **Lumi** (infantil; cejas suaves, orejas, pezuñas) | En `referencias/` solo `3d_principal.png` | Lo mismo que Tiky, y qué hacen las **orejas** en cada emoción (gestic §6.2 y §8.3) |
| **Avatares humanos** | Ninguna ficha cargada (gestic §8.3) | **Todo:** nivel de realismo decidido, hoja de expresiones sutiles, formas de boca por sonido, reglas de mirada y parpadeo, gestos por mercado y prueba de valle inquietante antes de producir en serie |
| **El rival** | 9 poses propias y ninguna cara (gestic §8.3) | Pasar sus poses de enojo y de crecer por la tabla de gestic §7: su ficha exige que nunca dé miedo |

Lo que el diagnóstico del piloto añadió (diag, a y d.1): el banco tiene **una sola pose de espera por personaje** y **el
vuelo es una pose fija**. Con eso, 56,4 s de 83,9 quedaron con menos del 2 % del cuadro en movimiento. Es el primer
pedido de este banco.

### D.3 Un muñeco de palitos frente a un personaje con cara

**El muñeco de palitos** tiene cara, pero mínima: se lee en primer plano y **no** en un video vertical con el cuerpo
entero y texto en pantalla. Por eso **el cuerpo tiene que decir lo mismo que la cara, siempre** (gestic §6.1).

- **Respaldo:** el cuerpo se reconoce casi tan bien como la cara y se lee a distancia (gestic §1.2, G4, alta); bastan puntos que se mueven para reconocer ira, asco, miedo, alegría y tristeza (G6, G7); en emociones muy intensas el cuerpo dice si es buena o mala y la cara no (G5).
- **Con qué actúa** (gestic §6.1): cuatro ejes que el muñeco sí puede mover: **abrir–cerrar** (brazos y columna), **subir–hundir** (cabeza y columna), **acercar–alejar** (torso y distancia) y **esfuerzo** (peso, tiempo, flujo).
- **Línea de acción:** una sola línea que atraviesa la figura y fija su actitud [oficio] (gestic §3.1, G53; el contenido del capítulo citado, sin comprobar). La columna es el mando principal de la emoción (G34) y **hoy no existe** en el muñeco.
- **Tiempo:** la velocidad y la brusquedad dan la energía; para que se lea buena o mala hace falta la forma (gestic §1.2, punto 5, G8). La pausa no es parada: una acción interrumpida muestra que el personaje piensa (gestic §3.2, G34).
- **Segundo canal:** la bufanda de Tan cae quieta en la tristeza, se agita en el entusiasmo y es lo único que se mueve en el suspenso; la visera de Tin baja con la cabeza (gestic §6.1).
- **Lo que no puede solo:** las emociones sociales (amor, gratitud, empatía, pertenencia, envidia, culpa, confianza) necesitan al **otro** en cuadro y un objeto o una distancia que cambia [hipótesis del equipo] (gestic §6.1).
- **Exagerar ayuda, menos en la tristeza** (gestic §1.2, punto 4, G6).

**El personaje con cara** (Tiky, Lumi, avatares) añade cuatro mandos: cejas, párpados, ojos y boca (gestic §2.4).

- **Ninguna emoción depende solo de la boca o solo de los ojos; el cuerpo la repite** (gestic §2.3, lectura para el estudio).
- **Tiky no tiene cejas:** sus mandos son ojos, pico, copete e inclinación de todo el cuerpo [hipótesis del equipo] (gestic §6.2).
- **Infantil:** de 3 a 5 años reconocen alegría, tristeza, enojo y miedo con solo la cara, solo la postura o todo junto; con solo la voz, mal (gestic §6.2, G78, alta). Regla: **cara + cuerpo + voz diciendo lo mismo**. Para 1–3 años en concreto no se leyó ningún estudio con cifras: sin comprobar.
- **Avatar humano:** el realismo de apariencia, voz y movimiento debe coincidir; la parte alta de la cara no puede estar quieta al hablar (gestic §2.7 y §6.3).

### D.4 Entradas mínimas para cubrir el catálogo

**Por niveles.** No hace falta dibujar cinco versiones: los niveles salen de escalar amplitud, velocidad y permanencia
(A.3). Se pide lo mínimo que hay que **aprobar a la vista**:

| Tipo de personaje | Niveles que se aprueban | Por qué |
|---|---|---|
| Palitos (Tin, Tan) | Dos por emoción: uno medio (3) y uno alto (4 o 5); en las de baja activación, 1 y 2 | Los intermedios se interpolan con `pose_entre`. Que la interpolación se lea bien es [hipótesis del equipo] (gestic §8.4) |
| Infantil (Tiky, Lumi) | Dos: suave y claro | gestic §8.3: para 1–3 años dos bastan |
| Avatar | Sin definir | Falta decidir el nivel de realismo |

**Lo que va además de las emociones** (una vez por personaje):

| Entrada | Qué pide | De dónde sale |
|---|---|---|
| `GES-<p>-ESPERA-1` y `-2` | Dos poses de espera distintas, **asimétricas**, con respiración visible | diag, d.1; gestic §7.3 (calma: `parado` asimétrico con respiración de 1–2 %) |
| `GES-<p>-VUELO-1` y `-2` | Vuelo **con movimiento**, no una pose fija | diag, a y d.1 |
| `GES-<p>-ESCUCHA-1` | Reacción mientras el otro habla: el plano del que escucha vale tanto como el del que habla | gestic §5.2, punto 10, y §8.3, punto 7 |
| Mirada | Regla, no dibujo: ojos → cabeza → cuerpo; la mirada va antes que el gesto; saltos de ojo de 1 a 6 fotogramas a 30 por segundo | gestic §5.2, punto 1 (el orden es oficio; los desfases, hipótesis) y §2.5 (G40) |
| Parpadeo | Regla: 17 por minuto en reposo, 26 conversando (G41); nunca sobre el dato; dejar 6–10 fotogramas de asiento tras cerrar una acción [hipótesis del equipo] | gestic §2.5 |
| Postura | Columna (hundida, recta, arqueada), hombros y peso en una pierna: son mandos que **no existen** hoy | gestic §6.1 y §8.2 |

**Versión de palitos para las emociones de la primera tanda** (gestic §7; toda la columna es hipótesis del equipo para
el dibujo concreto; ✚ = pide un mando que hoy no existe):

| Emoción | Qué hace el muñeco | Cara disponible | Se puede hoy |
|---|---|---|---|
| E02 Entusiasmo | Rebote en el sitio, brazos alternos arriba, torso hacia el objeto ✚, bufanda agitada | `eureka` | En parte |
| E03 Diversión y humor | Cabeza atrás, 2–3 sacudidas de torso ✚; o quieto 9–15 fotogramas y giro lento a cámara | `risa` | En parte |
| E04 Sorpresa | Salto atrás en 2–4 fotogramas, brazos abiertos, luego 8–12 quieto | `sorpresa` | Sí |
| E05 Asombro | Cabeza +25°, brazos flojos, medio paso atrás lento; el muñeco pequeño en el cuadro | `sorpresa` suavizada: **no existe, es pedido** | En parte |
| E08 Triunfo | Puño arriba o `celebra`, torso arqueado atrás ✚, sostenido 12 fotogramas o más | `eureka` | En parte; `celebra` es gemela |
| E09 Curiosidad | `pregunta` o `piensa`, cabeza ladeada ✚, pasitos de acercamiento | `curiosidad` | En parte |
| E14 Suspenso | Congelado a medio paso, la cabeza gira lento, lápiz en alto; solo se mueve la bufanda | ninguna propia | Sí en el cuerpo |
| E35 Alivio | Brazos y columna se sueltan ✚ en 6–10 fotogramas, mano a la frente, cabeza atrás y vuelve | ojos cerrados suaves: **pedido** | No sin columna |
| E36 Calma | `parado` asimétrico ✚ con respiración y bufanda apenas movida | el estudio no nombra ninguna: por definir | No sin asimetría |

### D.5 Esquema de ejemplo (expresión y pose)

```json
{
  "id": "GES-tin-E05-4", "personaje": "tin", "emocion": "E05", "intensidad": 4,
  "que_se_busca": "Sensación de tamaño ante el dato grande",
  "no_debe_parecer": "miedo (encogerse) ni sorpresa (salto brusco)",
  "objetivo": {
    "expresion": "sorpresa_suave", "pose": ["asombro_a", "asombro_b"], "cabeza_giro_grados": 25,
    "transicion": "mira_y_va", "entrada_f": null, "permanencia_f": null,
    "mirada": "al objeto, antes que el cuerpo", "simetrica_a_proposito": false
  },
  "contraste": {"respecto_al_tramo_anterior": "de movimiento a casi inmóvil"},
  "mandos_que_faltan": ["columna_curva", "hombros"],
  "pedido_al_creador": "expresión 'sorpresa' suavizada; dos variantes de pose",
  "fuente": ["gestic §7.1 (G3, G33)", "hipótesis del equipo para el dibujo"],
  "como_se_obtiene": "herramientas/palitos.py", "apto_para": ["accion"], "origen": "propio",
  "licencia": {"tipo": "propia", "credito": null, "prueba": null, "fecha": null},
  "creo": "creador-de-personajes", "medida": {"programa": null, "resultado": null},
  "visto_u_oido_por": null, "firmas": [], "estado": "borrador"
}
```

Los 25° son el tope de inclinación que la ficha de Tin permite fuera de pelea y lo que propone gestic §7.1 para el
asombro. Los nombres `sorpresa_suave`, `asombro_a` y `asombro_b` son de ejemplo: no existen.

### D.6 Controles propuestos

Ninguno existe hoy para actuación y **todos los umbrales son [hipótesis del equipo]** (gestic §8.5).

| # | Control | Avisa cuando |
|---|---|---|
| 1 | Silueta legible | Una mano queda dentro del círculo de la cabeza o pegada al torso |
| 2 | No gemelar | Menos de 8° de diferencia entre los dos brazos y menos de 2 fotogramas de desfase durante más de 12 fotogramas, salvo pose marcada simétrica |
| 3 | Cambio de expresión por tramo | Pasan más de N segundos sin cambio en un personaje en cuadro (N por público) |
| 4 | Una idea por pose | Una pose dura menos de 6 fotogramas (adultos) o menos de 30 (1–3 años) |
| 5 | Cambio dentro de la pose | La expresión cambia mientras la cabeza gira más de 5° por fotograma |
| 6 | Mirada antes que cuerpo | La pose cambia sin que antes cambie la mirada o la cabeza |
| 7 | Gesto antes que palabra | El gesto llega después de la palabra (G63). Regla de partida: 3–6 fotogramas antes de la sílaba fuerte (gestic §4.2; la cifra es hipótesis) |
| 8 | Parpadeo | Menos de 6 o más de 30 por minuto en diálogo, o parpadeo sobre el dato |
| 9 | Cara y cuerpo coinciden | No coinciden y el guion no marca «subtexto» |
| 10 | Gesto vetado por mercado | Aparece uno de la lista de gestic §4.3 (anillo «OK», manos en la cintura como seguridad, señalar a personas, guiño) |
| 11 | Sincronía labial (avatares) | El sonido va más de 1 fotograma por delante o más de 3 por detrás (G82) |

A estos se suma el que pidió el diagnóstico del piloto: **imagen quieta** (tope de segundos con menos del 2 % del cuadro
en movimiento), con su caso fallido, el propio piloto (diag, d.2). Es la medida M3 de emo06 §11.

---

## E. Prioridad de llenado para producir en serie

### E.1 Orden

1. **El largo de Tin & Tan.** Es lo que está en producción y donde el dueño oyó la voz plana.
2. **Infantil** (Tiky y Lumi). Bloqueado en voz: las dos fichas dicen «Voz: por definir».
3. **Anuncios.** Bloqueado en gesto: no hay ningún avatar cargado; las licencias cambian por cliente (C.6).

### E.2 Emociones de la primera tanda

Salen de la curva de 80 s con dos «loops» del estudio del nicho (nicho §4.1: curiosidad y conflicto en el gancho,
primer asombro, sorpresa y vértigo, pico de asombro, calidez y curiosidad en el cierre; un «loop» se resuelve con
alivio, risa o asombro) y de las siete emociones de voz del canal (voz §2).

| Id | Emoción | Dónde va en la curva | Estado de la evidencia en voz |
|---|---|---|---|
| E09 | Curiosidad | Gancho y cierre | sin perfil |
| E02 | Entusiasmo | Arranque y giros | alta |
| E14 | Suspenso | Antes de cada dato | sin comprobar |
| E04 | Sorpresa | El salto que rompe la regla | sin fuente leída |
| E05 | Asombro | Primer asombro y remate | sin perfil |
| E03 | Diversión y humor | Resolución de un «loop»; la picardía de Tan | media |
| E35 | Alivio | Resolución de un «loop» | baja |
| E08 | Triunfo | Quien va ganando | hereda de entusiasmo [hipótesis] |
| E36 | Calma | Cierre cálido | baja-media |

Aviso: **las emociones que más usa el canal son las peor estudiadas** (voz §0.4). De estas nueve, solo el entusiasmo
tiene evidencia alta en voz. La primera tanda es, sobre todo, una prueba de oído.

### E.3 Cuántas entradas son (estimación de diseño, no dato de ningún estudio)

| Banco | Cuenta | Entradas |
|---|---|---|
| **Voz** | 2 neutros (Tin, Tan) + 9 emociones × 2 niveles | **20** |
| **Música** | 9 pistas por capas, una por emoción (la de alivio, como resolución de la de suspenso) | **9** |
| **Efectos** | 10 tipos (todos los de C.3 menos la firma) × 3 tomas | **30** |
| **Silencio** | Las 3 de C.4 | **3** |
| **Firma** | Los 4 sonidos del lápiz bumerán, que ya existen: solo firmarlos | (4, ya hechos) |
| **Expresión y pose** | 9 emociones × 2 niveles × 2 personajes = 36; más 5 por personaje (2 de espera, 2 de vuelo, 1 de escucha) = 10 | **46** |
| **Total de la primera tanda** | | **108** |

Para llenar las 18 entradas de voz con emoción hacen falta entre 72 y 108 líneas generadas en local (18 entradas × 2
personajes × 2 o 3 escrituras: B.5, paso 4), todas a 0 créditos. De las 46 de gesto, las 10 de espera, vuelo y escucha
van primero: son las que arreglan lo que el piloto dejó quieto.

### E.4 Tandas siguientes (solo orden de magnitud)

- **Infantil.** Gesto: alegre, triste y enojado suave como base (el orden en que los niños nombran las emociones: gestic §6.2, G77), más sorpresa, curiosidad, ternura y calma: 7 emociones × 2 niveles × 2 personajes = 28, más espera y escucha. **No se usan** miedo, horror, asco ni tristeza sin consuelo en contenido para 1 a 3 años (emo01 §5.2). La música no usa el racimo de miedo y los efectos van sin golpes fuertes ni estridencias (música §9.1; `manual/08_audio.md`). Decide la psicóloga. Voz: no se puede empezar hasta que haya voz definida.
- **Anuncios.** Se llenan por cliente. Las emociones de más riesgo ahí son culpa y envidia (emo01 §2.1 y §5.2), y un pedido nunca va pegado a un susto fabricado (emo01 §5.1). Sin cuenta de entradas: depende del producto.

### E.5 Qué cuesta cero y qué pediría gasto

| Costo cero (no necesita créditos ni dinero) | Pediría gasto o permiso (**no autorizado; cada uno necesita el sí del dueño**) |
|---|---|
| Neutros y variantes con la voz local; medir con `medir_voz.py` | Probar ajustes de `seed_audio`: créditos (referencia: 1,2 por 30 palabras, diag c) |
| Probar la marca de acento del conversor de Kokoro | Un motor de voz con estilo: cuenta nueva y dinero, sin cotizar |
| Música y efectos por síntesis propia (`sonido_canal.py`) | Música o efectos generados en la plataforma contratada: créditos (tarifas en `manual/08_audio.md`, «Capas», sin verificar hoy) |
| Poses y expresiones de Tin y Tan por código (`palitos.py`), hechas por el Creador | Hojas de expresión generadas para Tiky y Lumi: créditos, sin cotizar |
| Medir con `ffmpeg` y `numpy`, que ya están | Instalar un programa de medida nuevo: no es dinero, pero **sí** necesita su permiso |
| Escribir las fichas y los controles | Descargar pistas de una biblioteca libre: sin costo según la fuente, pero cada descarga se pide antes |

El costo que sí tienen las entradas de costo cero es tiempo de máquina, tiempo de los oficios que firman y la escucha
del dueño.

---

## F. Lo que es hipótesis sin probar y lo que depende de fuentes sin abrir

### F.1 Hipótesis del equipo que sostienen este diseño

1. **Que mover las medidas en una voz sintética produzca la emoción buscada.** No se leyó ningún estudio que lo compruebe; casi toda la evidencia es de actores humanos (voz §6 y §7.14).
2. **Que la voz local pueda moverse** con texto, velocidad y la marca de acento. Nada probado ni documentado (voz §7.10). Si no puede, el banco de voz cambia de motor, y eso pide gasto.
3. **Los perfiles de sorpresa, asombro y curiosidad** en voz y de asombro y curiosidad en música: no tienen fuente (voz §2; música §2.2, filas ◇).
4. **Todo perfil «heredado»** de una emoción vecina (B.2 y C.2).
5. **Todos los cortes** de voz, de música (M1–M10) y de gesto (los 11 controles): ninguno está validado.
6. **Que la interpolación entre poses se lea como niveles de intensidad** y que las mezclas se lean como mezcla (gestic §8.4).
7. **Que el contraste entre tramos sea lo que el dueño llama «boom».** Es lectura de medidas; los textos comparados no eran los mismos y nadie lo ha validado al oído (diag, c2).
8. **La escala de intensidad 1–5 aplicada a los tres bancos por igual,** y que «un nivel» signifique lo mismo en voz, música y gesto.
9. **La equivalencia entre las emociones del catálogo y las categorías de los estudios** (voz §6).
10. **Que algo de esto mueva la retención.** Ningún estudio se hizo con videos verticales de 60–90 s ni con muñecos de palitos (emo01, «Cómo se leyó cada fuente»).
11. **Público internacional:** la emoción en la voz se reconoce mejor dentro de la propia cultura, y una ironía sutil puede perderse (voz §6, V9); varios gestos cambian de significado por país (gestic §4.3).

### F.2 Lo que depende de fuentes aún no abiertas

Filas de `estudios/2026-12-06_fuentes_pendientes_de_abrir.md`. Cuando una se abra, se corrige la entrada del banco que
depende de ella.

| Fila | Fuente | Qué cambiaría en los bancos |
|---|---|---|
| 1 | Juslin y Laukka, 2003 | Tabla de pistas por emoción en voz y en música; el ataque de la voz. Podría dar perfil a ternura |
| 10 | Banse y Scherer, 1996 (tablas) | Los números que hoy faltan en el banco de voz |
| 11 | GeMAPS | La definición exacta de la medida de brillo, que hoy se cita de memoria |
| 32 | Kamiloğlu y otros, 2020 (último tercio) | Si hay perfil del asombro y de las emociones positivas del canal |
| 33 | Theune y otros, 2006 | Las reglas de suspenso con sus cifras: hoy sostienen `VOZ-E14` sin comprobar |
| 34 | Goudbeek y Scherer, 2010; Laukka y otros, 2016 | Pistas de alivio e interés |
| 122 | Artículos sobre la sorpresa en la voz | El perfil de `VOZ-E04` |
| 123 | Licencia completa de openSMILE | Si se podría usar como control interno |
| 7 | Bresin y Friberg, 2011 | Rangos de tempo por emoción: hoy no hay ninguno |
| 8 | Micallef Grimaud y Eerola, 2022 (tablas) | Valores medios de cada señal musical por emoción |
| 9 | Gabrielsson y Lindström, 2010 | La revisión base de señales musicales |
| 27, 28, 29 | Schubert; Huron; Chion | Retardos entre música y emoción; expectativa y sorpresa; sincronía |
| 30 | EBU R 128 s1 y s2 | Cifras de sonoridad para anuncios y «streaming» |
| 31, 118 | Suno; Epidemic Sound y Artlist | Derechos y precios, si algún día se compra música |
| 26 | Annie Awards, reglas | Criterios de música, montaje y animación de personaje |
| 100 | Normas de sincronía entre audio y video | El margen del golpe y de la boca |
| 35 | Matsumoto y Hwang, 2012 | La pose de triunfo y sus tiempos: `GES-…-E08` |
| 65 | Roether y otros, 2009 | Qué articulaciones del andar distinguen cada emoción: sirve directo al muñeco de palitos |
| 70, 71, 109 | Lasseter, 1987; notas de Ollie Johnston; tutorial de parpadeo | Silueta, «gemelos», cambio de expresión dentro de la pose y dentro del parpadeo |
| 72 | Tinwell y otros, 2011 | Qué parte de la cara vuelve inquietante a un avatar |
| 73, 113 | Sistema BAP; modelo EMOTE | La lista de mandos del banco de poses |
| 74 | McNeill, 1992 | La clasificación de gestos como cita exacta |

### F.3 Huecos de este capítulo

1. `manual/15_manual_de_emociones.md` no está todavía en `manual/`: los identificadores E01–E38 de A.2 son provisionales.
2. La separación voz–música (8 frente a 16 LU) sigue sin decidir (C.5).
3. El silencio antes del remate tiene dos cifras: 6 fotogramas en el programa y 9–15 como corte propuesto (C.4).
4. La partitura de ejemplo dice 24 fotogramas por segundo y el canal usa 30 (A.8).
5. No hay programa que mida la actuación ni que cruce partitura y banco (A.7, A.8).
6. No está decidido dónde viven los archivos de los bancos (A.8).
7. Las fichas de Tin y de Tan nombran como voz a las voces de pago aprobadas en noviembre, y el piloto usó las voces locales elegidas por el Motor (diag, c): el neutro del banco hay que grabarlo sabiendo cuál de las dos es la voz del personaje. Lo decide el dueño al oír.
8. Ninguna entrada está llena, medida ni firmada: `motor_de_accion/banco/firmas.md` no tiene filas.
