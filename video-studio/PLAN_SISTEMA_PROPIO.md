# Plan del sistema propio — llevar el estudio fuera de Claude

> **Versión 0.1 (2026-12-06), borrador del Motor de contenido.** Pedido del dueño, textual: «Luego q dejemos todo
> afinado lo vamos a pasar a un sistema fuera de claude a una web o donde lo decidamos para q vayas construyendo el
> plan y definiendo elementos de arquitectura».
>
> **Qué es esto:** un plan que crece con cada tanda. **Nada de aquí está construido ni decidido**; las decisiones del
> dueño están al final (sección 8). No se instala, no se paga y no se abre ninguna cuenta por este documento.

## 1. Qué quiere decir «fuera de Claude»

Hoy el estudio son cuatro conversaciones (Motor, Creador de personajes, Generador de prompts, Producción) más el
Manager de redes, que se pasan mensajes y escriben en este repositorio. Lo que hace cada una es de tres clases:

| Clase | Qué es | Ejemplos de hoy | A dónde va |
|---|---|---|---|
| **A · Cuenta fija** | Siempre da lo mismo con la misma entrada; no necesita criterio | `puntuar_tema.py`, `barrido.py`, los controles (`control_de_personajes`, `control_de_textos`, `control_de_forma`, `control_empalme`), el render, `sonido_canal.py`, `puerta_de_presentacion.py`, `costo_tanda.py` | Programa que corre solo, sin modelo |
| **B · Criterio** | Leer, comparar, redactar o juzgar una imagen | Comprobar hechos en la fuente, filtro de políticas 5b, escribir la receta, las cinco revisiones, proponer títulos | Llamada a un modelo por API, con entrada y salida fijas, costo medido y registro |
| **C · Decisión del dueño** | Lo que solo él puede autorizar | Gastar créditos, rehacer una pieza, pasar un tope, publicar, ver y aprobar el video | Pantalla de aprobación; nunca se automatiza |

**Regla del plan:** un paso sale de Claude cuando ya es de clase A, o cuando es de clase B con entrada, salida y
control escritos. Lo que todavía se discute en una conversación no está listo para salir. Por eso el camino es el del
inventario (`costos/sistematizacion.md`): subir cada paso de nivel 0–1 a nivel 2–3, y **el sistema propio es el nivel 3
de todo junto**.

## 2. Qué no cambia al salir

Las reglas del dueño (`REGLAS_CEREBRO.md`) pasan al sistema como comprobaciones, no como texto:

- Ningún tema sin estadísticas del canal y demanda medida (las tres puertas de 7b).
- Ninguna pieza se presenta sin pasar la puerta de presentación.
- Gastar, instalar, rehacer y publicar piden el sí del dueño, por acción y con su cifra a la vista.
- Los datos de Studio, los videos, las mezclas y lo privado del universo no salen a ningún sitio público.
- «No debo elegir nada yo; solo intervengo»: el sistema propone con dato, el dueño aprueba o frena.
- Calidad antes que velocidad: ningún paso se automatiza si no cumple Q1 a Q6 (motor 9d).

## 3. Las piezas del sistema (elementos de arquitectura)

| # | Pieza | Qué hace | De dónde sale hoy | Clase |
|---|---|---|---|---|
| 1 | **Tablero del dueño (web)** | Una sola pantalla: qué está en cola, qué espera su sí, cuánto se ha gastado contra el tope, y el video para verlo y aprobarlo | Las cuatro conversaciones y los avisos | C |
| 2 | **Cola de trabajos** | Cada video es una ficha que avanza por estados (tema → hechos → orden → receta → medidas en seco → render → controles → revisiones → aprobado → entregado). Un paso no arranca si el anterior no dejó su salida | `COORDINACION.md` y los mensajes entre conversaciones | A |
| 3 | **Radar y temas** | Barrido programado (jueves), puntuación, caducidad, contraste con YouTube | `barrido.py`, `puntuar_tema.py`, `radar_de_guinos.md` | A, con B para leer lo que no tiene API |
| 4 | **Hechos** | Hoja de hechos por tema: afirmación, fuente, URL, fecha, lo que no se puede decir | Motor, a mano y con agente de comprobación | B + control de que la URL abre y la cita está |
| 5 | **Orden y receta** | De la hoja de hechos a la tabla dato → jugada → consecuencia y a `receta.json` | Motor y Generador (`validar_prompt.py`) | B con esquema fijo; validación A |
| 6 | **Banco de piezas** | Personajes, objetos, entornos, jugadas, sonidos, con medidas y licencia | `personajes/`, `entornos_dibujados/`, `motor_de_accion/banco/` | A (catálogo); crear pieza nueva es B + C |
| 7 | **Motor de render** | De `receta.json` al video: medidas en seco, fotogramas sueltos, render, voz, mezcla | Herramientas de Producción (`componer_canal.py` y demás) | A; es la pieza que más máquina pide |
| 8 | **Controles** | Todo lo que un programa puede rechazar antes de gastar una revisión | Los cuatro controles y la puerta | A |
| 9 | **Revisiones** | Continuidad, animación, fotografía, sonido, edición, sobre hojas de fotogramas y medidas | Subagentes de Producción | B; con molde firmado, se reducen |
| 10 | **Libro de costos** | Tokens, créditos, minutos de máquina y pasadas por video, contra tope y contra resultado | `consumo.md`, `costos/registro.csv`, `costo_tanda.py` | A |
| 11 | **Medida** | Lectura de Studio a 48 h y 7 días; alimenta la siguiente orden | `leer_studio_api.py`, `estadisticas/datos/` (local) | A; los datos se quedan privados |
| 12 | **Entrega y publicación** | Paquete para el Manager de redes; publicar solo con el sí del dueño | `ENTREGA_YOUTUBE.md`, `entrega.py` | A + C |
| 13 | **Almacén** | Tres cajones separados: público (código y métodos), privado (Studio, universo, llaves), pesado (videos, audio, fotogramas) | Repo público + carpetas locales ignoradas | A |

## 4. Los datos: qué hay que fijar antes de construir

Hoy la «base de datos» son archivos Markdown, JSON y CSV. Para salir de Claude, cada uno necesita forma fija:

| Dato | Hoy | Hace falta |
|---|---|---|
| Candidato de tema | CSV de `puntuar_tema.py` (ya fijo) | Nada; es el modelo a seguir |
| Hoja de hechos | Tabla en Markdown | Esquema: afirmación, valor, fuente, URL, fecha, confianza, no decir, frase segura |
| Orden de tanda / de piloto | Markdown por secciones | Esquema por video: paradas, datos, jugadas, guiños, topes |
| Receta | `receta.json` (Generador) | Esquema con versión y validador único |
| Pieza del banco | Carpeta + hoja + `escalas.json` | Ficha única por pieza: medidas, licencia, dónde se usó |
| Revisión | Informe en Markdown | Veredicto, fotogramas, motivo, control que lo habría atrapado |
| Costo | `registro.csv` | Una fila por paso, escrita por el sistema y no a mano |
| Decisión del dueño | Cita en `REGLAS_CEREBRO.md` | Registro: pregunta, respuesta textual, fecha, alcance |

## 5. Fases (cada una se gana con la anterior)

| Fase | Qué se hace | Condición para pasar a la siguiente |
|---|---|---|
| **0 · Afinar (ahora)** | Piloto aprobado, molde firmado, controles completos, herramientas del Motor | Un segundo video de la misma forma sale del molde y **se mide su costo** |
| **1 · Un solo comando** | «Cadena de pieza»: de la receta al video con controles y puerta en un comando; esquemas de la sección 4 | Tres videos seguidos sin tocar el código a mano |
| **2 · Cola local** | La cola de trabajos y el libro de costos corren en la PC del dueño; los pasos B llaman a un modelo por API con costo por llamada | Una tanda completa (3–5 videos) hecha por la cola, con el dueño solo aprobando |
| **3 · Tablero web** | Pantalla del dueño sobre la cola: aprobar, frenar, ver costos y videos | El dueño deja de necesitar las conversaciones para el trabajo de rutina |
| **4 · Fuera de la PC (si hace falta)** | Render y cola en un servidor; almacén separado | Solo si el volumen lo pide; hoy no hay dato que lo pida |

## 6. Lo que no sé todavía

- **Cuánto cuesta el segundo video.** Sin ese número no se sabe si la serie es viable ni qué paso atacar primero.
- **Cuánto criterio queda en las revisiones** cuando hay molde: si un control automático más las hojas de fotogramas
  bastan, o si siempre hará falta un modelo que mire.
- **Qué máquina pide el render en serie.** Hoy un video largo son unos 80 minutos en la PC del dueño; cinco por semana
  caben, cincuenta no.
- **El costo por API de los pasos B** fuera de Claude: no está medido; hoy se mide en «pruebas» de una conversación.
- **Trends «Explorar» y Studio** no tienen lectura automática fiable hoy; siguen siendo paso a mano.
- **La voz:** desde el 2026-12-08 es de Gemini en su nivel gratuito, generada por programa (`herramientas/voz_gemini.py`),
  con respaldo local; tope de 10 pedidos al día. Su calidad en una pieza real y en serie no está probada: nadie la ha
  oído todavía dentro de un video. Qué se puede sistematizar y poner en bucle con los métodos nuevos:
  `costos/sistematizacion.md`, sección 7.

## 7. Riesgos que el diseño tiene que cerrar

1. **Contenido repetitivo o no auténtico** (política de YouTube): producir en masa con molde es justo el caso que la
   plataforma vigila. Cada video necesita dato, guion y pelea propios; el molde es la forma, no el contenido.
2. **Automatizar un sí del dueño.** Ninguna aprobación se hereda de un video al siguiente.
3. **Mezclar lo público con lo privado** al mover los archivos a un servidor.
4. **Perder el porqué.** Las reglas viven hoy en citas del dueño; al pasarlas a código hay que conservar la cita.

## 8. Decisiones que son del dueño (ninguna urge hoy)

| # | Decisión | Cuándo hace falta | Recomendación del Motor, con su razón |
|---|---|---|---|
| 1 | Dónde corre: PC del dueño, servidor o mixto | Antes de la fase 2 | Empezar en la PC: 0 costo fijo y los datos privados no se mueven |
| 2 | Qué modelo y por qué vía hacen los pasos B | Antes de la fase 2 | Decidir con el costo medido de la fase 1, no antes |
| 3 | Si el tablero es web propia o una herramienta ya hecha | Antes de la fase 3 | Sin dato todavía |
| 4 | Presupuesto mensual fijo del sistema | Antes de la fase 2 | Fijarlo contra el costo por video medido en la fase 0 |
| 5 | Si el repositorio sigue público | Antes de la fase 2 | Revisarlo: el sistema guardará más cosas que no deben verse |

## 9. Cómo se mantiene este plan

El Motor lo actualiza al cerrar cada tanda con dos datos: qué pasos subieron de nivel en `costos/sistematizacion.md` y
cuánto costó el video. Cada oficio corrige la fila de sus piezas. Una fase no se declara cumplida sin su condición.
