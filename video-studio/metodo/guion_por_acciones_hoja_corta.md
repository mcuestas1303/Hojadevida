# Guion por acciones: hoja corta para quien escribe una pieza

Para un agente nuevo: **leé esta hoja y UNA escena de ejemplo** (`motor_de_accion/guiones/acciones/tin_en_l_002_t03.json`).
No leas `acciones.js` ni `guion_por_acciones.md` enteros: se consultan con búsqueda cuando falte un campo.
Motivo (2026-12-10): un agente nuevo gastó ≈ 196 mil tokens en una pieza por leer el formato desde cero; el tope era 100 mil.

## Archivos de una pieza
- `motor_de_accion/guiones/acciones/<id>.pieza.json`: lista de escenas (una por tramo) y de dónde salen los tiempos.
- `<id>_tNN.json`: `{ "id", "voz": [líneas], "antes_f", "cola_f", "sujeto_pct", "acciones": [...] }`.
- Tiempos: `lineas[] {n, quien, f0, f1, texto}`. Estimados desde `receta.json` (`f_voz`, `dura_f`) o reales (`05_audio/tiempos_para_acciones.json`).
- Compilar: `node herramientas/compilar_guion.mjs <pieza.json> [--tiempos <json>]` → `motor_de_accion/guiones/<id>.js` (generado, no se edita).
- Medir en seco (desde `motor_de_accion`): `FORMATO=16x9 SECO=1 node render.js <salida> <N> b_noche_de_tinta patio_tienda_de_computadoras 1 <id>` (≈ 5 min por 3.000 f).
- Control: `python herramientas/control_de_personajes.py <salida>`. Si se tocó `acciones.js`: `python herramientas/probar_controles.py` (≈ 10 min).

## Anclas (nunca fotogramas a mano)
`voz:N` · `voz:N.fin` · `voz:N+12` · `voz:N.fin-10` · `voz:N@palabra` · `escena` · `escena.fin` · `escena+2` · `pieza.fin` · `marca:x` · `accion:id.campo`.

## Verbos (campos obligatorios; los opcionales se buscan en `VERBOS`)
- Cuerpo: `colocar` (quien, x, z) · `mover` (quien, en, a) · `pose` (quien, en, pose) · `poses` (quien, claves) · `esperar` (quien, pose, desde, hasta) · `asentir` · `cara` · `ciclo` · `volar` · `festejar` · `tocar` · `golpear` · `ausente`.
- Océano: `hundirse` · `nadar` · `senalar` · `mirar` (quien, en, hacia) · `tantear` · `dibujar` · `encender_luz` / `apagar_luz` · `achatarse` · `temblar` · `posarse` · `arrodillarse` · `doblar_hoja` · `lapiz_cae` (quien, suelta, agua, claves).
- Viaje: `descender` (una vez por pieza) · `profundidad` (en, metros) · tomas `descenso`, `parada` (en, metros, reaccion), `entra`.
- Imagen y medida: `lamina` · `camara` · `marca` (nombre, desde[, hasta]) → `eventos.json → medidas.marcas`.
- Firma: `firma_entrada` (atrapa, recibe) · `firma_salida` (lanza, hacia).

## Reglas del control que ya costaron pasadas
1. **Lápiz:** lo lleva Tin salvo relevo declarado; si lo lleva otro, `firma_entrada` con `recibe`.
2. **Lo dibujado necesita gesto:** un objeto no nace dentro del cuadro sin gesto declarado (`dibujar`, `encender_luz`, `lapiz_cae` ya lo declaran).
3. **Una sola posición por fotograma:** dos verbos no pueden poner pose o lugar al mismo personaje en el mismo fotograma (correr uno con `+2`).
4. **Mano visible:** sin lápiz, `POS-espera-1` le esconde la mano a Tin; usar un gesto con mano visible.
5. **El rival no actúa:** si la pieza no lo usa, las funciones que recorren el elenco deben saltarlo (`doblar_hoja` ya lo hace).
6. **Paradas contables:** una parada sin viaje (misma profundidad) se declara con `profundidad`.

## Inventario (qué existe y qué no)
`metodo/inventario_de_produccion.md`: verbos con sus campos, poses del banco, efectos del motor y, primero, la lista de lo que NO existe todavía. Lo escribe `herramientas/inventario_de_produccion.py`; se corre al agregar un verbo, al recibir poses del Creador y al cerrar cada pieza. Una falta nueva se anota en `herramientas/inventario_no_existe.json`. Lo leen el Motor antes de ordenar y el Generador con animación y fotografía antes del «texto final» (dueño, 2026-12-11).

## Leyes básicas (antes de entregar las escenas)
Cada acción responde, con algo dibujado: apoyo (sobre qué está), de dónde y hacia dónde, el gesto que haría un cuerpo (al agua, de clavado), qué le pasa al medio (salpica, burbujas, sedimento) y cómo reaccionan los demás. Detalle: `metodo/2_produccion_audiovisual.md`, sección 0e. Lo que no exista se lista como bloqueo, no como «falta».

## Qué se devuelve siempre
Líneas y acciones por segundo, pasadas de corrección (tope 3) con su causa, tabla de tramos y marcas con fotogramas, lo aproximado o sin expresar, poses que habría que pedir, carpeta de la corrida y lo no comprobado.
