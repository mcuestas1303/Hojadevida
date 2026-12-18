<!-- Copia archivada. Se edita en proyectos/2026-12-09_tin_y_tan_how_deep_is_the_ocean/02_prompt/prompt.md y se vuelve a archivar. -->
# Prompt de video para redes — How Deep Is the Ocean, Really? (océano profundo)

> **Guion 2 (aprobado por el dueño el 2026-12-17).** La voz y las acciones de las tomas 4 a 8 son las del guion 2: 20 líneas, toma `05_audio/toma_voz_g2.wav`. Tin y Tan van con su aspecto de base, sin traje ni protección, y la presión, el frío o el peso no cambian sus cuerpos: el efecto se ve en el farol y en el entorno. Las tomas 6 y 7 se parten en producción (6a, 6b; 7a, 7b, 7c). La versión anterior queda en `v1_prompt.md`. Sin reescribir todavía: encuadres, duraciones por toma y la tabla de la sección 6, que siguen con los tiempos de la versión anterior.

Paquete del Generador de prompts para TIN-EN-L-002, el segundo largo de Tin & Tan. La orden es `comercial/2026-12-09_orden_video_oceano_profundo.md (v2.1, secciones 10 y 11)`; los hechos,
`comercial/2026-12-09_hechos_oceano_profundo.md`; la curva es `partitura_emocional.md` y `partitura.json`; la hoja ejecutable es `../receta.json`. Este prompt
dice lo mismo en prosa, tramo por tramo. **Si este texto no coincide con la partitura o con la receta, mandan ellas y se
avisa al Generador.** **Versión 2.1, texto final (el paso 8 lleva la línea 16 de Tin):** la historia va sobre el círculo de ocho pasos (orden, sección 10) y cada toma dice
qué paso es. Los fotogramas son estimados y los fija la toma nueva; Producción
ancla las acciones a los números de línea (`metodo/guion_por_acciones.md`). El dueño ve una animática antes de que se
pinte nada; las voces ya las aprobó. La toma nueva necesita su sí y la pide el Motor.

## 1. Ficha técnica

- **Proyecto:** 2026-12-09_tin_y_tan_how_deep_is_the_ocean
- **Tipo:** otro
- **Número:** —
- **Serie:** ninguna
- **Objetivo de aprendizaje:** no aplica
- **Generador:** ninguno: dibujo por código con el motor de acción (`motor_de_accion/`, `FORMATO=16x9`) y el guion por acciones, y voz de Gemini en el nivel gratuito (Tin = Puck, Tan = Kore), generada por Producción
- **Aspecto:** 16:9
- **Duración total:** 94,7 s (2842 fotogramas a 30 f/s, estimados; la orden pide 80 a 105 s)
- **Resolución de borrador:** 960x540 a 30 f/s
- **Resolución final:** 1920x1080 a 30 f/s, H.264
- **Precio por segundo:** 0 (render propio y voz gratuita; 0 créditos)
- **Intentos estimados por toma:** 1
- **Código previsto:** TIN-EN-L-002; dos recortes verticales previstos, sin código hasta que el Motor lo asigne
- **Publicación:** la decide el dueño después de ver la pieza; la hace el Manager de redes

## 2. Elenco

| Personaje | Papel en este video | Vestuario | Referencia que se sube |
|---|---|---|---|
| @tan | Dibuja su mapa (8 líneas). Pierde el lápiz en el tramo 2, despega el farol de su hoja en el 4, recoge el lápiz en el 7, dibuja y dobla la hoja en el 8, lanza el lápiz en el 9 y dice la única invitación a suscribirse | Base | personajes/tan/referencias/ |
| @tin | Presume que ve el fondo (8 líneas); tumba el lápiz sin agarrarlo; apuesta una vez más; deja de adivinar en el tramo 6; encuentra el lápiz; en el tramo 10 dice, seco, lo único que sí ve desde ahí (línea 16) | Base | personajes/tin/referencias/principal_tin_y_tan.png |

Nadie más: sin rival y sin secundarios (orden, sección 2). Ninguna criatura. Objetos: `lapiz` (herramienta, nunca arma;
es de Tan: cae al agua en el tramo 2 y vuelve a su mano en el 7; nunca pasa por la mano de Tin), `hoja_de_tan` (el mapa),
`farol_dibujado` (ya dibujado en la hoja; Tan lo despega y es la única luz bajo los mil metros) y `regla_de_profundidad`
(siempre en pantalla). Técnica de los dos: trazo de palitos con borde de tijera hasta el doblez;
después, trazo de cuaderno con el mismo diseño, como en el piloto. Ningún personaje sostiene una pose más de 1,5 s.

## 3. Idea en una línea

Tin presume que ve el fondo del mar y, por demostrarlo, le tumba el lápiz a Tan. Bajan por él: el lápiz cae más rápido
que ellos y aparece clavado en el punto más hondo que se ha medido; con el lápiz en la mano, el mapa de Tan sale casi
en blanco. Arriba otra vez, en el mismo sitio, Tin ya no dice que ve el fondo.

## 4. Estilo global

La pieza se dibuja por código; este bloque fija el aspecto para el motor y para cualquier pieza que produzca el Creador.

```text
Two hand-drawn stick figures chase a dropped pencil down through the ocean in one continuous descent, from full
daylight at the surface to the deepest point ever measured. The characters are flat, opaque, bold-outlined paper
cut-outs with a thin white scissor edge. The water is one background that darkens inside the shot, from clear blue to
near-black #06121F; below the dark line the only warm light is a small lantern peeled off a drawn page (#FFC83D), and
far below it the falling pencil is a tiny glint. A vertical depth ruler stays on the right edge for the whole film, on
a true linear scale, so the sunlit zone is a thin sliver at the top. Cardboard trench walls and a flat seabed with a
small puff of silt. No creatures. After the last fact the page folds from right to left and the world becomes a
pencil-drawn notebook: a seafloor map left almost entirely blank. The last shot repeats the framing of the first shot,
now drawn in pencil. Calm, slow, quiet; wonder, never fear. 16:9, 1920x1080, 30 fps. Opening and closing frame: flat
paper tone #F3E9D2, no border, no texture.
```

**Negativo global:**

```text
jump scare, monster, sea creature with teeth, glowing eyes, horror lighting, sudden cut to black, sudden loud sound,
submersible, shipwreck, implosion, crushed body, pain, blood, pure white full-screen frame, more than 3 flashes per
second, a flash or light burst at the fold, logos, brand names, real people, flags, watermark, a logarithmic or
stretched depth ruler, any number on screen other than the ruler marks and "≈ 10,935 m", any year or source on screen,
text not listed in section 12, photo-realistic characters, pencil used as a weapon, a still final shot
```

## 5. Escenarios

- **tono_plano:** cuadro lleno de `#F3E9D2`, sin borde, textura, rayas ni margen. Solo en la apertura y en el último fotograma.
- **superficie:** la línea del agua con luz plena; cielo arriba, azul claro abajo. Tan sentado al borde con su hoja, Tin de pie. El tramo 10 repite este encuadre en cuaderno.
- **zona_con_luz:** azul que se apaga a la vista dentro del plano.
- **oscuridad:** el neutro oscuro `#06121F`; solo se ve el círculo del farol y la regla.
- **abismo:** igual de oscuro; el círculo de luz más chico.
- **fosa:** paredes de cartón a los dos lados, apenas tocadas por la luz.
- **fondo:** suelo plano; una nubecita de sedimento al posarse.
- **cuaderno:** desde el doblez: la hoja clara con un mapa del fondo casi todo en blanco y la regla dibujada a lápiz.
- **superficie_en_cuaderno:** la superficie del tramo 1, misma composición, dibujada a lápiz.

**Color con intención:** dos neutros (`#06121F` y `#F3E9D2`) y un acento (`#FFC83D`, la luz del farol). El acento es lo
que ellos llevan y ocupa menos cuadro cuanto más hondo: el color cuenta la profundidad. Hipótesis; lo mide Producción.

**La regla de profundidad:** a la derecha, todo el video; lineal de 0 a ≈ 10,935 m; la zona con luz mide ≈ 1,8 % del
largo; un marcador muestra dónde van ellos y el lápiz es el segundo marcador, siempre más abajo; el fondo está dibujado desde
el primer segundo. Es el hecho principal de la pieza.

## 6. Tomas

Las etapas del círculo de ocho pasos, nombradas tal cual, y las tomas de cada una:

| Paso | Etapa del círculo | Frase de la etapa | Tomas |
|---|---|---|---|
| 1 | You (Tú) | un personaje está en su zona de comodidad | 1 |
| 2 | Need (Necesidad) | pero quiere algo | 2 |
| 3 | Go (Ir) | entra en una situación desconocida | 3 |
| 4 | Search (Buscar) | se adapta a ella | 4, 5, 6 |
| 5 | Find (Encontrar) | consigue lo que quería | 7 |
| 6 | Take (Tomar) | paga un precio alto por ello | 8 |
| 7 | Return (Volver) | regresa a su situación conocida | 9 |
| 8 | Change (Cambiar) | habiendo cambiado | 10 |

En cada toma, «Etapa del círculo» es el nombre y la frase tal cual; «Qué representa aquí» es la explicación para esta pieza.

Una toma por tramo de la partitura. Las líneas van numeradas de 1 a 16; en cada toma se dice qué líneas caen en ella.

### Toma 1 — Paso 1 · You (Tú): Tan dibuja, Tin presume

- **Duración:** 5,0 s
- **Personajes:** @tan, @tin
- **Método:** edición
- **Escenario:** superficie
- **Encuadre:** sujeto al 50 % del alto del cuadro; la regla de profundidad en cuadro, a la derecha; fotogramas 0 a 150 (estimados)
- **Cámara:** fija en la superficie; es el encuadre que vuelve en la toma 10, sin cortes bruscos (ritmo: acelera; intensidad 3 de 5; objetivo de 4 cambios de imagen por 10 s)
- **Etapa del círculo:** 1 · You (Tú): un personaje está en su zona de comodidad
- **Qué representa aquí:** el mundo conocido de los dos: Tan dibuja su mapa y Tin está seguro de que ve el fondo; es lo que se compara al final
- **Acción:** Cada uno en su sitio: Tan dibuja un mapa del fondo del mar y Tin asegura que el fondo se ve desde arriba. El lápiz bumerán baja del cielo y Tan lo atrapa; sin levantar la vista se pone a dibujar en su hoja, sentado al borde del agua. Tin, de pie, hace visera con la mano, mira hacia abajo hinchado de seguridad y, al decir «from here», arranca a señalar con todo el brazo. La imagen dice lo que la voz no: Plano medio sobre la línea del agua, luz plena: ESTE ENCUADRE VUELVE EN EL TRAMO 10. La hoja de Tan se lee de un vistazo como un mapa del fondo recién empezado (la voz no lo dice: lo dice la imagen), con un farolito ya dibujado en una esquina. La regla de profundidad está entera a la derecha desde el primer segundo, con el fondo dibujado abajo y lejísimos: el público ve lo que Tin no. Técnica: real con cartón encima. Pedidos del canal: A16, A18.
- **Audio:** Tin, línea 1 (cocky, bright): "How deep can the ocean be? I can see the bottom from here!" Música y efectos: MUS-E09-3: percusión del canal, abierta y sin resolver; agua en superficie.
- **Referencia:** —

### Toma 2 — Paso 2 · Need (Necesidad): el lápiz se va al agua

- **Duración:** 6,7 s
- **Personajes:** @tan, @tin
- **Método:** edición
- **Escenario:** superficie
- **Encuadre:** sujeto al 45 % del alto del cuadro; la regla de profundidad en cuadro, a la derecha; fotogramas 150 a 350 (estimados)
- **Cámara:** fija en la superficie; solo al final se inclina hacia el agua, tras el lápiz, sin cortes bruscos (ritmo: acelera; intensidad 4 de 5; objetivo de 5 cambios de imagen por 10 s)
- **Etapa del círculo:** 2 · Need (Necesidad): pero quiere algo
- **Qué representa aquí:** Tan pierde el lápiz con el que dibujaba; ya no pueden quedarse arriba
- **Acción:** Por señalar el fondo, Tin le tumba el lápiz a Tan. El lápiz se hunde antes del segundo 5: hay que ir por él. El brazo de Tin, al señalar, le pega en el codo a Tan: el lápiz salta de su mano y cae al agua (Tin nunca lo agarra). Los dos lo miran hundirse. Tan mira su mano vacía, la hoja a medio dibujar y después a Tin. Tin traga saliva y se tira primero; Tan guarda la hoja y se tira detrás. La imagen dice lo que la voz no: El lápiz cruza la línea del agua en el corte de tramo (segundo 5) y baja derecho, pegado a la regla: desde aquí el lápiz es el segundo marcador de la regla, siempre más abajo que ellos. La mano vacía de Tan y el mapa sin terminar, en primer plano un instante. Técnica: real con cartón encima. Pedidos del canal: A5, A7, A16, A18.
- **Audio:** Tan, línea 2 (stunned, sharp): "My pencil! I was mapping the seafloor with that, Tin." Música y efectos: MUS-E04-4: la percusión se corta en seco al caer el lápiz; queda el agua.
- **Referencia:** —

### Toma 3 — Paso 3 · Go (Ir): detrás del lápiz, donde la luz se apaga

- **Duración:** 10,1 s
- **Personajes:** @tan, @tin
- **Método:** edición
- **Escenario:** zona_con_luz
- **Encuadre:** sujeto al 40 % del alto del cuadro; la regla de profundidad en cuadro, a la derecha; fotogramas 350 a 654 (estimados)
- **Cámara:** baja con ellos, sin cortes bruscos (ritmo: acelera; intensidad 3 de 5; objetivo de 4 cambios de imagen por 10 s)
- **Etapa del círculo:** 3 · Go (Ir): entra en una situación desconocida
- **Qué representa aquí:** cruzan el umbral: se tiran al agua y la luz se apaga; abajo las reglas son otras
- **Acción:** Se tiran detrás del lápiz, que cae más rápido que ellos. Donde se apaga la luz Tin cree que ya llegaron: va menos del dos por ciento del camino. Tin nada hacia abajo con ganas y frena contento, buscando el lápiz en el suelo que no hay; al mirar la regla se le caen los hombros. Tan señala la marca de la regla con el dedo (ya no tiene lápiz con qué señalar). La imagen dice lo que la voz no: El azul se apaga a la vista dentro del plano. En la regla, la zona con luz es una rayita arriba; el lápiz ya va muy por debajo de ellos y se sigue alejando. Técnica: real con cartón encima. Pedidos del canal: A4, A7, A16, A18.
- **Audio:** Tin, línea 3 (hopeful, breezy): "It's getting dark. So this is the Hades zone, right?" / Tan, línea 4 (bright, teasing): "Not even close! That's just where the sunlight fades. Less than two percent of the way." Música y efectos: MUS-E04-3: la percusión vuelve con una capa menos; el agua se oye más lejos.
- **Referencia:** —

### Toma 4 — Paso 4 · Search (Buscar) (1): lo pierden de vista

- **Duración:** 9,6 s
- **Personajes:** @tan, @tin
- **Método:** edición
- **Escenario:** oscuridad
- **Encuadre:** sujeto al 45 % del alto del cuadro; la regla de profundidad en cuadro, a la derecha; fotogramas 654 a 943 (estimados)
- **Cámara:** baja con ellos, sin cortes bruscos (ritmo: frena; intensidad 3 de 5; objetivo de 3 cambios de imagen por 10 s)
- **Etapa del círculo:** 4 · Search (Buscar): se adapta a ella
- **Qué representa aquí:** primer obstáculo, la oscuridad: pierden de vista el lápiz; los empuja a usar el farol dibujado
- **Acción:** Tin tantea a oscuras y tropieza con Tan. Tan saca la hoja, despega de la esquina el farolito dibujado y este se enciende. Tin lo agarra y barre la pared con la luz buscando algas donde el lápiz se haya enredado: roca pelada, nada verde. Alumbra hacia abajo: lejos, un brillo chico que sigue cayendo. El cuadro llega a negro y lo único que se ve es el círculo de luz del farol: el acento del video nace aquí. La luz recorre roca desnuda: ni un alga, nada que frene al lápiz. Muy abajo, el lápiz es un punto que devuelve la luz. La regla sigue legible con su tinta clara; la franja de arriba, la única con verde, queda marcada «plants» hasta ≈ 200 m.
- **Audio:** Tin, línea 5 (hushed, spooked): "I lost it! It's pitch black down here." / Tan, línea 6 (lively, reassuring): "No sunlight reaches this deep, so no plants grow. Lucky I drew a lantern." Música y efectos: MUS-E05-3: queda una sola capa grave y sostenida; sin percusión.
- **Referencia:** —

### Toma 5 — Paso 4 · Search (Buscar) (2): el peso del agua

- **Duración:** 11,1 s
- **Personajes:** @tan, @tin
- **Método:** edición
- **Escenario:** abismo
- **Encuadre:** sujeto al 42 % del alto del cuadro; la regla de profundidad en cuadro, a la derecha; fotogramas 943 a 1277 (estimados)
- **Cámara:** baja con ellos, sin cortes bruscos (ritmo: sostiene; intensidad 3 de 5; objetivo de 3 cambios de imagen por 10 s)
- **Etapa del círculo:** 4 · Search (Buscar): se adapta a ella
- **Qué representa aquí:** segundo obstáculo, el peso del agua: los frena y el lápiz se les va; los empuja más hondo
- **Acción:** El farol que lleva Tin se arruga y se achica en su mano como una bolita de papel; Tin lo mira, lo sacude y lo sostiene con las dos manos. El círculo de luz se cierra. Tan lo señala con el dedo y sigue bajando sin apuro. El lápiz, flaco, baja derecho y se les va. Los cuerpos de Tin y Tan no cambian de forma. El peso del agua se ve en el objeto y en el entorno, no en ellos: el farol se achica, el círculo de luz se cierra y las burbujas que suben son cada vez más chicas. El lápiz, delgado, baja sin frenarse. Rótulo pequeño en la regla: Abyss.
- **Audio:** Tin, línea 7 (alarmed, comic): "Why is the lantern shrinking? I barely even touched it!" / Tan, línea 8 (energetic, matter-of-fact): "The ocean's sitting on it, about four hundred times harder than air. Without a submarine, nobody survives that." Música y efectos: MUS-E03-2: la capa grave baja medio paso; un crujido suave de papel al aplastarse.
- **Referencia:** —

### Toma 6 — Paso 4 · Search (Buscar) (3): la zona con nombre de Hades

- **Duración:** 10,0 s
- **Personajes:** @tan, @tin
- **Método:** edición
- **Escenario:** fosa
- **Encuadre:** sujeto al 38 % del alto del cuadro; la regla de profundidad en cuadro, a la derecha; fotogramas 1277 a 1578 (estimados)
- **Cámara:** baja con ellos, sin cortes bruscos (ritmo: frena; intensidad 4 de 5; objetivo de 2 cambios de imagen por 10 s)
- **Etapa del círculo:** 4 · Search (Buscar): se adapta a ella
- **Qué representa aquí:** tercer obstáculo, la fosa a mitad de camino: Tin deja de adivinar
- **Acción:** Entran a la fosa. Tan desdobla la hoja: es un mapa del Pacífico con las fosas marcadas; pone el dedo en una, a la izquierda. Un pulpo dumbo sale de lo negro, abraza el farol con sus aletas como orejas y se lo lleva un tramo; la luz se aleja y los deja casi a oscuras. Tin nada detrás y se lo quita de las aletas: el farol vuelve a su mano, encendido, y el pulpo se va aleteando. Desde aquí hasta el fondo la luz es la de ese mismo farol, que lleva Tin. Tin mira la regla y baja el brazo con el que señalaba. Paredes de la fosa a los dos lados. El mapa ocupa medio cuadro dos segundos: océano Pacífico, las fosas como rayas oscuras en su borde y un punto donde están ellos. Después, el pulpo dumbo con el farol: la luz se mueve sola. En la regla, ellos acaban de pasar la mitad y el lápiz ya no se ve; marca del pulpo en ≈ 6 957 m. Rótulo pequeño: Hadal.
- **Audio:** Tan, línea 9 (eager, explaining): "This is the Hades zone: the deepest trenches, mostly in the Pacific." / Tin, línea 10 (startled, delighted): "Something with ears just swam off with our lantern!" / Tan, línea 11 (amused, quick): "A dumbo octopus! Even here, something calls it home." / Tin, línea 12 (humbled, small): "And we're barely past halfway. I'm done guessing." Música y efectos: MUS-E10-4: una nota grave que no resuelve; nada más.
- **Referencia:** —

### Toma 7 — Paso 5 · Find (Encontrar): la caída sin voz y el lápiz en el fondo

- **Duración:** 15,4 s
- **Personajes:** @tan, @tin
- **Método:** edición
- **Escenario:** fosa y fondo
- **Encuadre:** sujeto al 26 % del alto del cuadro; la regla de profundidad en cuadro, a la derecha; fotogramas 1578 a 2040 (estimados)
- **Cámara:** baja con ellos y se detiene al tocar fondo, sin cortes bruscos (ritmo: frena; intensidad 5 de 5; objetivo de 1 cambios de imagen por 10 s)
- **Etapa del círculo:** 5 · Find (Encontrar): consigue lo que quería
- **Qué representa aquí:** tienen lo que fueron a buscar: el lápiz, en el punto más lejano del inicio
- **Acción:** Se dejan caer despacio, espalda con espalda, con el farol entre ambos. Algo pálido entra al borde de la luz y los sigue: un pez caracol. Tin se pega a Tan; Tan lo mira de cerca, contento. El pez baja con ellos un trecho, se frena y se queda atrás: de ahí no pasa. Al final el círculo de luz toca suelo y encuentra el lápiz, clavado de punta, con unos anfípodos chicos encima que se dispersan cuando llega la luz; Tin da un saltito. Tin lo señala sin tocarlo; Tan se posa, se arrodilla y lo mira antes de agarrarlo. Tin mira el mapa y después la regla, sin entender; Tan toca en el mapa el mismo punto de antes. Plano abierto: dos figuras chicas y un punto de luz bajando entre paredes que no terminan; la regla se recorre de un tirón en su tramo más largo, con la marca del pez caracol en ≈ 8 336 m. Después, fondo plano, el círculo de luz y el lápiz de pie; rótulo chico «amphipods» junto a los bichos. La cifra protagonista aparece una sola vez: ≈ 10 935 m. En el mapa, el punto de ellos queda dentro de la raya rotulada «Mariana Trench».
- **Audio:** Tan, línea 13 (whispered, delighted): "Look, a snailfish. No fish has ever been filmed deeper." / Tin, línea 14 (breathless, thrilled): "There! Standing straight up, at the very bottom!" / Tan, línea 15 (whispered, awed): "The Challenger Deep. Almost eleven kilometers, about two hours on foot, straight down." / Tin, línea 16 (sharp, catching on): "Wait, your map says Mariana Trench. So is this the Hades?" / Tan, línea 17 (warm, lively): "Both! The Mariana Trench is part of the Hades, and this is its deepest spot." Música y efectos: MUS-E14-2 en la caída (casi nada: la nota grave y el roce del agua); MUS-E05-5 al tocar fondo (la nota resuelve y se queda sola).
- **Referencia:** —

### Toma 8 — Paso 6 · Take (Tomar): el mapa sale casi en blanco

- **Duración:** 13,5 s
- **Personajes:** @tan, @tin
- **Método:** edición
- **Escenario:** fondo y cuaderno
- **Encuadre:** sujeto al 35 % del alto del cuadro; la regla de profundidad en cuadro, a la derecha; fotogramas 2040 a 2445 (estimados)
- **Cámara:** quieta en el fondo; el paso al cuaderno lo hace el doblez de la hoja, no la cámara, sin cortes bruscos (ritmo: sostiene; intensidad 4 de 5; objetivo de 2 cambios de imagen por 10 s)
- **Etapa del círculo:** 6 · Take (Tomar): paga un precio alto por ello
- **Qué representa aquí:** el precio: con el lápiz en la mano, el mapa sale casi en blanco
- **Acción:** Tin mira la hoja casi en blanco y la da vuelta buscando más dibujo; no hay. Tan recoge el lápiz, saca la hoja y dibuja con ganas lo que ve; Tin le alumbra. El trazo se acaba enseguida: Tan levanta la hoja, la gira, busca qué más poner y baja el lápiz. Los dos miran la hoja, callados. Después Tan dobla la hoja, de derecha a izquierda. El círculo de luz, chico, contra todo lo que no se ve; en la hoja, una sola mancha dibujada. Al doblarse la hoja el mundo pasa al cuaderno: el mapa del fondo casi todo en blanco, con la mancha donde ellos están. El blanco de la hoja es el dato y es el precio.
- **Audio:** Tan, línea 18 (curious, wondering): "One spot. Less than a third of the seafloor has ever been mapped in detail." Música y efectos: MUS-E05-4: la nota sola; al doblarse la hoja entra una capa cálida.
- **Referencia:** —

### Toma 9 — Paso 7 · Return (Volver): el lápiz sale hacia arriba

- **Duración:** 6,3 s
- **Personajes:** @tan, @tin
- **Método:** edición
- **Escenario:** cuaderno
- **Encuadre:** sujeto al 45 % del alto del cuadro; la regla de profundidad en cuadro, a la derecha; fotogramas 2445 a 2635 (estimados)
- **Cámara:** sube con ellos, sin cortes bruscos (ritmo: acelera; intensidad 3 de 5; objetivo de 3 cambios de imagen por 10 s)
- **Etapa del círculo:** 7 · Return (Volver): regresa a su situación conocida
- **Qué representa aquí:** cruzan de vuelta con lo que ganaron: el lápiz y saber cuánto falta por dibujar
- **Acción:** Queda casi todo el mapa por dibujar. Tan lanza el lápiz hacia arriba y los dos van detrás. Ya en trazo de cuaderno, Tan guarda la hoja, toma impulso y lanza el lápiz hacia arriba (la firma del canal); el lápiz sube pegado a la regla. Tin apaga el farol y sale detrás; Tan lo sigue. La imagen dice lo que la voz no: Los dos sobre la hoja clara; el mapa en blanco detrás. El lápiz recorre la regla dibujada de abajo hacia la rayita de luz, y ellos más despacio: ahora suben lo que bajaron. Técnica: cuaderno dibujado. Pedidos del canal: A16, A18.
- **Audio:** Tan, línea 19 (warm, resolved): "Subscribe. There's a whole lot of map left to draw." Música y efectos: MUS-E33-3: vuelve la percusión del canal, baja.
- **Referencia:** —

### Toma 10 — Paso 8 · Change (Cambiar): el mismo encuadre, otro Tin

- **Duración:** 6,9 s
- **Personajes:** @tan, @tin
- **Método:** edición
- **Escenario:** superficie_en_cuaderno y tono_plano
- **Encuadre:** sujeto al 50 % del alto del cuadro; la regla de profundidad en cuadro, a la derecha; fotogramas 2635 a 2842 (estimados)
- **Cámara:** fija, encuadre del tramo 1, sin cortes bruscos (ritmo: sostiene; intensidad 3 de 5; objetivo de 1 cambios de imagen por 10 s)
- **Etapa del círculo:** 8 · Change (Cambiar): habiendo cambiado
- **Qué representa aquí:** el mismo lugar del inicio; Tin ya no dice que ve el fondo
- **Acción:** Están donde empezaron, y Tin ya no dice que ve el fondo: dice, seco, que desde ahí ve la parte de arriba. Mismos lugares que en el tramo 1: Tan sentado con su hoja, Tin de pie al borde. Tin empieza a hacer visera con la mano, la baja y, mirando el agua, dice la línea 16 (empieza dentro de los primeros 3 s del tramo). Después se sienta junto a Tan, que le pasa la hoja casi en blanco. El lápiz sale del agua y sigue subiendo; los dos lo siguen con la cabeza: es lo último que se mueve. La imagen dice lo que la voz no: EL ENCUADRE DEL TRAMO 1, ahora en trazo de cuaderno: misma línea del agua, mismas posiciones, la regla entera a la derecha. Lo único distinto es Tin. El último movimiento es el lápiz subiendo hasta salir por arriba; último fotograma en el tono de papel del canal, que empalma con el lápiz que baja en el fotograma 0. Técnica: cuaderno dibujado. Pedidos del canal: A16, A18.
- **Audio:** Tin, línea 20 (dry, sheepish): "Okay. I can see the top of it from here." Música y efectos: MUS-E35-2: la percusión se abre y queda sonando.
- **Referencia:** —

## 7. Audio

- **Voz:** Gemini, nivel gratuito; Tin = Puck, Tan = Kore. Las 16 líneas (176 palabras) en **un solo pedido**, los dos juntos y en orden, cada una con su estilo. Una toma; hasta 4 pedidos gratuitos. Cada línea dura 2 s o más. **Texto final**; la toma nueva necesita el sí del dueño y la pide el Motor. El texto no lleva secretos del universo ni datos personales.
- **Música:** la del canal, por capas: cada parada quita una; en el fondo queda una nota sola; al doblarse la hoja vuelve una capa cálida (Producción; 0 créditos).
- **Efectos:** un sonido por contacto, pegado a su fotograma; lista por tramo en `partitura.json`. Ningún golpe de sonido.

## 8. Montaje

Un descenso continuo: sin cortes bruscos; cada parada llega dentro del plano. Se produce por partes (una escena por
tramo). Dos recortes 9:16 previstos y sin cortar: A (tramos 1 a 3, líneas 1 a 4) y B (tramos 7 a 10, líneas 11 a 16);
los dos se sostienen solos. Se vuelven a renderizar con su cámara y con la regla; no se sacan del centro del 16:9.

## 9. Presupuesto

| Concepto | Cantidad | Costo |
|---|---|---|
| Segundos generados (tomas × intentos) | 0 | 0 créditos |
| Keyframes | 0 | 0 créditos |
| Voz gratuita | 16 líneas, 1 a 4 pedidos | 0 créditos |
| **Total estimado** | | 0 créditos; el costo es de tokens y tiempo (orden, sección 6) |

## 10. Restricciones críticas

```text
CRITICAL: no scares. No creatures, no sudden cuts to black, no sudden loud sounds; darkness arrives inside the shot.
CRITICAL: the depth ruler is on screen in every shot and keeps a true linear scale; the sunlit zone is never enlarged.
CRITICAL: the only numbers on screen are the ruler marks and "≈ 10,935 m" (once); no year and no source on screen.
CRITICAL: only the text listed in section 12 appears on screen; no logos, brand names, real people, flags or watermarks.
CRITICAL: only Tin and Tan appear; they keep the same design and proportions in every shot; the drawing technique changes once, at the fold.
CRITICAL: the pencil is a tool, never a weapon; it is Tan's, it is knocked out of his hand by accident and Tin never holds it.
CRITICAL: the last shot repeats the framing of the first shot (same waterline, same positions); only the drawing technique and Tin's attitude differ.
CRITICAL: pressure is shown as a gentle, comic squash of the paper cut-outs; never as injury, pain or implosion.
CRITICAL: no character holds a pose longer than 1.5 s; the final shot keeps moving and the sound never goes fully silent.
CRITICAL: never a pure white full-screen frame; never more than 3 flashes per second; no flash at the fold.
CRITICAL: nothing about the 2023 submersible; no shipwrecks; no named animals.
```

## 11. Gancho, ritmo y cierre

- **Gancho (0 a 5 s):** la pregunta, dicha por Tin creyendo saberla, con la regla entera en cuadro desmintiéndolo, y el codazo que tumba el lápiz.
- **Necesidad (tramo 2, desde el segundo 5):** el lápiz cae al agua; 2 s sin voz para verlo hundirse.
- **Ritmo:** el de la partitura. Empieza ágil y se va quedando quieto con la profundidad; el tramo 7 abre con 6 s sin voz.
- **Pico (tramo 7):** el lápiz clavado en el fondo.
- **Precio (tramo 8):** «One spot»: el mapa casi en blanco y 3 s de silencio de voz.
- **Cierre (tramos 9 y 10):** una sola petición de suscripción, el lápiz que sube y el encuadre del principio con la línea 16 de Tin, eco de la línea 1 con una palabra cambiada; lo último que se mueve es el lápiz, hacia arriba; empalma con el lápiz que baja en el fotograma 0.

## 12. Texto en pantalla y sistema de diseño

Todo lo que se lee en pantalla, y nada más:

| Texto | Dónde | Regla |
|---|---|---|
| `How Deep Is` / `the Ocean?` | portada, desde el fotograma 7 | dos renglones |
| Regla de profundidad: `0 m`, `≈ 200 m`, `≈ 1,000 m`, `≈ 4,000 m`, `≈ 6,000 m`, `≈ 10,935 m` | todo el video, a la derecha | instrumento, a escala lineal; cada marca aparece al llegar; el fondo está dibujado desde el inicio, sin cifra |
| `≈ 10,935 m` | tramo 7, con la línea 12 | **la única cifra protagonista** (A15); una sola vez, fuera de la regla |
| `Abyss` | tramo 5, junto a la regla | rótulo de nombre, pequeño |
| `Hadal` | tramo 6, junto a la regla | rótulo de nombre, pequeño |
| `Challenger Deep` | tramo 7, junto a la regla | rótulo de nombre, pequeño |
| Subtítulos en español | todo el video | traducen la voz línea por línea; cantidades con letras; texto en `receta.json`, campo `es` |

Tipografía y colores de tarjeta: los del piloto (Inter, tinta clara sobre oscuro, a la retícula). Las cifras exactas que
no están en esta tabla (≈ 4 °C, ≈ 400 y más de 1 000 atmósferas, 28,7 %) van solo en la descripción, con su fuente.

## 13. Sonido

Lo llena Producción con la partitura. El sonido acompaña el descenso: cada vez menos, no más. Silencios de voz escritos:
2 s (tramo 2), 6 s (tramo 7), 3 s (tramo 8) y 2,6 s al cierre, después de la línea 16 (tramo 10); fuera de ellos, 1,5 s o menos. El sonido nunca calla del todo.

## 14. Motor y revisión

`validar_prompt.py` antes de entregar (Generador). Producción: archivo de acciones anclado a las líneas, animática en
seco **por pasos del círculo** para el visto del dueño, pintado por escena, firmas sobre lo no firmado, controles de pieza entera y
`puerta_de_presentacion.py` en PASA antes de mostrarla.
