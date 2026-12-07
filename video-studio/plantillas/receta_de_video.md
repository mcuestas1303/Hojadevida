# Receta de video — formato 0.1 (propuesta de Producción, 2026-12-05)

> Encargo del Motor (orden del 2026-12-05): «el formato de la receta sacado del guion del short 5, pensado ya para movimientos
> con parámetros y no solo para las escenas actuales». Método 4, sistema S3.
> **Estado: formato propuesto. No hay todavía programa que lo lea** (`receta_a_guion` está por hacer) ni banco firmado.
> El ejemplo del final es el short 5 vuelto a escribir en este formato, a mano, para comprobar que el formato alcanza.

## 1. Qué es y qué reemplaza

Hoy un video son dos archivos escritos a mano: `motor_de_accion/guiones/<id>.js` (≈ 300 líneas de coordenadas y cámaras) y
`proyectos/<video>/codigo/video.py` (≈ 80 líneas: voz, datos, portada, estilo). La receta es **un** archivo,
`proyectos/<video>/receta.json`, de ≈ 60 a 100 líneas, del que salen los dos. La hoja de video del Generador **es** esta
receta: el Generador llena los bloques `ficha`, `voz`, `datos`, `portada` y `universo`; Producción llena `accion`.

Se eligió JSON porque lo leen Python y Node sin instalar nada. Todo campo admite al lado un `"nota"` de texto libre.

## 2. Los bloques

| Bloque | Lo llena | Qué lleva | De dónde salía antes |
|---|---|---|---|
| `ficha` | Generador | código, título, pregunta de búsqueda, duración objetivo, tanda | `00_brief.md`, `publicacion.md` |
| `comun` | Motor (orden de tanda) | entorno, paleta, voces, forma, técnica de llegada. Igual en toda la tanda: se escribe una vez y cada receta lo cita por nombre | Dirección de cada video |
| `elenco` | Generador | quién actúa y con qué objeto; colores ya medidos sobre el entorno | Dirección, hoja de personaje |
| `voz` | Generador | líneas numeradas y finales: quién, texto en inglés, subtítulo en español, y `recorte` (orden en que se quitan si no caben) | `LINEAS` de `video.py` |
| `datos` | Generador | tarjetas de dato: texto exacto, a qué línea de voz o a qué golpe se atan, fuente | `datos()` de `video.py` |
| `portada` | Generador | los dos renglones del fotograma 0 | `portada()` de `video.py` |
| `universo` | Generador | qué entra del video anterior, qué queda para el siguiente (objeto y momento) | Brief, registro de pistas |
| `accion` | Producción | la lista ordenada de **jugadas** (sección 3) | El guion `.js` entero |
| `sonido` | Producción | patrón de música y excepciones; los efectos los trae cada jugada | `video.py`, a mano |

## 3. El bloque `accion`: una lista de jugadas

Cada elemento es una jugada del banco con sus parámetros. **El guion no lleva coordenadas ni fotogramas**: los calcula el motor.

```json
{ "jugada": "gancho", "pega": "tin", "recibe": "rival", "lado": "der", "altura": "cabeza", "fuerza": 3,
  "con": "regla", "sale": "volando", "hacia": "torre_pc", "ancla": "voz:3:fin", "dato": "no anunciado" }
```

| Campo | Qué dice | Valores |
|---|---|---|
| `jugada` | Nombre en el banco | Ver la lista de abajo |
| `pega`, `recibe`, `quien` | Quién hace y a quién | Ids del elenco |
| `lado` | Hacia qué lado de la pantalla va la acción | `izq`, `der` |
| `altura` | Dónde cae el golpe | `cabeza`, `cuerpo`, `piernas` |
| `fuerza` | 1 a 3. Decide anticipación, cuánto vuela el que recibe, tamaño del impacto, sonido y cámara | 1 toque · 2 golpe · 3 remate |
| `con` | Arma u objeto | Id de un objeto del elenco o del entorno |
| `sale` | Cómo queda el que recibe | `firme`, `tambalea`, `derrapa`, `volando`, `al_suelo` |
| `hacia` | Contra qué del entorno (lo rompe y el daño se queda) | Id de una pieza del entorno |
| `ancla` | Con qué se sincroniza | `voz:<línea>:inicio`/`fin`, `tras:<n> f`, o nada (encadena) |
| `dato` | Tarjeta que entra con el contacto | Nombre en `datos` |
| `camara` | Solo si se quiere otra que la de la jugada | `general`, `detalle`, `sigue`, `corte_triple` |

**Lo que cada jugada del banco trae ya medido** (y por eso no se escribe en la receta): sus poses clave y sus tiempos según
la tabla del estudio de referencias (anticipación con pausa, contacto en 1 o 2 fotogramas, lanzamiento, desaceleración,
recuperación); la reacción del que recibe; distancias de contacto; su cámara; su sonido; y **en qué estado empieza y en cuál
termina** cada personaje (`guardia`, `agachado`, `en_el_aire`, `en_el_suelo`, `de_espaldas`).

**Encadenado.** Una jugada sin `ancla` empieza en la recuperación de la anterior. Solo puede seguirla si el estado de salida
de una casa con el de entrada de la otra; si no casa, el programa lo dice antes de abrir el motor («tras `barrido`, el rival
queda `en_el_suelo`: `gancho` pide `guardia`; falta `levantarse`»). La transición la calcula el motor.

**El tercero.** Quien no participa en una jugada espera fuera de cuadro, del lado contrario al vuelo; es regla del molde, no
se escribe.

### Jugadas del banco

| Estado | Jugadas |
|---|---|
| Existen y pasaron la puerta (shorts 4 y 5), pero **sin** estados ni cámara propia | `golpe_de_frente` (puño, hombro, planta del pie, arma), `saltito`, `bloqueo`, `entrada_por_grieta`, `objeto_cae`, `objeto_se_rompe`, `explosion_por_fases` (fuego plano), `carrera`, `firma_lapiz` (capa fija) |
| Poses sueltas que no son jugada todavía | gancho, esquiva, patada recibida, mazo arriba/abajo, sentado, susto |
| No existen (pedido del dueño del 2026-12-05: peleas más robustas) | `jab`, `gancho`, `patada_frontal`, `patada_giratoria`, `barrido`, `esquive_y_contra`, `agarre`, `lanzamiento`, `contra_pared`, `combo` (2 a 4 golpes encadenados), `caida_con_rebote`, `levantarse`, `pelea_en_el_aire`, `usar_objeto` |
| Para la tanda 02 (formas sin pelea) | `comparar_a_contra_b`, `objeto_se_transforma` |

Una jugada nueva entra a esta tabla cuando pasa en un video real y los cinco oficios la firman en
`motor_de_accion/banco/firmas.md`. Mientras tanto, la receta la marca `"a_medida": true` y la pieza pasa por la vía 1 de la puerta.

## 4. Qué comprueba el programa antes de gastar nada

1. Toda `voz` citada en un `ancla` existe; todo `dato`, también; todo id está en `elenco` o en el entorno.
2. Los estados encadenan (sección 3).
3. La suma de duraciones estimadas cabe en `ficha.duracion_s` (cada jugada trae su duración; la voz, la duración medida de la toma; antes de tenerla, palabras ÷ 170 por minuto).
4. La voz es una sola toma con el guion entero (`herramientas/voz_gemini.py`; Tin = Puck, Tan = Kore; dueño, 2026-12-08) y va **antes** del render: los tiempos de cada línea salen de la toma, no de una estimación. Cada línea dura 2 s o más y lleva su `voz.estilo` de la partitura; ya no hay tope de palabras por línea. La toma no se acelera (`ritmo_voz` 1.0, ritmo por estilo, ≈ 170 palabras por minuto) hasta que el dueño diga si el 110 % vale para estas voces, y no se recorta al ras: si sale larga, se ajusta la acción.
5. Cuánto del video sale del banco (jugadas firmadas ÷ total): va a `costos/registro.csv`, columna `del_banco`.

Después corre lo de siempre: `cadena_animatica.py` (pasada en seco, control de encuadre, hojas) y, con la voz, la cadena de pieza.

## 5. Límites conocidos

- La receta no resuelve que el muñeco sea rígido (11 números por pose): una `patada_giratoria` necesita primero el esqueleto
  ampliado (diagnóstico de peleas del 2026-12-05, escalón 1).
- Si una acción «se entiende» no lo mide ningún control: el primer video de cada jugada nueva lo mira una persona (condición Q5).
- Variedad: dos recetas con las mismas jugadas en el mismo orden dan el mismo video con otro texto. El programa avisará si una
  receta repite la secuencia de la anterior.

## 6. Ejemplo: el short 5 (TIN-EN-S-005) escrito como receta

Hecho a mano desde `guiones/tin_en_s_005.js` y `codigo/video.py`. Sirve de prueba del formato: cuando exista el programa, esta
receta debe dar el mismo control de encuadre en PASA que el guion a mano. Las posiciones exactas del guion original no están
aquí a propósito.

```json
{
  "ficha": { "codigo": "TIN-EN-S-005", "titulo": "Is GTA 6 Coming to PC? Here's What's Announced",
             "pregunta": "is gta 6 coming to pc", "duracion_s": [29, 32], "tanda": "01" },
  "comun": { "entorno": "patio_tienda_de_computadoras", "paleta": "b_noche_de_tinta",
             "voces": { "tin": "Puck", "tan": "Kore" }, "motor_voz": "gemini-3.8-flash-tts", "ritmo_voz": 1.0, "forma": "pregunta con la respuesta delante" },
  "elenco": { "tin": {}, "tan": {}, "rival": { "color": "fucsia" },
              "objetos": ["regla", "paquete", "telescopio", "torre_pc", "caja_registradora"] },
  "voz": [
    { "n": 1, "quien": "tan", "en": "Is GTA 6 coming to PC?", "es": "¿GTA 6 va a salir en PC?" },
    { "n": 2, "quien": "tin", "en": "Not announced.", "es": "No está anunciado." },
    { "n": 3, "quien": "tin", "en": "Rockstar hasn't announced a PC version.", "es": "Rockstar no ha anunciado ninguna versión de PC." },
    { "n": 4, "quien": "tin", "en": "It's on PlayStation 5 and Xbox Series X and S.", "es": "Está en PlayStation 5 y Xbox Series X y S.", "recorte": 1 },
    { "n": 5, "quien": "tan", "en": "How long last time?", "es": "¿Cuánto tardó la vez pasada?" },
    { "n": 6, "quien": "tin", "en": "GTA 5 took about a year and a half to reach PC.", "es": "GTA 5 tardó cerca de un año y medio en llegar a PC." },
    { "n": 7, "quien": "tan", "en": "Subscribe for facts, checked.", "es": "Suscríbete: aquí los datos van comprobados." },
    { "n": 8, "quien": "tin", "en": "Red Dead Redemption 2: about a year.", "es": "Red Dead Redemption 2: cerca de un año." },
    { "n": 9, "quien": "tin", "en": "Files that say 'GTA 6 for PC' are not from Rockstar.", "es": "Los archivos que dicen ser “GTA 6 para PC” no son de Rockstar." },
    { "n": 10, "quien": "tin", "en": "Some carry malware.", "es": "Algunos traen programas maliciosos." },
    { "n": 11, "quien": "tan", "en": "Don't download them.", "es": "No los descargues." },
    { "n": 12, "quien": "tin", "en": "No official PC date. As of today.", "es": "No hay fecha oficial para PC. A hoy." }
  ],
  "datos": {
    "no anunciado": { "renglones": ["GTA 6 on PC:", "[not announced]", "{sello}"], "fuente": "rockstargames.com/VI" },
    "consolas": { "renglones": ["out on:", "PlayStation 5", "Xbox Series X|S"] },
    "medida 1": { "barra": 1.0, "renglones": ["GTA 5 → PC", "[574 days]", "Sep 17, 2013 → Apr 14, 2015"] },
    "medida 2": { "barra": 0.653, "suma_a": "medida 1", "renglones": ["Red Dead Redemption 2 → PC", "[≈ 1 year]", "Oct 26, 2018 → Nov 5, 2019"] },
    "archivos": { "renglones": ["'GTA 6 for PC' files:", "not from Rockstar"] },
    "malware": { "renglones": ["[some carry malware]", "Malwarebytes, Aug 24, 2026", "Huntress, Sep 9, 2026"] },
    "sin fecha": { "renglones": ["GTA 6 on PC:", "[no official date]", "{sello}"] }
  },
  "portada": ["GTA 6 PC?", "Facts, Checked"],
  "universo": { "entra": ["caja_registradora rota en el suelo", "marca en la pestaña"],
                "queda": ["telescopio de cartón", "torre_pc rota", "segunda marca en la pestaña"] },
  "accion": [
    { "jugada": "firma_lapiz", "parte": "regreso" },
    { "jugada": "entrada_por_grieta", "quien": "rival", "ancla": "voz:1:inicio" },
    { "jugada": "golpe_de_frente", "pega": "tin", "recibe": "rival", "fuerza": 2, "sale": "volando", "ancla": "voz:2:inicio", "dato": "no anunciado" },
    { "jugada": "golpe_de_frente", "pega": "tan", "recibe": "rival", "con": "hombro", "fuerza": 2, "sale": "derrapa", "ancla": "voz:3:fin" },
    { "jugada": "golpe_de_frente", "pega": "tin", "recibe": "rival", "con": "regla", "fuerza": 2, "sale": "volando", "dato": "consolas" },
    { "jugada": "golpe_de_frente", "pega": "tan", "recibe": "rival", "con": "planta_del_pie", "fuerza": 2, "ancla": "voz:6:inicio", "dato": "medida 1" },
    { "jugada": "bloqueo", "quien": "tin", "contra": "rival" },
    { "jugada": "golpe_de_frente", "pega": "tin", "recibe": "rival", "con": "regla", "fuerza": 2, "ancla": "voz:8:inicio", "dato": "medida 2" },
    { "jugada": "objeto_cae", "objeto": "telescopio", "ancla": "voz:9:inicio", "camara": "detalle" },
    { "jugada": "explosion_por_fases", "objeto": "paquete", "hacia": "torre_pc", "ancla": "voz:10:inicio", "dato": "malware", "camara": "corte_triple" },
    { "jugada": "golpe_de_frente", "pega": "tin", "recibe": "rival", "fuerza": 3, "sale": "al_suelo", "ancla": "voz:12:inicio", "dato": "sin fecha" },
    { "jugada": "firma_lapiz", "parte": "lanzamiento" }
  ],
  "sonido": { "musica": "tic", "ganancias": { "7": 6.0, "11": -2.0 } }
}
```

Lo que el ejemplo enseña: 7 de las 12 jugadas son `golpe_de_frente`. El formato alcanza para describir el short 5; lo que no
alcanza es el banco, que tiene un solo golpe. Por eso el orden acordado con el Motor es banco de movimientos primero.
