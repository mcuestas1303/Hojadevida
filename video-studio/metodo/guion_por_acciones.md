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
| `mover` | de donde está a un lugar | quien, en, a, dura (suave, pose_al_salir, pose_al_llegar) | fin |
| `pose` | llega a una pose | quien, en, pose (transicion, suave) | |
| `poses` | secuencia de poses a mano | quien, claves `[[cuándo, pose, suave?]]` | |
| `esperar` | espera viva, nadie congelado | quien, pose, desde, hasta (cada, fuerza, solo: "piernas") | |
| `asentir` | asiente escuchando | quien, en (pose, pose_baja) | |
| `cara` | cambia la cara | quien, en, cara | |
| `ciclo` | un ciclo del banco repetido | quien, ciclo, desde, hasta | |
| `volar` | vuela tendido a un lugar | quien, desde, hasta, a (pose, pose_final, tiende, endereza, estela) | fin |
| `festejar` | rebote corto en el sitio | quien, en, pose (carga) | fin |
| `tocar` | contacto sin daño (coloca o empuja) | quien, a, en (modo, corre, dist) | k, fin, finRecibe |
| `golpear` | gancho en el aire; el otro queda flotando | quien, a, en, sube, queda (acercarse, dura, pose_despedido, pose_queda) | k, fin, cae |
| `lamina` | una imagen en el mundo | nombre, imagen, claves `[[cuándo, x, y, tamaño]]` (capa, tipo, z, mascara, lineal) | |
| `camara` | el plano | desde, claves `[[cuándo, x, y, % del sujeto, suave?]]` | |
| `firma_entrada` | lápiz bumerán de apertura (fija del canal) | atrapa, recibe (lapiz_hasta) | fin |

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
escena o acción que no existe; acción que usa el resultado de otra posterior; claves fuera de orden.
Lo que **no** ve: si el resultado se ve bien. Eso sigue siendo la medida en seco y `control_previo.py`.

## Límites conocidos

- Los textos en pantalla (tarjetas, subtítulos) no están en el guion del motor: los pone `codigo/video.py`. No hay verbo de texto.
- El nivel de los verbos de hoy es de uno a uno con las llamadas del guion a mano: el archivo no es más corto. Lo que
  ahorra es no llevar fotogramas a mano, no copiar las ayudas en cada guion y fallar al compilar. Bajar la escritura
  pide verbos compuestos y valores por omisión (E3).
- Una escena compilada sola no da lo mismo que dentro de la pieza en dos cosas del motor (`jugadas2.js`, `cerrar`):
  el sostén «a doses» depende del último golpe de toda la pieza (`peleaFin`, `SUELTOS`). Importa para E5.
