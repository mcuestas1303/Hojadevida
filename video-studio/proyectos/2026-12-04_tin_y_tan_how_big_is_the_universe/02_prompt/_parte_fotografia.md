## 3. Cámara y luz — director-de-fotografia

> Escrita el 2026-12-05 sobre los fotogramas del director creativo (plan con la voz estimada: se recalculan con la voz real).
> Sellos de `manual/14`: (investigación), (oficio), (hipótesis del equipo). **Todo número de contraste y de luminosidad de
> esta parte está calculado a mano con la fórmula WCAG** (los valores ya medidos del short 5 y del cambio del rival se
> marcan «medido»); el supervisor de continuidad los repite con `revisar_color.py` y `comprobar_destellos`. **Toda
> coordenada y todo tamaño en píxeles es objetivo de diseño: se mide en el render** (pendiente del supervisor).
> Lecciones aplicadas del short 4: ninguna cámara de frente salvo la portada y dos más; nada importante detrás del
> subtítulo; el rival no tapa caras. `az` positivo = la cámara se corre hacia la derecha del eje; `h` = altura de cámara en
> u (Tin ≈ 1,9 u; ojos ≈ 1,7); FOV = ángulo vertical del motor (base 46°). Los valores son de partida, a probar en la vista previa.

### 3.0 Reparto del cuadro (despeje mínimo 30 px; se mide en el render)

| Zona | Coordenadas (px) | Qué va y qué no |
|---|---|---|
| Útil | x 60–960, y 380–1440 | Caras, contactos, texto y objetos del tema. Los pies pueden bajar a y ≈ 1650 |
| Franja de subtítulos | y 885–1105 | **Prohibida** para caras, contactos, cifra, cota, rival y portal. Panel opaco `#0B0F1F` 100 %. Todo lo que importa queda **entero encima (y ≤ 855) o entero debajo (y ≥ 1135)**, nunca cruzándola |
| Caras de Tin, Tan y rival | y 1135–1440 | Con los pies en y ≈ 1650: personajes de ≈ 340–360 px (aviso del short 5, 3.0). El rival «de 1,5» se logra por ancho y por carril, no por altura (su cabeza no pasa de y 1135) |
| Pestaña | x 80–330, y 400–640 | Lado A: cartón al fondo con dos marcas. Lado B: **cajetín** (rótulo de plano, rectángulo de línea `#F3E9D2`), anclado al cuadro, no al mundo, con las mismas coordenadas. Recibe la tercera marca (asterisco) en f820–f823. Texto, cifra y farol a x ≥ 360 |
| Texto de portada | x 360–960, y 400–700 | Queda a la derecha de la pestaña: 600 px útiles de ancho. A tres renglones («The Universe:» / «How Big?» / «Facts, Checked») cabe a ≈ 80 px; el tamaño lo cierran dirección y edición |
| Telescopio (portada) | objeto del centro, y ≈ 744–1075 | A 30 px o más del texto. Antes de f204 Tin lo orienta (ver 3.4) |
| Torre rota | extremo derecho del suelo, x 800–960, y 1340–1440 | Quieta desde f0; a 30 px o más del pasillo (750) y del cuerpo de Tin en la portada |
| Pasillo de la firma | x 330–750, y 1100–1340, de c −30 a f30 | Solo el lápiz. Ni portal, ni rastro, ni cuadrícula (ver 3.11) |
| Tanque, antena, cornisa | Tanque x 60–330, y 1150–1440 (atrás izquierda); antena rota x 780–930 con el fuego en su muñón, y 1250–1350 (atrás derecha); cornisa a lo ancho en y 1440–1500 | Que el rival tire el tanque a la izquierda y rompa la antena a la derecha reparte la acción |
| Portal (f240–f275) | Centro ≈ (360, 1390), diámetro ≈ 500 (borde inferior apoyado en el suelo, borde superior ≈ y 1140) | Debajo de la franja: line 4 se subtitula hasta f259. Los tres entran de frente |
| Círculo del ocular (f216–f239) | Centro ≈ (540, 632), diámetro ≈ 440 (y 410–850) | Encima de la franja (la línea 4 se subtitula en f198–f259) |
| Tarjeta de la cifra | x 360–960, y 440–840, panel opaco `#0B0F1F` | Entra f358, quieta f363–f452 (90 f); vuelve f800–f869 más baja (x 360–960, y 440–640). Capa de pantalla: no se escala con la cámara |
| Cota del diámetro | Línea de cota a y ≈ 850, de x 130 a 950, flechas en las dos puntas; líneas de extensión bajan a los extremos de la esfera (pasan por detrás de la franja) | La cota vive en el mundo; la tarjeta llena, en pantalla. Sale en f453 |
| Apoyo de la cifra | Dentro de la tarjeta, 2 renglones de ≈ 34 px («observable universe ·» / «model estimate») | `#F3E9D2` pleno; nunca con opacidad |
| Caída del paraguas | Rasgadura en la hoja, x ≥ 830, y 400–520; caída libre hasta y ≈ 1400; sin subtítulo (f556–f599) | Libre de cifra y de tarjeta; a 30 px de la pestaña |
| Cota abierta con «?» | Asterisco en el costado **izquierdo** de la línea de la esfera, a la altura de los hombros de Tin (y ≈ 1230); flecha hacia la izquierda; casilla «?» de ≈ 145×90 px en x 60–205 | **Entera bajo la franja.** Con la cifra de vuelta arriba, no se tocan. Quieta f831–f869. Fuera del pasillo |

### 3.1 Lado A: luz y paleta (la azotea de cartón, de noche)

**Hoja Noche, paleta B (`motor_de_accion/paletas/b_noche_de_tinta.json`): CONFIRMADA con los mismos hex.** Segunda vez seguida
con esta hoja (el tope es tres). Las cuatro correcciones de uso del short 5 siguen valiendo (Tan con contorno `#F3E9D2`; el humo
detrás de Tan; el fuego se lee por su núcleo; el cian y el rival no comparten zona).

**Luz: la luna, fuera de cuadro, arriba a la izquierda y un poco detrás.** Una sola fuente fría; el fuego de la antena
(`#FFE45C` / `#B81414`, plano, a partir de f84) es la única luz cálida y se va con el peligro (la implosión se lo lleva, f258–f269).
Se lee así:

- **Filo de luna:** línea de 4 px (a medir) `#5A6690` en el borde izquierdo y superior de cada pieza de cartón (cornisa, tanque, torre, telescopio).
- **Sombras largas y duras** hacia la derecha y la cámara, `#0B0F1F` a 0,55 (el valor del short 5 para sombras sobre suelo apagado).
- **Sin pozo de luz y sin lámpara dibujada.** El suelo es `#27304F` liso, cortado por las sombras del tanque y de la antena.
- **Cielo** `#141B33` plano; como mucho 5 estrellas `#FFE45C`, quietas (no centellean: R42, investigación), fuera de la caja de texto de portada y de la pestaña.
- **Horizonte de cartón:** siluetas de edificios a media distancia `#3A4570` y lejanas `#1C2444` (casi fundidas, perspectiva aérea, R7, investigación), con ventanas apagadas `#27304F`; **ninguna ventana encendida** (no hay otra luz cálida).
- Los personajes no se tiñen: la luz se lee en el filo, la sombra y el contorno claro.

**Por qué no se parece al short 5** (puestos uno tras otro, F6): (1) fuente lateral y alta contra farol cercano a la derecha; (2) filos y sombras largas en vez de pozo de luz en el suelo; (3) horizonte de edificios y cornisa recortada en primer plano en vez de patio vacío con cielo libre; (4) objeto del centro alto y en diagonal (telescopio) contra monitor bajo sobre torres; (5) el fuego aparece en f84 y es pequeño, sin explosión de ráfaga; (6) el rival entra trepando por la izquierda, no por una grieta a la derecha; (7) el lado B corta el video en dos mundos de luminosidad distinta de dibujo. **Lo que se parece y no se cambia:** la portada frontal a la altura de los ojos (la pide la firma). Si en la vista previa los dos primeros segundos se leen iguales, aviso al jefe de producción antes del prompt.

### 3.2 El portal (A17): diseño propio, «la hoja que se abre»

**Qué es.** Un **disco de papel azul de plano** (`#1F4E8C`) del tamaño de un círculo trazado con compás, recortado en capas de papel y apoyado de pie en el suelo, de frente a Tin y Tan, delante del objetivo del telescopio. No es un anillo ni un óvalo ni un remolino: es una hoja redonda con grosor, un punto de apoyo en el centro y su cuadrícula esperando dentro.

**Forma.** Círculo perfecto (no óvalo), ø ≈ 500 px (≈ 1,45 veces la altura de Tin; el rival de 1,2 cabe con holgura), centro ≈ (360, 1390). Borde en tres **capas de papel recortado** de escalón duro, sin degradado: capa exterior `#3A4570`, capa media `#5A6690`, línea de compás `#F3E9D2` de 3 px (a medir). Cuatro **marcas de registro** (cruces cortas de imprenta, `#F3E9D2`) fuera del borde, a las 12, 3, 6 y 9. En el centro, **el agujero del pivote del compás** (un punto con una cruz corta). Sin chispas, sin símbolos, sin números.

**Cómo se abre (f240–f261) y por qué.** Antes: Tin gira el anillo de enfoque (f204–f215) y deja el tubo a ≈ 10° sobre la horizontal, apuntando al lado izquierdo (donde carga el rival); el subjetivo (f216–f239) muestra el círculo del ocular con cielo, estrellas y retícula.

| f | Qué se ve | Qué comunica |
|---|---|---|
| f240–f243 | **Corte al exterior.** En la punta del tubo nace el pivote (punto y cruz); un brazo de compás con la línea `#F3E9D2` empieza a trazar | Lo que Tin miraba sale al mundo: el círculo era un instrumento de dibujo |
| f244–f251 | El arco se cierra en sentido horario; sobre el círculo cerrado el cielo con sus estrellas sigue dentro; escalón de las capas `#3A4570` y `#5A6690` y marcas de registro. Sobrepaso máximo de 8 % al llegar al diámetro | Una hoja con grosor, no un resplandor |
| f248–f257 | **Cuadrícula proyectada sobre el suelo** (líneas `#F3E9D2` a 0,16 de opacidad, paso del lado B, solo dentro del óvalo de suelo delante del disco) | Luz del portal sobre el entorno: el suelo ya empieza a ser hoja. Es estática (no parpadea) |
| f252–f258 | El cielo y las estrellas del interior se pliegan fuera; entran el azul `#1F4E8C` y las líneas de cuadrícula **trazadas del borde al centro** a velocidad constante | El cielo que se veía era la misma hoja que se mide |
| f258–f269 | **Tirón:** fuego, humo y trozos sueltos viajan en **líneas rectas, convergentes al pivote**; la cuadrícula proyectada no se mueve. El fuego encoge sin apagarse y reaparecer (no hay rojo que parpadee) | Se lleva la parte cálida; nada gira |
| f264–f275 | **Cruce:** ver abajo | — |

**Cómo se ve el cruce (f264–f275; fotograma f270).** La cámara no se mueve: lo que atraviesa el cuadro es **el aro de compás** (la línea `#F3E9D2` de 3 px), que crece desde el borde del portal hasta salir del cuadro con una curva muy acelerada (cúbica o más; el radio por fotograma lo da el motor). **f270 = el aro pasa por el centro del cuadro.** Dentro del aro, el cuadro ya es lado B (azul `#1F4E8C`, trazo de plano, los personajes en el aire con el trazo B); fuera, todavía es cartón. De f264 a f270 dentro del aro hay **solo azul liso y las cuatro marcas de registro**; la cuadrícula **aparece sin moverse** (opacidad 0 → 0,35) de f271 a f289, de modo que ninguna rejilla se desplaza a gran velocidad (patrones y mareo, R42 y R44, investigación). Desde f276 todo el cuadro es lado B.

**Cómo queda.** No vuelve a aparecer. En f276 el aro ya salió del cuadro. **Queda la cruz del pivote** (⊕, `#F3E9D2`, sin número) en el punto de caída; es el centro del compás de Tin (f296) y el centro de la esfera hasta el final. Es el primer círculo trazado con compás del video (el ocular, el portal y la esfera son el mismo motivo, 3.7).

**Luz y color dentro de la paleta.** Todo el portal sale de la paleta B: `#1F4E8C` (azul del lado B, 3b), `#3A4570`, `#5A6690`, `#F3E9D2`. **No usa el acento** (`#4FE3FF`) ni el fucsia. Luminosidad del interior `#1F4E8C`: Y ≈ 0,0763 contra Y ≈ 0,0117 de la noche `#141B33` del lado A: **el cruce es un salto de luz deliberado y claro** (ΔL* ≈ 23; 3b), que es «el giro del video» de `manual/13` §5.3 y queda escrito aquí. Las capas del borde (`#3A4570`, Y ≈ 0,063, y `#5A6690`, Y ≈ 0,137) escalonan del lado oscuro al azul.

**Seguridad (cálculo; la prueba la hace `comprobar_destellos` en f236–f289 y en f640–f646).** El disco ocupa ≈ 9 % del cuadro (menos del 25 % que define un destello); el cruce cambia el fondo de Y ≈ 0,0117 a Y ≈ 0,0763: **ΔY = 0,0646, o sea el 6,5 % de la escala de luminancia relativa, por debajo del 10 % que define un cambio de destello** (criterio de R42 y R43, investigación; calculado a mano). Además: es **una sola transición, sin vuelta atrás** (un destello es un par de cambios opuestos; aquí no hay segundo cambio), el aro la reparte en 12 f (en ningún fotograma cambia de golpe todo el cuadro), y **nunca hay blanco puro**: lo más claro del video es `#F3E9D2` (Y ≈ 0,82), en líneas finas. Eventos luminosos en f240–f276: aparición del disco, pliegue del cielo y aro; cada uno sube una vez y se queda; ninguno parpadea. Cero destellos por diseño; lo confirma `comprobar_destellos`.

**Rasgos que evito, uno por uno** (los portales conocidos de obras ajenas se reconocen por esto): anillo de chispas naranjas que gira; remolino verde o espiral luminosa al centro; óvalo azul con borde naranja (par de portales de colores); anillo de piedra o metal con glifos, chevrones o símbolos y superficie ondulante como agua; espejo líquido o cortina de agua; túnel de rayas o líneas de velocidad que tiran al centro; agujero negro con disco; puerta, arco o columna de luz; rasgadura luminosa con bordes que arden. Aquí no hay ningún giro, ninguna espiral, ningún borde naranja, ninguna superficie que ondule, y los trozos viajan en línea recta.

**Qué lo hace propio del canal.** (1) Es **papel y tinta**: capas recortadas de cartón y una línea de compás, como el resto del cuaderno. (2) Es **un círculo trazado con compás**, con su agujero de pivote, que es el instrumento con que Tin dibujará la esfera: el portal y la cifra comparten herramienta. (3) Su interior no es un efecto: es **la hoja azul con su cuadrícula**, el mundo al que se va. (4) La luz que proyecta es una cuadrícula quieta sobre el suelo, no un resplandor. (5) No tiene sonido ni forma propios fuera del canal (el sonido lo define sonido, 5.2).

**Costo y versión segura.** Todo es vectorial y barato: círculo con capas, aro que crece, cuadrícula proyectada con opacidad. Lo caro sería girar o ondular el interior; por eso no se hace.

### 3.3 Lado B: «plano técnico» (cambia el trazo, no los rasgos)

**Paleta del lado B** (la hoja B más una variante de azul; los hex nuevos van a la paleta del motor como variante `plano_tecnico` si producción lo aprueba):

| Elemento | Hex | Para qué |
|---|---|---|
| Hoja (azul de plano) | `#1F4E8C` | Fondo de todo el lado B, dentro y fuera de la esfera. Y ≈ 0,0763 (la noche `#141B33` es Y ≈ 0,0117): ver 3.3b |
| Línea y texto | `#F3E9D2` | Trazo de Tin y Tan, cuadrícula, cotas, marcas, texto. El mismo neutro de los dos lados |
| Cuadrícula | `#F3E9D2` a 0,18 (secundaria; 1,5:1) y 0,35 (principal, cada 5; 2,2:1) | Paso inicial de partida 60 px; ≥ 2 px de grosor (3 px la principal); ver 3.5 |
| Casilla de cota | relleno `#0B0F1F`, borde `#F3E9D2` de 3 px | Idéntica forma vacía o llena (con sus dos flechas) |
| Acento | `#4FE3FF` | Solo la cifra y la palabra clave de la portada (3b) |
| Rival | `#FF2BD6` con contorno hollín `#0B0F1F` de ≈ 3 px | **El rival sigue en fucsia neón en el lado B**: es su tinta en toda la hoja Noche (cambio del dueño, 2026-11-27) y su reconocimiento al cruzar |
| Punto de luz | núcleo `#F3E9D2`, halo `#5A6690` | No usa el acento |
| Galaxias y puntos | línea `#F3E9D2`; polvo de grafito `#5A6690` | Cuando se acerca la cámara, el polvo es espiral |
| Hachurado | tres rayas cortas `#F3E9D2` a 0,5 bajo cada pie | **Sombra de contacto en el lado B** (convención de plano; no hay sombra arrojada) |

**Cómo se ven Tin, Tan y el rival.** Mismos rasgos, mismos colores, mismas expresiones y poses (no se toca `palitos.py` ni el rizo ni los dos huecos). Cambia:
1. **Trazo uniforme** (sin variación de grosor), entre la mitad y dos tercios del grosor del lado A (a medir en la hoja de prueba), con la línea `#F3E9D2`.
2. **Líneas de construcción:** una línea discontinua fina (0,35) por el eje de cada cuerpo y una cruz de centrado sobre cada cabeza; anuncian el movimiento (lo define animación).
3. **Hachurado** en lugar de sombra de contacto.
4. **Los rellenos se quedan planos y sin sombreado.**
5. **Contorno claro obligatorio en todas las figuras (se leen por el contorno, no por el relleno):** sobre `#1F4E8C` el naranja de Tin da 2,8:1, el verde azulado de Tan 1,8:1 y el marrón de la gorra 1,1:1 (calculado); el contorno `#F3E9D2` da 6,9:1. La hoja de prueba ya lo lleva.

**La hoja de prueba `tin_y_tan_plano_azul.png` (2026-12-04) es la referencia del azul y NO está aprobada.** La miré: conserva rasgos y colores (cabeza naranja con gorra marrón, verde azulado con moño, bufanda mostaza, lápiz). Tomo de ella el azul `#1F4E8C` (fijado por el Generador, confirmado el plano azul). Lo que **no** trae y aquí se define: el trazo B (la prueba solo cambia color de línea y fondo; el grosor es el del lado A), la línea `#F3E9D2` en vez de casi blanco `#F7FAFF` (para conservar el neutro de los dos lados y no acercarme al blanco puro) y el rival. Pido al Creador de personajes una hoja nueva con estos valores y del rival; la aprueba el dueño; hasta entonces el lado B no se produce.

### 3.3b Los dos fondos y si el cruce se lee en un teléfono

| | Lado A `#141B33` | Lado B `#1F4E8C` |
|---|---|---|
| Luminancia relativa Y (WCAG, calculada a mano) | 0,0117 | 0,0763 |
| Diferencia ΔY | | **0,0646 (6,5 % de la escala)** |
| Razón de contraste entre los dos fondos | | (0,0763 + 0,05) / (0,0117 + 0,05) = **2,05:1** |
| Claridad L\* | 10,3 | 33,2 (**ΔL\* ≈ 23**) |
| Matiz / saturación HSL | 226° / 44 % | 214° / 64 % (más saturado: +20 puntos) |

**Se lee en un teléfono:** una razón de 2,05:1 y 23 puntos de L\* sobre el cuadro entero son un cambio mucho mayor que el ±3 % que mide el canal entre planos, y se suma a lo que cambia sin depender del color: la cuadrícula, el trazo uniforme, el hachurado, las cotas y la pérdida de volumen. **Nadie lo ha visto en un teléfono**; se mira el par f269–f276 en un teléfono real antes de producir el resto. Si ahí no se lee, la reserva es el collage editorial sobre papel claro (`tin_y_tan_collage.png`), que cambia más porque pasa a claro, pero obliga a otro portal (el disco azul ya no contrasta con el papel) y a revisar los destellos de un cruce de oscuro a claro (Y ≈ 0,82 de papel supera el 10 %): no lo recomiendo salvo que la prueba falle.

**Por qué el salto no cuenta como destello** (R42 y R43, investigación; calculado a mano): (1) **ΔY = 0,0646 < 0,10** de la escala: no llega al cambio mínimo que define un destello; (2) **una sola transición y sin vuelta atrás**: un destello es un par de cambios opuestos y aquí no hay segundo cambio; (3) el aro la reparte en 12 f, así que en ningún fotograma cambia todo el cuadro; (4) **nunca hay blanco puro**: lo más claro es `#F3E9D2` (Y ≈ 0,82) en líneas finas; (5) la hoja B no vuelve a oscurecerse ni a aclararse. El supervisor lo confirma con `comprobar_destellos` en f236–f289. Esto reemplaza mi primer criterio (azul casi igual de luminoso que la noche), que ocultaba el cambio.

**Efecto en el resto del diseño** (por el fondo más claro): la fucsia del rival da solo 2,6:1 sobre el azul y no llega a 3:1 → **contorno hollín de ≈ 4 px siempre** (hollín contra fucsia 6,0:1); la cifra va sobre su casilla `#0B0F1F`; el cian directo sobre el azul daría 5,5:1, por eso nunca va fuera de su casilla.

**Cómo se dibuja cada cosa del lado B:**
- **Esfera de lo observable:** **tres círculos máximos** (ecuador de 5 px y dos meridianos de 3 px, `#F3E9D2`) vistos con profundidad desde ≈ 38° (f314–f357) y ≈ 30° (f358–f425); el ecuador nace de la punta del compás con su pivote ⊕ en el centro. La línea de la esfera es la **única** línea de trazo grueso del lado B: lo que se alcanza a ver tiene borde. Sin relleno.
- **La cota del diámetro:** línea de cota con dos flechas, dos líneas de extensión y una casilla. Las demás cotas del plano (alrededor de la torre, del tanque dibujado, del cajetín) tienen la misma casilla vacía.
- **La hoja que se estira (tramo 4):** una sola capa de cuadrícula de líneas de 3 px, paso inicial 60 px que sube hasta ≈ 1,8 veces bajo el punto de luz (f470–f540); **no aparecen cuadros nuevos**: los mismos se ensanchan, y la línea gruesa más cercana al punto de luz se dibuja a 0,5 de opacidad para que el ojo siga el ensanche.
- **Puntos que resultan ser galaxias:** puntos de 12–18 px de línea; al acercarse (f650–f684) se dibujan **espirales de líneas de construcción** (dos brazos, una línea punteada de eje); el polvo de grafito `#5A6690` de la hoja también lo es al alejarse.

**Contraste (calculado a mano; repetir con `revisar_color.py`):** línea `#F3E9D2` sobre `#1F4E8C` 6,9:1 (≥ 4,5:1; texto suelto sobre la hoja no hay: todo texto va en su casilla o en el panel); sobre la casilla `#0B0F1F`, 15,8:1 (≥ 7:1). **La cifra** en `#4FE3FF` sobre la casilla `#0B0F1F`: 12,5:1. El «?» y el apoyo, `#F3E9D2` sobre `#0B0F1F`. Rival `#FF2BD6` sobre `#1F4E8C`: 2,6:1 (por eso el contorno hollín); Tin 2,8:1, Tan 1,8:1, mostaza de la bufanda 4,3:1 (todos con contorno claro). Cuadrícula principal 2,2:1 y secundaria 1,5:1 (no son texto; el ojo la sigue por la regularidad).

### 3.4 Fuera de la esfera: «papel sin dibujar»

Es **la misma hoja `#1F4E8C`** sin cuadrícula, sin cotas, sin trazo, con el grano fijo del canal (el mismo en todos los fotogramas, R42). **Ni más oscura ni más clara que el interior**: más oscura sería un vacío negro; más clara, un claro. Cálculo: Y ≈ 0,0763 igual que dentro (ΔL* = 0); no es un claro (el papel crema sería Y ≈ 0,82). Por qué no se lee como:
- **niebla:** sin degradado ni viñeta; borde duro solo en la línea de la esfera;
- **muro:** no hay borde ni textura distinta fuera;
- **cielo estrellado:** ningún punto fuera de la esfera. Los puntos y las galaxias viven solo dentro.

Lo único que lo hace «papel» y no «cielo» es el grano de hoja y la regularidad de la cuadrícula del lado de dentro. El exterior del círculo del ocular (f216–f239) **no** es este azul (aún es el lado A): es el cielo-hoja de la noche `#141B33`, sin estrellas ni silueta, y el interior del círculo va en `#27304F` con estrellas y retícula, para que el cruce siga siendo el cambio. Pendiente de la prueba: que el equipo que mire el render lo lea como hoja y no como espacio; si se lee como espacio, el remedio es un grano más visible, no un tono distinto.

### 3.5 Cuadrícula, seguridad y la firma

- **Que no parpadee** (patrones, R42, investigación): líneas de **al menos 2 px** en pantalla; paso de cuadrícula en pantalla de **24 px o más**; en el alejamiento (f770–f869), cuando el paso secundario bajaría de 24 px las líneas secundarias se apagan con un fundido y queda solo la principal (cada 5), nunca moiré. Contraste bajo a propósito (1,5:1 y 2,2:1). Ninguna rejilla se mueve rápido: el ensanche del tramo 4 es continuo (≈ 70 f) y la cámara está quieta.
- **Cuadrícula en el pasillo de la firma:** ver 3.11 (no la resuelvo).

### 3.6 Tabla por toma (24 planos, 23 cortes en 30 s)

Los cortes son «en el movimiento». Los golpes (K) caen dentro de su plano, nunca en el primer fotograma. La cifra (f358–f452) no comparte plano con ningún golpe.

| # | f | Dur. | Emoción | Plano | Ángulo (h; az) | Lente | Movimiento (velocidad; inicio → fin) | Luz | Frase de cámara (inglés) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0–29 | 30 | Curiosidad | **Portada C0**: general, telescopio al centro, Tan izquierda, Tin derecha, lápiz en el pasillo | Ojos; az 0 | La de C0 | **Fija** | Luna fuera de cuadro: filos a la izquierda | `static locked-off shot, eye level, night rooftop, a cardboard telescope at center aimed at the sky, hard cold rim light on the left edges` |
| 2 | 30–45 | 16 | Curiosidad | General bajo: el rival trepa por la cornisa izquierda; se recorta sobre el cielo | 0,7; +22 | 48 | **Fija** | Contraluz de luna; el rival fucsia sobre `#141B33` (5,3:1, medido) | `low three-quarter wide shot from the right, static, a large ink figure hauls itself over a rooftop ledge against the night sky` |
| 3 | 46–69 | 24 | Curiosidad | General bajo ¾: el rival crece; Tan retrocede **al fondo**, Tin avanza hacia la cámara | 1,1; −20 | 46 | **Fija** | Idem | `low three-quarter wide shot from the left, static, the ink figure grows as one stick figure steps back and the other steps forward` |
| 4 | 70–99 | 30 | Tensión | Medio-general ¾: el puño falla y rompe la antena (K = f84); nace el fuego | 0,9; +24 | 46 | **Fija** | Fuego plano: primera luz cálida | `low three-quarter medium-wide shot from the right, static, a swung fist misses and snaps an antenna, a small flat fire starts` |
| 5 | 100–119 | 20 | Impacto | Cercano ¾: el rival contra el tanque (K = f104); el tanque se abolla | 0,7; −18 | 40 | **Fija** | Filo en el borde abollado | `low close three-quarter shot of a round water tank, static, a figure slams into it and dents it` |
| 6 | 120–165 | 46 | Tensión | General bajo, cornisa recortada en primer plano; el rival carga y Tan esquiva | 1,2; +10 | 46 | **Paralaje lateral lento**: 0,4 u en 46 f (≈ 6 %/s), izquierda → derecha | Filo; sombras largas | `low wide shot, slow lateral drift past a cardboard ledge in the foreground, a large figure charges and the target sidesteps` |
| 7 | 166–185 | 20 | Impacto | Medio-general ¾: el puño parte la cornisa (K = f170) | 0,8; −26 | 46 | **Fija** | Filo en la grieta | `low three-quarter medium-wide shot from the left, static, a fist smashes a cardboard ledge and it splits in two` |
| 8 | 186–203 | 18 | Determinación | General bajo: Tin cruza el cuadro corriendo hacia el telescopio (se desplaza de verdad) | 1,0; +12 | 50 | **Fija** | Sombra larga que lo acompaña | `low wide shot, static, one figure sprints across the whole frame toward a cardboard telescope` |
| 9 | 204–215 | 12 | Determinación | **Detalle:** la mano gira el anillo de enfoque; el ojo en el ocular (gorra y mano reconocibles) | 1,2; +14 | 32 (tele) | **Fija** | Filo en el anillo | `close-up of a small hand turning a focus ring on a cardboard telescope, static, one eye pressed to the eyepiece` |
| 10 | 216–239 | 24 | Curiosidad | **Subjetivo por el ocular:** círculo con cielo, estrellas y retícula; fuera, cielo-hoja `#141B33` sin dibujar; el rival, la mano y todo lo que cae fuera del círculo no se dibuja; la mano del rival entra y se ve solo dentro | Ocular; 0 | Máscara circular de ≈ 440 px | **El círculo entero se desplaza** ≈ 5 % del ancho en 24 f (≈ 6 %/s), con el telescopio | Estrellas `#FFE45C` y borde `#F3E9D2`; interior `#27304F` | `first-person view through a telescope eyepiece, a small round field of stars with a thin crosshair, plain flat dark paper outside the circle, the circle drifts as the tube is nudged` |
| 11 | 240–257 | 18 | Sobresalto leve | General bajo: **el portal se abre** (3.2) | 0,8; +16 | 50 | **Fija** | Capas `#3A4570` / `#5A6690`; cuadrícula quieta en el suelo | `low wide shot, static, a flat round blue paper disc unfolds in the air in front of a telescope, drawn by a compass line, a faint grid appears on the floor` |
| 12 | 258–275 | 18 | Determinación → asombro | Medio-general ¾: tirón recto; el rival cae (f258–f263); Tan mira a Tin, Tin asiente, saltan; **el aro de f264–f275 atraviesa el cuadro** | 0,9; +20 | 44 | **Fija**; el aro (gráfico) es lo que se mueve | El fuego encoge y sale; sin fuente cálida al cruzar | `low three-quarter medium-wide shot from the right, static, loose debris slides straight into a round blue opening, a large figure tumbles in, two small figures nod and leap after it` |
| 13 | 276–289 | 14 | Asombro | **General fijo (alzado):** la hoja se traza desde el punto de caída; ⊕; sin subtítulo | 1,3; +8 | 52 | **Fija** | La luz es la línea | `static wide shot, flat technical drawing view, thin cream lines draw a floor and a grid outward from the landing point while three figures land` |
| 14 | 290–313 | 24 | Determinación | **Plano medio** ¾: Tan dice el pedido en movimiento; Tin dibuja y clava el compás (reconocimiento) | 1,0; −22 | 38 | **Fija** (el pedido no se subraya con movimiento) | La línea | `low three-quarter medium shot from the left, static, one figure gestures while the other plants the point of a drawing compass at his feet` |
| 15 | 314–357 | 44 | Asombro | **Vista con profundidad** (≈ 38° sobre el plano): el compás barre (K = f318), la esfera se cierra, se traza la cota | 3,2; +26 | 50 | **Fija** | La línea; ecuador 5 px | `high three-quarter wide shot from the right, static, a drawing compass sweeps round and a thin wireframe sphere closes around three small figures` |
| 16 | 358–425 | 68 | Asombro | **Héroe abierto, ≈ 40–47 %:** la esfera entera, los tres al centro; entra la tarjeta de la cifra (quieta f363–f452) | 2,4; −6 | 50 | **Fija** | La línea; tarjeta `#0B0F1F` | `high-angle wide shot, almost symmetrical, static, a thin wireframe sphere with three small figures at its center and a labelled dimension line above` |
| 17 | 426–555 | 130 | Sorpresa de entender | **Casi planta** (≈ 70°) con la cuadrícula: el punto de luz entra por el borde izquierdo-bajo, los cuadros se ensanchan, el rival cae corto (K = f520) | 5,5; −10 | 40 | **Fija** | Punto `#F3E9D2` con halo `#5A6690` | `top-down view tilted slightly, static, a small point of light walks across a square grid while each square slowly grows wider` |
| 18 | 556–599 | 44 | Extrañeza leve | **General fijo**, la hoja sin dibujar arriba; cae el paraguas por una rasgadura; sin subtítulo | 1,4; +6 | 52 | **Fija** | La línea | `static wide shot, flat blue paper above, a small umbrella falls through a torn slit in the paper and bounces once` |
| 19 | 600–649 | 50 | Sorpresa | Medio-general ¾: golpe juntos (K = f640); el rival choca con la línea de la esfera por dentro; saltan puntos | 0,9; −24 | 44 | **Fija** | Puntos `#F3E9D2`; sin blanco a pantalla completa | `low three-quarter medium-wide shot from the left, static, two small figures strike together and a large figure hits a thin curved line, ink dots burst out` |
| 20 | 650–689 | 40 | Asombro | **Acercamiento a un punto** hasta que se dibuja la espiral (f672); queda 6 f | 0,9; −24 | 44 | **Empuje ×2,0** en f650–f684 (entrada y salida suaves); sin tirón | Línea fina | `slow push-in on a single floating dot until it resolves into a drawn spiral of fine construction lines` |
| 21 | 690–735 | 46 | Asombro | **Alejamiento** (empalme con el último fotograma de 20): todos los puntos son espirales; patada de Tan (K = f724); termina en medio-general | 0,9; −24 | 44 | **Alejamiento ×0,5** en f690–f730 (entrada suave, sin tirón al final) | Idem | `slow pull-back from a drawn spiral to a wide view, many small spirals appear as the view widens` |
| 22 | 736–769 | 34 | Vértigo tranquilo | **Plano medio** de Tan, casi de perfil, mirando hacia fuera de la línea (reconocimiento) | 1,0; −32 | 38 | **Fija** | La línea | `low near-profile medium shot, static, a small figure looks outward past a thin curved line toward blank blue paper` |
| 23 | 770–869 | 100 | Vértigo tranquilo | **Alejamiento lento (plano de asombro, revelado):** barrido de Tin (K = f790); línea 12; el rival sale como humo (f806); asterisco (f820); cota abierta (f826); el lápiz pasa a Tan (f856) | 1,3; +8 | 46 | **Alejamiento uniforme** 1,0 → 0,58 sobre el suelo (pivote en y ≈ 1650), ≈ 12,6 %/s de media: ver 3.12 | La línea; la hoja sin dibujar crece alrededor | `very slow pull-back, a thin curved line shrinks into a drawing and the blank blue paper around it stays empty` |
| 24 | 870–899 | 30 | Curiosidad | **Portada de cierre C0** (cámara, texto y poses del plano 1) | Ojos; 0 | La de C0 | **Fija** | Ver 3.11 | `static locked-off shot, same framing as the first frame, eye level` |

**Cuenta:** 24 planos, 23 cortes (rango del canal: 8 a 25). Frontales: 1, 24 y, con poco ángulo, 13 y 16 (4 de 24); los otros 20 son diagonales, a ras de suelo o cenitales. **Movimientos caros:** ninguno es órbita, FPV ni dolly zoom. **Los dos que tienen versión segura:** el acercamiento a la galaxia (20) es vectorial y barato, pero si el motor no sostiene el detalle de la espiral la versión segura es pasar la espiral ya dibujada con un fundido de 6 f en el fotograma de f672 (sin zoom); la vista con profundidad de la esfera (15 y 16) pide proyectar tres círculos máximos: la versión segura es un solo círculo en perspectiva (el ecuador) con el diámetro sobre la cota, y pierde la lectura «esfera». **Lo decide el jefe de producción.**

**Reconocimiento:** planos medios o más cerca de Tin y Tan: 3, 4, 5, 9, 12, 14, 19 y 22. Los generales son cortos, salvo el 17 (130 f, planta oblicua que conserva el cuerpo entero de los tres) y el 23 (100 f), que son decisión del director creativo (tramo 4 y plano de asombro).

### 3.7 Qué se hace en edición y qué no

- **Capa de pantalla:** subtítulos con panel opaco; **tarjeta de la cifra** (el motor deja en su sitio la casilla vacía y la edición compone el texto, para que no se escale con el alejamiento ni herede la rejilla); sin subtítulo en los planos 1 y 24 y en f260–f289, f556–f599 y f782–f799 (tramos sin voz).
- **Ajuste a la voz real** de cortes y subtítulos, sin mover los K ni las distancias de 9.3.
- **No se hace en edición:** zooms (el acercamiento y los alejamientos son de la cámara del motor, vectoriales; un zoom sobre el render pixelaría las líneas finas), `whip pan` (el cruce es el aro, no un barrido), cámara lenta (movería la voz y los K), reencuadre (vertical nativo).
- **Aviso al editor:** ningún corte en el interior del aro (f264–f275) ni en f358–f452 de la tarjeta.

### 3.8 Motivos visuales (2) y fondo que se mantiene

- **El círculo trazado con compás:** el ocular (f216), el portal (f240), la esfera (f296–f340), la curva de la que sale el rival (f806). El mismo pivote ⊕ en el centro.
- **La cota de casilla:** vacía en todas partes, llena una vez (f358), abierta al final con «?» (f826). Es lo que se mira: la medida que sí existe y la que no.
- **Fondo entre planos de objeto (9 y 20):** en 9, cielo y siluetas desenfocadas; en 20, hoja `#1F4E8C` con polvo de grafito.

### 3.9 Tipos de plano (video de 30 s)

| Tipo | Plano | f | % | Nota |
|---|---|---|---|---|
| Detalle (objeto) | 9 y 20 | 204–215 y 650–689 | 23–24 % y 72–76 % | El anillo de enfoque; la espiral |
| **Subjetivo** | 10 | 216–239 | 24–27 % | Por el ocular, con el círculo que se mueve |
| **Héroe abierto, cerca de la mitad** | 16 | 358–425 | 40–47 % | Los tres en la esfera; reconocimiento |
| **Revelado** | 11 (el portal) y 23 (lo no dibujado) | 240–257 y 770–869 | 27–29 % y 86–97 % | |
| General fijo con zona libre | 18 | 556–599 | 62–67 % | Cae el paraguas |

### 3.10 Grabación propia

No aplica: todo se dibuja por código.

### 3.11 Continuidad y eje; aviso sobre la firma

- **Tomas encadenadas con el último fotograma:** 12 → 13 (los personajes saltando en el aro continúan aterrizando; no hay corte de movimiento); 20 → 21 (el último fotograma del acercamiento es el primero del alejamiento); 22 → 23 (mismo encuadre de arranque). El resto, corte en el movimiento.
- **Eje (180°):** la acción corre de izquierda (rival) a derecha (Tan y Tin) y **Tan queda siempre a la izquierda de Tin, en todo el video**; la cámara siempre del lado del público (`az` entre −32 y +26, nunca a la espalda). El rival entra por la izquierda y se mantiene a la izquierda también en el lado B.
- **Aviso al director de animación:** en f46–f69 «Tan retrocede y Tin se adelanta» no puede cruzarlos de lado (defecto B2 del short 4): Tan retrocede **hacia el fondo**, Tin avanza **hacia la cámara**, y Tan sigue a su izquierda.

**La firma del lápiz al cerrar en plano técnico (NO lo resuelvo; opciones y qué implica cada una para la imagen).** La especificación dice «sin cuadrículas» (§8.2) y «mismo fondo, mismas caras» (§4.1); el último fotograma es azul con cuadrícula y f0 es cartón.

| Opción | Qué se ve | Qué implica para la imagen |
|---|---|---|
| (a) Bucle con excepción declarada de fondo y de trazo; la cuadrícula **atenuada** en todo el plano de cierre (≤ 0,08) | Plano C0 en azul, casi liso; el lápiz como siempre | El lápiz (mostaza, 4,3:1 sobre `#1F4E8C`) se lee; su contorno de tinta `#2B2420` sobre el azul da 1,8:1. Pierde la idea de «papel de plano» en el último plano |
| (b) Bucle con **ventana sin cuadrícula**: un rectángulo de hoja lisa en el pasillo x 330–750, y 1100–1340, resto con cuadrícula plena | Lectura de plano completa y pasillo limpio | Un parche liso en una hoja cuadriculada se ve raro si no se justifica; se justifica con el cajetín. Cumple §8.2 solo en el pasillo, no en el plano |
| (c) Cierre en la **hoja sin dibujar** (el plano C0 se compone fuera de la esfera) | Sin cuadrícula en todo el plano; encaja con «lo que nadie sabe es papel sin dibujar» | Hay que decidir qué objeto ocupa el centro (el telescopio no existe en el lado B; propongo la casilla «?» con su asterisco, a 30 px del texto y del pasillo); los personajes quedan fuera de la esfera, lo que contradice que ella se mueve con ellos |
| (d) **Variante «sin retorno»** (§4.2) | El lápiz sale del cuadro; sin bucle; f0 sigue en cartón | Ninguna exigencia de empalme de imagen; cumple el límite de seguridad; no cumple las condiciones del manual 14, §4b.3 (lo dice 9.1) |

En cualquiera: **lápiz como siempre o con trazo B** (9.1, punto 3). Con trazo B deja de ser «lo único que no cambia»; como siempre, es el único objeto de cartón que cruza el plano. Dependencia aparte: **el objeto del centro del plano de cierre** (la dirección dice «mismas poses y texto»; el telescopio no cruza) lo fija el director creativo.

### 3.12 Lo que pido y avisos

**A animación (director-de-animacion):** (1) Tan a la izquierda de Tin siempre; el avance de Tin en f46–f69 es en profundidad (3.11). (2) El tubo queda a ≈ 10° sobre la horizontal, apuntando al portal (izquierda), al terminar el enfoque; nada más se mueve del telescopio. (3) Trazo B: uniforme, de la mitad a dos tercios del A, líneas de construcción, hachurado bajo los pies; sin tocar rasgos ni colores. (4) El portal: disco con tres capas, brazo de compás que traza el aro, marcas de registro, cuadrícula proyectada, tirón en línea recta (sin remolino), aro que crece (3.2). (5) El humo de la salida del rival (f806–f819) es de su propia tinta fucsia, con contorno hollín, sin marrón sobre su cuerpo; el rizo y los dos huecos hasta el último fotograma. (6) El cajetín del lado B con la tercera marca (f820–f823) en x 80–330, y 400–640. (7) Las líneas de la mano del rival en f216–f239: se recortan por el círculo del ocular.

**A producción (jefe-de-produccion):** (1) **Bloqueo:** hojas aprobadas de Tin, Tan y rival en trazo B con estos valores. (2) Variante `plano_tecnico` de la paleta B (`#1F4E8C`). (3) Elegir entre planos 15 y 16 con tres círculos máximos o con solo el ecuador (3.6). (4) Probar primero el tramo 4 (plano 17). (5) Pasar `comprobar_destellos` en f236–f289 y f640–f646, y `revisar_color.py` en un fotograma de cada lado y en f270; medir las zonas de 3.0 en el render. (6) **Velocidad del plano 23:** 1,0 → 0,58 en 100 f supera el 8 %/s del manual 14, sección 6, si se lee como velocidad lateral; es una escala uniforme sin tirón, y el director creativo pidió este plano como el de asombro. **Versión segura:** 1,0 → 0,70, ≈ 9 %/s de media, y la casilla «?» pasa debajo de la esfera. Lo decide el director creativo con el supervisor. (7) Cuándo se ajustan los fotogramas a la voz real: el aro y el cruce (12 f) no se mueven.

**Cambio respecto de la dirección que aviso al director creativo:** alargo el alejamiento de f770–f799 a f770–f869 para bajar su velocidad; la cifra «dentro de la esfera» (f800–f869) queda **sobre la franja**, unida a la esfera por sus líneas de extensión, porque dentro de la esfera hay que dejar libre la franja; si no basta, se decide otra composición.

## 3b. Color con intención — director-de-fotografia (valida director-creativo)

**Partida:** hoja Noche, paleta B del canal (aprobada por el dueño el 2026-11-26), más un azul propio del lado B derivado de su noche. Todo color nuevo está dicho y explicado.

| | Lado A (f0–f269, azotea) | Lado B (f276 en adelante, plano técnico) |
|---|---|---|
| **Neutro 1** (tono, fondo) | `#141B33` noche de tinta | `#1F4E8C` azul de plano (el de la prueba de hoja; más claro y más saturado que la noche: Y 0,0763 contra 0,0117, razón 2,05:1, ΔL* ≈ 23; ver 3.3b) |
| **Neutro 2** (línea y texto) | `#F3E9D2` papel | `#F3E9D2` papel (el mismo: continuidad al cruzar) |
| **Acento** (uno) | `#4FE3FF` cian: **solo en la palabra «Big?» de la portada** | `#4FE3FF` cian: **solo en la cifra «≈ 93 billion light-years»** (y en «Big?» del plano de cierre) |

**Dónde va el acento y dónde no.** Va en dos sitios del video: la palabra clave «Big?» de la portada (f0–f29 y f870–f899) y la cifra (f358–f452 y f800–f869). Nunca en el portal, en la cota abierta con «?» (línea neutra), en la cuadrícula, en el punto de luz ni en el rival. Que «Big?» y la cifra compartan color es intencional: la pregunta y su respuesta son lo único en cian (hipótesis del equipo).

**Apoyos del mundo (no cuentan como neutro ni acento):** suelo `#27304F`; bloques `#3A4570` y `#1C2444`; polvo `#5A6690`; sombra y panel `#0B0F1F`; cartón `#9A6A45`; fuego `#FFE45C` / `#B81414`. **Colores de personaje (no son acento, manual 13 §2.4):** Tin naranja `#E07A2E` con gorra `#7A4B2A`; Tan `#2F7F7A` con bufanda `#E8B33B`; **rival fucsia neón `#FF2BD6`** (decisión del dueño, 2026-11-27; en el lado B conserva el color). Aviso: el fucsia y el fuego son dos colores saturados fuera de «2 neutros + 1 acento» (lo dice el estudio de color y la regla se cumple en el sentido de que la jerarquía la manda el cian y no ellos); el director creativo lo valida.

**Por qué esta paleta para este público** (hombres de 25 a 44 años, cerca de un quinto de 13 a 17, teléfono y televisor; hipótesis del equipo, sin respaldo de que un color «signifique» algo):
- **Noche azul y papel crema:** alto contraste, baja saturación; lo que se lee sin esfuerzo se cree más (R27, investigación). Es la paleta que ya aprobó el dueño.
- **Azul de plano claramente más claro y más saturado que la noche:** el cambio de mundo se ve en el cuadro entero aunque el lado A sea de noche (razón 2,05:1 entre fondos), y se refuerza con trazo, cuadrícula y hachurado; sigue siendo de la misma familia de azul y comparte la línea `#F3E9D2`, así que no parece otro video (R26, investigación: reconocer lo ya visto). No cuenta como destello (3.3b: ΔY 6,5 %, una sola transición). La asociación del azul de plano con medida y precisión es (hipótesis del equipo).
- **Un solo acento cian sobre neutros apagados:** el elemento distinto se mira primero y se recuerda (R33, investigación); el cian es el único color claro y frío de saturación alta sobre los neutros.
- **Rival fucsia neón:** se separa de Tin, de Tan y del fuego por tono (ΔE 107, 122 y 91 respecto de la línea, el cian y el rojo del fuego; medido el 2026-11-27) y no se parece a sangre.

**Cómo ayuda al objetivo** (entrar al Programa de socios: retención y vistas calificadas): el ojo va primero al cian de «Big?» (curiosidad, portada) y a la cifra (el pago del video); el cruce se ve como cambio de mundo (es la «razón nueva para seguir» del segundo 9) sin ser destello, y el neutro de línea común evita que parezca otro video. Riesgo: un cambio tan visible puede ser el escalón mismo; por eso se mide la curva f204–f330. **Métrica:** retención en f358–f452 (la cifra), curva entre ≈ 7 y ≈ 11 s (cruce y pedido), porcentaje que llega al final frente al short 4 (la lectura del conjunto, brief y dirección 1: este video no separa qué cambio lo logró).

**Contraste (calculado a mano con la fórmula WCAG el 2026-12-05; el supervisor lo repite con `revisar_color.py`):**

| Par | Contraste | Nota |
|---|---|---|
| `#F3E9D2` sobre `#141B33` / `#1F4E8C` / `#0B0F1F` | 14,1 (medido) / 6,9 / 15,8 | Texto ≥ 4,5:1 en todo caso; el texto va en panel o casilla (15,8) |
| `#4FE3FF` sobre `#0B0F1F` (casilla de la cifra) / `#141B33` / `#1F4E8C` | 12,5 / 11,2 (medido) / 5,5 | La cifra va siempre sobre su casilla |
| Rival `#FF2BD6` sobre `#141B33` / `#27304F` / `#1F4E8C` | 5,3 (medido) / 4,0 (medido) / **2,6** | **No llega a 3:1 sobre el azul B: contorno hollín de ≈ 4 px siempre** (hollín contra fucsia 6,0) |
| Tin `#E07A2E` sobre `#1F4E8C` | 2,8 | Se lee por el contorno claro (6,9) |
| Tan `#2F7F7A` sobre `#1F4E8C` | 1,8 | Contorno claro siempre |
| Gorra `#7A4B2A` sobre `#1F4E8C` | 1,1 | **Contorno claro obligatorio** |
| Cuadrícula principal / secundaria sobre `#1F4E8C` | 2,2 / 1,5 | No es texto |
| Luminosidad lado A contra lado B | Y 0,0117 contra 0,0763 (razón 2,05:1; ΔL\* ≈ 23) | **Salto deliberado**, supera el 15 % de `manual/13` §5.3 y queda escrito como el giro del video; ΔY = 6,5 % < 10 %: no es destello (3.3b) |

**Riesgos de lectura:**
- **Daltonismo (≈ 6 % de los hombres, H16 del estudio):** el contraste de luminosidad es lo único que no cambia. Fucsia sobre azul B, solo 2,6:1: se resuelve con el contorno hollín. **Pares sin medir en simulación (se miden antes del render):** fucsia contra cian (luminosidad 2,1:1; nunca comparten plano: la cifra está en su casilla y el rival nunca queda detrás), fucsia contra el verde azulado de Tan (luminosidad 1,5:1; los separa el contorno claro de Tan y el hollín del rival), y fucsia contra azul B por vibración cromática (se mitiga con el contorno hollín). Nunca se separa información solo por rojo y verde.
- **Dos hojas oscuras seguidas con el short 5:** ver 3.1; la portada del 6 tiene filos, horizonte y diagonal que la del 5 no tiene.
- **Pantalla chica y televisor:** el acento va en la cifra más grande del video (≈ 120 px) y los textos pequeños no bajan de 34 px; la cuadrícula es de contraste bajo por diseño y puede perderse en pantallas de poco contraste: lo único que depende de verla es el tramo 4, que se prueba primero.
- **«Papel sin dibujar» leído como espacio:** 3.4.
- **Hojas sin aprobar:** el lado B no se produce hasta que el dueño apruebe las hojas con estos valores.

**Medido:** pendiente (`revisar_color.py` con paleta de hoja B + `#1F4E8C` en un fotograma de cada lado y en f270, ≥ 85 % dentro de paleta; `comprobar_destellos` en f236–f289 y f640–f646; zonas de 3.0). Lo firma el supervisor de continuidad.

**Bloque para `ficha.json` (campo `color`, dos lados; lo copia el director creativo al validar):**

```json
"color": {
  "neutros": ["#141B33", "#F3E9D2"],
  "acento": "#4FE3FF",
  "por_que": "Lado A: hoja Noche de tinta (aprobada por el dueño, 2026-11-26) con luna como única luz fría y fuego como única luz cálida; el acento cian solo en la palabra clave «Big?» de la portada; rival fucsia neón `#FF2BD6` por decisión del dueño; Tin y Tan conservan sus colores. Hipótesis del equipo: noche y papel de alto contraste se leen sin esfuerzo y la pregunta en cian y su respuesta en cian se recuerdan juntas.",
  "objetivo": "Entrar al Programa de socios: retención hasta la cifra (f358-f452) y hasta el final por encima del short 4; sin escalón de caída en el cruce (f264-f275) ni en el pedido (f290-f317). El lado B conserva el neutro de línea y es claramente más claro (cruce visible, no destello).",
  "medido": "Calculado a mano el 2026-12-05 (WCAG): texto 14,1:1 sobre `#141B33`; rival 5,3:1. Pendiente `revisar_color.py` y firma del supervisor.",
  "lado_b": {
    "neutros": ["#1F4E8C", "#F3E9D2"],
    "acento": "#4FE3FF",
    "por_que": "Plano técnico: azul de plano `#1F4E8C` (el de la prueba de hoja; más claro y saturado que la noche: Y 0,0763 contra 0,0117, razón 2,05:1; ΔY 6,5 %, una sola transición, no es destello) y la misma línea `#F3E9D2`. El cian va solo en la cifra «≈ 93 billion light-years», sobre su casilla `#0B0F1F`. El rival conserva el fucsia `#FF2BD6` con contorno hollín; Tin y Tan, sus colores con contorno claro. Fuera de la esfera, hoja sin dibujar del mismo tono. El azul de plano asociado a medida es hipótesis del equipo.",
    "objetivo": "Que el ojo vaya a la cifra y que el cambio de técnica se lea como cambio de mundo y no como otro video.",
    "medido": "Calculado a mano el 2026-12-05 (WCAG): línea 6,9:1 sobre `#1F4E8C`; cifra 12,5:1 sobre `#0B0F1F`; rival 2,6:1 (con contorno hollín); Tan 1,8:1 (con contorno claro); pendiente `revisar_color.py`, `comprobar_destellos` y firma del supervisor."
  }
}
```
