# TIN-EN-L-002 · guion 2 · entrega del Generador · 2026-12-17

**Estado: TEXTO EN REVISIÓN (con las correcciones del Motor y de la prueba de público simulado, 2026-12-17).** Solo cambian `partitura.json` y `voz_en.txt`. La versión anterior queda en
`v1_partitura.json` y `v1_voz_en.txt`. No se graba la voz con el texto abierto.

**Sin actualizar todavía (siguen en la versión anterior):** `prompt.md`, `partitura_emocional.md`, `subtitulos_es.txt`,
`receta.json`, `direccion.md`, `ficha_tecnica.md` y la copia archivada. Se actualizan cuando el Motor cierre el texto.

## 1. En qué se basa

`historias/opiniones_del_publico.md` (opiniones relatadas por el dueño el 2026-12-16 y sus cuatro reglas). Son opiniones,
no medidas: dicen dónde mirar. El canal todavía no tiene estadística de esta pieza porque no se publicó.

## 2. Segundos por tramo (estimados a 3,0 palabras por segundo; los fija la toma)

| Tramo | Líneas | Antes | Ahora | Qué cambia |
|---|---|---|---|---|
| 1 | 1 | 5,0 s | 5,0 s | Nada |
| 2 | 2 | 6,7 s | 6,7 s | Solo el estilo de la voz |
| 3 | 3–4 | 10,1 s | ≈ 11,5 s | Línea 3 nombra el Hades; línea 4 lo corrige («Not even close!») |
| 4 | 5–6 | 9,6 s | ≈ 10,5 s | Línea 6 más larga: sin luz no crecen plantas |
| 5 | 7–8 | 11,1 s | ≈ 12,5 s | Líneas 7 y 8 nuevas: se achica el farol, no ellos |
| 6 | 9–12 | 10,0 s | ≈ 16,8 s | Línea 9 nueva (mapa); líneas 10 y 11 nuevas (pulpo dumbo) |
| 7 | 13–17 | 15,4 s | ≈ 25,9 s | Línea 13 nueva (pez caracol, dentro del silencio de la caída); línea 15 nombra el lugar; líneas 16 y 17 nuevas (Hades y Marianas) |
| 8 | 18 | 13,5 s | ≈ 10,2 s | Una sola línea, de Tan; la pregunta de Tin pasa al gesto |
| 9 | 19 | 6,3 s | 6,3 s | Nada |
| 10 | 20 | 6,9 s | 6,9 s | Nada; el plano final sigue en 207 fotogramas |
| **Total** | **20 líneas, 229 palabras** | **94,7 s** | **≈ 112,1 s** | Tope: 115 s |

**Numeración:** las líneas 1 a 8 conservan su número. La 9 vieja se reemplaza; la 10 vieja pasa a 12; la 11 a 14; la 12 a
15 (acortada); la 13 vieja (Tin) se quita; la 14 pasa a 18; la 15 a 19; la 16 a 20.

**Notas para Producción (campo `nota_produccion` en la línea):** línea 9, el mapa entra antes de que Tan hable; línea 13,
el pez caracol aparece con la regla ya pasados los ≈ 8 300 m; línea 16, Tin lee él mismo el rótulo del mapa; línea 18, la
pregunta de Tin va en el gesto (da vuelta la hoja buscando más).

**Continuidad del farol:** el pulpo se lleva el farol en la línea 10 y Tin lo recupera antes de la 12; en el tramo 7
la luz es ese mismo farol.

**Fuera de tope:** los tramos 6 (≈ 16,8 s) y 7 (≈ 25,9 s) pasan el tope de 16 s por tramo. Aprobado por el Motor
(2026-12-17): se parten en producción (6a mapa, 6b pulpo; 7a caída y pez, 7b fondo, 7c mapa) y la forma de contar no cambia.

**Límite conocido:** del segundo ≈ 82 al final hablan tres líneas seguidas de Tan (17, 18 y 19); Tin vuelve recién en la 20.

## 3. Gancho

- **Título:** «The Hades Zone: Would You Survive the Deep Ocean?»
- **Detonante:** la regla de profundidad trae desde el primer fotograma su franja de abajo rotulada «Hades zone»,
  mientras Tin dice que ve el fondo desde arriba.
- **Idea de imagen:** Tin en el borde, señalando hacia abajo; a la derecha la regla entera, con la franja oscura
  «Hades zone» al fondo y el marcador de ellos arriba de todo.
- **Prueba del ancla:** «Hades zone» se ve en el segundo 0 y se oye en la línea 3 (≈ segundo 14), como apuesta
  equivocada de Tin; Tan lo ubica en la línea 9. «Would you survive» se contesta en la línea 8 (≈ segundo 41 a 47).

## 4. Voz

Tin = Puck, Tan = Kore (opción A). Energía y curiosidad en todo lo que no es misterio. Tres líneas bajas, cada una con
su misterio escrito en `partitura.json` (campo `misterio`): la 5 (oscuridad total), la 13 (algo pálido los sigue) y la 15
(el punto más hondo). Bajas de tono, no de volumen.

**Pronunciación para la toma:** Hades = «HAY-deez», dos sílabas, acento en la primera. Mariana = «mair-ee-AN-uh».

## 5. Hechos usados

| Línea | Hecho | Fuente |
|---|---|---|
| 6 | Más abajo de ≈ 200 m no crecen plantas | Hoja de hechos del océano, hecho 1 |
| 8 | ≈ 400 veces la presión del aire a ≈ 4 000 m (ya estaba) | Hoja de hechos, hechos 3 y 6 |
| 8 | «Without a submarine, nobody survives that»: hubo personas en el fondo, dentro de un batiscafo (Trieste, 1960) | Hoja de hechos, hecho 11 |
| 9 | El Hades es la franja más honda, en fosas, casi todas en el Pacífico | NOAA, WHOI, BGS |
| 11 | Pulpo dumbo filmado a 6 957 m (fosa de Java) | Guinness; Phys.org |
| 13 | Pez caracol filmado a 8 336 m, el pez filmado más hondo | Univ. de Australia Occidental; Museo de Historia Natural de Londres |
| imagen | Anfípodos en el fondo del abismo Challenger (rótulo, sin voz) | National Geographic; Scripps |
| 15, 17 | El abismo Challenger está en la fosa de las Marianas, que es parte del Hades | NOAA, WHOI, BGS |

Cachalote y pez dragón no se usan (una sola fuente). Cifra protagonista: solo ≈ 10,935 m; las profundidades de los
animales van como marcas chicas de la regla, no en la voz.

## 6. Lista de control del manual de escritura

1. Lugar con nombre y detalles usados: **a medias.** El mapa y la fosa están; la superficie sigue como en la versión anterior.
2. Superficies y apoyos: **sin cambio**; no se reescribió la superficie.
3. Seis tiempos y manera por acción: **no.** Este guion es voz y partitura; los seis tiempos van en la hoja de producción.
4. Qué quiere, hace y esconde cada uno: sí en los tramos nuevos (Tin busca dónde se enredó; Tan quiere su lápiz y enseña de paso).
5. La emoción en el cuerpo antes que en la voz: sí (Tin se pega a Tan antes de la línea 13; da un saltito antes de la 14).
6. Líneas que repiten la imagen: la 10 describe lo que se ve (el pulpo se lleva la luz). Se deja porque en negro casi no se ve; a revisar con la imagen.
7. Recurso o «no existe: pedir»: **no hecho.** Falta el cruce contra el inventario (puerta de recursos). Seguro hay que pedir: mapa del Pacífico, pulpo dumbo, pez caracol, anfípodos, farol que se arruga, poses de nado.
8. Prueba de interés y círculo: sin cambio; los ocho pasos conservan sus tramos.
9. Contra la expectativa del dueño: sin trajes; la presión y el frío no tocan los cuerpos (se quitaron «tirita» y «se achatan»); cada animal le hace algo a ellos.
