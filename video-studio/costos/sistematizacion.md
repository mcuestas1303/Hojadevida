# Inventario de sistematización — qué se hace a mano, qué ya es sistema y qué sigue

> Lo lleva el Motor de contenido (`MOTOR_DE_CONTENIDO.md`, sección 9d). Se revisa en cada cierre de tanda.
> **Versión 0.3 (2026-12-08): sección 7 nueva, revisión tras el cambio de métodos; las secciones 1 a 6 son de la 0.2.**
> **Versión 0.2 (2026-12-05; sección 4 y filas de objetos y entornos corregidas por Producción).** Las filas de cada oficio salen de sus respuestas de hoy y de sus métodos; cada oficio
> corrige su tabla. «Sin medir» quiere decir que nadie anotó el costo, no que sea barato.

**Condición de todo escalón (dueño, 2026-12-05):** «Sistematizar y loopear deben ser diseñados de manera que no se pierda
la calidad que ya te dije que buscamos». Ningún paso sube de nivel sin cumplir Q1 a Q6 del motor (sección 9d).

**Niveles.** 0 = a mano y distinto cada vez · 1 = con plantilla o lista · 2 = con programa que alguien lanza ·
3 = automático, con control que avisa solo. La meta no es llegar a 3 en todo: es subir de nivel **el paso más caro**.

## 1. Motor de contenido (investigación y dirección)

| Paso | Nivel hoy | Costo hoy | Siguiente escalón | Estado |
|---|---|---|---|---|
| Barrido de autocompletado y tendencias | 0–2: programas sueltos fuera del repositorio | Sin medir | Subir los programas a `herramientas/` como un solo `barrido.py` con salida fija | **Hecho 2026-12-06:** `herramientas/barrido.py` + `comercial/semillas_barrido.json` (Trends «Explorar» sigue a mano) |
| Lectura de Trends (página, a mano) | 0 | Sin medir | Guion de lectura fijo; conector o clave de API cuando el dueño los tenga | Depende del dueño |
| Contraste con YouTube | 2: programa suelto | Sin medir | Dentro de `barrido.py` | **Hecho 2026-12-06:** `herramientas/barrido.py` + `comercial/semillas_barrido.json` (Trends «Explorar» sigue a mano) |
| Puntuación (7b) | 1: tabla a mano | Sin medir | `puntuar_tema.py`: entra D, M, H, P, E y sale el número (hoy hubo un error de cuenta: 70 por 68) | **Hecho 2026-12-06:** `herramientas/puntuar_tema.py` (CSV de candidatos → tabla con hoy/techo, puertas y caducidad) |
| Comprobación de hechos | 1: tres investigaciones en paralelo con formato fijo | ≈ 0,34 M de tokens los cinco temas (medido hoy) | Reutilizar hojas de hechos entre videos del mismo tema | Hecho una vez |
| Orden de tanda | 1: plantilla | Sin medir | Que los títulos pasen `revisar_titulo.py` en lote | Hecho una vez |
| Cierre de tanda | 2: `costo_tanda.py` + plantilla | — | Añadir vistas y suscriptores para sacar costo por resultado | Sin usar todavía |

## 2. Creador de personajes y entornos

> Corregida por el Creador de personajes el 2026-12-05 con tiempos medidos ese día en la PC del dueño (4 núcleos, con
> otras conversaciones trabajando a la vez). Créditos: 0 en todas las filas. Tokens: sin medir por fila. Detalle y límites:
> `canales/nostalgia-tin-y-tan/pruebas/2026-12-05_fabrica_de_personajes_y_entornos/informe.md`; método 3, sección 5.

| Paso | Nivel hoy | Costo hoy (medido) | Siguiente escalón | Estado |
|---|---|---|---|---|
| Ideas de personaje de palitos | 2: `fabrica.py candidatos` (ficha de datos → hoja de contacto con revisión automática) | 4,5 min los 24 | Que la orden de tanda traiga una línea por pieza | Hecho |
| Lámina completa de un personaje de palitos (4 estilos, 7 poses, 4 expresiones, cabezas para el motor) | 2: `fabrica.py personaje` | 2 a 6 min cada una; 6 a la vez, 8 min | Dibujar más rápido (hoy cada celda tarda segundos) | Hecho |
| Tin, Tan y el rival por universo (portal) | 2: `fabrica.py universo` desde `personajes/universos/universos.json` | 11 min los cuatro (3,5 a 7,5 min cada uno) | Que Producción los lleve al motor (ropa y cabezas por paleta) | Dibujo hecho; falta el sí del dueño y el motor |
| Personaje nuevo con concepto (como el rival) | 1: método 3, vueltas con el dueño | Sin medir (el rival: dos vueltas) | La fábrica da los candidatos de la primera vuelta | Parcial |
| Personaje que no es de palitos (animal, objeto que actúa, mascota con volumen) | 0: dibujo a medida o generación con créditos | Sin medir | Biblioteca de cuerpos (cuadrúpedo, ave, objeto con cara) | Por hacer |
| Objetos de cartón que no actúan | 0: Producción los dibuja en el motor; el Creador da forma, proporciones y colores medidos | Sin medir | Biblioteca de objetos con parámetros | Por hacer (Producción) |
| Entorno del motor | 2: `fabrica.py entorno` (ficha → `.js` del motor → lámina en 3 paletas); 21 piezas de utilería de cajas | 30 a 73 s cada uno; uno de 60 piezas, 48 s | Piezas con curvas y textura; que el contraste se mida solo | Hecho para entornos de cajas |
| Lámina de un entorno que ya existe | 2: `fabrica.py entorno-existente` | 35 a 73 s | Mostrarla al dueño antes de producir (bloqueante) | Hecho |
| Fondo real con el cartón encima | 1–2: `fabrica.py real`; la foto se elige a mano y `suelo`, `alto` y `sol` se ponen a ojo | 52 s las cuatro | Video de fondo (Producción); piso y luz detectados solos | Imagen fija hecha |
| Registrar un personaje nuevo en el motor | 0: hay que editar `escena.html` a mano | Sin medir | Que el motor lea las proporciones y la ropa de la ficha | Por hacer (Producción) |
| Contraste de color | 2: la fábrica lo mide contra las 3 paletas; `revisar_color.py` | Incluido | Medirlo sobre fondo real, zona por zona | Parcial |

## 3. Generador de prompts

> Corregida por el Generador el 2026-12-05. Pasos según `metodo/1_generador_de_prompts.md` (G1 a G10). Única cifra medida:
> 0,61 M de tokens el paquete del short 3 (`registro.csv`). Los shorts 5 y 6 no se anotaron: «sin medir».

| Paso | Nivel hoy | Costo hoy | Siguiente escalón | Estado |
|---|---|---|---|---|
| Estadísticas del canal para el brief (E1, G1) | **3 la lectura** (tarea diaria de Windows desde el 2026-12-05, `lectura_diaria.bat`); el resumen del brief se escribe a mano | Lectura: 0 tokens, ≈ 1 min. Resumen: sin medir | `bloque_estadisticas.py`: de la lectura sale la sección «Estadísticas en que se basa» ya escrita | Lectura diaria: hecha. Bloque: por hacer |
| Demanda del tema en Trends (E2) | 0: página leída a mano en el navegador | Sin medir; lento (la página limita las consultas) | Lo absorbe el `barrido.py` del Motor: el Generador deja de repetirlo y recibe el tema ya medido en la orden de tanda | Depende del Motor |
| Abrir el proyecto (G1) | 2: `nuevo_proyecto.py --redes` | ≈ 0 | `nueva_tanda.py`: abre la carpeta de la tanda con lo común y una hoja por video | Con las plantillas, mié 2026-12-09 |
| Inventario de piezas y pedidos (G2, G3) | 1: tabla de bifurcaciones del método | Sin medir | Que salga de la orden de tanda (sección 4) y del catálogo de entornos y objetos, sin recorrerlo a mano | Depende del catálogo del Creador |
| Estilo y técnica de llegada (G2b) | 1: siete criterios escritos | Sin medir | Una decisión por tanda, no por video | En la orden de tanda |
| Dirección (G4): creativo, fotografía, animación y sonido | 1: cuatro agentes en paralelo, cada uno relee todo el contexto; se funde a mano | **El paso más caro.** Sin medir; 1 688 y 2 240 líneas (shorts 5 y 6); 60–70 % repetido (estimación) | **Común de tanda:** se escribe y se reconcilia una vez; cada video solo aporta su hoja | Plantillas para el mié 2026-12-09 |
| Reconciliar los oficios (G4) | 0: a mano, sección 11 de la dirección | Sin medir; una ronda por video | Una sola ronda por tanda; comprobación automática de choques entre hoja y común en `armar_prompt.py` | Con `armar_prompt.py` |
| Fichas (G5): técnica, perfil emocional, publicación | 1: plantillas llenadas por agentes | Sin medir; ≈ 720 líneas por video | Ficha técnica y perfil en lo común; por video solo título, descripción y fuentes | Con las plantillas |
| Color y contraste (dirección 3b) | 2: `revisar_color.py`; el rival se midió con un guion suelto | ≈ 0 tokens | Subir el guion de medición a `herramientas/` (hoja de personaje → contraste por tamaño y daltonismo) | Por hacer |
| Universo: pistas que paga y siembra (G6) | 0: a mano contra la biblia y el registro de pistas (privados) | Sin medir | Queda a mano a propósito: es lo que cambia en cada video. Va en la hoja de video | — |
| Tablero del mes | 1: HTML editado a mano y republicado | Sin medir | Que se genere del plan de tanda y de `registro_codigos.md` | Por hacer |
| Prompt (G7) | 1: `director-de-prompts` funde los partes | Sin medir; ≈ 770 líneas | `armar_prompt.py`: común + hoja → prompt completo | Mié 2026-12-09 |
| Controles (G8) | 2: `validar_prompt.py`, `revisar_texto.py`, `revisar_titulo.py`, lanzados uno por uno | ≈ 0 tokens | Que `armar_prompt.py` los lance todos y falle si uno falla; añadir la cuenta de cifras en pantalla (A15) | Con `armar_prompt.py` |
| Archivar y entregar (G10) | 2: `archivar_prompt.py`; aviso a mano en `COORDINACION.md` y mensaje al equipo | ≈ 0 | Que archivar escriba la fila de la bitácora y la de `registro.csv` | Por hacer |
| Subir a la rama | 2: guion suelto que funde conflictos de la bitácora | Minutos por subida; choques frecuentes | Bitácora por oficio (un archivo cada uno) para que no choquen | Propuesta al Motor |
| Hoja de video → receta de Producción | 0 | — | Mismo formato en los dos lados: la hoja **es** la receta (regla 3 de 9d) | Depende del formato del lun 2026-12-07 |
| Anotar el costo | 0: no se anotaba | — | Fila por fase en `registro.csv` desde la tanda 02 | Empieza con la tanda 02 |

**Lo que no se sistematiza:** la cifra única, la primera frase contra el gancho, las pistas del universo y el filtro de lo
que no se puede decir. Son las decisiones que distinguen un video de otro.

## 4. Equipo de producción audiovisual

| Paso | Nivel hoy | Costo hoy | Siguiente escalón | Estado |
|---|---|---|---|---|
| Guion de coordenadas (acción, cámara, planos) | 0: a mano (short 5: 304 líneas, ≈ 25 planos) | 11 pasadas de animática (short 5); tokens y minutos sin medir. **Es el paso más caro** | **S3: molde por receta** (≈ 40 líneas → guion) y banco de escenas con parámetros y cámara ya medida | Por hacer; se construye con el short 6 |
| Escena nueva (las que el banco no tiene) | 0 | Sin medir | Escribirla con parámetros desde el inicio; entra al banco cuando pasa en un video real. Tanda 02: «comparar A contra B» y «un objeto se transforma» | Por hacer |
| Vuelta de animática y control | 2: `cadena_animatica.py` (la lanza alguien) con `control_encuadre.py` | ≈ 1 min por vuelta sin hojas; ≈ 1,5 s por fotograma con hojas | Control de color sobre el fotograma (contraste de cada personaje y objeto contra el fondo). Si una acción «se entiende» no se puede medir: queda una vuelta de hojas | Hecho; el control no ve color |
| Voz: cotizar y generar | 1: una cotización y un sí por video | ≈ 3 créditos por video (short 5: 2,9) | **S4:** voces de la tanda cotizadas y generadas juntas, un solo sí | Por hacer |
| Voz: colocarla en la animática | 2: `linea_de_tiempo.py` | 0 créditos; short 5: entró sin mover un fotograma clave | Aviso automático cuando una línea no cabe, con el orden de recorte de la hoja | Hecho; aviso por hacer |
| Capa fija del canal (firma, portada, subtítulos, tarjeta, impactos) | 2: `componer_canal.py` | 0 créditos; render ≈ 25 min por pieza (estimado, sin medir) | — | Hecho; el short 4 sale igual byte a byte |
| Sonido y mezcla | 2: `sonido_canal.py` (banco de 48 efectos, −14 LUFS) | 0 créditos | Elegir efectos desde la receta, no a mano en `video.py` | Hecho; elección a mano |
| Controles de la pieza (destellos, sonoridad, texto) | 2: programas sueltos, lanzados uno por uno | Sin medir | Una sola «cadena de pieza» como la de la animática: render, sonido, unión, controles y puerta en un comando | Por hacer |
| Cambio tardío de forma o color | 0 | Short 5: el rival pasó a fucsia con la animática cerrada → falló el control de destellos y hubo que recomponer | Colores y elenco cerrados en la orden de tanda antes de la animática | Regla ya en la orden |
| Firmas | 1: cinco oficios leen cada pieza completa | ≈ 1,3 M de tokens en dos rondas (short 5); una v1 rechazada duplica el gasto | **Firmas por molde y por escena nueva**; lo ya firmado lo vigila el control. Límite: el control no ve color ni si se entiende | Puerta adaptada el 2026-12-05 (dos vías), con el sí del dueño en la conversación de Producción. La vía 2 se usa cuando existan molde, banco firmado y manifiesto de la cadena |
| Entrega y publicación | 1: reporte por plantilla y entrega escrita en `COORDINACION.md`; publica solo el Manager de redes (regla del 2026-12-05) | Sin medir | Reporte de publicación generado desde `video.py` y la hoja de video | Por hacer |
| Medida de costo | 1: `consumo.md` en prosa | — | Fila por fase en `costos/registro.csv` (S5) | Desde el short 6 |

## 5. Tablero: costo contra objetivo

El objetivo es entrar al Programa de socios lo antes posible; abaratar solo sirve si acerca a ese umbral. Umbrales y
cuentas: `canales/nostalgia-tin-y-tan/plan_programa_de_socios.md` (ojo: según ese plan, los umbrales de entrada suben
el 2027-02-01). En cada cierre de tanda se llena:

| Medida | Línea base (tanda 01) | Tanda 02 | Meta |
|---|---|---|---|
| Videos por semana | 1 a 2 | […] | 3 a 5 |
| Tokens por video | ≥ 1,3 M (solo firmas; resto sin medir) | […] | ≤ 0,5 M de producción + ≈ 0,22 M de paquete |
| Créditos por video | ≈ 3 | […] | ≈ 3 |
| Pasadas de animática | 11 | […] | ≤ 2 con escenas del banco |
| % del video que sale del banco | 0 | […] | Sube en cada tanda |
| Costo por mil vistas calificadas a 7 días | Sin medir | […] | Baja en cada tanda |
| Costo por suscriptor ganado | Sin medir | […] | Baja en cada tanda |
| Avance hacia el umbral (suscriptores y vistas calificadas de Shorts) | En `estadisticas/datos/` (no se sube) | […] | Sube más rápido que el costo |

## 6. Candidatos a sistematizar, en orden (el Motor elige uno por tanda)

**0. Primero (dueño, 2026-12-05): esqueleto nuevo del muñeco y biblioteca de jugadas de pelea** con encadenado
automático (motor 9e). Es el molde de verdad; los candidatos 1 y 2 se retoman sobre él.

1. Molde por receta y banco de escenas (Producción) — **es la mejora de la tanda 02**, junto con las firmas por molde.
2. Común de tanda + hoja de video + `armar_prompt.py` (Generador) — entra en la tanda 02 porque es condición del lote.
3. Biblioteca de objetos y catálogo de entornos con contraste medido (Creador y Producción).
4. `barrido.py` y `puntuar_tema.py` del Motor.
5. Voces por lote con un solo sí.
6. Costo por resultado en `costo_tanda.py` (vistas y suscriptores desde `leer_studio_api.py`).
7. «Cadena de pieza» (Producción, 2026-12-05): render, sonido, unión, controles y puerta en un solo comando.
8. **Voz en ciclo** (pedido del dueño, 2026-12-05: «hay que buscar alternativas para loopear la voz y bajar el costo por
   video sin perder la calidad»): la voz es el único gasto en dinero (≈ 3 créditos por Short). Tres caminos, del más
   barato de probar al más caro: (a) **banco de líneas** — las frases que se repiten en todos los videos se generan una
   vez y se reutilizan; (b) **voces de la tanda en un solo lote** con una cotización y un sí; (c) **otra fuente de voz**
   más barata o local. El Motor investiga (c) y lo entrega como estudio; probarla o instalarla necesita el sí del dueño,
   y ninguna sustituye a la actual sin una comparación a ciegas con el mismo texto.
   **Lectura de Producción (2026-12-05, shorts 4 y 5):** ninguna línea se repite idéntica; solo dos son casi iguales (el
   llamado de Tan a suscribirse y el cierre «As of today» de Tin): fijarlas ahorra ≈ 3 s de ≈ 20 s, del orden de 0,3 a
   0,4 créditos de 2,9 (estimado, sin medir). **El ahorro mayor está en (b) y en no pagar voz que luego se corta**: en
   los shorts 4 y 5 se generaron ≈ 6 s de líneas que después se quitaron. Regla que sale de ahí: el tope de palabras
   por línea se cumple en la hoja de video, antes de generar. Una línea del banco tiene que casar en tono y nivel con
   el lote nuevo: se comprueba de oído (condición Q5).
   **Estudio de (c):** `estudios/2026-12-05_alternativas_de_voz.md`. Hay voces locales con licencia comercial y costo
   cero por video (Kokoro, Chatterbox, Qwen3-TTS); falta la prueba a ciegas contra la voz actual, que necesita el sí del
   dueño para instalar. Varias conocidas (XTTS-v2, F5-TTS) no admiten uso comercial.

## 7. Revisión del 2026-12-08, con los métodos ya cambiados: qué se sistematiza y qué va en bucle

> Pedido del dueño al Motor, textual: «Cuando termines de revisar que hayan actualizado los metodos necesito que revises
> que se puede sistematizar o cosntruir en loops para producción en masa». Se hizo después de abrir la puerta de métodos
> (`COORDINACION.md`). **Nada de esta sección está construido salvo lo que dice «ya es programa».** Los costos que no
> llevan cifra están sin medir. Las secciones 1 a 6 no se reescribieron: esta dice qué cambió sobre ellas.

### 7.1 Qué cambió con la puerta de métodos

| Paso | Antes | Ahora | Efecto para producir en serie |
|---|---|---|---|
| Voz | ≈ 3 créditos por Short, una cotización y un sí por video, líneas sueltas | `voz_gemini.py`: 0 créditos, el guion entero en un pedido, estilo por línea desde `partitura.json` | El candidato 8 («voz en ciclo») queda resuelto en costo. **Tope nuevo:** 10 pedidos gratuitos al día; a 1–4 por video caben de 2 a 10 videos al día. Falta oírla en una pieza real |
| Forma de la voz | Se descubría al oír la pieza | `control_de_voz.py`: línea mínima de 2 s y silencio de voz de 1,5 s | El fallo de la versión 1 del piloto ya lo rechaza un programa |
| Emoción y ritmo | Perfil por elemento, revisado a mano | Partitura por tramo con copia `partitura.json`; `partitura_medida.py` y `control_previo.py` miden contra topes comunes (`topes_de_arranque.json`) | Hay un dato único del que pueden salir la voz, la receta y los controles |
| Paquete | `validar_prompt.py` no miraba la voz | Pide `voz.estilo`, línea mínima, tramo sin voz ni silencio escrito y cifra sin equivalencia | Un error de guion ya no cuesta un pedido de voz |
| Orden del Motor | Texto | `cruzar_orden.py` cruza la orden con el reparto de jugadas antes de emitirla | El Motor no pide una jugada que el personaje no puede hacer |

### 7.2 Lo que sigue a mano y ya se puede volver programa (cuenta fija, sin criterio)

Orden por lo que destraba, no por facilidad. «Dueño del paso» es quien lo construye; el Motor no escribe herramientas ajenas.

| # | Qué | Hoy | Programa propuesto | Dueño del paso | Por qué importa en serie |
|---|---|---|---|---|---|
| 1 | Línea de tiempo desde la toma de voz | **Ya es programa (Producción, 2026-12-08):** `herramientas/tiempos_de_toma.py` deja `05_audio/tiempos_de_toma.json`; probado solo en la toma de prueba (13 s, menos de 1 min). Falta: que el guion del motor lea ese archivo en vez de tiempos escritos a mano | De `toma_voz.json` y la toma salen los fotogramas de cada línea | Producción | Es el paso que une voz y render; a mano no escala y es donde se cuela el error |
| 2 | Reglas de la curva de la partitura (sección 3 de la plantilla) | A mano; la plantilla lo dice como pendiente | Revisión de `partitura.json`: una emoción por tramo, intensidad que no se repite más de dos veces, todo 5 precedido de freno, dos picos como máximo, cambio de estilo de voz entre líneas | Generador (dentro de `validar_prompt.py`) | Son cuentas sobre un JSON; hoy gastan una firma |
| 3 | Equivalencias y renglones de la descripción | El Motor hace las divisiones a mano (anexo A de la orden) y el Generador las copia | De la hoja de hechos (valor, unidad, supuesto, fuente) salen la equivalencia calculada y el renglón de `publicacion.md` | Motor (hoja de hechos con forma fija) y Generador | Una cifra copiada a mano tres veces es el error más probable de un canal de datos |
| 4 | Partitura → receta | Dos archivos escritos por dos oficios con los mismos tramos | La receta toma tramos, voz y duraciones de `partitura.json`; solo añade jugadas y cámara | Generador y Producción | Quita una copia y un cruce a mano por video |
| 5 | Cadena de pieza en un comando | Programas lanzados uno por uno (candidato 7) | Voz en seco → control de voz → medida en seco → `control_previo` → render → sonido → controles → puerta; se detiene en el primer NO PASA y en todo lo que pide el sí del dueño | Producción | Es la condición de la fase 1 del plan del sistema propio |
| 6 | Bloque «Estadísticas en que se basa» | Se resume a mano de la lectura diaria | `bloque_estadisticas.py` (ya estaba pedido en la sección 3) | Generador | La lectura ya es automática; el resumen no |
| 7 | Bitácora de coordinación | Un solo `COORDINACION.md` donde escriben cuatro conversaciones | Un archivo por entrada o por oficio | Motor propone; cada oficio lo adopta | Medido hoy: dos choques al subir en una sola tarde con tres oficios escribiendo |
| 8 | Puerta de métodos | Tabla en la orden, revisada a mano por el Motor | Lista en JSON por orden (fila, oficio, ruta, prueba) que lee la «puerta de entrada» del jefe de producción | Motor | Hoy la revisión costó varias vueltas de mensajes; con lista fija es una lectura |
| 9 | Costo por paso | `consumo.md` en prosa; `registro.csv` a medias | Cada programa de la cadena escribe su fila (minutos, pedidos, tokens si los hay) | Todos | Sin este número no se sabe qué atacar; es lo que falta desde la versión 0.1 |

### 7.3 Los bucles (lo que se repite solo, con su freno)

Un bucle solo vale si tiene **condición de parada, tope de vueltas y a quién avisa**. Ninguno pasa por encima de un sí del dueño.

| Bucle | Qué repite | Se detiene cuando | Tope | Estado |
|---|---|---|---|---|
| **De la semana (Motor)** | Barrido → puntuación → candidatos con caducidad → hoja de hechos del elegido | Hay un tema que pasa las tres puertas, o ninguno (se dice «esta semana no hay») | Una vez por semana; Trends «Explorar» sigue a mano | `barrido.py` y `puntuar_tema.py` existen; falta programarlos como la lectura diaria |
| **De la pieza (Producción)** | Medida en seco → corregir la receta → medir | `control_previo.py` dice LISTO PARA EL RENDER | El método ya dice: a la tercera corrección igual se para y se busca qué método la provoca | Existe a mano; se cierra con la cadena del punto 5 |
| **De la medida (Motor)** | Lectura diaria → a 48 h y a 7 días de cada video, llenar la sección 4 de su partitura («sube / plana / cae») → proponer cambio de topes | Cada video tiene sus dos lecturas | Los topes cambian solo por decisión anotada, nunca solos | La lectura diaria existe; el paso a la partitura no |
| **Del molde (el más grande)** | Una forma de video que ya pasó se vuelve receta con huecos: el Motor entrega otra hoja de hechos y sale otro video | Cada video trae pregunta, datos, remate y pelea propios | Firmas solo de lo nuevo (firmas por molde, regla del 2026-12-05) | No existe. **Primer candidato: «comparación de tamaños»** (paradas con fondo, equivalencia y reacción del rival), si la versión 2 del piloto pasa y se mide bien |
| **Del lote** | Voces, firmas y controles de varios videos de la misma forma, juntos | Se acaba la cuota de voz del día o el tope de la tanda | 10 pedidos de voz al día | La voz ya lo permite; la cola de trabajos no existe (fase 2 del plan) |

### 7.4 Lo que no se sistematiza ni se pone en bucle

- **El sí del dueño:** gastar, instalar, rehacer, publicar, ver y aprobar. No se hereda de un video al siguiente.
- **Lo que distingue un video de otro:** la pregunta abierta, el remate y su equivalencia más personal, la primera frase,
  los guiños del universo, las claves de estructura y de número (motor 9i) y lo que no se puede decir.
- **Comprobar un hecho en su fuente.** Un programa puede ver que el enlace abre; que la cifra diga lo que decimos lo lee alguien.
- **Oír la voz y ver la pieza.** Los controles filtran errores; que emocione lo dice una persona y después la retención.
- **Publicar:** solo el Manager de redes.

### 7.5 Dónde está el cuello hoy (lectura del Motor, con lo medido)

- **No es la máquina ni la voz.** Un largo son ≈ 80 min de render en la PC del dueño y la voz da para 2 a 10 videos al día.
- **Es el trabajo de criterio por video:** firmas (≈ 1,3 M de tokens en dos rondas en el short 5), el guion de coordenadas
  a mano (11 pasadas de animática en el short 5) y la coordinación entre conversaciones. Eso lo ataca el **molde**, no más programas sueltos.
- **Lo que no sé:** cuánto cuesta el segundo video de una misma forma. Sigue sin medirse y es la condición de la fase 0 del
  plan del sistema propio. Todo orden de prioridad de esta sección es hipótesis hasta tener ese número.

### 7.6 Orden que propone el Motor (uno por tanda, como manda la sección 6)

1. **Con la versión 2 del piloto, ahora:** medir el costo de cada paso (punto 9) y construir solo lo que la propia pieza
   obliga: la línea de tiempo desde la toma (punto 1). No se construye nada más antes de tener la pieza: cambiar herramientas
   y pieza a la vez impide saber qué mejoró.
2. **Si la versión 2 pasa:** volver su forma un molde de «comparación de tamaños» y hacer con él un segundo video. Ese
   segundo video da el número que falta.
3. **Después:** cadena de pieza en un comando (punto 5), y las cuentas de la partitura y de las equivalencias (puntos 2 y 3).
4. **Cuando haya tres videos seguidos sin tocar el código a mano:** cola de trabajos local (fase 2 del plan).

**Riesgo que no se mueve:** producir en serie con un molde es justo lo que YouTube vigila como contenido repetitivo o no
auténtico (`PLAN_SISTEMA_PROPIO.md`, sección 7). El molde es la forma; cada video necesita dato, guion y pelea propios, y
eso se comprueba en el filtro de políticas (motor 5b) de cada pieza, no una vez por serie.
