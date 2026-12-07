# Método del Generador de prompts — del resultado del motor al paquete de prompt

> **Origen:** pedido del dueño (2026-11-26): «defíneme el método [para] tomar el resultado del motor y generar el prompt y
> los elementos del entregable del Generador de prompts con lo que hemos trabajado hasta ahorita, con base al universo».
> Sigue a `video-studio/MOTOR_DE_CONTENIDO.md` (pasos 1 a 9) y entrega a `metodo/2_produccion_audiovisual.md`.
> Versión 0.1. Probado en parte: los pasos existen desde antes; el orden y las bifurcaciones son de hoy.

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
| G1 | **Abrir el proyecto** con `nuevo_proyecto.py` y llenar el brief (estadísticas, tema, estrategia, universo, requisitos) | Generador | `00_brief.md` |
| G2 | **Inventario de piezas:** recorrer lo que el video necesita y marcar cada pieza como «existe en la biblioteca», «se adapta» o «no existe» | Generador, con `motor_de_accion/catalogo.json` y `personajes/REGISTRO.md` | Tabla de piezas en el brief |
| G3 | **Resolver lo que no existe** con la tabla de bifurcaciones (sección 4). Lo que bloquea se pide antes de seguir | Generador | Pedidos a otras conversaciones |
| G4 | **Dirección:** público, emoción y arco; guion por segundos con el dato fuerte antes del segundo 5; coreografía con los tiempos de golpe medidos; cámara; color; sonido | `director-creativo`, `director-de-fotografia`, `director-de-animacion`, `disenador-de-sonido` | `02_prompt/direccion.md` |
| G5 | **Fichas:** técnica (objetivos y requisitos uno por uno), **partitura emocional** (reemplaza al perfil emocional; dueño, 2026-12-07: se copia `plantillas/partitura_emocional.md`, la sección 1 es la curva pedida de la orden del Motor, la sección 2 la escribe el director creativo —en infantil decide la psicóloga— y se deja su copia `partitura.json`; quién llena qué: `MOTOR_DE_CONTENIDO.md`, 9b.3), publicación con título y fuentes | `director-creativo`, `comercial-inteligencia-digital` | `ficha_tecnica.md`, `partitura_emocional.md`, `partitura.json`, `publicacion.md`, `ficha.json` |
| G6 | **Universo:** escribir la conexión que cobra y la que siembra (segundo y zona de pantalla) y anotar la fila en el registro de pistas | Generador, `supervisor-de-continuidad` | Sección del brief; registro (privado) |
| G7 | **Prompt:** el texto de producción, con elenco, entorno, paleta, tiempos y lo que no debe verse | `director-de-prompts` | `02_prompt/prompt.md` |
| G8 | **Controles:** `validar_prompt.py`, `revisar_texto.py`, `revisar_titulo.py`, filtro de políticas otra vez sobre el guion final, control «se entiende solo» | `director-de-prompts`, `supervisor-de-continuidad` | 0 errores, firmas |
| G9 | **Informar al dueño** del paquete: qué decidió el equipo y con qué dato o investigación. No se le pide que elija ni que apruebe el paquete (dueño, 2026-12-05: «no debo elegir nada yo; solo intervengo. Quien elige son las estadísticas y las investigaciones»). Él interviene si quiere, por `cambios/` | Generador | Informe en la conversación; sus ajustes, si los hay |
| G8b | **Cruce con la orden (paso fijo desde el 2026-12-06; no se entrega sin él):** en `receta.json`, cada golpe de `accion.golpes` lleva `parada`, `pega` (`tin`, `tan`, `rival`, o lista si son varios) y `jugada`, escritos desde la orden; el fotograma lo añade Producción. Cuando el rival cambia de tamaño, el último golpe de cada momento lleva además `rival_al_salir` (`crecido`, `de_su_tamano` o `pequeno`), igual que la parte cruzable de la orden (añadido el 2026-12-06: en el piloto la orden lo devolvía a su tamaño en la parada 7 y la receta lo desinflaba en la 9; se vio con el video armado). Un aviso «sin comprobar» del cruce cuenta como falta: se llena el campo. Se corre `python video-studio/herramientas/cruzar_orden.py <orden>.cruce.json --receta <receta.json>` y debe decir PASA. Si la orden no trae su `.cruce.json`, se le pide al Motor y el paquete no sale. Si el cruce falla, manda la orden: se corrige la receta y el prompt, o se le devuelve al Motor con el porqué; nunca se entrega con el reparto cambiado | Generador | `ORDEN <-> RECETA: PASA`, anotado en `COORDINACION.md` con la entrega |
| G10 | **Archivar y entregar:** `archivar_prompt.py`; aviso en `COORDINACION.md` con la ruta | Generador | Paquete entregado al equipo de producción |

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

## 3. El entregable: el paquete de prompt

| # | Pieza | Archivo | Bloquea si falta |
|---|---|---|---|
| P1 | Brief con «Estadísticas en que se basa», tema validado, estrategia, universo y requisitos | `00_brief.md` | Sí |
| P2 | Dirección | `02_prompt/direccion.md` | Sí |
| P3 | Ficha técnica (rúbrica) | `02_prompt/ficha_tecnica.md` | Sí |
| P4 | Partitura emocional (reemplaza al perfil emocional; dueño, 2026-12-07): la curva tramo por tramo y su copia para programas. `validar_prompt.py` las exige llenas y con los mismos tramos; si la orden no trae la curva pedida ni los topes, se le piden al Motor | `02_prompt/partitura_emocional.md`, `02_prompt/partitura.json` | Sí |
| P5 | Prompt validado | `02_prompt/prompt.md` | Sí |
| P6 | Publicación: título con su ficha, descripción con fuentes, portada, **miniatura propia definida** (formato, texto, imagen, porqué y métrica; nunca «un fotograma del video» con subtítulo), etiquetas | `publicacion.md`, `ficha.json` | Sí |
| P7 | Guion de voz y subtítulos (idioma del canal y traducción) | dentro de la dirección; `subtitulos_*.srt` los hace producción | Sí |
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

## Dónde termina este método (dueño, 2026-11-26)

En la entrega del paquete de prompt validado a producción, anotada en `COORDINACION.md`. El Generador no genera voz, no
construye en el motor, no renderiza y no presenta piezas: eso es el método 2, del Equipo de producción audiovisual.

