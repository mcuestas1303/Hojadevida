# Revisión de continuidad v3 — piloto TIN-EN-L-001 «Size Comparison of the Universe», versión 2 (segundo render)

- **Fecha:** 2026-12-08 · **Oficio:** supervisor de continuidad · **Qué se revisó:** final armado, pieza entera.
- **Pieza:** `06_final/tin_en_l_001_size_comparison_of_the_universe_v2.mp4` · sha256 (12) `610700880ba1` (comprobado con
  `sha256sum`) · 2 652 fotogramas, 30 f/s, 16:9.
- **Control previo:** `04_clips/borradores/render_v2b/control_previo.json` abierto antes de mirar: `pasa` true,
  `con_imagen` true, los 12 controles en pasa.
- **Alcance:** fotogramas, no movimiento ni audio. Vi las 30 hojas de contacto de la pieza compuesta (1 de cada 6
  fotogramas, los 442) y, a tamaño completo, los fotogramas del motor de la apertura, los nueve cortes pedidos, el
  cruce de hoja (f1884–f1920, de uno en uno en f1898–f1905), el remate, la salida del rival, el lanzamiento y el
  final. Texto leído a 960 px sobre la pieza compuesta: portada, cuatro rótulos, la cifra y los 20 subtítulos.
  **No cubre:** voz, mezcla, música y golpes sonados; color medido (`revisar_color.py` no corrido sobre la pieza);
  miniatura; descripción y `publicacion.md`; recortes verticales; `canales/nostalgia-tin-y-tan/universo/` (no abierto).

## Veredicto: NO APROBADO

Dos motivos, los dos con fotograma:

1. **Falta un pedido del canal: el fuego (A4).** En toda la pieza no hay una sola llama. El Sol (f694–f830) es un disco
   amarillo liso y la estrella gigante (f800–f1000) un disco rojo liso; medido entre fotogramas con la cámara quieta, el
   borde de la estrella no cambia ni un píxel (f930 contra f936, f948 y f960: 0 píxeles). La partitura lo pide escrito
   («llamas y humo del Sol (4) y de la estrella gigante (5)») y lo anotaba como faltante («falta: llamas y humo del Sol
   sobre lámina»). El guion `motor_de_accion/guiones/tin_en_l_001_v2.js` llama a `humo` tres veces y a ninguna función
   de fuego. Humo sí hay, solo sobre el rival. Regla del dueño: ninguna prueba sin todos los pedidos.
2. **El rótulo «Heliopause» tapa la sonda Voyager mientras cruza, ≈ f1133–f1154.** En f1134 tapa el brazo derecho; en
   f1140 y f1146 solo asoma el borde del plato por encima del rótulo; en f1152 todavía tapa el brazo izquierdo. Es el
   mismo defecto que en la versión 1 estaba marcado **bloquea** (tarjeta sobre la sonda, f1036–f1070) y que pedí volver
   comprobación en la vuelta 3. Después, la sonda pasa por detrás del rodete de Tan (f1166–f1176); queda limpia de
   f1178 a f1248.

**Qué cuesta arreglarlo.** El rótulo es de edición (que entre en ≈ f1158 o vaya en otro sitio): 0 créditos, se
recompone y cambia el sha. El fuego no se resuelve en edición sin tapar a los personajes: pide que el guion llame al
fuego del motor (`fuego_plano.js` existe) y volver a renderizar al menos f694–f1007, o la pieza entera (≈ 80 min de
máquina, 0 créditos). Es rehacer una pieza: el sí del dueño del 2026-12-08 cubría un solo render y «no cubre un
tercero». Con cualquiera de los dos cambia el sha y vuelven las cinco firmas.

## 1. Identidad

| Quién | Hoja oscura (f6–f1899) | Hoja crema (f1893–f2620) |
|---|---|---|
| Tin | Cabeza naranja, gorra marrón con botón y visera clara, lentes con brillo, cuerpo claro con borde de tijera, lápiz amarillo con goma roja. Igual en todos los tramos | Mismo diseño y proporciones en trazo de cuaderno, sin borde de tijera; naranja y marrón iguales (medidos en f1950 contra `#E07A2E` y `#7A4B2A`). La visera pasa a ser una barra oscura, no marrón clara |
| Tan | Cabeza verde azulado, rodete más oscuro, bufanda mostaza, ojo con pestaña | Igual; bufanda mostaza con contorno de tinta |
| Rival | Fucsia `#FF2BD6`, madeja con rizo, cuerpo de palitos con manos y pies; mismo dibujo en todos los tramos, cambia de tamaño dentro del plano | Tinta oscura desde que el canto de la hoja pasa por él (f1893); mismo dibujo. Después del remate, pequeño |

- Fiel en las dos hojas. Un detalle de la ficha no se distingue en ningún plano, ni en el más cerrado (f1830–f1998):
  las dos costuras de la gorra de Tin (siempre va de perfil). La visera oscura en la hoja crema queda bajo el visto bueno del Creador de
  personajes al trazo de cuaderno; no lo volví a juzgar.
- Tamaños del rival (1,25 · 1,4 · 1,5 · 0,35): no los medí; son de animación.

## 2. Reglas del canal

| Regla | Resultado | Evidencia |
|---|---|---|
| Firma del lápiz al abrir | Cumple | f6 el lápiz entra por arriba a la derecha, f16 llega a la mano de Tan, f18 lo sostiene, f21–f26 se lo pasa a Tin a la vista. No toca ninguna cabeza. f0–f5 son el tono plano definido para esta pieza |
| Firma del lápiz al cerrar | Cumple | Tin se lo pasa a Tan en f2310–f2334; Tan lo lanza en f2488–f2494; sale por arriba a la derecha ≈ f2505; los dos lo siguen con el cuerpo |
| Empalme del final con el inicio | Cumple | f2632–f2651: 0 píxeles fuera del tono de f0–f5 (243, 232, 210) |
| Subtítulos en español quemados | Cumple | Los 20, leídos uno por uno contra la tabla de la dirección: sin errores de ortografía, tildes ni signos. Sin subtítulo solo donde no hay voz (f150–f156, f414, f540, f2000–f2040, f2190–f2214, f2448 en adelante) |
| Nombres propios con mayúscula | Cumple | «Size Comparison / of the Universe», «La Tierra», «Júpiter», «Sol», «Voyager 1», «Grupo Local», «Laniakea», «Tierra». Ningún nombre de personaje en pantalla |
| Cifras aproximadas con «≈» | Cumple | «≈ 20 km» (f2082–f2184), la única cifra escrita. Las demás cantidades van con letras |
| Nostalgia como criterio | No aparece | Nada en imagen ni en texto |
| Línea editorial | Cumple | Nada que la toque |
| Texto, marcas, personas | Cumple | Solo el texto de la sección 12 del prompt. Los tres guiños (telescopio dorado f342–f414, descapotable f420–f476, camioneta sobre Marte f477–f540) no llevan marca, logotipo, nombre ni texto, y nadie los toca |
| `revisar_texto.py` | 0 errores | Español (20 subtítulos y receta) e inglés. Un aviso: «tan» en minúscula en el subtítulo 1; es el adverbio de «qué tan grande», no el personaje: resuelto |

## 3. Pedidos del canal (`PARAMETROS.md`, secciones 7 y 8)

| Pedido | ¿Está en la pieza? | Dónde se ve |
|---|---|---|
| A1 pelea de acción | Sí | Guardia, carga, golpe con chispa, despedido y combo: f205, f265, f501, f625, f663, f1099, f1189, f1569–f1613, f1701, f1751, f2011–f2022 |
| A2 aceleración y desaceleración | Sí | Borrón y calcos en los golpes (f270, f666, f1194, f1620, f1758); frenos en los tramos 7 y 10 |
| A3 mundo con profundidad e interacción | En parte | Tan de pie sobre la Tierra (f16–f156), personajes por delante de la Vía Láctea y del anillo de Oort, la sonda por detrás de Tan, la hoja que se dobla sobre los tres, el choque que marca la hoja. No vi sombras proyectadas sobre el mundo ni objetos rotos |
| **A4 fuego y humo** | **Fuego: no.** Humo: sí | Humo solo sobre el rival (f712–f770, f906–f996, f1344–f1446). Ninguna llama en el Sol, en la estrella ni en los golpes |
| A5 choques | Sí | El rival choca contra la hoja en f2022 y deja la marca |
| A6 explosiones e implosiones | Sí | Onda hacia afuera f896–f910; implosión del rival f2023–f2034 |
| A7 sonidos de golpes | No evaluado | No escuché el audio; lo firma sonido |
| A8 daños que se quedan | Sí | La marca del choque y la raya del pliegue siguen hasta que salen del cuadro (≈ f2626) |
| A9 rival con cuerpo | Sí | Cuerpo de palitos, manos y pies, madeja por cabeza |
| A10 color | A ojo, sí | Negro y papel como neutros, fucsia del rival hasta el cruce; la placa y el subrayado cian siguen sin estar escritos en la dirección 3b. No medido |
| A11 entorno por tema | Sí | Tierra, sistema solar, Vía Láctea, campo profundo, cuaderno |
| A12 armas dibujadas, sin armas de fuego ni sangre | Cumple el límite | Ningún arma ni sangre; el lápiz nunca golpea |
| A13 universo conectado | No lo puedo comprobar | Los tres guiños están; qué conexión cobran o siembran está en el universo, que no abrí |
| A14 largo en doble página | Sí | 16:9; el mundo pasa a cuaderno en el tramo 10 |
| A15 una cifra | Sí | Solo «≈ 20 km» |
| A16 forma de contar | Sí | Suspenso: la respuesta llega en f2082 |
| A17 cambio de técnica con causa | Sí | Doblez de la hoja f1884–f1910, sin destello a ojo; cada uno cambia cuando el canto pasa por él (rival f1893, Tin f1899, Tan f1902–f1905) |
| A18 elaboración gráfica | Sí, con una salvedad | Cada tramo tiene su idea visual; el Sol y la estrella son discos planos, lo más genérico de la pieza |
| Portada que nombra al sujeto | Sí | f12–f48 |
| Tercer personaje con cuerpo | Sí | El rival |
| Pedir la suscripción una vez, con voz, antes del final | Sí | Línea 16, f1828–f1998, antes del remate |

## 4. Recorrido contra la partitura

| Tramo | Emoción escrita | Lo que se lee sin sonido | Continuidad | Veredicto |
|---|---|---|---|---|
| 1 · f0–f159 | Curiosidad | Coincide: Tan con la mano abierta y vacía, la pregunta en el subtítulo | Lápiz y hoja bien. De f48 a f156 los dos casi no cambian | Aprobada |
| 2 · f159–f416 | Entusiasmo | Coincide: el rival entra, recibe el toque y el gancho, retrocede | Corte f159: mismos lados. Telescopio lejos, arriba a la derecha | Aprobada |
| 3 · f416–f542 | Anticipación | Coincide: el rival empuja a Tin, Tan lo recoloca | En f476–f477 el descapotable desaparece dentro del cuadro y aparece Marte casi en el mismo sitio (observación C) | Aprobada con observación |
| 4 · f542–f772 | Triunfo | Coincide en la pelea | Júpiter y el Sol entran desde fuera del cuadro. **El Sol no trae llamas** | **Regenerar** |
| 5 · f772–f1007 | Miedo sin amenaza | Coincide: el rival aguanta, crece con onda y humo | **La estrella no trae llamas.** El humo tapa el rizo del rival y sale por arriba (f918–f990) | **Regenerar** |
| 6 · f1007–f1251 | Curiosidad | Coincide: sonda sola, golpe que no lo achica | **Rótulo sobre la sonda f1133–f1154.** Fondo del sistema solar casi negro | **Corregir en edición** |
| 7 · f1251–f1440 | Suspenso | Coincide: plano abierto, cuerpos erguidos, nube a puntos | Corte f1251: mismos lados. El rival queda sobre el anillo de puntos desde ≈ f1290, no solo en f1440–f1464 | Aprobada con observación |
| 8 · f1440–f1660 | Triunfo | Coincide: tres toques y despedido | Corte f1504: mismos lados. El rizo del rival toca el borde superior en f1530–f1548 | Aprobada |
| 9 · f1660–f1826 | Entusiasmo | Coincide: dos saltos de escala seguidos | La Vía Láctea sigue a la vista sin «illustration» de f1660 a ≈ f1688 (observación D) | Aprobada con observación |
| 10 · f1826–f2000 | Anticipación | Coincide: la moneda en la mano, la hoja se dobla | Corte f1826: mismos lados. En f1902–f1903 el cuerpo de Tan, ya en tinta, queda sobre el negro (observación E) | Aprobada con observación |
| 11 · f2000–f2217 | Asombro | Coincide: remate, implosión, moneda en la hoja, cifra, caminante | Corte de plano entre f1998 y f2001 y corte f2190: mismos lados, moneda, marca y pliegue en su sitio | Aprobada |
| 12 · f2217–f2445 | Pertenencia | Coincide en Tin y Tan (relevo del lápiz). **No coincide en el rival:** se va del cuadro en f2369–f2398 (observación B) | Tan no gira al espectador (excepción con visto) | Aprobada con observación |
| 13 · f2445–f2652 | Pertenencia | Coincide: lanzan, lo siguen, se alejan; no queda quieto | Todo sale por abajo a la izquierda sin fundido; crema plano desde f2632 | Aprobada |

No vi ningún gesto vetado, ni burla al rival, ni un cierre que deje al espectador en menos.

## 5. Veracidad visible

Cotejado contra la partitura (`dato` por tramo) y el anexo A de la orden v1.2:

| En pantalla | Fuente | Coincide |
|---|---|---|
| «casi dos días» (Tierra) | 40 075 km ÷ 900 km/h = 44,5 h | Sí |
| «Semanas, no días» (Júpiter) | 20,8 días | Sí |
| «Más de seis meses» (Sol) | 202 días | Sí |
| «No vivirías lo suficiente» (estrella gigante) | ≈ 2 000 veces el Sol; recalculado: más de mil años | Sí |
| «casi treinta y cinco años» (Voyager 1) | 34,97 años | Sí |
| «Nadie que viva hoy verá llegar esa sonda» · «Nadie la ha visto jamás» | Anexo A, sin número | Sí, según el visto del Motor en la orden |
| «más de mil vidas» (Vía Láctea) | 100 000 ÷ 100 = 1 000 | Sí |
| «≈ 20 km» · «unos veinte kilómetros» · «Casi cuatro horas a pie» | 92 mil millones ÷ 100 000 × 2 cm = 18,4 km; ÷ 5 km/h = 3,7 h | Sí. La cifra es la misma en placa y subtítulo. El anexo dice «casi 20 km»; la pieza dice «≈» y «unos»: 18,4 queda por debajo de 20 |
| «Grupo Local», «Laniakea, el supercúmulo que nos rodea» | Sin número | «supercúmulo» figura en `COORDINACION.md` como sin comprobar contra la hoja de hechos; no lo comprobé |
| «illustration» sobre la Vía Láctea | Obligatorio | Está en f1464–f1656; falta mientras la lámina se va (observación D) |

No comprobé los supuestos (900 km/h, 5 km/h, moneda de 2 cm) ni las fuentes en la descripción: están fuera de la pieza.

## 6. Observaciones (además de los dos motivos del NO)

- **A · bloquea · Fuego.** Arriba. medible: `control_previo.py` da `pedidos_canal` en pasa mirando solo que la partitura
  declare el pedido; no mira si el guion llama a la función ni si hay llama en la imagen. Pido que cuente las llamadas
  del guion por tramo declarado y que mida si cambia algún píxel en el borde de la lámina.
- **A2 · bloquea · Rótulo sobre la sonda.** Arriba. medible: caja de cada rótulo contra la caja de cada objeto de paso,
  fotograma a fotograma. Es la segunda vez que lo marco: pido que entre al control previo y que el caso se guarde en
  `herramientas/casos_fallidos/`.
- **B · El rival se va en el tramo 12 (f2369–f2398).** Sale en diagonal hacia arriba a la derecha con una sola pose, sin
  mover el cuerpo. La partitura dice para ese tramo «el rival pequeño no se ha ido: nada se borra». El guion lo hace a
  propósito (línea 311: «sale flotando del cuadro antes de que el plano se abra»), porque el tramo 13 dice «el rival
  no entra». No encontré el visto del Motor ni del director creativo a esa salida, como sí lo tienen las otras tres
  desviaciones. Falta ese visto por escrito. medible: presencia del rival por tramo contra `rival_tamano`.
- **C · Guiños en f476–f477.** El descapotable desaparece al 82 % del ancho, sin salir del cuadro, y en el mismo
  fotograma aparece Marte con la camioneta. Los personajes casi no cambian: no se lee como corte, se lee como un objeto
  que se cambia por otro. Además van por encima de la línea de vuelo y arriba a la derecha; la partitura los pide por
  debajo y abajo a la izquierda. medible: objeto de paso que deja de dibujarse dentro del cuadro.
- **D · «illustration» se quita en f1660 y la Vía Láctea sigue a la vista hasta ≈ f1688.** Arreglo en edición: que dure
  hasta que la lámina salga. medible: rótulo obligatorio presente mientras su lámina tenga píxeles en cuadro.
- **E · Cruce, f1902–f1903.** Tan ya está en tinta oscura y el canto todavía no pasó por su cuerpo: dos fotogramas con
  el cuerpo casi invisible sobre el negro. medible: contraste del cuerpo de cada personaje durante el doblez.
- **F · Rótulo «Oort Cloud».** La receta lo pide «a puntos, como hipótesis»; sale con la misma caja y subrayado que
  «Heliopause».
- **G · Tramo 7.** El rival está sobre el anillo de puntos desde ≈ f1290; la excepción escrita nombra solo f1440–f1464.
  A ojo se lee bien.
- **H · Tramo 1, f48–f156.** Tin y Tan casi no cambian durante la pregunta. Es de animación.

## 7. Estado de las 20 observaciones abiertas de `pendientes.md`

| Observación | Estado en esta pieza |
|---|---|
| Gancho de Tin con las piernas sobre la Tierra, f196–f226 | Ya no aplica: el gancho es en f265 sobre negro. Nuevo: Tan de pie sobre el globo en f16–f156; se lee por el borde blanco |
| Telescopio pegado al brazo del rival | Resuelta: lejos, arriba a la derecha, f342–f414 |
| Lápiz del cierre cerca del rival diminuto | Ya no aplica: el rival salió antes de f2398 y el lápiz se lanza en f2491 |
| Texto no releído a tamaño completo | Resuelta en esta revisión: leído entero, sin errores |
| f54–f100 sin voz, texto ni acción | Resuelta en lo que decía (hay voz y subtítulo). Sigue la quietud de la imagen: observación H |
| Poses de espera repetidas | Sigue, es de animación: Tin en la misma pose de vuelo en f1062–f1140 |
| Piernas de Tin sobre la Tierra, medida de la herramienta | Ya no aplica |
| Cian sin escribir en la dirección 3b | Sigue: placa de «≈ 20 km» y subrayados en cian |
| Fondo del sistema solar casi negro | Sigue: f1008–f1250, las órbitas apenas se ven |
| Miniatura propia | Sigue: `miniatura.png` es 1920×1080; no la revisé |
| Pies del rival bajo la tarjeta «Laniakea», f1950 | Ya no aplica: no hay tarjeta |
| Tarjeta «The Sun» antes que el Sol | Ya no aplica: no hay tarjeta |
| `revisar_texto.py` lee 0 textos de `video.py` | Sigue. Los rótulos viven en `receta.json`, que el programa sí lee |
| Tarjeta de Laniakea con «about 500 million» | Ya no aplica: ninguna tarjeta lleva cifra |
| `revisar_color.py --help` falla en Windows | Con `PYTHONIOENCODING=utf-8` responde. El color de la pieza sigue sin medir |
| Sonido: cinco golpes a −30 dBFS | No es de mi oficio; el audio es nuevo, lo dice sonido |
| Sonido: soplo de los vuelos | Igual |
| Sonido: cero digital al cierre | El control previo mide 0 % callado y 0,02 s el tramo más largo; lo confirma sonido |
| Sonido: whoosh de la firma contra la imagen | Dato para sonido: el lápiz deja la mano de Tan en f2491–f2494 |
| Tramo 13, doble línea al 15 % | Sigue, es de animación y fotografía. A ojo: a ese tamaño (f2560–f2610) la doble línea no se distingue; la figura y sus colores sí |

## 8. Preguntas fijas

| Pregunta | Respuesta |
|---|---|
| ¿Movimiento y corte antes del segundo 1? | Movimiento sí (hoja y lápiz f6–f17, pase f21–f26). Corte no: el primero es f159 |
| ¿Plano héroe cerca de la mitad? | No. La mitad (f1326) es el plano abierto de la Nube de Oort; el pico es el remate, f2012–f2187, por la forma de suspenso |
| ¿Picos y respiros? | Sí: suben los tramos 4 y 8, caen el 5 y el 7, ráfaga en el 9, freno en el 10, pico en el 11 |
| ¿Final que empalma con el inicio? | Sí: f2632–f2651 en el tono de f0–f5; el lápiz se va por donde vuelve |
| ¿Cada corte con su sonido? | No evaluado |
| ¿Algo genérico? | El Sol y la estrella gigante, discos planos |
| ¿Más de 3 destellos por segundo? | No, según el control del control previo; no lo volví a medir |
| ¿Todo con licencia? | `licencias.md` lista las cinco imágenes integradas, la voz y la tipografía; no cotejé cada licencia |

## 9. Para `pendientes.md` (no lo edité)

- [ ] bloquea · A4: ninguna llama en la pieza; el Sol (f694–f830) y la estrella gigante (f800–f1000) son discos lisos (continuidad v3, A).
- [ ] bloquea · Rótulo «Heliopause» sobre la sonda en ≈ f1133–f1154; arreglo en edición (continuidad v3, A2).
- [ ] El rival sale del cuadro en f2369–f2398 y la partitura lo deja en el tramo 12: falta el visto escrito (continuidad v3, B).
- [ ] f476–f477: el descapotable desaparece dentro del cuadro y aparece Marte (continuidad v3, C).
- [ ] «illustration» termina en f1660 y la Vía Láctea sigue hasta ≈ f1688 (continuidad v3, D).
- [ ] f1902–f1903: cuerpo de Tan en tinta sobre el negro durante el doblez (continuidad v3, E).
- [ ] Rótulo «Oort Cloud» sin el estilo a puntos de la receta (continuidad v3, F).

**Veredicto general: CAMBIOS (NO APROBADO).**
