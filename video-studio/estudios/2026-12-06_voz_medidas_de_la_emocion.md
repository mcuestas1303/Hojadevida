# Voz: las medidas de la emoción y el banco de emociones de voz — 2026-12-06

- **Encargo del dueño, textual** (tras oír el piloto: la voz «no tiene ese boom… esa emoción», «bien plana»): «tendría
  que haber una especie de banco de emociones, pero en las voces […] o más allá de un banco de emociones, tratar de
  entender cómo debe de variar la tonalidad a nivel de frecuencia o la medida que necesites evaluar para poder obtener
  esas sensaciones y esas reacciones en el público».
- **Qué es este archivo:** qué medidas del sonido llevan emoción en el habla, qué dirección toma cada una por emoción,
  cómo medirlas en un archivo con lo que ya hay en el repositorio, qué palancas da cada motor de voz y el diseño del
  banco. **No se generó audio, no se instaló nada y no se gastaron créditos.**
- **No repite:** la elección de voces, la velocidad, el tono medio, el brillo y la sonoridad están en
  `2026-12-05_voz_que_atrae_atencion.md` (ahí están Rodero 2017 y Niebuhr 2020 sobre monotonía y voz carismática);
  licencias y precios, en `2026-12-05_alternativas_de_voz.md`; el historial de pruebas, en
  `canales/nostalgia-tin-y-tan/voces.md`. La «partitura emocional» está en la sección 10 de
  `2026-12-06_oficio_de_la_emocion_animacion_y_accion.md`.
- **Marcas:** **L** = leído hoy en la fuente · **2M** = de segunda mano (resumen de buscador o cita en otro artículo) ·
  **[hipótesis del equipo]** = no sale de ninguna fuente. Confianza: alta, media o baja. Todas las URL se leyeron el
  2026-12-06.

## 0. Lo que importa para decidir

1. **La literatura da direcciones, casi nunca umbrales.** Los estudios base dicen «sube», «baja» o «más variable»
   respecto a una voz neutra; no dicen «a partir de X semitonos hay entusiasmo». Los pocos números que existen son de
   un estudio y unos actores concretos. Cualquier corte del control automático es hipótesis a calibrar con el oído del
   dueño.
2. **Lo que más separa una voz viva de una plana es cuánto se mueve, no dónde está:** rango y variabilidad del tono,
   variación de la intensidad y cambios de velocidad. El nivel y el rango del tono siguen sobre todo a la **activación**
   de la emoción (V1, V3). Coincide con lo que el dueño llama «boom».
3. **La forma del contorno no identifica la emoción.** No hay una «melodía del asombro» que copiar (V3). El banco no
   puede ser una lista de curvas; tiene que ser una lista de **desviaciones respecto al neutro de cada personaje**.
4. **Las emociones que más usan estos videos son las peor estudiadas.** Hay evidencia sólida para alegría/euforia,
   miedo, enojo y tristeza; poca y de estudios sueltos para alivio, diversión e interés; casi nada utilizable para
   asombro y sorpresa en habla (V7).
5. **Kokoro, el motor local elegido, no tiene palanca de emoción.** Documenta voz y velocidad. El resto hay que
   conseguirlo con el texto, con una marca de acento que existe en su código pero no en su documentación, o cambiando
   de motor para las líneas que lo necesiten (sección 4).
6. **Medir no es oír.** Con actores profesionales, los oyentes aciertan la emoción en torno a 55–65 % (V1); una medida
   en rango no garantiza que el público sienta la emoción. La última palabra es de una persona.

## 1. Qué medidas llevan emoción en el habla

### 1.1 Fuentes

| Id | Fuente | Qué se leyó | Marca |
|---|---|---|---|
| V1 | Scherer, K. R. (2003). «Vocal communication of emotion: A review of research paradigms». *Speech Communication* 40, 227–256. https://archive-ouverte.unige.ch/unige:102083 | Texto completo (tabla 1, tabla 2, reconocimiento) | L |
| V2 | Banse, R. y Scherer, K. R. (1996). «Acoustic profiles in vocal emotion expression». *Journal of Personality and Social Psychology* 70(3), 614–636. https://archive-ouverte.unige.ch/unige:102055 (PDF leído en la copia de la Universidad de Bonn) | Introducción, método y reconocimiento; las tablas de perfiles no se extrajeron legibles | L parcial |
| V3 | Bänziger, T. y Scherer, K. R. (2005). «The role of intonation in emotional expressions». *Speech Communication* 46, 252–267. https://access.archive-ouverte.unige.ch/access/metadata/f22bc9b8-24cb-41bc-8176-662942717c97/download | Resumen y resultados | L |
| V4 | Juslin, P. N. y Laukka, P. (2003). «Communication of emotions in vocal expression and music performance: Different channels, same code?». *Psychological Bulletin* 129(5), 770–814. https://doi.org/10.1037/0033-2909.129.5.770 | **No se pudo leer** (sin copia abierta que cargara). Solo se confirmó por terceros que reseña 104 estudios de voz y 41 de música | 2M |
| V5 | Rosenberg, A. y Hirschberg, J. (2005). «Acoustic/prosodic and lexical correlates of charismatic speech». *Interspeech 2005*, 513–516. https://www.cs.columbia.edu/~julia/files/rosenberg_hirschberg_05.pdf | Texto completo (los coeficientes salieron ilegibles; solo direcciones) | L |
| V6 | Cheang, H. S. y Pell, M. D. (2008). «The sound of sarcasm». *Speech Communication* 50, 366–381. https://www.cs.columbia.edu/~julia/papers/cheangDell08.pdf | Resumen, método y resultados | L |
| V7 | Kamiloğlu, R. G., Fischer, A. H. y Sauter, D. A. (2020). «Good vibrations: A review of vocal expressions of positive emotions». *Psychonomic Bulletin & Review* 27(2), 237–265. https://doi.org/10.3758/s13423-019-01701-x (texto abierto vía Europe PMC, PMC7093353) | Dos tercios del texto; faltó el tramo final | L parcial |
| V8 | Quinto, L., Thompson, W. F. y Keating, F. L. (2013). «Emotional communication in speech and music: The role of melodic and rhythmic contrasts». *Frontiers in Psychology* 4:184. https://frontiersin.org/articles/10.3389/fpsyg.2013.00184/full | Tabla 1 (habla) | L |
| V9 | Laukka, P. y Elfenbein, H. A. (2021). «Cross-cultural emotion recognition and in-group advantage in vocal expression: A meta-analysis». *Emotion Review* 13(1), 3–11. https://profiles.wustl.edu/en/publications/cross-cultural-emotion-recognition-and-in-group-advantage-in-voca/ | Resumen | L (resumen) |
| V10 | Eyben, F. et al. (2016). «The Geneva Minimalistic Acoustic Parameter Set (GeMAPS) for voice research and affective computing». *IEEE Transactions on Affective Computing* 7(2), 190–202. https://opus.bibliothek.uni-augsburg.de/opus4/38554 | **El PDF no cargó**; lo que se dice del conjunto sale de la documentación de openSMILE (T2) | 2M |
| V11 | Theune, M., Meijs, K., Heylen, D. y Ordelman, R. (2006). «Generating expressive speech for storytelling applications». *IEEE Trans. Audio, Speech and Language Processing* 14(4), 1137–1144. https://research.utwente.nl/en/publications/generating-expressive-speech-for-storytelling-applications/ | Solo el resumen; el PDF no cargó | 2M |

### 1.2 Las medidas, una por una

| Medida | Qué es | Qué lleva | Fuente y confianza |
|---|---|---|---|
| **F0 media o piso** (tono) | Frecuencia fundamental: las vibraciones por segundo de las cuerdas vocales | Sube con las emociones de activación alta (enojo, miedo, alegría/euforia, estrés) y baja con tristeza | V1 tabla 1, V2 · alta |
| **Rango de F0** | Distancia entre lo más grave y lo más agudo de la frase | Se ensancha con activación alta y se estrecha con tristeza y aburrimiento. En experimentos de síntesis fue la variable que más movió el juicio de los oyentes: rango estrecho se oyó triste; rango amplio, activado | V1 tabla 1 y sección de síntesis · alta |
| **Variabilidad de F0** | Cuánto se dispersa el tono alrededor de su centro (desviación típica) | Sube con enojo y alegría; baja con tristeza y **aburrimiento** | V1 tabla 1 · alta |
| **Contorno de F0** | La forma de la curva a lo largo de la frase | Nivel y rango cambian con la activación; en cambio hubo «comparatively little evidence for qualitatively different contour shapes» por emoción. Los contornos descendentes aparecen con enojo y tristeza | V3 (cita), V1 tabla 1 · media-alta |
| **Intensidad media** | Energía de la voz (volumen) | Sube con enojo, miedo, alegría y estrés; baja con tristeza | V1 tabla 1 · alta |
| **Rango o variación de intensidad** | Cuánto cambia el volumen dentro de la frase | La voz alegre es fuerte y además **variable** en volumen | V7 · media |
| **Velocidad** (sílabas por segundo) | Ritmo de habla y de articulación | Sube con enojo y miedo, y con alegría de forma menos constante; baja con tristeza y aburrimiento. En síntesis, rápido se oyó alegre y lento, triste | V1 tabla 1 y sección de síntesis · media-alta |
| **Pausas** | Silencios dentro y entre frases | Los estudios base las mencionan como parámetro temporal, pero no dan un patrón por emoción. Su uso para suspenso viene de la narración oral (V11) | V2 (mención) · baja; V11 · 2M |
| **Energía en agudos / inclinación espectral** | Cuánta energía queda por encima de ≈ 1 kHz respecto a los graves; una voz tensa o fuerte tiene más | Sube con enojo y miedo, algo con alegría; baja con tristeza. Es la medida que ayuda a separar emociones de **igual activación**, cosa que tono, energía y velocidad no hacen bien | V1 tabla 1 y texto · media-alta |
| **Jitter, shimmer y HNR** | Irregularidad ciclo a ciclo del tono (jitter) y de la amplitud (shimmer); proporción entre sonido armónico y ruido (HNR) | Evidencia escasa y tentativa. El sarcasmo bajó el HNR frente a la sinceridad (V6); alivio, interés y orgullo aparecen con HNR más alto que el neutro en un estudio cada uno (V7) | V6, V7 · baja |
| **Ataque** (rapidez con que arranca el sonido) | Pendiente de subida de la energía al empezar una sílaba o frase | Se atribuye a V4 (ataques rápidos en enojo y alegría, lentos en tristeza y ternura), pero **V4 no se pudo leer**: va a «sin comprobar» | V4 · sin comprobar |

**Voz carismática o atractiva (V5, confianza media).** En discurso político estadounidense, las frases valoradas como
más carismáticas tenían F0 media más alta, mayor desviación de F0 y habla más rápida; la intensidad media rozó la
significación (los audios se habían igualado en volumen, así que el estudio no puede decir mucho de ella). Las
valoraciones de «entusiasta» y «apasionado» fueron con el carisma; «aburrido», en contra. Es correlación, en un género
que no es el nuestro. Los números de Niebuhr (24,9 frente a 12,3 semitonos de rango) ya están en el estudio del 12-05.

**Monotonía y atención.** No se añade fuente nueva: lo leído es Rodero, Potter y Prieto 2017 y Potter 2018, ya
recogidos en el estudio del 12-05. Lo que este estudio aporta es el dato de V1: **poca variabilidad y poco rango de
F0 más habla lenta es el perfil acústico del aburrimiento**. Una línea plana no suena «neutra»; suena aburrida.

**Cuánto reconoce un oyente (V1, V2, alta).** Con actores, el acierto medio ronda 55–65 %, unas cinco o seis veces el
azar, y es menor que con la cara (≈ 75 %). En V2, con 14 emociones, el acierto medio fue 48 %: el enojo intenso (78 %) y
el aburrimiento (76 %) se reconocen muy bien; euforia, pánico, vergüenza y asco quedaron por debajo de 40 %. La euforia
se confunde con otras emociones de activación alta: **más energía en la voz no asegura que se oiga alegría**.

## 2. Tabla por emoción para estos videos

**Cómo leerla.** Las siete emociones del canal no son las categorías de la literatura; la columna «equivale a» dice con
qué categoría estudiada se empareja cada una, y **ese emparejamiento es [hipótesis del equipo]**. Dirección respecto a
la voz neutra del mismo hablante: ↑ sube · ↓ baja · ↔ parecido · (↑) evidencia débil o inconstante · ? sin dato.
**La literatura leída da solo direcciones**; los únicos números están en la tabla 2.1 y son de un solo estudio.

| Emoción del video | Equivale a (literatura) | F0 media | Rango y variabilidad de F0 | Intensidad | Velocidad | Pausas | Agudos / calidad | Fuente · confianza |
|---|---|---|---|---|---|---|---|---|
| **Entusiasmo / energía** | Alegría, euforia; voz carismática | ↑ | ↑ más variable | ↑ y más variable | (↑) | ? | (↑) más brillo | V1, V2, V5, V7 · alta |
| **Tensión / suspenso** | Miedo o ansiedad (en quien habla); suspenso narrado | ↑ | ↑, a veces ↓ | ↑ | ↑ en miedo; **↓ en suspenso narrado** | más y más largas antes del dato [hipótesis del equipo] | ↑ | V1 · alta para miedo; V11 · 2M para suspenso |
| **Sorpresa** | Sin categoría con datos de habla en lo leído | ? (inconstante entre idiomas) | (↑) rango más amplio | ? | ? | ? | ? | Solo resúmenes de buscador · baja, sin comprobar |
| **Asombro** | *Awe*: aparece en muy pocos estudios | ? | ? | ? | ? | ? | ? | V7 · sin perfil utilizable |
| **Humor / picardía** | Humor frente a neutro; ironía o sarcasmo | ↑ en humor; **↓ en sarcasmo** frente a humor y sinceridad | ↑ en humor; en sarcasmo, menor que en sinceridad | ↑ | ↓ (más lento que el neutro en los dos) | ? | HNR ↓ en sarcasmo | V6 · media (un estudio, inglés canadiense); V7 para diversión: F0 ↑ e intensidad ↑ |
| **Alivio** | *Relief* | ↑ | ? | ↑ | más rápido que interés | ? | HNR ↑ | V7 · baja (un estudio por medida) |
| **Calma de cierre** | Contento, placer, ternura (activación baja y positiva) | ↔ moderada; ↓ en ternura | ? | moderada o ↓ | ↓ | ? | ? | V7 · baja-media |

**Tres avisos que salen de la tabla.**

1. **Asombro y sorpresa no tienen receta acústica en lo leído.** Lo que se haga con ellas sale de pruebas de oído, no de
   un número. Propuesta de arranque **[hipótesis del equipo]**: asombro = frenar, pausa antes del dato y una sola
   palabra con el tono más alto de la frase; sorpresa = salto brusco de tono y volumen en la primera palabra.
2. **La calma se confunde con el aburrimiento y la tristeza si se cae el rango.** Las tres bajan velocidad e
   intensidad; lo que distingue al aburrimiento es poca variabilidad y poco rango (V1). La calma de cierre baja
   velocidad y volumen, pero **conserva movimiento de tono** [hipótesis del equipo, apoyada en V1].
3. **Suspenso no es miedo.** El miedo acelera; el suspenso narrado, según el resumen de V11, sube tono e intensidad
   mientras frena. Como V11 no se leyó entero, esa dirección va a «sin comprobar».

### 2.1 Los únicos números citables (un solo estudio, V8)

Frases habladas por actores, medias por emoción. Sirven para ver el **orden de magnitud**, no para fijar objetivos.

| Emoción | F0 media (Hz) | Desviación de F0 (Hz) | Intensidad (dB) | Duración de la frase (s) |
|---|---|---|---|---|
| Neutra | 163,5 | 28,0 | 71,7 | 2,90 |
| Alegría | 233,7 | 58,9 | 74,0 | 2,85 |
| Enojo / irritación | 213,5 | 41,4 | 73,8 | 2,42 |
| Miedo | 222,9 | 27,9 | 74,8 | 2,31 |
| Ternura | 169,3 | 33,1 | 68,8 | 3,24 |
| Tristeza | 174,4 | 21,7 | 68,8 | 3,10 |

Lectura **(cálculo propio sobre esas medias, no cifra del artículo)**: la alegría quedó ≈ 6 semitonos por encima del
neutro, con el doble de desviación de tono y ≈ 2 dB más; la ternura, casi al tono del neutro, ≈ 3 dB por debajo y más
lenta. El miedo subió el tono sin ganar variación: activación alta no implica voz variada.

## 3. Cómo medirlo en un archivo de voz

### 3.1 Qué calcula cada programa

| Programa | Qué calcula | Fuente | Estado aquí |
|---|---|---|---|
| **Praat / parselmouth** | Parselmouth da los algoritmos de Praat desde Python, con los mismos argumentos que sus comandos: contorno de F0 (`to_pitch`), de intensidad (`to_intensity`), espectrograma. Praat tiene además un informe de voz con cortes de voz, jitter, shimmer y ruido aditivo (HNR) | T1: https://parselmouth.readthedocs.io/en/stable/examples/plotting.html · https://www.fon.hum.uva.nl/praat/manual/Voice.html · L | **No instalado**. Es la referencia de casi toda la literatura (V6 midió con Praat) |
| **openSMILE (eGeMAPS)** | Conjuntos estándar GeMAPS, eGeMAPS y ComParE 2016; eGeMAPSv02 da 88 valores por archivo: F0 en semitonos (media, variación, percentiles, pendientes), sonoridad y sus picos por segundo, jitter, shimmer, HNR, segmentos sonoros por segundo y largo medio de los tramos sonoros y sordos | T2: https://audeering.github.io/opensmile-python/ · L | **No instalado**. Ojo con la licencia: la página dice «It is not allowed to use the open-source version of openSMILE for any sort of commercial product»; antes de usarlo en un canal que monetiza hay que leer la licencia completa |
| **librosa** | Estimación de F0 (`pyin`), energía por tramos, centroide espectral, detección de ataques | La página de la documentación no cargó (404) · **sin comprobar**, se cita de conocimiento general | **No instalado** |

### 3.2 Qué hay ya en el repositorio (revisado hoy)

- **`herramientas/control_de_voz.py` (45 líneas) existe y mide una sola cosa: palabras.** Recorre
  `05_audio/linea_de_tiempo.json`, pasa cada `voz_NN_<quien>.wav` por `revisar_voz.py` y da NO PASA si el reconocedor
  oye otra palabra que la del guion. Su propia cabecera lo dice: no juzga acento, entonación ni mezcla. **No mide
  nada de prosodia.**
- **`revisar_voz.py`**: reconocimiento con Whisper `small.en` vía `sherpa_onnx`; lee el audio con `wave` y `numpy`;
  con `--tramos` parte por silencios (≥ 0,25 s a −35 dB) y da tiempos.
- **`sonido_canal.py`**, **`postpro.py`**, **`analizar_video.py`**: `ffmpeg` por `subprocess` (`ebur128` para LUFS,
  `silencedetect` para pausas, `loudnorm`, `rubberband`) y `numpy`.
- **Bibliotecas de audio presentes:** `numpy`, `wave` (estándar), `sherpa_onnx`, `onnxruntime` y el programa `ffmpeg`
  (versión 9.0.2 en este equipo). **Ausentes en este Python:** `scipy`, `librosa`, `parselmouth`, `opensmile`,
  `soundfile`, `torch` y `kokoro` (no se pudo importar aquí; se generó en otro entorno).
- **No hay ninguna herramienta en `herramientas/` que calcule F0.** Las medidas de tono del estudio del 12-05 se
  guardaron en `voces_locales/prueba/medidas.json`, fuera del repositorio; el guion que las hizo no está en
  `herramientas/`. Conviene recuperarlo o rehacerlo antes que instalar nada.
- **Conclusión:** las siete medidas de abajo se pueden calcular con `numpy` + `ffmpeg` + el texto del guion, sin
  instalar nada. Jitter, shimmer y HNR no se proponen: piden Praat para ser fiables, su evidencia es la más débil
  (1.2) y en una voz sintética describen al modelo más que a la emoción [hipótesis del equipo].

### 3.3 Siete medidas para el control «la línea no es plana»

Todas se calculan **por línea** y se comparan con **el neutro del mismo personaje en el mismo motor** (una lectura de
referencia aprobada), nunca con un número absoluto. **Todos los cortes son hipótesis a calibrar contra voces que el
dueño apruebe; hoy no hay ninguno validado.**

| # | Medida | Cómo se calcula (con `numpy` y `ffmpeg`) | Qué delata |
|---|---|---|---|
| 1 | **Rango de F0 en semitonos** | F0 por autocorrelación en ventanas de ≈ 40 ms cada 10 ms, buscando entre 75 y 400 Hz y descartando ventanas sin voz; rango = 12·log2(percentil 95 / percentil 5) | Voz plana. Es la medida con más respaldo (V1) y la que ya usó el estudio del 12-05 |
| 2 | **Desviación de F0 en semitonos** | Desviación típica de 12·log2(F0 / mediana de la línea) sobre las ventanas con voz | Plana aunque tenga un pico aislado que infle el rango |
| 3 | **Nivel de F0 respecto al neutro** | 12·log2(mediana de la línea / mediana del neutro del personaje) | Si la línea sube o baja de registro como pide la ficha (entusiasmo ↑; cierre ↔ o ↓). Vigila además que Tin no invada el registro de Tan |
| 4 | **Variación de intensidad** | Energía RMS en dB cada 10 ms, solo en tramos con voz; se reporta desviación típica y percentil 95 menos percentil 10 | Volumen parejo de principio a fin. Se mide **antes** del compresor y de `loudnorm`, que la aplastan |
| 5 | **Velocidad de articulación** | Sílabas del texto del guion (contadas por regla de vocales, sobre el texto exacto de `linea_de_tiempo.json`) ÷ segundos de habla sin pausas | Si la línea corre o frena respecto al neutro; el canal ya trabaja en sílabas por segundo |
| 6 | **Proporción y lugar de las pausas** | `silencedetect` (ya en el repositorio) con umbral −35 dB y mínimo 0,15 s: segundos de pausa ÷ duración, número de pausas y en qué palabra cae cada una (cruzando con `--tramos`) | Frases de corrido sin respiro, o la pausa antes del dato que pide la ficha y no está |
| 7 | **Brillo (inclinación espectral)** | Espectro medio de los tramos con voz; diferencia en dB entre la energía de 1–5 kHz y la de 50–1000 Hz | Voz apagada frente a voz tensa o proyectada. Las bandas imitan la medida de eGeMAPS, **citada de memoria: confirmar en V10** |

**Reglas del control [hipótesis del equipo].**

- **Primero el neutro.** Sin una lectura de referencia aprobada por personaje y por motor, el control no tiene con qué
  comparar y solo informa.
- **Dos niveles de salida:** «informa» (imprime las siete medidas y la diferencia con el neutro) mientras no haya
  calibración; «NO PASA» solo cuando haya cortes sacados de voces aprobadas.
- **De dónde saldrán los cortes:** de las líneas que el dueño apruebe y de las que rechace. Con ≈ 10 de cada lado por
  personaje se fija el corte entre las dos nubes; hasta entonces, la única referencia propia es la del 12-05, que
  descartó por planas las voces con menos de ≈ 8,5 semitonos de rango, y también es hipótesis.
- **El control de diálogo mira el conjunto:** una pieza donde todas las líneas tienen el mismo rango y la misma
  velocidad es plana aunque cada línea pase (la partitura pide que la intensidad cambie de un tramo a otro).
- **El estimador de F0 propio hay que validarlo** contra las medidas del 12-05 (mismas voces, mismos textos) antes de
  fiarse: la autocorrelación simple comete saltos de octava.

## 4. Qué puede controlar cada motor

Costos: solo los que la fuente oficial publica en la página leída hoy; el resto, **sin cotizar** (los precios leídos el
2026-12-05 están en el estudio de alternativas y no se releyeron).

| Motor | Palancas reales | Lo que no tiene | Fuente | Costo hoy |
|---|---|---|---|---|
| **Kokoro (local, el elegido)** | Voz (`voice=`), velocidad (`speed=`), corte del texto en trozos (`split_pattern`), pronunciación forzada con `[palabra](/fonemas/)`. En el código de su conversor de texto a fonemas (misaki) hay además una marca de acento por palabra: `[palabra](+1)`, `(-1)`, `(+2)`, `(0.5)`, que añade, rebaja o quita el acento | Ninguna palanca de emoción, estilo ni SSML en la documentación. La marca de acento **no está documentada** y no se probó; no se sabe cuánto cambia el sonido. Tampoco está documentado que la puntuación cambie la entonación, ni la mezcla de voces | E1: https://huggingface.co/hexgrad/Kokoro-82M · https://github.com/hexgrad/kokoro · https://raw.githubusercontent.com/hexgrad/misaki/main/misaki/en.py · L | 0 (local, Apache-2.0) |
| **Higgsfield `seed_audio`** | Según `voces.md`: velocidad del habla (`speech_rate`) y un ajuste de intensidad de la expresión, sin probar. La página de voz de Higgsfield promete tono, velocidad y emoción por línea, y con otro de sus modelos, dirección en lenguaje natural | No hay referencia oficial de parámetros. En esquemas de terceros del mismo modelo aparecen `speech_rate`, `pitch_rate` y `loudness_rate` (2M, **sin comprobar** en Higgsfield) | E2: https://higgsfield.ai/text-to-speech · L (página comercial) | Sin cotizar hoy (0,3 créditos por frase el 2026-11-20, según `voces.md`) |
| **Gemini TTS** | Campo `style` por turno para emoción, forma de decir, prosodia, ritmo y volumen, en lenguaje natural; marcas en línea entre ángulos para sonidos y pausas (`<laugh>`, `<short pause>`); hasta 2 hablantes por petición; 30 voces prefijadas | El texto se trata como transcripción literal: una acotación escrita dentro del texto se lee en voz alta | E3: https://aistudio.google.com/docs/speech-generation · L | La página no trae precios: sin cotizar |
| **ElevenLabs (Eleven v3)** | Etiquetas de audio entre corchetes (`[whispering]`, `[shouting]`, `[laughing]`); mayúsculas para énfasis; puntos suspensivos para pausa y peso; velocidad de 0,7 a 1,2; `stability` (más bajo, más rango emocional; más alto puede sonar monótono) y `style` | No admite la marca SSML de pausa en v3; las marcas de fonemas solo en un modelo antiguo. Pide cuenta (fuera por ahora, ver `voces.md`) | E4: https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices · https://elevenlabs.io/docs/api-reference/text-to-speech/convert · L | Sin cotizar hoy |
| **Azure Speech** | Estilos con `mstts:express-as` (entre ellos `amazed`, `excited`, `surprised`, `relieved`, `joking`, `calm`, `sarcastic`) y su intensidad `styledegree` de 0,01 a 2; en voces HD, también como marcas entre corchetes. `prosody` con tono, contorno por puntos, rango, velocidad (0,5 a 2 veces) y volumen | El énfasis por palabra (`emphasis`) solo funciona en tres voces. Los estilos se aplican según el sentido del texto, no a ciegas | E5: https://learn.microsoft.com/en-us/azure/ai-services/speech-service/speech-synthesis-markup-voice · L | Sin cotizar |
| **Google Cloud TTS (SSML)** | `break` (tiempo o fuerza), `emphasis` (solo alrededor de frases completas), `prosody` con velocidad, volumen y tono en semitonos o porcentaje | Sin estilos de emoción salvo una vista previa para dos voces | E6: https://docs.cloud.google.com/text-to-speech/docs/ssml · L | Sin cotizar |
| **Chatterbox (local, MIT)** | `exaggeration` (por defecto 0,5; para habla expresiva, ≈ 0,7 o más) y `cfg_weight` (bajarlo a ≈ 0,3 frena el ritmo); etiquetas `[laugh]`, `[chuckle]`, `[cough]` en la versión Turbo | **Retirado y sin mantenimiento desde agosto de 2026**; todo audio lleva marca de agua inaudible; fija la voz con un clip de referencia | E7: https://github.com/resemble-ai/chatterbox · L | 0 (local) |
| **Orpheus (local, Apache-2.0)** | Ocho voces con nombre y etiquetas `<laugh>`, `<chuckle>`, `<sigh>`, `<cough>`, `<sniffle>`, `<groan>`, `<yawn>`, `<gasp>` | Son sonidos sueltos, no estilos de frase; instalación difícil en Windows (estudio del 12-05) | E8: https://github.com/canopyai/Orpheus-TTS · L | 0 (local) |

**Lectura para el canal.**

1. **Con Kokoro, la emoción se escribe en el guion y se ajusta después** [hipótesis del equipo]: frases cortas para
   energía, una pausa escrita antes del dato, la palabra clave al final, velocidad distinta por línea según la ficha
   (el parámetro es por llamada, así que cada línea puede llevar la suya) y, en edición, pausas y volumen por línea.
   Lo que **no** se consigue en edición es contorno: subir el tono entero no crea énfasis.
2. **La marca de acento de misaki es la primera prueba que hay que hacer** (0 créditos): si mueve el tono de la
   palabra marcada, es la palanca de énfasis que falta; si no, Kokoro no pasa de «neutro agradable».
3. **Si Kokoro no llega, el camino barato es mixto:** Kokoro para las líneas neutras y un motor con estilo
   (Gemini por instrucción, o Azure por estilo y grado) solo para las líneas de emoción alta. Riesgo: que el cambio de
   voz se note. Necesita cuenta, precio leído ese día y el sí del dueño.
4. **`seed_audio` ya está aprobada de oído por el dueño (Kevin y Zelda) y tiene dos ajustes sin probar.** Probar
   `speech_rate` y la intensidad de expresión cuesta créditos: necesita su autorización.

## 5. Diseño del banco de emociones de voz

### 5.1 Qué es

Un archivo por canal (propuesta: `canales/nostalgia-tin-y-tan/banco_de_voz.md`, **no se creó**) con **una ficha por
emoción y por personaje**. Cada ficha no guarda un audio modelo sino una **desviación respecto al neutro del
personaje** y la forma de pedirla al motor. Antes de las fichas va el **neutro** de Tin y el de Tan: una lectura
aprobada por el dueño, con sus siete medidas (3.3) anotadas. Sin neutro no hay banco.

### 5.2 Plantilla de ficha

| Campo | Contenido |
|---|---|
| **Id** | `V-<EMOCIÓN>-<PERSONAJE>`, por ejemplo `V-ASOMBRO-TAN` |
| **Qué se busca** | La sensación en el público, en una frase, y cuándo se usa (qué tipo de tramo) |
| **No debe sonar a** | La confusión vecina que hay que evitar (calma → aburrida; entusiasmo → gritona; picardía → sarcasmo hiriente) |
| **Medidas objetivo, relativas al neutro** | Las siete de 3.3 con dirección (↑ ↓ ↔) y, cuando exista, el intervalo sacado de líneas aprobadas. Hasta entonces: «por calibrar» |
| **Fuente de la dirección** | Id de fuente (V1…V11) o **[hipótesis del equipo]** |
| **Cómo se pide al motor** | Por motor: voz y velocidad; cómo se escribe el texto (largo de frase, puntuación, palabra clave, pausa); marcas; y ajustes de edición (pausa añadida, ganancia de la línea) |
| **Ejemplo de línea** | Una línea real del guion, en inglés, tal como se envía al motor |
| **Cómo se comprueba** | Las medidas que debe cumplir frente al neutro, más `control_de_voz.py` para las palabras |
| **Qué aprobó el dueño** | Fecha, archivo, motor y ajustes, sus siete medidas y su frase textual. Si rechazó, también, con el motivo |

### 5.3 Fichas de arranque (direcciones; ningún número fijado)

Mismas direcciones para los dos personajes; cambian el neutro de partida y el carácter (Tin entusiasta, Tan clara e
irónica, según el Creador). Todo lo de «cómo se pide» es **[hipótesis del equipo]** a probar con Kokoro.

| Ficha | Qué se busca | Medidas frente al neutro | Cómo se pide (Kokoro) | Ejemplo de línea | Fuente de la dirección |
|---|---|---|---|---|---|
| `V-ENTUSIASMO` | Contagiar energía; arranque y giros | F0 ↑ · rango y desviación ↑ · intensidad ↑ y más variable · velocidad ↑ leve · brillo ↑ | Frases de 3 a 6 palabras, exclamación, palabra clave al final; velocidad un punto arriba | `Look at that thing. It's HUGE!` | V1, V5, V7 · alta |
| `V-SUSPENSO` | Que el público espere el dato | Velocidad ↓ · pausa antes del dato · F0 e intensidad subiendo hacia el final | Frase partida en dos, puntos suspensivos o pausa añadida en edición; velocidad un punto abajo | `And right behind it... something bigger.` | V11 · 2M, sin comprobar |
| `V-SORPRESA` | Marcar el giro en una palabra | Salto de F0 y de intensidad al inicio · rango ↑ | Interjección sola como línea propia, seguida de pausa corta | `Wait. What?` | Sin fuente leída · hipótesis |
| `V-ASOMBRO` | Sensación de tamaño; el dato grande | Velocidad ↓ · pausas ↑ · una sola palabra en el punto más alto · intensidad ↔ o ↓ | Frase corta y lenta, el dato solo al final | `That tiny dot... is our whole sky.` | Sin fuente leída · hipótesis |
| `V-PICARDIA` | Complicidad, remate con gracia | F0 ↑ · rango ↑ · velocidad ↓ en la palabra del remate. **No** bajar el tono: eso es sarcasmo | Remate separado por coma o pausa; es la emoción natural de Tan | `Sure. Go poke the giant star.` | V6 · media |
| `V-ALIVIO` | Soltar la tensión tras el golpe | F0 ↑ leve · intensidad ↑ leve · arranque con soplo | Interjección de aire escrita y frase corta descendente | `Phew. Okay. We're still here.` | V7 · baja |
| `V-CIERRE` | Calma que deja ganas de otro | Velocidad ↓ · intensidad ↓ · F0 ↔ · **rango y desviación ≥ neutro** | Frase completa, velocidad un punto abajo, sin exclamación | `Same sky tomorrow. Bigger question.` | V7, V1 · baja-media |

### 5.4 Enlace con la partitura emocional

La partitura (sección 10 del estudio del oficio) ya tiene una columna **voz** por tramo. Regla propuesta:

1. **En la columna «voz» de cada tramo va un id del banco** (`V-SUSPENSO`), no un adjetivo libre. Una sola emoción de
   voz por tramo, como pide la partitura.
2. **Cada línea de `05_audio/linea_de_tiempo.json` hereda la emoción de su tramo** en un campo nuevo
   (`"emocion_voz": "V-SUSPENSO"`). Es una propuesta: hoy ese campo no existe.
3. **Al generar**, la línea se pide al motor con el «cómo se pide» de su ficha.
4. **Al controlar**, el control de 3.3 compara las medidas de la línea con las de su ficha y con el neutro del personaje.
5. **Al revisar la pieza entera**, se dibuja la curva medida (rango de F0, intensidad y velocidad por línea) junto a la
   intensidad 1–5 de la partitura: si la partitura sube y la voz no, el tramo está plano.
6. **Lo que el dueño apruebe o rechace vuelve a la ficha** y es lo que con el tiempo fija los cortes.

### 5.5 Orden de trabajo propuesto (nada cuesta créditos hasta el paso 4)

1. Rehacer o recuperar el medidor de F0 con `numpy` y validarlo contra las medidas del 12-05.
2. Grabar el neutro de Tin y de Tan con Kokoro y anotar sus siete medidas.
3. Generar con Kokoro cada ficha de 5.3 en dos o tres escrituras distintas, con y sin la marca de acento de misaki, y
   medir: ¿se mueve algo respecto al neutro? Esto dice si Kokoro puede con el banco.
4. Escucha del dueño, a ciegas y en el teléfono: neutro frente a cada variante. Lo que apruebe entra en la ficha.
5. Solo si Kokoro no se mueve: probar los ajustes de `seed_audio` o un motor con estilo (necesita su sí).

## 6. Límites

- **Una medida acústica no garantiza la emoción percibida.** Con actores profesionales y frases preparadas el acierto
  medio es 55–65 % (V1), y emociones de la misma activación se confunden entre sí (V2). Cumplir la ficha es condición
  para no sonar plano, no prueba de que se sienta lo buscado.
- **La última palabra es de un oyente humano.** Un agente no oye. El control informa y descarta lo plano; quien aprueba
  es el dueño, y conviene que oiga en el teléfono, donde vive el público.
- **Cultura e idioma.** La emoción en la voz se reconoce entre culturas por encima del azar, pero mejor dentro de la
  propia: el metaanálisis de 37 estudios encontró ventaja del grupo propio (V9), y en el estudio de nueve países el
  acierto bajó cuanto más distinto era el idioma del oyente del de los actores (V1). El público del canal es
  internacional y en buena parte no nativo de inglés: una picardía o una ironía sutil puede perderse. La marca de
  sarcasmo cambia de signo entre idiomas (el inglés baja el tono; en cantonés se informó que lo sube, 2M).
- **Casi toda la evidencia es de actores humanos.** No se leyó ningún estudio que compruebe que mover estas medidas en
  una voz sintética produce la misma emoción; el estudio del 12-05 solo recoge que entonación y emoción reducen el
  rechazo a la voz sintética.
- **Los números de 2.1 son de un estudio**, con sus actores y sus frases; las direcciones de la tabla 2 para alivio,
  diversión y calma descansan en uno o pocos estudios por medida (V7).
- **El emparejamiento entre las emociones del canal y las de la literatura es nuestro**, igual que todas las fichas
  de 5.3 y todas las reglas de 3.3.
- **Riesgo propio del canal:** si Tin sube de tono en entusiasmo invade el registro de Tan (medido el 12-05). El banco
  tiene que vigilar la medida 3 para los dos a la vez.

## 7. Sin comprobar (no se usó para fijar reglas)

1. **Juslin y Laukka 2003 (V4):** no se pudo leer; ni su tabla de pistas por emoción ni sus cifras de acierto. Todo lo
   que se le atribuye sobre el ataque de la voz y la irregularidad queda sin comprobar.
2. **Tablas de perfiles acústicos de Banse y Scherer 1996 (V2):** el PDF se leyó, pero las tablas numéricas no
   salieron legibles; solo se usan su reseña en texto y sus porcentajes de reconocimiento.
3. **Theune et al. 2006 (V11):** las reglas de suspenso (subir tono e intensidad y frenar) vienen de un resumen de
   buscador sobre su artículo previo; no se leyó ninguna cifra.
4. **Sorpresa:** que el rango de tono más amplio sea su marca más constante y que el tono medio varíe entre idiomas
   sale de resúmenes de buscador sobre preguntas de sorpresa en estonio, húngaro, mandarín y francés; ningún artículo
   se abrió.
5. **Asombro:** la revisión V7 lo incluye en su familia de emociones, pero en lo leído no hay perfil acústico; faltó el
   último tercio del texto.
6. **Goudbeek y Scherer 2010** (valencia y control más allá de la activación) y **Laukka et al. 2016** (cinco países,
   incluye alivio e interés): solo se confirmó la ficha bibliográfica.
7. **GeMAPS (V10):** la definición exacta de sus medidas espectrales (bandas del cociente alfa) se citó de memoria.
8. **librosa:** su documentación no cargó.
9. **Coeficientes de Rosenberg y Hirschberg (V5):** ilegibles en la extracción; solo direcciones.
10. **Kokoro:** efecto audible de la marca de acento de misaki, efecto de la puntuación y mezcla de voces: nada
    probado ni documentado.
11. **Higgsfield:** nombres, rangos y efecto de los ajustes de `seed_audio`; precio actual en créditos.
12. **Precios de hoy** de Gemini, ElevenLabs, Azure y Google Cloud: no se releyeron (ver estudio del 12-05).
13. **Licencia completa de openSMILE** y si el uso interno como control de calidad cuenta como «producto comercial».
14. **Voz sintética:** que mover estas medidas en una voz generada produzca en el público la emoción buscada.
