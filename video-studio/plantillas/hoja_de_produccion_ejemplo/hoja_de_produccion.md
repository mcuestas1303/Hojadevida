# Hoja de producción — EJEMPLO-OCEANO · versión 1

Fotogramas: **estimados**. Manda el ancla (a qué línea de voz o a qué acción va atada cada cosa); el fotograma lo calcula el programa y cambia solo cuando se mide la toma. Copia para programas: `receta.json`, clave `hoja_de_produccion`. Texto que se graba: `voz_en.txt`.

## Qué cambió

- Primera versión de la hoja.

## Cabecera

- **Formato:** 16:9, 1920×1080, 30 fotogramas por segundo.
- **Duración:** 654 fotogramas (21,8 s), estimado.
- **Quién aparece:** Tan, Tin. Nadie más.

| Objeto | De quién es | Quién puede tocarlo | Quién nunca |
|---|---|---|---|
| lápiz | Tan | tan | tin |
| hoja | Tan | tan, tin | — |

| Color | Código | Dónde va |
|---|---|---|
| neutro oscuro | `#06121F` | agua profunda; arriba, este mismo tono aclarado |
| neutro claro | `#F3E9D2` | tinta clara, regla de profundidad y hoja |
| acento | `#FFC83D` | solo la luz del farol; no aparece en estos tramos |

| Escenario | Superficies (dónde se puede estar parado, sentado o agarrado) |
|---|---|
| superficie | borde del espigón (x = orilla_x): franja plana de suelo a la izquierda y al centro, a 55 % del alto; cae a pico sobre el agua [sí]; línea del agua (y = nivel): horizontal a 60 % del alto, cinco puntos por debajo del borde [sí]; el agua (nadando): todo lo que queda bajo la línea del agua; ahí el cuerpo flota y se mueve nadando [sí] |
| zona_con_luz | el agua (nadando): agua abierta, sin suelo ni paredes a la vista; el cuerpo flota y se mueve nadando [sí] |

| Texto en pantalla | Dónde | Entra | Sale |
|---|---|---|---|
| ≈ 200 m | junto a la regla, a la altura del marcador de ellos | f494 (`voz:4`) | f654 (`escena.fin`) |

**Prohibiciones de toda la pieza:**

- Tin nunca agarra el lápiz.
- Ningún personaje sostiene una pose más de 1,5 s.
- Ninguna criatura, ningún sobresalto de imagen ni de sonido.
- Nadie entra al agua sin salir de una superficie y sin salpicadura.

**Hay que pedir antes de animar (no existe todavía):**

- tramo 1, acción «t1-dibuja»: no existe: pedir (pose: sentado dibujando)
- tramo 1, acción «t1-visera»: no existe: pedir (pose: visera con la mano, subirla y bajarla)
- tramo 1, acción «t1-senala»: no existe: pedir (pose: codazo, brazo estirado de golpe)
- tramo 2, acción «t2-codazo»: no existe: pedir (pose: codazo, brazo estirado de golpe)
- tramo 2, acción «t2-lapiz-cae»: no existe: pedir (pose: brazo golpeado que suelta lo que lleva)
- tramo 2, acción «t2-mano-vacia»: no existe: pedir (pose: mirarse la mano vacía)
- tramo 2, acción «t2-tin-clavado»: no existe: pedir (verbo: clavado de cabeza desde el borde)
- tramo 2, acción «t2-tin-clavado»: no existe: pedir (pose: clavado, con anticipación, vuelo estirado y entrada)
- tramo 2, acción «t2-guarda-hoja»: no existe: pedir (verbo: doblar y guardar la hoja bajo el brazo)
- tramo 2, acción «t2-guarda-hoja»: no existe: pedir (pose: hoja apretada bajo el brazo)
- tramo 2, acción «t2-tan-clavado»: no existe: pedir (verbo: tirarse al agua desde sentado)
- tramo 2, acción «t2-tan-clavado»: no existe: pedir (pose: sentado y deslizarse, entrando de cabeza)
- tramo 3, acción «t3-tin-nada»: no existe: pedir (pose: nadar hacia abajo con brazada)
- tramo 3, acción «t3-tin-nada»: no existe: pedir (partícula: burbujas que suben detrás de cada patada)
- tramo 3, acción «t3-tan-nada»: no existe: pedir (pose: nadar hacia abajo con un solo brazo)
- tramo 3, acción «t3-tan-nada»: no existe: pedir (partícula: burbujas que suben detrás de cada patada)
- tramo 3, acción «t3-tin-frena»: no existe: pedir (partícula: remolino corto de burbujas al frenar)

## Tramo 1 — 1 · You (Tú): un personaje está en su zona de comodidad

- **Etapa del círculo:** 1 · You (Tú): un personaje está en su zona de comodidad. Aquí: el mundo conocido de los dos: Tan dibuja su mapa y Tin está seguro de que ve el fondo.
- **Fotogramas:** f0 a f150 (150 fotogramas, 5,0 s), estimado.
- **Escenario:** superficie.
- **Cómo empieza:**
  - **Tan:** izquierda, a 35 % del ancho; sentado, piernas colgando hacia el agua, sobre borde del espigón (x = orilla_x); al 50 % del alto del cuadro; mira su hoja; mano izquierda: hoja; mano derecha: vacía.
  - **Tin:** centro, a 55 % del ancho, a un brazo de Tan; de pie, en la punta del borde, sobre borde del espigón (x = orilla_x); al 50 % del alto del cuadro; mira el agua, hacia abajo; mano izquierda: vacía; mano derecha: vacía.
  - *lápiz:* bajando del cielo, girando, todavía fuera de cuadro por arriba.
  - *hoja:* en la mano izquierda de Tan, apoyada en sus rodillas; mapa recién empezado, con un farolito dibujado en una esquina.
- **Cómo termina:**
  - **Tan:** izquierda, a 35 % del ancho; sentado, piernas colgando hacia el agua, sobre borde del espigón (x = orilla_x); al 50 % del alto del cuadro; mira su hoja; mano izquierda: hoja; mano derecha: lápiz.
  - **Tin:** centro, a 55 % del ancho, a un brazo de Tan; de pie, inclinado desde la cintura, brazo derecho estirado hacia el agua, sobre borde del espigón (x = orilla_x); al 50 % del alto del cuadro; mira el agua, hacia abajo; mano izquierda: vacía; mano derecha: vacía.
  - *lápiz:* en la mano derecha de Tan, sobre la hoja.
  - *hoja:* en la mano izquierda de Tan, apoyada en sus rodillas; el mapa creció un poco.

**Acciones** (en orden; cada una con su ficha de seis tiempos):

**t1-atrapa · Tan** — verbo `firma_entrada` · pose `POS-sigue-lapiz` · atada a `escena` · f0 (estimado) · dura 14 f
  - Manera: Sin mirar: Tan lo hace de memoria.
  1. Apoyo antes: borde del espigón (x = orilla_x).
  2. Anticipación: Levanta la mano derecha abierta un instante antes, sin subir la cabeza.
  3. Acción: Levanta la mano derecha sin mirar y atrapa el lápiz que baja girando; la mano cede un poco al recibirlo. Desde: arriba, fuera de cuadro. Hacia: la mano derecha de Tan.
  4. Contacto: f12 (`accion:t1-atrapa.fin-2`), con la palma derecha de Tan, en la altura de su hombro.
  5. Consecuencia en el medio: El lápiz deja una estela corta en el aire y un golpecito seco en la mano. Efecto: `ninguno: el lápiz solo deja su estela dibujada`. Sonido: silbido corto y golpecito seco.
  6. Recuperación y reacción: La mano cede hacia abajo con el peso y baja el lápiz a la hoja. Tin no se entera: mira el agua.

**t1-dibuja · Tan** — verbo `dibujar` · pose `no existe: pedir (pose: sentado dibujando)` · atada a `accion:t1-atrapa.fin` · f14 (estimado) · dura 110 f
  - Manera: Concentrado, de trazo corto: Tan no levanta la vista.
  1. Apoyo antes: borde del espigón (x = orilla_x).
  2. Anticipación: Acerca la punta a la hoja y la deja quieta un momento.
  3. Acción: Trazos cortos, cabeza inclinada, sin levantar la vista. Desde: la hoja en sus rodillas. Hacia: la misma hoja.
  4. Contacto: f18 (`accion:t1-dibuja+4`), con la punta del lápiz, en la hoja, sobre sus rodillas.
  5. Consecuencia en el medio: Cada trazo queda en la hoja: el mapa crece a la vista. Efecto: `ninguno: el trazo queda dibujado en la hoja`. Sonido: rasgueo del lápiz sobre el papel.
  6. Recuperación y reacción: Sigue dibujando; la mano no se separa de la hoja. Tin no mira la hoja.

**t1-visera · Tin** — verbo `mirar` · pose `no existe: pedir (pose: visera con la mano, subirla y bajarla)` · atada a `voz:1-10` · f4 (estimado) · dura 60 f
  - Manera: Hinchado de seguridad: Tin se inclina de más.
  1. Apoyo antes: borde del espigón (x = orilla_x).
  2. Anticipación: Se endereza y saca pecho antes de inclinarse.
  3. Acción: Mano izquierda de visera sobre los ojos; se inclina desde la cintura, pecho afuera. Desde: de pie, derecho. Hacia: inclinado sobre el agua.
  4. Contacto: f12 (`accion:t1-visera+8`), con el canto de la mano izquierda, en su frente.
  5. Consecuencia en el medio: Su reflejo se mueve en el agua, bajo el borde. Efecto: `ninguno: solo cambia su reflejo en el agua`. Sonido: ninguno.
  6. Recuperación y reacción: Se queda inclinado, balanceándose apenas sobre la punta de los pies. Tan sigue dibujando.

**t1-senala · Tin** — verbo `senalar` · pose `no existe: pedir (pose: codazo, brazo estirado de golpe)` · atada a `voz:1.fin-25` · f119 (estimado) · dura 25 f
  - Manera: De golpe y con todo el cuerpo: Tin no mide.
  1. Apoyo antes: borde del espigón (x = orilla_x).
  2. Anticipación: Recoge el brazo derecho hacia el pecho antes de lanzarlo.
  3. Acción: Estira todo el brazo de golpe, con el cuerpo entero. Desde: brazo derecho junto al cuerpo. Hacia: estirado hacia el agua, pasando junto al codo de Tan.
  4. Contacto: f144 (`accion:t1-senala.fin`), con el antebrazo derecho de Tin, en el codo derecho de Tan.
  5. Consecuencia en el medio: El aire: el brazo pasa rozando el codo derecho de Tan. Efecto: `ninguno: el golpe se resuelve en la acción siguiente`. Sonido: ninguno hasta el golpe.
  6. Recuperación y reacción: El brazo queda estirado hacia el agua. Tan sigue dibujando hasta el golpe.

**Voz:**

- Línea 1, Tin (cocky, bright): entra en f14, dura 130 f. «How deep can the ocean be? I can see the bottom from here!»

**Pausas:**

- Ninguna de más de 1,5 s.

- **Cámara:** empieza plano medio de los dos sobre la línea del agua; termina el mismo plano; fija; velocidad: 0.
- **Fondo y luz:** oscuridad al empezar 0 %: luz plena de día; al terminar 0 %; círculo de luz: no hay.
- **Instrumento, regla de profundidad, a la derecha:** al empezar, entera en cuadro; marcador de ellos en 0 m; sin marcador de lápiz; al terminar, igual.
- **Texto en pantalla:** ninguno.
- **Sonido:**
  - f0 (`escena`): silbido corto del lápiz al bajar
  - f14 (`accion:t1-atrapa.fin`): golpecito seco del lápiz en la mano
  - f14 (`accion:t1-dibuja`): rasgueo del lápiz sobre el papel, mientras dibuja
  - Música: percusión del canal, abierta; agua de orilla debajo
- **Lo que no puede pasar aquí:**
  - Tin no mira ni toca la hoja.
  - El lápiz no pasa por la mano de Tin.

## Tramo 2 — 2 · Need (Necesidad): pero quiere algo

- **Etapa del círculo:** 2 · Need (Necesidad): pero quiere algo. Aquí: Tan pierde el lápiz con el que dibujaba; ya no pueden quedarse arriba.
- **Fotogramas:** f150 a f350 (200 fotogramas, 6,7 s), estimado.
- **Escenario:** superficie.
- **Cómo empieza:**
  - **Tan:** izquierda, a 35 % del ancho; sentado, piernas colgando hacia el agua, sobre borde del espigón (x = orilla_x); al 50 % del alto del cuadro; mira su hoja; mano izquierda: hoja; mano derecha: lápiz.
  - **Tin:** centro, a 55 % del ancho, a un brazo de Tan; de pie, inclinado desde la cintura, brazo derecho estirado hacia el agua, sobre borde del espigón (x = orilla_x); al 50 % del alto del cuadro; mira el agua, hacia abajo; mano izquierda: vacía; mano derecha: vacía.
  - *lápiz:* en la mano derecha de Tan, sobre la hoja.
  - *hoja:* en la mano izquierda de Tan, apoyada en sus rodillas; el mapa creció un poco.
- **Cómo termina:**
  - **Tan:** izquierda, a 35 % del ancho; cabeza abajo, cuerpo estirado, recién entrado al agua, sobre el agua (nadando); al 45 % del alto del cuadro; mira hacia abajo, al lápiz; mano izquierda: vacía; mano derecha: vacía.
  - **Tin:** centro, a 55 % del ancho, un cuerpo más abajo que Tan; cabeza abajo, cuerpo estirado, brazos adelante, sobre el agua (nadando); al 45 % del alto del cuadro; mira hacia abajo, al lápiz; mano izquierda: vacía; mano derecha: vacía.
  - *lápiz:* bajo el agua, cayendo derecho y de punta, pegado a la regla; ya va más abajo que ellos.
  - *hoja:* doblada y guardada, sujeta bajo el brazo izquierdo de Tan.

**Acciones** (en orden; cada una con su ficha de seis tiempos):

**t2-codazo · Tin** — verbo `golpear` · pose `no existe: pedir (pose: codazo, brazo estirado de golpe)` · atada a `escena` · f150 (estimado) · dura 6 f
  - Manera: Sin querer: Tin ni se da cuenta.
  1. Apoyo antes: borde del espigón (x = orilla_x).
  2. Anticipación: Ninguna propia: es el final del gesto de señalar.
  3. Acción: El brazo que señala choca de costado con el codo de Tan, sin intención. Desde: el brazo derecho de Tin, estirado. Hacia: el codo derecho de Tan.
  4. Contacto: f152 (`accion:t2-codazo+2`), con el antebrazo de Tin, en el codo derecho de Tan.
  5. Consecuencia en el medio: El brazo de Tan salta hacia arriba y la mano se le abre. Efecto: `estrella`. Sonido: golpe sordo y corto.
  6. Recuperación y reacción: Tin retira el brazo medio cuerpo y mira a Tan. Tan abre la mano y levanta la vista por primera vez.

**t2-lapiz-cae · Tan** — verbo `lapiz_cae` · pose `no existe: pedir (pose: brazo golpeado que suelta lo que lleva)` · atada a `accion:t2-codazo.fin` · f156 (estimado) · dura 40 f
  - Manera: El lápiz cae solo: entra de punta, derecho, sin flotar.
  1. Apoyo antes: borde del espigón (x = orilla_x).
  2. Anticipación: La mano de Tan se abre con el golpe y el lápiz sube un palmo antes de caer.
  3. Acción: El lápiz salta de la mano, da media vuelta en el aire y entra al agua de punta. Desde: la mano derecha de Tan. Hacia: bajo la línea del agua, junto a la regla.
  4. Contacto: f184 (`accion:t2-lapiz-cae.fin-12`), con la punta del lápiz, en la línea del agua, junto a la regla.
  5. Consecuencia en el medio: Salpicadura chica al cruzar la línea del agua, un anillo de ondas que se abre y una fila de burbujas detrás. Efecto: `salpicar`. Sonido: «plop» corto.
  6. Recuperación y reacción: El lápiz sigue bajando bajo el agua; los anillos se abren arriba. Los dos lo siguen con la cabeza, del aire al agua.

**t2-mano-vacia · Tan** — verbo `mirar` · pose `no existe: pedir (pose: mirarse la mano vacía)` · atada a `voz:2` · f210 (estimado) · dura 70 f
  - Manera: Seco, sin aspaviento: Tan no grita.
  1. Apoyo antes: borde del espigón (x = orilla_x).
  2. Anticipación: Se queda un instante con la mano en el aire, donde estaba el lápiz.
  3. Acción: Se mira la mano abierta, mira la hoja, gira la cabeza despacio hacia Tin. Desde: su mano derecha vacía. Hacia: la hoja a medio dibujar y después Tin.
  4. Contacto: f250 (`accion:t2-mano-vacia+40`), con su mirada, en la cara de Tin.
  5. Consecuencia en el medio: Las ondas del lápiz siguen abriéndose bajo sus pies. Efecto: `ninguno: las ondas del lápiz ya están en el agua`. Sonido: ninguno.
  6. Recuperación y reacción: Baja la mano a la hoja. Tin traga saliva y encoge los hombros.

**t2-tin-clavado · Tin** — verbo `no existe: pedir (verbo: clavado de cabeza desde el borde)` · pose `no existe: pedir (pose: clavado, con anticipación, vuelo estirado y entrada)` · atada a `voz:2.fin-20` · f290 (estimado) · dura 30 f
  - Manera: Clavado de cabeza, apurado y con ganas de arreglarlo: Tin se tira primero.
  1. Apoyo antes: borde del espigón (x = orilla_x).
  2. Anticipación: Se agacha, lleva los brazos atrás y mira el punto donde cayó el lápiz.
  3. Acción: Clavado: dobla las rodillas, lleva los brazos adelante, salta y entra de cabeza. Desde: de pie en la punta del borde. Hacia: bajo la línea del agua, un cuerpo adentro.
  4. Contacto: f312 (`accion:t2-tin-clavado.fin-8`), con las manos y después la cabeza, en la línea del agua, donde entró el lápiz.
  5. Consecuencia en el medio: Salpicadura grande al entrar, ondas que llegan hasta el borde y una columna de burbujas detrás de los pies. Efecto: `salpicar`. Sonido: chapuzón lleno.
  6. Recuperación y reacción: El cuerpo sigue estirado hacia abajo; burbujas detrás de los pies. Tan tapa la hoja con el cuerpo para que no se moje.

**t2-guarda-hoja · Tan** — verbo `no existe: pedir (verbo: doblar y guardar la hoja bajo el brazo)` · pose `no existe: pedir (pose: hoja apretada bajo el brazo)` · atada a `accion:t2-tin-clavado+4` · f294 (estimado) · dura 14 f
  - Manera: Rápido pero cuidando el papel: Tan protege su mapa.
  1. Apoyo antes: borde del espigón (x = orilla_x).
  2. Anticipación: Levanta la hoja de las rodillas con las dos manos.
  3. Acción: Dobla la hoja en dos de un solo movimiento y la aprieta bajo el brazo. Desde: la mano izquierda de Tan. Hacia: bajo su brazo izquierdo, doblada.
  4. Contacto: f308 (`accion:t2-guarda-hoja.fin`), con la hoja doblada, en su costado izquierdo, bajo el brazo.
  5. Consecuencia en el medio: El papel se pliega y suena. Efecto: `ninguno: el papel solo se pliega`. Sonido: papel que se dobla.
  6. Recuperación y reacción: El brazo izquierdo queda pegado al cuerpo. Tin ya está bajo el agua.

**t2-tan-clavado · Tan** — verbo `no existe: pedir (verbo: tirarse al agua desde sentado)` · pose `no existe: pedir (pose: sentado y deslizarse, entrando de cabeza)` · atada a `accion:t2-guarda-hoja.fin` · f308 (estimado) · dura 30 f
  - Manera: Desde sentado y con cuidado, más prolijo que Tin: Tan no salta, se echa.
  1. Apoyo antes: borde del espigón (x = orilla_x).
  2. Anticipación: Apoya las dos manos en el borde y toma aire.
  3. Acción: Se empuja con las dos manos desde el borde, se echa adelante y entra de cabeza. Desde: sentado en el borde. Hacia: bajo la línea del agua, detrás de Tin.
  4. Contacto: f330 (`accion:t2-tan-clavado.fin-8`), con las manos y después la cabeza, en la línea del agua, un cuerpo detrás de Tin.
  5. Consecuencia en el medio: Segunda salpicadura, más chica; las ondas se cruzan con las de Tin. Efecto: `salpicar`. Sonido: chapuzón corto.
  6. Recuperación y reacción: Entra con el brazo izquierdo pegado, cuidando la hoja. Tin, ya abajo, gira la cabeza para ver si viene.

**Voz:**

- Línea 2, Tan (flat, stunned): entra en f210, dura 100 f. «My pencil! I was mapping the seafloor with that, Tin.»

**Pausas:**

- De f150 a f210 (`escena` → `voz:2`): el codazo, el lápiz en el aire, la salpicadura y el lápiz hundiéndose; los dos lo siguen con la cabeza

- **Cámara:** empieza plano medio de los dos sobre la línea del agua; termina el mismo plano, inclinado hacia el agua: la línea del agua queda a 35 % del alto; fija hasta el clavado de Tin; después baja tras ellos; velocidad: 25 puntos del alto en 64 fotogramas, con arranque suave.
- **Fondo y luz:** oscuridad al empezar 0 %: luz plena de día; al terminar 5 %: azul claro de superficie; círculo de luz: no hay.
- **Instrumento, regla de profundidad, a la derecha:** al empezar, marcador de ellos en 0 m; sin marcador de lápiz; al terminar, marcador de ellos en 0 m; el marcador del lápiz aparece al tocar el agua y ya bajó a ≈ 20 m.
- **Texto en pantalla:** ninguno.
- **Sonido:**
  - f150 (`escena`): golpe sordo del codazo
  - f184 (`accion:t2-lapiz-cae.fin-12`): «plop» del lápiz al entrar al agua
  - f312 (`accion:t2-tin-clavado.fin-8`): chapuzón de Tin
  - f294 (`accion:t2-guarda-hoja`): papel que se dobla
  - f330 (`accion:t2-tan-clavado.fin-8`): chapuzón de Tan, más corto
  - Música: la percusión se corta en seco con el codazo; queda el agua
- **Lo que no puede pasar aquí:**
  - Tin no agarra el lápiz: lo tumba con el brazo.
  - Nadie aparece dentro del agua sin haber saltado desde el borde.
  - El lápiz no flota: entra de punta y baja derecho.

## Tramo 3 — 3 · Go (Ir): entra en una situación desconocida

- **Etapa del círculo:** 3 · Go (Ir): entra en una situación desconocida. Aquí: cruzan el umbral: ya están en el agua y la luz se apaga; abajo las reglas son otras.
- **Fotogramas:** f350 a f654 (304 fotogramas, 10,1 s), estimado.
- **Escenario:** zona_con_luz.
- **Cómo empieza:**
  - **Tan:** izquierda, a 35 % del ancho; cabeza abajo, cuerpo estirado, recién entrado al agua, sobre el agua (nadando); al 45 % del alto del cuadro; mira hacia abajo, al lápiz; mano izquierda: vacía; mano derecha: vacía.
  - **Tin:** centro, a 55 % del ancho, un cuerpo más abajo que Tan; cabeza abajo, cuerpo estirado, brazos adelante, sobre el agua (nadando); al 45 % del alto del cuadro; mira hacia abajo, al lápiz; mano izquierda: vacía; mano derecha: vacía.
  - *lápiz:* bajo el agua, cayendo derecho y de punta, pegado a la regla; ya va más abajo que ellos.
  - *hoja:* doblada y guardada, sujeta bajo el brazo izquierdo de Tan.
- **Cómo termina:**
  - **Tan:** izquierda, a 40 % del ancho; vertical, flotando, brazo derecho hacia la regla, sobre el agua (nadando); al 40 % del alto del cuadro; mira la regla y después Tin; mano izquierda: vacía; mano derecha: vacía.
  - **Tin:** centro, a 55 % del ancho, a la misma altura que Tan; vertical, flotando, hombros caídos, sobre el agua (nadando); al 40 % del alto del cuadro; mira la regla; mano izquierda: vacía; mano derecha: vacía.
  - *lápiz:* muy por debajo de ellos, un trazo chico que sigue bajando junto a la regla.
  - *hoja:* doblada y guardada, sujeta bajo el brazo izquierdo de Tan.

**Acciones** (en orden; cada una con su ficha de seis tiempos):

**t3-tin-nada · Tin** — verbo `nadar` · pose `no existe: pedir (pose: nadar hacia abajo con brazada)` · atada a `escena` · f350 (estimado) · dura 110 f
  - Manera: Brazadas largas y desparejas, a toda marcha: Tin gasta de más.
  1. Apoyo antes: el agua (nadando).
  2. Anticipación: Junta las manos adelante antes de la primera brazada.
  3. Acción: Brazadas largas y patada, cabeza abajo, con ganas. Desde: justo bajo la línea del agua. Hacia: la marca de ≈ 200 m de la regla.
  4. Contacto: f356 (`accion:t3-tin-nada+6`), con las manos, en el agua, delante de su cabeza.
  5. Consecuencia en el medio: Burbujas chicas detrás de cada patada; el agua se oscurece a su paso. Efecto: `no existe: pedir (partícula: burbujas que suben detrás de cada patada)`. Sonido: roce del agua y burbujas.
  6. Recuperación y reacción: El cuerpo sigue deslizándose un momento después de cada brazada. Tan lo sigue un cuerpo atrás, más despacio.

**t3-tan-nada · Tan** — verbo `nadar` · pose `no existe: pedir (pose: nadar hacia abajo con un solo brazo)` · atada a `escena+6` · f356 (estimado) · dura 120 f
  - Manera: Brazadas cortas y parejas con un solo brazo: Tan cuida la hoja.
  1. Apoyo antes: el agua (nadando).
  2. Anticipación: Aprieta la hoja contra el cuerpo antes de avanzar.
  3. Acción: Brazadas cortas con un solo brazo; el otro aprieta la hoja contra el cuerpo. Desde: justo bajo la línea del agua. Hacia: al lado de Tin, en la marca de ≈ 200 m.
  4. Contacto: f362 (`accion:t3-tan-nada+6`), con la mano derecha, en el agua, delante de su cabeza.
  5. Consecuencia en el medio: Burbujas chicas; la hoja no se suelta. Efecto: `no existe: pedir (partícula: burbujas que suben detrás de cada patada)`. Sonido: roce del agua, más suave que el de Tin.
  6. Recuperación y reacción: Se desliza entre brazada y brazada. Tin no mira atrás.

**t3-tin-frena · Tin** — verbo `tantear` · pose `POS-vuelo-frena` · atada a `voz:3-15` · f375 (estimado) · dura 60 f
  - Manera: Contento antes de tiempo: Tin festeja sin mirar.
  1. Apoyo antes: el agua (nadando).
  2. Anticipación: Deja de patear y abre brazos y piernas.
  3. Acción: Frena abriendo brazos y piernas, se endereza y pisa en el vacío, contento. Desde: cabeza abajo. Hacia: vertical, buscando con los pies y las manos un suelo que no está.
  4. Contacto: f395 (`accion:t3-tin-frena+20`), con la planta de los pies, en el vacío: no hay suelo.
  5. Consecuencia en el medio: Un remolino corto de burbujas al frenar; nada bajo sus pies. Efecto: `no existe: pedir (partícula: remolino corto de burbujas al frenar)`. Sonido: burbujeo corto.
  6. Recuperación y reacción: Queda vertical, flotando, pataleando despacio para no hundirse. Tan llega a su lado y niega con la cabeza.

**t3-tan-senala · Tan** — verbo `senalar` · pose `GES-tan-E10-3` · atada a `voz:4` · f494 (estimado) · dura 50 f
  - Manera: Sin apuro y sin burla: Tan muestra, no reta.
  1. Apoyo antes: el agua (nadando).
  2. Anticipación: Mira la regla antes de levantar el brazo.
  3. Acción: Señala la regla con el dedo índice, sin apuro. Desde: el brazo derecho junto al cuerpo. Hacia: la rayita de arriba de la regla.
  4. Contacto: f506 (`accion:t3-tan-senala+12`), con la punta del dedo índice derecho, en la rayita de arriba de la regla, sin tocarla.
  5. Consecuencia en el medio: El brazo corta el agua despacio; dos burbujas suben. Efecto: `ninguno: el brazo solo corta el agua`. Sonido: ninguno.
  6. Recuperación y reacción: Baja el brazo despacio y mira a Tin. Tin mira la regla y se le caen los hombros.

**Voz:**

- Línea 3, Tin (hopeful, breezy): entra en f390, dura 90 f. «It's getting dark. So this is the bottom, right?»
- Línea 4, Tan (dry, patient): entra en f494, dura 130 f. «That's just where the sunlight fades. Less than two percent of the way.»

**Pausas:**

- Ninguna de más de 1,5 s.

- **Cámara:** empieza la línea del agua a 35 % del alto; termina agua abierta, la superficie ya fuera de cuadro por arriba; baja con ellos, sin cortes; velocidad: pareja: la regla recorre de 0 a ≈ 200 m en 304 fotogramas.
- **Fondo y luz:** oscuridad al empezar 5 %: azul claro; al terminar 55 %: azul apagado; la oscuridad llega dentro del plano, nunca por corte; círculo de luz: no hay.
- **Instrumento, regla de profundidad, a la derecha:** al empezar, marcador de ellos en 0 m; marcador del lápiz en ≈ 20 m; al terminar, marcador de ellos en ≈ 200 m; marcador del lápiz en ≈ 600 m y bajando.
- **Texto en pantalla:** «≈ 200 m», junto a la regla, a la altura del marcador de ellos, de f494 a f654.
- **Sonido:**
  - f350 (`escena`): burbujas y roce del agua al nadar
  - f390 (`voz:3`): el sonido de la superficie se apaga del todo
  - Música: vuelve la percusión con una capa menos
- **Lo que no puede pasar aquí:**
  - No hay suelo ni pared en este tramo: nadie se para sobre nada.
  - El lápiz nunca queda a la altura de ellos ni por encima.

## Dudas ya resueltas

- **En la subida, ¿el lápiz va por delante o por detrás de ellos?** Siempre por delante (menos hondo), y sale del cuadro por arriba.
