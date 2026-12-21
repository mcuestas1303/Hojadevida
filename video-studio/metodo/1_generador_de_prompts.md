# Método del Generador de prompts — del resultado del motor al paquete de prompt

> **Origen:** pedido del dueño (2026-11-26): «defíneme el método [para] tomar el resultado del motor y generar el prompt y
> los elementos del entregable del Generador de prompts con lo que hemos trabajado hasta ahorita, con base al universo».
> Sigue a `video-studio/MOTOR_DE_CONTENIDO.md` (pasos 1 a 9) y entrega a `metodo/2_produccion_audiovisual.md`.
> Versión 0.2 (2026-12-08: voz por guion entero con estilo por línea, dato palpable, lecturas de Studio al abrir el
> brief y lista de lo que ningún programa comprueba; puerta de métodos del dueño). Probado en parte.

## 1. Qué recibe: el resultado del motor

El Generador no empieza sin estas seis cosas. Si falta una, la pide; no la supone.

| # | Entrada | De dónde sale |
|---|---|---|
| E1 | Lectura vigente de estadísticas del canal | `estadisticas/datos/` (motor, paso 1) |
| E2 | Tema y pregunta validada, con sus hechos y fuentes | Definición del tema (motor, sección 7) |
| E3 | Filtro de políticas de YouTube pasado, renglón por renglón | Motor, sección 5b |
| E4 | Fecha límite y lugar en la tanda | Calendario de temporadas y plan de tanda |
| E5 | Lugar en el universo: hoja y paleta, entorno, conexión que cobra y que siembra, ajuste que aplica | Biblia, registro de pistas, repertorio de ajustes (privados) |
| E6 | Requisitos vigentes del formato y lo que no se mueve | `PARAMETROS.md` del canal |

## 2. Los pasos

| Paso | Qué hace | Quién | Sale |
|---|---|---|---|
| G1 | **Abrir el proyecto** con `nuevo_proyecto.py` y llenar el brief (estadísticas, tema, estrategia, universo, requisitos). **El brief abre con las lecturas de Studio más nuevas que existan en `estadisticas/datos/`** (como mínimo la de 7 días del último video medido y la de 48 h del más reciente; para la versión 2 del piloto: short 4 a 7 días y short 5 a 48 h), con cifra, fecha y fuente, y una fila «¿contradice la orden?» por cada supuesto de la orden. **Si una lectura contradice la orden, se para y se le devuelve al Motor con la cifra antes de escribir nada más; si la lectura no existe, se pide (al dueño o a la lectura diaria) y el paquete no sale** (paso fijo desde el 2026-12-08) | Generador | `00_brief.md` |
| G2 | **Inventario de piezas:** recorrer lo que el video necesita y marcar cada pieza como «existe en la biblioteca», «se adapta» o «no existe» | Generador, con `motor_de_accion/catalogo.json` y `personajes/REGISTRO.md` | Tabla de piezas en el brief |
| G3 | **Resolver lo que no existe** con la tabla de bifurcaciones (sección 4). Lo que bloquea se pide antes de seguir | Generador | Pedidos a otras conversaciones |
| G4 | **Dirección:** público, emoción y arco; guion por segundos con el dato fuerte antes del segundo 5, escrito como pide la sección 2c (voz) y la 2d (dato palpable); coreografía con los tiempos de golpe medidos; cámara; color; sonido | `director-creativo`, `director-de-fotografia`, `director-de-animacion`, `disenador-de-sonido` | `02_prompt/direccion.md` |
| G5 | **Fichas:** técnica (objetivos y requisitos uno por uno), **partitura emocional** (reemplaza al perfil emocional; dueño, 2026-12-07: se copia `plantillas/partitura_emocional.md`, la sección 1 es la curva pedida de la orden del Motor, la sección 2 la escribe el director creativo —en infantil decide la psicóloga— y se deja su copia `partitura.json`; quién llena qué: `MOTOR_DE_CONTENIDO.md`, 9b.3), publicación con título y fuentes | `director-creativo`, `comercial-inteligencia-digital` | `ficha_tecnica.md`, `partitura_emocional.md`, `partitura.json`, `publicacion.md`, `ficha.json` |
| G6 | **Universo:** escribir la conexión que cobra y la que siembra (segundo y zona de pantalla) y anotar la fila en el registro de pistas | Generador, `supervisor-de-continuidad` | Sección del brief; registro (privado) |
| G7 | **Prompt:** el texto de producción, con elenco, entorno, paleta, tiempos y lo que no debe verse | `director-de-prompts` | `02_prompt/prompt.md` |
| G7b | **Datos de la hoja de producción (orden «paquete para Producción», 2026-12-10):** se escribe `02_prompt/datos_de_hoja.json`: escenarios con sus superficies (y si existen en el motor), y por tramo cómo empieza y termina cada personaje, la cámara y cada acción con su ficha de seis tiempos (`manual/18`), su manera, su ancla y su verbo, pose y efecto del inventario de Producción o «no existe: pedir (tipo: qué)». Ningún fotograma se escribe a mano | Generador | `02_prompt/datos_de_hoja.json` |
| G7c | **Animación y fotografía llenan lo suyo** (dueño, 2026-12-11): `director-de-animacion` (manera, anticipación, contacto, recuperación) y `director-de-fotografia` (cámara y luz por tramo), con encargo acotado: leen solo los datos de la hoja, el inventario y su capítulo del manual, y devuelven un archivo corto de aportes que se une por programa. Una pasada; las dudas vuelven como lista. **En espera:** no se ejecuta hasta que el dueño diga el costo y cuál regla manda frente a la del 2026-12-09 | Los dos directores | Aportes unidos en `datos_de_hoja.json` |
| G7d | **Control y armado de la hoja:** `control_de_hoja.py <proyecto>` con 0 errores y `hoja_de_produccion.py <proyecto>`, que escribe `hoja_de_produccion.md` y suma la clave `hoja_de_produccion` a `receta.json` (solo agrega). La lista «hay que pedir» va arriba de la hoja y se le pasa al Motor con el texto en revisión | Generador | `hoja_de_produccion.md` |
| G8 | **Controles:** `validar_prompt.py` (incluye `voz.estilo`, líneas cortas y cifra sin equivalencia en `partitura.json`), `revisar_texto.py` sobre el texto de voz **antes** de que nadie genere, `revisar_titulo.py`, filtro de políticas otra vez sobre el guion final, repaso a mano del texto de voz contra secretos y datos personales (2c, punto 6), control «se entiende solo» | `director-de-prompts`, `supervisor-de-continuidad` | 0 errores, firmas |
| G9 | **Informar al dueño** del paquete: qué decidió el equipo y con qué dato o investigación. No se le pide que elija ni que apruebe el paquete (dueño, 2026-12-05: «no debo elegir nada yo; solo intervengo. Quien elige son las estadísticas y las investigaciones»). Él interviene si quiere, por `cambios/` | Generador | Informe en la conversación; sus ajustes, si los hay |
| G8b | **Cruce con la orden (paso fijo desde el 2026-12-06; no se entrega sin él):** en `receta.json`, cada golpe de `accion.golpes` lleva `parada`, `pega` (`tin`, `tan`, `rival`, o lista si son varios) y `jugada`, escritos desde la orden; el fotograma lo añade Producción. Cuando el rival cambia de tamaño, el último golpe de cada momento lleva además `rival_al_salir` (`crecido`, `de_su_tamano` o `pequeno`), igual que la parte cruzable de la orden (añadido el 2026-12-06: en el piloto la orden lo devolvía a su tamaño en la parada 7 y la receta lo desinflaba en la 9; se vio con el video armado). Un aviso «sin comprobar» del cruce cuenta como falta: se llena el campo. Se corre `python video-studio/herramientas/cruzar_orden.py <orden>.cruce.json --receta <receta.json>` y debe decir PASA. Si la orden no trae su `.cruce.json`, se le pide al Motor y el paquete no sale. Si el cruce falla, manda la orden: se corrige la receta y el prompt, o se le devuelve al Motor con el porqué; nunca se entrega con el reparto cambiado | Generador | `ORDEN <-> RECETA: PASA`, anotado en `COORDINACION.md` con la entrega |
| G10 | **Archivar y entregar:** `archivar_prompt.py`; aviso en `COORDINACION.md` con la ruta | Generador | Paquete entregado al equipo de producción |
| G11 | **Texto en revisión, cerrado y final (regla del dueño, 2026-12-09: la voz no se graba con el texto abierto):** el paquete se entrega como «texto en revisión». El Motor lo revisa y contesta «texto cerrado» o «texto abierto». Solo con «texto cerrado» el Generador declara **«texto final»** sobre un commit con `validar_prompt.py` en verde y se lo dice a Producción con ese commit. Sin eso Producción no pide la toma. Un cambio posterior al texto reabre el ciclo | Generador y Motor | «Texto final» con su commit en `COORDINACION.md` |

### 2b. Por qué existe el paso G8b (fallo del Generador, piloto TIN-EN-L-001)

> **Regla del dueño (2026-12-06, dicha a Producción y transmitida por el Motor), textual:** «lo que no quiero es q
> soluciones solo temas del video sino de una sola vez quien del equipo esta provocando ese porblema por aplicar cierto
> método por ende hay q corregir el método y si no existe crear el sistema o loop».

**Qué falló:** la receta del piloto dio a Tin el «agarre y suelta» de la parada 4, que la orden (fila 4) y
`personajes/JUGADAS.md` dan a Tan, y dejó la parada 8 como «rival flota» cuando la orden y el propio prompt pedían el
toque de Tan. **Por qué pasó:** el reparto se copió a mano de la orden a la receta y quién pega iba solo dentro del
texto de la jugada; `validar_prompt.py` no mira el reparto y ningún control comparaba receta, orden y jugadas. Llegó al
video renderizado y lo encontró continuidad. **Corrección:** el campo `pega` por golpe y el cruce por programa (G8b). El
mismo cruce lo corre el Motor al emitir la orden y Producción antes del render (`MOTOR_DE_CONTENIDO.md`, 9b.1).

### 2c. La voz: cómo se escribe y cómo se pide (paso fijo desde el 2026-12-08)

> Decisiones del dueño del 2026-12-08, en `REGLAS_CEREBRO.md`: voces «aprobadas las dos» (Tin = Puck, Tan = Kore) y,
> sobre el estilo por línea, «Sí, así». Estudio: `estudios/2026-12-08_voz_de_nivel_alto_sin_costo.md`. El Generador
> **escribe** el guion de voz; la toma la genera Producción con su herramienta (método 2). Aquí no se genera nada.

**Alcance:** Tin & Tan en inglés. La línea infantil y cualquier otro universo usan la voz que traiga su orden; si la
orden no la trae, se le pide al Motor.

1. **Un guion, un pedido.** El guion de voz se escribe para pedirse **entero en un solo pedido**, los dos personajes
   juntos y en orden. Si el servicio no devuelve el guion entero, se pide **por pasaje** (en un largo, por bloque),
   nunca por frase. Por eso el guion va en un solo bloque de la receta (`voz`), con las líneas numeradas, y cada
   pasaje se sostiene solo: empieza y termina en frase completa.
2. **Voces:** Tin = **Puck** · Tan = **Kore** (Gemini, nivel gratuito). Van en `ficha.voces` de la receta. No se
   escriben otras voces ni velocidades por línea: el servicio lee el estilo, no un número.
3. **Un estilo por línea,** en inglés, de **dos a cuatro palabras** («curious, leaning in»), **tomado de la
   partitura**: es `voz.estilo` del tramo en `partitura.json`. El Generador no lo inventa ni lo cambia; si la partitura
   no lo trae, se le pide al director creativo y el paquete no sale. Entre una línea y la siguiente cambia al menos
   una cosa del estilo (regla 9 de la partitura).
4. **Cada línea dura 2 s o más de voz: unas nueve palabras o más.** Medida de Producción con la voz nueva (una toma
   de prueba, 2026-12-07: 7 palabras duraron 1,54 s y 9, 2,02 s; las 170 por minuto incluyen las pausas). Es hipótesis
   de arranque: se corrige con la toma real de la pieza (`herramientas/tiempos_de_toma.py`). Una línea más
   corta se une a la vecina o se reescribe. Quedan sin efecto los topes de palabras del piloto 1.
5. **Sin huecos:** ningún tramo sin línea de voz, salvo un silencio escrito a propósito con su duración en la
   partitura. El silencio de voz entre líneas no pasa del tope de la orden.
6. **Qué no entra al texto de voz ni al estilo** (el nivel gratuito lo lee un tercero): ningún secreto del universo
   (nada de la carpeta privada `canales/<canal>/universo/`, ni respuestas selladas, ni claves ni su porqué) y ningún
   dato personal (nombres de personas reales, correos, cuentas, direcciones, datos del dueño). El texto es solo la
   pregunta, el hecho y la equivalencia.
7. **Orden:** el texto pasa `revisar_texto.py --idioma en` y la hoja de hechos **antes** de entregarse; cada pedido
   gasta cuota gratuita (10 al día) y la pieza se genera una sola vez.

### 2d. Dato palpable: ninguna cifra sola (paso fijo desde el 2026-12-08)

> Reglas 3 y 4 de `estudios/2026-12-06_psicologia_del_nicho.md`; obligatorias en la orden del 2026-12-08 (sección 3).

| Dónde | Qué va | Cómo |
|---|---|---|
| **Voz** | La **equivalencia**, no la cifra | En segunda persona («you'd be flying for…»), con un referente que cualquiera lleva encima (su vida, su mano, un vuelo, una caminata). Nunca «tu ciudad» ni nada que suponga quién mira. Como mucho una por parada; un solo referente por tramo de subida |
| **Descripción del video** | Las **cifras exactas**, los **supuestos** de cada equivalencia y las **fuentes** | En `publicacion.md`, una línea por cifra. Si la equivalencia depende de un supuesto nuestro (velocidad del avión, del paso, tamaño del objeto), el supuesto va escrito ahí: así la frase es cierta para cualquiera |
| **Pantalla** | Solo la **cifra protagonista**, donde rija A15 (`PARAMETROS.md`: una cifra por video, dicha y puesta en pantalla; ninguna otra escrita) | Texto exacto en `datos` de la receta. Ninguna otra tarjeta lleva cifra; las demás tarjetas, si las hay, son de palabras |
| **Hoja de hechos** (del Motor) | La **cuenta** y la **fuente** | El Generador no hace cuentas nuevas: usa las del anexo de la orden. Si falta una equivalencia o su cuenta, se le pide al Motor (bifurcación «un dato»): bloquea |
| **`partitura.json`** | `dato.cifra` y `dato.equivalencia` del tramo | Con cifra y sin equivalencia, `validar_prompt.py` da error |

Corregido el 2026-12-08 (el Motor resolvió el choque: manda A15): antes esta sección mandaba la cifra exacta y el
supuesto a una tarjeta por cifra. Una comparación dicha puede llevar un número de escala humana (días, años, horas);
la voz no dice cifras que no se puedan sentir. Cuál es la cifra protagonista y qué comparaciones llevan número lo
fija la orden; donde A15 no rija (otro canal, otra línea), manda el `PARAMETROS.md` de ese canal. Si la orden y
`PARAMETROS.md` no dicen lo mismo, se le devuelve al Motor: el Generador no elige entre los dos.

## 3. El entregable: el paquete de prompt

| # | Pieza | Archivo | Bloquea si falta |
|---|---|---|---|
| P1 | Brief con «Estadísticas en que se basa», tema validado, estrategia, universo y requisitos | `00_brief.md` | Sí |
| P2 | Dirección | `02_prompt/direccion.md` | Sí |
| P3 | Ficha técnica (rúbrica) | `02_prompt/ficha_tecnica.md` | Sí |
| P4 | Partitura emocional (reemplaza al perfil emocional; dueño, 2026-12-07): la curva tramo por tramo y su copia para programas. `validar_prompt.py` las exige llenas y con los mismos tramos; si la orden no trae la curva pedida ni los topes, se le piden al Motor | `02_prompt/partitura_emocional.md`, `02_prompt/partitura.json` | Sí |
| P5 | Prompt validado, con la tabla de hooks de la orden y cada hook escrito en su plano (`metodo/ganchos.md`, sección 6; dueño, 2026-12-21). Si la orden no la trae, se le pide al Motor | `02_prompt/prompt.md` | Sí |
| P6 | Publicación: título con su ficha, descripción con fuentes, portada, **miniatura propia definida** (formato, texto, imagen, porqué y métrica; nunca «un fotograma del video» con subtítulo), etiquetas; la descripción lleva las cifras exactas, los supuestos de cada equivalencia y las fuentes (2d) | `publicacion.md`, `ficha.json` | Sí |
| P7 | Guion de voz y subtítulos (idioma del canal y traducción): guion entero para un solo pedido, voces, un estilo por línea igual al de la partitura, líneas de 2 s o más (2c); por cada cifra, su equivalencia dicha; en pantalla solo la cifra protagonista (2d) | dentro de la dirección y en `voz` y `datos` de la receta; `subtitulos_*.srt` los hace producción | Sí |
| P8 | Lista de piezas: qué se reutiliza de la biblioteca, qué se adapta, qué se construye, con quién lo hace | tabla en el brief | Sí |
| P9 | Pedidos abiertos a otras conversaciones y su estado | `COORDINACION.md` | Sí, si alguno bloquea |
| P10 | Definición de generación, si alguna pieza se genera con créditos: modelo, imagen de arranque, costo cotizado | `03_keyframes/definicion.md` | Solo si hay generación |
| P11 | Licencias y costos previstos | `licencias.md`, `costos.md` | Sí |
| P12 | Fila del registro de pistas y entrada prevista del catálogo | privados y `catalogo.json` | Sí, si el canal tiene universo |

## 4. Bifurcaciones: qué pasa cuando el prompt pide algo que no existe

| Si el prompt necesita… | y no existe… | Se le pide a | Qué se le entrega | Qué devuelve | ¿Bloquea el prompt? |
|---|---|---|---|---|---|
| Un **personaje** | no está en `personajes/REGISTRO.md` | **Creador de personajes** (`metodo/3_creador_de_personajes.md`) | Pedido de personaje (`plantillas/pedido_de_personaje.md`): papel en el universo, público, qué hace en el video, restricciones, cómo se dibuja, fecha | Ficha, hoja aprobada por el dueño, fila en el registro, dibujo en el motor | **Sí** |
| Una variación de un personaje (pose, objeto, expresión) | no está en su ficha | Creador de personajes, o el equipo si es variación permitida | Qué variación y para qué plano | Ficha actualizada | Sí, si toca un rasgo fijo |
| Un **entorno** | no hay uno del tema en el catálogo | Equipo de producción (motor de acción) | Tema, lugar, paleta, qué se rompe, qué pista aloja | `entornos/<id>.js` y entrada del catálogo | No: se construye en producción |
| Una **paleta** | las aprobadas no sirven al tema | `director-de-fotografia`, con estudio | Tema, público, por qué no sirve ninguna | Paleta con medidas y su porqué; el dueño la aprueba | Sí |
| Un **efecto o sonido** | no está en la biblioteca | Equipo de producción | Qué comunica, emoción, referencia medida | Función o sonido nuevo y entrada del catálogo | No |
| Una **forma de moverse** | no hay referencia medida | Keter, con autorización del dueño | Qué video y qué medir | Informe cuadro a cuadro en el Drive | Sí, si el dueño pidió parecido a una referencia |
| Un **dato** | no tiene fuente abierta | `comercial-inteligencia-digital`, o permiso de red, o Keter | El dato y dónde debería estar | Fuente con fecha, o «sin dato» | **Sí**: sin fuente no se afirma |
| Una **pregunta** | no está validada en búsqueda | Motor (pasos 3 y 4) | Los candidatos | Lista de consultas | **Sí** |
| Una **regla del universo** | la biblia no la tiene o la contradice | Dueño, vía `cambios/` | La regla propuesta y qué toca | Su decisión | Sí |
| Una **función de la plataforma** (series, comentario fijado, miniatura) | el canal no la tiene | Regla de adaptación | — | La conexión se lleva dentro del video | No |
| **Créditos** para generar una pieza | no están aprobados | Dueño | Cotización con modelo y número | Su sí para esa pieza | Solo esa pieza |
| Una **herramienta** | no está instalada | Dueño | Qué es y para qué | Su sí | Depende |

Regla general: **lo que toca identidad, hechos o reglas del universo bloquea; lo que es construcción (entorno, efecto,
sonido) viaja como pedido dentro del paquete.**

## 5. Elegir el estilo de dibujo y el tipo de animación (paso G2b; dueño, 2026-12-05)

> Textual: «eso lo decide el Generador de prompts con base a los estilos disponibles y las estadísticas que arrojó el
> motor». Y el 2026-12-05, en esta conversación: «con base [en el] tema del video y nicho elijas el tipo de animación».

Va después del inventario de piezas (G2) y antes de la dirección (G4). Se decide una vez por video y se anota en el brief
(«Decisiones del equipo») con la razón de cada criterio y los estilos descartados.

| # | Criterio | De dónde sale | Qué pesa |
|---|---|---|---|
| 1 | **Disponible** | `canales/<canal>/ESTILOS_DE_DIBUJO.md` (lo mantiene el Creador de personajes) | Solo se elige un estilo del catálogo. Si le falta una pose o el rival, se abre `plantillas/pedido_de_personaje.md`; el estilo sin hojas aprobadas por el dueño bloquea producir ese tramo, no el paquete |
| 2 | **Tema** | Los hechos del video y su forma (A16) | El estilo tiene que ayudar a mostrar el hecho sin cifras (A15, A18): qué explica mejor esa imagen |
| 3 | **Nicho y forma que rinde** | Puntuación y contraste del Motor (`MOTOR_DE_CONTENIDO.md`, 7b): nivel de pago del nicho y cómo se ven los videos que rinden en YouTube sobre ese tema | El aspecto que ese público reconoce; lo que rinde es oferta, se dice así |
| 4 | **Estadísticas del canal** | Lectura por la API (`herramientas/leer_studio_api.py`): retención y vistas interesadas de los videos ya publicados con cada estilo | Cuando haya dos videos o más por estilo, manda este criterio. **Hoy no hay ninguno medido** fuera de `palitos`: se dice y no se inventa |
| 5 | **Cambio visible** (si hay portal, A17) | Director de fotografía: diferencia de luminancia y de trazo entre los dos lados | El cruce tiene que leerse en un teléfono |
| 6 | **Producción** | Catálogo de estilos y `motor_de_accion/` | Si el estilo corre en el motor; una técnica nueva por video |
| 7 | **No repetir** | Los dos videos anteriores | La técnica de llegada no se repite de un video al siguiente |

Lo que el estilo nunca cambia: los rasgos y colores de los personajes, la firma, los subtítulos y las fuentes. Después de
publicar, la fila del video en la lectura de estadísticas lleva su estilo, para que el criterio 4 empiece a tener datos.

## 6. Lo que este método pide y ningún programa comprueba (se revisa a mano y se dice en la entrega)

Que el estilo de cada línea de la receta sea el mismo de la partitura y que esté en inglés · que la equivalencia esté
en segunda persona, que las cifras exactas, supuestos y fuentes estén en la descripción y que en pantalla no haya más cifra que la protagonista (el validador solo ve que la equivalencia exista en `partitura.json`) · que la
cuenta de la equivalencia sea la de la hoja de hechos · que el texto de voz no lleve secretos del universo ni datos
personales (2c, punto 6; la lista de palabras es privada y `armar_prompt.py` no existe todavía) · la duración real de
cada línea (el validador la estima por palabras; la mide Producción sobre la toma) · que las lecturas de Studio del
brief sean las más nuevas y no contradigan la orden (G1) · las reglas de la curva de la partitura (sección 3 de su
plantilla) · los puntos 3 a 5 de la escritura sin referencias hacia atrás. Lo que quede sin programa se nombra en la
entrada de `COORDINACION.md` de cada paquete, con quién lo revisó.

Lo que sí comprueba un programa: la forma de la partitura, `voz.estilo` (que exista, dos a cuatro palabras en letras
sin acento, distinto del de la línea anterior), líneas de cinco palabras o menos (aviso con seis a ocho), tramo sin voz ni silencio escrito y
cifra sin equivalencia (`validar_prompt.py`; sus casos: `python herramientas/probar_validar_prompt.py`, que se corre
cada vez que se toca el validador) y el reparto de golpes (`cruzar_orden.py`).

## 3b. La hoja de producción: lo único que lee Producción (orden del 2026-12-10)

Producción lee tres archivos: `hoja_de_produccion.md`, `receta.json` y `voz_en.txt`. Lo demás del paquete (`02_prompt/`)
queda como registro: no se borra y no se le pide que lo lea. La hoja no lleva porqués, fuentes ni cifras de respaldo.

- **Fuente:** `02_prompt/datos_de_hoja.json`. La hoja se arma por programa; no se corrige a mano.
- **Anclas, no fotogramas:** cada acción se ata a `voz:N`, `voz:N.fin`, `escena`, `escena.fin`, `pieza.fin`, `marca:x` o
  `accion:id` (con `.fin` y ±k). El programa calcula el fotograma y lo marca «estimado»; con las duraciones medidas de la
  voz (`--tiempos`) lo marca «medido».
- **Ficha de seis tiempos por acción** (`manual/18_fisica_basica_de_las_acciones.md`): apoyo antes, anticipación, acción,
  contacto, consecuencia en el medio, recuperación y reacción; más la **manera**, que es de ese personaje.
- **Inventario:** verbo, pose y efecto salen de `metodo/inventario_de_produccion.json`. Lo que falta se escribe
  «no existe: pedir (tipo: qué)», con tipo verbo, pose, superficie, partícula o cámara, y sale listado arriba de la hoja.
- **Lo que el control comprueba:** campos fijos por tramo; que cada tramo empiece como terminó el anterior; que ningún
  objeto cambie de mano sin una acción que lo diga; apoyo en una superficie declarada; salpicadura al entrar al agua y
  sedimento al posarse; anclas válidas; nada de porqués.
- **Lo que ningún programa comprueba:** que la manera sea de verdad la del personaje y que la escena sea interesante. Se lee.
- **Ejemplo:** `plantillas/hoja_de_produccion_ejemplo/` (tres tramos; no es el texto de ninguna pieza).
- **Pendiente, acordado con el Motor:** lugar con nombre propio, conducta, emoción visible y «qué se mira»
  (`historias/manual_de_escritura.md`), y la hoja partida por tramo. Todavía no están en el programa.

### Rangos de tramo: estimados hasta que se une la pieza (Motor, 2026-12-18)

Los `fotogramas` de cada tramo de `partitura.json` son estimados mientras la pieza no está unida. Cuando Producción la une,
mandan los medidos: el Generador reescribe los rangos de todos los tramos y el inicio y largo de cada línea de voz con los
cortes que pasa Producción, antes de cualquier control por tramo, y deja `fotogramas_estado` en «medido». Los tramos sin
corte de render propio se parten por la acción y la voz. Origen: en TIN-EN-L-002 los pedidos del canal se midieron corridos
porque la partitura sumaba 3364 fotogramas y la pieza unida 3505.

## Dónde termina este método (dueño, 2026-11-26)

En la entrega del paquete de prompt validado a producción, anotada en `COORDINACION.md`. El Generador no genera voz, no
construye en el motor, no renderiza y no presenta piezas: eso es el método 2, del Equipo de producción audiovisual.

