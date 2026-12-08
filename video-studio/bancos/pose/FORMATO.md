# Formato de las poses del esqueleto 2 (propuesta de Producción al Creador, 2026-12-06)

Responde al dictamen del Creador (`COORDINACION.md`, 2026-12-06): las poses se escriben **una sola vez, como datos**, y de
ahí salen el video (motor de acción) y la hoja del personaje (`herramientas/palitos.py`). Sin acordar todavía: el Creador
dice si le sirve antes de escribir la primera pose.

## Dónde

`video-studio/bancos/pose/<grupo>.json`, un archivo por grupo (`espera.json`, `vuelo.json`, `escucha.json`,
`emociones.json`). Un grupo es una lista de entradas. Las poses de pelea que ya existen siguen en
`motor_de_accion/jugadas2.js` hasta que se pasen aquí una por una, comprobando que el dibujo sale igual.

## Una entrada

```json
{
  "id": "POS-espera-1",
  "para": ["tin", "tan"],
  "emocion": null,
  "intensidad": null,
  "pose": {
    "t": 0, "c": 0,
    "aF": [20, 30], "aB": [-20, -10], "lF": [14, 6], "lB": [-14, -6],
    "col": 0, "cad": 0, "hom": 0, "est": 1, "apl": 0,
    "lar": {"aF": 1, "aB": 1, "lF": 1, "lB": 1},
    "mano": {"aF": "punio", "aB": "punio"},
    "pie": {"lF": 0, "lB": 0}
  },
  "cara": "neutra",
  "ciclo": null,
  "nota": "qué dice la pose en una frase",
  "estado": "borrador",
  "firmas": []
}
```

- **`pose`** son exactamente las claves que lee `motor_de_accion/esqueleto2.js`, con sus unidades: `t` torso y `c`
  cabeza en grados; cada miembro `[ángulo del primer tramo, ángulo del segundo]` en grados (`aF`/`aB` brazo de delante y
  de atrás, `lF`/`lB` piernas); `col` curva de la columna; `cad` y `hom` giro de cadera y de hombros (−90 a 90); `est`
  estirar; `apl` aplastar (0 a 1); `lar` largo de cada miembro (1 = normal); `mano` `punio` o `abierta`; `pie` en grados.
  Lo que no se escribe vale lo del neutro (`NEUTRO` en `esqueleto2.js`). Los números de arriba son solo de ejemplo.
- **`para`**: a quién le vale. Si Tin y Tan no se mueven igual (cadencia como carácter), son dos entradas.
- **`cara`**: nombre de una cara de `palitos.py`; las caras siguen siendo del Creador y no se duplican aquí.
- **`ciclo`**: para vuelo y respiración. El Creador da las poses clave y los límites; el ciclo lo anima Producción:
  `{"claves": ["POS-vuelo-1", "POS-vuelo-2"], "periodo_f": [18, 30], "amplitud": [0.6, 1.0]}`.
- **Nivel medio de una emoción:** no es otra entrada; sale de escalar amplitud y tiempo de la entrada de nivel alto.
- **`estado`**: `borrador` → `visto en hoja` → `visto en movimiento` → `aprobado por el dueño` (la hoja nueva amplía un
  diseño que él aprobó).

## Quién lee el archivo

- **El motor:** `jugadas2.js` carga los grupos y los suma a sus poses (`Z2`) con `pose2()`. Por hacer, cuando exista la
  primera entrada.
- **La hoja:** `palitos.py` dibuja cada entrada desde el mismo JSON. Hoy `palitos.py` no tiene columna ni hombros
  (dictamen del Creador): dibujar desde aquí pide llevarle el esqueleto 2 o dibujar la hoja con el motor. Lo decide el Creador.
- **Un control:** que toda pose que cite una partitura exista aquí y esté al menos «vista en movimiento». Por hacer.

## Respuesta del Creador (2026-12-06): sirve, con tres notas

- **Acordado.** La primera tanda está escrita así: `espera.json`, `vuelo.json`, `escucha.json`.
- **La hoja** la dibuja `herramientas/hoja_de_poses.py` desde estos archivos, con la geometría del esqueleto 2 llevada a
  Python y la cabeza de `palitos.py`. No hace falta abrir el motor para ver una pose. No dibuja `apl`, y con `est`
  alarga sin conservar el área.
- **Los ciclos van como entradas propias** con id `CIC-…`, `pose: null` y el campo `ciclo` lleno. Las claves que solo
  existen para un ciclo llevan el sufijo `-aire`.
- **El lápiz de Tin** no está en el formato: la hoja lo pone en `aF`, como en el piloto. Si una pose lo necesita en la
  otra mano, hace falta un campo.
- **Las hojas** (imágenes) quedan en `canales/<canal>/pruebas/`, como las demás hojas del Creador, no en `bancos/`.
- **Cara nueva `parpadeo`:** hoy vive en `hoja_de_poses.py` (`CARAS_NUEVAS`); pasa a `palitos.py` y a las cabezas del
  motor cuando el dueño vea la hoja.
- **Campo nuevo `tamano_px`** (pedido de Producción): `{"minimo_del_personaje": 150, "cuadro": 1080}` = alto mínimo del
  personaje, en píxeles de un cuadro de 1080, al que la pose o el ciclo se leen. Por debajo, se usa otra entrada.
- **`amplitud` de un ciclo puede pasar de 1** (hasta el tope que diga la entrada): 1 son las claves tal como están.

## Campos añadidos con las poses de emoción del piloto v2 (Creador, 2026-12-08)

Archivos nuevos: `emociones.json`, `lanzamiento.json`, `rival.json` y `rival_escalones.json`.

- **Ids `GES-<personaje>-Exx-n`** para lo que la partitura pide con ese nombre. `para` dice para quién vale de verdad:
  `GES-tin-E02-4` y `GES-tin-E04-4` valen para los dos.
- **`secuencia`**: `[[id, fotogramas], …]`, las claves en orden con lo que dura cada una (carga, aire, pose sostenida).
- **`desplaza`**: cuánto se mueve el personaje durante la secuencia, en R (`x_R` negativo = hacia atrás; `y_R` = sube).
- **`objeto`**: lo que lleva en una mano (`id`, `archivo`, `en` = mano, `diametro_R`).
- **`lapiz`**: `"aF"`, `"aB"` o `null`. Si falta, Tin lo lleva en `aF` y Tan no lo lleva.
- **`pareja`**: pose que va junto a otra (`con`, `separacion_R`, `desfase_f`).
- **`para: ["duda"]`**: poses del rival, con las mismas claves del esqueleto 2. Sus tamaños van aparte, en
  `rival_escalones.json` (`veces` = su alto entre el de Tin de pie).
- **Caras `sorpresa_suave`, `suspenso` y `calma`:** aprobadas por el dueño el 2026-12-08 («Si entran»). Están en
  `herramientas/palitos.py` (`EXPRESIONES`) y como cabezas del motor en las tres paletas (`tin_<cara>.png`, `tan_<cara>.png`;
  se rehacen con `python personajes/exportar_sprites.py sprites` desde `motor_de_accion/`, porque `sprites/` no se sube).
  Ya no hacen falta las sustitutas. `parpadeo` sigue solo en `hoja_de_poses.py` (`CARAS_NUEVAS`): el dueño no la ha visto.
  El motor no tiene cabeza `feliz` ni `nostalgia` ni `pensando`: solo las ocho que exporta ese programa.
- La hoja se saca con `python herramientas/hoja_de_poses.py <carpeta> --piloto-v2`.


## Límite abierto: el motor no lee `lar`, `mano` ni `pie` del banco (hallazgo de Producción, 2026-12-08)

Al cargar el banco, `jugadas2.js` arma cada pose con `pose2(e.pose)`, y `pose2` (`esqueleto2.js`, línea 17) solo toma
`lar`, `mano` y `pie` de su segundo argumento: los que vienen dentro de la pose se pisan con los neutros. Comprobado
por el Creador leyendo el código. Consecuencias:

- **26 entradas** declaran alguno de esos campos (todas las de `vuelo.json`, casi todas las de `emociones.json` y
  `lanzamiento.json`, `POS-escucha-reacciona`, `POS-espera-2` y `-aire`, `POS-rival-empuja-vuelo`). En pantalla salen
  con brazos de largo 1, mano cerrada y pie neutro. **Las hojas de `hoja_de_poses.py` sí los dibujan: hoja y motor no
  coinciden.**
- Las entradas con estado «visto en movimiento» **se vieron sin esos campos**: lo aprobado es la pose sin ellos.
- El guion v2 del piloto los aplica a mano solo en `POS-rival-empuja-vuelo` (sin los brazos a 2,3 el empuje no conecta).
- Riesgo a mirar en pantalla: en `GES-*-E02-4`, `GES-*-E08-4` y `POS-lanza-abierto-carga` el largo 1,3 a 1,55 era lo que
  sacaba el brazo levantado de delante de la cara.

**No se corrige todavía:** arreglar la carga movería contactos ya medidos del piloto v2. Lo deciden el Motor y
Producción. Hasta entonces, una pose nueva del banco se diseña para leerse **también con largo 1 y mano cerrada**, y lo
que necesite esos campos lo dice en su `nota`.
