# Paquete de video largo por bloques, con Shorts que salen de él — plantilla 0.2

> La llena el Generador de prompts (`metodo/1_generador_de_prompts.md`). Formato del Motor: `MOTOR_DE_CONTENIDO.md`,
> sección 9e; estudio: `estudios/2026-12-05_peleas_robustas_y_largo_a_shorts.md`.
> **Estado: estructura preparada el 2026-12-05. Sin usar todavía.** No se escribe un paquete con ella hasta que pasen
> la prueba de 3 a 5 s y el piloto de 60 a 90 s de Producción, y el dueño los haya visto (condición Q5).
> Es la misma receta de Producción (`plantillas/receta_de_video.md`) con dos bloques más: `bloques` y `recortes`.
> El Generador llena todo menos `accion`; no dibuja, no renderiza y no publica.
> **0.2 (2026-12-08):** voz por guion entero con estilo por línea, dato palpable (3b) y lecturas de Studio al abrir.

## 0. Antes de empezar (si falta algo, se pide una vez y junto)

| Entrada | De quién | ¿Bloquea? |
|---|---|---|
| Estadísticas vigentes del canal (lectura diaria, `estadisticas/datos/`): las lecturas de Studio más nuevas, como mínimo la de 7 días del último video medido y la de 48 h del más reciente. Si contradicen la orden, vuelve al Motor antes de escribir (método 1, G1) | Generador | Sí |
| Partitura emocional con el estilo de voz de cada línea (`voz.estilo`) | Director creativo | Sí, para el guion de voz |
| Equivalencias en segunda persona con su cuenta y su fuente (anexo de la orden) | Motor | Sí, por cada cifra |
| Orden del Motor con hechos comprobados, lo que no se puede decir y filtro de políticas | Motor | Sí |
| Historia base de Tin y Tan, textual del dueño | Creador de personajes | Sí, para el guion |
| Biblia del universo y registro de pistas (privados) | Generador | Sí |
| Banco de jugadas firmadas y sus estados de entrada y salida | Producción | Sí, para marcar los cortes |
| Elenco y entornos con el color ya medido sobre cada entorno | Creador de personajes | Sí |

## 1. Brief del largo

- **Estadísticas en que se basa** (cifras, fecha y fuente): abre con las lecturas de Studio más nuevas y una fila
  «¿contradice la orden?» por cada supuesto de la orden. Se dice con todas las letras lo que **no** hay: mientras no
  exista un largo medido, «no hay dato propio de que este público mire minutos».
- **Objetivo comercial** con métrica, meta, plazo y línea base. Métricas del formato: vistas del largo que llegan desde
  Shorts, duración media vista del largo, suscriptores por recorte y costo por bloque.
- **Qué promete el largo en una frase** y en qué segundo se cumple (la guía oficial pide abrir con lo prometido en los
  primeros 5 a 10 s).
- **Decisiones del equipo**, cada una con su dato o su fuente.

## 2. Lo común (se escribe y se valida una vez)

Universo que sostiene la historia (sin revelar respuestas selladas) · elenco y objetos · entornos, uno por acto, con su
hoja y paleta · técnica de dibujo de cada acto y dónde está el portal entre ellos (A17) · voces · líneas fijas
(suscripción y cierre, texto exacto) · reglas de color medidas · seguridad (destellos, nada de sangre, caricatura) ·
subtítulos en español quemados, con su posición en 16:9 y en 9:16.

**El entorno no es decorado** (dueño, 2026-12-05: «un hook indirecto» y «ese tinte que no es solo cartoon… cierta
sensación que es real»). Por cada entorno el brief dice: por qué engancha (qué tiene que hace mirar antes de que pase
nada), cómo da sensación de real (lámina, foto o video de fondo, cuando el análisis lo decida; entonces es obligatoria),
el contraste de los personajes medido sobre ese fondo (≥ 3:1 donde actúan) y la fila de `licencias.md`.

**Producir o integrar** (motor, 9g; dueño, 2026-12-05: «…combinar elementos producidos con ya producidos […] integrar y
empalmar recursos de fuera y crear algo impresionante»). El brief lleva una fila por cada entorno y objeto:

| Pieza | Origen: se produce / se integra / del banco | Si se integra: fuente, autor y URL | Licencia (uso comercial y modificación) | Cómo se transforma | Crédito exigido en la descripción | Fila en `licencias.md` |
|---|---|---|---|---|---|---|
| […] | […] | […] | […] | […] | […] | sí / no |

- **Siempre se produce** lo que es identidad: personajes, jugadas, lápiz, tinta y tarjetas.
- **Se integra** lo que el espectador sabe cómo se ve de verdad (la Tierra, el espacio, un lugar real): con licencia
  que permita uso comercial y modificación, **transformado** (nunca solo en pantalla más de un instante: siempre con
  personajes, tinta o tarjeta encima) y con su crédito.
- `armar_prompt.py` comprueba que toda pieza «se integra» tenga licencia, crédito y fila en `licencias.md`; si falta
  una, el paquete no sale.
- El contraste de los personajes se mide sobre cada recurso integrado (≥ 3:1 donde actúan).

**La voz** (método 1, sección 2c; decisiones del dueño del 2026-12-08). Para Tin & Tan en inglés: **Tin = Puck · Tan =
Kore** (Gemini, nivel gratuito). El guion se escribe para pedirse **entero en un solo pedido**, los dos personajes
juntos; si no cabe, **por bloque**, nunca por frase. Cada línea lleva **un estilo en inglés de dos a cuatro palabras
tomado de la partitura** y dura **2 s o más** (unas nueve palabras o más, medida de Producción; hipótesis de arranque). En el texto de voz y en el
estilo no entra **ningún secreto del universo ni dato personal**: lo lee un tercero. Para otra línea u otro universo,
la voz la entrega el Motor en la orden. La toma la genera Producción; el Generador solo escribe.

```json
"ficha": { "voces": { "tin": "Puck", "tan": "Kore" }, "voz_pedido": "guion_entero" },
"voz": [ { "n": 1, "bloque": "B1", "quien": "tan", "estilo": "curious, leaning in",
           "texto": "…", "subtitulo": "…", "tramo_partitura": 1 } ]
```

## 3. Los actos

Un acto = una pregunta, un entorno y un asalto. **El hecho comprobado es el golpe que funciona**; lo que nadie sabe es
el asalto que no se gana.

| Acto | Pregunta (tal como se busca) | Hecho que la responde, con fuente | Lo que NO se afirma | Entorno y técnica | Cómo empieza el rival | Cómo queda al final | Bloques |
|---|---|---|---|---|---|---|---|
| 1 | […] | […] | […] | […] | […] | […] | B1, B2 |

Reglas del acto: las cifras que fije la orden (A15; si la orden y `PARAMETROS.md` no dicen lo mismo, vuelve al Motor),
y **ninguna sola**: la voz dice la equivalencia; las cifras exactas van en la descripción y en pantalla solo la protagonista, donde rija A15 (sección 3b) · empieza en desventaja y se gana el final · el paso al acto siguiente
tiene causa visible (el portal o una consecuencia del golpe) · la pista del universo que paga y la que siembra, con
segundo y zona de pantalla.

### 3b. Dato palpable: una fila por cifra (método 1, sección 2d)

| Parada o acto | Cifra exacta (va en la descripción) | Equivalencia que dice la voz (segunda persona, línea n.º; ¿lleva número de escala humana?) | Supuesto (va en la descripción) | ¿Es la cifra protagonista? (la única escrita en pantalla, donde rija A15) | Fila de la hoja de hechos (cuenta y fuente) |
|---|---|---|---|---|---|
| […] | […] | «[…]» o «sin voz» | […] o «ninguno» | sí / no | […] |

Nunca «tu ciudad» ni nada que suponga quién mira. Como mucho una equivalencia dicha por parada y un solo referente por
tramo de subida. En pantalla no hay más tarjeta de cifra que la protagonista; cifras exactas, supuestos y fuentes van
en la descripción (`publicacion.md`). La cuenta es del Motor: si falta, se pide; el Generador no calcula equivalencias nuevas.

## 4. Los bloques (la unidad de producción)

Cada bloque dura de 15 a 30 s, va de pose limpia a pose limpia y contiene construcción, golpe fuerte y reacción.
Estados válidos (los del banco de Producción, `motor_de_accion/banco/DISENO_DE_JUGADAS.md`, sección 2): `guardia`,
`agachado`, `extendido`, `en_el_aire`, `tambaleando`, `doblado`, `en_el_suelo`, `de_espaldas`. El programa comprueba que
la salida de un bloque casa con la entrada del siguiente (confirmado por Producción, 2026-12-05).

```json
{ "bloque": "B1", "acto": 1, "duracion_s": [18, 24],
  "empieza": { "tin": "guardia", "tan": "guardia", "rival": "en_el_aire" },
  "termina": { "tin": "guardia", "tan": "guardia", "rival": "en_el_suelo" },
  "idea_visual": "lo que la imagen muestra y la voz no dice",
  "voz": [1, 2, 3], "datos": ["nombre de la tarjeta"], "cifra": "la única, o null",
  "accion": "la llena Producción con jugadas del banco",
  "es_recorte": true }
```

**Regla de escritura sin referencias hacia atrás** (vale para toda línea de un bloque con `es_recorte: true`):

1. Ninguna línea usa «as we saw», «again», «that one», «remember» ni un pronombre cuyo nombre esté en otro bloque.
2. Todo nombre propio se dice completo la primera vez **dentro del bloque**.
3. La pregunta del bloque se oye o se lee en su primer segundo.
4. El hecho se dice entero, con su condición («as of today», «according to…»), aunque ya se haya dicho en otro bloque.
5. El bloque termina en impacto o en una pregunta abierta; nunca a media frase ni a media jugada.
6. **El universo se muestra, no se narra** (dueño, 2026-12-05: «entender el universo sin explicarlo»). Ninguna línea de
   voz ni rótulo explica el Cuaderno, los otros cuadernos, el portal, el lápiz ni al rival; no se dicen «universe»,
   «dimension», «notebook» ni «portal» como explicación. Se entiende por lo que pasa en pantalla: quién atrapa el lápiz,
   qué cambia al cruzar, qué trae pegado el rival. La voz sigue siendo de la pregunta y del hecho. Vale para todo el
   largo, no solo para los recortes.

`armar_prompt.py` comprueba 1, 2 y 6 con una lista de palabras; 3 a 5 los firma el director creativo.

### 4b. La pelea explica: tabla de dato y jugada (motor, 9f)

> Dueño (2026-12-05): «…como integramos la pelea a la explicación y así la pelea va tomando un tinte distinto cada vez
> y no es repetitiva». La tabla la entrega el Motor por video; el Generador escribe el bloque sobre ella. Vale igual
> para la hoja de video de una tanda.

| # | Dato o paso (con fuente y fecha) | Jugada que lo provoca (arquetipo y fuerza 1 a 3) | Quién pega y quién recibe | Consecuencia que se ve | Voz encima (línea n.º) | Tarjeta | Estado en que queda cada uno | ¿Es la cifra única? |
|---|---|---|---|---|---|---|---|---|
| 1 | […] | […] | […] | […] | […] | […] | […] | no |

Reglas, las tres comprobables por `armar_prompt.py`:

1. **Ningún dato sin jugada y ninguna jugada fuerte (fuerza 3) sin dato.** Las de fuerza 1 y 2 pueden ser
   construcción (bloqueos, esquives, golpes débiles antes del fuerte).
2. **La consecuencia es la explicación:** lo que el golpe hace en pantalla (alejar, romper, abrir, medir, comparar) es
   lo que el dato dice. Si se quita la voz, la imagen sola debe dejar entender el paso.
3. **El hecho lo sigue diciendo la voz, entero y con su condición;** llega empujado por el golpe. El universo no se narra.

**Jugadas: se nombra el arquetipo, nunca la obra.** Arquetipos: gancho ascendente, proyectil, patada giratoria, agarre,
lanzamiento, barrido, combo aéreo, rebote, remate. No entran en la voz, los rótulos, el título, la descripción ni las
notas para Producción: el nombre de una técnica, un grito, un sonido, una pose, un personaje o una interfaz (barras de
vida, «K.O.», «Round 1», «Fight!», contador de combo) de un juego de pelea ajeno. Va en la lista de palabras de
`armar_prompt.py` y en el filtro de políticas (5b). Diseño propio: riesgo «parecerse a universos de terceros».

**Variedad:** dos bloques seguidos no usan la misma jugada fuerte ni la misma consecuencia.

### 4c. Guiños vivos (motor, 9h)

> Dueño (2026-12-05): «…conectar detalles con elementos tendenciales o de noticias en tendencia o de cosas que generan
> controversia pero de forma indirecta». Los elige el Motor del radar (`comercial/radar_de_guinos.md`) y vienen en la
> orden; el Generador decide dónde y cuándo aparecen.

| Guiño | Clase: real (con fuente) / broma (dibujada) | Bloque y fotogramas | Zona de pantalla | Cuánto dura | Vigencia (hasta cuándo se entiende) | Pasó el filtro 5b |
|---|---|---|---|---|---|---|
| […] | […] | […] | […] | […] | […] | sí / no |

1. **Es detalle de cuadro.** Nunca en la voz, los subtítulos, los rótulos, las tarjetas, el título, la portada ni la
   descripción. `armar_prompt.py` comprueba que su nombre no aparezca en ninguno de esos textos.
2. **Dos clases y ninguna se afirma.** Real: está o pasó ahí, con fuente. Broma: no está ahí; va dibujada en estilo
   cuaderno, nunca como foto ni con el acabado de un recurso integrado, para que no se lea como hecho.
3. **Marcas: se evocan, sin logotipo, nombre ni lema.** La forma de un producto reconocible también es marca: se dibuja
   de fondo y de paso, no es el centro del plano, no recibe golpes ni se muestra fallando, y nadie lo usa ni lo promociona.
4. **Personas reales: ninguna.** Ni cara, ni silueta, peinado, voz o frase que la identifique. El guiño es un objeto
   o un lugar, no alguien.
5. **Nunca junto a una tarjeta de dato ni en el fotograma 0** (que es la portada): un canal que promete datos
   comprobados no pone una broma donde se leen los hechos. Tampoco contradice un hecho del video ni la lista de lo que
   no se afirma.
6. **Cantidad:** 2 a 4 por Short y hasta uno por bloque en el largo, sin tapar personajes, golpes ni tarjeta.
7. **No entran:** tragedias, muertes, salud, elecciones y partidos, religión, menores, ni nada de la línea editorial.
   Cada guiño pasa el filtro de políticas (5b) por separado.
8. **Vigencia:** va en la ficha; si un recorte se publica después de esa fecha, el guiño se quita o se cambia antes.

### 4d. Claves de estructura y de número (motor, 9i)

> Llegan en la orden del Motor como **instrucciones exactas de forma y de número, sin su porqué**. El porqué es secreto
> del universo: no se escribe en el paquete ni en ningún archivo del repositorio.

| Clave | Tipo: estructura / número | Instrucción (objetivo) | Dónde se cumple (bloque y fotogramas) | Cómo se comprueba |
|---|---|---|---|---|
| […] | […] | […] | […] | conteo / forma del plano |

1. **Por video:** una clave de estructura y como mucho dos de número.
2. **El dato manda.** Ninguna cifra, medida ni orden de los hechos se cambia para cumplir una clave. La clave vive solo
   en lo que el estudio decide libremente: cuántos elementos hay en cuadro, cuántos pasos o golpes, la forma del plano final.
3. **Nunca se nombra:** ni en voz, subtítulos, rótulos, tarjetas, título, portada, descripción o etiquetas, ni en las
   notas para los oficios. La lista de palabras que lo vigila vive en la carpeta privada del universo, no en el
   repositorio; `armar_prompt.py` la lee de ahí si existe.
4. **Sin nombres sagrados, letras ni diagramas reconocibles** dibujados tal cual.
5. **El plano que cumple una clave no afirma nada:** no puede leerse como un hecho que el video no sostiene ni
   contradecir la lista de «lo que no se afirma».
6. Un número de la clave no es la cifra única (A15) mientras no aparezca escrito ni dicho.
7. Pasa el filtro de políticas (5b) como cualquier otro elemento.
8. **El número se persigue, no se impone** (dueño, 2026-12-05). Es un objetivo: se mide y se reporta en la ficha; una
   diferencia pequeña no frena. Si cumplirlo limita la acción, el ritmo o la retención, manda la acción y la clave se
   refleja de otra forma. Lo que sí frena siempre son los puntos 2 a 5.

## 5. Los recortes (una fila por Short; es la lista que usa Producción)

| Código | Bloque | Primer fotograma (ya en acción) | Primera línea | Título (`revisar_titulo.py`, 0 errores) | Portada | Cifra | Termina en | No depende de | Llamada final (últimos 5 s) |
|---|---|---|---|---|---|---|---|---|---|
| TIN-EN-S-0xx | B1 | […] | «[…]» | «[…]» | […] | […] | impacto / pregunta | […] | […] |

- **Encuadre:** el recorte no se saca del centro del 16:9: Producción vuelve a renderizar el bloque en 9:16 con su
  cámara (confirmado por Producción: la cámara de cada jugada sigue a los dos personajes, no al escenario; cuesta un
  render más por bloque y 0 créditos; el motor aún hay que parametrizarlo para 16:9). **No se coreografía pensando solo
  en el centro:** los vuelos largos usan el ancho del 16:9 y en 9:16 la cámara los sigue.
- **Promesa:** el título y el primer segundo del recorte prometen algo que el largo entrega.
- **Enlace:** cada recorte lleva el largo como «video relacionado» (lo pone el Manager de redes en Studio).
- **Firma del lápiz:** en el largo, completa al abrir y al cerrar. En el recorte, el lápiz está en el aire en el primer
  fotograma y vuelve a salir en el último, dentro de la acción. **No vale hasta que el dueño diga que sí:** cambia
  `FIRMA_LAPIZ_BUMERAN.md`; solicitud en `cambios/2026-12-05_firma_del_lapiz_en_recortes.md`.
- **Variedad:** dos recortes seguidos no repiten la misma secuencia de jugadas ni el mismo remate (política de
  contenido repetitivo).
- **Orden de publicación:** primero el largo; después un recorte por día.

## 6. Fichas

- **Del largo:** ficha técnica (abre con los objetivos comerciales), partitura emocional por tramo (reemplaza al perfil emocional; dueño, 2026-12-07) y publicación (título,
  descripción con fuentes, capítulos por acto).
- **De cada recorte:** solo título, descripción y fuentes; lo demás lo hereda de lo común.

## 7. Controles antes de entregar

`armar_prompt.py` (cuando exista) → `validar_prompt.py` (partitura con `voz.estilo`, líneas de 2 s o más y cifra con
equivalencia) → `revisar_texto.py` (inglés y español; el texto de voz, antes de que se genere) → repaso a mano del
texto de voz contra secretos del universo y datos personales → `revisar_titulo.py`
para el largo y para cada recorte → filtro de políticas sobre el guion final → cuenta de cifras (las de la orden; cada
una con su fila en 3b) → comprobación de que la suma de bloques da la duración del largo → **cruce con la orden** (método 1, paso G8b):
cada golpe de `accion.golpes` con su campo `pega` y `cruzar_orden.py <orden>.cruce.json --receta <receta.json>` en PASA.

## 8. Lo que choca con `PARAMETROS.md` y cómo se resuelve aquí

| Regla | En el largo | En el recorte |
|---|---|---|
| Duración ≤ 31 s | No aplica; la duración del largo es hipótesis hasta medir | Aplica |
| A15, una cifra | Una por acto | Una |
| A16, la forma rota | No aplica dentro del largo | Entre recortes consecutivos |
| A17, técnica y portal | Un cambio por acto | La del acto de donde sale |
| Firma del lápiz | Completa | Dentro de la acción (solicitud de cambio; necesita el sí del dueño) |
| Subtítulos quemados | Posición de 16:9 | Posición de 9:16; los `.srt` no se suben |

Estos cambios entran a `PARAMETROS.md` cuando el dueño vea la prueba; hasta entonces son propuesta.
