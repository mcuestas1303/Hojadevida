# Método del Equipo de producción audiovisual — del paquete de prompt al video publicado

> **Origen:** pedido del dueño (2026-11-26): «y luego el método que tendría el equipo de producción audiovisual para
> producir el prompt». Recibe el paquete de `metodo/1_generador_de_prompts.md`. Versión 0.1. Lo ya probado en los shorts 1
> a 3 se dice; lo del formato de acción y del universo todavía no se ha producido completo.

> **De quién es este método (dueño, 2026-11-26):** del Equipo de producción audiovisual. El Generador de prompts entrega
> el paquete y no produce.

## 0. La voz va antes del render (dueño, 2026-12-08; reemplaza el orden del 2026-11-26)

Decisiones del dueño del 2026-12-08 (`REGLAS_CEREBRO.md`; orden `comercial/2026-12-08_orden_piloto_universo_v2.md`, sección 4):
la voz de Tin y Tan es de Gemini en su nivel gratuito (Tin = Puck, Tan = Kore), se genera por programa, el guion entero en un
solo pedido con un estilo por línea, y nunca con una clave de pago. Con eso cambia el orden de trabajo de toda pieza con partitura:

1. **Partitura firmada** (`02_prompt/partitura_emocional.md` y `partitura.json`): cada tramo con su línea de voz, quién la dice
   y `voz.estilo`, o con su silencio escrito. Sin esto no se abre producción (puerta de entrada del jefe de producción).
2. **Toma de voz**, una sola, **con compuerta (regla del dueño, 2026-12-09: «si solo deja la regla clara en el proceso»):** no se pide hasta que el Generador escriba «texto final» sobre un commit y `validar_prompt.py` dé «Listo para generar» en ese commit; toda revisión del Motor al paquete termina con «texto cerrado» o «texto abierto». Sin las dos cosas, no hay toma. Una segunda toma por cambio de texto es rehacer una pieza: pide el sí del dueño aunque cueste 0. Se pide con: `herramientas/voz_gemini.py <proyecto>`. Antes de enviar, el programa revisa el texto
   (`revisar_texto.py`, estilo de 2 a 4 palabras por línea, hasta dos personajes) y la cuenta del día (tope 10 pedidos; esta
   pieza, 4 como mucho). Si el servicio no devuelve el guion entero, se pide por bloque (`--tramos a-b --sufijo _bN`), nunca por
   frase. Si falla o se acaba la cuota: `--respaldo` (voz local, pasaje entero). Nunca una factura.
3. **Control de la toma:** `control_de_voz.py` (texto contra guion; ninguna línea de menos de 2 s; ningún silencio de voz de más
   de 1,5 s salvo los escritos) y `medir_voz.py`. **La oye una persona antes de seguir.** La toma no se recorta al ras, no se
   reordena ni se pega con otra. **Velocidad:** sin acelerar; la toma entera va a 150–190 palabras por minuto (lo informa
   `voz_gemini.py`); si sale del rango se corrige en edición lo justo para entrar, sin volver a generar, y se anota.
   **Susurros sin bajar el volumen (regla del dueño, 2026-12-16, para todos los videos):** «cuando susurren no hay que bajar mucho el
   volumen que se mantenga el efecto pero que evite que la persona que esta viendo el video tenga que subir el volumen». El susurro
   se actúa; no se baja. `herramientas/nivelar_voz.py` sube cada frase que quede a más de 2 dB por debajo de la mediana, sin tocar
   el timbre. Los armadores (`unir_tramos.py`, `armar_tramo.py`, `montar_toma.py`) la aplican solos y no arman si una frase queda a
   más de 4 dB. Muestra que lo motivó: un susurro estaba 7 y 9 dB por debajo. Lo que no mide: si el soplo del susurro, al
   subir, molesta; eso lo oye una persona.
4. **Línea de tiempo desde la toma:** `herramientas/tiempos_de_toma.py <proyecto>` alinea la toma con el guion y deja
   `05_audio/tiempos_de_toma.json` (inicio, fin, fotogramas y pausa de cada línea). La imagen se ajusta a la voz, no al revés.
   Dato medido en la toma de prueba: una línea de 7 palabras dura ≈ 1,5 s; para llegar a 2 s hacen falta 9 o más.
   **Voz montada (2026-12-08):** `herramientas/montar_toma.py <proyecto> --seco <carpeta de la medida en seco>` corta cada línea de la
   toma donde hay silencio medido (margen y fundido de 8 ms, sin cambiar la velocidad salvo `velocidad_de_montaje`), la pone en su
   `f_voz` y escribe `voz_montada.wav`, `linea_de_tiempo.json` (`"toma"`) y `medida_en_seco.json`; con eso corre `sonido_canal.py`.
5. **Medida en seco** del motor con esos tiempos y `control_previo.py` en LISTO PARA EL RENDER; recién entonces el **render**,
   y después efectos, música, mezcla y `control_previo.py` en LISTO PARA FIRMAS.

- **Por qué cambia:** la razón del orden anterior era que la voz costaba créditos y tenía un solo intento, y por eso se generaba
  al final. Ahora la voz no cuesta y sale de una toma continua con sus propias pausas: partirla para encajarla en la imagen fue lo
  que el dueño oyó «cortado» y «con silencios» en el piloto v1 (16 de 22 líneas sin medida posible, 13,2 s sin voz).
- **Lo que se conserva del orden anterior:** la coreografía se sigue midiendo en seco antes del render largo, y lo caro (el render)
  va cuando ya se sabe cuánto dura cada tramo.
- **Cómo se mide si fue buena decisión:** silencio de voz más largo y líneas medibles de la pieza (`partitura_medida.py`), y la
  retención por tramo en Studio a 48 horas.
- **Piezas sin partitura** (los cortos anteriores al 2026-12-07) conservan su voz y su orden; no se rehacen sin el sí del dueño.

### 0-bis. Firmar contra la partitura (dueño, 2026-12-07: la partitura reemplaza al perfil emocional)

Cada oficio firma su columna de la partitura **antes** de producir y la pieza **después**, con el texto de su definición de agente
(«Contra la partitura emocional», sacado de `manual/17`, módulos 2.1 a 2.9). Primero miden los programas; la firma cubre lo que
un programa no ve.

| Oficio | Firma en la partitura | Programa que mide antes de su firma |
|---|---|---|
| Director creativo | curva, qué está en juego, estilo de voz de cada línea | `validar_prompt.py` (lo pide el Generador) |
| Jefe de producción | puerta de entrada (agente, «Puerta de entrada») | `control_previo.py`, `voz_gemini.py --cuenta` |
| Animación | pose y transición por tramo, respiro que respira | `partitura_medida.py`: golpes por 10 s, poses congeladas |
| Fotografía | tamaño del sujeto, cámara y luz por tramo | `partitura_medida.py`: luz y saturación; `--pieza`: zona en movimiento |
| Sonido | voz, fondo, efectos y silencios escritos | `control_de_voz.py`, `medir_voz.py`, `sonido_canal.py` (sonido callado, separación) |
| Edición | duraciones, pausas con motivo, respiro tras ráfaga | `partitura_medida.py`: racha quieta y silencio de voz por tramo |
| Continuidad | que la emoción pedida sea la que se lee, tramo a tramo | `control_previo.py` completo; `partitura_medida.py --pieza` |
| Analista | sección 4 de la partitura con la pieza terminada | `medir_referencia.py` |

**Topes:** `herramientas/topes_de_arranque.json` (silencio de voz 1,5 s, línea mínima 2 s, racha de imagen quieta 4 s, sonido
callado 5 % y 1,5 s); los de `partitura.json` mandan. Son hipótesis: se revisan con la retención real de cada pieza.

**Lo que este método pide y ningún programa comprueba (2026-12-08):** que el texto de voz no lleve secretos del universo ni datos
personales; que la clave sea gratuita y sin tarjeta; cómo suena la voz y si el estilo escrito se oye; que la emoción de cada tramo
sea la que se lee; la «pose que respira» cuando el personaje no está del todo congelado; el punto de interés en cada corte; que un
silencio escrito tenga motivo; y que la toma se use entera y en su orden (`tiempos_de_toma.py` mide, no impide recortarla). Cada uno lo responde la firma del oficio que lo nombra en su definición.

## 0-ant. Orden entre imagen y audio del 2026-11-26 (histórico; vale para las piezas sin partitura)

El dueño propuso: «el video va primero y después va el audio». **Producción lo adopta desde el video siguiente al short 4,
con una precisión:** lo primero es la imagen *en borrador*, no la imagen terminada.

1. **Animática muda** (pasada en seco del motor, 0 créditos, ≈ 1 min): coreografía, cámaras y tiempos de cada golpe,
   medidos con `herramientas/cadena_animatica.py` (guion, pasada en seco y control) hasta que dé PASA. Aquí se decide cuánto dura cada tramo.
2. **Voz**, generada una sola vez, con la duración de cada línea ya conocida por la animática. Si una línea sale más
   larga o más corta, se absorbe en edición (velocidad del canal ±10 %) y en los tramos de reposo de la imagen, que
   están para eso; no se regenera.
3. **Render de la imagen** con los tiempos finales, y después **efectos, música y mezcla**, cada sonido en su fotograma.

- **Por qué:** con la voz primero (short 4) los golpes quedaron atados a las pausas de la voz y la pelea se corrigió tres
  veces; la imagen por código es gratis y se puede rehacer, la voz cuesta créditos y tiene un solo intento. Lo caro se
  genera cuando ya se sabe qué tiene que durar.
- **Cómo se mide si fue buena decisión:** número de versiones de imagen hasta pasar la puerta (short 4: cuatro) y
  retención en los golpes en la lectura de Studio a 48 horas.
- **Excepción:** el short 4 conserva su voz ya generada y sus tiempos (no se regenera sin el sí del dueño).
- En la tabla de abajo esto cambia el orden de trabajo a **A3 → A5 (en borrador) → A4 → A5 (final) → A6 → A8 → A7 → A9**.

## 0b. Antes de escribir una pelea y antes de renderizar

Se lee `metodo/registro_de_fallos.md`: los patrones de fallo que ya costaron versiones, la lista de comprobación previa
al render (sección 3) y el banco de movimientos. Al cerrar cada versión se le añade una fila a su bitácora. Regla que sale
de ahí: **todo defecto que un revisor encuentre a ojo y se pueda medir se convierte en prueba del control antes de
corregirlo.**

## 0d. Ciclo de medida: nada va al render largo ni a firmas sin el control previo (dueño, 2026-12-06)

El dueño pidió hallar la causa de las vueltas del piloto y sistematizar (`cambios/2026-12-06_ciclo_de_medida_y_control_previo.md`).

1. **Medir en seco:** `SECO=1 node render.js <carpeta> …` (≈ 3–4 min para 84 s de video; no pinta lo que no cambia la medida).
2. **Un solo control:** `python herramientas/control_previo.py <proyecto> <carpeta>`. Se corrige y se repite hasta que diga
   **LISTO PARA EL RENDER**. Sin eso no se lanza el render largo.
3. **Mirar antes de renderizar:** `SOLO=f1,f2,… node render.js …` con los fotogramas de lo tocado (minutos) y leer la hoja.
4. **Un render largo.** El mismo control, ya con fotogramas, debe decir **LISTO PARA FIRMAS** (suma destellos, contraste, apariciones y el
   tono plano del `forma.json` del proyecto). Sin eso no se compone para presentar ni se pide firma.
5. **El ciclo se cierra solo:** todo fallo que encuentre una firma o el dueño y que un programa pueda ver se vuelve primero una
   comprobación de `control_previo.py`, se prueba que dice NO PASA sobre la pieza fallida y recién entonces se corrige la pieza.
5b. **Un fallo que solo ve la imagen se baja a la medida en seco** (2026-12-06: el fundido de apertura costó 81 min antes de verse). Si
   el arreglo toca pocos fotogramas y los vecinos salen idénticos al render (se compara byte a byte la diferencia), se rehacen solo
   esos con `SOLO=`; no se lanza otro render largo. `<proyecto>` es el **nombre** de la carpeta, sin ruta: el control se detiene si no existe.
6. Todo proyecto del motor de acción lleva su `forma.json` (como mínimo, el tono plano de apertura y de cierre con `"puerta": true`).

### Quién responde de cada paso del ciclo (dueño, 2026-12-06: «quién del equipo está provocando ese problema»)

| Paso | Responde | Qué lo hace cumplir |
|---|---|---|
| El guion de acción (entradas, salidas, trayectorias, cámara) | animación (la conversación de Producción cuando lo escribe) | `control_de_personajes.py`, comprobaciones 1 a 17 |
| Colores de láminas y personajes entre sí | fotografía | comprobaciones 16 (láminas) y 17 (telón de papel a medio fundir) en seco; contraste en imagen |
| Tarjetas, subtítulos y tiempos | edición | `control_de_textos.py` |
| Que el paquete no se contradiga | jefe de producción | control de entrada (sección 1) |
| Que nadie afloje un control | quien lo toca | `probar_controles.py` contra `herramientas/casos_fallidos/` |
| Que las observaciones de una firma no se pierdan | quien recibe la firma | `07_revision/pendientes.md`, leído por `control_previo.py` |
| Que no se pida firma antes de tiempo | jefe de producción | `control_previo.json` con LISTO PARA FIRMAS; continuidad lo exige |
| Que el ciclo no se vuelva lento | quien toca el motor | segundos del render en `eventos.json`; aviso del control previo |

Análisis completo de por qué falló cada uno: `metodo/registro_de_fallos.md`, patrón P10.

**Lo que la pieza provoca también se mide (2026-12-06, tras el feedback del dueño al piloto L-001).** El piloto pasó las cinco
firmas y la puerta, y el dueño lo vio «cortado», lento, con silencios y con la voz plana: ningún programa medía nada de eso.
- `herramientas/partitura_medida.py <carpeta del render> --proyecto <nombre>` mide por tramo golpes por 10 s, imagen quieta,
  silencio de voz, cambio de la voz respecto al tramo anterior, luz y saturación. Da NO PASA contra los topes de
  `02_prompt/partitura.json`; sin partitura solo informa. `control_previo.py` lo corre cuando el proyecto trae `partitura.json`.
  En seco mide golpes y silencios; la imagen quieta, con fotogramas. El piloto es su caso fallido.
- `herramientas/medir_voz.py` mide tono, intensidad, pausas, velocidad, brillo y nivel de cada línea. Solo informa (no hay cortes
  validados). Una línea con menos de 1,5 s de voz no es medible; el nivel entre líneas se compara sobre la salida cruda del motor.
- `sonido_canal.py` mide la separación voz–música mientras hay voz (norma única en `manual/08`) y toma de cada video el silencio
  antes del remate (`silencio_remate_f`, 6 si no se dice).
- Los topes son hipótesis hasta que el Motor mida las referencias. Estas medidas filtran errores; que la pieza emocione lo dice
  una persona. Los bancos de emoción viven en `video-studio/bancos/{voz,sonido,pose}/`, sin audios ni imágenes (repositorio público).
- **Toda acción con consecuencia física trae su sonido, y sale sola del motor (dueño, 2026-12-14: «cuando entran al agua no hay
  ruido; ¿cómo vas a corregir eso en este y otros videos?»).** El verbo que dibuja la consecuencia deja su marca en `medidas.marcas` y
  `herramientas/sonidos_de_accion.py` la convierte en sonido (tabla MARCA → SONIDO: salpicadura → chapuzón según la fuerza; cámara
  sumergida → ambiente bajo el agua). `sonido_canal.py` suma esos sonidos y **no pasa** si una marca obligada queda muda. Un verbo nuevo
  con consecuencia (pasos, golpe contra algo, objeto que cae) entra con su fila en esa tabla. Las pruebas por tramos también llevan
  sonido: `sonidos_de_accion.py --tramo <eventos.json> <desfase> … --voz … --salida …`. Sonidos sintetizados; los valida un oído humano.

## 0e. Leyes básicas: apoyo, causa y consecuencia (dueño, 2026-12-11)

Textual: «hay acciones y leyes básicas que no estás respetando; por ejemplo, si alguien se tira al agua usualmente es con un
clavado, el agua salpica; si alguien se tira lo hace desde una superficie, no de la nada». Son básicas: no se le llevan al
dueño para que las señale.

Antes de armar una animática, y otra vez antes de presentarla, cada acción del guion por acciones se repasa con estas
cinco preguntas. Si una no tiene respuesta DIBUJADA (no una marca, no una nota de «falta»), la animática no se presenta:

1. **Apoyo.** ¿Sobre qué está parado, sentado o agarrado antes y después? Nadie flota ni aparece: hay suelo, orilla, borde,
   fondo o agua que lo sostiene, y se ve.
2. **De dónde y hacia dónde.** Todo el que entra, sale, cae o se tira lo hace desde un lugar visible hacia otro visible.
3. **Cómo lo haría un cuerpo.** La acción usa el gesto que todo el mundo reconoce (al agua se entra de clavado o de salto;
   se cae con peso; se sube nadando o trepando), con su anticipación.
4. **Qué le pasa al medio.** El agua salpica y hace ondas y burbujas; el fondo levanta sedimento; lo que se suelta cae; la
   luz alumbra algo. Toda acción deja su consecuencia.
5. **Qué les pasa a los demás.** Quien recibe un golpe, un objeto o un susto reacciona.

Si la respuesta pide una pose, un verbo o una pieza de entorno que no existe, eso se pide o se construye ANTES de la
animática; no se presenta con el hueco. Esta lista vale también para el control previo del render (0d).

Qué pasa en cada acción según las leyes físicas, cuánto tarda una caída, la ficha de seis tiempos y los ejemplos resueltos
(tirarse al agua de seis maneras, un objeto que cae al agua, posarse, un codazo, lanzar) están en
`manual/18_fisica_basica_de_las_acciones.md`, con sus fuentes. Lo que existe y lo que no, en `metodo/inventario_de_produccion.md`.

### 0e-1. Quién lo revisa y cuándo (decisión del Motor, 2026-12-11)

El **director de animación** lee el guion por acciones ANTES de la animática, acción por acción, contra las cinco preguntas
de 0e, y además responde: ¿existe el verbo o la pose que lo dibuja? Es lectura de archivos (las escenas `_tNN.json` y la
hoja corta), sin render. Deja su resultado en `07_revision/leyes_basicas.md`: una fila por acción con PASA o con lo que
falta. Sin ese archivo en PASA no se arma la animática. El costo estimado de la lectura se le dice al Motor antes de usarla.

### 0e-2. Devolución: lo que no se puede dibujar bien no se presenta ni se «arregla» (decisión del Motor, 2026-12-11)

Si una acción no se puede dibujar bien con lo que el motor y el banco tienen, Producción no la presenta ni la resuelve
girando o moviendo una pose que no es la suya. Devuelve el paquete al Generador, con copia al Motor, con la lista:

| Acción (tramo y línea) | Qué falta | De qué tipo | A quién va |
|---|---|---|---|
| ejemplo: se tira al agua (t2) | orilla con canto; clavado; salpicadura | superficie · pose · partícula | motor · Creador · motor |

- Lo que falta de **verbo o pose** va en el pedido único al Creador (por el Motor).
- Lo que falta de **motor** (superficie, partícula, deformación, cámara, luz) se le lleva al Motor con su costo estimado.
- La pieza queda detenida en ese tramo hasta que llegue lo pedido; lo demás puede seguir por partes.

## 0c. Producción en masa

Cada vuelta de animática se corre con `herramientas/cadena_animatica.py`, no a mano. La firma del lápiz bumerán, la portada, los subtítulos quemados y la
tarjeta de datos los pone `herramientas/componer_canal.py`; el control es `herramientas/control_encuadre.py`. La voz se corta y se coloca con `herramientas/linea_de_tiempo.py` y los efectos, la percusión y la mezcla salen de `herramientas/sonido_canal.py`. **Nada de eso se copia a
la carpeta del video:** el video solo trae `codigo/video.py` (plantilla `plantillas/video_de_accion.py`). El plan para producir por tandas y con
piezas ya aprobadas está en `metodo/4_produccion_en_masa.md`.

**Del guion animado al video con audio, en cinco comandos (2026-12-05, short 5; 0 créditos):**

1. `python herramientas/cadena_animatica.py <proyecto> <guion> <entorno>`: la animática muda, hasta PASA.
2. `python herramientas/linea_de_tiempo.py <proyecto>`: coloca la voz real. **La animación ya medida no se mueve:** `plan()` deja fijos
   los fotogramas clave y cada línea entra en su hueco, terminando antes de la pausa del golpe siguiente. Si una línea no cabe, se
   aplica el orden de recorte de la dirección (no se regenera voz ni se rehace la animática). Se vuelve a correr el paso 1: debe seguir en PASA.
3. `node render.js <carpeta> <cuadros> <paleta> <entorno> 1 <guion>` (≈ 1,3 s por fotograma).
4. `python herramientas/sonido_canal.py <proyecto> <carpeta>/eventos.json`: efectos, música y mezcla a −14 LUFS.
5. `python herramientas/componer_canal.py <proyecto> <carpeta>/fotogramas --video`: firma, portada, datos y subtítulos; si ya está la
   mezcla, deja también el video con audio en `06_final/`.

Lo que cambia de un video a otro se declara en `codigo/video.py`, sin tocar las herramientas: `ESTILO` (colores de la paleta en tarjetas,
subtítulos y firma), barras de medida en una tarjeta (`"barra:ahora:final"`), `SUBTITULO_DESDE` (un subtítulo que espera), `PICO_PX`,
y en `sonido()`: `musica="tic"`, `tope_bajo_voz` y `niveles`.

## 1. Qué recibe y control de entrada

El paquete P1 a P12. **No se empieza a producir si falta una pieza marcada «bloquea»**; se devuelve con la lista de lo que
falta (regla «ninguna prueba a medias»).

| Control de entrada | Quién |
|---|---|
| El paquete está completo y el prompt pasó `validar_prompt.py` | `jefe-de-produccion` |
| **Las piezas del paquete dicen lo mismo:** cada jugada de la receta coincide con la orden del Motor y con `personajes/JUGADAS.md` (quién la hace, con qué mano). Si difieren, se pregunta al Motor antes de escribir el guion (2026-12-06: la receta daba el agarre a Tin y la orden a Tan) | `jefe-de-produccion` |
| Todo personaje del elenco está en `personajes/REGISTRO.md` con hoja aprobada | `supervisor-de-continuidad` |
| La lista de piezas dice de dónde sale cada una | `jefe-de-produccion` |
| Los pedidos que bloquean están cerrados | `jefe-de-produccion` |

## 2. Los pasos

| Paso | Qué hace | Quién | Con qué | Sale |
|---|---|---|---|---|
| A1 | **Plan de producción:** ruta de cada plano (código, generado o mixto), orden, máquina donde se produce, tiempo | `jefe-de-produccion` | `motor_de_accion/`, cotizaciones | Plan y `costos.md` previsto |
| A2 | **Cotizar** lo que se genere con créditos y pedir el sí del dueño con el número a la vista | Conversación principal | `estimate_*_cost` | Su sí por pieza |
| A3 | **Construir lo que falta** en el motor: entorno del tema, utilería que se rompe, efectos, poses, piezas del universo (pistas, cicatrices) | `director-de-animacion`, `editor-de-video` | `motor_de_accion/` | Piezas nuevas con entrada en `catalogo.json` |
| A4 | **Voz:** generar las líneas (una sola vez), acelerar según el canal, línea de tiempo | `disenador-de-sonido` | `generate_audio`, `postpro.py` | `05_audio/` |
| A5 | **Animar:** guion de la pelea con los tiempos de golpe medidos; cámara; cambios de velocidad | `director-de-animacion` | Motor; estudio de referencias | Guion del video en `guiones/` |
| A6 | **Generar** los planos aprobados con créditos, **una sola vez por pieza** | Conversación principal | `generate_video`, definición cerrada | `04_clips/` |
| A7 | **Sonido:** golpes, choques, explosiones, música si la hay; cada sonido en su fotograma | `disenador-de-sonido` | `sonidos/`, `postpro.py` | Mezcla a −14 LUFS |
| A8 | **Montaje:** render, dato en pantalla, subtítulos quemados y `.srt`, firma, portada en el primer segundo | `editor-de-video` | `render.js`, `ensamblar.py`, `postpro.py` | `06_final/` |
| A9 | **Revisión**, todo bloqueante: fotogramas a 2 f/s, destellos, voz contra guion, color, texto y nombres, continuidad con la hoja de personaje, universo (pista cobrada y sembrada donde dice el brief), «se entiende solo», requisitos del formato uno por uno | `supervisor-de-continuidad`, `director-de-fotografia` | `revisar_fotogramas.py`, `comprobar_destellos`, `revisar_voz.py`, `revisar_color.py`, `revisar_texto.py` | `07_revision/` con firmas; rúbrica puntuada con `puntuar_ficha.py` |
| A9b | **Puerta de presentación (bloquea).** Cada oficio (animación, fotografía, sonido, edición, continuidad) revisa la pieza terminada y firma en `07_revision/firmas.md` sobre el sha256 de ESA pieza; si alguno dice CORREGIR, se corrige y se vuelve a firmar. **Sin `puerta_de_presentacion.py` en PASA no se le presenta nada al dueño ni se le dice «listo para revisar».** **Vía 2, firmas por molde (dueño, 2026-12-05):** una pieza armada solo con partes del banco pasa si cada parte tiene las cinco firmas en `motor_de_accion/banco/firmas.md` sobre el sha256 que el archivo tiene hoy y los controles automáticos (encuadre, destellos, sonoridad, texto) dicen PASA en su `manifiesto_<pieza>.json`, que escribe la cadena y no una persona. Escena nueva, cambio al molde o cualquier parte a medida: los cinco firman esa parte (o la pieza, por la vía 1). En la vía 2 ningún oficio mira la pieza entera | Cada oficio; la corre la conversación principal | `herramientas/puerta_de_presentacion.py <proyecto> <pieza>` | `07_revision/revision_<versión>_<oficio>.md` y `firmas.md` |
| A10 | **Presentar la prueba completa al dueño** (en la conversación de producción) | Conversación principal | — | Su sí, o cambios por `cambios/` |
| A11 | **Entrega al publicador:** carpeta con el código de trazabilidad en el Drive, video, miniatura, subtítulos, `ficha.json` | `editor-de-video` | `entrega.py`, `ENTREGA_YOUTUBE.md` | `08_entrega/` y Drive |
| A11b | **Reporte de publicación** al dueño: qué se consideró, objetivos y cómo se conecta con el anterior y el siguiente. Va antes de pedirle el sí | Conversación principal | `plantillas/reporte_de_publicacion.md` | Reporte en `08_entrega/` (lo secreto, en el Drive) |
| A12 | **Publicación** en privado; pública solo con el sí del dueño a ese video. Un Short público no se reemplaza. La fecha sale del calendario de publicación, que también está en el Google Calendar del dueño con avisos | **Solo** el «Manager de redes sociales y YouTube», con su propio método (regla del dueño, 2026-12-05). Producción no carga, no programa ni abre Studio, y no se lo ofrece al dueño como opción; Keter tampoco (desde el 2026-11-26). Producción termina en A11b y deja la entrega en `COORDINACION.md` | Studio (del Manager) | Enlace y hora en `registro_codigos.md` y en el reporte |
| A13 | **Cierre:** catálogo al día (qué se usó y qué se creó), registro de pistas, `consumo.md`, caso del canal | `jefe-de-produccion`, `supervisor-de-continuidad` | — | Biblioteca y registros al día |
| A14 | **Medición** a 48 horas, 7 y 28 días; vuelve al motor (paso 1) | `director-creativo`, Keter | Studio | Lectura en `estadisticas/datos/`; bitácora de parámetros |

## 3. Bifurcaciones en producción

| Si pasa esto… | Se hace esto | Quién decide |
|---|---|---|
| Una pieza generada sale mal | Se informa qué falló y cuánto cuesta rehacerla; **no se regenera** sin el sí del dueño para esa pieza. Antes se ve si se resuelve en edición o por código | Dueño |
| El código no alcanza la calidad de un plano | Se cotiza ese plano por la ruta generada y se le lleva | Dueño |
| El entorno o un efecto no está a tiempo | Se reutiliza uno de la biblioteca con ese tema y se anota como ajuste (regla de adaptación) | Equipo |
| La revisión encuentra un error de texto, de dato o de identidad | No sale. Se corrige y se vuelve a revisar | Supervisor |
| La revisión encuentra que falta un requisito del formato | No se presenta la prueba; se dice qué falta | Supervisor |
| El tema caduca durante la producción | Regla de adaptación: el hueco hereda otro tema del radar; lo construido queda en la biblioteca | Equipo; se informa al dueño |
| La máquina de producción no está disponible | Se produce por software en la nube (más lento) o se espera; se informa | Jefe de producción |
| El video publicado no se reparte | No se resube. Regla de adaptación (página arrancada, remake con su costo) | Dueño para el remake |
| Aparece un aviso o restricción de la plataforma | Se informa al dueño ese día; el siguiente video no depende de este | Dueño |

## 4. Lo que el equipo de producción devuelve siempre

El video en `06_final/`, la entrega, la revisión firmada, la rúbrica, los costos reales, las piezas nuevas en el
catálogo, el registro de pistas al día y, después, la lectura de Studio.

- **La cabecera de una pieza no se copia de otra (2026-12-11).** El `.pieza.json` se arma desde cero con lo que esa
  escena pide. Copiarla coló el contorno blanco del piloto (`espacio: true`, que se lee como traje) en tres pruebas y
  en L-002. Regla del dueño: Tin y Tan sin trajes especiales. El compilador rechaza `espacio: true` sin
  `traje_autorizado`; para el telón negro solo se escribe `fondo_negro: true`; `herramientas/control_de_traje.py` lo
  revisa dentro del control previo.
