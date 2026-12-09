<!-- Copia archivada. Se edita en proyectos/2026-12-09_tin_y_tan_how_deep_is_the_ocean/02_prompt/prompt.md y se vuelve a archivar. -->
# Prompt de video para redes — How Deep Is the Ocean, Really? (océano profundo)

Paquete del Generador de prompts para TIN-EN-L-002, el segundo largo de Tin & Tan. La orden es `comercial/2026-12-09_orden_video_oceano_profundo.md (v1.0)`; los hechos,
`comercial/2026-12-09_hechos_oceano_profundo.md`; la curva es `partitura_emocional.md` y `partitura.json`; la hoja ejecutable es `../receta.json`. Este prompt
dice lo mismo en prosa, tramo por tramo. **Si este texto no coincide con la partitura o con la receta, mandan ellas y se
avisa al Generador.** La partitura va **por parada**: los fotogramas son estimados y los fija la toma de voz; Producción
ancla las acciones a los números de línea (`metodo/guion_por_acciones.md`). El dueño ve una animática antes de que se
pinte nada, y ahí aprueba la voz.

## 1. Ficha técnica

- **Proyecto:** 2026-12-09_tin_y_tan_how_deep_is_the_ocean
- **Tipo:** otro
- **Número:** —
- **Serie:** ninguna
- **Objetivo de aprendizaje:** no aplica
- **Generador:** ninguno: dibujo por código con el motor de acción (`motor_de_accion/`, `FORMATO=16x9`) y el guion por acciones, y voz de Gemini en el nivel gratuito (Tin = Puck, Tan = Kore), generada por Producción
- **Aspecto:** 16:9
- **Duración total:** 85,8 s (estimada: 2574 fotogramas a 30 f/s; la orden pide 80 a 100 s; se recalcula con la toma de voz)
- **Resolución de borrador:** 960x540 a 30 f/s
- **Resolución final:** 1920x1080 a 30 f/s, H.264
- **Precio por segundo:** 0 (render propio y voz gratuita; 0 créditos)
- **Intentos estimados por toma:** 1
- **Código previsto:** TIN-EN-L-002; dos recortes verticales previstos, sin código hasta que el Motor lo asigne
- **Publicación:** la decide el dueño después de ver la pieza; la hace el Manager de redes

## 2. Elenco

| Personaje | Papel en este video | Vestuario | Referencia que se sube |
|---|---|---|---|
| @tan | Sabe y guía (9 líneas). Atrapa el lápiz al abrir, dibuja el farol en la parada 2, dobla la hoja en la parada 6 y lanza el lápiz al cerrar | Base | personajes/tan/referencias/ |
| @tin | Apuesta que el fondo está cerca (7 líneas); siente el peso del agua; deja de apostar en la parada 4; pide la suscripción | Base | personajes/tin/referencias/principal_tin_y_tan.png |

Nadie más: sin rival y sin secundarios (orden, sección 2). Ninguna criatura. Objetos: `lapiz` (herramienta, nunca arma;
lo lleva Tan todo el video), `farol_dibujado` (lo dibuja Tan con el lápiz; es la única luz bajo los mil metros) y
`regla_de_profundidad` (siempre en pantalla). Técnica de los dos: trazo de palitos con borde de tijera hasta el doblez;
después, trazo de cuaderno con el mismo diseño, como en el piloto. Ningún personaje sostiene una pose más de 1,5 s.

## 3. Idea en una línea

¿Qué tan profundo es el océano en realidad? Tin y Tan bajan por el camino largo: Tin apuesta en cada parada que ya casi
llegan y la regla lo corrige, hasta que el fondo resulta ser un solo punto de un mapa casi en blanco.

## 4. Estilo global

La pieza se dibuja por código; este bloque fija el aspecto para el motor y para cualquier pieza que produzca el Creador.

```text
Two hand-drawn stick figures sinking through the ocean in one continuous descent, from full daylight at the surface to
the deepest point ever measured. The characters are flat, opaque, bold-outlined paper cut-outs with a thin white
scissor edge. The water is one background that darkens inside the shot, from clear blue to near-black #06121F; below
the dark line the only warm light is a small lantern the character draws with a pencil (#FFC83D). A vertical depth
ruler stays on the right edge for the whole film, on a true linear scale, so the sunlit zone is a thin sliver at the
top. Cardboard trench walls and a flat seabed with a small puff of silt. No creatures. After the last fact the page
folds from right to left and the world becomes a pencil-drawn notebook: a seafloor map left almost entirely blank; the
characters keep the same design drawn in pencil. Calm, slow, quiet; wonder, never fear. 16:9, 1920x1080, 30 fps.
Opening and closing frame: flat paper tone #F3E9D2, no border, no texture.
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
- **superficie:** la línea del agua con luz plena; cielo arriba, azul claro abajo.
- **zona_con_luz:** azul que se apaga a la vista dentro del plano.
- **oscuridad:** el neutro oscuro `#06121F`; solo se ve el círculo del farol y la regla.
- **abismo:** igual de oscuro; el círculo de luz más chico.
- **fosa:** paredes de cartón a los dos lados, apenas tocadas por la luz.
- **fondo:** suelo plano; una nubecita de sedimento al posarse.
- **cuaderno:** desde el doblez: la hoja clara con un mapa del fondo casi todo en blanco y la regla dibujada a lápiz.

**Color con intención:** dos neutros (`#06121F` y `#F3E9D2`) y un acento (`#FFC83D`, la luz del farol). El acento es lo
que ellos llevan y ocupa menos cuadro cuanto más hondo: el color cuenta la profundidad. Hipótesis; lo mide Producción.

**La regla de profundidad:** a la derecha, todo el video; lineal de 0 a ≈ 10,935 m; la zona con luz mide ≈ 1,8 % del
largo; un marcador muestra dónde van; el fondo está dibujado desde el primer segundo. Es el hecho principal de la pieza.

## 6. Tomas

Una toma por tramo de la partitura. Las líneas van numeradas de 1 a 16; en cada toma se dice qué líneas caen en ella.

### Toma 1 — Superficie: la pregunta y la apuesta de Tin

- **Duración:** 7,4 s
- **Personajes:** @tan, @tin
- **Método:** edición
- **Escenario:** superficie
- **Encuadre:** sujeto al 50 % del alto del cuadro; la regla de profundidad en cuadro, a la derecha; fotogramas estimados 0 a 222 (los fija la toma de voz)
- **Cámara:** baja con ellos, sin cortes bruscos (ritmo: sostiene; intensidad 3 de 5; objetivo de 4 cambios de imagen por 10 s)
- **Acción:** Hay una pregunta que todos se han hecho, y Tin cree que la respuesta está cerca: dice que ya ve el fondo. El lápiz bumerán baja del cielo y Tan lo atrapa. Tin hace visera con la mano y mira hacia abajo, seguro; Tan prueba el agua con la punta del pie. Se zambullen los dos. La imagen dice lo que la voz no: Plano medio sobre la línea del agua, luz plena. La regla de profundidad aparece entera a la derecha desde el primer segundo, con el fondo ya dibujado abajo y lejísimos: el público ve lo que Tin no. Técnica: real con cartón encima. Pedidos del canal: A16, A18.
- **Audio:** Tan, línea 1 (curious, inviting): "How deep does the ocean actually go? Let's take the long way down." / Tin, línea 2 (cocky, bright): "Easy. I can already see the bottom from up here!" Música y efectos: MUS-E09-3: percusión del canal, abierta y sin resolver; agua en superficie.
- **Referencia:** —

### Toma 2 — Parada 1: donde se rinde la luz

- **Duración:** 11,4 s
- **Personajes:** @tan, @tin
- **Método:** edición
- **Escenario:** zona_con_luz
- **Encuadre:** sujeto al 40 % del alto del cuadro; la regla de profundidad en cuadro, a la derecha; fotogramas estimados 222 a 565 (los fija la toma de voz)
- **Cámara:** baja con ellos, sin cortes bruscos (ritmo: acelera; intensidad 3 de 5; objetivo de 4 cambios de imagen por 10 s)
- **Acción:** La luz del sol que sirve para crecer se acaba muy pronto, y eso fue menos del dos por ciento del camino. Tin nada hacia abajo con ganas y frena contento; al mirar la regla se le caen los hombros. Tan da un toque con el lápiz sobre la marca de la regla. La imagen dice lo que la voz no: El azul se apaga a la vista dentro del plano. En la regla, la zona con luz es una rayita arriba: tan chica como es. El marcador de Tin y Tan casi no se ha movido. Técnica: real con cartón encima. Pedidos del canal: A4, A7, A16, A18.
- **Audio:** Tan, línea 3 (clear, matter-of-fact): "Here the sunlight gives out. Nothing can grow on it below this line." / Tin, línea 4 (hopeful, breezy): "Great! Then we must be almost at the bottom, right?" / Tan, línea 5 (dry, amused): "Look at the ruler. That was less than two percent of the way." Música y efectos: MUS-E04-3: la percusión pierde una capa; el agua se oye más lejos.
- **Referencia:** —

### Toma 3 — Parada 2: negro del todo

- **Duración:** 10,1 s
- **Personajes:** @tan, @tin
- **Método:** edición
- **Escenario:** oscuridad
- **Encuadre:** sujeto al 45 % del alto del cuadro; la regla de profundidad en cuadro, a la derecha; fotogramas estimados 565 a 868 (los fija la toma de voz)
- **Cámara:** baja con ellos, sin cortes bruscos (ritmo: frena; intensidad 3 de 5; objetivo de 3 cambios de imagen por 10 s)
- **Acción:** Desde aquí no hay nada de luz del sol y el agua está a pocos grados de congelarse; solo se ve lo que ellos alumbran. Tin tantea a oscuras y tropieza con Tan. Tan dibuja con el lápiz un farol pequeño, que se enciende; Tin se frota los brazos por el frío. La imagen dice lo que la voz no: El cuadro llega a negro y lo único que se ve es el círculo de luz del farol dibujado: el acento del video nace aquí. La regla sigue legible con su propia tinta clara. Técnica: real con cartón encima. Pedidos del canal: A7, A16, A18.
- **Audio:** Tin, línea 6 (hushed, impressed): "A whole kilometer of water over our heads, and it's pitch black." / Tan, línea 7 (low, steady): "No sunlight ever reaches this deep. And the water is only a few degrees above freezing." Música y efectos: MUS-E05-3: queda una sola capa grave y sostenida; sin percusión.
- **Referencia:** —

### Toma 4 — Parada 3: el peso del agua

- **Duración:** 9,8 s
- **Personajes:** @tan, @tin
- **Método:** edición
- **Escenario:** abismo
- **Encuadre:** sujeto al 42 % del alto del cuadro; la regla de profundidad en cuadro, a la derecha; fotogramas estimados 868 a 1161 (los fija la toma de voz)
- **Cámara:** baja con ellos, sin cortes bruscos (ritmo: sostiene; intensidad 3 de 5; objetivo de 3 cambios de imagen por 10 s)
- **Acción:** El agua de encima pesa: aquí aprieta unas cuatrocientas veces más que el aire. Tin queda más bajo y ancho, con las rodillas dobladas, como si cargara algo invisible; Tan también se aplasta un poco, pero aguanta la pose y se acomoda los lentes. La imagen dice lo que la voz no: El peso se ve en los cuerpos de cartón (se achatan, sin daño ni dolor) y en el farol, que se achica. Rótulo pequeño en la regla: Abyss. Técnica: real con cartón encima. Pedidos del canal: A7, A16, A18.
- **Audio:** Tin, línea 8 (strained, comic): "Okay, why does everything suddenly feel like it's sitting on me?" / Tan, línea 9 (gentle, matter-of-fact): "Because it is. This is the abyss: the water presses about four hundred times harder than air." Música y efectos: MUS-E03-2: la capa grave baja medio paso; un crujido suave de papel al aplastarse.
- **Referencia:** —

### Toma 5 — Parada 4: la zona que tiene nombre propio

- **Duración:** 8,7 s
- **Personajes:** @tan, @tin
- **Método:** edición
- **Escenario:** fosa
- **Encuadre:** sujeto al 38 % del alto del cuadro; la regla de profundidad en cuadro, a la derecha; fotogramas estimados 1161 a 1422 (los fija la toma de voz)
- **Cámara:** baja con ellos, sin cortes bruscos (ritmo: frena; intensidad 4 de 5; objetivo de 2 cambios de imagen por 10 s)
- **Acción:** La zona más profunda tiene nombre propio, y con todo lo bajado apenas va la mitad. Tin deja de apostar. Entran a la fosa: Tan apoya la palma en la pared; Tin abraza el farol y mira hacia arriba, de donde vinieron, y no hay nada que ver. La imagen dice lo que la voz no: Paredes de la fosa a los dos lados, apenas tocadas por la luz. En la regla, el marcador acaba de pasar la mitad. Rótulo pequeño: Hadal. Técnica: real con cartón encima. Pedidos del canal: A16, A18.
- **Audio:** Tan, línea 10 (quiet, reverent): "The deepest zone of all has its own name: hadal." / Tin, línea 11 (humbled, small): "And the ruler says we're barely past halfway. I'm done guessing." Música y efectos: MUS-E10-4: una nota grave que no resuelve; nada más.
- **Referencia:** —

### Toma 6 — La caída en silencio

- **Duración:** 6,0 s
- **Personajes:** @tan, @tin
- **Método:** edición
- **Escenario:** fosa
- **Encuadre:** sujeto al 22 % del alto del cuadro; la regla de profundidad en cuadro, a la derecha; fotogramas estimados 1422 a 1602 (los fija la toma de voz)
- **Cámara:** baja con ellos, sin cortes bruscos (ritmo: sostiene; intensidad 4 de 5; objetivo de 1 cambios de imagen por 10 s)
- **Acción:** Lo que falta es tanto que no hace falta decirlo: se baja y se baja, y nadie habla. Los dos se dejan caer despacio, espalda con espalda, con el farol entre ambos; Tin mira la regla, Tan mira hacia abajo. Siguen vivos: respiran, giran lento. La imagen dice lo que la voz no: Plano abierto: dos figuras chicas y un punto de luz bajando entre paredes que no terminan. El marcador de la regla recorre de un tirón el tramo más largo del video. Técnica: real con cartón encima. Pedidos del canal: A16, A18.
- **Audio:** sin voz: silencio de voz escrito de 6,0 s; el sonido no calla. Música y efectos: MUS-E14-2: casi nada; la nota grave y el roce del agua.
- **Referencia:** —

### Toma 7 — Parada 5: el fondo

- **Duración:** 12,1 s
- **Personajes:** @tan, @tin
- **Método:** edición
- **Escenario:** fondo
- **Encuadre:** sujeto al 30 % del alto del cuadro; la regla de profundidad en cuadro, a la derecha; fotogramas estimados 1602 a 1964 (los fija la toma de voz)
- **Cámara:** baja con ellos, sin cortes bruscos (ritmo: frena; intensidad 5 de 5; objetivo de 1 cambios de imagen por 10 s)
- **Acción:** Este es el punto más hondo que alguien ha medido: casi once kilómetros; de las olas hasta aquí hay más de dos horas de caminata derecho hacia abajo. Se posan sin ruido y se levanta una nubecita de sedimento. Tin, por primera vez, se queda quieto de verdad (respira, parpadea); Tan se arrodilla y toca el suelo con la mano. La imagen dice lo que la voz no: Fondo plano, el círculo de luz y nada más. La cifra protagonista aparece una sola vez: ≈ 10 935 m. En la regla, la rayita de luz de arriba se ve desde aquí tan lejos como está. Técnica: real con cartón encima. Pedidos del canal: A4, A5, A7, A15, A16, A18.
- **Audio:** Tan, línea 12 (whispered, awed): "Challenger Deep. Almost eleven kilometers down: the deepest point anyone has measured." / Tan, línea 13 (soft, wondering): "From the waves to here is a walk of more than two hours, straight down." Entre las dos líneas, 3,0 s de silencio de voz escrito. Música y efectos: MUS-E05-5: la nota grave resuelve al tocar fondo y se queda sola.
- **Referencia:** —

### Toma 8 — Parada 6: un solo punto

- **Duración:** 9,3 s
- **Personajes:** @tan, @tin
- **Método:** edición
- **Escenario:** fondo y cuaderno
- **Encuadre:** sujeto al 35 % del alto del cuadro; la regla de profundidad en cuadro, a la derecha; fotogramas estimados 1964 a 2244 (los fija la toma de voz)
- **Cámara:** baja con ellos, sin cortes bruscos (ritmo: sostiene; intensidad 4 de 5; objetivo de 3 cambios de imagen por 10 s)
- **Acción:** Vieron un solo punto: menos de un tercio del fondo del mar está cartografiado en detalle. Tin se planta con los brazos en jarra, orgulloso. Tan levanta el farol: alumbra un círculo de suelo y todo lo demás sigue oscuro. Después Tan dobla la hoja, de derecha a izquierda. La imagen dice lo que la voz no: El círculo de luz, chico, contra todo lo que no se ve. Al doblarse la hoja el mundo pasa al cuaderno: un mapa del fondo casi todo en blanco, con una sola mancha dibujada donde ellos están. El blanco de la hoja es el dato. Técnica: real con cartón encima hasta el doblez; desde ahí, cuaderno dibujado. Pedidos del canal: A16, A17, A18.
- **Audio:** Tin, línea 14 (proud, relieved): "So now we've seen the bottom of the ocean!" / Tan, línea 15 (gentle, wondering): "One spot of it. Less than a third of the seafloor has ever been mapped in detail." Música y efectos: MUS-E05-4: entra una capa cálida al doblarse la hoja.
- **Referencia:** —

### Toma 9 — Cierre: la parte que sigue

- **Duración:** 4,1 s
- **Personajes:** @tan, @tin
- **Método:** edición
- **Escenario:** cuaderno
- **Encuadre:** sujeto al 45 % del alto del cuadro; la regla de profundidad en cuadro, a la derecha; fotogramas estimados 2244 a 2367 (los fija la toma de voz)
- **Cámara:** baja con ellos, sin cortes bruscos (ritmo: acelera; intensidad 3 de 5; objetivo de 3 cambios de imagen por 10 s)
- **Acción:** Queda casi todo por ver, y se puede ir juntos. Tin, ya en trazo de cuaderno, señala la parte en blanco del mapa y llama al público con la mano. Tan guarda el farol y prepara el lápiz. La imagen dice lo que la voz no: Los dos sobre la hoja clara, grandes otra vez; el mapa en blanco detrás. Vuelve la luz sin un solo blanco puro. Técnica: cuaderno dibujado. Pedidos del canal: A16, A18.
- **Audio:** Tin, línea 16 (warm, eager): "Subscribe, and we'll go look at the next part together." Música y efectos: MUS-E33-3: vuelve la percusión del canal, baja.
- **Referencia:** —

### Toma 10 — Plano final: el lápiz sube

- **Duración:** 6,9 s
- **Personajes:** @tan, @tin
- **Método:** edición
- **Escenario:** cuaderno y tono_plano
- **Encuadre:** sujeto al 15 % del alto del cuadro; la regla de profundidad en cuadro, a la derecha; fotogramas estimados 2367 a 2574 (los fija la toma de voz)
- **Cámara:** baja con ellos, sin cortes bruscos (ritmo: sostiene; intensidad 3 de 5; objetivo de 1 cambios de imagen por 10 s)
- **Acción:** El viaje no terminó: el lápiz vuelve a subir y ellos lo siguen con la mirada. Tan lanza el lápiz hacia arriba; el lápiz sube pegado a la regla dibujada, de abajo hacia la rayita de luz. Los dos lo siguen con el cuerpo. La imagen dice lo que la voz no: La hoja se aleja: los dos pequeños abajo, la regla entera y el lápiz subiendo. Último fotograma en el tono de papel del canal; empalma con el lápiz que baja en el fotograma 0. Técnica: cuaderno dibujado. Pedidos del canal: A16, A18.
- **Audio:** sin voz: silencio de voz escrito de 6,9 s; el sonido no calla. Música y efectos: MUS-E35-2: la percusión se abre y queda sonando.
- **Referencia:** —

## 7. Audio

- **Voz:** Gemini, nivel gratuito; Tin = Puck, Tan = Kore. Las 16 líneas (199 palabras) en **un solo pedido**, los dos juntos y en orden, cada una con su estilo. Una toma; hasta 4 pedidos gratuitos. Cada línea dura 2 s o más. El dueño aprueba la voz al ver la animática. El texto no lleva secretos del universo ni datos personales.
- **Música:** la del canal, por capas: cada parada quita una; en el fondo queda una nota sola; al doblarse la hoja vuelve una capa cálida (Producción; 0 créditos).
- **Efectos:** un sonido por contacto, pegado a su fotograma; lista por tramo en `partitura.json`. Ningún golpe de sonido.

## 8. Montaje

Un descenso continuo: sin cortes bruscos; cada parada llega dentro del plano. Se produce por partes (una escena por
tramo). Dos recortes 9:16 previstos y sin cortar: A (tramos 1 y 2, líneas 1 a 5) y B (tramos 7 a 10, líneas 12 a 16);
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
CRITICAL: the pencil is a tool, never a weapon; Tan carries it from the first frame to the last.
CRITICAL: pressure is shown as a gentle, comic squash of the paper cut-outs; never as injury, pain or implosion.
CRITICAL: no character holds a pose longer than 1.5 s; the final shot keeps moving and the sound never goes fully silent.
CRITICAL: never a pure white full-screen frame; never more than 3 flashes per second; no flash at the fold.
CRITICAL: nothing about the 2023 submersible; no shipwrecks; no named animals.
```

## 11. Gancho, ritmo y cierre

- **Gancho (0 a 5 s):** la pregunta, dicha por Tan dentro del primer segundo, con la regla entera ya en cuadro y la apuesta de Tin enseguida.
- **Ritmo:** el de la partitura. Empieza ágil y se va quedando quieto con la profundidad; las líneas se espacian; el tramo 6 no tiene voz.
- **Pico (tramo 7):** el fondo; 3 s de silencio de voz entre el nombre del lugar y la equivalencia.
- **Remate (tramo 8):** «One spot of it»: el mapa casi en blanco.
- **Cierre (tramos 9 y 10):** una sola petición de suscripción y el lápiz que sube; empalma con el lápiz que baja en el fotograma 0.

## 12. Texto en pantalla y sistema de diseño

Todo lo que se lee en pantalla, y nada más:

| Texto | Dónde | Regla |
|---|---|---|
| `How Deep Is` / `the Ocean?` | portada, desde el fotograma 7 | dos renglones |
| Regla de profundidad: `0 m`, `≈ 200 m`, `≈ 1,000 m`, `≈ 4,000 m`, `≈ 6,000 m`, `≈ 10,935 m` | todo el video, a la derecha | instrumento, a escala lineal; cada marca aparece al llegar; el fondo está dibujado desde el inicio, sin cifra |
| `≈ 10,935 m` | tramo 7, con la línea 12 | **la única cifra protagonista** (A15); una sola vez, fuera de la regla |
| `Abyss` | tramo 4, junto a la regla | rótulo de nombre, pequeño |
| `Hadal` | tramo 5, junto a la regla | rótulo de nombre, pequeño |
| `Challenger Deep` | tramo 7, junto a la regla | rótulo de nombre, pequeño |
| Subtítulos en español | todo el video | traducen la voz línea por línea; cantidades con letras; texto en `receta.json`, campo `es` |

Tipografía y colores de tarjeta: los del piloto (Inter, tinta clara sobre oscuro, a la retícula). Las cifras exactas que
no están en esta tabla (≈ 4 °C, ≈ 400 y más de 1 000 atmósferas, 28,7 %) van solo en la descripción, con su fuente.

## 13. Sonido

Lo llena Producción con la partitura. El sonido acompaña el descenso: cada vez menos, no más. Silencios de voz escritos:
6 s (tramo 6), 3 s (tramo 7) y el plano final; fuera de ellos, 1,5 s o menos. El sonido nunca calla del todo.

## 14. Motor y revisión

`validar_prompt.py` antes de entregar (Generador). Producción: archivo de acciones anclado a las líneas, animática en
seco para el visto del dueño, pintado por escena, firmas sobre lo no firmado, controles de pieza entera y
`puerta_de_presentacion.py` en PASA antes de mostrarla.
