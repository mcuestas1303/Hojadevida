# Biblioteca de jugadas de pelea — diseño 0.1 (Producción, 2026-12-05)

> Orden del Motor de contenido (2026-12-05), por el pedido del dueño: «necesito que robustezcamos la animación de Tin y Tan,
> más en las peleas […] las peleas se siguen viendo sumamente básicas con respecto a los videos que les he pasado de referencia».
> **Estado: diseño escrito. Construidas, solo las dos de la prueba (`jab` y `gancho_ascendente`), sin firmar.** Ninguna jugada
> entra al banco hasta pasar en un video real y tener las cinco firmas (`firmas.md`). Formato de uso: `plantillas/receta_de_video.md`.

## 1. Qué es una jugada

Una función del banco que recibe **quién, a quién, hacia qué lado, a qué altura y con qué fuerza**, y escribe sola las claves de
los dos personajes. Trae dentro, ya medido:

| Parte | Qué fija | Fuente |
|---|---|---|
| Estados | En cuál empieza y en cuál deja a cada personaje | Sección 2 |
| Tiempos | Anticipación, pausa quieta, contacto, pausa de impacto, seguimiento, recuperación | Sección 3 |
| Poses clave | 3 a 6 poses del esqueleto 2 por personaje (carga, contacto, sostén, salida) | `esqueleto2.js` |
| Reacción | Cómo queda el que recibe según altura y fuerza (sección 4) | Sección 4 |
| Trazo | Arco de borrón del miembro que golpea, calcos, estirar/aplastar, dibujos sostenidos 2 fotogramas | Sección 3 |
| Cámara | Su plano y su corte en el impacto, definidos respecto a los dos personajes, no al escenario | Sección 5 |
| Sonido | Qué efecto y en qué fotograma respecto al contacto | Informe de sonido de la prueba |
| Distancias | A cuánto se pega; cuánto retrocede el que recibe | Medidas de la prueba y `MEDIDAS` de `jugadas.js` |

## 2. Estados y encadenado

Estados: `guardia`, `agachado`, `extendido` (acaba de golpear, sin recoger), `en_el_aire`, `tambaleando`, `doblado`,
`en_el_suelo`, `de_espaldas`.

Cada jugada declara `entra` y `sale` para quien pega y para quien recibe. Dos jugadas encadenan si la salida de una está en la
entrada de la otra. **La recuperación de una jugada es la anticipación de la siguiente**: `jab` deja a quien pega `extendido`;
`gancho_ascendente` acepta `extendido` y su carga parte de ahí, sin pasar por la guardia. Eso es lo que la prueba enseña y lo
que el banco actual no puede hacer (cada `golpeDeFrente` vuelve a la guardia y pide 13 fotogramas propios).

Si no casan, el programa lo dice antes de abrir el motor y propone el puente (`levantarse`, `recuperar_guardia`, `girarse`).

## 3. Tiempos (a 30 f/s)

Manda la tabla medida por Keter (`estudios/2026-11-26_referencias_de_pelea_estudio_de_keter.md`, sección 3); donde no hay cifra
propia, el estudio del Motor (`estudios/2026-12-05_peleas_robustas_y_largo_a_shorts.md`, sección 3).

| Fase | Fuerza 1 (toque) | Fuerza 2 (golpe) | Fuerza 3 (remate) | En la prueba |
|---|---|---|---|---|
| Anticipación + pausa quieta | 4 + 2 f | 6 + 6 f | 8 + 6 f, con aplastar | Jab 6 + 6 · gancho 8 + 4 (sale del jab) |
| Recorrido y contacto | 1 f | 1 f, miembro estirado ×1,25 y arco | 1–2 f, cuerpo estirado ×1,15 y arco | 1 f en los dos |
| Pausa de impacto | 0–1 f | 2–3 f | 3–5 f, con temblor del que recibe | 3 f y 2 f (el temblor falta) |
| Lanzamiento del que recibe | — | 3–4 f con calcos | 3–4 f con 3 calcos | 4 f, 3 calcos |
| Desaceleración | — | derrape 6–8 f | 8–15 f flotando o girando en el ápice | 10 f en el ápice, con giro |
| Recuperación de quien pega | 4 f | 6 f | 10–14 f (aterriza y recoge) | 14 f |

Reglas: la pausa va **antes** del golpe; el impacto es más rápido que la preparación; estiramiento máximo en el contacto;
golpes débiles y esquives antes del fuerte; dibujos sostenidos 2 fotogramas durante el intercambio (los contactos caen en
fotograma par); no más de un cuadro de impacto de la capa fija por bloque.

## 4. Reacción del que recibe

| Altura × fuerza | Pose | Desplazamiento | Sale en |
|---|---|---|---|
| Cuerpo, 1–2 | Se dobla sobre el golpe (columna + 50), manos abiertas, cabeza cae | Retrocede 0,2 a 0,6 u | `doblado` |
| Cabeza, 1 | Cabeza atrás, columna − 15 | 0,1 u | `tambaleando` |
| Cabeza, 2–3 | Arqueado (columna − 25), estirado ×1,1 | Despedido: arriba y atrás, gira una vuelta, cae | `en_el_aire` → `en_el_suelo` |
| Piernas (barrido) | Pies arriba, cae de espaldas | 0,3 u | `en_el_suelo` |
| Caída al suelo | Aplastado 0,7 en el toque, rebote de 0,4 u, segundo toque 0,4, derrape con polvo y marca que se queda | 0,6 a 0,8 u | `en_el_suelo` |

Falta en la prueba y entra en la siguiente vuelta: temblor de 6 a 8 fotogramas alternando lados (amplitud a la mitad cada dos).

## 5. Cámara de la jugada

Definida respecto al punto medio entre los dos y a la dirección del golpe, para que valga en cualquier entorno y en los dos
encuadres (9:16 y 16:9 con la acción en la columna central: Motor, 9e):

- Plano de preparación: los dos enteros, diagonal del lado hacia donde saldrá despedido el que recibe.
- Corte en el contacto (fuerza 2–3): más cerca y más bajo, 3 a 4 fotogramas. Sin temblor: se corta.
- Vuelo: plano abierto que acompaña al despedido; en 16:9 no hace falta moverlo.
- Caída: corte a ras de suelo.
- El tercero (quien no participa) queda fuera de cuadro, del lado contrario al vuelo.

## 6. Lista de jugadas y orden de construcción

| # | Jugada | Entra (pega / recibe) | Sale (pega / recibe) | Estado |
|---|---|---|---|---|
| 1 | `jab` | guardia, extendido / guardia, tambaleando | extendido / doblado o tambaleando | En la prueba |
| 2 | `gancho_ascendente` | extendido, agachado / doblado, guardia | en_el_aire → guardia / en_el_aire | En la prueba |
| 3 | `caida_con_rebote` | — / en_el_aire | — / en_el_suelo | En la prueba (dentro del gancho) |
| 4 | `cruzado` | guardia, extendido / guardia | extendido / tambaleando | Por hacer |
| 5 | `patada_frontal` | guardia / guardia, tambaleando | guardia / derrapa → guardia | Por hacer |
| 6 | `esquive_y_contra` | guardia / extendido | agachado / extendido | Por hacer |
| 7 | `bloqueo` | guardia / extendido | guardia / guardia | Existe sin estados |
| 8 | `barrido` | agachado / guardia, tambaleando | agachado / en_el_suelo | Por hacer |
| 9 | `levantarse` | en_el_suelo | guardia | Por hacer |
| 10 | `patada_giratoria` | guardia / tambaleando | de_espaldas → guardia / en_el_aire | Por hacer; la más difícil con un muñeco de perfil |
| 11 | `agarre_y_lanzamiento` | guardia / doblado, tambaleando | guardia / en_el_aire | Por hacer |
| 12 | `contra_pared` u objeto | — / en_el_aire | — / en_el_suelo, con daño que se queda | Por hacer |
| 13 | `combo` | Lista de 2 a 4 de las anteriores con una sola recuperación | | Sale del encadenado |

Orden: 4, 6, 5, 9, 8 (con eso ya hay intercambio de ida y vuelta), después 11, 12, 10.

## 7. Límites vistos en la prueba (no resueltos)

- **Proporciones de Tin y Tan:** cabeza de ≈ 2 R de diámetro y brazo de 1,5 R. El puño no pasa de la altura de la propia
  cabeza: un gancho solo llega al mentón de un rival más alto si el rival está doblado. La cabeza grande tapa al otro cuando
  están a distancia de puño. No se cambian sin el Creador y el dueño; se coreografía alrededor (el golpe al cuerpo va primero).
- **Perfil:** no hay vista de frente ni de espalda; los giros son un truco de cadera y hombros.
- **Calcos y arco** se ven en imagen fija; si se leen en movimiento solo lo dice quien vea el video.
- Las dos jugadas de la prueba están escritas con posiciones fijas en `guiones/prueba_pelea_v2.js`: todavía no son funciones
  con parámetros. Pasarlas a parámetros es el paso siguiente si el dueño dice que se sigue por aquí.

## 8. Estado al 2026-12-05 (tarde): jugadas como funciones y consecuencia separada

Orden del Motor, fases (a) y (b). Código: `motor_de_accion/jugadas2.js` (`banco2`); prueba: `guiones/prueba_jugadas_escalas.js`;
firmas: `proyectos/2026-12-05_prueba_jugadas_escalas/07_revision/firmas.md` (puerta: PASA, vía 1). **Sigue EN PRUEBA: nada de
esto está en el banco firmado** (`firmas.md` del banco sigue vacío) y ninguna pieza lo ha usado en un video.

| Pieza | Qué recibe | Estados (entra → deja) | Estado |
|---|---|---|---|
| `jab` | pega, recibe, k, fuerza 1–3, tras | guardia, extendido / guardia, tambaleando, doblado → extendido / doblado | Función; en la prueba firmada |
| `ganchoAscendente` | pega, recibe, k, fuerza, tras | extendido, agachado, guardia / doblado, guardia, tambaleando → guardia / en_el_aire | Función; en la prueba firmada |
| `consecuencia('caeYRebota')` | la jugada, alcance, altura | en_el_aire → en_el_suelo | Corre; 13 fotogramas vistos; sin firmar |
| `consecuencia('despedidoPorEscalas')` | la jugada, escalas [{nombre, pinta, ancla}], dura, razon, altura | en_el_aire → en_el_aire (se borra) | En la prueba firmada, con 2 láminas provisionales |

- La jugada devuelve quién quedó en el aire, desde dónde y hacia qué lado; la consecuencia solo lee eso. Cambiar de consecuencia
  no toca la jugada (probado: misma pelea con `?variante=rebote`).
- El lado sale de las posiciones (quien pega mira al que recibe); el fotograma de contacto se calcula solo si viene `tras`.
- Si los estados no casan o dos claves se cruzan, queda en `MEDIDAS.avisos` / `MEDIDAS.claves_cruzadas` y en la consola.
- Cada escala es una lámina; todas comparten el punto donde quedó el lugar de partida y se encogen en exponencial, así cada una
  termina siendo un punto de la siguiente. La escala entra con fundido de 18 fotogramas: sin eso el control de destellos frena
  (salto de luz a pantalla completa). Marcas de sonido: `despegue` y `escala_<nombre>` en el fotograma en que cada una se ve.
- Falta para (c): láminas reales, entorno espacio, poses de vuelo del Creador (`vuela`, `vuela_sube`, `planea`), más de dos
  escalas, que el remate se lea en teléfono, y el reparto de `personajes/JUGADAS.md` (Tan abre, Tin cierra, lápiz en la mano).

## 9. Estado al 2026-12-05 (noche): empalme sobre imágenes reales («producir o integrar», motor 9g)

Prueba: `guiones/prueba_empalme_espacio.js`; firmas: `proyectos/2026-12-05_prueba_empalme_espacio/07_revision/firmas.md`
(puerta: PASA, vía 1). **Sigue EN PRUEBA**: nada de esto está en el banco firmado.

- `despedidoPorEscalas` acepta paradas con `imagen` (recurso real) además de `pinta` (dibujada). La imagen se suma como luz sobre un
  telón negro (regla 0.1 de `entornos_reales/README.md`). Campos por parada: `ancla`, `tapar`, `gira`, `niveles` (solo corte de
  punto negro), `mascara` (radial a negro: sin borde), `entra` [empieza, completa] en veces la base, `sube` (entra desde abajo por
  movimiento), `adios`, `astro` [cx, cy, r] para el control de cruces. `ritmo` reparte el alejamiento por tramos; `papel` da el
  borde de tijera al despedido.
- Objetos de paso (guiños): `{ nombre, imagen, parada, pos, tam, minimo, delante, relleno, gira }`. Entran deslizándose desde fuera
  del cuadro y `gira` (grados por fotograma) los hace dar vueltas sobre sí (pedido del dueño, 2026-12-05).
- **Nada entra por corte ni por fundido**: paradas y objetos entran por movimiento o creciendo. La entrada de una parada con `sube`
  no debe caer en el tramo acelerado del `ritmo`: sube demasiado rápido y el control la frena.
- **Control automático antes de pedir firmas:** `python herramientas/control_empalme.py <carpeta del render> [f0] [f1]`: bordes de
  imagen, cruces sobre un astro, tamaño del guiño (0,6 a 1,2 cabezas ≥ 12 fotogramas), contraste ≥ 3:1 y apariciones de golpe
  (luz nueva aislada ≤ 0,25 % del cuadro entre dos fotogramas). Si no pasa, se corrige sin gastar firma.
- Lección de costo: las dos veces que continuidad dijo NO fue por cosas que un programa ve (cruce, borde, tamaño, aparición de un
  fotograma). Con el control completo, la tercera vuelta aprobó a la primera en los cinco oficios (`costos/registro.csv`).
- Pendiente: sistema solar tenue (límite: no se sube ganancia); tramo casi negro de 0,7 s antes de la galaxia; empalme sobre clip
  de video (no solo imagen fija); Grupo Local dibujado.
- **Control de forma** (motor 9i, claves de estructura y de número): `python herramientas/control_de_forma.py <carpeta del render>
  <forma.json>` compara las cuentas de la orden (fotogramas, golpes, jugadas, paradas, objetos, planos, marcas y fotogramas entre
  dos marcas) con lo que midió el motor y reporta esperado, obtenido y diferencia. Es informe, no puerta: si una cuenta obliga a
  estirar o cortar la acción, manda la acción y se avisa al Motor. Solo cuenta lo declarado al motor, no lo que trae una foto.
- **Formato 16:9 (2026-12-05, adelanto del piloto):** `FORMATO=16x9 node render.js …` graba en 1920x1080; `escena.html` lo recibe
  como `formato=16x9`. Sin la variable sale el Short de siempre (comparados 6 fotogramas de la prueba de empalme: idénticos). El
  alto de cámara `yP` se sigue escribiendo sobre 1920 y se reparte solo. Visto en fotogramas sueltos, sin firmar: la acción queda
  en la columna central (recortable a vertical); las paradas del espacio dejan los lados vacíos y habrá que componerlas a lo ancho.
- `control_de_forma.py` mide además `color_plano` (cuadro lleno de un solo color en un tramo de fotogramas), para apertura y cierre.

## 10. Estado al 2026-12-05 (madrugada): pelea sin suelo, viaje con llegada y control de personajes (bloque B del piloto)

Prueba: `guiones/prueba_bloque_b_espacio.js` (16:9, `FORMATO=16x9`). Lo nuevo en `jugadas2.js`:

- **Jugadas sin suelo.** `jab` y `ganchoAscendente` usan la altura de `lugar`; con `y > 1` no hay aterrizaje ni polvo, el gancho usa
  `ganchoAire` (brazo más arriba, cabeza atrás) y termina en `vuelaSube`. `aguanta: true`: el que recibe está crecido y no se mueve.
  `sinPlano: true`: la cámara la pone el guion con `B.plano`.
- **`despedidoPorEscalas` con `desdeEspacio`, `llega`, `siguen`, `centro`/`centroFin` y `vuelo`.** La pelea ya ocurre junto a la primera
  parada; el despedido no se encoge ni se borra, llega a la última parada; los que siguen vuelan detrás alternando `vuela` y `vuelaB`
  con vaivén (no quedan congelados); `vuelo` es el adelanto del despedido al despegar, a mitad y al llegar.
- **Lápiz de Tin:** `B.lapiz('tin', 'aF')`. Va en la mano que NO golpea (el gancho lo da `aB`). `B.relevo(f0, f1)` declara un tramo sin
  lápiz; `B.salida(q, f0, f1)`, una salida de cuadro.
- **Tamaño del rival.** La escala del motor no es el número de la hoja del Creador: a escala 1 el rival de pie con rizo mide **1,30**
  veces a Tin de pie (`guiones/calibra_tamano.js`: 341 px contra 262; `MEDIDAS2.rivalBase`). El tope «1,5» es escala **1,154**; el
  «1,25 de siempre», 0,96. En el guion: `escala: 1.5 / MEDIDAS2.rivalBase`.
- **Calcos:** en el aire duran 4 fotogramas (antes 6 y 9).
- **Trampas vistas:** (1) una jugada escribía una clave en el fotograma 0 si quien pega no había golpeado antes y el guion lo había
  movido a mano: ahora nunca escribe antes de su última clave. (2) El borde de papel entraba un fotograma tarde porque `esqueleto2` se
  instala después del guion: ahora se instala antes de dibujar cada fotograma (`PREVIOS`). (3) Un personaje acostado mide de largo lo
  que mide de alto: el encuadre tiene que alcanzarlo.

**Control de personajes** (`herramientas/control_de_personajes.py <carpeta del render>`, sirve con `SECO=1`; 100 fotogramas ≈ 100 s).
`jugadas2.js` mide en cada fotograma la silueta dibujada de cada uno (con su giro) en celdas de 20 px y `escena.html` añade a las
pistas la mano y el pie de atrás. Comprueba: nadie cortado por el borde salvo salida declarada; nadie montado sobre otro fuera de un
golpe (k−10 a k+16); calcos de 4 fotogramas o menos; rival ≤ 1,5 de Tin; lápiz de Tin en todo fotograma en que se le ve salvo relevo
declarado; al menos una mano de Tin y de Tan a la vista; ninguna cabeza salta más de 1,2 radios en un fotograma fuera de un golpe
(k−6 a k+3) o de un despegue. Va junto a `control_empalme.py`, antes de pedir firmas. No ve lectura ni intención.

Pendiente anotado (decisión del Motor, no se toca ahora): la llegada a la Vía Láctea se lee débil (termina en ≈ 10 % del ancho).

### 10.1 Tercer intento (2026-12-05): el golpe conecta y lo mide un programa

- **Qué falló:** tras bajar al rival a su tope y alejar a Tin para el relevo, el gancho quedó a ≈ 130 px del rival; la estrella salía
  junto a la cara de Tin. Ningún control lo veía.
- **Control (para toda jugada de fuerza 2 o 3, no solo este gancho):** en el fotograma de contacto `jugadas2.js` mide del puño que
  pega y de su estrella a la silueta dibujada del que recibe, del puño a la cabeza de quien pega y el hueco entre las dos cabezas
  (`MEDIDAS.personajes.contactos`). `control_de_personajes.py`, comprobación 8: puño y estrella a 0,35 radios de cabeza o menos; puño
  fuera de la cabeza de quien pega (en el gancho, a 2 radios o más: si no, el brazo se esconde detrás de la cabeza); cabezas
  separadas por medio radio o más (si se tocan, se lee cabezazo). Un golpe fuerte sin medida también es «no pasa».
- **Gancho en el aire:** `ganchoAscendente` coloca solo a quien pega: `MEDIDAS2.ganchoAire` guarda dónde queda el puño respecto al
  cuerpo (`mano`) y dónde queda el mentón del que recibe por unidad de escala (`menton`). Vale para un rival de cualquier tamaño.
  La pose `ganchoAire` lleva el brazo de atrás a ≈ 45° hacia adelante y arriba, y largo (2,4): con la cabeza grande de los palitos un
  brazo corto o vertical no se ve. Si se cambia la pose, se vuelve a medir `mano` en seco. La versión con suelo no cambió.
- **Comprobación 9:** la mano del lápiz de Tin no queda sobre su cara fuera de un golpe o un relevo. En `vuela`, `vuelaB` y
  `vuelaSube` la mano del lápiz va abajo; la que sube es la libre.
- **Despedido que llega:** vuela a unos desde el despegue (`SUELTOS`); el sostén a doses queda para la pelea.
- **Tras el gancho** quien pegó queda bajo el rival: el guion lo retira antes del viaje (`lugar.tin`), o se monta sobre el despedido.
- **Resultado:** continuidad aprobó a la tercera y firmaron los otros cuatro; puerta PASA. Pendiente para el video real (no
  bloqueó): vuelo de Tin y Tan aún rígido, rival quieto al llegar, el evento se marca un fotograma antes del impacto visible, las
  paradas del viaje sin marca visual en su fotograma, la estrella tapa el puño, y exportar en rango tv (`yuv420p`).


### 10.2 Bloque A (2026-12-05): estorbar sin golpear, láminas con gesto y estela de vuelo

- **Qué falló a la primera:** el empuje del rival se leía golpe a la cara (estrella sobre la cara de Tan) y el toque de Tan dejaba al
  rival doblado y quieto hasta el gancho (se leía paliza). Regla del Motor: el rival estorba con el cuerpo, nunca con golpe a la cara,
  y nadie recibe un golpe fuerte sin haber vuelto a guardia.
- **`toque({ pega, recibe, k, modo, corre })`:** `empuja` = dos manos abiertas al pecho, sin estrella ni gota; `coloca` = toque de
  fuerza 1 con estrella chica en la punta de la mano. El que recibe resbala `corre` y vuelve a guardia en k+17 (`finRecibe`).
  Distancias medidas en seco: `MEDIDAS2.empuja` y `MEDIDAS2.coloca`.
- **Comprobación 8 ampliada** a toques (mano o estrella a 0,35 radios o menos; aire entre cabezas ≥ 0,5 radios siempre).
  **Comprobación 11, «nadie se ensaña»:** quien estorba no lleva estrella y sus manos quedan a 1,15 radios o más del centro de la
  cabeza del otro; un golpe de fuerza 2 o 3 solo cae sobre quien está en guardia, salvo combo (golpe previo a 30 fotogramas o menos).
- **Láminas:** `lamina({ nombre, imagen, tipo, pos, tam, … })`; una imagen real lleva corte de negros y máscara radial (aditiva).
  **Comprobación 10:** real ↔ dibujado solo dentro de un `gesto(q, f0, f1)` declarado, y ninguna lámina aparece grande si no entra
  desde fuera del cuadro.
- **Otras piezas nuevas:** `crece(q, f0, pasos)`, `quedaEnElAire` (consecuencia: el golpeado sube y queda flotando), `espacio()`
  (fondo negro con borde de papel para todos) y `estela(q, f0, f1, v)`: una bocanada plana cada 3 fotogramas desde los pies, sin
  gravedad, 0,5–0,95 s de vida (`cambios/2026-12-05_estela_de_vuelo.md`). `despedidoPorEscalas` la pone sola a quienes siguen.
- **Resultado:** continuidad aprobó a la segunda (`e8f8c02366ea`). Pendiente para el piloto (no bloqueó): 15–20 px más de aire en el
  empuje, estrella del toque suelta dos fotogramas, rival ≈ 2,8 s en la misma guardia antes del gancho, Tin agachado delante de las
  piernas del rival, Tierra dibujada tangente a la cabeza del rival, estela de Tin en fila pareja (variar la distancia) y la de Tan en
  racimo pegado a los pies al flotar (bocanadas más chicas y espaciadas), Tierra final de ≈ 5 px.

### 10.3 Bloque C (2026-12-05): tono plano, lápiz que cambia de mano a la vista, remate y cierre

- **`papel({ color, op, z })`:** el tono plano del canal. Sin `z` va pegado a la cámara y tapa todo (apertura, f0–f5). Con `z` es un
  telón en el mundo: tapa lo que queda detrás y deja delante a quien esté más cerca. Así el sujeto entra opaco sobre el papel y es el
  fondo el que funde a negro por detrás (8 f), y en el cierre Tin y Tan no se disuelven. **Un corte seco de papel a negro no pasa el
  control de destellos** (salto de pantalla completa de 209).
- **`lapizSuelto(tramo)`:** el mismo lápiz en el aire. Los extremos se anclan a la mano del lápiz (`aF`) de quien lo tiene o a un punto
  medido desde ella en radios de cabeza; salto corto con `arco` o curva con `bez`. Medidas que quedaron (parten de las del Creador):
  vuelta 10 f, atrapa 2, pase 8 (estira 3, salto 4, asienta 1); salida: pase 8, impulso 4, lanza 4, ida 8 y 16 más hasta perderse.
  Tin y Tan a 1,95 unidades, Tan delante; salto de mano a mano ≈ 1,0 radios. La mano del lápiz es `aF`; el gancho pega con `aB`.
- **Comprobación 12:** el lápiz siempre está en una mano o en el aire dentro del cuadro; salto de mano a mano ≤ 1,5 radios.
- **`quedaAtras`** (remate del largo): el rival sale despedido, se achica y queda quieto y atrás. Vueltas enteras, o salta al terminar
  el giro (fue el «no» de la primera vuelta). Escala de reposo 0,26 ≈ 50 px de alto en 1920×1080 (pedido del Motor: 44–56).
- **Comprobación 13:** nadie gira más de 60° de un fotograma al siguiente fuera de un golpe (`g` en `pistas.json`). Los cortes de
  cámara quedan exentos en la 7 y la 13.
- **`control_de_forma.py`, `color_plano` con `"puntos": 0`:** mira a tamaño completo que no quede ningún resto sobre el plano.
  La estela deja de soltar bocanadas 31 f antes de que el cuadro llegue al tono plano.
- **Pendiente para el piloto (no bloqueó):** trazo del rival en reposo fino (≈ 2 px; engrosar antes que agrandar), cuerpos crema casi
  invisibles sobre el papel en f6–f8, el lápiz llega desde el lado del rival, relevo de salida chico para teléfono, lápiz amarillo
  sobre el Sol amarillo, eco de impacto que duplica a Tin, Tan ≈ 3 s en la misma pose.
