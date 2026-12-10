# Guion por acciones (E2 y E4 de la orden del 2026-12-09)

Un video del motor de acción ya no se escribe como un `.js` de coordenadas y fotogramas. Se escribe **un archivo de
acciones por escena** (datos, JSON) y un compilador lo convierte en el guion que el motor entiende.

```
pieza.json + escenas *.json  ──►  herramientas/compilar_guion.mjs  ──►  motor_de_accion/guiones/<id>.js (generado)
        tiempos de la voz ────────────┘                                   └─ llama a motor_de_accion/acciones.js
```

- **Compilar:** `node herramientas/compilar_guion.mjs motor_de_accion/guiones/acciones/<pieza>.pieza.json`
  (`--seco` valida sin escribir; `--json` saca la pieza resuelta para comparar dos compilaciones).
- **Otra toma de voz:** `--tiempos <json>` (o cambiar `tiempos` en la pieza). Las escenas no se tocan: se recompila y
  los fotogramas se mueven solos. Acepta `partitura.json`, `linea_de_tiempo.json` y `tiempos_de_toma.json`.
- **El guion generado no se edita.** Lleva arriba de dónde salió. Se prueba como cualquier guion:
  `FORMATO=16x9 SECO=1 node render.js <carpeta> <N> <paleta> <entorno> 1 <id>`.
- Los archivos de acciones viven en `motor_de_accion/guiones/acciones/` (junto al guion que generan, no en la carpeta
  de un video). Ejemplo que compila y se prueba en `probar_controles.py`: `prueba_e2_piloto_t01_t02.pieza.json`.

## La pieza (`<id>.pieza.json`)

| Campo | Qué es |
|---|---|
| `id` | nombre del guion generado |
| `tiempos` | de dónde salen los tiempos de la voz (ruta desde `video-studio/`) |
| `escenas` | archivos de escena, en orden (rutas junto a la pieza) |
| `suelo_y`, `espacio`, `elenco` | altura del suelo en el mundo, si es el entorno del espacio, quiénes actúan |
| `ficha`, `imagenes`, `poses`, `marcas`, `caras` | opcionales, comunes a todas las escenas |
| `respiro_f` (2), `cola_f` (6), `desfase_f` (0) | cuánto antes de su primera línea empieza una escena; aire tras la última; corrimiento de toda la toma |

## La escena

| Campo | Qué es |
|---|---|
| `antes_f`, `cola_f`, `sujeto_pct` | cuánto antes de su primera línea empieza (si no, `respiro_f`); aire tras su última línea si la sigue una escena sin voz; tamaño del sujeto (%) para la cámara por omisión |
| `id` | nombre corto (`t02`); otras escenas la nombran como `tramo:t02` |
| `voz` | las líneas de voz que caen en ella. **De ahí sale su lugar en el tiempo:** empieza `respiro_f` antes de su primera línea y termina donde empieza la siguiente. Sin voz, lleva `dura_f` |
| `sube_px` | cuánto sube la imagen por la franja de subtítulos (medido con `control_de_textos.py`) |
| `imagenes` | `{nombre: ruta}` de las láminas que usa |
| `poses` | poses propias: `{nombre: {base: "POS-espera-1", aF: [24, 40]}}` (una del banco con un ajuste) |
| `marcas` | momentos con nombre: `{"gancho": "voz:3-4\|par"}` |
| `acciones` | la lista, en orden. Cada una: `verbo`, sus campos, y `id` si otra acción necesita su resultado |

## Anclas (todo «cuándo»)

Forma: `BASE[.fin][+n|-n][|par]`. `.fin` es el final en vez del comienzo; `|par` sube al fotograma par (los contactos).

| Ancla | Fotograma |
|---|---|
| `voz:3`, `voz:3.fin`, `voz:3+72` | comienzo o fin de la línea 3 de la toma |
| `voz:2@off`, `voz:2@off.fin` | la palabra dentro de la línea. **Es una estimación** por el lugar de la palabra en el texto: la toma mide líneas, no palabras |
| `escena`, `escena.fin`, `tramo:t01.fin` | esta escena u otra |
| `pieza`, `pieza.fin` | la pieza entera |
| `marca:gancho-54` | una marca definida antes |
| `guino:E9` | un guiño de la partitura (si la fuente de tiempos los trae) |
| `accion:j1.fin+1` | cuando terminó otra acción (la resuelve el motor al cargar; solo hacia atrás) |
| `44` | fotograma escrito a mano. Se permite y el compilador los cuenta: lo normal es 0 |

**Lugares:** `[x, y]` o `[x, y, z]`, con la `y` medida desde el suelo; o `{"de": "duda", "dx": 1.2, "dy": 0.5}` relativo a
donde está otro personaje en ese momento.

## Verbos que hay (2026-12-09: los que pidió el tramo de prueba)

| Verbo | Qué hace | Campos (opcionales entre paréntesis) | Da |
|---|---|---|---|
| `colocar` | pone a alguien al empezar | quien, x, z (y, mira, cara, escala, veces) | |
| `ausente` | no se dibuja en el intervalo | quien, desde, hasta | |
| `mover` | de donde está a un lugar | quien, en, a (dura, suave, pose_al_salir, pose_al_llegar) | fin |
| `pose` | llega a una pose | quien, en, pose (transicion, suave, espera) | |
| `poses` | secuencia de poses a mano | quien, claves `[[cuándo, pose, suave?]]` | |
| `esperar` | espera viva, nadie congelado | quien, pose, desde, hasta (cada, fuerza, solo: "piernas") | |
| `asentir` | asiente escuchando | quien, en (pose, pose_baja) | |
| `cara` | cambia la cara | quien, en, cara | |
| `ciclo` | un ciclo del banco repetido | quien, ciclo, desde, hasta | |
| `volar` | vuela tendido a un lugar | quien, desde, a (hasta, pose, pose_final, tiende, endereza, estela) | fin |
| `festejar` | rebote corto en el sitio | quien, en, pose (carga, veces, cada) | fin |
| `tocar` | contacto sin daño (coloca o empuja) | quien, a, en (modo, corre, dist) | k, fin, finRecibe |
| `golpear` | gancho en el aire; el otro queda flotando | quien, a, en (sube, queda, acercarse, dura, pose_despedido, pose_queda) | k, fin, cae |
| `lamina` | una imagen en el mundo | nombre, imagen, claves `[[cuándo, x, y, tamaño]]` (capa, tipo, z, mascara, lineal) | |
| `camara` | el plano | desde, claves `[[cuándo, x, y, % del sujeto, suave?]]` | |
| `firma_entrada` | lápiz bumerán de apertura (fija del canal) | (atrapa, recibe, lapiz_hasta) | fin |
| `firma_salida` | cierre: quien lleva el lápiz lo pasa (si no es el lanzador) y el lanzador lo tira | lanza (pasa, de, lanzador = tan, hacia `[dx, dy]` en radios de cabeza, tono_final) | fin |
| `hundirse` | se encoge, baja y queda en la pose de bajar | quien, desde (dura = 30, baja = 0,6, pose) | fin |
| `nadar` | brazada alternada | quien, desde, hasta (cada = 12) | |
| `senalar` | señala | quien, en (pose, dura) | fin |
| `mirar` | inclina la cabeza 18° o gira | quien, en, hacia: arriba, abajo, izquierda, derecha (pose) | |
| `tantear` | los brazos buscan a ciegas | quien, desde, hasta (pose) | |
| `dibujar` | traza con el lápiz | quien, en (dura = 36, pose) | fin |
| `encender_luz` / `apagar_luz` | farol dibujado junto a la mano, que la sigue; deja `medidas.luz_propia` | quien, en (nombre, tam, color) / en | |
| `achatarse` | el peso en el cuerpo (`apl`) sobre la pose que tenga | quien, desde, hasta (cuanto = 0,25) | |
| `temblar` | vaivén pequeño (frío) | quien, desde, hasta (amplitud = 0,03) | |
| `posarse` | toca fondo, amortigua, nubecita | quien, en (baja = 0,5, pose) | fin |
| `arrodillarse` | agachado con una mano al suelo | quien, en | |
| `doblar_hoja` | el cruce al cuaderno del piloto (`jugadas2.cruce`) | en (quien, dura = 26, xs) | fin |
| `lapiz_cae` | el lápiz se le va de la mano a `quien`, toca el agua y anda suelto con su propia profundidad (lámina dibujada); deja `medidas.lapiz_cae.metros` por fotograma. Pide `firma_entrada` antes (2026-12-10) | quien, suelta, agua, claves `[[cuándo, metros, y]]` (y = null: no se dibuja) (recoge, x, y_agua, largo) | agua |
| `marca` | lo que el motor aún no dibuja: queda en `medidas.marcas` con sus fotogramas | nombre, desde (hasta) | |
| `profundidad` | una parada del descenso (la escribe la toma `parada`) | en, metros (quieto = 60, hasta) | |
| `descender` | enciende el descenso de la pieza (la escribe la toma `descenso`) | (quienes, burbujas, color_claro, color_hondo, hunde = 0,35) | |

## Lo que no hace falta escribir (omisiones, 2026-12-09)

Regla: una omisión no esconde una decisión; quien quiere otra cosa la escribe y manda lo escrito.
`"omisiones": false` en la pieza apaga las dos primeras (la pieza `prueba_e2_piloto_t01_t02` las lleva apagadas: es la copia exacta del guion a mano).

| Qué | Valor por omisión | Se cambia con |
|---|---|---|
| **Espera viva** | quien sostiene una misma pose 36 fotogramas o más (1,2 s) y no está `ausente` alterna con la pose de al lado cada 22 fotogramas (cuerpo entero), hasta 8 antes de lo siguiente | `espera_cada` en la pieza; `"espera": "piernas"` o `"no"` en la acción `pose` (va con la pose); `esperar` explícito para otra pose o ritmo |
| **Cámara de la escena** | plano fijo que contiene a los presentes por donde pasan en la escena: centro en el medio de la caja, sujeto al mayor % que deja 1,6 unidades de aire a los lados y 1,2 arriba y abajo, tope 50 %, con el `sube_px` de la escena. No mira las láminas | una acción `camara` (cuando el plano cambia, o hay un objeto que encuadrar, o el encuadre es una decisión) |
| `mover.dura` | par(10 + 4 × distancia), entre 12 y 40 fotogramas | `dura` |
| `volar.hasta` | 24 fotogramas después de `desde` | `hasta` |
| `pose.transicion` | 8 fotogramas | `transicion` |
| `golpear` | quien pega llega volando (`acercarse: [50, 14]`); el otro sale 1,2 atrás y 0,5 arriba y queda 1,5 atrás | `acercarse` (o `false`), `sube`, `queda` |
| `festejar` | 1 vez; con `veces`, una cada 20 fotogramas | `veces`, `cada` |
| `tocar.modo` | `coloca` | `modo` |
| `firma_entrada` | atrapa Tan, recibe Tin | `atrapa`, `recibe` |
| `colocar` | mira a la derecha, cara `concentrado`, escala 1, en el suelo | sus campos |

## Tomas compuestas

Una toma es una función que **devuelve acciones**; el compilador la expande antes de validar, así que lo expandido pasa
por las mismas comprobaciones y anclas. Se escribe con `"toma"` en vez de `"verbo"`. Se agregan en `TOMAS`
(`motor_de_accion/acciones.js`): `{ pide, opc, expande: a => [acciones] }`; puede devolver otras tomas; `mas(ancla, n)` corre un ancla.

| Toma | Qué hace | Campos | Se expande a |
|---|---|---|---|
| `entra` | entra alguien y lo reciben | quien, a (en = `escena-6`, dura = 32, pose_al_salir = `flota`, pose_al_llegar = `guardia`, reciben `[[quien, lugar, pose]]`) | `ausente` hasta que entra + `mover` + por cada uno que recibe, `mover` y `pose` escalonados (12 + 2·i y 20 + 2·i después) |
| `descenso` | coloca a los que bajan y enciende el descenso; una vez por pieza | (quienes, lugares, burbujas, color_claro, color_hondo, hunde) | `colocar` de cada uno + `descender` |
| `parada` | se frena a una profundidad, cada uno reacciona y vuelve a bajar | en, metros, reaccion `{quien: pose}` (quieto = 60, hasta, sigue, bajando) | `profundidad` + por cada uno: `pose` de reacción (escalonadas 6 fotogramas), `cara` de la ficha de esa pose en el banco y, salvo `sigue: false`, `pose` de bajar (`POS-espera-1-aire` Tin, `POS-espera-2-aire` Tan) |

**El descenso (forma «el viaje»).** Con `descenso` y las `parada`, el motor: sostiene la profundidad en cada parada y la
interpola suave entre una y otra; entre paradas hunde un poco los cuerpos y suelta burbujas (`humoC`); apaga el agua con
dos telones del mundo sobre el negro de `espacio` (claro: de 0 a 200 m; hondo: de 200 a 1.000 m; después, negro). Pide
`"espacio": true` y `"suelo_y": 60`. **No dibuja la regla:** deja en `eventos.json`, `medidas.descenso`, `metros` y `luz`
(0 a 1) por fotograma, y `paradas` y `viajes` con sus fotogramas, para que la composición la ponga.

```json
{ "toma": "parada", "en": "voz:4", "metros": 1000, "reaccion": { "tan": "GES-tan-E05-5", "tin": "POS-escucha-reacciona" } }
```

```json
{ "toma": "entra", "quien": "duda", "a": [1.3, 1.5, -1.0], "reciben": [["tan", [-0.44, 1.05], "guardia"], ["tin", [-2.1, 0.2], { "pose": "espera_mano_fuera", "espera": "piernas" }]] }
```
La pose de quien recibe puede ser un nombre o `{pose, espera}`.

**El orden en que se escriben las acciones no importa** (con omisiones encendidas): cada pose llega en su fotograma y
antes se sostiene la que venía en el tiempo; eso se resuelve al cerrar. `medidas.marcas` junta, además de las `marca`,
lo que dejan los verbos (zambullida, dibuja, posarse, doblez, lanzamiento).

## Agregar un verbo

Una entrada en `VERBOS`, en `motor_de_accion/acciones.js`. Nada más: el compilador lee esa misma tabla.

```js
senalar: { pide: ['quien', 'en', 'hacia'], opc: ['dura'], anclas: ['en'], quienes: ['quien'], da: ['fin'],
  hace: (c, a) => { const f = c.F(a.en); /* c.G[a.quien].pose.push(...) con c.Z('GES-…') y c.P(a.quien, a.hacia) */ return { fin: f + (a.dura ?? 20) }; } },
```

`pide`/`opc`: campos; `anclas`: los que son fotogramas; `claves`: listas cuyo primer elemento es un fotograma;
`quienes`: los que nombran a un personaje; `poses`: los que nombran una pose; `da`: lo que otra acción puede pedir
con `accion:id.campo`. En `hace`: `c.F` fotograma, `c.P` lugar, `c.Z` pose, `c.B` banco de jugadas.
Regla: un verbo dice **qué hace el cuerpo**, no de qué trata el video.

## Qué rechaza el compilador (NO COMPILA, con escena, número de acción y verbo)

Verbo desconocido; campo que falta o que el verbo no conoce; personaje fuera del elenco; pose `POS-`/`GES-`/`CIC-`
que no está en `bancos/pose/`; imagen no declarada; ancla mal escrita o que apunta a una línea, palabra, marca,
escena o acción que no existe; pose del banco que es de otro personaje (`para`); toma desconocida; acción que usa el resultado de otra posterior; claves fuera de orden.
Lo que **no** ve: si el resultado se ve bien. Eso sigue siendo la medida en seco y `control_previo.py`.

## Límites conocidos

- Los textos en pantalla (tarjetas, subtítulos) no están en el guion del motor: los pone `codigo/video.py`. No hay verbo de texto.
- Medido en los tramos 1 y 2 del piloto (13,9 s): a mano 60 sentencias y 4.342 caracteres; con omisiones y la toma, 22 acciones
  y 3.156 caracteres (más 7 líneas de pieza). Las láminas y la cámara con claves siguen siendo lo más largo de escribir.
- Una escena compilada sola no da lo mismo que dentro de la pieza en dos cosas del motor (`jugadas2.js`, `cerrar`):
  el sostén «a doses» depende del último golpe de toda la pieza (`peleaFin`, `SUELTOS`). Importa para E5.
