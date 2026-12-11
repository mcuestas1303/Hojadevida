# Orden al Generador de prompts — lo que recibe Producción · v1.0 · 2026-12-10

> **Estado: APROBADA por el dueño (2026-12-10).** A la pregunta «¿Aprobás este borrador para enviárselo al Generador, o
> tenés cambios?» respondió, textual: «Si». Rige desde la próxima pieza. **Sigue sin decidir** el punto 2 de la
> sección 6 (dónde vive el programa del Generador): ese sí es aparte y no está dado.

## 1. De dónde sale

Dueño, textual (2026-12-10):

- «Esos dos cambios y además que el generador de prompts le envíe a audiovisual solo lo que le sirve para producir.
  Hacé ese cambio y me pasás el documento, quiero revisarlo antes».
- «Dejá de poner todo aquello que no le sirve a producción audiovisual para producir; hay cosas que son solo formas de
  comprobación o probatorios que al equipo de producción no le interesa saber; esos documentos que queden solo como
  registro de que el video tiene una base y hacen parte del proceso, pero hay cosas que producción lee que no es
  necesario que lea; prefiero que aumentes el nivel de detalle de lo que sí importa, más sobre aquello que va a
  eliminar dudas para producir el video».

Lectura del Motor (interpretación, no cita): el paquete se parte en dos. Lo que prueba que el video tiene base queda
como **registro** y Producción no lo lee. Lo que Producción lee es **una sola hoja de producción**, sin pruebas ni
porqués, y con mucho más detalle de lo que hoy tiene que deducir.

## 2. La hoja de producción: lo único que lee Producción

Dos archivos y nada más: `hoja_de_produccion.md` (para leer) con su copia `receta.json` (para los programas), y
`voz_en.txt` (el texto que se graba). El aviso del Generador a Producción nombra solo esos archivos, el commit y qué
tramos cambiaron.

### 2.1 Qué NO lleva la hoja

Nada de esto aparece en lo que lee Producción; pasa al registro (sección 3):

- Estadísticas, demanda, fuentes de los hechos, barridos de títulos.
- Objetivos comerciales, rúbricas y puntajes.
- El porqué de cada decisión (por qué ese color, por qué ese efecto, qué emoción busca y con qué fuente).
- Códigos de pedidos del canal («A16, A18»), números de regla, referencias a órdenes y a secciones.
- Presupuesto, créditos, precio por segundo, intentos estimados.
- Avisos de proceso («el dueño debe aprobar», «la toma necesita su sí», «validado con…»).
- Datos de publicación: título, descripción, código de pieza, recortes previstos.
- Resúmenes que repiten lo que ya está tramo por tramo (gancho, ritmo, cierre).

Regla para decidir: **si Producción puede hacer el video igual sin leer esa frase, la frase no va en la hoja.** Una
prohibición sí va, pero como instrucción («ningún personaje sostiene una pose más de 1,5 s»), sin su justificación.

### 2.2 Qué SÍ lleva, y con más detalle que hoy

**Cabecera (una pantalla):** formato y resolución, duración y fotogramas, quién aparece, lista de objetos con dueño
(de quién es, quién puede tocarlo y quién nunca), colores con su código, texto que se lee en pantalla con fotograma de
entrada y de salida, y la lista de prohibiciones.

**Un bloque por tramo, siempre con los mismos campos y en este orden:**

| Campo | Qué dice | Hoy |
|---|---|---|
| Etapa del círculo | Nombre original y qué pasa aquí, en una línea | Está |
| Fotogramas | Inicio, fin y duración | Está |
| Cómo empieza | Dónde está cada personaje (izquierda o derecha, de pie o sentado, altura en el cuadro), hacia dónde mira, qué tiene en cada mano; dónde está cada objeto | **Se deduce** |
| Cómo termina | Lo mismo, al último fotograma. Tiene que coincidir con «cómo empieza» del tramo siguiente | **Se deduce** |
| Acciones, una por renglón | Quién, qué hace, con qué pose o verbo del banco, en qué fotograma empieza y cuánto dura, y a qué línea de voz o a qué otra acción va atada | En prosa, sin fotograma |
| Pose | Para cada acción: el nombre de la pose o verbo que ya existe, o «no existe: pedir al Creador» | **Se deduce** |
| Voz | Número de línea, quién, fotograma de entrada, duración, estilo | Está |
| Pausas | Silencio antes y después de cada línea y qué se ve mientras tanto | **Se deduce** |
| Cámara | Dónde empieza, dónde termina, si se mueve y a qué velocidad | Corregido hoy, sin velocidad |
| Fondo y luz | Qué escenario, qué tan oscuro al empezar y al terminar (en código de color o porcentaje), tamaño del círculo de luz si lo hay | En prosa |
| Instrumentos en pantalla | Para el océano: dónde está en la regla el marcador de ellos y el del lápiz, al empezar y al terminar | En prosa |
| Texto en pantalla | Qué rótulo, dónde, de qué fotograma a cuál | Sin fotograma |
| Sonido | Un renglón por contacto: qué suena y en qué fotograma; qué hace la música | En parte |
| Lo que no puede pasar aquí | Solo lo propio de este tramo (ej.: «Tin nunca toca el lápiz») | Disperso |

**Al final, «Dudas ya resueltas»:** las preguntas que Producción hizo en piezas anteriores y su respuesta, para que no
se repitan. Ejemplo real de esta pieza: «En la subida, ¿el lápiz va por delante o por detrás de ellos? Siempre por
delante (menos hondo), y sale del cuadro por arriba».

**En cada versión nueva, arriba de todo:** «Qué cambió»: tramos y líneas tocados respecto de la versión anterior. Lo
demás no hace falta volver a leerlo.

### 2.3 Cómo se sabe que la hoja alcanza

Antes de entregar, el Generador pasa una revisión propia: para cada tramo, ¿se puede dibujar el primer y el último
fotograma solo con lo escrito? ¿Cada acción tiene pose, fotograma y a qué va atada? Si una respuesta es «no», falta
detalle y no se entrega. Un programa comprueba lo que se puede comprobar solo: que «cómo termina» de un tramo coincida
con «cómo empieza» del siguiente, que ningún objeto cambie de mano sin una acción que lo diga y que toda pose nombrada
exista en la hoja corta de Producción.

## 3. El registro: prueba de que el video tiene base

Sigue existiendo todo y sigue siendo obligatorio, pero Producción no lo lee ni se le anuncia. Queda en la carpeta del
proyecto, en una subcarpeta aparte (`registro/`), para el dueño, el Motor, los controles y el Manager de redes.

| Documento | Qué prueba o para qué sirve | Quién lo usa |
|---|---|---|
| `00_brief.md` | Estadísticas y demanda en que se basa; decisiones con su porqué | Dueño, Motor |
| `partitura_emocional.md` y `partitura.json` | Qué emoción se busca en cada tramo y con qué fundamento | Dueño, director creativo, controles |
| `ficha_tecnica.md` | Objetivos comerciales y rúbrica para puntuar el video terminado | Controles, al final |
| `direccion.md` | El porqué del color, la cámara y los efectos | Los cinco oficios al firmar |
| `prompt.md` | La pieza contada en prosa, para leerla de corrido | Dueño |
| `subtitulos_es.txt` | El español, para el control de texto | Controles |
| `publicacion.md` | Título, descripción y reporte de publicación | Manager de redes |
| `costos.md`, `licencias.md` | Consumo y origen de cada recurso | Registro |

Lo que de estos documentos **sí** hace falta para producir (un color, una cámara, un silencio) se copia a la hoja como
instrucción, sin su porqué. `prompt.md`, la partitura en prosa y los subtítulos se arman por programa a partir de los
datos, para que no puedan decir algo distinto de la hoja.

## 4. Qué no cambia

- Ningún documento se elimina ni deja de ser obligatorio; cambia quién lo lee.
- El ciclo del texto: «en revisión» → el Motor cierra → «texto final» → recién entonces se pide la voz.
- Las etapas del círculo con su nombre original y la regla del paso 8.
- Las firmas de los cinco oficios y la puerta de presentación.
- Quién hace qué: el Generador no produce ni presenta piezas; Producción no escribe texto.

## 5. Desde cuándo y cuánto cuesta

- **Desde la próxima pieza.** TIN-EN-L-002 no se rehace.
- **Costo:** trabajo del Generador sobre su programa, una sola vez, sin ayudantes y a 0 USD. No hay cifra medida; el
  Generador la estima antes de empezar. La hoja será más larga de escribir que el prompt de hoy: ese costo sube en el
  Generador para que baje en Producción, donde hoy está el gasto mayor (≈ 196 mil tokens en las acciones del océano).
- **Medida de que sirvió, en la pieza siguiente:** cuántas veces Producción abrió algo fuera de la hoja, cuántas
  preguntas tuvo que hacer, cuántas pasadas de corrección usó (hoy: 3 de 3) y cuántos tokens gastó en las acciones.

## 6. Lo que el dueño tiene que decidir

1. **Si aprueba esta orden**, tal cual o con cambios.
2. **Dónde vive el programa del Generador.** Hoy está en una carpeta temporal fuera del repositorio; el Motor
   recomienda guardarlo en `video-studio/herramientas/`. Es un sí aparte.

## 6b. Ajustes técnicos del Motor (v1.1, 2026-12-10), a partir de la lectura del Generador

No cambian lo aprobado por el dueño; cambian cómo se cumple. Mandan sobre las secciones 2 y 3 donde difieran.

- **A · No se crea la carpeta `registro/`.** El registro es `02_prompt/`, que queda donde está y con sus nombres
  (trece programas y el CLAUDE.md del proyecto la nombran). La hoja vive en la raíz del proyecto:
  `hoja_de_produccion.md`, `receta.json` (ya está ahí) y `voz_en.txt`. Producción lee solo la raíz; `02_prompt/` no se
  le anuncia.
- **B · Manda el ancla, no el fotograma.** Cada acción, rótulo y sonido lleva su ancla (a qué línea de voz o a qué
  otra acción va atada) como dato que manda, y al lado el fotograma calculado por programa y marcado «estimado». Cuando
  Producción mide la toma real, la hoja se recalcula sola. Nadie escribe fotogramas a mano.
- **D · A `receta.json` se le agregan campos; no se le quita ninguno** sin acuerdo de Producción.
- **Poses:** donde Producción no tenga un nombre de pose, la hoja escribe el verbo y «pose: la del verbo». No se
  inventa ningún nombre.
- **Costo estimado por el Generador (no medido):** ≈ 80 a 120 mil tokens, una sola vez; después, ≈ 30 a 40 % más de
  escritura suya por pieza (hipótesis).
- **Aprobado por el dueño (2026-12-10):** a las preguntas del Motor «1. ¿Arranca el Generador con ese costo de 80 a
  120 mil tokens? 2. ¿Guarda su programa y el control en el repositorio? 3. ¿Autorizás la toma de voz nueva, gratuita,
  del océano?» respondió, textual: «Si a todo». El programa y su control viven en `video-studio/herramientas/`. Tope:
  120 mil tokens; con la sección 6c el Generador estima ≈ 90 a 135 mil: si llega al tope, para y avisa, y lo primero
  que deja afuera es la prosa de la partitura armada por programa.

## 6c. Leyes básicas en cada acción (v1.2, 2026-12-11)

Dueño, textual, al ver la animática v2 de TIN-EN-L-002 (relatado por Producción): «hay acciones y leyes básicas que no
estás respetando; por ejemplo, si alguien se tira al agua usualmente es con un clavado, el agua salpica; si alguien se
tira lo hace desde una superficie, no de la nada. Pero ya me estoy cansando de hacerte ver este tipo de cosas porque en
realidad considero que son básicas».

Lectura del Motor (interpretación, no cita): el fallo empieza en la orden y en el paquete, que decían «se tiran» y no
decían desde dónde, cómo ni qué le pasa al agua. Desde hoy, cada acción de la hoja lleva cinco datos más, y sin ellos
la hoja no se entrega:

| Dato | Pregunta que contesta | Ejemplo (tirarse al agua) |
|---|---|---|
| Apoyo | ¿Sobre qué está parado, sentado o agarrado? | El borde de la orilla |
| Desde dónde y hacia dónde | ¿De qué punto sale y a cuál llega? | Del borde, por el aire, a la superficie del agua |
| Gesto reconocible | ¿Cómo lo hace una persona de verdad? | Clavado: toma impulso, brazos adelante, entra de cabeza |
| Qué le pasa al medio | ¿Qué deja la acción en el agua, el suelo, el aire, el papel? | Salpicadura al entrar, ondas, burbujas detrás |
| Reacción de los demás | ¿Qué hace quien lo ve? | Tan se cubre de la salpicadura y se tira detrás |

Lo mismo para todo: caminar (hay suelo y hay pasos), posarse (hay fondo y se levanta sedimento), lanzar (hay impulso y
el brazo sigue de largo), caer un objeto (rebota, se hunde o se clava; algo suena). El escenario de cada tramo nombra
sus superficies: dónde está el suelo, el borde, la línea del agua.

Control automático (lo propone Producción; se hace si el costo lo permite): sobre los eventos de la pieza, toda
zambullida tiene superficie de salida y salpicadura, todo posarse tiene suelo y sedimento, ningún personaje está sin
apoyo fuera del agua. **Si una acción no cumple sus leyes básicas en imagen, la animática no se presenta.**

## 6d. Animación y fotografía escriben con el Generador (v1.3, 2026-12-11)

Dueño, textual (relatado por Producción): «El director de animación debe tener esa tarea; creo que el error está en
que la generación de prompt se está haciendo por separado; hay agentes de audiovisual que deben colaborar en la
generación del prompt».

Lectura del Motor (interpretación, no cita): el prompt deja de escribirse solo. Antes de declarar «texto final», el
Generador llama a dos oficios del equipo audiovisual, que ya existen como agentes del repositorio:

| Oficio | Qué escribe en la hoja | Contra qué trabaja |
|---|---|---|
| `director-de-animacion` | Por acción: apoyo, desde dónde y hacia dónde, gesto reconocible, qué le pasa al medio, reacción de los demás. Marca qué verbo o pose ya existe y cuál hay que pedir | La hoja corta de verbos y poses de Producción |
| `director-de-fotografia` | Por tramo: cámara (dónde empieza, dónde termina, velocidad), luz y fondo, qué tiene que quedar a la vista | Los escenarios y sus superficies |

- El Generador sigue siendo el dueño del paquete y de la historia; los dos oficios llenan sus campos y devuelven dudas.
- La hoja sale con la lista «hay que pedir» ya hecha: verbos y poses al Creador, lo de motor al Motor con costo.
- La revisión de animación en Producción antes de la animática (método 2, 0e-1) queda como comprobación corta.
- No se mezclan conversaciones: el Generador llama a los agentes desde la suya. Producción pone su hoja corta al día.
- **Costo:** dos agentes por pieza. El Generador lo estima antes de la primera pieza y se le informa al dueño; se mide
  contra lo que hoy cuesta rehacer (tres pasadas de corrección y una animática sin visto en TIN-EN-L-002).

## 6e. Animación escribe con el inventario de Producción a la vista (v1.4, 2026-12-11)

Dueño, textual (relatado por Producción, citando la propuesta de ella): «Lo más barato y con más efecto es conectar la
1 y la 2 juntas: que animación escriba las acciones con el inventario de producción a la vista. Con eso la 3 sale sola,
porque la lista de posturas faltantes queda hecha en el mismo paso./ hagamos esto entonces».

- **Inventario (Producción):** un archivo armado por programa con los verbos, las poses y los entornos que existen y,
  aparte, lo que el motor no sabe dibujar. Lo leen el Motor antes de ordenar, y el Generador y animación al escribir.
- **Cómo trabajan los dos agentes (acordado con el Generador):** leen solo los datos de la hoja, el inventario y su
  capítulo del manual; una sola pasada; devuelven un archivo corto de aportes que el Generador une por programa; las
  dudas vuelven como lista. Trabajan **antes** de que el Motor cierre el texto: datos de hoja → animación y fotografía
  → unir, control y hoja → «texto en revisión» con la lista «hay que pedir» → el Motor cierra → «texto final».
- **Costo estimado por el Generador (no medido):** largo, ≈ 85 a 110 mil tokens por pieza; short, ≈ 30 a 40 mil.
- **Las definiciones de los agentes** (`.claude/agents/`) no se tocan sin el sí del dueño; manda el encargo de cada
  llamada.
- **Choque por resolver con el dueño:** su regla del 2026-12-09 al Generador («sin ayudantes, pasadas únicas» con la
  semana por encima del 50 % del límite) contra estas dos llamadas por pieza.
- Las otras conexiones que Producción le listó al dueño (referencias como vara escrita, animación con sonido,
  continuidad antes de la animática, registro de fallos al abrir cada pieza) no están ordenadas todavía.

## 6f. La ficha de seis tiempos es el formato de cada acción (v1.5, 2026-12-11)

Dueño, textual (relatado por Producción): «La idea es que la descripción sea lo suficientemente detallada de manera que
no exista duda al producir […] Yo ya sé que si me tiro al agua hay diferentes posturas para tirarse, pero eso ya lo
deberías saber; si no lo sabés necesito que busquemos una fuente donde sepas lo básico de qué sucede si vas a realizar
algún tipo de acción bajo las leyes físicas, además de todas las leyes que influyen en esta».

Decisión del Motor: la fuente es `video-studio/manual/18_fisica_basica_de_las_acciones.md` (lo escribió Producción, con
sus fuentes y lo que es regla de oficio marcado como tal). Cada acción de la hoja se escribe con su **ficha de seis
tiempos**, que reemplaza a los cinco datos de la sección 6c (son los mismos más el contacto):

1. Apoyo antes · 2. Anticipación · 3. Acción · 4. Contacto · 5. Consecuencia en el medio · 6. Recuperación y reacción.

- El director de animación lee como obligatorio el capítulo 18 y `metodo/inventario_de_produccion.md`.
- La manera de hacer una acción dice el carácter: Tin y Tan no se tiran al agua igual. La hoja dice cuál manera usa
  cada uno y por qué se nota en el cuerpo, no en una explicación.
- El inventario mostró que el motor tiene 24 efectos (gota, polvo, onda, humo…) y ninguna acción los usa. La
  consecuencia en el medio se escribe nombrando el efecto que ya existe; si no existe, «no existe: pedir».
- Límite anotado por Producción: el capítulo se armó con temarios y resúmenes de las fuentes, no con su lectura entera.

## 7. Dudas del Motor

- La lista de lo que Producción usa es lo que Producción recuerda, no una medición.
- Para nombrar poses, el Generador depende de que Producción mantenga al día su hoja corta de poses y verbos.
- Los cinco oficios firman hoy leyendo `direccion.md`. Si al firmar les hace falta el porqué, lo leen en el registro;
  no se copia a la hoja.
