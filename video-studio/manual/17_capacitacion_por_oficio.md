# 17 · Capacitación por oficio: quién aprende qué para que el video provoque emoción

- **Nota del Motor (2026-12-06):** los capítulos 15 y 16 ya existen; donde este texto dice «sección por confirmar», se busca por el nombre del contenido en `manual/15` (1 uso, 2 catálogo, 3 fichas, 4 secuencias, 5 conflictos, 6 hipótesis, 7 veto infantil) y `manual/16` (A reglas, B voz, C música y efectos, D expresión y pose, E prioridad, F hipótesis). La partitura vive en `02_prompt/partitura_emocional.md`, no en `perfil_emocional.md`.
- **Ajustes de Producción aceptados (2026-12-06, `COORDINACION.md`):** cada agente lee su módulo y las fichas del manual 15 de las emociones de esa partitura, no los estudios (costo de firmas); edición firma silencios de voz y respiro tras ráfaga, no «punto de interés» ni reencuadres, que nada mide; un solo programa de partitura medida por tramo sirve a las cinco firmas; primero los programas y después el texto de los agentes.
- **Fecha:** 2026-12-06. **Lo propone:** el Motor de contenido. **Estado:** propuesta; nada de esto se ha probado en un video.
- **De dónde sale.** El dueño vio el piloto largo de Tin & Tan y dijo que la imagen está bien, pero que la voz es plana,
  hay silencios largos, el ritmo es lento y los datos solos aburren. Dijo que provocar la emoción es tarea del director,
  preguntó cómo darle esa lógica de trabajo y quiénes más del equipo deben capacitarse, y fijó la vara: el nivel de
  provocación de sensaciones de la animación de estudio y del cine de acción, para todas las emociones y formatos (largo
  de palitos, infantil, anuncios), siempre con lógica de producción en masa (`REGLAS_CEREBRO.md`, entradas del 2026-12-06).
- **Qué es este capítulo.** Un módulo de capacitación por oficio, todos con la misma forma, y el orden en que conviene
  aplicarlos. **No modifica ningún agente ni ningún método:** trae el texto propuesto para que cada dueño de oficio lo
  incorpore (sección 3).
- **Qué no repite.** Las fichas por emoción (E01–E38) están en `manual/15_manual_de_emociones.md`; los bancos de voz, de
  música y efectos y de expresión y pose, en `manual/16_bancos_de_emocion.md`; la tabla que se llena por video, en
  `plantillas/partitura_emocional.md`. Esas tres piezas se escribieron a la vez que esta: donde aquí dice «sección por
  confirmar» es porque su índice aún no estaba cerrado.

## 0. Cómo leer este capítulo

**Abreviaturas de las fuentes** (todas en `video-studio/`; son la única fuente de este capítulo):

| Sigla | Archivo |
|---|---|
| **OFICIO** | `estudios/2026-12-06_oficio_de_la_emocion_animacion_y_accion.md` (la principal: reglas por oficio en §8, partitura en §10) |
| **NICHO** | `estudios/2026-12-06_psicologia_del_nicho.md` |
| **ATÍPICOS** | `estudios/2026-12-06_atipicos_de_referencias.md` |
| **VOZ** | `estudios/2026-12-06_voz_medidas_de_la_emocion.md` |
| **MÚSICA** | `estudios/2026-12-06_musica_y_efectos_medidas_y_banco.md` |
| **GESTO** | `estudios/2026-12-06_gesticulacion_y_actuacion_de_personajes.md` |
| **EMO-01** | `estudios/2026-12-06_emociones_01_marco_y_catalogo.md` |
| **EMO-05** | `estudios/2026-12-06_emociones_05_por_formato_infantil_y_anuncios.md` |
| **EMO-06** | `estudios/2026-12-06_emociones_06_palancas_imagen_musica_montaje.md` |
| **DIAG** | `proyectos/2026-12-05_tin_y_tan_size_comparison_of_the_universe/07_revision/diagnostico_v1_feedback_del_dueno.md` |
| **MOTOR 9b.2** | `MOTOR_DE_CONTENIDO.md`, sección 9b.2 |

**Nivel de respaldo de cada regla** (los mismos sellos de los estudios):

- **[investigación]**: hallazgo publicado. **[oficio]**: práctica de la profesión con su fuente. **[hipótesis]**: apuesta
  del equipo, sin respaldo abierto. Después del sello va la confianza que le dio el estudio: alta, media o baja.
- **Aviso que vale para todo el capítulo.** Casi todo lo leído se dijo sobre largometrajes, cortos de 3 a 8 minutos,
  anuncios o experimentos de laboratorio. Ninguna fuente trata videos de 60–90 s de muñecos de palitos. Por eso **toda
  regla, aplicada a nuestro formato, es hipótesis hasta medirla**, aunque el mecanismo tenga respaldo alto (OFICIO §0;
  NICHO, cabecera). El sello dice de dónde viene la idea, no que funcione en el canal.
- **Los números.** Todo número de este capítulo sale del diagnóstico del piloto o de un estudio, con su referencia.
  Los topes y cortes (segundos, fotogramas, decibelios) son puntos de partida a calibrar, no normas.

**Las medidas del piloto que se usan en todos los módulos** (DIAG; pieza de 2517 fotogramas a 30 por segundo, 83,9 s):

| Lo que dijo el dueño | Lo que se midió | Dónde |
|---|---|---|
| «Se ve demasiado cortado» | No son cortes: hay un solo salto brusco de imagen en toda la pieza. Es arranque y frenada: 56,4 s de 83,9 (67 %) con menos del 2 % del cuadro en movimiento; 53 ráfagas de movimiento con mediana de 0,2 s; la imagen pasa de quieta a movida o al revés 106 veces, una cada 0,8 s | DIAG a) |
| Ritmo lento para una escena de acción | 13 golpes en 84 s: 1,5 por cada 10 s; entre golpe y golpe pasan casi siempre 9 a 10 s; tras el último, 10,5 s sin ninguno | DIAG a) |
| Silencios largos | La voz ocupa 40,9 s de 83,9 (49 %); 34,9 s de silencio de voz; nueve tramos pasan de 1,5 s; el mayor dura 13,2 s (de la Tierra a Júpiter) | DIAG b) |
| Voz plana | Dentro de cada línea la voz no es más plana que las de pago. Lo plano está **entre líneas**: en Tan, de una línea a otra el rango de tono cambia 0,7 semitonos y la variación de intensidad 0,3 dB; en Tin, 2,5 y 0,4. Líneas de 3 a 4 palabras, sin pausa interna, todas con la misma forma | DIAG c2) **[Corrección de Producción, 2026-12-06: 16 de las 22 líneas del piloto duran menos de 1,5 s de voz y no son medibles, las diez de Tan entre ellas; las cifras de Tan entre líneas no se sostienen como medida. Con las seis medibles de Tin el rango cambia 0,5 semitonos entre líneas. Lo firme: líneas tan cortas no dejan medir ni mover la voz.]** |
| Los datos solos aburren | De diez paradas, solo una (Júpiter) llevaba equivalencia; siete iban «sin cifra dicha» y quedaron sin voz | MOTOR 9b.2 |

Límite del propio diagnóstico: es lectura de medidas; el dueño no dijo en qué fotogramas lo vio cortado, y el medidor de
tono es simple y puede fallar por saltos de octava (DIAG a) y c2).

---

## 1. Quién hace qué con la emoción

La emoción deja de ser un adjetivo en la ficha y pasa a ser una tabla por tramos, la **partitura emocional**, que se
escribe antes de producir. Reemplaza al perfil emocional estático por elemento. Quien la escribe es el director creativo;
los demás firman contra ella (OFICIO §10; `REGLAS_CEREBRO.md`, 2026-12-06).

| Quién | Qué hace con la emoción | Qué entrega | Contra qué se comprueba |
|---|---|---|---|
| **Motor de contenido** | **Ordena.** Con estadísticas y estudio fija la curva emocional pedida, el dato palpable (cada dato con su equivalencia y su cuenta) y los topes: máximo de silencio de voz, golpes por 10 s y segundos por tramo medidos en las referencias | La orden, con la columna «qué dice la voz» llena en todas las filas y la pregunta que solo se contesta al final (MOTOR 9b.2) | Las referencias medidas. Sin esa medida la orden no se emite |
| **Director creativo** | **Escribe la partitura.** Decide historia, curva de ritmo, qué está en juego, pregunta abierta y pago, tramo por tramo | `plantillas/partitura_emocional.md` llena y firmada | Reglas de llenado (OFICIO §10) antes de producir; curva de retención después de publicar |
| **Analista de video** | **Mide lo que provocan otros y lo que provocamos nosotros.** Ingeniería inversa de los videos atípicos; después de publicar, pone la curva real sobre la partitura | Partitura «al revés» de cada referencia; informe de qué tramo no cumplió | Sus propias cuentas repetidas por otra persona o por un programa |
| **Director de animación** | **Actúa la emoción con el cuerpo y el tiempo.** Pose, fotogramas, anticipación, respiro con vida | Por tramo: pose del banco, fotogramas y golpes | Cuadro quieto, golpes por 10 s y pausas con vida, por tramo |
| **Editor de video** | **Da el ritmo sin confundir.** Duración de plano, pausas, dónde entra el ojo | Mapa de ritmo por tramo y lista de duraciones | Cortes, punto de interés y silencios, por tramo |
| **Diseñador de sonido** | **Hace sonar la curva.** Voz por ficha del banco, música por tramo, efectos por golpe, silencio a propósito | Columnas de voz y sonido de la partitura; medidas por línea y por tramo | Las siete medidas de voz frente al neutro; sonoridad y densidad por tramo |
| **Director de prompts / Generador** | **Pone la emoción en el guion y en la receta.** Línea de voz en cada parada, equivalencias en segunda persona, receta que lleva la partitura | Guion, prompt y receta con la partitura dentro | Ninguna parada sin voz; ninguna cifra sola; cruce con la orden |
| **Director de fotografía** | **Amplifica lo que la pose ya dice.** Tamaño del sujeto, ángulo, claro u oscuro, saturación | Tres números de luz y color y tamaño del sujeto, por tramo | Medidas de color y de tamaño por tramo |
| **Supervisor de continuidad** | **Vigila que la emoción no se contradiga** entre tramos, entre cara y cuerpo, entre voz e imagen | Firma de continuidad emocional | Lectura sin sonido tramo a tramo frente a la partitura |
| **Jefe de producción** | **No deja producir sin partitura** y lleva la cuenta de lo que cuesta firmarla | Control de entrada con la línea «partitura firmada»; costo en `consumo.md` | Que exista y esté firmada antes de voz, animación y render |
| **Creador de personajes** | **Da el vocabulario.** Banco de expresiones y poses de cada personaje | Hojas completas (otra conversación) | Inventario contra el catálogo de emociones |
| **Psicóloga infantil y guionista** (infantil) | **Vetan y limitan.** En 1 a 3 años manda la guía; la partitura no la pasa por encima | Veredicto sobre cada fila que toca al niño | `infantil/guia_1_a_3.md` |

Dos límites que valen para todos: las medidas filtran errores, no aprueban (un agente no oye y no siente: VOZ §6;
MÚSICA §0); y un canal pequeño mide conductas, no emociones: la retención dice dónde pasó algo, no qué se sintió
(EMO-01 §4.1).

---

## 2. Módulos por oficio

Cada módulo: **(a)** qué hacía y qué fallo del piloto le toca; **(b)** qué debe saber ahora; **(c)** qué entrega nueva
firma y contra qué medida; **(d)** qué lee antes de trabajar; **(e)** texto propuesto para su agente; **(f)** ejercicio
sin costo sobre el piloto. Los textos de (e) están escritos en segunda persona, como las definiciones actuales.

### 2.1 Director creativo (el más extenso)

**(a) Qué hacía y qué fallo le toca.** Su definición le pide «emoción por tiempo» en cuatro momentos (gancho, tensión,
giro, salida), dos ganchos, curiosidades encadenadas y un perfil emocional por elemento (color, voz, música…). Eso
describe **con qué** se busca la emoción, no **cuándo sube y baja**. Fallo del piloto que le toca: nadie dibujó la curva.
El ritmo salió del largo de la voz (6–7 s por parada), no de lo que se comunicaba; el resultado fue 1,5 golpes por cada
10 s, repartidos parejo, con 9 a 10 s entre uno y otro (DIAG a; MOTOR 9b.2). Y el video era una lista de menor a mayor:
a los diez segundos el espectador ya sabe la regla y no hay nada que esperar (NICHO §3, hipótesis).

**(b) Qué debe saber ahora.**

| # | Regla | Fuente | Respaldo |
|---|---|---|---|
| 1 | **Qué está en juego, en una frase, antes de aprobar el guion:** qué quiere quién y qué pierde si falla. Una pelea sin algo en juego es movimiento, no emoción | OFICIO §2.1, §8.1 (1) | [oficio] media |
| 2 | **Una sola idea y un solo corazón por video,** dicho en una frase. En 60 s caben, con suerte, un deseo, un obstáculo, un giro y un pago | OFICIO §2.7, §4 (aviso de escala), §8.1 (2) | [oficio] alta la idea; [hipótesis] la escala |
| 3 | **Pregunta abierta en los primeros 5 s, la misma que promete el título:** una sola, concreta, con respuesta que quepa en una frase. Cada parada la recuerda o la sube; se contesta al final | NICHO §3 (Q1) y §7 regla 1; MOTOR 9b.2 (6) | [investigación] alta como teoría; [hipótesis] en video |
| 4 | **Hacer apostar antes de cada revelación grande** (que el espectador arriesgue un número), con medio segundo de pausa. Dos veces por video, no en cada cifra | NICHO §3 (Q4) y §7 regla 2 | [investigación] media; [hipótesis] la dosis |
| 5 | **Cadena de «por eso», no de «y luego».** El guion se arma con la espina de ocho frases; cada golpe ocurre porque ocurrió el anterior. Es lo que separa una historia de una lista | OFICIO §2.4; NICHO §4.1 | [oficio] alta |
| 6 | **El final se escribe primero:** el remate y su equivalencia deciden qué entra antes | OFICIO §2.5 (regla 7); NICHO §4.1 | [oficio] media |
| 7 | **La curva de ritmo sale de lo que se comunica:** se acelera cuando el espectador ya entendió y solo falta sentir; se frena cuando tiene que entender, anticipar o asimilar. La tabla tramo → ritmo está en OFICIO §7 | OFICIO §7 | [hipótesis] (ninguna fuente da la regla hecha) |
| 8 | **Reglas de llenado de la partitura:** una emoción por tramo; la intensidad no repite el mismo valor más de dos tramos seguidos; todo 5 va precedido de un tramo que frena y seguido de uno de 3 o menos; como máximo dos tramos en 5; el último tramo no baja de 3 | OFICIO §10 | [hipótesis] |
| 9 | **Dos caídas y dos subidas en 80 s, no más;** quien va ganando cambia en cada una. Se prueba contra una versión de tres | NICHO §4 (E2) y §4.1 | [investigación] baja-media; [hipótesis] la traducción |
| 10 | **Dato o pico, no los dos en el mismo tramo.** En el tramo del dato: música abajo, sin golpes, cámara quieta. En el pico: sin dato ni texto nuevo | EMO-06 §8.2 | [hipótesis], apoyada en [investigación] alta sobre aprendizaje |
| 11 | **El giro lo causa una decisión o un descubrimiento del personaje, no una casualidad; el pago incluye un gesto, no solo un resultado** | OFICIO §4 (puntos 3 y 4), §8.1 (3 y 4) | [oficio] media; lectura propia sobre sinopsis |
| 12 | **El remate supera la apuesta y va pegado al tramo más intenso; el cierre vuelve a escala humana, del lado de «parte de algo enorme» y no de «no sos nada».** Lo que se recuerda es el pico y el final, pero quien desliza antes no vive el final: el pico no puede estar solo al final | NICHO §1.3 y §7 reglas 10 y 11; EMO-01 §3.1 y §3.3; EMO-05 C.1 | [investigación] alta (pico y final), media-baja (cierre); [hipótesis] en video corto |

Tres apoyos que no son reglas de llenado: demasiada acción adormece y el respiro hace que la ráfaga satisfaga (OFICIO
§5, [oficio] alta y media); el ritmo se juzga viendo la pieza entera después de cada cambio, no por tramos (OFICIO §5,
[oficio] alta); y antes de aprobar se pasan las tres preguntas de EMO-01 §5.1: si la emoción sale de algo verdadero, si
al espectador le parecería bien saber cómo se le provocó, y si la pieza funciona igual con alguien que no es vulnerable
([hipótesis]).

**(c) Qué entrega nueva firma y contra qué medida.** `02_prompt/partitura_emocional.md` (plantilla en
`plantillas/partitura_emocional.md`): por tramo, qué se comunica, emoción objetivo (id E01–E38), intensidad 1–5, ritmo
(acelera, sostiene, frena), golpes por 10 s, id del banco de voz, sonido y medida de comprobación. Tres comprobaciones:
(1) en papel, antes de producir: las reglas de llenado de la fila 8 y que ningún tramo deje más silencio de voz que el
tope de la orden (hipótesis de arranque: 1,5 s salvo el cierre; MOTOR 9b.2); (2) con la pieza hecha: la partitura medida
al lado de la escrita (EMO-06 §11; el programa no está escrito); (3) después de publicar: la forma de la curva de
retención frente a la partitura (OFICIO §8.1, regla 5).

**(d) Qué lee antes de trabajar.** OFICIO §2, §4, §7 y §10 (con su ejemplo llenado). NICHO §0, §2.2, §3, §4.1 y §7.
EMO-01 §0, §3 y §5.1. EMO-06 §8.2, §9 y §10. `manual/15_manual_de_emociones.md`: las fichas de las emociones que vaya a
poner en la partitura (sección por confirmar). `manual/16_bancos_de_emocion.md`: el índice de los tres bancos, para pedir
solo lo que existe (sección por confirmar). Y la orden del Motor del video.

**(e) Texto propuesto para la definición del agente** (`.claude/agents/director-creativo.md`; reemplaza a la sección
«Perfil emocional»):

```text
## Partitura emocional (propuesta del Motor, 2026-12-06; reemplaza al perfil emocional por elemento)

Antes de que nadie anime, grabe voz o monte, llenas `02_prompt/partitura_emocional.md` con la plantilla de
`video-studio/plantillas/partitura_emocional.md`. Una fila por tramo: qué se comunica, emoción objetivo (id del
manual 15), intensidad 1–5, ritmo (acelera, sostiene, frena), golpes por 10 s, id del banco de voz, sonido y la
medida que lo comprueba. Animación, edición, sonido, fotografía y continuidad firman contra ella.
Antes de la tabla escribes cuatro líneas: qué está en juego (qué quiere quién y qué pierde), la pregunta abierta
(la del título, que se contesta al final), el corazón del video en una frase, y el pago (el gesto final).
El ritmo sale de lo que se comunica: aceleras cuando el espectador ya entendió y solo falta sentir; frenas cuando
tiene que entender, anticipar o asimilar. Un tramo lleva un dato o un pico, no los dos.
Cumples las reglas de llenado del estudio de oficio (§10) y los topes de la orden del Motor. Si la orden no trae
curva, pregunta abierta o topes medidos, se lo devuelves al Motor: no los inventas.
Revisas la pieza entera después de cada cambio, no por tramos. Tras publicar, comparas la curva de retención con
la partitura y escribes qué tramo no cumplió.
Todo esto es hipótesis hasta medirlo; lo dices así. En infantil, las filas que tocan al niño las decide la psicóloga.
```

**(f) Ejercicio sin costo.** Sobre el piloto ya hecho: (1) escribir la partitura «al revés» de los primeros 60 s, es
decir, lo que el video realmente hizo, usando DIAG (tramos quietos, golpes, silencios de voz); (2) escribir al lado la
partitura que debió tener, con las reglas de (b); (3) comparar las dos columnas de intensidad y de golpes por 10 s.
**Aprendió si:** la partitura real le sale plana (un golpe cada 9–10 s, nueve silencios sobre el tope) y lo ve en la
tabla sin que nadie se lo señale; la nueva cumple las reglas de llenado; y puede decir qué está en juego y cuál es la
pregunta abierta en una frase cada una. No se genera ni se renderiza nada.

### 2.2 Analista de video

**(a) Qué hacía y qué fallo le toca.** Convierte un video en un desglose toma por toma: encuadre, cámara, acción, número
de tomas y duración media, audio y silencios. Cuenta planos; no cuenta cambios de emoción. Fallo del piloto que le toca
(compartido con el Motor): el ritmo de las referencias del dueño nunca se midió, así que la orden no tenía contra qué
compararse (MOTOR 9b.2). Hoy seguimos sin ese número: el objetivo de golpes por 10 s está sin medir.

**(b) Qué debe saber ahora.**

| # | Regla | Fuente | Respaldo |
|---|---|---|---|
| 1 | **Anota cambios, no solo planos.** Un «beat» es un cambio que el espectador nota (de dato, de ventaja, de emoción). Por cada uno: segundo, qué cambió, de qué emoción a cuál. Un golpe que no cambia nada es relleno | OFICIO §7, §8.2 (1) | [oficio] media-baja |
| 2 | **Golpes por 10 s:** impactos visibles del tramo ÷ duración × 10, con la separación mínima entre golpes. Se cuenta por tramo, no un promedio del video | OFICIO §10; EMO-06 §11 (M4) | [hipótesis] como medida útil |
| 3 | **Mide la respiración:** duración de cada ráfaga y de cada respiro, y su proporción | OFICIO §8.2 (2) | [oficio] alta la idea |
| 4 | **Silencios:** segundos sin voz y segundos de silencio total; dónde cae el silencio respecto del golpe mayor | EMO-06 §11 (M10); DIAG b) | [hipótesis] |
| 5 | **Cuadro quieto:** parte del tiempo con menos del 2 % del cuadro en movimiento, y cuántas veces la imagen arranca y frena. Es la medida que explicó el «cortado» del piloto | DIAG a); EMO-06 §11 (M3) | medida propia, sin corte validado |
| 6 | **Dos cuentas distintas:** cortes de verdad y cambios de encuadre. El detector de escena confunde destellos y cuadros de impacto con cortes; en piezas propias mandan los eventos del motor. En animación, cortar más no equivale a mover más | EMO-06 §3.1 y §3.2 | [investigación] alta (Cutting) |
| 7 | **Geografía y ojo:** en cada golpe, si se ve quién, a quién y desde dónde en el mismo plano; y dónde queda el punto de interés antes y después de cada corte | OFICIO §8.2 (3 y 4) | [oficio] media; [investigación] alta para el ojo |
| 8 | **Prueba de la frase:** cada plano se describe en una oración simple; el que no se puede, se marca | OFICIO §5, §8.2 (5) | [oficio] alta |
| 9 | **Cómo se elige un atípico:** múltiplo sobre la mediana del propio canal; corte de 3× como hipótesis; dos medianas (total y recientes) por el sesgo de antigüedad; un múltiplo alto en un canal chico no se compara con uno en un canal grande | ATÍPICOS §1 | [hipótesis] el corte |
| 10 | **No se atribuye emoción sin ver el video.** Título, cifras y comentarios dan hipótesis. Si lo que se busca es emoción provocada, la relación me gusta / vistas dice más que el total de vistas | ATÍPICOS cabecera y §5 (9) | [hipótesis] |
| 11 | **Entrega la partitura llenada al revés** de cada referencia, con las mismas columnas que la nuestra | OFICIO parte D | [hipótesis] |
| 12 | **Tras publicar, superpone la curva de retención a la partitura** y escribe qué tramo no cumplió. La curva dice dónde, no qué se sintió | OFICIO §8.2 (6); EMO-01 §4.1 | [hipótesis] |

**(c) Qué entrega nueva firma y contra qué medida.** En `01_referencia/analisis.md`, una sección «Partitura al revés»:
tabla de beats, golpes por 10 s por tramo, ráfagas y respiros, silencios, cuadro quieto y giros por minuto. Se comprueba
repitiendo la cuenta: otra persona o un programa cuentan los golpes de un tramo y debe dar lo mismo. No decide descargas:
ver un video ajeno fotograma a fotograma pide conseguir el archivo, y eso lo decide el dueño (ATÍPICOS §7; OFICIO parte D).

**(d) Qué lee antes de trabajar.** OFICIO §5, §6, §7, §8.2 y parte D («qué medir en cada pieza»). ATÍPICOS §1, §5, §6
y §7. EMO-06 §3 y §11. EMO-01 §4. DIAG a) y b), como ejemplo de cómo se mide. `manual/15_manual_de_emociones.md`: los
nombres e ids de las emociones, para anotar con el mismo vocabulario (sección por confirmar).

**(e) Texto propuesto para la definición del agente** (`.claude/agents/analista-de-video.md`):

```text
## Ingeniería inversa emocional (propuesta del Motor, 2026-12-06)

Además del desglose toma por toma, entregas la «partitura al revés» de la pieza, con las columnas de
`video-studio/plantillas/partitura_emocional.md`: por tramo, qué se comunica, emoción que parece buscar (id del
manual 15), intensidad 1–5, ritmo, golpes por 10 s, voz y sonido.
Mides y anotas: cambios que el espectador nota (segundo, qué cambió, de qué emoción a cuál); golpes por 10 s y
separación entre golpes; duración de ráfagas y de respiros; segundos sin voz; parte del tiempo con la imagen
quieta; cortes y cambios de encuadre por separado; y en cada corte, dónde queda el punto de interés.
Un video atípico es el que supera 3 veces la mediana de su propio canal (corte provisional); usas mediana total y
de recientes. Sin ver el video, toda emoción que anotes va marcada como hipótesis.
No descargas nada sin el sí del dueño. Después de publicar una pieza nuestra, pones su curva de retención sobre su
partitura y escribes qué tramo no cumplió y qué no se puede saber con ese dato.
```

**(f) Ejercicio sin costo.** Llenar la partitura al revés de los primeros 60 s del piloto a partir del render y la línea
de tiempo que ya existen, **sin mirar DIAG**. Después comparar con DIAG. **Aprendió si** sus cuentas coinciden con las
medidas: 1,5 golpes por cada 10 s, el silencio de 13,2 s entre la Tierra y Júpiter, y los tramos quietos de 5,9 s (paso
de Marte) y 3,8 s (llegada a Júpiter). Si no coinciden, se revisa su manera de contar antes de darle una referencia ajena.

### 2.3 Director de animación

**(a) Qué hacía y qué fallo le toca.** Entrega una tabla por toma con emoción, pose inicial, acción en tres tiempos
(anticipación, acción, pose final), acción secundaria, mirada y tiempo. Fallo del piloto que le toca: **el «cortado»**.
El banco tenía una sola pose de espera por personaje y el vuelo era una pose fija; lo había anotado y quedó como no
bloqueante. Resultado medido: 67 % del tiempo con la imagen casi quieta, 53 ráfagas con mediana de 0,2 s y tramos de
5,9 s, 6,6 s y 10,3 s con los tres personajes idénticos (DIAG a). Ningún control medía cuánto tiempo está quieta la imagen.

**(b) Qué debe saber ahora.**

| # | Regla | Fuente | Respaldo |
|---|---|---|---|
| 1 | **La duración es la cara.** Cada emoción de la partitura lleva su número de fotogramas además de su pose: la misma pose corta es susto y larga es duda | OFICIO §3, §8.3 (1) | [oficio] media; [hipótesis] en palitos |
| 2 | **El respiro es una pose que respira, no un congelado.** Ahí vuelve la acción secundaria (bufanda, lápiz, respiración). Pausa no es parada: en la pausa la intención sigue | OFICIO §3 y §8.3 (6); GESTO §3.2 | [oficio] media y alta |
| 3 | **Anticipación antes de cada golpe que importa, y más larga cuanto más importa.** Referencia medida en el género: 10 a 12 f con 6 f de pausa | OFICIO §8.3 (3) | [oficio] media; medida de Keter |
| 4 | **Silueta primero.** Toda pose clave se entiende rellena de negro; brazo que cruza el torso se rehace. Una idea por pose | OFICIO §3, §8.3 (2); GESTO §9.3 (2 y 4) | [oficio] media |
| 5 | **Línea de acción y columna.** El torso es el instrumento principal: expandido, contraído o relajado. Se exagera la línea, no la cantidad de efectos. Hoy el torso del muñeco es recto: es un faltante del banco | GESTO §3.1, §6.1, §8.3 | [oficio] alta como reseña |
| 6 | **Actuar sin cara.** El cuerpo se reconoce casi tan bien como la cara y se lee a distancia; en emociones muy intensas el cuerpo dice el signo y la cara no. Cara y cuerpo dicen lo mismo, salvo subtexto escrito en el guion | GESTO §1.2 (1 y 2), §9.3 (6) | [investigación] alta y media-alta |
| 7 | **La velocidad da la energía; la coordinación dice cuál emoción.** Alegría e ira se mueven igual: las separan la música, el color y lo que acaba de pasar | GESTO §1.2 (5); EMO-06 §12 (4) | [investigación] media |
| 8 | **La tristeza y la calma se hacen quitando; la alegría y la ira, añadiendo.** Exagerar ayuda a todas menos a la tristeza | GESTO §1.2 (4), §9.3 (7) | [investigación] media-alta |
| 9 | **Ojos → cabeza → cuerpo.** Ningún cambio de pose sin una señal previa de mirada o cabeza: se ve que el personaje piensa. El gesto llega antes que la palabra | GESTO §4.2, §5.2 (1), §9.3 (3 y 5) | [oficio]; [investigación] alta para gesto y palabra; [hipótesis] los desfases |
| 10 | **Claridad de la acción (escuela 87Eleven):** acción y reacción en el mismo cuadro; el golpeado reacciona con todo el cuerpo y se nota que le dolió; cada plano se puede contar en una frase | OFICIO §5, §6.1, §8.3 (4) | [oficio] alta y media |
| 11 | **Cadencia como carácter:** Tin y Tan no se mueven igual; una pose fuerte sostenida 2 o 3 f pega más que un movimiento fluido | OFICIO §6.3, §8.3 (5) | [oficio] media y alta; [hipótesis] en el canal |
| 12 | **Nada gemelo sin intención.** Tres de las nueve poses actuales tienen los mismos ángulos a izquierda y derecha | GESTO §5.2 (8), §8.3 | [oficio] |

**(c) Qué entrega nueva firma y contra qué medida.** En `direccion.md`, sección de animación, **una fila por tramo de la
partitura** (ya no solo por toma): pose y transición del banco, fotogramas de anticipación, de contacto y de
recuperación, golpes previstos y qué se mueve en el respiro. Firma contra: golpes por 10 s del tramo frente a los
escritos; tiempo con menos del 2 % del cuadro en movimiento; y pausas «con vida» frente a pausas muertas (EMO-06 §11,
M3 a M5). El control de imagen quieta y de golpes por 10 s, con el piloto como caso fallido, está propuesto en DIAG d) y
no existe todavía.

**(d) Qué lee antes de trabajar.** OFICIO §3, §5, §6.1, §6.3 y §8.3. GESTO §1.2, §3, §5.2, §6.1, la tabla maestra por
emoción (§7), §8.5 y §9.3. EMO-06 §4 y §12. `manual/16_bancos_de_emocion.md`: banco de expresión y pose (sección por
confirmar). `manual/15_manual_de_emociones.md`: el punto de cuerpo y movimiento de cada emoción que use.

**(e) Texto propuesto para la definición del agente** (`.claude/agents/director-de-animacion.md`):

```text
## Actuar contra la partitura (propuesta del Motor, 2026-12-06)

Lees `02_prompt/partitura_emocional.md` antes de escribir una sola pose. Tu tabla lleva una fila por tramo de la
partitura: pose y transición del banco (manual 16), fotogramas de anticipación, contacto y recuperación, golpes
del tramo y qué se mueve en el respiro.
La duración es la cara: cada emoción lleva su número de fotogramas, no solo su pose. El respiro es una pose que
respira, nunca un congelado. Antes de cada golpe que importa hay anticipación, y antes de cada cambio de pose,
mirada y cabeza.
Cada golpe muestra acción y reacción en el mismo cuadro y se puede contar en una frase. La pose clave se entiende
rellena de negro. La tristeza y la calma se hacen quitando movimiento; la alegría y la ira, añadiendo.
Si el tramo pide una pose o una expresión que el banco no tiene, no la improvisas: abres pedido al Creador de
personajes y lo anotas como bloqueo.
Firmas contra la partitura: golpes por 10 s y tiempo de imagen quieta de cada tramo, medidos sobre la pieza.
```

**(f) Ejercicio sin costo.** Tomar los tres tramos peores del piloto (paso de Marte, 5,9 s; heliopausa, 6,6 s; nube de
Oort, 5,0 s; DIAG a) y escribir en papel, para cada uno, qué haría cada personaje fotograma a fotograma para que el
tramo «respire» sin añadir golpes: qué pose de espera, qué acción secundaria, qué mirada. **Aprendió si** ninguna
propuesta deja más de un segundo con los tres personajes idénticos, si distingue respiro de congelado, y si marca qué
piezas faltan en el banco en lugar de inventarlas.

### 2.4 Editor de video

**(a) Qué hacía y qué fallo le toca.** Arma el montaje y abre su sección con un mapa de ritmo (tramos densos y de
respiro). Fallo del piloto que le toca: no son los cortes (hay uno solo en toda la pieza); es que el mapa de ritmo no
medía nada. Las líneas de voz se cortaron al ras y se soltaron solas, separadas por silencios; el cierre quedó en 10,3 s
de imagen quieta con 7,0 s sin voz (DIAG a, b y c2). El «cortado» es de animación; lo que toca a edición es que el
silencio y la pausa no tenían intención.

**(b) Qué debe saber ahora.**

| # | Regla | Fuente | Respaldo |
|---|---|---|---|
| 1 | **La emoción primero:** cada decisión de corte se justifica con la emoción y la intensidad del tramo | EMO-06 §3.1 (Murch) y §12 (1) | [oficio] media |
| 2 | **Corta para aclarar, no para dar energía.** Si el plano largo se entiende, se queda. Cortar rápido solo para dar energía confunde | OFICIO §5, §8.4 (1) | [oficio] alta y media |
| 3 | **El punto de interés entra donde salió.** El corte no se nota cuando la atención ya está donde el plano nuevo la necesita; tras un corte la mirada vuelve al centro | OFICIO §6.2, §6.5, §8.4 (2); EMO-06 §3.1 | [investigación] alta |
| 4 | **Después de cada ráfaga, un respiro; antes del golpe mayor, una pausa.** El pico es un contraste, no un nivel | OFICIO §5, §8.4 (3); EMO-06 §12 (5) | [oficio] alta; [hipótesis] en retención |
| 5 | **La pausa tiene intención o no va.** Una pausa restaura el disfrute de lo que sigue; un silencio que nadie pidió es un hueco. Cada silencio de voz de más del tope de la orden se justifica en la partitura | EMO-01 §3.2; MOTOR 9b.2 (2) | [investigación] media-alta; [hipótesis] el tope |
| 6 | **Las duraciones varían en oleadas:** ningún tramo de más de ≈ 5 s con todos los planos del mismo largo. No es un metrónomo | OFICIO §6.4, §8.4 (4) | [investigación] media |
| 7 | **Si un tramo cansa, se quita acción antes de añadir efecto** | OFICIO §5, §8.4 (5) | [oficio] media |
| 8 | **En animación, corte y movimiento son dos palancas separadas.** Un «plano» puede ser un reencuadre sin corte: se cuentan aparte | EMO-06 §3.1 y §3.2 | [investigación] alta |
| 9 | **Dato o pico:** en el tramo del dato, una sola cosa moviéndose; la palabra clave en pantalla es una, no la frase; el texto se mueve al entrar, no mientras se lee | EMO-06 §7, §8.2, §12 (3 y 10) | [hipótesis] con base en [investigación] |
| 10 | **El ritmo se juzga viendo la pieza entera después de cada cambio** | OFICIO §5, §8.4 (6) | [oficio] alta |

**(c) Qué entrega nueva firma y contra qué medida.** El mapa de ritmo deja de ser una descripción y pasa a ser la
partitura con dos columnas llenas por el editor: duración de plano o de encuadre por tramo y pausas con su motivo. Firma
contra: cortes y cambios de encuadre por 10 s; salto del punto de interés en cada corte; silencio de voz máximo por
tramo; y que haya respiro medible después de cada ráfaga (EMO-06 §11, M1, M3 y M10).

**(d) Qué lee antes de trabajar.** OFICIO §5, §6.2, §6.4, §6.5, §7 y §8.4. EMO-06 §3, §7, §8 y §12. EMO-01 §3.2 y §3.3.
`manual/15_manual_de_emociones.md`: el punto de montaje y ritmo de cada emoción de la partitura (sección por confirmar).

**(e) Texto propuesto para la definición del agente** (`.claude/agents/editor-de-video.md`):

```text
## Montar contra la partitura (propuesta del Motor, 2026-12-06)

Tu mapa de ritmo es `02_prompt/partitura_emocional.md`: no escribes otro. Añades por tramo la duración de cada
plano o encuadre y cada pausa con su motivo.
Cortas para aclarar, no para dar energía. El punto de interés del plano que entra aparece donde estaba el del que
sale. Después de cada ráfaga hay un respiro y antes del golpe mayor una pausa. Las duraciones varían: nunca un
tramo largo con todos los planos iguales.
Ninguna pausa sin intención: todo silencio de voz que pase el tope de la orden está escrito en la partitura o se
corrige. Si un tramo cansa, quitas acción antes de añadir un efecto.
En el tramo del dato, una sola cosa se mueve y la palabra clave en pantalla es una. Juzgas el ritmo viendo la
pieza entera después de cada cambio.
Firmas contra la partitura: cortes y reencuadres por tramo, salto del punto de interés y silencios, medidos.
```

**(f) Ejercicio sin costo.** Con la línea de tiempo del piloto (sin renderizar), listar los nueve silencios de voz de
DIAG b) y, para cada uno, escribir si era pausa con intención (cuál) o hueco. Después reordenar en papel los primeros
60 s para que ningún silencio pase el tope de 1,5 s salvo los que tengan intención escrita. **Aprendió si** separa pausa
de hueco con un motivo que salga de la partitura y si su reordenamiento deja un respiro después de cada ráfaga.

### 2.5 Diseñador de sonido

**(a) Qué hacía y qué fallo le toca.** Diseña voz, música, efectos y mezcla, y firma niveles (−14 LUFS, voz contra
guion). Su firma mide que se oiga, no que emocione. Fallos del piloto que le tocan: **voz plana y silencios**. Nadie oyó
la voz antes de firmar; las líneas de un mismo personaje salieron todas con la misma energía (DIAG c2: de una línea a
otra, 0,7 semitonos de rango en Tan y 2,5 en Tin) y la voz ocupó solo el 49 % del tiempo (DIAG b). Parte es del guion
(líneas de 3 a 4 palabras, todas con la misma forma), no del motor de voz. **[Corrección de Producción, 2026-12-06: 16 de las 22 líneas del piloto duran menos de 1,5 s de voz y no son medibles, las diez de Tan entre ellas; las cifras de Tan entre líneas no se sostienen como medida. Con las seis medibles de Tin el rango cambia 0,5 semitonos entre líneas. Lo firme: líneas tan cortas no dejan medir ni mover la voz.]**

**(b) Qué debe saber ahora.**

| # | Regla | Fuente | Respaldo |
|---|---|---|---|
| 1 | **Lo que separa una voz viva de una plana es cuánto se mueve, no dónde está:** rango y variabilidad del tono, variación de intensidad y cambios de velocidad. Poca variabilidad con habla lenta es el perfil del aburrimiento: una línea plana no suena neutra, suena aburrida | VOZ §0 (2), §1.2 | [investigación] alta |
| 2 | **Cada línea se compara con el neutro del mismo personaje en el mismo motor,** nunca con un número absoluto. Sin neutro aprobado no hay banco y el control solo informa | VOZ §3.3, §5.1 | [hipótesis] |
| 3 | **El conjunto también se mide:** una pieza donde todas las líneas tienen el mismo rango y la misma velocidad es plana aunque cada línea pase. Fue el fallo del piloto | VOZ §3.3; DIAG c2) | [hipótesis] con medida propia |
| 4 | **No hay «melodía» por emoción que copiar.** El banco guarda desviaciones respecto del neutro. Asombro y sorpresa no tienen receta acústica en lo leído: salen de pruebas de oído | VOZ §0 (3 y 4), §2 | [investigación] media-alta; sin dato para asombro |
| 5 | **La calma de cierre baja velocidad y volumen, pero conserva movimiento de tono;** si se cae el rango, suena a aburrimiento o tristeza. Suspenso no es miedo: frena en vez de acelerar | VOZ §2 (avisos 2 y 3) | [hipótesis] apoyada en [investigación]; suspenso sin comprobar |
| 6 | **Con el motor local, la emoción se escribe en el guion:** frases cortas para energía, pausa escrita antes del dato, palabra clave al final, velocidad distinta por línea. Lo que no se consigue en edición es el contorno. Ninguna generación de pago hasta tener el banco definido | VOZ §4 (lectura 1); `REGLAS_CEREBRO.md` 2026-12-06 | [hipótesis] |
| 7 | **El silencio es una nota.** Antes del golpe mayor baja todo; nada de efectos en la pausa previa a cada golpe; silencio total antes del remate y un solo golpe máximo por video | OFICIO §8.5 (1); MÚSICA §9.1 (5 y 6) | [oficio] alta y media |
| 8 | **La música marca la estructura; el efecto marca el golpe.** Si la música imita cada golpe, compite con el efecto y vuelve cómica la pelea. En humor e infantil es al revés | MÚSICA §1.3, §9.1 (3) | [oficio] media; [hipótesis] la regla |
| 9 | **Primero la rejilla:** el tempo se elige antes de animar y da fotogramas enteros por pulso (a 30 por segundo, 120 pulsos por minuto son 15 f por pulso). El golpe suena en el fotograma del contacto, nunca adelantado | MÚSICA §1.2, §9.1 (1 y 4); OFICIO §8.5 (5) | [oficio] media; aritmética |
| 10 | **La ráfaga se distingue del respiro por tres cosas, no solo por volumen:** densidad, registro y nivel. El teléfono puede aplastar el contraste de volumen | MÚSICA §5, §9.1 (9) | [hipótesis] |
| 11 | **En el tramo de dato, la voz sola arriba y la música abajo; la voz no describe el golpe que ya se ve.** No más de dos elementos del mismo tipo a la vez ni más de cinco capas | OFICIO §8.5 (4); MÚSICA §4.2, §9.1 (8) | [oficio] alta (Murch) |
| 12 | **Nada entra al banco sin ficha de licencia con prueba y sin un oído humano que firme.** Medir no es oír: con actores, los oyentes aciertan la emoción en torno a 55–65 % | MÚSICA §7.6, §9.1 (12); VOZ §0 (6) | [investigación] alta; norma propuesta |

El oficio del sonido es lo menos documentado del estudio principal: sus reglas se apoyan en un director y un montador,
no en un diseñador de sonido (OFICIO §8.5 y §11, punto 13).

**(c) Qué entrega nueva firma y contra qué medida.** (1) Las columnas de voz y sonido de la partitura: en «voz», un id
del banco por tramo, no un adjetivo; en sonido, emoción y función de la música, tempo, capas, efectos con su fotograma y
dónde va el hueco (MÚSICA §9.2; VOZ §5.4). (2) Por línea de voz, las siete medidas frente al neutro (VOZ §3.3), medidas
antes del compresor. (3) Por tramo, sonoridad de corto plazo, densidad de ataques, sincronía de golpes y hueco antes del
remate (MÚSICA §6.2). Todos los cortes están por calibrar: hoy el control informa y compara tramos entre sí. La emoción
de la voz la aprueba un oyente humano, una vez por molde de voz, no por video (DIAG c).

**(d) Qué lee antes de trabajar.** VOZ completo, sobre todo §0, §2, §3.3, §4 y §5. MÚSICA §1.3, §1.4, §2.2, §3, §4, §6.2
y §9. OFICIO §8.5. EMO-06 §1, §2 y §12. `manual/16_bancos_de_emocion.md`: banco de voz y banco de música y efectos
(secciones por confirmar). `manual/15_manual_de_emociones.md`: el punto de voz y el de música y sonido de cada emoción.

**(e) Texto propuesto para la definición del agente** (`.claude/agents/disenador-de-sonido.md`):

```text
## Sonar contra la partitura (propuesta del Motor, 2026-12-06)

Lees `02_prompt/partitura_emocional.md` y llenas sus columnas de voz y de sonido antes de que se anime. En «voz»
va un id del banco de voz (manual 16) por tramo, no un adjetivo.
Cada línea de voz se compara con el neutro aprobado de ese personaje: rango y variación de tono, nivel de tono,
variación de intensidad, velocidad, pausas y brillo. Miras también el conjunto: si todas las líneas miden igual,
la pieza es plana aunque cada una pase. Mides antes del compresor.
La música marca la estructura y el efecto marca el golpe. El tempo se fija antes de animar y da fotogramas
enteros por pulso. El golpe suena en su fotograma, nunca antes. Antes del golpe mayor hay silencio a propósito.
La ráfaga se distingue del respiro por densidad, registro y nivel, no solo por volumen. En el tramo del dato la
voz va sola arriba.
No generas voz de pago sin ficha del banco y sin el sí del dueño. Tus medidas informan; no dicen que emociona:
eso lo aprueba una persona que oye. Nada entra al banco sin licencia con prueba.
```

**(f) Ejercicio sin costo.** Con el medidor que ya existe (`herramientas/medir_voz.py`) y las líneas de voz del piloto ya
generadas, armar una tabla por línea con las siete medidas y, al lado, la emoción que la partitura nueva pediría para ese
tramo (del ejercicio 2.1). Marcar qué líneas **deberían** medir distinto y no lo hacen. **Aprendió si** llega por su
cuenta a la conclusión de DIAG c2) (lo plano está entre líneas, no dentro de cada una) y si propone la corrección
primero en el texto de la línea y solo después en el motor. No se genera audio.

### 2.6 Director de prompts / Generador (guion y receta)

**(a) Qué hacía y qué fallo le toca.** Escribe el prompt con estructura fija, define el elenco y lo deja validado; el
Generador arma el paquete y cruza la receta con la orden (paso G8b). Fallo del piloto que le toca, compartido con el
Motor: la orden puso «sin cifra dicha» en siete de diez paradas y el guion lo leyó como «sin voz»; solo una parada
llevaba equivalencia. Quedó un tramo de 13,2 s en que el telescopio, dos vehículos y Marte pasan sin una palabra, y
líneas de 3 a 4 palabras todas con la misma forma: pregunta corta de Tan, dato de Tin (DIAG b y c2; MOTOR 9b.2).

**(b) Qué debe saber ahora.**

| # | Regla | Fuente | Respaldo |
|---|---|---|---|
| 1 | **Cada parada lleva línea de voz.** «Sin cifra dicha» quiere decir que la voz no dice la cifra, no que calle: dice la comparación, la pregunta o la consecuencia | MOTOR 9b.2 (1) | regla del método; sin probar |
| 2 | **Ninguna cifra sola.** Cada número va en la misma frase con su equivalencia; si no hay equivalencia buena, la cifra se saca. Una cifra con frase de comparación se recuerda y se estima mejor | NICHO §2.1 (C1, C2), §7 regla 3 | [investigación] alta |
| 3 | **Equivalencia en segunda persona, con un referente que el espectador lleva encima** (su cuerpo, su paso, un día, una vida, un viaje en auto o en avión) y verbo de acción. «Tu ciudad» solo con el supuesto dicho; nunca fingir que se sabe dónde vive | NICHO §2.2, §2.3 (4), §7 regla 4 | [investigación] alta (autorreferencia), media (lugar); [hipótesis] la forma |
| 4 | **Referentes que valgan para todos los países del público;** nada que solo conozca una parte | NICHO §2.2, §7 regla 5 | [investigación] media |
| 5 | **Escalera con multiplicador chico:** cada objeto se compara con el anterior; el multiplicador ideal va de 1 a 3 y no pasa de 10, salvo en el remate | NICHO §2.2, §7 regla 6 | [investigación] media-alta |
| 6 | **Verdad comprobable:** decir la dimensión (volumen, ancho o distancia); «unos», «casi», «más de»; la cuenta y la fuente de las dos medidas van en la hoja de hechos. Una equivalencia sin cuenta comprobada no sale. El público asombrado perdona menos lo flojo | NICHO §2.3, §7 regla 7; MOTOR 9b.2 (3) | [investigación] media; [hipótesis] el umbral de redondeo |
| 7 | **Antes del prompt, la espina en ocho frases;** si entre dos golpes solo cabe «y luego», se reescribe. Se escribe primero el final | OFICIO §8.6 (1 y 2) | [oficio] alta y media |
| 8 | **La voz da el dato; la imagen da la causa y el efecto.** Ninguna línea repite lo que el plano muestra. La palabra enfatizada es la equivalencia, no la cifra | OFICIO §2.2, §8.6 (3); NICHO §6 | [oficio] media; [hipótesis] el énfasis |
| 9 | **Cada plano del prompt es una frase simple con sujeto y verbo;** si necesita dos, son dos planos | OFICIO §8.6 (4) | [oficio] alta |
| 10 | **Las líneas no tienen todas la misma forma.** El largo, la puntuación y el lugar de la palabra clave cambian con la emoción del tramo, según la ficha del banco de voz | VOZ §4 (lectura 1), §5.3; DIAG c2) | [hipótesis] |
| 11 | **La receta lleva la partitura:** por tramo, emoción, intensidad, ritmo y golpes por 10 s; cada línea hereda el id de voz de su tramo. El validador debería exigirla | OFICIO §8.6 (5); VOZ §5.4 | propuesta, no hecha |
| 12 | **Se descartan las primeras ideas obvias y la versión larga:** se busca la más económica | OFICIO §8.6 (6) | [oficio] media |

**(c) Qué entrega nueva firma y contra qué medida.** El guion con la columna «qué dice la voz» llena en todas las
paradas; la hoja de hechos con cada equivalencia, su cuenta y sus dos fuentes; y la receta con la partitura dentro.
Comprobaciones: ninguna parada sin línea; ninguna cifra sin equivalencia; silencio de voz previsto por tramo dentro del
tope de la orden (se estima en papel con las palabras de cada línea y la velocidad de habla del canal); y el cruce con la
orden en PASA. El campo de emoción de voz por línea y la exigencia del validador son propuestas: hoy no existen.

**(d) Qué lee antes de trabajar.** MOTOR 9b.2. NICHO §2, §3, §4.1 y §7. OFICIO §2.2, §2.4 y §8.6. VOZ §4 (lectura para
el canal) y §5.3. EMO-06 §8. `manual/16_bancos_de_emocion.md`: banco de voz, la parte de «cómo se escribe la línea»
(sección por confirmar). La partitura del video.

**(e) Texto propuesto.** Para `.claude/agents/director-de-prompts.md` y, como pasos, para
`metodo/1_generador_de_prompts.md` (lo incorpora el Generador de prompts):

```text
## Guion y receta contra la partitura (propuesta del Motor, 2026-12-06)

No escribes el prompt sin `02_prompt/partitura_emocional.md` firmada por el director creativo. Si falta, la pides.
Cada parada lleva línea de voz. «Sin cifra dicha» significa que la voz dice la comparación, la pregunta o la
consecuencia, no que calla. Ninguna cifra va sola: cada número va con su equivalencia en la misma frase, en
segunda persona y con un referente que cualquier espectador conoce; dices la dimensión y usas «unos» o «casi».
La cuenta y las dos fuentes van en la hoja de hechos; sin cuenta comprobada, la equivalencia no sale.
Escribes primero el final. Unes los golpes con «por eso», nunca con «y luego». La voz da el dato; la imagen, la
causa y el efecto. Cada plano es una frase con sujeto y verbo.
Las líneas cambian de forma con la emoción del tramo, según la ficha del banco de voz (manual 16).
La receta lleva la partitura: por tramo, emoción, intensidad, ritmo, golpes por 10 s e id de voz.
Compruebas en papel que ningún tramo deje más silencio de voz que el tope de la orden.
```

**(f) Ejercicio sin costo.** Reescribir en papel el tramo mudo del piloto (de la Tierra a Júpiter, 13,2 s): una línea de
voz por parada, cada una con su equivalencia en segunda persona. **Las cifras no se inventan:** donde haga falta un
número, se escribe «[cifra y cuenta: pendiente del Investigador]». **Aprendió si** ninguna parada queda sin voz, ninguna
línea repite lo que se ve, las líneas no tienen todas la misma forma, cada equivalencia dice su dimensión, y el silencio
previsto del tramo queda dentro del tope.

### 2.7 Director de fotografía

**(a) Qué hacía y qué fallo le toca.** Traduce la emoción de cada toma en plano, ángulo, movimiento, luz y color, y
decide el color con intención (2 neutros + 1 acento). **Ninguna queja del dueño apunta a la imagen:** aprobó la línea
gráfica del piloto y pidió mantenerla. Lo que le falta no es calidad sino curva: la cámara y la luz no cambian con la
intensidad del tramo. Su capacitación consiste en variar **dentro** de la línea aprobada, no en cambiarla.

**(b) Qué debe saber ahora.**

| # | Regla | Fuente | Respaldo |
|---|---|---|---|
| 1 | **La emoción se decide en la puesta en cámara, no solo en el dibujo:** el comportamiento de la cámara y la composición transmiten el estado del personaje | OFICIO §2.7 | [oficio] alta |
| 2 | **Acercarse amplifica una emoción que la pose ya muestra; no la crea.** Con palitos, lo que se acerca es la pose, y tiene que estar ya cargada | EMO-06 §5.1, §12 (9) | [investigación] alta; [hipótesis] en palitos |
| 3 | **A la altura de los ojos para confianza y ternura;** el contrapicado se reserva para triunfo o amenaza. En un muñeco plano el contrapicado apenas se distingue | EMO-06 §5.1, §5.2 | [investigación] media |
| 4 | **En vertical, el plano se decide por la altura del sujeto en pantalla,** no por el nombre del plano | EMO-06 §5.2 | [hipótesis] |
| 5 | **Plano abierto y claro para la acción:** se ve quién golpea, a quién y desde dónde. El plano cerrado y el corte rápido esconden | OFICIO §5 | [oficio] alta y media |
| 6 | **El punto de interés queda en la misma zona del cuadro plano tras plano,** para que el ojo no lo busque | OFICIO §6.2; EMO-06 §5.1 | [oficio] media; [investigación] alta |
| 7 | **Primero claro u oscuro y cuánta saturación; el tono va después.** Brillo y saturación pesan más que el tono para agrado y activación | EMO-06 §6, §12 (10) | [investigación] media (resumen) |
| 8 | **El tono es identidad y no se toca por tramo;** contraste y saturación son el control de intensidad. Se mantiene la paleta del canal y el acento | EMO-06 §6; `manual/13` | [hipótesis] |
| 9 | **Oscurecer destaca si se usa una vez:** la animación se mantiene más clara y constante que otros géneros | EMO-06 §6 | [investigación] alta |
| 10 | **Economía de mirada:** lo que no importa se apaga; el acento se reserva para un solo objeto | OFICIO §4 (punto 6) | lectura propia; [hipótesis] |

**(c) Qué entrega nueva firma y contra qué medida.** Por tramo de la partitura: tamaño del sujeto (altura del personaje
÷ altura del cuadro), ángulo, y tres números de luz y color (luminosidad media, saturación media, proporción de acento).
Firma contra las medidas de color por segundo que ya da `revisar_color.py` y el tamaño del sujeto medido (EMO-06 §11, M6
a M8). Se compara con la paleta declarada y entre tramos, no contra un ideal.

**(d) Qué lee antes de trabajar.** EMO-06 §5, §6, §9 y §10. OFICIO §2.7, §2.8, §5 y §6.2. `manual/13_color_con_intencion.md`
(sigue mandando). `manual/15_manual_de_emociones.md`: el punto de imagen, cámara y color de cada emoción (sección por confirmar).

**(e) Texto propuesto para la definición del agente** (`.claude/agents/director-de-fotografia.md`):

```text
## Cámara y luz contra la partitura (propuesta del Motor, 2026-12-06)

Lees `02_prompt/partitura_emocional.md` y das, por tramo: tamaño del sujeto (alto del personaje sobre alto del
cuadro), ángulo, luminosidad media, saturación media y proporción de acento.
La línea gráfica aprobada por el dueño se mantiene: varías dentro de ella. El tono es identidad y no cambia por
tramo; la intensidad la das con contraste y saturación, y primero decides claro u oscuro.
Solo te acercas a una pose que ya dice algo. A los ojos para confianza y ternura; contrapicado solo en triunfo o
amenaza. La acción va en plano abierto y claro, con el punto de interés en la misma zona plano tras plano.
Firmas contra la partitura con las medidas de color y de tamaño por tramo: si la intensidad sube y tu imagen no
cambia, lo dices.
```

**(f) Ejercicio sin costo.** Correr `revisar_color.py --por-segundo` sobre el render del piloto (gratis) y poner la
curva de luminosidad y saturación al lado de la intensidad de la partitura nueva (ejercicio 2.1). **Aprendió si** puede
señalar en qué tramos la intensidad pedida sube y la imagen no cambia, y propone el cambio sin tocar la paleta ni el acento.

### 2.8 Supervisor de continuidad

**(a) Qué hacía y qué fallo le toca.** Revisa personaje, dirección y reglas del canal, toma por toma; ya comprueba que
la emoción se lea sin sonido en el primer segundo de cada toma. Fallo del piloto que le toca, igual que a las otras
cuatro firmas: vieron la imagen quieta y pasó, porque ningún control medía cuánto tiempo está quieta y no había curva
contra la cual comparar (DIAG a). Revisaba cada toma; nadie revisaba el recorrido.

**(b) Qué debe saber ahora.**

| # | Regla | Fuente | Respaldo |
|---|---|---|---|
| 1 | **Continuidad emocional es que la pieza siga la partitura de punta a punta:** una emoción por tramo y la intensidad con la forma escrita | OFICIO §10 | [hipótesis] |
| 2 | **Prueba del silencio:** cada tramo con personaje se ve sin audio; si la emoción no se puede nombrar, se devuelve | GESTO §9.3 (1) | [hipótesis] |
| 3 | **Cara, cuerpo y voz dicen lo mismo,** salvo subtexto escrito en el guion | GESTO §8.5, §9.3 (6) | [oficio]; [investigación] alta en niños |
| 4 | **El conjunto, no la toma:** dos ráfagas no suenan ni se ven iguales; todas las líneas de voz no miden igual | OFICIO §8.5 (3); VOZ §3.3 | [oficio] alta; [hipótesis] |
| 5 | **Cada personaje se mueve y suena como él mismo en toda la pieza:** su cadencia, su gesto propio, su sonido; Tin no invade el registro de voz de Tan | OFICIO §3 («atractivo»); GESTO §9.3 (10); VOZ §6 | [hipótesis] |
| 6 | **Cada material suena siempre igual** dentro del video y entre videos | MÚSICA §4.5 | [hipótesis] |
| 7 | **Lo que debe sentirse fuerte va pegado al tramo más intenso;** un pico sin pausa antes o sin aire después se marca | EMO-01 §3.1; EMO-06 §12 (5) | [investigación] media |
| 8 | **Ningún gesto vetado para los países del público** | GESTO §4.3 | [investigación] media + [hipótesis] |
| 9 | **El cierre cae del lado correcto:** pequeños pero parte de algo; ninguna emoción desagradable queda sin pago | NICHO §1.3; EMO-05 C.1 | [hipótesis] |
| 10 | **Lo que una medida no puede ver, lo decide una persona;** lo que se marque dos veces y un programa pueda ver, pasa al control previo | EMO-06 §12 (regla final) | regla del método |

**(c) Qué entrega nueva firma y contra qué medida.** Una tabla más en su revisión: tramo · emoción de la partitura ·
emoción que se lee sin sonido · coincide (sí o no) · qué la contradice. Firma «continuidad emocional» solo si todos los
tramos coinciden o la diferencia está justificada. Lee la partitura medida cuando exista; mientras tanto, las hojas de
contacto y las medidas que entregue cada oficio.

**(d) Qué lee antes de trabajar.** OFICIO §10. GESTO §4.3, §8.5 y §9.2. EMO-01 §3 y §5.1. EMO-06 §9 y §12.
`manual/15_manual_de_emociones.md`: la ficha de cada emoción de la partitura, en especial «con qué se confunde»
(sección por confirmar).

**(e) Texto propuesto para la definición del agente** (`.claude/agents/supervisor-de-continuidad.md`):

```text
## Continuidad emocional (propuesta del Motor, 2026-12-06)

Además de la tabla por toma, revisas el recorrido: comparas la pieza con `02_prompt/partitura_emocional.md` tramo
por tramo. Sin partitura firmada no revisas: lo devuelves al jefe de producción.
Por cada tramo anotas la emoción que se lee sin sonido y si coincide con la escrita. Marcas: cara, cuerpo y voz
que se contradicen sin subtexto en el guion; dos ráfagas iguales; un pico sin pausa antes o sin aire después; un
personaje que deja de moverse o de sonar como él; un gesto vetado para el público del canal; una emoción
desagradable sin pago; un cierre que deja al espectador en «no sos nada».
Miras el conjunto, no solo cada toma. Lo que marques dos veces y un programa pueda ver, pides que entre al
control previo. Tu firma dice que la pieza sigue la partitura, no que emociona: eso lo dirá la medición.
```

**(f) Ejercicio sin costo.** Ver las hojas de contacto del piloto sin audio y escribir, tramo por tramo, la emoción que
se lee; después compararla con la partitura al revés del analista (ejercicio 2.2). **Aprendió si** detecta por su cuenta
los tramos en que los tres personajes están idénticos y no se lee ninguna emoción, y si distingue «toma correcta» de
«recorrido plano».

### 2.9 Jefe de producción

**(a) Qué hacía y qué fallo le toca.** Elige ruta y herramienta, cotiza, lleva costos y hace cumplir el control de
entrada y el control previo. Fallo del piloto que le toca: el paquete entró a producción sin curva y sin voz oída, y se
pidieron las cinco firmas sobre una pieza que ningún control podía marcar como plana. Costo de las firmas del v1, en
tokens: 116 k continuidad, 264 k animación, fotografía y edición, 104 k sonido (DIAG d).

**(b) Qué debe saber ahora.**

| # | Regla | Fuente | Respaldo |
|---|---|---|---|
| 1 | **Sin partitura firmada no se produce:** ni voz, ni animación, ni render | OFICIO §8.1 (5), §9 | [hipótesis] como puerta |
| 2 | **La voz va antes del render,** porque el largo de cada línea fija los tiempos; y se oye antes de firmar | DIAG c); MOTOR 9b.2 (5) | regla propuesta; sin probar |
| 3 | **Primero se construye lo que el banco no tiene** (segunda pose de espera, vuelo con movimiento): es método y banco, no solo este video | DIAG d) | medida propia |
| 4 | **Todo fallo que un programa pueda ver se vuelve control antes de corregir la pieza,** con el piloto como caso fallido: imagen quieta, golpes por 10 s, tope de silencio de voz | DIAG d); `metodo/2`, sección 0d | regla ya vigente |
| 5 | **La preparación es el presupuesto:** lo barato es corregir en la partitura; lo caro, en el render. Un render largo tarda 60 a 80 min para 60–84 s de video | OFICIO §5; DIAG d) | [oficio] alta; medida propia |
| 6 | **Ninguna generación de voz de pago hasta que el banco defina cómo debe sonar;** cambiar de motor es instalar o gastar y lo decide el dueño con la cotización | `REGLAS_CEREBRO.md` 2026-12-06; MOTOR 9b.2 (5) | regla del dueño |
| 7 | **Firmas por molde:** una pieza armada solo con partes del banco ya firmadas no vuelve a pedir las cinco firmas; escena o pose nueva, sí | `metodo/2`, paso A9b | regla ya vigente |
| 8 | **Nada entra al banco de sonido sin licencia con prueba y fecha;** lo que impida monetizar o inscribirse a un premio se marca en la ficha | MÚSICA §7.6 | [investigación] alta (políticas leídas) |
| 9 | **El costo de firmar contra partitura se anota por oficio en `consumo.md` desde el primer video:** hoy no se sabe cuánto es | sección 4 de este capítulo | sin medir |

**(c) Qué entrega nueva firma y contra qué medida.** En el control de entrada, tres líneas nuevas: partitura firmada
(sí o no), todas las paradas con voz (sí o no), piezas del banco que la partitura pide y no existen (lista). Y en
`consumo.md`, los tokens de cada firma contra partitura. Medida: que la primera pieza con partitura llegue a firmas con
menos vueltas de corrección que el piloto; no hay cifra objetivo todavía.

**(d) Qué lee antes de trabajar.** DIAG d). MOTOR 9b.2. `metodo/2_produccion_audiovisual.md`, secciones 0d y 2. OFICIO §5
(«la preparación es el presupuesto») y §9. MÚSICA §7. `manual/16_bancos_de_emocion.md`: el inventario de lo que existe
y lo que falta en cada banco (sección por confirmar).

**(e) Texto propuesto para la definición del agente** (`.claude/agents/jefe-de-produccion.md`) y, como pasos, para
`metodo/2_produccion_audiovisual.md` (lo incorpora Producción audiovisual):

```text
## La partitura es puerta de entrada (propuesta del Motor, 2026-12-06)

No abres producción sin `02_prompt/partitura_emocional.md` firmada por el director creativo. En el control de
entrada anotas: partitura firmada, todas las paradas con línea de voz, y qué piezas pide la partitura que el banco
no tiene (poses, expresiones, voces, sonidos). Lo que falta se construye o se pide antes de animar.
La voz va antes del render y la oye una persona antes de pedir firmas. No autorizas voz de pago sin ficha del
banco y sin el sí del dueño.
Todo fallo de emoción que un programa pueda ver (imagen quieta, pocos golpes, silencio largo) se vuelve control
con su caso fallido antes de corregir la pieza.
Anotas en `consumo.md` los tokens de cada firma contra partitura: ese costo no está medido y hace falta para
decidir qué firmas pasan a ser por molde.
```

**(f) Ejercicio sin costo.** Tomar el paquete del piloto tal como entró a producción y pasarlo en papel por el control
de entrada nuevo. **Aprendió si** el control lo detiene por tres motivos al menos (sin partitura, paradas sin voz, una
sola pose de espera en el banco) y si puede decir cuál de las vueltas del v1 habría evitado cada uno.

### 2.10 Creador de personajes (otra conversación)

**(a) Qué hacía y qué fallo le toca.** Monta cada personaje con su hoja y su ficha. Para Tin y Tan existen 8 expresiones
y 9 poses; las 8 expresiones son agradables o neutras, y tres de las nueve poses son simétricas a izquierda y derecha
(GESTO §8.3). Fallo del piloto que le toca: el banco tenía una sola pose de espera por personaje y el vuelo era una pose
fija; con ese vocabulario, animación no podía llenar los respiros (DIAG a).

**(b) Qué debe saber ahora.**

| # | Regla | Fuente | Respaldo |
|---|---|---|---|
| 1 | **Cada personaje tiene su hoja completa:** las emociones del catálogo que le tocan, con intensidades y con 2 o 3 variantes de pose por emoción, aprobada antes de producir. Pocas emociones tienen un único patrón corporal | GESTO §3.3, §8.1, §9.3 (9) | [investigación] alta; [hipótesis] la hoja |
| 2 | **Faltan todas las expresiones desagradables y casi todas las sociales** con nombre propio (tristeza, miedo, enojo, confusión, alivio, ternura…) | GESTO §8.3 | inventario propio |
| 3 | **Faltan los mandos que más emoción cargan:** curva de la columna, hombros, ladeo y avance de cabeza. Sin ellos no salen bien tristeza, alivio, orgullo ni aburrimiento | GESTO §6.1, §8.2 | [oficio] alta como reseña |
| 4 | **Pose de espera con vida y vuelo con movimiento:** segunda pose de espera por personaje como mínimo | DIAG d) (1) | medida propia |
| 5 | **Emoción = preajuste de mandos + intensidad 1–5 + transición de entrada,** con transiciones con nombre; el guion escribe la emoción y el motor resuelve | GESTO §8.1, §8.4 | [hipótesis] |
| 6 | **La intensidad no siempre es «más»:** la tristeza sube con más lentitud y más hundimiento, no con más amplitud | GESTO §8.4 | [investigación] media-alta |
| 7 | **Las emociones sociales necesitan al otro en cuadro:** hoja de reacciones a dúo y de distancias entre los dos | GESTO §6.1, §8.3 | [hipótesis] |
| 8 | **Cada personaje tiene su manera propia de unas pocas emociones** y, si puede, uno o dos sonidos propios | GESTO §9.3 (10); MÚSICA §4.6 | [hipótesis] |
| 9 | **Ningún gesto convencional sin pasar por la tabla de países;** la cara nunca carga sola la emoción: el cuerpo la repite | GESTO §2.3, §4.3 | [investigación] media |
| 10 | **Infantil:** las hojas de emociones de Tiky y Lumi no constan como variación aprobada y sus prompts chocan con las fichas; para 1 a 3 años, pocas emociones claras | GESTO §6.2, §8.3 | inventario propio; [investigación] alta para la edad |

**(c) Qué entrega nueva firma y contra qué medida.** El banco de expresión y pose de cada personaje, con nombre estable
por pieza, que es lo que animación cita en la partitura. Medida: inventario contra el catálogo de emociones (cuántas de
las que le tocan tiene, en cuántas intensidades y variantes) y los controles de silueta y de simetría (GESTO §8.5; no existen).

**(d) Qué lee antes de trabajar.** GESTO §3, §6, la tabla maestra (§7), §8 y §9.3. `manual/16_bancos_de_emocion.md`:
banco de expresión y pose (sección por confirmar). `manual/15_manual_de_emociones.md`: el punto de cuerpo y cara de cada ficha.

**(e) Texto propuesto** (para `metodo/3_creador_de_personajes.md` y `plantillas/hoja_de_personaje.md`; lo incorpora la
conversación del Creador de personajes):

```text
## Banco de expresiones y poses por emoción (propuesta del Motor, 2026-12-06)

Un personaje no queda terminado sin su banco de emoción: por cada emoción del catálogo que le toca (manual 15),
expresión, 2 o 3 variantes de pose de cuerpo entero e intensidades, con nombre estable.
Como mínimo: dos poses de espera con vida, una de desplazamiento con movimiento, y las emociones desagradables y
sociales que el formato use. La cara nunca carga sola la emoción: la pose dice lo mismo.
Cada personaje tiene su manera propia de sus emociones principales. Las emociones sociales se entregan a dúo.
Ningún gesto convencional entra sin pasar por la tabla de países. Las poses simétricas se marcan «a propósito».
Lo que falte para un video se pide por `plantillas/pedido_de_personaje.md` y bloquea la animación de ese tramo.
```

**(f) Ejercicio sin costo.** Con la partitura nueva de los primeros 60 s (ejercicio 2.1), listar qué expresión y qué
pose pide cada tramo y marcar «existe», «se adapta» o «no existe» en el banco actual. **Aprendió si** el inventario
coincide con lo que GESTO §8.3 ya encontró y si ordena lo que falta por cuántos tramos lo necesitan.

### 2.11 Infantil y anuncios: quién veta y dónde cambia la regla

**(a) Qué hacen hoy.** En series infantiles el orden es pedagoga → guionista → psicóloga → prompts; la psicóloga da el
veredicto y la guionista escribe con preguntas, pausas y repetición. El piloto no era infantil: aquí no hay fallo que
atribuir. Este módulo existe para que la partitura, pensada para acción de adultos, **no entre a infantil tal cual**.

**(b) Qué deben saber la psicóloga y la guionista.**

| # | Regla | Fuente | Respaldo |
|---|---|---|---|
| 1 | **Para 1 a 3 años la última palabra es la guía:** solo contento, triste, enojado y asustado, nombradas y acompañadas hasta que pasan | EMO-05 A.8; `infantil/guia_1_a_3.md` | norma del estudio |
| 2 | **Nunca se asusta al espectador.** El miedo, si aparece, es del personaje, leve, nombrado y acompañado | EMO-05 A.8 | [investigación] + guía |
| 3 | **Sin ráfagas, sin sobresalto, sin golpe de sonido ni acercamiento brusco.** La regla de planos largos es prudencia del estudio, no un hallazgo, y se mantiene | EMO-05 A.8, A.9 (5); EMO-06 §3.4 | decisión del estudio |
| 4 | **La curiosidad se responde en el mismo episodio;** nada de cierre en suspenso | EMO-05 A.8 | guía |
| 5 | **Sorpresa anunciada y lenta; anticipación por rutina y pausa,** no por subida de sonido | EMO-05 A.8 | guía |
| 6 | **Cara, cuerpo y voz diciendo lo mismo, siempre.** De 3 a 5 años el cuerpo ya sirve para reconocer emociones y la voz sola no basta | GESTO §6.2 | [investigación] alta |
| 7 | **Lo lento es la permanencia de la expresión, no la transición** | GESTO §6.2 (3) | [hipótesis]; sin estudio para 1 a 3 años |
| 8 | **La intensidad tiene techo:** en 1 a 3 años bastan dos niveles (suave y claro) | GESTO §8.3 | [hipótesis] |
| 9 | **Nunca un pedido pegado a un susto;** en infantil no se pide suscripción ni «me gusta» | EMO-01 §5.1; definición del comercial | [investigación] media; regla vigente |

**(c) Qué entregan y contra qué medida.** La guionista escribe el guion contra la partitura **ya recortada** por la
guía; la psicóloga da veredicto fila por fila sobre las que tocan al niño y puede vetar cualquiera. Medida: la guía,
no la retención. Los seis puntos que EMO-05 A.9 le lleva a la psicóloga quedan como preguntas suyas, sin responder aquí.

**(d) Qué leen.** EMO-05 parte A completa, sobre todo A.8 y A.9. GESTO §6.2. `infantil/guia_1_a_3.md` (manda).
`manual/15_manual_de_emociones.md`: en cada ficha, el punto de infantil (sección por confirmar).

**(e) Texto propuesto** (para `.claude/agents/psicologa-infantil.md` y `.claude/agents/guionista-interactivo.md`):

```text
## Partitura emocional en infantil (propuesta del Motor, 2026-12-06)

En series infantiles la partitura emocional pasa primero por la guía de 1 a 3 años: solo las emociones que la
guía permite, nombradas y acompañadas; sin ráfagas, sin sobresalto, sin suspenso que quede abierto.
Psicóloga: das veredicto fila por fila sobre lo que toca al niño; tu veto vale sobre cualquier regla del manual 17.
Guionista: escribes contra la partitura ya aprobada; cara, cuerpo y voz dicen lo mismo en cada plano, y la
expresión se sostiene.
Ningún objetivo comercial ni de retención pasa por encima de la guía.
```

**(f) Ejercicio sin costo.** Tomar el ejemplo llenado de OFICIO §10 (un video de acción de 60 s) y marcar qué filas se
vetarían para 1 a 3 años y por qué. **Aprendieron si** vetan las dos ráfagas, la pausa de suspenso y el pico de
intensidad 5, y dejan en pie solo lo que la guía permite, reescrito.

**Anuncios (director creativo y comercial).** Tres cosas cambian (EMO-05 parte B; toda la tabla por duración es
[hipótesis] apoyada en esas fuentes): (1) cuántas emociones caben depende de la duración: una en 6 s, dos en 15 s, tres
en 30 s, arco completo en 60 s o más; (2) la marca va **dentro** del pico, no antes ni después: el momento de mayor
emoción no se puede contar sin nombrarla; cuánto cartel lleva depende del objetivo; (3) el humor mejora la receptividad
pero no el recuerdo de marca, salvo que la marca sea el centro del chiste. Miedo y culpa como presión quedan fuera. La
partitura de un anuncio añade una columna: dónde está la marca en cada tramo.

---

## 3. Orden de capacitación, dependencias y a quién pertenece cada cosa

### 3.1 Qué va primero para producir un segundo video

| Paso | Qué | Quién | Depende de | Bloquea |
|---|---|---|---|---|
| 0 | Estudios y bancos de arranque (manual 15 y 16, plantilla de partitura) | Motor | — | Todo |
| 1 | **Medir las referencias:** golpes por 10 s y segundos por tramo. Sin esa medida la orden no se emite (MOTOR 9b.2) | Motor y analista (módulo 2.2) | Que el dueño decida si se descargan los videos a estudiar; mientras tanto, solo lo que ya se midió antes | La orden |
| 2 | **Orden con curva, pregunta abierta, dato palpable y topes** | Motor | Paso 1 | La partitura |
| 3 | **Partitura emocional** | Director creativo (módulo 2.1) | Paso 2 | Guion, voz, animación |
| 4 | **Guion y receta** con voz en cada parada y equivalencias con su cuenta | Director de prompts / Generador (2.6) | Paso 3; hoja de hechos | Voz |
| 5 | **Voz:** medidor validado, neutro de cada personaje, fichas del banco probadas con el motor local, escucha de una persona | Sonido (2.5) | Paso 4. Nada cuesta créditos hasta la escucha (VOZ §5.5) | Render (el largo de la línea fija los tiempos) |
| 6 | **Banco de poses:** segunda pose de espera, vuelo con movimiento, expresiones que pida la partitura | Creador de personajes (2.10) | Paso 3 (para saber qué se pide) | Animación |
| 7 | **Controles nuevos** con el piloto como caso fallido: imagen quieta, golpes por 10 s, tope de silencio de voz | Producción | DIAG d) | Render largo |
| 8 | **Animación, fotografía, sonido y edición** contra la partitura | Módulos 2.3, 2.7, 2.5, 2.4 | Pasos 3 a 7 | Firmas |
| 9 | **Firmas contra la partitura** y continuidad emocional | Los cinco oficios; continuidad (2.8); jefe (2.9) | Paso 8 | Presentación |
| 10 | **Medición:** curva real sobre la partitura | Analista y director creativo | Publicación (la hace el Manager de redes) | La siguiente orden |

**Orden de capacitación que sale de ahí:** primero director creativo y analista (sin partitura y sin medida no hay
contra qué firmar); después director de prompts y sonido (guion y voz van antes del render); en paralelo, el Creador de
personajes; después animación, edición y fotografía; al final continuidad y jefe de producción, que hacen cumplir lo
anterior. Infantil va aparte y solo cuando haya un episodio en cola.

**Los ejercicios (f) son el primer paso real y no cuestan nada:** se hacen todos sobre el piloto existente, en el orden
de arriba, y cada uno usa el resultado del anterior (la partitura del 2.1 alimenta los de 2.3 a 2.10).

### 3.2 A quién pertenece cada cosa

**El Motor propone; cada dueño de oficio lo incorpora.** Este capítulo no cambia ninguna definición ni ningún método.

| Qué | Dónde vive | Quién decide incorporarlo |
|---|---|---|
| Definiciones de los agentes de producción (director creativo, analista, animación, fotografía, sonido, edición, continuidad, jefe) y el método 2 | `.claude/agents/`, `metodo/2_produccion_audiovisual.md` | Conversación de **Producción audiovisual** |
| Método 1, plantilla del prompt, receta y validador | `metodo/1_generador_de_prompts.md`, `plantillas/` | Conversación del **Generador de prompts** (el agente `director-de-prompts` trabaja con ese método) |
| Hojas de personaje, bancos de expresión y pose, método 3 | `metodo/3_creador_de_personajes.md`, `personajes/` | Conversación del **Creador de personajes** |
| Guía infantil, veredicto y guion infantil | `infantil/guia_1_a_3.md` y sus agentes | La psicóloga y la pedagoga; la guía manda |
| Curva pedida, dato palpable, topes, estudios, manual 15 a 17 y plantilla de partitura | `MOTOR_DE_CONTENIDO.md`, `estudios/`, `manual/` | **Motor de contenido** |
| Descargar videos ajenos para medirlos, gastar créditos, instalar herramientas, cambiar de motor de voz | — | **El dueño** |
| Publicar | — | Manager de redes, con su método |

---

## 4. Cómo queda esto para producción en serie

| Se hace una sola vez | Se repite por video | Se repite solo cuando cambia algo |
|---|---|---|
| Capacitación de cada oficio (este capítulo y sus ejercicios) | La partitura emocional | Firmas completas de los cinco oficios: solo con escena, pose o molde nuevos |
| Banco de voz: neutro por personaje y fichas por emoción | El guion con voz en cada parada y equivalencias con su cuenta | Escucha humana de la voz: una vez por molde de voz, no por video |
| Banco de expresión y pose por personaje | La medida de la pieza contra su partitura | Calibración de cortes: cada vez que haya líneas o piezas aprobadas y rechazadas nuevas |
| Banco de música por capas y de efectos, con licencia | La curva de retención sobre la partitura, tras publicar | Medida de referencias: cuando se sume un canal o un formato |
| Controles automáticos (imagen quieta, golpes por 10 s, silencio de voz) con su caso fallido | Los controles, que corren solos | Fichas del manual 15: cuando una medición contradiga una |
| Medidor de voz validado; programa de partitura medida (no escrito) | El cruce de la orden con la receta | — |

**Lo que no se sabe, dicho sin adornos:**

- **Costo en tokens de las firmas contra partitura: sin medir.** La única referencia es el v1, firmado sin partitura:
  116 k continuidad, 264 k animación, fotografía y edición, 104 k sonido; una versión 2 con escenas y poses nuevas se
  estimó en 300 a 480 k, y cada vuelta corta de corrección en ≈ 35 k (DIAG d). No se sabe si firmar contra partitura
  sube ese costo (hay una tabla más que leer) o lo baja (menos vueltas). Se sabrá anotándolo en el primer video.
- **Costo de escribir la partitura:** sin medir. Tampoco el de la partitura al revés de una referencia.
- **Cuánto de la firma se puede pasar a programa:** depende de `partitura_medida.py`, que no está escrito, y de cortes
  que no están calibrados. Mientras tanto el programa solo informa.
- **Si el motor de voz local alcanza para el banco:** sin probar (VOZ §5.5, paso 3). Si no alcanza, hay costo en
  créditos o en una cuenta nueva, que decide el dueño.
- **Riesgo de la producción en serie:** YouTube no monetiza lo producido en masa con plantilla; sí admite repetir
  formato si cada video tiene historia propia (MÚSICA §7.5). El banco reutiliza materiales, no videos: la partitura por
  video es lo que hace que cada uno tenga su propia historia. Es lectura del equipo sobre la política leída ese día.
- **Tiempo de máquina:** un render largo, 60 a 80 min para 60–84 s de video (DIAG d). La partitura busca que haya uno solo.

---

## 5. Lo que es hipótesis sin probar

1. **Que la partitura emocional mejore algo.** Es la apuesta central; ninguna pieza se hizo todavía con ella.
2. **Las reglas de llenado** (una emoción por tramo, máximo dos tramos en 5, pausa antes y aire después de cada 5, cierre
   no menor de 3): OFICIO §10.
3. **La regla de ritmo** («se acelera cuando ya entendió; se frena cuando tiene que entender»): ninguna fuente la da hecha.
4. **Los valores de golpes por 10 s** del ejemplo y cualquier objetivo: las referencias no están medidas. Lo único medido
   es el piloto (1,5) y se sabe que es poco, no cuánto es suficiente.
5. **El tope de 1,5 s de silencio de voz.** Punto de partida de MOTOR 9b.2.
6. **Dos caídas y dos subidas en 80 s;** que la pregunta de apuesta retenga y no se sienta a truco; que el cierre cálido
   se comparta más que el de vértigo (NICHO §8).
7. **Que la equivalencia en segunda persona mueva la retención** en un video corto. El mecanismo tiene respaldo alto en
   texto; en video de 80 s, ninguno.
8. **Dato o pico, no los dos;** y cuántos elementos nuevos caben por tramo (EMO-06 §8.2).
9. **Toda traducción de los principios de animación a un muñeco de palitos** y todos los desfases en fotogramas (ojos,
   cabeza, cuerpo; gesto antes de la palabra): OFICIO §3; GESTO §4.2 y §5.2.
10. **Todos los cortes de todas las medidas** (voz, sonido, imagen, actuación). Ninguno está validado; se calibran con
    piezas aprobadas y rechazadas y con la retención propia.
11. **Que mover las medidas de una voz sintética produzca la emoción buscada.** Casi toda la evidencia es de actores
    humanos. Asombro y sorpresa no tienen receta acústica en lo leído.
12. **Que el motor de voz local pueda con el banco;** el efecto de su marca de acento no está documentado ni probado.
13. **El emparejamiento entre las emociones del canal y las categorías de la literatura,** y las filas extrapoladas de
    la tabla de música (humor, asombro, ternura, esperanza, curiosidad).
14. **Las emociones atribuidas a los videos atípicos:** nadie los vio; salen de títulos, cifras y comentarios. El corte
    de 3× la mediana también es hipótesis.
15. **Que los ejercicios (f) demuestren que un agente «aprendió».** Comprueban que aplica la regla sobre un caso
    conocido; no que la aplicará bien en un video nuevo. Eso lo dirá la primera pieza producida con partitura.
16. **Que la curva de retención sirva para juzgar la partitura.** Dice dónde pasó algo, no qué se sintió; para saber
    qué, hay que preguntarle a personas (EMO-01 §4).
17. **La estructura de anuncios por duración y «la marca dentro del pico»** (EMO-05 B.2 y B.3): las fuentes no coinciden.
18. **En infantil,** cuánto tiempo debe sostenerse una expresión para un niño de 1 a 3 años: sin estudio leído.

## 6. Huecos de este capítulo

- **Secciones exactas de `manual/15` y `manual/16`:** se escribieron a la vez; aquí se citan por contenido. Hay que
  reemplazar cada «sección por confirmar» cuando sus índices estén cerrados, y comprobar que los ids del banco de voz que
  usa el estudio de voz (`V-…`) coinciden con los del manual 16.
- **Dónde vive la partitura:** aquí va en `02_prompt/partitura_emocional.md`; el estudio de música (§9.2) la ubica en
  `02_prompt/perfil_emocional.md` y dice que las columnas de sonido las llena el diseñador de sonido antes de animar.
  Este capítulo toma lo segundo (2.5) y deja el nombre de archivo a quien cierre la plantilla.
- **El catálogo de emociones** aparece con 38 entradas en el marco (EMO-01) y como «≈ 36» en otros estudios: los ids
  E01–E38 del manual 15 mandan.
- **El oficio del sonido** es el peor documentado: ninguna fuente de un diseñador de sonido de animación o de acción se
  pudo abrir (OFICIO §11, punto 13).
- **No se leyó el texto completo de cada definición de agente,** solo su descripción, sus secciones y lo que dicen de
  emoción y ritmo (la del director creativo, entera). Los textos de (e) pueden repetir algo que ya esté dicho con otras
  palabras; quien los incorpore debe fundirlos, no pegarlos encima.
- **Dos normas internas de separación entre voz y música no coinciden** (MÚSICA §5): hay que fijar una antes de que
  sonido firme contra ella.
