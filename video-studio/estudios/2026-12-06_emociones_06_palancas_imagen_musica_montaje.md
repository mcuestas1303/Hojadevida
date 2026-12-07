# Emociones · 06 — Las palancas: imagen, música y montaje, vistas desde la herramienta (2026-12-06)

> Parte 06 de la investigación de emociones pedida por el dueño (formato: `2026-12-06_emociones_00_formato_de_ficha.md`).
> Las partes 01 a 05 miran **desde la emoción** (qué la dispara, cómo se ve). Esta mira **desde la palanca**: para cada
> control de producción, qué emoción mueve, hacia dónde, con qué respaldo y **cómo se mide en el archivo**.
> No repite `manual/13_color_con_intencion.md` ni `manual/14_efectos_y_emocion.md`: remite a sus códigos R1–R52 y
> añade lo que allí quedó «sin confirmar» y hoy sí se pudo leer. Tampoco repite los estudios de oficio
> (`2026-12-06_oficio_de_la_emocion_animacion_y_accion.md`) ni de voz (`2026-12-06_voz_medidas_de_la_emocion.md`).

## 0. Cómo leer este estudio

**Sellos** (los del capítulo 14): **[investigación]** hallazgo con autores y dónde se leyó; **[oficio]** práctica
documentada de la profesión; **[hipótesis del equipo]** sin respaldo encontrado: se dice con qué se mediría.

**Confianza** junto a cada fuente (códigos F1–F35, sección 13): **alta** = se leyó el texto completo o la parte citada;
**media** = se leyó solo el resumen del artículo, o una fuente secundaria seria; **baja** = solo el resumen de un
buscador. Lo de confianza baja no fija ninguna regla.

**Cinco advertencias que valen para todo.**

1. **Casi nada de esto se midió en Shorts verticales, ni con muñecos de palitos, ni con niños de 1 a 3 años.** La
   investigación respalda el mecanismo; que el mecanismo mueva una métrica nuestra es siempre hipótesis hasta medirlo.
2. **Emoción percibida no es emoción sentida.** Muchos estudios piden «¿qué expresa esto?», no «¿qué sientes?». Una
   música que se percibe triste no pone triste de forma fiable (F4, media).
3. **Las palancas no suman una a una: se leen juntas y en contexto.** Lo dice la teoría del color en contexto
   (cap. 13) y lo repiten la música de cine (F5) y el efecto Kuleshov (F16).
4. **Una medida dice cuánto hay, no si funciona.** Las 14 medidas de la sección 11 describen el archivo. Los cortes
   («a partir de cuánto es demasiado») son hipótesis a calibrar con piezas de referencia y con la retención real.
5. **Infantil (1 a 3 años):** manda `infantil/guia_1_a_3.md` y decide la psicóloga. Aquí solo se anota, palanca por
   palanca, lo que queda fuera.

**Qué hay ya en `herramientas/` y se reutiliza** (revisado hoy, solo nombres y encabezados):

| Herramienta | Qué mide ya | Bibliotecas |
|---|---|---|
| `analizar_video.py` | cortes de escena (`select='gt(scene,U)'`), silencios (`silencedetect`), fotogramas | ffmpeg/ffprobe |
| `revisar_fotogramas.py` | imagen congelada, vacíos, destellos, cortes demasiado seguidos, tramos sin cambio | numpy, ffmpeg |
| `revisar_color.py` | dominantes, paleta, temperatura, **saturación y luminosidad medias**, saltos entre segundos | Pillow, numpy |
| `postpro.py info` | luminosidad media por cuadro (`signalstats`, YAVG), silencios, `loudnorm` | ffmpeg |
| `sonido_canal.py` | mezcla por código y `medidas_audio.json` (sonoridad con `ebur128`) | numpy, ffmpeg |
| `linea_de_tiempo.py` | dónde cae cada línea de voz y cada fotograma clave (`linea_de_tiempo.json`) | numpy, ffmpeg |
| `control_de_personajes.py`, `control_encuadre.py` | geometría por fotograma desde `pistas.json` y `eventos.json` | json |
| `control_de_forma.py` | cuentas pedidas contra cuentas medidas por el motor (`forma.json`) | Pillow, numpy |
| `control_de_textos.py` | cajas de tarjetas y subtítulos contra personajes | json |
| `control_de_destellos.py` | destellos antes de componer | Pillow |
| `control_de_voz.py`, `revisar_voz.py` | voz contra guion (Whisper local con sherpa-onnx) | numpy, sherpa_onnx |

**No hay en el repositorio** (no se encontró ningún `import`): OpenCV, librosa, scipy. Todo lo que se propone abajo se
calcula con **numpy, Pillow y ffmpeg**, o se lee de los JSON que ya escribe el motor. No hace falta instalar nada.

## 1. Música

### 1.1 Qué mueve y hacia dónde

| Control | Sube o baja | Emoción que mueve | Respaldo |
|---|---|---|---|
| **Modo** (mayor / menor) | mayor → alegre; menor → triste o, con registro grave y volumen alto, miedo | valencia | **[investigación]** F3 (alta), F4 (media) |
| **Tempo** | rápido → activación y, con modo mayor, alegría; lento → calma o tristeza | activación, algo de valencia | **[investigación]** F3, F4 |
| **Registro** (agudo / grave) | agudo → alegre o apacible; grave → miedo o tristeza | valencia y amenaza | **[investigación]** F3 |
| **Dinámica** (volumen) | fuerte → activación; con menor y grave, miedo; suave → tristeza o paz | activación | **[investigación]** F3, F4 |
| **Articulación** | picado («staccato») → alegre, enérgico, tenso; ligado → calma, tristeza | activación | **[investigación]** F3, F4 |
| **Timbre** | oscuro contribuye a tristeza; es la señal más débil de las seis | matiz | **[investigación]** F3 |
| **Armonía** | resolver → tensión y alivio; acorde inesperado → sorpresa | tensión, sorpresa | **[investigación]** F4 (media) |
| **Silencio** | cortar la música antes de un pico → expectación; después → peso | anticipación, gravedad | **[oficio]** cap. 14 (§2.8); sin estudio propio abierto |

Lo que añade la lectura de hoy:

- **El orden de importancia de las señales. [investigación] (F3, alta).** Eerola, Friberg y Bresin (2013) variaron
  seis señales a la vez sobre las mismas piezas (registro, modo, tempo, dinámica, articulación y timbre) y midieron
  cuánto pesa cada una en la emoción que los oyentes perciben. El artículo lo dice así: «The most important cue was
  mode». Detrás, en este orden: tempo, registro, dinámica, articulación y timbre, aunque el orden cambia según la
  emoción. Recetas que da: **alegre** = mayor, tempo rápido, registro agudo, picado; **triste** = casi lo contrario, con
  timbre más oscuro y menos volumen; **miedo** = registro grave, modo menor y volumen alto, y depende sobre todo de la
  estructura de la pieza; **apacible** = tempo y volumen bajos con registro agudo. Los propios autores avisan de que
  estudios anteriores ponían el tempo primero. Gabrielsson y Lindström (2010) se citan allí como la revisión de
  referencia de estas señales; **su texto no se abrió** (sección 14).
- **Por qué la música emociona: ocho mecanismos (BRECVEMA). [investigación] (F1 y F2, media: resúmenes).** Juslin y
  Västfjäll (2008) propusieron seis y Juslin (2013) los amplió a ocho: reflejo del tronco cerebral (sonido súbito,
  fuerte o disonante), acoplamiento rítmico, condicionamiento evaluativo (música ya asociada a algo), contagio
  emocional, imágenes visuales, memoria episódica, expectativa musical y juicio estético. **Para el estudio:** tres
  son controlables con música nueva y sin letra (reflejo, acoplamiento al pulso, expectativa); dos dependen de la
  historia del oyente y no se controlan (memoria episódica, condicionamiento), y son justo los que explotan las
  canciones conocidas, que no podemos licenciar.
- **Expectativa (Huron, «ITPRA»). [investigación] (confianza baja: resumen de buscador).** El libro *Sweet
  Anticipation* (2006) nombra cinco respuestas a un hecho esperado: imaginación, tensión, predicción, reacción y
  valoración; las dos primeras ocurren antes del hecho y las tres últimas después. No se abrió ninguna fuente que lo
  explique entera (sección 14). Lo que se usa es solo lo que ya dice F4 con otro respaldo: **retrasar, confirmar o
  romper lo esperado genera emoción**, y por eso un pulso estable que se interrumpe pesa más que un cambio constante.
- **La música cambia lo que se ve. [investigación] (F5, alta).** Ansani y otros (2020) mostraron la misma escena con
  tres bandas sonoras (118 personas en línea y 92 en laboratorio con seguimiento ocular). Con música melancólica
  subió la empatía hacia el personaje, se le vio más amable y la gente esperó que estuviera «recordando»; con música
  ansiosa se le vio más meticuloso y se esperó que estuviera «tomando una decisión». La música ansiosa cambió incluso
  adónde miraban. Límite: una sola escena, adultos, y el estado afectivo atribuido al personaje casi no cambió.
- **Modelo de congruencia y asociación (Cohen). [investigación] (F6, media: resumen de una revisión).** La música ya
  significa algo por sí sola y dentro de la película **transfiere** ese significado a la imagen cuando coincide con
  ella en estructura; el trabajo de origen es Marshall y Cohen (1988), con figuras geométricas animadas, que no se
  abrió. Para un estudio de muñecos de palitos es el antecedente más cercano que existe: música + formas simples.
- **Gorbman, *Unheard Melodies* (1987). [oficio] (F32, media; sus principios, baja).** Lo abierto solo confirma que el
  libro fijó los términos «diegética / no diegética» para la música de cine. Sus principios del acompañamiento
  clásico (música que no debe notarse, al servicio del relato) solo se vieron en resumen de buscador: sin comprobar.
- **Tema recurrente. [oficio] (F31, media).** Un motivo que vuelve identifica personajes, hechos u objetos
  («leitmotiv»). Enlaza con R26 (mera exposición): la firma sonora del canal es el uso mínimo de esta palanca.
- **Música y recuerdo de anuncios. (confianza baja: resúmenes de buscador).** Los estudios encontrados **se
  contradicen**: unos hallan que la música congruente con el mensaje ayuda al recuerdo, otro que la incongruente
  sube atención y recuerdo, otro que la misma música sube el recuerdo y baja la intención de compra. No se abrió
  ningún metaanálisis. **No se usa como dato**; para anuncios la única regla firme es la de 8.2 (la música compite
  con la voz por el mismo canal).

### 1.2 En animación 2D simple

- La música del canal ya es **solo percusión a 120 pulsos por minuto** (`sonido_canal.py`). Con percusión sola no hay
  modo ni armonía: quedan **tempo, dinámica, registro (grave/agudo del parche), densidad de golpes y silencio**. Es
  decir: hoy controlamos activación, casi no controlamos valencia. Si una pieza necesita ternura o tristeza, la
  percusión sola no la da: hace falta una nota tenida o una melodía corta **[hipótesis del equipo]**.
- **Una sola instrucción de música por tramo de la partitura**, escrita con estas seis palabras: modo, tempo,
  registro, volumen, articulación, densidad. «Música alegre» no es una instrucción; «mayor, rápido, agudo, picado» sí.

### 1.3 Cómo se mide · 1.4 Límites

Medidas M9 a M12 de la sección 11. **Modo y armonía no se miden: se declaran** en la partitura (estimar el modo desde
el audio pide bibliotecas que no tenemos y falla con percusión).

- **Cultura:** las señales parecidas a la voz (lento y grave = triste; rápido y agudo = alegre) se reconocen entre
  culturas; la asociación mayor/menor y consonancia/disonancia es **probablemente aprendida** (F4, media).
- **Licencias (límite práctico).** Según la ayuda de YouTube, la música y los efectos de su Biblioteca de audio son
  seguros en derechos; las pistas llevan licencia Creative Commons (exige atribución en la descripción) o la licencia
  estándar de la biblioteca (no la exige); los canales del Programa de socios pueden monetizar con ellas; y YouTube
  **no responde** por música «libre de regalías» de otros sitios (F30, alta). La música hecha por código en
  `sonido_canal.py` es nuestra: no depende de nadie. **Una canción conocida no es una opción**, por mucho que el
  mecanismo de memoria episódica la haga la palanca más fuerte.
- **Infantil:** sin subidas bruscas, sin sustos, volumen parejo (guía §7). Las recetas de «miedo» quedan fuera.

## 2. Diseño de sonido

### 2.1 Qué mueve y evidencia

- **Síncresis (Chion). [oficio] (F8, alta para la definición).** Sonido e imagen que ocurren a la vez se funden en la
  cabeza en un solo hecho, aunque el sonido no sea «el verdadero». Por eso a un golpe se le puede poner casi cualquier
  sonido y gana fuerza en vez de parecer un error. **Para muñecos de palitos es la palanca de más rendimiento:** el
  dibujo no tiene masa; el sonido se la da.
- **«Valor añadido» (Chion). [oficio] (confianza baja: definición vista solo en resumen de buscador).** El sonido
  aporta información y expresión que el espectador cree estar viendo en la imagen. No se abrió el texto.
- **Cuántas capas se oyen (Murch). [oficio] (F7, alta).** En su conferencia «Dense Clarity – Clear Density», Murch
  ordena los sonidos de «codificado» (el habla: significa por reglas) a «encarnado» (la música: significa por cómo
  suena), con los efectos en medio. Su «ley de dos y medio»: de un mismo tipo de sonido se siguen unas dos capas; a
  la tercera se funden en masa. Repartiendo capas por todo el espectro, propone **unas cinco** como máximo para que
  cada una se siga oyendo, y lo presenta como guía de oficio, no como constante medida.
- **Graves. [oficio] (F10, media).** Murch fue el primer «diseñador de sonido» acreditado y consideró que los
  subgraves de *Apocalypse Now* eran más significativos para la emoción que los canales envolventes. **Límite
  duro:** el altavoz de un teléfono no reproduce subgraves; el «peso» en un Short hay que construirlo con el ataque
  (el chasquido inicial) y con los medios-graves, no con lo que el teléfono no emite **[hipótesis del equipo]**.
- **Cuánto desfase se nota. [investigación] (F9, media: normas citadas por Wikipedia).** El umbral de detección de la
  norma ITU-R BT.1359 es de 45 ms de adelanto del sonido a 125 ms de retraso; la recomendación EBU R37 pide quedar
  entre +40 ms (sonido antes) y −60 ms (sonido después). La asimetría importa: **el sonido adelantado se nota antes
  que el atrasado**. A 30 fotogramas por segundo un fotograma dura ≈ 33 ms: el golpe suena en el fotograma del
  contacto o como mucho uno después; nunca dos antes.
- **Anticipación sonora y silencio antes del golpe. [oficio].** Ya están en el cap. 14 (§2.8, R5, R10, R39) y en las
  reglas del canal (`sonido_canal.py`: nada de efectos de K−6 a K−1; silencio total antes del remate). No se encontró
  hoy ningún estudio que mida la duración óptima de ese silencio: los 0,3–0,5 s siguen siendo hipótesis del equipo.
- **El sonido no «anima» por sí solo. (confianza baja: resumen de buscador).** Una réplica de 2025 de la película de
  Heider y Simmel con 250 personas no habría hallado que añadir efectos de sonido aumente la impresión de vida de
  las figuras. Sin abrir; si se confirma, el sonido refuerza lo que el movimiento ya dice, no lo sustituye.

### 2.2 Cómo se usa · 2.3 Cómo se mide · 2.4 Límites

- **Tres capas a la vez como norma, cinco como tope:** voz (codificada), percusión (encarnada), efecto del golpe
  (intermedio). Si entran ambiente y un segundo efecto, la música baja o sale. Es la regla de Murch aplicada a un
  altavoz de teléfono, que perdona menos que una sala **[hipótesis del equipo]**.
- **Cada golpe visible lleva su sonido en el mismo fotograma; cada sonido de golpe tiene su golpe visible.** Un
  efecto sin imagen se lee como error.
- **Medidas:** M10 (silencio antes del golpe), M12 (grave/agudo), M13 (sincronía), M9 (sonoridad).
- **Límites:** nadie en el equipo oye las mezclas salvo una persona (`sonido_canal.py` lo dice: las valida un oído
  humano). Las medidas detectan desfases y huecos; no dicen si el golpe «suena bien». Infantil: sin golpes ni sustos.

## 3. Montaje y ritmo

### 3.1 Lo que añade la lectura de hoy

- **La regla de seis de Murch, con su orden y pesos. [oficio] (F11, media: fuente secundaria; el libro no se abrió).**
  El capítulo 14 (R16) dejó sin confirmar el orden. Una fuente secundaria que cita el libro lo da así: emoción 51 %,
  historia 23 %, ritmo 10 %, trayectoria del ojo 7 %, plano bidimensional de la pantalla 5 %, espacio tridimensional
  de la acción 4 %. Los porcentajes son una manera de hablar de Murch, no una medición. La misma fuente defiende que
  en video rápido y pantalla pequeña **la trayectoria del ojo pesa más** que ese 7 %: es opinión de oficio, y coincide
  con lo que sí está medido (ver «atención» abajo).
- **Duración de plano y actividad visual (Cutting). [investigación] (F12, alta).** En 160 películas en inglés de 1935 a
  2010, la duración media del plano bajó de ≈ 10 s (años 30 y 40) a menos de 4 s después de 2000, y el movimiento
  subió. Midieron un **índice de actividad visual** = 1 − la correlación mediana entre fotogramas próximos, sin contar
  los pares que cruzan un corte. En las películas recientes, **los planos más cortos traen más movimiento** (r = −0,46;
  acción −0,54), pero **en animación esa relación no aparece** (r = −0,03). Y dejaron la animación fuera de la
  tendencia de movimiento porque el dibujo animado «en doses» infla el índice. Dos consecuencias para nosotros: el
  índice sirve, pero hay que calcularlo respetando nuestra cadencia de dibujo; y **cortar más no equivale a mover
  más**: en animación son dos palancas separadas.
- **El ritmo sigue al relato (Cutting 2016). [investigación] (F13, alta).** En 210 películas (1915–2015), repartidas en
  100 tramos iguales: en el planteamiento los planos se acortan y el movimiento baja; el nudo es irregular; **en el
  clímax los planos se acortan y el movimiento sube, y al final se alargan y el movimiento cae**; la imagen se
  oscurece hasta cerca de los tres cuartos y se aclara hacia el final. Medias por época: 10,5 s en el primer sonoro,
  4,3 s en el cine actual. El autor avisa de que **no recogió datos de espectadores**: el vínculo con la emoción es su
  interpretación. Es el respaldo más directo de la forma «ráfaga → respiro» de la partitura.
- **Atención y continuidad (Smith). [investigación] (F14 y F15, alta).** (a) Cuando un corte va precedido de un
  arranque de movimiento, el espectador se orienta antes al plano nuevo y nota menos el corte («ceguera al corte»).
  (b) En una prueba de detección, **un tercio de los cortes en movimiento pasó sin ser visto**; son el tipo de corte
  más difícil de detectar. (c) Las miradas de distintos espectadores se sincronizan sobre personas y movimiento, y
  eso permite al montador predecir dónde mira el público. (d) Tras un corte la mirada tiende a volver al centro de
  la pantalla. Refuerza R13 y R14, que el cap. 14 solo tenía en resumen, y da base a la regla del estudio de oficio
  (§6.2): el punto de interés del plano que entra aparece donde estaba el del que sale.
- **Kuleshov: qué quedó en pie. [investigación] (F16, alta).** El cap. 14 (R15) anotó fuentes que se contradicen. Lo
  leído hoy lo ordena: Prince y Hensley (1992) no hallaron el efecto (un solo ensayo por condición; la mayoría eligió
  «ninguna emoción»); Mobbs y otros (2006) sí, con un diseño distinto del original; Barratt y otros (2016, 36
  personas) sí, en la dirección esperada; Calbi y otros (2017, 28 personas) hallaron que **solo el contexto de miedo**
  cambió la valencia y la activación atribuidas a una cara neutra, aunque al elegir categoría la gente sí siguió el
  contexto (alegría tras escenas alegres). **Lo que se sostiene:** el plano vecino tiñe la lectura de una cara
  neutra, con más fuerza para lo negativo; es un efecto modesto, no la «creación de sentido» total que contaba la
  leyenda. **Para palitos sin cara** esto juega a favor: la emoción del muñeco la pone en buena parte el plano de al
  lado (lo que mira, lo que acaba de pasar) **[hipótesis del equipo]**.
- **Eisenstein.** Nada nuevo abierto: sigue como oficio (R17). No se encontró réplica experimental del «montaje como
  choque»; sin comprobar.

### 3.2 En animación 2D simple

- En el dibujo por código un «plano» no es siempre un corte: la cámara virtual reencuadra sin cortar. Para medir el
  ritmo hacen falta **dos cuentas distintas**: cortes de verdad y **cambios de encuadre** (salto de escala o de
  posición de cámara). Las dos deben salir de lo que el motor escribe (`eventos.json`), no de adivinar en la imagen.
- **Pausa antes y aire después de cada pico** (partitura, estudio de oficio §10): Cutting 2016 lo describe en el
  clímax del cine; aquí sigue siendo hipótesis hasta verlo en la retención.

### 3.3 Cómo se mide · 3.4 Límites

Medidas M1 (cortes y duración de plano), M2 (actividad visual), M3 (cuadro en movimiento), M4 (golpes por 10 s).

- Todo el corpus de Cutting es cine largo en horizontal. **Ninguna de sus cifras es un objetivo para un Short.**
- El detector de escena de ffmpeg confunde destellos y cuadros de impacto con cortes: en nuestras piezas no es fiable
  solo; se cruza con los eventos del motor.
- Infantil: rige el límite de ritmo de la guía (R46); las ráfagas quedan fuera.

## 4. Movimiento y animación

### 4.1 Lo que añade la lectura de hoy

- **Con formas simples basta (Heider y Simmel, 1944). [investigación] (F18, alta: se leyó el artículo).** Una película
  de ≈ 2,5 minutos con un triángulo grande, uno pequeño y un círculo alrededor de un rectángulo. En el primer
  experimento (34 personas) **todas menos una** describieron las figuras como seres animados, casi siempre personas
  (dos, como pájaros), y 19 contaron una historia hilada. Scholl y Tremoulet (F17, alta) resumen que los
  observadores atribuyeron rasgos (timidez, matonismo) y emociones (frustración, ira) con mucha coincidencia. Una
  réplica de 2020 con 32 videos nuevos y 66 personas volvió a encontrar atribución social espontánea (F19, media).
  **Es el fundamento del formato de palitos: no hace falta cara para que haya personaje.**
- **Qué hace que algo parezca vivo. [investigación] (F17, alta).** En el trabajo de Tremoulet y Feldman que la
  revisión describe, un solo punto parece más vivo cuanto **mayor es su cambio de dirección y mayor su velocidad
  final**, y más aún si la figura se orienta hacia donde va; si se mueve desalineada con su trayectoria, deja de
  parecerlo. Completa R23, que el cap. 14 tenía en resumen. Uso directo: el muñeco **gira el cuerpo antes de cambiar
  de rumbo**; un objeto que debe verse inerte no cambia solo de velocidad ni de dirección.
- **Causalidad (Michotte). [investigación] (F17 y F34, alta para lo cualitativo).** Si un objeto llega a otro y el
  segundo arranca en el acto, se **ve** que lo empujó; un hueco en el espacio o un retraso en el tiempo deshace la
  impresión. Los umbrales en milisegundos no se leyeron (sin comprobar). Para el golpe: la reacción del golpeado
  empieza **en el fotograma del contacto**; si se quiere detener el tiempo (pausa de impacto), se congelan los dos
  a la vez, no uno sí y otro no.
- **La velocidad lleva la activación; el «cómo» lleva la valencia. [investigación] (F19, media: resumen).** Pollick y
  otros (2001), con movimientos de brazo en puntos de luz y diez afectos: los juicios se ordenaron en dos ejes; el
  de **activación** se explicó por la cinemática (rapidez del movimiento) incluso con los puntos desordenados; el de
  **agrado** dependió de la relación temporal entre los segmentos del brazo y se perdió al desordenarlos. Traducido:
  subir la velocidad sube la intensidad de **cualquier** emoción; para que se lea *cuál* es, hace falta la
  coordinación de las partes (qué articula primero, qué arrastra): eso es anticipación, solapamiento y acción
  secundaria.
- **Figuras de palitos, específicamente. [investigación] (F20, alta).** Volkova y otros (2014) mostraron movimiento del
  tronco y los brazos como **figuras de palitos animadas**; los observadores clasificaron once emociones con acierto
  por encima del azar (35,2 % con azar de 10 % en el primer experimento; 18 % en el segundo, más difícil, donde asco,
  alivio y sorpresa **no** superaron el azar). Tres rasgos simples (velocidad media, número de picos de la trayectoria
  y separación entre muñecas) explicaron entre el 34,9 % y el 48,3 % de la varianza de las respuestas. La alegría
  extrema y la ira caliente son rápidas y amplias; la tristeza, lenta. Hubo sesgo a responder «ira». **Aviso
  directo:** con cuerpo solo, alegría e ira se confunden (las dos son rápidas y amplias) y sorpresa, asco y alivio
  casi no se leen: necesitan contexto, sonido o un objeto.
- **La marcha. [investigación] (F19, media: resumen).** Roether y otros (2009): en la forma de andar, cada emoción
  (ira, alegría, tristeza, miedo) se distingue por rasgos de postura y movimiento de **unas pocas articulaciones**, y
  son esas las que usan los observadores. El resumen no dice cuáles; sin comprobar.
- **Principios de animación. [oficio] (F33, media).** Lasseter (1987) define «timing» como espaciar las acciones para
  definir el peso y tamaño de los objetos y **la personalidad de los personajes**. El resto está en R22 y en el
  estudio de oficio (§3): no se repite. El término **«moving hold»** (pose mantenida que no se queda del todo
  quieta) no apareció en ninguna fuente abierta hoy: se usa como término de oficio, sin cita (sección 14).

### 4.2 Qué mueve y hacia dónde (para la partitura)

| Control | Sube → | Baja → | Sello |
|---|---|---|---|
| Velocidad máxima | activación (alegría, ira, miedo, euforia) | calma, tristeza, ternura | **[investigación]** F19, F20 |
| Amplitud (apertura de brazos, zancada) | alegría, ira, triunfo | tristeza, miedo, vergüenza | **[investigación]** F20 |
| Cambios bruscos de dirección | vida, intención, alerta | objeto inerte, calma | **[investigación]** F17 |
| Curvas de entrada y salida | naturalidad, peso | (lineal) máquina, frialdad | **[oficio]** R22, R25 |
| Anticipación | expectativa; da tiempo a leer | sorpresa total | **[oficio]** R22 |
| Pose mantenida con vida | atención al gesto, ternura, tensión | (congelado total) foto, remate, muerte | **[oficio]**, sin cita abierta |
| Acción secundaria | calidez, «está vivo» | austeridad, frialdad | **[oficio]** R22, R24 |

### 4.3 Cómo se mide · 4.4 Límites

Medidas M5 (velocidad, aceleración y pausas del personaje desde `pistas.json`), M2 y M3.

- Los estudios de puntos de luz usan actores humanos grabados; un muñeco animado por código no hereda esa cinemática
  salvo que se la demos. Lo que se transfiere es la dirección del efecto, no los números.
- Reconocer una emoción en un clip aislado no es sentirla viendo una historia.
- Infantil: movimientos lentos y completos; nada de cambios bruscos (guía §7).

## 5. Cámara y encuadre

### 5.1 Qué mueve y evidencia

- **Tamaño del sujeto (escala de plano). [investigación] (F21, alta).** Rooney y Bálint (2018), con 136 personas y un
  corto **animado** (*Father and Daughter*) reencuadrado en tres versiones: el **primer plano triste** hizo que los
  espectadores hablaran más de los estados mentales del personaje que el plano general; el **primer plano neutro
  no**. La capacidad de entenderlo cuando se preguntaba no cambió. El artículo cita además que la escala de plano
  afecta a la activación declarada (Canini y otros, 2011; no abierto) y que los cineastas sostienen más tiempo los
  planos con caras lejanas y entre mucho desorden (Cutting y Armstrong, 2016; no abierto). **Lectura:** acercarse
  amplifica una emoción que el personaje ya muestra; no la crea. Con palitos sin cara, lo que se acerca es la
  **pose**, y tiene que estar ya cargada **[hipótesis del equipo]**.
- **Ángulo vertical y poder. [investigación] (F22, media: se leyó el resumen).** Giessner y otros (2011): cuatro
  estudios de archivo y dos experimentos apoyan que los medios retratan desde abajo a quien tiene poder, y que quien
  produce imágenes aplica esa asociación. Es evidencia de que la convención existe y se usa.
- **Ángulo vertical y confianza. [investigación] (F23, media: resumen).** Baranowski y Hecht (2018), con 12 actores en
  un dilema de confianza: se confió más en quien se filmó **a la altura de los ojos**, y menos tanto en picado como en
  contrapicado; el ángulo no cambió el atractivo ni la personalidad percibida. Los autores concluyen que el contexto
  manda. **Regla útil para anuncios e infantil:** si lo que se busca es confianza o ternura, cámara a los ojos; el
  contrapicado se reserva para el momento de triunfo o de amenaza.
- **Movimiento de cámara, estabilidad, profundidad.** Lo que hay está en el cap. 14 (R1–R9, R44, §2.2 y §2.3). No se
  abrió hoy ningún estudio que mida «cámara inestable → tensión» ni «empuje lento → intimidad»: siguen como oficio.
- **Trayectoria del ojo y centro del cuadro. [investigación] (F15, alta) y [oficio] (F11).** Tras un corte la mirada
  vuelve al centro; si el sujeto del plano nuevo no está donde se miraba, se pierde tiempo de lectura. En un plano
  de menos de un segundo, ese tiempo es buena parte del plano.

### 5.2 En 2D simple · 5.3 Cómo se mide · 5.4 Límites

- La «cámara» es una transformación del lienzo (`efectos.py`: `Camara`). Tres números la describen por fotograma:
  escala, posición y cuánto tiembla. La «distancia» real es **la altura del personaje dividida por la del cuadro**.
- En vertical 9:16 el plano general de dos personajes deja a cada uno muy pequeño: la escala de plano se decide por
  **altura del sujeto en pantalla**, no por el nombre del plano.
- **Medidas:** M6 (tamaño del sujeto), M7 (estabilidad de cámara), y el control de continuidad de la mirada (dentro
  de M1: distancia entre el punto de interés antes y después de cada corte).
- **Límites:** los estudios de ángulo usan personas reales; el contrapicado sobre un muñeco plano sin perspectiva
  apenas se distingue (el motor tendría que deformarlo). Mareo: límites del cap. 14, §6.

## 6. Color y luz: solo lo que añade al capítulo 13

- **Brillo y saturación pesan más que el tono. [investigación] (F24, media: resumen).** Valdez y Mehrabian (1994), con
  muestras Munsell y el modelo de placer, activación y dominancia: el **agrado** sube sobre todo con el brillo (peso
  0,69) y algo con la saturación (0,22); la **activación** sube con la saturación (0,60) y baja con el brillo (−0,31);
  la **dominancia** baja con el brillo (−0,76) y sube con la saturación (0,32). Los efectos del tono fueron menores y
  menos regulares. Son muestras de color aisladas, vistas por adultos en laboratorio. Da número a lo que el cap. 13
  (§4) dice en palabras, y sugiere el orden de trabajo: **primero se decide claro u oscuro y cuánta saturación; el
  tono va después.**
- **Qué es común entre culturas y qué no. [investigación] (F24, media: resumen).** Jonauskaite y otros (2020): 4.598
  personas de 30 países y 22 lenguas asociaron 20 conceptos de emoción a 12 nombres de color; los patrones se
  parecen mucho entre países (r medio = 0,88), y aun así el país predice diferencias, mayores cuanto más lejos en
  lengua y geografía. Son **asociaciones con palabras de color**, no emociones sentidas ante una imagen. El estudio
  de color del 11-26 lo tenía en resumen de buscador; hoy se leyó el resumen del artículo.
- **La luz sigue al relato. [investigación] (F13, alta).** En el cine popular la imagen se oscurece a lo largo del nudo
  y se aclara en el desenlace; **la animación es la excepción**: se mantuvo más clara y constante que los demás
  géneros (F12). Para nosotros: oscurecer es una palabra que el público de animación oye menos; usada una vez,
  destaca (R33).
- **Guion de color por tramo. [oficio]** (ya nombrado en el estudio de oficio, §2.8). Lo que se añade aquí es la
  forma de escribirlo para que sea medible: **tres números por tramo de la partitura** (luminosidad media,
  saturación media, proporción de acento), más la regla del cap. 13 de no saltar más de ≈ 15 % de luminosidad entre
  segundos salvo en el giro. **Contraste y saturación son el control de intensidad; el tono es identidad** y no se
  toca por tramo (paleta del canal) **[hipótesis del equipo]**.
- **Límites:** todo lo del cap. 13 §1 (contexto, edad, daltonismo). La pantalla del teléfono, su brillo y el modo
  nocturno cambian lo que llega; ninguna medida nuestra lo ve.
- **Medidas:** M7 y M8 (ya las da `revisar_color.py --por-segundo`).

## 7. Texto en pantalla y tipografía en movimiento

- **Qué es. [oficio] (F26, media).** Texto que se mueve o cambia para expresar una idea o una emoción. Dos familias:
  el texto que **se desplaza** (rodillo, composición dinámica) y el que **cambia de forma** sin cambiar de sitio.
- **El tipo de movimiento importa más que su velocidad. [investigación] (F25, alta para lo leído).** Kim, Choi y Suk
  (2016) evaluaron textos animados variando tipo de animación, velocidad y dinámica: el **tipo de animación** fue lo
  que más pesó para transmitir cada emoción; velocidad y dinámica actuaron como **amplificador**. Los tipos
  «vertical» y «salto» cayeron en el cuadrante de excitación (propuestos para alegría o sorpresa); «horizontal» y
  «expansión» en el de tensión (ira, miedo, sorpresa); «vibración» y caída en el de abatimiento (tristeza, decepción).
  Es un estudio pequeño, de mensajería móvil coreana, con una sola palabra en pantalla.
- **Un estudio japonés (Minakuchi y Ueda, 2012)** sobre patrones de movimiento del texto y emoción expresada existe y
  es de acceso libre, pero la página no abrió hoy: sin comprobar.
- **Tiempos de lectura. [oficio] (F27, alta para lo citado).** La guía de subtítulos de Netflix fija un mínimo de 5/6
  de segundo por subtítulo, un máximo de 7 segundos y dos líneas como tope. Los caracteres por segundo y por línea
  están en documentos por idioma que no se abrieron; la guía de la BBC tampoco abrió (sin comprobar). Las cifras del
  cap. 14 (§5.2) para público mayor siguen siendo del equipo.
- **Cómo se usa en 2D simple.** Ya está en el cap. 14 (§2.7): una palabra clave por frase, entra con golpe y se queda
  quieta. Lo que se añade: (1) el **tipo de movimiento del texto se elige por la emoción del tramo**, igual que la
  música (salta hacia arriba = alegría; tiembla = miedo o frío; cae = decepción) **[hipótesis del equipo, con base
  en F25]**; (2) **el texto se mueve al entrar y al salir, nunca mientras se lee** (R27, R45).
- **Cómo se mide:** M14 (caracteres por segundo, tiempo en pantalla por palabra, texto distinto de la voz).
  `control_de_textos.py` ya sabe dónde está cada caja; `revisar_color.py --contraste` da la legibilidad.
- **Límites:** infantil de 1 a 3 años no lee: sin texto. El texto compite con el personaje por la mirada (R33):
  cuando la emoción la lleva el cuerpo, el texto sobra.

## 8. Densidad de información y carga cognitiva

### 8.1 Evidencia

- **Teoría de la carga cognitiva (Sweller). [investigación] (F29, media).** La memoria de trabajo es muy limitada. La
  carga es de tres tipos: **intrínseca** (lo difícil del tema), **extrínseca** (la que añade la forma de presentarlo;
  es la que controla quien diseña) y **relevante** (el esfuerzo de entender; hoy discutida como tipo aparte). La
  página cita el «siete más o menos dos» de Miller (1956) como límite clásico.
- **Nueve maneras de bajar la carga (Mayer y Moreno, 2003). [investigación] (F28, alta: se leyó la tabla).** Cada una
  con el tamaño de efecto mediano que da el artículo sobre pruebas de transferencia, y entre paréntesis el número de
  experimentos:

| Manera | Qué hace | Efecto (experimentos) |
|---|---|---|
| Descargar al oído | las palabras van narradas, no escritas sobre la animación | 1,17 (6) |
| Segmentar | dar tiempo entre trozos | 1,36 (1) |
| Preparar antes | nombrar las piezas antes de explicar | 1,00 (3) |
| **Desbrozar** | quitar lo interesante que sobra; el ejemplo del artículo incluye la **música de fondo** | 0,90 (5) |
| Señalar | dar pistas de cómo se organiza | 0,74 (1) |
| Alinear | la palabra escrita, junto a lo que nombra | 0,48 (1) |
| Quitar redundancia | no repetir en pantalla, palabra por palabra, lo que ya se narra | 0,69 (3) |
| Sincronizar | narración e imagen a la vez, no una tras otra | 1,30 (8) |
| Individualizar | funciona mejor en quien tiene buena capacidad espacial | 1,13 (2) |

- **Límite que hay que decir en voz alta:** todo eso mide **aprendizaje** de estudiantes en laboratorio con lecciones
  cortas, no emoción ni retención de un Short. Varias filas se apoyan en un solo experimento. Y hay una tensión real
  con este estudio: para Mayer la música de fondo es carga que sobra; para la sección 1 es la palanca emocional más
  barata. **No se contradicen si se separan en el tiempo.**

### 8.2 La regla que sale: emoción y dato no caben en el mismo tramo [hipótesis del equipo]

1. **Un tramo lleva un pico de emoción o un dato nuevo, no los dos.** En el tramo del dato: música abajo o fuera, sin
   golpes, cámara quieta, una sola cosa moviéndose. En el tramo del pico: sin dato nuevo ni texto nuevo. La partitura
   del estudio de oficio ya lo hace en su ejemplo (el tramo «respiro y dato» va con 0 golpes y voz sola).
2. **Dos canales, uno por cosa:** el oído lleva la palabra (voz) **o** la emoción (música fuerte); el ojo lleva la
   acción **o** el texto. Cuatro cosas a la vez (voz + música fuerte + golpe + texto nuevo) es el caso a evitar.
3. **Texto igual que la voz, palabra por palabra, es redundancia** según Mayer. Los subtítulos son una excepción
   práctica (mucha gente ve sin sonido): por eso van **cortos y sincronizados**, y la palabra clave en pantalla es
   **una**, no la frase.
4. **Cuánto cabe:** no se encontró ninguna cifra abierta de «elementos por segundo» para video corto. Se propone
   contar por tramo los **elementos nuevos** (un dato, una palabra en pantalla, un personaje que entra, un cambio de
   lugar) y empezar con **uno por tramo de pico y dos por tramo de calma**, a corregir con la retención.

### 8.3 Cómo se mide · 8.4 Límites

M14 (carga de texto y simultaneidad) y M10 (proporción de voz). Infantil: la guía ya impone una idea por video y
repetición; aquí no se añade nada.

## 9. Lo que cada palanca puede y no puede hacer sola

| Palanca | Su fuerte | No hace sola | Costo para nosotros |
|---|---|---|---|
| Música | activación; valencia si hay modo y melodía | decir *quién* siente ni *por qué* | bajo (código), salvo melodía |
| Diseño de sonido | peso, impacto, realidad del golpe | dar vida a lo que no se mueve | bajo |
| Montaje y ritmo | activación, urgencia, alivio por contraste | valencia (rápido puede ser alegre o angustioso) | bajo |
| Movimiento | activación (velocidad) y *cuál* emoción (coordinación) | sorpresa, asco, alivio sin contexto | **alto**: es donde va el trabajo |
| Cámara y encuadre | amplificar lo que la pose ya dice; poder; confianza | crear emoción donde la pose es neutra | medio |
| Color y luz | tono general (claro/oscuro), intensidad (saturación) | emoción puntual de un segundo | bajo |
| Texto | precisión, énfasis, humor verbal | calidez (compite con el personaje) | bajo |
| Densidad | deja sitio para que lo demás llegue | nada por sí misma: es un permiso | cero (es quitar) |

## 10. (a) Matriz palanca × emoción

Las ≈ 36 emociones del catálogo se agrupan aquí en **diez racimos provisionales**; la lista definitiva y los nombres los
fijan las partes 01 a 04, y esta tabla se reordena con ellos. Cada celda dice la **dirección**. Marcas: sin marca =
**[investigación]** leída (secciones 1 a 8); **(o)** = oficio; **(h)** = hipótesis del equipo. ↑ sube, ↓ baja, ↔ parejo.

**Racimos:** **A** alegría, diversión, humor, euforia · **B** triunfo, orgullo, admiración, determinación · **C**
curiosidad, interés, intriga, anticipación · **D** sorpresa, asombro, maravilla · **E** suspenso, miedo, ansiedad,
alarma · **F** ira, indignación, frustración · **G** asco, desprecio, vergüenza, culpa · **H** tristeza, melancolía,
nostalgia, soledad · **I** ternura, amor, empatía, ser conmovido, gratitud, pertenencia · **J** calma, alivio,
confianza, esperanza, inspiración.

| Racimo | Música | Sonido | Montaje y ritmo | Movimiento | Cámara | Color y luz | Texto | Densidad |
|---|---|---|---|---|---|---|---|---|
| **A** alegría | mayor, tempo ↑, agudo, picado | golpes ligeros al pulso (o) | medio a rápido; cortes en el pico (o) | velocidad ↑, amplitud ↑, rebote | a los ojos; sujeto medio (o) | brillo ↑, saturación ↑ | salta hacia arriba | media: una idea, mucho movimiento (h) |
| **B** triunfo | mayor, volumen ↑, tempo medio (h) | impacto con cola larga (o) | pausa antes; plano sostenido después (o) | amplitud ↑, pose abierta mantenida | contrapicado; sujeto grande | saturación ↑, contraste ↑ (h) | una palabra, quieta (o) | ↓: nada más en pantalla (h) |
| **C** curiosidad | pulso estable, volumen ↓, sin resolver (h) | detalle sonoro aislado (o) | sostiene; un corte que oculta (o) | lento, con cambio de dirección que se nota | empuje lento; cambio de foco (o) | un acento sobre neutros (R33) | pregunta corta (o) | ↓: una sola incógnita (R28) |
| **D** sorpresa, asombro | corte de la música o acorde inesperado | silencio y luego golpe único (o) | corte seco tras tramo quieto (R35) | arranque sin anticipación; luego quietud (o) | escala ↑ de golpe (sorpresa); plano general (asombro) (o) | salto de luz **dentro de norma** (R42) | ninguno en el golpe (h) | ↓↓ justo antes y después |
| **E** miedo, suspenso | menor, grave, volumen ↑; o casi silencio (o) | graves, sonido antes de ver la causa (o) | planos que se acortan hacia el pico | lento y contenido, luego brusco; amplitud ↓ | sujeto pequeño o demasiado cerca; inestable (o) | brillo ↓, saturación ↓ (h) | tiembla; poco | ↓: se esconde información (h) |
| **F** ira | menor, volumen ↑, tempo ↑ (h) | ataques secos, sin cola (o) | rápido, cortes duros (o) | velocidad ↑, amplitud ↑, directo (**se confunde con A**) | cerca; contrapicado (o) | saturación ↑, brillo ↓ (activación y dominancia) | expansión, horizontal | media |
| **G** asco, vergüenza | sin receta leída (h) | sonido húmedo o agudo breve (o) | sostiene el plano incómodo (o) | retirada, amplitud ↓ (**casi no se lee solo con cuerpo**) | picado sobre el avergonzado (h) | sin receta leída; evitar tabla de tonos | etiqueta que lo nombra (h) | ↓ |
| **H** tristeza | menor, tempo ↓, grave, ligado, volumen ↓, timbre oscuro | casi nada; ambiente (o) | planos largos; pocos cortes (o) | velocidad ↓, amplitud ↓, cabeza baja (o) | sujeto pequeño en cuadro grande; o primer plano de la pose triste | brillo ↓, saturación ↓ | cae, vibra | ↓↓ |
| **I** ternura, vínculo | tempo ↓, volumen ↓, agudo, ligado; melodía (h) | respiración, roce, silencio (o) | lento; no cortar el gesto (o) | lento y completo; acción secundaria (o) | a los ojos; primer plano de la pose **ya cargada** | brillo ↑, saturación media-baja | casi ninguno (h) | ↓↓: el gesto solo |
| **J** calma, alivio | tempo ↓, volumen ↓, registro agudo; resolver la armonía | cola larga; ambiente (o) | planos que se alargan tras el pico | movimiento ↓ tras el pico; pose mantenida con vida (o) | a los ojos; cámara quieta | brillo ↑ (la imagen se aclara al final) | quieto (R27) | ↓ |

**Cómo leerla:** las columnas de música y movimiento son las más respaldadas (F3, F19, F20); cámara y texto, las menos.
Tres avisos que la tabla hace visibles: **A y F comparten movimiento** (las separan modo, color y contexto);
**G no tiene receta medida** en casi ninguna palanca; y **la densidad baja en todos los picos**: es la única palanca
que apunta en la misma dirección para las diez.

## 11. (b) Catorce medidas automáticas para la «partitura emocional»

La partitura (estudio de oficio, §10) tiene por tramo: emoción, intensidad 1–5, ritmo, golpes por 10 s, voz, sonido y
medida. Estas 14 medidas son la **partitura medida**: lo que el archivo dice de cada tramo, para ponerlo al lado de lo
que se quiso. Se proponen como un solo programa que lee los tramos de la partitura y escribe un JSON con una fila por
tramo (propuesta: `herramientas/partitura_medida.py` → `partitura_medida.json`; **no se ha escrito**). Las medidas de
voz por línea son las siete del estudio de voz (§3.3) y no se repiten.

> **Advertencia que va en la cabecera del programa y de su informe:** *ningún corte de estas medidas está validado.
> Cada umbral es una hipótesis que se calibra con piezas de referencia (las que el dueño apruebe y rechace, y las de
> los canales que estudia el analista) y con la retención por tramo de nuestros propios videos. Mientras no haya
> calibración, el programa informa y compara tramos entre sí; no dice «pasa» ni «no pasa».*

| # | Medida (por tramo) | Cómo se calcula | Con qué (ya en el repositorio) | Qué palanca delata | Aviso |
|---|---|---|---|---|---|
| **M1** | **Cortes por 10 s y duración de plano** (media, mediana, mínima); **cambios de encuadre por 10 s**; salto del punto de interés en cada corte (en % del ancho) | Cortes y reencuadres declarados por el motor; como respaldo, detector de escena. Punto de interés = cabeza del personaje activo antes y después del corte | `eventos.json`, `pistas.json`; `analizar_video.py` (`select='gt(scene,U)'`) | Montaje, cámara | El detector toma destellos y cuadros de impacto por cortes: manda el motor |
| **M2** | **Índice de actividad visual** (tipo Cutting) | 1 − mediana de la correlación de Pearson entre fotogramas en gris reducidos (p. ej. 160 px de ancho), comparando cada fotograma con el **segundo siguiente**, sin los pares que cruzan un corte | numpy + Pillow sobre los fotogramas del render | Movimiento, montaje | Cutting excluyó la animación «en doses»: comparar a la distancia de nuestra cadencia de dibujo, y solo entre piezas hechas igual |
| **M3** | **Porcentaje del cuadro en movimiento** (media y pico) | Fracción de píxeles cuya diferencia absoluta con el fotograma anterior supera un umbral; promedio por tramo y percentil 95 | numpy + Pillow (mismo recorrido que M2); `revisar_fotogramas.py` ya detecta «congelado» | Movimiento, densidad | El grano o la textura que cambian inflan la cifra (`papel()` lo deja fijo); un paneo mueve el 100 % sin que pase nada |
| **M4** | **Golpes por 10 s** y separación mínima entre golpes | Cuenta de contactos del tramo ÷ duración × 10 | `eventos.json`; `control_de_forma.py` ya compara cuentas pedidas y medidas | Ritmo de acción | Ya es columna de la partitura: aquí se mide lo que salió |
| **M5** | **Velocidad y aceleración del personaje**: pico y percentil 95 de velocidad (alturas de cuerpo por segundo), aceleración máxima, **amplitud** (separación media entre manos ÷ altura), y **proporción de fotogramas en pausa**, separando pausa muerta (0 píxeles) de pausa con vida | Diferencias entre fotogramas de las posiciones de cabeza, manos y pies; pausa = velocidad bajo un umbral | `pistas.json` (lo usan `control_de_personajes.py` y `control_encuadre.py`); numpy | Movimiento | Normalizar por la altura del personaje, no en píxeles: si no, un acercamiento parece velocidad |
| **M6** | **Tamaño del sujeto**: altura del personaje ÷ altura del cuadro (media, y cambio dentro del tramo) | Caja de cabeza a pies por fotograma | `pistas.json` | Cámara (distancia) | Dice cuán cerca; no dice si la pose está cargada |
| **M7** | **Estabilidad de cámara y luz**: desplazamiento global entre fotogramas (media y varianza) y **luminosidad media y su desviación** | Cámara: posición y escala que el motor ya conoce; como respaldo, correlación de fase con la transformada de Fourier de numpy. Luz: YAVG | parámetros de `Camara` (`efectos.py`); `postpro.py info` (`signalstats`); `revisar_color.py --por-segundo` | Cámara, color y luz | La sacudida intencional y el temblor accidental dan el mismo número |
| **M8** | **Saturación media, temperatura y proporción de acento** | Ya los calcula el control de color; falta solo agregarlos por tramo | `revisar_color.py` (Pillow, numpy) | Color | Vale lo del cap. 13: se compara con la paleta declarada, no con un ideal |
| **M9** | **Sonoridad por tramo** (LUFS de corto plazo: media y máximo), **rango** entre el tramo más fuerte y el más suave, y pico real | Filtro `ebur128` por ventanas, agregado por tramo | ffmpeg; `sonido_canal.py` ya lo llama y escribe `medidas_audio.json` | Música, sonido (dinámica) | Medir **antes** de `loudnorm`, que aplana (mismo aviso que el estudio de voz) |
| **M10** | **Proporción de voz, de música sola y de silencio**; **silencio antes de cada golpe** (ms bajo el umbral antes del fotograma K) | Tramos de voz desde la línea de tiempo; silencios con `silencedetect` sobre la mezcla y sobre la pista de efectos | `linea_de_tiempo.json`; `analizar_video.py` y `postpro.py` (`silencedetect`); `eventos.json` | Sonido, densidad | El umbral de −35 dB es el de la voz; para la mezcla hay que fijar otro |
| **M11** | **Tempo y densidad de ataques de la música** (pulsos por minuto; ataques por segundo) | Si la música es de `sonido_canal.py`: se **lee** de la configuración. Si es un archivo: envolvente de ataques (flujo espectral con ventanas de numpy) y autocorrelación | numpy + `wave`; ffmpeg para pasar a WAV | Música (tempo) | El estimador propio confunde el doble y la mitad del tempo; **no hay librosa**: validar contra los 120 conocidos del canal |
| **M12** | **Balance grave/agudo**: centroide espectral y proporción de energía por debajo de ≈ 120 Hz y entre 2 y 5 kHz | Espectro medio del tramo con la transformada de Fourier de numpy | numpy | Música (registro), sonido (graves) | Lo de menos de ≈ 120 Hz casi no sale por un teléfono: mide lo que hay en el archivo, no lo que se oye |
| **M13** | **Sincronía imagen–sonido**: desfase en ms entre cada contacto y el ataque más cercano de la pista de efectos | Fotograma K de cada golpe ÷ fps frente al máximo de la envolvente de ataques en ±150 ms | `eventos.json` + `05_audio/efectos.wav`; numpy | Sonido (síncresis) | Referencia de partida, no norma nuestra: +40 / −60 ms de EBU R37 (F9); el sonido adelantado es el que más se nota |
| **M14** | **Carga de texto y simultaneidad**: caracteres por segundo de subtítulo y de texto en pantalla; segundos en pantalla por palabra clave; fotogramas con **texto distinto de lo que dice la voz**; número de cosas a la vez (voz, música sobre un umbral, golpe, texto nuevo, personajes en movimiento) | Texto y tiempos de la línea de tiempo y de las tarjetas; simultaneidad cruzando M4, M9 y M10 | `linea_de_tiempo.json`; cajas de `control_de_textos.py`; `revisar_texto.py` para leer el texto de los `.py` | Texto, densidad | Mínimo 5/6 s y máximo 7 s por subtítulo son de la guía de Netflix (F27), pensada para series, no para Shorts |

**Lo que se declara y no se mide:** modo y armonía de la música; emoción buscada; qué es «elemento nuevo» (8.2).
**Orden de trabajo propuesto (0 créditos):** primero M1, M4, M5, M6, M10 y M14, que salen de JSON que ya existen y no
tocan un solo píxel; después M2, M3, M7, M8 (fotogramas) y M9, M11, M12, M13 (audio). Antes de fijar ningún corte:
pasar el programa por **tres piezas propias y tres de referencia** y mirar si las medidas separan los tramos que un
humano llama «pico» de los que llama «respiro». Si no los separan, la medida se quita.

## 12. (c) Diez reglas de trabajo para editor, animación y sonido

Todas son **[hipótesis del equipo]** apoyadas en lo leído; cada una dice con qué medida se comprueba.

1. **La emoción primero, y se escribe antes de tocar nada** (Murch, F11). Cada tramo de la partitura lleva una emoción y su intensidad; cada decisión de corte, movimiento o sonido se justifica con ella. *Comprueba:* partitura llena.
2. **Una palanca protagonista por tramo; las demás acompañan o callan.** Dos como máximo empujando fuerte a la vez. Cap. 14: tres efectos sobre el mismo punto cuentan como uno con función y dos sin ella. *Comprueba:* M14.
3. **Dato o pico, no los dos** (8.2). En el tramo del dato: música abajo, sin golpes, cámara quieta. En el pico: sin texto nuevo. *Comprueba:* M10, M14, M4.
4. **La activación se sube con velocidad; la emoción se distingue con coordinación** (F19, F20). Alegría e ira se mueven igual: las separan la música (modo), el color (brillo) y lo que acaba de pasar. *Comprueba:* M5 junto a la instrucción de música y a M7–M8.
5. **Pausa antes y aire después de cada pico.** El pico es un contraste, no un nivel (F13; R10, R35). *Comprueba:* M3 y M9 bajan antes y después del máximo.
6. **Se corta en el movimiento y el ojo no busca** (F14, F15). El punto de interés del plano que entra aparece donde estaba el del que sale; tras el corte, al centro. *Comprueba:* M1 (salto del punto de interés).
7. **Cada golpe suena en su fotograma; nunca antes** (F8, F9). *Comprueba:* M13.
8. **Tres capas de sonido a la vez; cinco como tope** (F7). Si entra una cuarta, otra baja. *Comprueba:* M10 y M14.
9. **Acercarse solo a una pose que ya dice algo** (F21); **a los ojos para confianza y ternura**, contrapicado solo para triunfo o amenaza (F22, F23). *Comprueba:* M6 y revisión humana de la pose.
10. **Primero claro u oscuro y cuánta saturación; el tono es identidad y no se toca por tramo** (F24, cap. 13). El texto se mueve al entrar, no mientras se lee. *Comprueba:* M7, M8, M14.

Y una regla sobre las reglas: **lo que una medida no pueda ver, lo decide una persona**; lo que una persona marque
dos veces y un programa pueda ver, se añade a `control_previo.py` (regla del dueño del 2026-12-06).

## 13. Fuentes (todas leídas el 2026-12-06)

**Abiertas y leídas** (texto completo o la parte que se cita):

- **F1** Juslin y Västfjäll (2008), *Behavioral and Brain Sciences*, «Emotional responses to music: the need to consider underlying mechanisms». Resumen leído por Europe PMC: https://europepmc.org/article/MED/18826699 · media.
- **F2** Juslin (2013), *Physics of Life Reviews*, «From everyday emotions to aesthetic emotions: towards a unified theory of musical emotions». Resumen: https://europepmc.org/article/MED/23769678 · media.
- **F3** Eerola, Friberg y Bresin (2013), *Frontiers in Psychology* 4:487: https://www.frontiersin.org/articles/10.3389/fpsyg.2013.00487/full · alta (se leyeron los primeros ≈ 100.000 caracteres).
- **F4** Wikipedia (inglés), «Music and emotion»: https://en.wikipedia.org/wiki/Music_and_emotion · media (secundaria).
- **F5** Ansani, Marini, D'Errico y Poggi (2020), *Frontiers in Psychology*, «How Soundtracks Shape What We See»: https://www.frontiersin.org/articles/10.3389/fpsyg.2020.02242/full · alta.
- **F6** Cieślak (2019), *Interdisciplinary Studies in Musicology* 19, «Meanings of music in film from a cognitive perspective» (resumen): https://pressto.amu.edu.pl/index.php/ism/article/view/21279 · media.
- **F7** Murch (2005), «Dense Clarity – Clear Density», Transom: https://transom.org/2005/walter-murch/ · alta.
- **F8** Chion, extractos editados de *Audio-Vision: Sound on Screen*, FilmSound.org: https://filmsound.org/chion/sync.htm · alta para la definición de síncresis.
- **F9** Wikipedia, «Audio-to-video synchronization»: https://en.wikipedia.org/wiki/Audio-to-video_synchronization · media (las normas ITU y EBU no se abrieron).
- **F10** Wikipedia, «Walter Murch»: https://en.wikipedia.org/wiki/Walter_Murch · media.
- **F11** Toczyński (2018), No Film School, sobre la regla de seis: https://nofilmschool.com/2018/08/editing-eye-trace-mind-rule-six-incorrect · media (secundaria; el libro no se abrió).
- **F12** Cutting, Brunick, DeLong, Iricinschi y Candan (2011), *i-Perception*, «Quicker, faster, darker»: https://pmc.ncbi.nlm.nih.gov/articles/PMC3485803/ · alta.
- **F13** Cutting (2016), *Cognitive Research: Principles and Implications* 1:30, «The evolution of pace in popular movies»: https://pmc.ncbi.nlm.nih.gov/articles/PMC5256470/ · alta.
- **F14** Smith, «Film (Cinema) Perception», preimpresión para la *SAGE Encyclopedia of Perception*: https://ualresearchonline.arts.ac.uk/id/eprint/21202/ · alta.
- **F15** Smith (2012), *Projections* 6(1), «The Attentional Theory of Cinematic Continuity» (copia del repositorio): https://ualresearchonline.arts.ac.uk/id/eprint/21187/ · alta para los pasajes citados (no se leyó entero).
- **F16** Calbi, Heimann, Barratt, Siri, Umiltà y Gallese (2017), *Frontiers in Psychology*: https://www.frontiersin.org/articles/10.3389/fpsyg.2017.01684/full · alta.
- **F17** Scholl y Tremoulet (2000), *Trends in Cognitive Sciences* 4(8), «Perceptual causality and animacy»: https://perception.yale.edu/papers/00-Scholl-Tremoulet-TICS.pdf · alta para los pasajes citados.
- **F18** Heider y Simmel (1944), *American Journal of Psychology* 57(2), «An experimental study of apparent behavior» (copia de curso): https://www.cs.uky.edu/~sgware/reading/papers/heider1944experimental.pdf · alta.
- **F19** Resúmenes en Europe PMC de: Pollick, Paterson, Bruderlin y Sanford (2001), *Cognition* 82; Roether, Omlor, Christensen y Giese (2009), *Journal of Vision* 9(6); Ratajska, Brown y Chabris (2020), *American Journal of Psychology* 133(3): https://europepmc.org/article/MED/33678806 (y búsqueda por título de los otros dos) · media.
- **F20** Volkova, Mohler, Dodds, Tesch y Bülthoff (2014), *Frontiers in Psychology* 5:623: https://pmc.ncbi.nlm.nih.gov/articles/PMC4075474 · alta.
- **F21** Rooney y Bálint (2018), *Frontiers in Psychology* (tiene una corrección publicada, no leída): https://www.frontiersin.org/articles/10.3389/fpsyg.2017.02349/full · alta.
- **F22** Giessner, Ryan, Schubert y van Quaquebeke (2011), *Media Psychology* 14(4) (copia del repositorio): https://repositorio.iscte-iul.pt/bitstream/10071/6966/1/Giesser_2011MediaPsychology.pdf · media (resumen).
- **F23** Baranowski y Hecht (2018), *Empirical Studies of the Arts* (copia de la universidad): https://experimental.psychologie.uni-mainz.de/files/2024/06/2018BaranowskiHecht_Camera_Angle.pdf · media (resumen).
- **F24** Resúmenes en Europe PMC de Valdez y Mehrabian (1994), *Journal of Experimental Psychology: General* 123(4), y de Jonauskaite y otros (2020), *Psychological Science* 31(10): https://europepmc.org (búsqueda por título) · media.
- **F25** Kim, Choi y Suk (2016), DIS 2016, «Yo!: Enriching Emotional Quality of Single-Button Messengers through Kinetic Typography»: https://www.cs.usfca.edu/~byuksel/affectivecomputing/readings/papers4/kim2016.pdf · alta para lo citado (copia de curso; texto extraído con defectos).
- **F26** Wikipedia, «Kinetic typography»: https://en.wikipedia.org/wiki/Kinetic_typography · media.
- **F27** Netflix, «Timed Text Style Guide: General Requirements»: https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements · alta.
- **F28** Mayer y Moreno (2003), *Educational Psychologist* 38(1), «Nine Ways to Reduce Cognitive Load in Multimedia Learning» (copia de curso): https://www.uky.edu/~gmswan3/575/9_ways_to_reduce_CL.pdf · alta para la tabla.
- **F29** Wikipedia, «Cognitive load»: https://en.wikipedia.org/wiki/Cognitive_load · media.
- **F30** Ayuda de YouTube, Biblioteca de audio: https://support.google.com/youtube/answer/3376882?hl=en · alta.
- **F31** Wikipedia, «Film score»: https://en.wikipedia.org/wiki/Film_score · media.
- **F32** Wikipedia, «Unheard Melodies: Narrative Film Music»: https://en.wikipedia.org/wiki/Unheard_Melodies:_Narrative_Film_Music · media (dice muy poco).
- **F33** SIGGRAPH Education, índice de Lasseter (1987), «Principles of Traditional Animation Applied to 3D Computer Animation»: https://education.siggraph.org/static/HyperGraph/animation/character_animation/principles/prin_trad_anim.htm · media.
- **F34** Scholl, demostraciones de causalidad y animacidad: https://perception.yale.edu/Brian/demos/Causality-Basics.html · media.
- **F35** Wikipedia, «In the Blink of an Eye (Murch book)»: https://en.wikipedia.org/wiki/In_the_Blink_of_an_Eye_(Murch_book) · media (confirma «la emoción primero»; no trae la lista).

**Del propio repositorio:** `manual/13`, `manual/14` (códigos R1–R52), `estudios/2026-11-26_color_por_estadisticas_y_psicologia.md`, `estudios/2026-12-06_oficio_de_la_emocion_animacion_y_accion.md`, `estudios/2026-12-06_voz_medidas_de_la_emocion.md`, `estudios/2026-12-06_emociones_04_calidas_sociales_y_calma.md` y los encabezados de `herramientas/*.py`.

**No abrieron hoy** (un intento cada una): pubmed.ncbi.nlm.nih.gov (pide cookies; se usó Europe PMC), link.springer.com (redirige a inicio de sesión; se usó PMC), jov.arvojournals.org (403), www.bbc.co.uk (bloqueado), mitpress.mit.edu (403), www.buffalo.edu (403), doaj.org (403), www.jstage.jst.go.jp (502), www.evl.uic.edu (404).

## 14. Sin comprobar (no se usó para fijar ninguna regla)

1. **Gabrielsson y Lindström (2001/2010):** la revisión de señales musicales y emoción no se abrió; lo que se dice viene de F3, que la cita.
2. **Huron, ITPRA:** solo resumen de buscador. El orden de las cinco respuestas y qué ocurre antes y después del hecho no se leyó en ninguna fuente abierta.
3. **Cohen, modelo de congruencia y asociación:** solo el resumen de una revisión (F6) y dos menciones en F5. El experimento de Marshall y Cohen (1988) con figuras geométricas no se abrió.
4. **Gorbman:** sus principios del acompañamiento clásico (invisibilidad, «inaudibilidad», unidad) solo en resumen de buscador; cuántos son y cómo se enuncian, sin comprobar.
5. **Chion, «valor añadido»:** la definición solo en resumen de buscador. Sus tres modos de escucha y la música «empática / anempática» no se leyeron.
6. **Música y recuerdo de anuncios:** solo resúmenes de buscador, y contradictorios. Ningún metaanálisis abierto. Kellaris y otros (1993) no se abrió.
7. **Silencio antes del golpe y graves:** ningún estudio abierto que mida su efecto ni su duración óptima.
8. **Réplica de 2025 de Heider y Simmel con sonido** (*i-Perception*): solo resumen de buscador.
9. **Murch, regla de seis:** orden y pesos confirmados solo por fuente secundaria (F11); el libro no se abrió. La relación entre parpadeo y corte, tampoco.
10. **Eisenstein:** sin fuente nueva y sin réplica experimental encontrada.
11. **Michotte:** los umbrales de tiempo y distancia del «efecto de lanzamiento», sin leer. **Tagiuri (1960):** no apareció en ninguna fuente abierta; no se cita nada suyo.
12. **Roether y otros (2009):** qué articulaciones y rasgos distinguen cada emoción al andar (el texto dio 403). **Atkinson y otros (2004)** y **Dael** sobre cuerpo y emoción: no abiertos.
13. **«Moving hold»:** término de oficio; no apareció en la página de Lasseter que abrió ni en otra fuente abierta.
14. **Canini y otros (2011)** (escala de plano y activación) y **Cutting y Armstrong (2016)**: citados por F21, no abiertos. **Merkt y otros (2022)** sobre ángulo y poder: solo resumen de buscador.
15. **Cámara inestable → tensión; empuje lento → intimidad; profundidad → presencia:** sin estudio abierto; oficio.
16. **Minakuchi y Ueda (2012)** sobre tipografía cinética y emoción: la página no abrió. El número de participantes de F25 no se confirmó.
17. **Velocidad de lectura** (caracteres por segundo, adultos y niños) y la guía de subtítulos de la BBC: no abiertas.
18. **Mayer:** los nombres actuales de sus principios (coherencia, señalización, modalidad…) se dan aquí con los nombres del artículo de 2003. No se encontró nada sobre carga cognitiva y **emoción** en video corto.
19. **Cuántos elementos por segundo caben** en un Short antes de perder la emoción: ninguna cifra abierta; la regla de 8.2 es del equipo.
20. **Ninguna de las 14 medidas se ha probado sobre un video.** No se ejecutó ningún programa ni render para este estudio; que separen «pico» de «respiro» está por ver.

