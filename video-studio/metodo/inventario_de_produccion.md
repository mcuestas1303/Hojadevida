# Inventario de Producción: qué sabe dibujar el motor hoy

Lo escribe `herramientas/inventario_de_produccion.py`; **no se edita a mano**. Lo leen el Motor antes de ordenar y el
Generador, con animación y fotografía, antes del «texto final». Cada acción del prompt nombra un verbo y una pose de
aquí, o dice «no existe: pedir» con su tipo (verbo, pose, superficie, partícula, cámara). Las leyes básicas que toda
acción cumple están en `metodo/2_produccion_audiovisual.md`, sección 0e, y la física de cada acción (ficha de seis
tiempos y ejemplos) en `manual/18_fisica_basica_de_las_acciones.md`.

Resumen: 34 verbos · 45 poses · 24 efectos del motor · 3 entornos · 21 cosas que NO existen todavía.

## 1. Lo que NO existe todavía (leer primero)

Si una acción necesita algo de esta lista, no se escribe como si existiera: se pide.

| Qué | Tipo | A quién se pide | Dónde se vio la falta |
|---|---|---|---|
| Orilla, borde o muelle con canto (algo desde donde tirarse o sentarse) | superficie | Producción (motor), con costo al Motor | TIN-EN-L-002, animática v2, 2026-12-11 |
| Línea de agua que tape lo que queda debajo (hoy el muñeco se dibuja encima del agua, no se mete) | superficie | Producción (motor), con costo al Motor | TIN-EN-L-002, animática v2 |
| Agua con volumen: ondulación de la superficie, hundimiento donde algo entra, luz que se apaga hacia abajo dentro del plano | deformación y luz | Producción (motor), con costo al Motor | TIN-EN-L-002, animática v1 y v2 |
| Salpicadura, ondas en la superficie y burbujas que suben. Las partículas `gota`, `polvo` y `onda` existen en el motor, pero ningún verbo las usa ni están hechas para agua | partícula (conectar a un verbo) | Producción (motor), con costo al Motor | TIN-EN-L-002, animática v2 |
| Sedimento que se levanta al posarse en el fondo (hoy `posarse` solo deja una marca) | partícula (conectar a un verbo) | Producción (motor), con costo al Motor | TIN-EN-L-002, animática v2 |
| Clavado: anticipación (agacharse, brazos atrás), vuelo estirado, entrada al agua, cuerpo ya bajo el agua | pose y verbo | Creador de personajes (poses) y Producción (verbo) | TIN-EN-L-002, animática v2 |
| Nadar hacia abajo y hacia arriba con brazada (hoy `nadar` mueve una pose de pie) | pose | Creador de personajes | TIN-EN-L-002 |
| Sentado, y sentado dibujando | pose | Creador de personajes | TIN-EN-L-002, tramos 1 y 10 |
| Visera con la mano (subirla y bajarla) | pose | Creador de personajes | TIN-EN-L-002, tramos 1 y 10 |
| Codazo y brazo golpeado que suelta lo que lleva | pose | Creador de personajes | TIN-EN-L-002, tramo 1 |
| Mirarse la mano vacía | pose | Creador de personajes | TIN-EN-L-002, tramo 2 |
| Agacharse a recoger algo del suelo | pose | Creador de personajes | TIN-EN-L-002, tramo 8 |
| Sostener o abrazar un objeto que alumbra y apuntarlo hacia abajo | pose | Creador de personajes | TIN-EN-L-002, tramos 4 a 7 |
| Tantear a ciegas, tiritar de frío y encogerse por la presión, con el cuerpo y no solo con un temblor | pose | Creador de personajes | TIN-EN-L-002, tramos 4 a 6 |
| Apoyar la palma en una pared | pose | Creador de personajes | TIN-EN-L-002, tramo 6 |
| Pasar y recibir una hoja; doblar una hoja con las dos manos | pose | Creador de personajes | TIN-EN-L-002, tramos 8 y 10 |
| Lanzar hacia arriba (el lanzamiento del banco es hacia delante) | pose | Creador de personajes | TIN-EN-L-002, tramo 9 |
| Espera de Tin sin lápiz con la mano a la vista (`POS-espera-1` se la esconde) | pose | Creador de personajes | TIN-EN-L-002, control de personajes |
| Objetos dibujados que se ven: hoja de Tan, farol, mapa, paredes de fosa, fondo del mar (hoy son solo marcas en la medida) | pieza de entorno | Producción (piezas), tras el visto del dueño | TIN-EN-L-002, animática v2 |
| Entorno de océano: los tres entornos del motor son de ciudad y tienda | entorno | Producción (motor), con costo al Motor | TIN-EN-L-002 |
| Cámara que viaja con profundidad (acercarse, paralaje entre capas). Existe cámara por planos, usada en un short; el guion por acciones no la ha usado en un largo | cámara | Producción (motor), con costo al Motor | crítica del dueño al nivel de animación, 2026-12-10 |

## 2. Verbos del guion por acciones

| Verbo | Pide | Opcional |
|---|---|---|
| `colocar` | quien, x, z | y, mira, cara, escala, veces |
| `ausente` | quien, desde, hasta | — |
| `mover` | quien, en, a | dura, suave, pose_al_salir, pose_al_llegar |
| `pose` | quien, en, pose | transicion, suave, espera |
| `poses` | quien, claves | — |
| `esperar` | quien, pose, desde, hasta | cada, fuerza, solo |
| `asentir` | quien, en | pose, pose_baja |
| `cara` | quien, en, cara | — |
| `ciclo` | quien, ciclo, desde, hasta | — |
| `volar` | quien, desde, a | hasta, pose, pose_final, tiende, endereza, estela |
| `festejar` | quien, en, pose | carga, veces, cada |
| `tocar` | quien, a, en | modo, corre, dist |
| `golpear` | quien, a, en | sube, queda, acercarse, dura, pose_despedido, pose_queda |
| `lamina` | nombre, imagen, claves | capa, tipo, z, mascara, lineal |
| `camara` | desde, claves | — |
| `firma_entrada` | — | atrapa, recibe, lapiz_hasta |
| `firma_salida` | lanza | pasa, de, lanzador, hacia, tono_final |
| `hundirse` | quien, desde | dura, baja, pose |
| `nadar` | quien, desde, hasta | cada |
| `senalar` | quien, en | pose, dura |
| `mirar` | quien, en, hacia | pose |
| `tantear` | quien, desde, hasta | pose |
| `dibujar` | quien, en | dura, pose |
| `encender_luz` | quien, en | nombre, tam, color |
| `apagar_luz` | en | — |
| `achatarse` | quien, desde, hasta | cuanto |
| `temblar` | quien, desde, hasta | amplitud |
| `posarse` | quien, en | baja, pose |
| `arrodillarse` | quien, en | — |
| `doblar_hoja` | en | quien, dura, xs |
| `marca` | nombre, desde | hasta |
| `lapiz_cae` | quien, suelta, agua, claves | recoge, x, y_agua, largo |
| `profundidad` | en, metros | quieto, hasta |
| `descender` | — | quienes, burbujas, color_claro, color_hondo, hunde |

## 3. Poses del banco (del Creador de personajes)

| Grupo | Pose | Para | Estado | Qué es |
|---|---|---|---|---|
| emociones | `GES-tan-E09-3` | tan | visto en hoja | Pregunta con la mano abierta y vacía, palma arriba, tendida hacia quien mira; se inclina hacia delante. Es la mano donde al final cabe la moneda (GES… |
| emociones | `GES-tin-E09-3` | tin | visto en hoja | La misma pregunta para Tin: abre la mano libre (la de atrás); el lápiz se queda abajo en la otra. |
| emociones | `POS-E02-carga` | tin, tan | visto en hoja | Clave de carga del rebote: se agacha 3 a 4 fotogramas con los puños al pecho. Solo existe para la secuencia. |
| emociones | `GES-tin-E02-4` | tin, tan | visto en hoja | Arriba del rebote, torso echado hacia el objeto, un brazo arriba y el otro a media altura. Vale para los dos (el id lleva «tin» porque así lo pide la… |
| emociones | `GES-tin-E02-4b` | tin, tan | visto en hoja | Variante con los brazos cambiados (arriba el de atrás). Para Tin es la que deja el lápiz más bajo. |
| emociones | `POS-E08-carga` | tin, tan | visto en hoja | Clave de carga del triunfo: 4 fotogramas recogido antes de soltar el puño. |
| emociones | `GES-tan-E08-4` | tan | visto en hoja | Puño de delante arriba y adelante (en diagonal, para que el brazo no cruce la cara), torso arqueado atrás, la otra mano a la cadera, peso en una pier… |
| emociones | `GES-tin-E08-4` | tin | visto en hoja | El triunfo de Tin: sube el puño de la mano libre (la de atrás); el lápiz baja y se queda quieto. Sirve de pie y flotando tras el combo (tramo 8). Ret… |
| emociones | `POS-E04-aire` | tin, tan | visto en hoja | Clave en el aire del salto atrás: 2 a 4 fotogramas, sin anticipación (la sorpresa no avisa). |
| emociones | `GES-tin-E04-4` | tin, tan | visto en hoja | Cae atrás con los brazos abiertos y se queda quieto 8 a 12 fotogramas. Vale para los dos. En Tin el lápiz queda en la mano de delante, apuntando afue… |
| emociones | `GES-tin-E14-2` | tin | visto en hoja | En vuelo, casi inmóvil: el brazo del lápiz tendido marca un punto. Alterna con la clave -levanta cada 6 a 8 fotogramas, un punto por golpe; el resto… |
| emociones | `GES-tin-E14-2-levanta` | tin | visto en hoja | Clave del ciclo de puntos: el lápiz se levanta del aire entre punto y punto. Medida de Producción en el guion v2 (2026-12-08, en seco y en 60 fotogra… |
| emociones | `GES-tan-E10-3` | tan | visto en hoja | La moneda sobre la palma abierta, a la altura del pecho; cabeza inclinada hacia ella, la otra mano cerca sin taparla. Mismo brazo que la mano vacía d… |
| emociones | `GES-tan-E10-3b` | tan | visto en hoja | Variante: tiende la palma con la moneda hacia quien mira, cabeza arriba. |
| emociones | `GES-tin-E05-5` | tin | visto en hoja | Cabeza echada atrás 25°, brazos flojos, medio paso atrás lento (14 a 18 fotogramas). El lápiz cuelga. Pensada para verse pequeña (18 % del alto) y en… |
| emociones | `GES-tan-E05-5` | tan | visto en hoja | La de Tan, casi igual pero no gemela: un poco menos echada atrás; entra 2 o 3 fotogramas después que Tin. Medida de Producción en el guion v2 (2026-1… |
| emociones | `GES-tin-E31-3` | tin | visto en hoja | De pie, peso en una pierna, hombros sueltos, cabeza apenas inclinada. Va hombro con hombro con Tan. Medida de Producción en el guion v2 (2026-12-08,… |
| emociones | `GES-tan-E31-3` | tan | visto en hoja | La misma pose con dos o tres fotogramas de desfase respecto a Tin. Medida de Producción en el guion v2 (2026-12-08, en seco y en 60 fotogramas suelto… |
| emociones | `GES-tin-E14-2-erguido` | tin | visto en hoja | Flotando de pie, quieto: torso casi vertical hacia el rival, piernas juntas colgando, brazo del lápiz tendido al frente a la altura del hombro, el ot… |
| emociones | `GES-tin-E14-2-erguido-levanta` | tin | visto en hoja | El lápiz en alto y se queda: la mano sube unos 20° sobre el hombro y el lápiz queda de punta hacia arriba, delante de la cara sin tocarla. Con largo… |
| emociones | `GES-tan-E14-2-erguida` | tan | visto en hoja | Flotando de pie, mirando al rival: torso vertical, brazos abajo separados 15° del cuerpo, piernas juntas. La bufanda va a plomo, sin estela: eso lo p… |
| escucha | `POS-escucha-1` | tin, tan | visto en hoja | Vuelto hacia quien habla, inclinado un poco hacia él, manos juntas delante: atiende. |
| escucha | `POS-escucha-asiente` | tin, tan | visto en hoja | Asiente con el cuerpo: se inclina hacia quien habla, la cabeza baja hasta el tope de la ficha (25°) y las manos suben un poco. Un asentimiento por id… |
| escucha | `POS-escucha-reacciona` | tin, tan | visto en movimiento | Se echa atrás y levanta la palma de la mano libre: lo que oyó no se lo esperaba. Entra una sola vez, sobre el dato. |
| escucha | `CIC-escucha` | tin, tan | visto en hoja | Asentir mientras el otro habla. El periodo es la duración de un asentimiento; entre uno y otro, la respiración de la espera. |
| espera | `POS-espera-1` | tin, tan | visto en movimiento | Peso en la pierna de atrás, una mano a la cadera y la otra suelta: espera tranquilo, no en guardia. |
| espera | `POS-espera-1-aire` | tin, tan | visto en hoja | Segunda clave de la espera 1: toma aire, se endereza, el peso pasa a la pierna de delante y el brazo suelto se adelanta. Es respirar y mecerse a la v… |
| espera | `POS-espera-2` | tin, tan | visto en hoja | Peso adelante, talón de atrás levantado y una mano tras la espalda: espera con ganas de que pase algo. |
| espera | `POS-espera-2-aire` | tin, tan | visto en hoja | Segunda clave de la espera 2: se mece hacia atrás, apoya el talón y el brazo de delante cae junto al cuerpo. |
| espera | `CIC-espera-1` | tin, tan | visto en hoja | Respirar y mecerse en la espera 1. Tin más corto que Tan (cadencia como carácter): él hacia el mínimo del periodo, ella hacia el máximo. En Tan la bu… |
| espera | `CIC-espera-2` | tin, tan | visto en hoja | Mecerse adelante y atrás en la espera 2, con el talón que sube y baja. |
| lanzamiento | `POS-lanza-abierto-carga` | tan | visto en hoja | Lanzamiento del lápiz en plano abierto (cierre): brazo del lápiz atrás y arriba, el otro apunta adelante. Gesto grande para leerse al 15 % del alto. |
| lanzamiento | `POS-lanza-abierto-suelta` | tan | visto en hoja | Suelta: todo el cuerpo va detrás del brazo, mano abierta. El lápiz ya no está en la mano. Medida de Producción en el guion v2 (2026-12-08, en seco y… |
| lanzamiento | `POS-sigue-lapiz` | tin, tan | visto en hoja | Los dos siguen el lápiz con el cuerpo: cabeza arriba, la mano de atrás a medio alzar. Tin va sin lápiz (lo tiene Tan o ya voló). |
| rival | `POS-rival-empuja-vuelo-carga` | duda | visto en hoja | El rival estorba en pleno vuelo (paso de Marte): recoge los dos brazos. Es el empujaCarga del motor tendido. |
| rival | `POS-rival-empuja-vuelo` | duda | visto en hoja | Empuja con las dos manos abiertas, sin estrella ni gotas. Empuja a Tin en el cuerpo, nunca en el lápiz. Medida de Producción en el guion v2 (2026-12-… |
| rival | `POS-recibe-empuje-vuelo` | tin | visto en hoja | Tin, sacado de su línea de vuelo: se encoge un poco y gira; el lápiz no se suelta. Lo recoloca Tan. |
| rival | `POS-rival-encogido` | duda | visto en hoja | Tras el remate: recogido sobre sí mismo, quieto. Es la pose del estado pequeño. |
| vuelo | `POS-vuelo-1` | tin, tan | visto en movimiento | Tendido, un brazo largo al frente por debajo de la cabeza y el otro bajo el pecho. Ningún brazo cruza la cara. |
| vuelo | `POS-vuelo-1-lapiz` | tin | visto en fotogramas sueltos | POS-vuelo-1 para Tin con el lápiz en la mano: el brazo del frente va más bajo para que el lápiz no cruce la cara. Medida de Producción en el guion v2… |
| vuelo | `POS-vuelo-2` | tin, tan | visto en movimiento | Segunda clave del vuelo: la columna ondula al otro lado y las piernas se cruzan. |
| vuelo | `POS-vuelo-brazada` | tin, tan | visto en movimiento | Brazada: un brazo se estira al frente y el otro barre hacia atrás. Para ganar velocidad a la vista. |
| vuelo | `POS-vuelo-mira` | tin, tan | visto en movimiento | Planea más erguido y levanta la cara para mirar algo que pasa arriba: para los datos y los guiños del camino. |
| vuelo | `POS-vuelo-frena` | tin, tan | visto en movimiento | Frena en el aire: el cuerpo se pone de pie, las palmas al frente a la altura del hombro (por debajo de la cara) y las piernas adelantadas. |
| vuelo | `CIC-vuelo` | tin, tan | visto en hoja | Vuelo de crucero: alterna las dos claves; la brazada entra como acento cada dos o tres vueltas, no en cada una. |

## 4. Efectos que el motor ya tiene

«Con verbo» = se puede pedir desde el guion por acciones. «Sin verbo» = existe en el motor pero ningún verbo lo usa:
conectarlo es trabajo de Producción (más barato que hacerlo nuevo) y se le dice al Motor con su costo.

| Efecto | Tipo | ¿Con verbo? |
|---|---|---|
| humo | partícula | sin verbo |
| polvo | partícula | sin verbo |
| fuego | partícula | sin verbo |
| chispa | partícula | sin verbo |
| tinta | partícula | sin verbo |
| onda | onda de choque o de implosión en el suelo | sin verbo |
| estrella | estrella de impacto | sin verbo |
| grieta | daño que se queda | sin verbo |
| quemadura | daño que se queda | sin verbo |
| garabatoResto | daño que se queda | sin verbo |
| romperCajones | rotura con trozos | sin verbo |
| temblor | cámara | sin verbo |
| velocidad(S) | cámara lenta y acelerones | sin verbo |
| humoC, polvoC, chispaC, gota | partículas planas con contorno (sin degradado) | sin verbo |
| mancha, trazoSuelo | daño que se queda | sin verbo |
| llama plana (2 tonos, 3 dibujos de 2 f) | fuego por fases; en el guion | sin verbo |
| bola de fuego plana | explosión; en el guion | sin verbo |
| calcos | 3 copias en los lanzamientos; en el guion | sin verbo |
| armas de tinta: baston, mazo, espada | Personaje.arma() | sin verbo |
| asterisco y salida por la grieta | marca final; en el guion | sin verbo |
| cuadros de impacto, invertidos con máscara, radiales, claro | postproducción 2D (codigo/componer.py del proyecto) | sin verbo |
| contacto(nombre, quién, parte, dónde) | estrella y gotas en el punto real del golpe de ese fotograma, con su medida; en el guion | sin verbo |
| respira | vaivén leve de Tin y Tan para que ninguna pausa sea un congelado; en el motor | sin verbo |
| tarjeta del dato y estallido claro plano | postproducción 2D (codigo/componer.py del proyecto, v3) | sin verbo |

## 5. Entornos, paletas, cámara y sonidos

- Entorno `ciudad_de_carton`: ciudad, calle, genérico. Hecho para la prueba técnica, sin tema. Es de relleno: cada video tendrá el suyo.
- Entorno `tienda_de_videojuegos`: juegos, compras, estrenos. Hecho para TIN-EN-S-004. 9 u de ancho; mostrador claro a la derecha; banderines cortos sobre el televisor. Las versiones rotas las mueve el guion (caja_registradora_rota incluida). v2 (2026-11-26): t…
- Entorno `patio_tienda_de_computadoras`: tecnología, hardware, compras. Versión 0 del 2026-11-27: piezas en su sitio y a su tamaño; faltan el detalle de dibujo y las versiones rotas con nombre propio. Hoja Noche.
- Paletas: `a_papel_con_fondo_frio`, `b_noche_de_tinta`, `c_alto_voltaje`.
- Cámara: Cámara por planos dentro del mundo: punto del suelo al que mira, distancia, altura, diagonal y en qué y del cuadro cae ese punto; puede acompañar una carrera o un vuelo con claves; entre planos corta. Los dibujos giran hacia la cámara (`encara`). Verbo `camara`: sí.
- Sonidos hechos por programa: silbido_caida, choque_suelo, silbido, golpe, choque_madera, fuego_enciende, explosion, choque_pilar, golpe_doble, implosion, estallido_final, trazo_de_tinta, cajas_caen, roce_suelo, postes_caen, bloqueo_tinta, vidrio_grieta, chispas, baston_golpe, mazo_golpe, campanilla_caja, subida, cola_explosion, asterisco_tic, escurre, gotas, atrapa, percusión a 120 pulsos.
