# Método del Creador de personajes — del pedido al personaje en el elenco

> **Origen:** pedido del dueño (2026-11-26): «si el prompt, según el universo, estipula que hay algún personaje que no
> está creado, entonces deberá darle todos los detalles al creador de personajes; por tanto el creador de personajes
> también debe definir el método». El procedimiento largo, fase por fase, sigue en `video-studio/MANUAL.md`; el afinado
> vuelta a vuelta, en la habilidad `/afinar-personaje`. Este archivo fija la entrada, la salida y las bifurcaciones.
> Versión 0.3 (2026-12-08: la voz y lo que ningún programa comprueba, sección 6; 2026-12-05: la fábrica, sección 5). Caso que lo probó: el rival de Tin y Tan (2026-11-26), creado en dos vueltas.

## 1. Qué recibe: el pedido de personaje

Plantilla: `plantillas/pedido_de_personaje.md`. Sin estos renglones el Creador no empieza:

| Renglón | Por qué |
|---|---|
| Quién lo pide, para qué video o tanda y para cuándo | Prioridad |
| **Papel en el universo:** qué es dentro de la metáfora, de dónde viene, qué quiere, qué relación tiene con los demás | Sin eso es un dibujo, no un personaje |
| Qué hace en pantalla en el primer video (acciones, poses, si habla) | Define la hoja mínima |
| Público medido y canal | Tono, intensidad, color |
| Lo que no puede ser ni parecer (línea editorial, personas reales, marcas, personajes ajenos, público infantil) | Borde |
| Cómo se va a dibujar (código, generado o mixto) y en qué motor | Define el entregable técnico |
| Si tiene nombre en pantalla, voz y sonidos. Si habla: para qué tipo de video (diálogo de personajes, narrador, promocional, infantil) y en qué idioma y universo | Ficha y voz (sección 6) |
| Qué se sabe del dueño: frases textuales, gustos y disgustos ya dichos | Evita vueltas |

## 2. Los pasos

| Paso | Qué hace | Quién | Sale |
|---|---|---|---|
| C1 | **Leer** el pedido, el universo del canal, las fichas de los personajes con los que convive y las estadísticas | Creador | Dudas, si las hay, en una sola tanda |
| C2 | **Concepto:** qué es, en una frase; qué lo hace reconocible en miniatura; qué nunca cambia | `afinador-de-personajes` | Borrador de ficha |
| C3 | **Revisión de atención y público:** para quién está diseñado frente al público medido; qué frena el dedo | `revisor-de-atencion` | Sección de revisión en la bitácora |
| C4 | **Primer dibujo** por la ruta pedida. Por código: 0 créditos. Generado: cotizar y pedir el sí; una generación por pieza | Creador | Imagen o función de dibujo |
| C5 | **Hoja de personaje:** vueltas, poses que el universo necesita (no un catálogo genérico), estados, escala junto a los demás | Creador | `referencias/hoja_vN.png` |
| C6 | **Presentar al dueño** la ficha y la hoja. Sus correcciones se aplican vuelta a vuelta y quedan en la bitácora con su texto textual | Creador | Su sí, o la vuelta siguiente |
| C7 | **Cerrar la ficha:** bloque de identidad, definición para generar o dibujar, medidas, lista de comprobación, lo que nunca cambia, variaciones permitidas, prohibido | Creador | `personajes/<id>/ficha.md` |
| C8 | **Registrar:** fila en `personajes/REGISTRO.md`; carpeta en el Drive | Creador | Personaje disponible para prompts |
| C9 | **Entregar al motor:** función de dibujo o sprites por paleta, poses como datos, entrada en el catálogo | Creador con producción | Personaje usable en la escena |
| C10 | **Avisar** al Generador y al equipo en `COORDINACION.md` | Creador | Pedido cerrado |

## 3. Bifurcaciones

| Si… | Entonces… |
|---|---|
| El personaje es para público infantil | Pasa además por `pedagoga-montessori` y `psicologa-infantil`, y vive en otro estante: nunca se cruza con los de adultos |
| Se dibuja por código | La función es el diseño oficial; la hoja se saca de la misma función que pinta los videos |
| Se genera con IA | Definición cerrada, cotización, sí del dueño, una generación por pieza; se guarda lo descartado aparte |
| Es una persona real | Solo el dueño, con sus fotos; nadie más |
| Se parece a un personaje ajeno | No pasa: se rediseña |
| Es para una marca comercial | Manual de marca primero; lo que la marca no permite va en «prohibido» |
| El dueño corrige el concepto | La vuelta anterior queda como historia en la ficha; la nueva dice qué deja sin efecto |
| El personaje ya existe y solo falta una pose u objeto | No es personaje nuevo: variación permitida, se añade a la ficha |
| El universo necesita que cambie de aspecto según la hoja o la paleta | Se define qué cambia (por ejemplo, la línea) y qué no (rasgos y colores de identidad) |

## 4. Qué devuelve

Ficha, hoja aprobada, bitácora de vueltas, fila en el registro, dibujo en el motor y aviso en coordinación. Un prompt
solo puede usar al personaje cuando están las seis cosas.

## 5. La fábrica: personajes, entornos y universos en lote (2026-12-05)

Pedido del dueño, textual: «Necesito que sistematices la creación de sheets, nuevos personajes y nuevos entornos […]
porque esto lo tenes que estar haciendo solo estamos creando los elemntos para un motor de generación asi que debes
crear en masa y lo mas barato posible». Herramienta: `herramientas/fabrica.py`. **Todo sale por código, a 0 créditos.**
Tiempos medidos y límites: `canales/nostalgia-tin-y-tan/pruebas/2026-12-05_fabrica_de_personajes_y_entornos/informe.md`.

La entrada de cada pieza es **una ficha de datos (JSON)**; la salida, su lámina con la revisión automática escrita encima.
Una lámina de fábrica es un **candidato**: los pasos C6 a C10 (el sí del dueño, ficha cerrada, registro, motor) no se saltan.

| Qué se pide | Ficha | Comando | Sale |
|---|---|---|---|
| Ideas de personaje en cantidad | — | `fabrica.py candidatos <carpeta> <cuántos> <semilla>` | Hoja de contacto y las fichas de todos |
| Un personaje de palitos | forma, color, ojos, accesorios, mano | `fabrica.py personaje <carpeta> <ficha.json>… [--motor]` | Lámina en 4 estilos (tinta, papel, collage, neón): vuelta, gesto, saluda, camina, corre y 4 expresiones; con `--motor`, cabezas por paleta |
| Tin, Tan y el rival al cruzar un portal | `personajes/universos/universos.json` | `fabrica.py universo <carpeta> <universos.json> [id…]` | Lámina por universo. Regla: `personajes/universos/UNIVERSOS.md` |
| Un entorno del motor | id, nombre, temas, ancho, piezas de utilería con posición | `fabrica.py entorno <carpeta> <ficha.json>… [--conservar]` | Lámina: 3 paletas × (con personajes, desde arriba, vacío); con `--conservar`, el `.js` queda en `motor_de_accion/entornos/` |
| Un entorno que ya existe | — | `fabrica.py entorno-existente <carpeta> <id>…` | Su lámina |
| El cartón sobre una foto real | `entornos_reales/fondos.json` | `fabrica.py real <carpeta> <fondos.json> <universos.json>` | Imagen 9:16. Bancos y licencias: `entornos_reales/README.md` |

**La lámina de entorno bloquea (nuevo).** Hasta hoy el dueño veía el fondo solo con el video hecho. Desde ahora ningún
entorno entra a un prompt sin que el dueño haya visto su lámina, igual que la hoja de un personaje. Lo que eso cambia
en los métodos 1 y 2 lo deciden el Generador y Producción.

**Pedido en lote.** En la orden de tanda, una línea por pieza basta si trae: qué es, para qué video, con quién convive,
qué hace (actúa, se rompe o solo está), tamaño junto a Tin y color si ya está decidido. Lo demás lo propone la fábrica.

### Bifurcaciones de la fábrica

| Si… | Entonces… |
|---|---|
| La revisión automática da error (se confunde con Tin, Tan o el rival; dos accesorios se tapan) | No se presenta: se cambia la ficha |
| Da aviso de contraste | Se presenta diciéndolo; el color se cierra midiendo sobre el entorno de la tanda (≥ 3:1) |
| El personaje no es de palitos (animal, objeto que actúa, persona, mascota con volumen) | La fábrica no lo hace: dibujo a medida por código o generación con créditos (cotizar y pedir el sí) |
| Es un objeto que no actúa | Lo dibuja Producción en el motor; el Creador da forma, proporciones y colores medidos |
| El entorno pide curvas, texturas dibujadas o piezas que no están en la utilería | Se escribe a mano en el motor (Producción) o se añade la pieza a la utilería |
| El fondo es real | Solo con fila en `fondos.json` y licencia CC0, dominio público o comercial sin compartir igual |
| Un universo ya fue visitado | Se usa tal como quedó en «Universos visitados»; cambiarlo es rehacer: solicitud de cambio |

## 6. La voz en la ficha y lo que ningún programa comprueba (2026-12-08)

**La voz en la ficha.** El Creador no elige ni genera voces: anota en la línea **Voz:** de la ficha la que el dueño
aprobó, con motor, modelo, nombre de la voz, fecha, **para qué vale** (idioma, universo y tipo de video) y **lo que
sigue sin decidir**. Hoy: Tin = Puck y Tan = Kore, Gemini `gemini-3.8-flash-tts`, nivel gratuito, para la línea en
inglés del universo de origen; otros universos, narrador y línea infantil, sin decidir. Cómo se pide y cómo se mide
está en `manual/16_bancos_de_emocion.md`, sección B.0. Un personaje nuevo que habla no entra al elenco con una voz
«parecida»: entra con `voz: sin decidir` hasta que el dueño la oiga. Nunca se clona la voz de una persona.

**Lo que este método pide y ningún programa comprueba** (lo revisa el Creador a mano y lo dice al firmar):

| Qué pide | Dónde está escrito | Por qué no hay programa |
|---|---|---|
| Que la voz de la pieza sea la de la ficha | Ficha, línea **Voz:** | `control_de_voz.py` compara palabras, no quién las dice |
| Cuándo crece y cuándo cede el rival, sus tamaños intermedios y que el cambio se vea | `personajes/JUGADAS.md`, «Qué está en juego» | `cruzar_orden.py` solo lee el tope de 1,5 y quién pega |
| Que el lápiz cambie de mano a la vista y nunca toque al rival dentro de la imagen | `JUGADAS.md` y la firma del lápiz | El cruce lee el texto de la orden, no la imagen |
| Que un personaje se reconozca en miniatura y no se parezca a uno ajeno | Pasos C2, C3 y C5 | La fábrica mide silueta y color contra el elenco propio, no contra personajes de otros |
| Lo que cambia y lo que no al cruzar a otro universo | `personajes/universos/UNIVERSOS.md` | Se mira la lámina |
| Que una pose del banco se lea al tamaño en que sale en pantalla | `bancos/pose/`, campo `tamano_px` | El campo existe; ningún control lo compara con el tamaño real del plano |
| Que un guiño evoque sin reproducir marca ni persona | `personajes/GUINOS.md` | Es juicio; pasa además el filtro de políticas del motor |

