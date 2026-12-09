# Revisión v4 · CONTINUIDAD · TIN-EN-L-001 «Size Comparison of the Universe» v2, tercer paso (por partes)

Fecha: 2026-12-09. Supervisor de continuidad. Qué se revisó: **final** (pieza armada).

- Pieza: `06_final/tin_en_l_001_size_comparison_of_the_universe_v2.mp4`, sha256 (12) **2fe6e91d2bd3** (lo calculé sobre
  el archivo: coincide). 2.652 fotogramas, 16:9.
- Control previo: `04_clips/borradores/render_v2c/control_previo.json` existe, `pasa: true`, `con_imagen: true`.
- Partitura firmada: sí; el tramo 13 y la fila A4 ya llevan las anotaciones que pedí en la firma en seco.
- 0 créditos. No edité `firmas.md`, `pendientes.md` ni ningún otro archivo; no rendericé.

## Qué miré

- 12 de las 17 hojas de `scratchpad\v2c\firma\`: bordes, descapotable_00, fuego_00 a 02, sonda_00 y 01, t11_00,
  t12_t13_00 y 02, resto_02 y 03.
- Montajes propios a partir de `v2c\pieza\p_NNNN.jpg` (fotogramas del mp4 final): f1003–f1012 seguidos; f1126–f1130 y
  f1242–f1244; f1150–f1190 con recorte de la cabeza de Tan a tamaño real; f466–f477; f2021–f2024 con recorte; f0–f16 y
  f16–f30 (apertura de la firma); f2484–f2503 y f2651 (cierre).
- Medidas gratis: luminancia de la caja del rótulo «Heliopause» fotograma a fotograma (f1120–f1135, f1234–f1247);
  diferencia píxel a píxel entre los fotogramas del motor del segundo render (`render_v2b`) y del tercero (`render_v2c`)
  en los tres fotogramas de cada lado de cada empalme y en f1150–f1190.
- `revisar_texto.py` sobre `02_prompt/subtitulos_es.srt`: 0 errores, 1 aviso.

## Mis dos motivos de NO APROBADO del segundo render

| Motivo | Estado en la pieza | Evidencia |
|---|---|---|
| **Fuego A4** (f694–f1000 sin una llama) | **Resuelto** | El Sol entra con lenguas rojas, naranjas y amarillas en el borde (f704 asoma, f710–f806 completas) y las conserva mientras se achica (f812–f818). La estrella gigante las lleva de f806 a f992. La forma de las lenguas cambia entre fotogramas. El humo del rival sigue (f716–f770, f902–f998). La fila A4 de la partitura ya dice que el humo es solo del rival |
| **«Heliopause» sobre la sonda** (f1133–f1154) | **Resuelto** | Rótulo arriba a la izquierda de f1128 a f1243. La sonda asoma por el borde superior derecho en f1155–f1159, cruza por arriba a la derecha (f1163–f1215) y sale por el borde derecho (f1219–f1227). En ningún fotograma comparte zona con el rótulo ni con un personaje |

## Pedido del Motor: f1163–f1181, la cabeza junto a la que pasaba la sonda vieja

Recorte a tamaño real de la cabeza de Tan en f1150, f1163, f1167, f1171, f1175, f1179, f1181 y f1190: **está bien.**
La cabeza verde azulado es redonda y entera, el disco oscuro de detrás está completo, el borde claro es continuo y del
mismo grosor en los ocho fotogramas, el rodete y la bufanda no cambian. No queda resto de la sonda vieja, ni mordida,
ni halo, ni parche de otro tono. Entre fotogramas la cabeza solo se mueve con su balanceo de espera.

La comparación con el segundo render dice lo mismo: en f1163–f1181 los píxeles que cambian están todos en una franja
de y 0 a ≈ 173 (la sonda vieja que se fue y la nueva que entra), no en el cuerpo de la cabeza. Es apoyo, no medida de
la cabeza: el juicio es a ojo.

## Los siete empalmes

| Empalme | Lo que se ve | Veredicto |
|---|---|---|
| f415 / f416 | Misma pose y mismo encuadre; en f416 entra el descapotable por arriba y el telescopio sigue saliendo. Motor: f414–f416 idénticos al segundo render | Sin salto |
| f476 / f477 | Mismo grupo; en f477 aparece Marte con el camión arriba a la derecha y el encuadre se corre un poco. Es la entrada por corte que ya anoté en seco (N3); el descapotable ya había salido por el borde derecho (f468–f472, fuera en f473) | Sin salto de empalme |
| f685 / f686 | Misma pose; Júpiter se achica de forma continua. Motor: 1 píxel distinto en f686 | Sin salto |
| f1006 / f1007 | Cambio de escala y de posición de los tres. **No es del empalme:** es el corte del tramo 5 al 6, y los fotogramas f1004–f1008 del motor son idénticos a los del segundo render | Sin salto nuevo |
| f1128 / f1129 | Misma imagen; el rótulo «Heliopause» entra en dos pasos (f1127 nada, f1128 a media luz, f1129 completo) | Sin salto |
| f1244 / f1245 | Misma pose; el rótulo sale en tres pasos (f1242, f1243, fuera en f1244) y el rival termina de enderezarse | Sin salto |
| f2022 / f2023 | Golpe de Tin al rival: brazo, moneda, lápiz y raya del pliegue en el mismo sitio; en f2023 empiezan las rayitas del impacto | Sin salto |

Defecto conocido del filo de las cabezas (fracción de píxel entre fotogramas nuevos y viejos): **no lo vi** en ninguno
de los siete bordes, ni en las hojas ni en los recortes a tamaño real.

## Identidad

| Personaje | Fiel | Qué comprobé |
|---|---|---|
| Tin | Sí | Cabeza naranja, gorra marrón de perfil, monóculo; el lápiz mostaza con goma tomate es el suyo. Igual antes y después del cruce |
| Tan | Sí | Cabeza verde azulado, rodete más oscuro, bufanda mostaza con dos puntas; igual en los fotogramas nuevos y en los viejos |
| Rival | Sí | Madeja fucsia con gancho, cuerpo de palitos, manos y pies; pasa a tinta en el doblez (f1890–f1920) y el fucsia no vuelve. De f2023 al final queda pequeño junto a la marca del choque y sale con la hoja |

Sin personajes, personas, logos, marcas de agua ni texto fuera del guion en lo que miré.

## Firma del lápiz bumerán

- **Apertura:** f0–f4 papel liso; en f6 el lápiz viene por arriba a la derecha; f8–f12 baja hacia la mano levantada de
  Tan; en f16 Tan lo tiene. De f18 a f26 se lo pasa a Tin. Tan atrapa: cumple.
- **Cierre:** Tin se lo devuelve en f2313–f2331; Tan carga (f2484–f2488), suelta (f2491–f2494) y el lápiz sube girando
  (f2497–f2503) hasta salir. Los dos lo siguen con el brazo arriba. Tan lanza: cumple.
- **Empalme:** f2651 es papel liso y f0 también.

## Subtítulos y texto en pantalla

- `revisar_texto.py`: 0 errores. Aviso «tan en minúscula» en la línea 1: es el adverbio de «¿qué tan grande…?», no el
  personaje. Resuelto, no se cambia.
- Leído a mano sobre la imagen de esta pieza: las líneas 1, 3, 4 y 6 a 20 del subtítulo, el título
  «Size Comparison of the Universe» y los rótulos «Heliopause», «Oort Cloud», «illustration», «Observable universe» y
  «≈ 20 km». Sin faltas; tildes y signos de apertura en su lugar; «Tierra», «Sol», «Voyager 1», «Grupo Local» y
  «Laniakea» con mayúscula. Las líneas 2 («Ese garabato retrocede…») y 5 («Semanas, no días, solo para rodear Júpiter
  una sola vez.») caen en fotogramas sin cambio desde el segundo render y no están en las hojas que abrí: las leí en
  la v3 y, en esta vuelta, solo en el `.srt`.
- Única cifra en pantalla: «≈ 20 km», con «≈»; el subtítulo dice «unos veinte kilómetros»: coinciden.
- «illustration» cubre toda la Vía Láctea (rótulo f1470–f1710, galaxia fuera antes de f1710). «Oort Cloud» lleva el
  subrayado punteado.

## Tabla por zona revisada

| Toma | Personaje fiel | Emoción se lee | Cámara | Actuación | Continuidad | Defectos | Veredicto |
|---|---|---|---|---|---|---|---|
| T3, f416–f476 | Sí | Juego, apuesta | Estable | Rival derribado y Tin encima | El descapotable sale por el borde | Marte entra por corte en f477 | APROBADA |
| T4, f686–f771 | Sí | Logro con esfuerzo | Estable | Tin en carrera, Tan señala | Sol con llamas de principio a fin | Ninguno | APROBADA |
| T5, f772–f1006 | Sí | Sorpresa sin amenaza | Estable | Tan toca al rival, el rival crece con onda | Estrella con llamas; onda f902–f908 | El humo del rival se lee como disco marrón con aro crema y tapa el gancho (f914–f992) | APROBADA, con nota |
| T6, f1129–f1244 | Sí | Tensión que sube | Estable | Carrera y golpe de Tin (f1191) | Sonda por arriba a la derecha, rótulo libre | La sonda entra cortada por el borde superior (f1155–f1163) | APROBADA |
| T11, f2023–f2216 | Sí | Asombro | Se abre | Tan deja la moneda, Tin habla | Marca del choque y pliegue se quedan; la moneda no pisa el subtítulo | Ninguno | APROBADA |
| T12, f2217–f2444 | Sí | Calidez | Fija | Paso del lápiz | Rival quieto junto a la marca, no sale | Ninguno | APROBADA |
| T13, f2445–f2651 | Sí | Calidez, pregunta abierta | Se aleja | Lanzamiento | Coincide con la partitura anotada; papel liso al final | El grupo sale por abajo con las cabezas cortadas (f2613–f2619) | APROBADA, con nota |

## Recorrido contra la partitura (tramos con fotogramas nuevos)

Tramos 3, 4, 5, 6, 11, 12 y 13: la emoción que se lee sin sonido coincide con la escrita en los siete. El tramo 13 ya
dice que el rival está en cuadro hasta ≈ f2619 y que los personajes salen por abajo; la fila A4 ya dice que el humo es
solo del rival. No quedan diferencias entre lo escrito y lo dibujado en lo que miré. El resto de los tramos es el
segundo render sin cambios: vale lo que escribí en `revision_v3_continuidad.md`.

## Preguntas fijas

| Pregunta | Respuesta | Evidencia |
|---|---|---|
| ¿Movimiento y corte antes del segundo 1? | Sí | Lápiz en vuelo en f6 y cambio de papel a espacio en f8–f16 |
| ¿Plano héroe cerca de la mitad? | Sí | Golpe de Tin con chispa en f1191, de 2.652 |
| ¿Picos y respiros? | Sí, a ojo | Picos en f902, f1191 y f2022; respiros en T7 y T11. Lo mide `partitura_medida` (PASA con avisos) |
| ¿Final que empalma con el inicio? | Sí | f2651 y f0 son papel liso; control de empalme en PASA |
| ¿Cada corte con su sonido? | No evaluado | No escuché el audio; lo firma sonido |
| ¿Algo genérico? | No | La salvedad de la v3 (Sol y estrella lisos) ya no aplica |
| ¿Más de 3 destellos por segundo? | No, según el control | 10 cambios bruscos en toda la pieza, mayor salto 38,2 de 255; no lo medí yo |
| ¿Todo con licencia? | No revisado en esta vuelta | `licencias.md` no cambió de alcance; no lo reabrí |

## Defectos y notas (ninguno bloquea)

Para `07_revision/pendientes.md` (no lo edité; las deja la conversación principal):

- [ ] El humo del rival en f914–f992 se lee como un disco marrón con aro crema pegado a la cabeza y tapa el gancho; hay que verlo en movimiento (continuidad v4).
- [ ] f477: Marte con el camión entra por corte, con un pequeño corrimiento del encuadre (continuidad v4; menor).
- [ ] f2613–f2619: el alejamiento saca a Tin y Tan por el borde inferior con las cabezas cortadas; confirmar en movimiento que se lee como «se alejan» (continuidad v4).
- [ ] medible: contraste del texto de «Heliopause», «Oort Cloud» e «illustration» contra su caja, con `revisar_color.py --contraste` sobre la pieza (continuidad v4).
- [ ] medible, para el control previo: caja de cada rótulo sin solaparse con la caja de un objeto con nombre; rótulo de crédito presente mientras su lámina sea visible (continuidad v4; lo marqué en la v3 y en seco).

## Lo que no pude comprobar

- **Movimiento:** revisé fotogramas quietos. No sé cómo se leen en marcha las llamas, el humo, la doble línea de T13,
  el alejamiento final ni los cambios de pose que el LEEME deja a animación.
- **Sonido:** no escuché el audio. A7, «cada corte con su sonido» y que la cifra dicha sea la de pantalla quedan a la
  firma de sonido.
- **Color y contraste:** no corrí `revisar_color.py` en esta vuelta; tomo los controles automáticos como declarados.
- **A13 (universo conectado):** depende de `universo/`, que no abrí.
- **Tramos sin fotogramas nuevos** (f0–f415, f477–f685, f1007–f1128, f1245–f2022): de las hojas «resto» abrí solo la
  02 y la 03 (f1200–f2370, cada 30); de f17 a f409 y de f478 a f679 no abrí hojas en esta vuelta. El LEEME los declara
  idénticos al segundo render, que revisé entero en la v3; no lo comprobé byte a byte, salvo en los bordes.
- Las hojas fuego, sonda, t11 y t12_t13 saltan de 4 a 6 fotogramas; seguidos solo vi f1003–f1012, f2021–f2024 y los
  bordes.

**Veredicto general: APROBADO** — sha 2fe6e91d2bd3; los dos motivos del NO APROBADO anterior están resueltos y los siete empalmes no muestran salto.
