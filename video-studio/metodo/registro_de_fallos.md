# Registro de fallos de producción y banco de movimientos

> **Origen:** pedido del dueño (2026-11-26): «Haz un registro de las cosas que han ido fallando para que cada vez
> reduzcas la cantidad de versiones trabajadas; si es necesario haz un banco de movimientos, en caso sea posible, para los
> casos donde identifiques patrones. Analiza si esto es viable».
> **De quién es:** del Equipo de producción audiovisual. Se lee **antes de escribir el guion de una pelea** (método 2,
> paso A5) y se actualiza **al cerrar cada versión** de cada video: qué falló, quién lo vio, qué lo habría evitado.
> Los datos de abajo salen del short 4 (TIN-EN-S-004), versiones 1 a 5; lo que es interpretación va marcado.

## 1. Cuánto costó no tener este registro

| Versión | Quién la hizo | Por qué no pasó |
|---|---|---|
| v1 | Generador | Se presentó sin que ningún oficio la viera. De ahí nació la puerta de presentación |
| v2 | Generador | El dueño: «intentan correr y casi no se mueven». Carreras que no avanzaban, cámaras de frente |
| v3 | Generador | Puerta NO PASA: animación, sonido y continuidad pidieron cambios (rival sobre la cara de Tin, cuerpos clavados, mazazo sobre la voz) |
| v4 | Producción | Puerta NO PASA: continuidad (3 roces del rival con la gorra o la visera de Tin) y fotografía (plano héroe pequeño; borde del decorado a la vista) |
| v5 | Producción | **Pasó la puerta** (2026-11-27): los cinco oficios aprobaron. Quedan cuatro roces medios anotados |

Cada versión cuesta ≈ 15 min de render, una vuelta de cinco revisiones y, sobre todo, una presentación más de una pieza
que el dueño ya vio. 0 créditos en todas (es código), pero no es gratis en tiempo ni en atención.

## 2. Los patrones (lo que se repitió)

Cada patrón dice qué se vio, por qué pasó, quién lo encontró y **qué lo impide desde ahora**.

### P1 · El control automático medía menos de lo que mira un revisor
- **Visto:** v3 dio PASA en el control y el supervisor encontró al rival dibujado sobre la cara de Tin 25 fotogramas. v4
  dio PASA y encontró tres roces con la visera. Dos versiones perdidas por la misma causa.
- **Por qué:** el control comparaba centros de cabeza. No sabía de cuerpos, de la visera ni del rodete.
- **Lo impide:** `control_encuadre.py` tiene ahora E4 (cuerpo del rival sobre la cabeza), E5 (la madeja contra la cabeza
  ampliada con visera y rodete, y el puño del rival en la cabeza) y M5 (cuerpos clavados).
- **Regla:** todo defecto que un revisor encuentre a ojo y que se pueda medir **se convierte en prueba del control antes
  de corregirlo**, y la prueba tiene que marcar la versión mala. Si no la marca, no sirve.

### P2 · Arreglar una cosa rompe la de al lado
- **Visto (v4 y v5, producción):** alejar a Tin del rival lo dejó pegado a Tan; correr la cámara para separar al rival de
  Tan enseñó el borde del decorado; acercar a Tin al golpe del remate (lo pidió continuidad en la v3) le metió la madeja
  en la visera; llevar al rival a la derecha lo puso en el camino de la carrera de Tan.
- **Por qué:** tres personajes en un cuadro vertical estrecho: casi no hay posición libre. Cada corrección es un
  compromiso entre dos distancias.
- **Lo impide:** nunca se da por buena una corrección mirando solo el fotograma que se quería arreglar. Tras **cada**
  cambio se corre la pasada en seco completa (≈ 40 s) y se lee el control entero. En el short 4 esto bajó de 8 fallos a 0
  en siete pasadas sin renderizar ninguna imagen.

### P3 · La cámara en diagonal desplaza lo lejano y junta en pantalla lo que en el mundo está separado
- **Visto:** el rival, a 3 u de fondo, «escondido» detrás de la cabeza de Tin; el rival detrás de Tan al volver del
  estante. En el mundo estaban a más de 1 u.
- **Por qué:** con la cámara corrida a la izquierda (`az` negativo), lo que está lejos se ve corrido hacia la izquierda;
  con `az` positivo, hacia la derecha. Aproximación útil: se corre `tan(az) × diferencia de fondo` (con `az` −22° y 3,2 u
  de fondo, ≈ 1,3 u).
- **Lo impide:** al colocar a alguien en otro carril se calcula ese corrimiento antes; y lo mide E4/E5.

### P4 · Un personaje tendido o agachado ocupa hacia donde mira
- **Visto:** el rival tendido tapaba las piernas de Tin; caído al pie del estante, su madeja tocaba la cabeza de Tan;
  agachado para levantarse, su cabeza quedaba en la cara de Tin.
- **Por qué:** la posición del guion es la de los pies. Tendido, la cabeza queda ≈ 2 u hacia atrás de donde mira;
  agachado o en guardia, ≈ 0,6 u hacia delante (más si está agrandado).
- **Lo impide:** al escribir una caída se decide hacia qué lado queda la cabeza (pista `mira`) y se deja libre ese lado.
  El giro de `mira` se hace en un fotograma de borrón (al salir despedido), nunca con el cuerpo tendido y quieto.

### P5 · Un giro o un cambio de pose en un solo fotograma se lee como salto
- **Visto:** el rival tendido giró 180° y apareció 600 px más allá; al recibir la patada su cabeza saltó 216 px hacia
  quien pegaba.
- **Por qué:** `mira` es un interruptor; y una pose que inclina el tronco al revés mueve la cabeza más de 1 u.
- **Lo impide:** la pose de «recibe» se elige según de dónde viene el golpe (si le pegan por detrás, se dobla hacia
  delante: `pateado`). Lo mide M2 para Tin y Tan; **falta medirlo para el rival** (pendiente).

### P6 · Pausa quieta: correcta en el golpe, defecto fuera de él
- **Visto:** v3, cuerpos clavados el 25 % del video. v4, mejor pero con poca amplitud.
- **Lo impide:** el motor tiene «reposo vivo» (`vivo`) fuera de la ventana K − 14 a K + 8; lo mide M5.

### P7 · Lo que cambia de sitio en el PC frente a la nube
- **Visto:** el montaje falló dos veces por el entorno, no por la pieza: faltaba la tipografía del canal y faltaba
  FriBiDi para Pillow. Un render completo perdido.
- **Lo impide:** `SETUP_ENTORNO.md` (sección de producción audiovisual) y, antes de renderizar, la comprobación de la
  sección 4.

### P8 · Sonido sobre la voz
- **Visto:** v3, el mazazo a −9,5 dBFS sobre «seventeen and over».
- **Lo impide:** todo golpe que caiga dentro de una línea de voz va a −16 dBFS o menos y corto; el diseñador de sonido
  mide «voz menos efectos» en cada K antes de firmar. **Falta convertirlo en prueba automática** (pendiente).

### P9 · Papel desfasado del video
- **Visto:** la sección 6 de `direccion.md` describía la v2 cuando ya existía la v4.
- **Lo impide:** al cerrar una versión se actualiza la dirección en el mismo commit que el guion.

### P10 · El método existía en papel y nadie lo ejecutaba (piloto TIN-EN-L-001, 2026-12-06)

La regla «todo defecto medible se vuelve prueba antes de corregirlo» y la lista de la sección 3 ya estaban escritas, y aun así el
piloto llegó a firma con seis fallos que un programa ve. Una lista que hay que acordarse de leer no es un método: es un deseo.
El dueño pidió, textual: «de una sola vez quien del equipo esta provocando ese porblema por aplicar cierto método por ende hay q
corregir el método y si no existe crear el sistema o loop».

| Fallo del piloto | Quién lo provocó | Método que lo permitió | Qué se corrigió en el método (no en el video) |
|---|---|---|---|
| Tin cortado 120 f en el cierre | **Animación** (lo hace la conversación de Producción al escribir el guion de acción) | La salida se calculaba contra el borde del momento; la cámara seguía alejándose. `B.salida` eximía del control en vez de exigir | Comprobación 14: quien sale termina 100 % fuera y no vuelve. Regla de animación: toda salida se calcula contra la cámara del **último** fotograma |
| Cinco objetos nacen o se apagan dentro del cuadro; cruzan a más de 31 px/f | **Animación** al colocarlos; **Producción** al tocar el control | Para pasar un bloque anterior Producción añadió al control la exención «objeto de paso». **El medido aflojó su propia vara** y nadie lo revisó | Comprobación 15. `probar_controles.py` + `casos_fallidos/`: nadie toca un control sin que los casos guardados sigan fallando |
| Rival fucsia sobre la estrella roja (1,13:1) | **Fotografía** no ve el guion antes del render; **animación** eligió la trayectoria | El contraste solo se medía en imagen, después del render largo | Comprobación 16, en seco. Fotografía firma la paleta de cada lámina contra el fucsia al recibir el paquete |
| Agarre hecho por Tin; la orden decía Tan | **Generador** (receta contradice la orden y `personajes/JUGADAS.md`); **jefe de producción** no cruzó al recibir | El control de entrada miraba que el paquete estuviera completo, no que sus piezas dijeran lo mismo | Método 2, sección 1: cruce receta ↔ orden ↔ JUGADAS antes de escribir el guion. Aviso al Generador para su método 1 |
| Tarjeta sobre el rival; lápiz sobre su cabeza (pendiente desde el bloque C) | **Edición** (tiempos de tarjeta); **Producción** (no cerró la observación) | Las observaciones de una firma quedaban en un informe que nadie volvía a abrir | `07_revision/pendientes.md` por proyecto: `control_previo.py` las lista y frena con las que bloquean |
| Se pidió la firma con un control todavía corriendo | **Jefe de producción / coordinación** | «Controles antes de firmas» era una frase, no una condición | `control_previo.json` con LISTO PARA FIRMAS es requisito; continuidad no revisa sin él |
| Faltaba el toque de Tan de la parada 8 que la orden pide | **Animación / Producción**: lo quitó para resolver un cruce y no lo anotó como desvío; **Generador**: su receta decía «rival flota» | La orden era prosa: nada cruzaba sus jugadas contra el guion | `cruzar_orden.py` (del Motor) dentro de `control_previo.py`; un desvío de la orden se escribe y se le avisa al Motor el mismo día |
| El fundido de apertura (8 fotogramas, papel → negro) dejaba al rival sin contraste; se vio recién después del render de 81 min | **Fotografía / Producción**: el telón de papel se fundía sin medir qué le pasa al rival delante | El contraste solo se medía en imagen (después del render) y el control decía solo el peor fotograma | La medida en seco registra el telón (`papel`); comprobación 17 de `control_de_personajes.py` (a lo sumo 3 fotogramas seguidos); caso fallido `2026-12-06_piloto_universo_v2_fundido`; la hoja ya no se funde: se corre hacia abajo (f6–f17) |
| El primer arreglo del fundido (1 fotograma) cumplía el contraste y daba un salto de luz a pantalla completa (110 de 255; tope 40) | **Producción**: corrigió contra un control sin mirar el otro | El control de destellos solo corría dentro de `componer_canal.py`, al final | `control_de_destellos.py` dentro de `control_previo.py`, antes del empalme; un fundido lento falla el contraste y uno rápido falla los destellos: el paso de papel a negro con alguien delante se hace corriendo la hoja (`B.papel({ mueve })`) |
| El control de imagen marcó como «aparición» el corte de cámara del remate (f2203) | **Producción (el control)**: `control_empalme.py` no sabía de cortes de cámara, que `control_de_personajes.py` sí exime | Dos controles con la misma regla escrita dos veces y distinta | `control_empalme.py` lee los cortes de `eventos.json` (misma regla que el punto 15); continuidad mira ese corte a ojo |
| El control previo corrió «a medias» sin avisar: se le pasó la ruta del proyecto en vez del nombre y saltó orden, textos y forma | **Producción**: llamada mal escrita | El programa seguía si no encontraba el proyecto | `control_previo.py` se detiene con mensaje si el proyecto no existe |
| El control de imagen decía solo el peor fotograma de contraste: cada fallo escondía al siguiente y cada vuelta costaba 12 min (fundido, cierre, gancho de la parada 8) | **Producción (el control)** | `control_empalme.py` informaba un mínimo, no una lista, y no compartía la tolerancia de 3 fotogramas de los puntos 16 y 17 | Lista todas las muestras bajas y falla solo un tramo de más de 3 fotogramas seguidos; no cuenta al rival que queda detrás del telón de cierre (se va con el mundo); el filo suavizado del rival ya no cuenta como fondo; la exención del telón vale solo en el plano de cierre; `probar_controles.py` lleva 7 casos de tolerancia (uno que pasa y uno que falla por cada una) y se probó que sigue viendo el fundido viejo (f6–f12) |
| «Oort» suena «Oot» en la línea 11 de Tin; se supo en la firma de sonido, con el video renderizado, compuesto y firmado por tres oficios | **Sonido / Producción**: mezcló sin pasar cada línea por el oído del estudio | El paso A9 («voz contra guion») estaba escrito y ningún programa lo exigía antes de mezclar | `control_de_voz.py` dentro de `control_previo.py` (22 líneas, ≈ 2 min); una línea distinta solo pasa si una persona la escuchó y queda en `05_audio/voz_escuchada.json` |
| La tarjeta «Heliopause» tapa la sonda Voyager (f1036–f1070), que es justo lo que la tarjeta nombra; lo vio edición en su firma | **Edición / Producción**: los tiempos de la tarjeta se pusieron contra los personajes, no contra el objeto del dato | `control_de_textos.py` cruza tarjetas con personajes, no con objetos de paso ni ilustraciones | **Pendiente (bloquea el próximo render de un largo):** el motor debe registrar la caja por fotograma de cada lámina de tipo objeto y `control_de_textos.py` cruzarla; mientras tanto la tarjeta se corrige a mano y edición lo mira |
| Medidas en seco de 48 min (medio día en cinco) | **Producción** como autora de la herramienta | Nadie medía cuánto tarda el ciclo; el borde de papel se pintaba aunque no se grabara | El render anota sus segundos; el control avisa si la medida en seco pasa de 0,25 s por fotograma |

**Regla que sale de P10:** una regla nueva del método solo cuenta cuando hay un programa que la hace cumplir o un requisito que
bloquea el paso siguiente. Si no se puede programar, se escribe quién firma que la cumplió y dónde.

## 3. Lista de comprobación antes de renderizar (sale de los patrones)

0. **Desde el 2026-12-06 esta lista la ejecuta un programa:** `python herramientas/control_previo.py <proyecto> <carpeta>` (método 2,
   sección 0d). Lo de abajo queda como lo que ese programa comprueba o lo que todavía se mira a ojo (puntos 2 y 3).
1. Pasada en seco y control entero en PASA, leído completo, no solo la primera línea (P1, P2).
2. Hoja de 16 fotogramas sueltos de los puntos de riesgo, mirada a ojo: cada contacto K, K − 1 y K + 4; cada caída; cada
   corte de plano; el primero y el último fotograma de cada plano (P3, P4, P5). ≈ 80 s.
3. Un fotograma compuesto con la tarjeta más grande y el subtítulo más largo: nada tapa una cabeza (P2).
4. Entorno: `python -c "from PIL import features; print(features.check('raqm'))"` da `True`; la tipografía carga (P7).
5. Luz: ningún corte salta más de 40 de luminosidad (lo mide `componer.py`; mejor saberlo antes del render largo).
6. Solo entonces, el render completo. **Meta: una versión renderizada por vuelta de revisión, no más.**

## 4. Banco de movimientos: ¿es viable?

**Sí, y la mitad ya existe.** No hay que inventarlo: hay que subir un nivel lo que ya está en el motor.

| Nivel | Qué es | Estado |
|---|---|---|
| Poses | `guardia`, `carga`, `golpe`, `patada`, `gancho`, `recibe`, `vuela`, `caido`… (`escena.html` y las del guion) | Existe. Las nuevas del short 4 están dentro de su guion y **no en la biblioteca**: hay que moverlas |
| Gestos con su gramática de tiempo | `ataque()` (anticipación, pausa, contacto, recuperación), `trayecto()` (carrera a velocidad pareja), `contacto()` (estrella en el punto real) | Existe, dentro del guion del short 4 |
| **Jugadas** (lo que falta) | Un intercambio completo entre dos personajes, con las distancias ya resueltas | No existe. Es el banco que pide el dueño |

**Qué sería una jugada.** Una función con nombre que recibe quién pega, quién recibe, el fotograma del contacto y hacia
dónde sale despedido el rival, y escribe sola las claves de los dos: dónde se para cada uno, con qué pose, a qué
distancia, hacia dónde cae la cabeza, y qué zona tiene que quedar libre para el tercero. Las distancias que hoy se
ajustaron a mano en el short 4 quedarían guardadas dentro.

Jugadas que el short 4 ya dejó probadas y medidas (candidatas al banco):

| Jugada | Lo que quedó resuelto (valores del short 4, v5) |
|---|---|
| Puño de frente | Quien pega salta ≈ 1,1 u al contacto y queda a ≈ 0,6 u del rival; estrella a 1,3 del camino hacia el rival |
| Patada por detrás | El rival termina su carga a ≥ 0,6 u de quien patea; recibe con `pateado` (se dobla hacia delante); se da la vuelta al salir |
| Gancho contra uno que salta | Quien pega espera erguido (`cargaGancho`) a ≈ 0,9 u; el rival baja desde un mueble con el brazo atrás (`acecha`) |
| Bloqueo de arma | Estrella en el punto medio entre las dos manos, 0,3 u por encima; gotas hacia el rival; arma inclinada, no delante de la cara |
| Golpe doble | El rival en medio; quien pega por el lado de la cámara, erguido (`GrTin`); 1,4 a 1,5 u de cada uno al rival |
| Caída y levantada | Cabeza hacia el lado libre; `sentado` → `quieto` → `guardia` (sin `agachado`, que mete la cabeza 0,6 u hacia delante) |
| Reposo vivo | Fuera de K − 14 a K + 8; ciclo de 22 f, desfasado entre los dos |

**Lo que el banco no resuelve (para no prometer de más):**
- La cámara. La misma jugada se ve bien o mal según el plano (P3). El banco puede traer su plano recomendado, pero el
  control sigue siendo el juez.
- El tercero en cuadro. Con tres personajes, el banco puede reservar una zona, no garantizar que quede libre.
- Variedad. Si todos los videos usan las mismas siete jugadas, se repite la estructura, y YouTube penaliza el contenido
  repetitivo (regla 30 del estudio). El banco tiene que crecer con cada video y cada pelea combinar distinto.

**Qué cuesta y qué se gana (estimación de producción, no medida):**
- Costo: pasar poses, `ataque`, `trayecto`, `contacto` y las siete jugadas del guion a un archivo del motor
  (`motor_de_accion/jugadas.js`) con su entrada en `catalogo.json`. 0 créditos; una sesión de trabajo.
- Ganancia esperada: de los 22 defectos altos o bloqueantes que los oficios anotaron en las versiones 3 y 4 (16 y 6),
  **11 eran de distancia o de pose dentro de un intercambio** (N1 a N6 y V1 a V3 de continuidad, A1 de fotografía y A3 de
  animación; patrones P4, P5 y parte de P2), que es lo que una jugada trae resuelto. Los otros 11 (cuerpos quietos,
  cámara, sonido, montaje, papel) los cubren el reposo vivo y la lista de la sección 3, no el banco.
- Cómo se sabrá si funcionó: versiones renderizadas hasta pasar la puerta. Short 4: cinco. **Meta para el short 5: dos
  como máximo.** Se anota aquí al cerrarlo.

**Recomendación:** hacerlo, en este orden: (1) este registro y la lista de la sección 3 valen desde hoy; (2) el banco se
arma al empezar el short 5, sacándolo del guion del short 4 ya aprobado, no antes: una jugada solo entra al banco cuando
pasó la puerta en un video real; (3) las dos pruebas pendientes (salto del rival, voz menos efectos) entran al control
en la misma tanda.

## 5. Bitácora (se añade una fila al cerrar cada versión)

| Fecha | Video y versión | Qué falló | Quién lo vio | Patrón | Qué quedó para impedirlo |
|---|---|---|---|---|---|
| 2026-11-27 | S-004 v3 | Rival sobre la cara de Tin, f289–f313 | Supervisor de continuidad | P1, P4 | Prueba E4 |
| 2026-11-27 | S-004 v3 | Cuerpos clavados, 25 % del video | Director de animación | P6 | Reposo vivo y prueba M5 |
| 2026-11-27 | S-004 v3 | Mazazo sobre la voz | Diseñador de sonido | P8 | Nivel y duración del golpe; prueba pendiente |
| 2026-11-26 | S-004 v4 | Rival contra la visera de Tin (tres momentos) | Supervisor de continuidad | P1, P2 | Prueba E5 |
| 2026-11-26 | S-004 v4 | Borde del decorado a la vista, f108–f156 | Director de fotografía | P2 | Mirar el primer fotograma de cada plano cambiado (lista, punto 2) |
| 2026-11-26 | S-004 v4 | Plano héroe al 19 % del alto (venía de la v3) | Director de fotografía | — | Un defecto alto heredado se corrige o se anota su excepción en la misma vuelta; no se deja pasar |
| 2026-11-26 | S-004 v4 | Montaje caído por tipografía y FriBiDi | Producción | P7 | `SETUP_ENTORNO.md`; lista, punto 4 |
| 2026-11-26 | S-004 v4 | Salto de luz de 40,4 en un corte | Producción (aviso del montaje) | P2 | Lista, punto 5 |
| 2026-11-27 | S-004 v5 | Pasó. Roces medios que el control no vio: los pies del rival sobre la cabeza de Tan al saltar (f643–f646) y su puño en la visera de Tin (f66–f67) | Supervisor de continuidad | P1 | Pendiente: ampliar E4/E5 a pies y puños del rival antes del short 5 |
| 2026-11-27 | S-004 v5 | Un dato mal copiado al dueño («53 eventos» era la cifra de la v3; son 49) | Diseñador de sonido | P9 | Las cifras que se le dicen al dueño se leen del archivo de esa versión, no de la memoria de la anterior |
| 2026-11-27 | S-004, sello del día | Producción iba a anotar por su cuenta las firmas de tres oficios «por traslado» y a copiar la entrega a la carpeta de publicación con una aprobación que llegó por otra conversación. Lo frenó el control de permisos | Control de permisos de la sesión | — | Una firma la pone su oficio, aunque el cambio sea un sello: se le pide (tarda menos de un minuto). Una aprobación del dueño vale donde él la dio; si llega relayada, se le pide aquí antes de entregar |
| 2026-11-27 | Banco de jugadas | Hecho: `motor_de_accion/jugadas.js` (19 poses, `trayecto`, `ataque`, 8 jugadas, reposo vivo y `comprobar()` sin render). Probado contra las claves del golpe 1 del short 4; sin usar todavía en un video | Producción | P2, P4, P5 | Se usa desde el short 5; cada jugada nueva entra cuando pase la puerta. Sigue pendiente ampliar E4/E5 a pies y puños del rival |
| 2026-11-27 | S-005, animática v0 | 29 fallos del control en la primera pasada en seco (23 s, 0 créditos, sin voz ni render): pies fuera de zona, terceros dentro del cuadro, contactos que no llegan | Control de encuadre | P1, P3 | Lo encontró la animática antes de generar la voz: es para lo que se cambió el orden (método 2, sección 0) |
| 2026-11-27 | S-005, animática v1 y v2 | 19 y 22 fallos. Lo que se midió y queda como regla: (a) el cuadro vertical solo ve ≈ 4 a 5 u de ancho a la distancia de pelea: el tercero espera fuera de cuadro, del lado contrario al vuelo del rival; (b) las cabezas miden ≈ 0,55 u y la madeja del rival a 1,2–1,5 veces más: dos personajes necesitan ≈ 1,2 u de separación lateral (≈ 1,8 u con el rival grande) aunque estén en carriles distintos, y nadie cruza por delante ni por detrás de otro dentro de un plano; (c) un vuelo de menos de ≈ 1,5 u deja al rival encima de quien pegó; (d) la caminata (`camina`) resbala 0,4 a 1,5 u siempre y la carrera solo pasa en lateral puro a 4,3–5,2 u/s; (e) con arma el contacto es a 1,4 u; un golpe «en profundidad» no pasa el control de carril | Control de encuadre | P3, P4 y nuevos | Pendiente: tercera pasada con estas reglas; arreglar el ciclo `camina` en el motor; la dirección del short 5 traía el subtítulo en mitad del cuadro (reparto que el short 4 descartó en su v3) y cámaras a ras de suelo |
| 2026-11-27 | S-005, animática v3 | Pasa el control en seco: 0 fallos, 4 avisos (pasadas 4.ª a 6.ª: 8 → 6 → 0). Lo que se midió y queda como regla: (a) en el plano de un golpe la cámara va del lado hacia donde sale despedido el rival (`az` del mismo signo que el vuelo en x); del otro lado, lo que se va al fondo se le viene encima en pantalla a quien pegó; (b) el rival no se da la vuelta al salir: «vuela» ya echa la cabeza lejos de quien pegó, y girado cae sobre él; (c) el rival sale del contacto en K + 2, ya a ≥ 0,7 u (jugada `vuelo` del guion; `despedido` del banco lo dejaba en el sitio hasta 7 f antes de aterrizar); (d) ninguna carrera cruza un corte: el control mide el resbalón sobre el eje lateral de la cámara y el corte lo cambia; (e) quien se queda en el sitio tras su golpe no puede usar «recogido» (mete la cabeza 0,5 u hacia delante) | Control de encuadre | P1, P3 | Es una medición sin imágenes: faltan las hojas de fotogramas y las cinco firmas. Los avisos (rival cortado al salir despedido, madeja sobre el arma en f792) se miran en las hojas |
| 2026-11-27 | Motor, locomoción (`escena.html`) | Tres defectos del ciclo que el short 4 no destapó: (1) `camina`: el pie que avanza no subía de 0,10 u y «patinaba» todo el paso (resbalón medido 0,44–1,50 u) → ciclo de cuatro claves con despegue y rodilla doblada (0,00–0,08 u); (2) `corre`: la clave de empuje tenía altura 0 y el pie que avanza rozaba el suelo antes del vuelo (0,44 u a 6,2 u/s) → altura real 0,96 (0,09 u); (3) lejos del eje de la cámara el dibujo gira para dar la cara y la zancada rinde menos a lo ancho → se compensa en el avance del ciclo | Control de encuadre (M1) | P5 | Comprobado que no rompe lo anterior: el short 4 v5 vuelve a pasar su control en seco con el motor nuevo (0 fallos). Las caminatas en diagonal siguen sin medirse («no aplica»): se miran en las hojas |
| 2026-12-04 | S-005, animática v3, hojas | El control pasaba con 0 fallos y las hojas muestran diez defectos que no mide: el rival escondido detrás de la pila 2 s, un detalle que no enseña nada, el paquete que no se distingue, planos tan abiertos que los personajes miden ≈ 15 % del alto, un personaje que cruza por delante de la cámara de un detalle | Producción, mirando las hojas | P1 | El control no sustituye a las hojas. Por ampliar: (a) personaje tapado por una pieza del entorno; (b) alto mínimo de Tin y Tan por plano; (c) las comprobaciones de encimado también en los planos de detalle. Lista completa: `proyectos/2026-11-26_tin_y_tan_gta_6_on_pc/07_revision/revision_hojas_animatica_v3.md` |
| 2026-12-04 | S-005, animática v4 | (1) El paquete nunca estuvo en escena: un comentario en mitad de la línea se tragó `escena.add(paquete)` y el control no lo vio porque no mide objetos; (2) una lista de fotogramas mal armada lanzó el render de 930 en vez de 167 (10 min perdidos); (3) cinco pasadas más para volver a 0 fallos | Producción, en las hojas | P2, P7 | `herramientas/cadena_animatica.py`: paso 0 que detiene código detrás de un comentario, lista de fotogramas hecha por el programa y hojas solo con el control en PASA. Plan: `metodo/4_produccion_en_masa.md` (S2: el control mide objetos en escena y lo tapado por el decorado) |
| 2026-12-04 | Estudio, código por video | El dueño lo señaló: «estás repitiendo la producción de cosas que salen en todos los videos». La firma del lápiz, los subtítulos, la tarjeta de datos, el control y las hojas se copiaban y retocaban en `codigo/` de cada proyecto (≈ 1 100 a 2 600 líneas por video) | Dueño | P7 | `herramientas/componer_canal.py`, `control_encuadre.py` y `hojas_de_contacto.py` comunes; un solo `codigo/video.py` por video. Regla 3 de `metodo/4_produccion_en_masa.md`. Audio y tiempos: `linea_de_tiempo.py` y `sonido_canal.py`, el mismo día |
| 2026-12-04 | S-005, animática v4 → v5 | Con el control ampliado (S2): la cabeza del rival tapada por el monitor en f541–f548, que no vi en las hojas de la v4. Corregido abriendo el plano P17 (`margen: 3.2`). Quedan como aviso ocho planos donde Tin y Tan miden menos del 15,6 % del alto | Control (T1, T2) | P2 | Pruebas T1, T2, O1 y D1 |
| 2026-12-05 | S-005, voz de Tin | El generador se saltó la primera línea de ocho («Not announced.», dos palabras, en párrafo propio) y metió dos silencios de 3 y 6 s. Lo encontró `revisar_voz.py`; confirmado midiendo el nivel (−94 dB en los huecos) | Control de voz | P8 | Hipótesis a comprobar: una línea de una o dos palabras al principio del texto es frágil. En el próximo texto de voz, la primera línea no va sola ni tan corta, o se une a la siguiente con coma. No se regenera sin el sí del dueño (cotizado: 0,1 créditos) |
| 2026-12-05 | S-005, montaje v1 | Mirando las hojas del video compuesto: los dos cuadros invertidos salían como un disco gris (el negativo común invierte entre la tinta y el papel de la hoja clara, y a media mezcla se aplana) y, corregido, cambiaban los colores de Tin y de Tan (prohibido). Ahora `ESTILO` declara los dos colores de la escena y el radio; en este video, solo la caja | Hojas del video compuesto | A9 | El control de encuadre no mira la capa de composición: falta una prueba automática de «colores de identidad intactos» en los fotogramas con efecto |
| 2026-12-05 | S-005, voz real | La voz real salió ≈ 1 s más larga en el tramo central y dos líneas no cabían antes de su golpe. Resuelto sin tocar la animación ni regenerar: orden de recorte de la dirección (línea 4 fuera de la voz) y cada línea termina antes de la pausa del golpe siguiente | `linea_de_tiempo.py` (afirmaciones de `plan()`) | A6 | Estimar la voz con ≈ 15 % de margen por línea al escribir la animática |
| 2026-12-05 | S-005, video v1 | Presenté a firma una v1 con el fuego en colores de polvo y el cuerpo del rival en crema: las hojas las había mirado yo y no lo vi; lo encontraron fotografía, animación y continuidad. Costó un render entero más (≈ 30 min) | Firmas de los oficios | A9b | Antes del render definitivo, comparar en una hoja los colores de cada personaje y efecto contra la paleta (fuego, rival), no solo el encuadre |
| 2026-12-05 | S-005, video v2 | Al unir «GTA 6 para PC» con espacios duros el subtítulo dejó de caber en dos renglones y la composición se detuvo; y el corte de f330 pasó de 39,8 a 40,1 de salto de luz al cambiar el color del rival | Compositor (aserción) y control de destellos | A7 | Un cambio de color se vuelve a medir en destellos; el espacio duro solo donde el renglón lo aguanta |
| 2026-12-06 | L-001, piloto armado v1 | Continuidad dijo NO (cierre) y el control de empalme, que terminó después de la firma, sumó tres fallos; el dueño pidió hallar quién y qué método los provoca. Seis causas de método, no de video (P10) | Continuidad (174 k) y control de imagen tardío | A9b | Control previo único, caso fallido guardado, pendientes por proyecto, medida en seco de 3,5 min |
| 2026-12-06 | L-001, piloto presentado | El dueño lo vio «cortado», lento, con silencios y con la voz plana después de cinco firmas y la puerta en PASA. Medido: 75 % de los fotogramas con menos del 2 % del cuadro en movimiento, 1,5 golpes por 10 s, 13,2 s seguidos sin voz. Y Producción propuso una voz de pago sin medir nada: el dueño dijo que no | El dueño | A9b, P10 | Las firmas miraban cada toma, no el recorrido, y ningún programa medía lo que la pieza provoca. Ahora: `partitura_medida.py` (con el piloto como caso fallido) dentro del control previo, `medir_voz.py`, y ninguna propuesta de gasto sin la medida gratis hecha antes |
| 2026-12-08 | L-001, piloto v2, segundo render | Continuidad dijo NO con todos los controles en PASA: la partitura declaraba el fuego del pedido A4 y el guion no lo dibujaba (`pedidos_canal` solo miraba que el pedido estuviera declarado); además un rótulo fijo de la composición tapaba la sonda. Costó un render entero más (≈ 80 min) | Continuidad (firma) | A9b | `control_de_pedidos.py` dentro del control previo (lee lo que el motor dibujó de verdad, con este guion como caso fallido) y **firmas en seco** de los cinco oficios sobre fotogramas compuestos antes de cada render entero |
| 2026-12-09 | L-001, piloto v2, tercer paso | Para corregir zonas sueltas se iban a pintar otra vez los 2.652 fotogramas (≈ 80 min) cuando el motor ya pintaba fotogramas sueltos (`SOLO=`): Producción cumplió literal «un render completo» y no dijo el camino más barato. Y al probarlo, `SOLO=` no daba fotogramas idénticos a los del render entero: (a) los calcos copian el dibujo de 2, 4 y 6 fotogramas atrás y los no pintados van sin borde de papel; (b) la cabeza de Tin y de Tan (sprite de 512 px pintado a 256, `esqueleto2.js` l.101) sale corrida una fracción de píxel según una copia que el navegador guarda por tiempo de reloj, no por fotograma | El dueño (pregunta) y la prueba de mezcla | A9, método por partes | Producir por partes y decir antes de cada render el camino más barato (reglas del dueño, 2026-12-09). `control_de_mezcla.py`: guardas de 24 y 12 fotogramas idénticas byte a byte o el rango no se mezcla; caso «parte pintada sola = misma parte dentro de la pieza entera». **Requisito antes del segundo video:** corregir el motor (sprite copiado a lienzo al cargar; borde pintado en los 6 fotogramas previos a uno grabado), junto a `lar`, `mano`, `pie` y el giro al espectador |
| 2026-12-09 | L-002, océano | Producción pidió la toma de voz apenas llegó el primer commit del paquete; el Generador corrigió el texto dos veces después (16 → 15 líneas) y la toma quedó vieja: un pedido gastado (0 USD) | Producción, al recibir las correcciones | A2, toma de voz | La toma no se pide hasta que el Generador diga «texto final» sobre un commit con `validar_prompt` en verde; las acciones se anclan por línea y no esperan a la toma |
| 2026-12-11 | L-002, océano, animática v2 | Se le presentó al dueño una animática donde los muñecos entran al agua «de la nada»: sin orilla ni borde desde donde tirarse, sin clavado y sin salpicadura; el agua, el suelo y los objetos eran solo marcas. Producción lo listó como «lo que falta en imagen» en vez de no presentarlo. Dueño, textual: «hay acciones y leyes básicas que no estás respetando […] si alguien se tira al agua usualmente es con un clavado, el agua salpica; si alguien se tira lo hace desde una superficie, no de la nada […] ya me estoy cansando de hacerte ver este tipo de cosas porque en realidad considero que son básicas» | El dueño, al verla | Animática, antes de pintar | Método 2, sección 0e «Leyes básicas»: ninguna animática se arma ni se presenta sin que cada acción tenga dibujado su apoyo, su causa y su consecuencia en el medio; falta volverlo control automático (pedido al Motor) |
