# Brief — Tin & Tan, short 6: «How Big Is the Universe?»

> Código previsto: `TIN-EN-S-006`. Hueco H03 de la tanda 01 («primer adelanto pagado»). **Primer video con los requisitos
> A15 a A18** (`PARAMETROS.md` 2.4): una sola cifra, documental abierto, portal de otras dimensiones con cambio de técnica y
> más elaboración gráfica. Método: `video-studio/MOTOR_DE_CONTENIDO.md` y `video-studio/metodo/1_generador_de_prompts.md`.
> **Estado:** brief cerrado por el Generador el 2026-12-05. Faltan dirección, fichas, prompt validado y publicación. El tema
> lo aprobó el dueño el 2026-11-27; el orden («Primero el Short 6») y el portal («De otras dimensiones»), el 2026-12-04.
> El Generador entrega el paquete y ahí termina; produce el Equipo de producción audiovisual.

- **Título (candidato, todavía sin pasar `revisar_titulo.py`):** How Big Is the Universe? The Part Nobody Can Measure
- **Modo:** C, desde cero. Dibujo por código con el motor de acción; 0 créditos de imagen y de video. Solo la voz se genera,
  y la cotiza y la pide producción.
- **Objetivo comercial (lo fijó el dueño el 2026-11-23):** entrar al Programa de socios de YouTube lo antes posible.
- **Público objetivo:** el que mide la API: mayoría hombres de 25 a 44 años, con cerca de un quinto de 13 a 17; EE. UU.
  primero, luego Filipinas e India; teléfono, y cerca de un tercio de las vistas en tableta y televisor.
- **Para qué es el video:** que quien se pregunta de qué tamaño es el universo vea la respuesta en vez de oír una lista de
  cifras, se quede hasta lo que nadie sabe, y reconozca a Tin y a Tan la próxima vez.
- **Emoción principal:** curiosidad en el arranque, asombro en el cruce del portal, vértigo tranquilo al final. La define
  el director creativo en el perfil emocional.
- **Plataforma y formato:** YouTube Shorts, 9:16, 1080×1920, 30 f/s, ≈ 30 s.
- **Personajes que salen:** `@tin`, `@tan` y `@duda` (el rival; sin nombre en pantalla).
- **Qué NO se copia ni se muestra:** imágenes de agencias espaciales, fotografías de telescopios, logotipos ni música ajena;
  el portal no copia el de ninguna obra (ni forma, ni color, ni sonido).
- **Generador de video:** ninguno (código). Voz: Kevin (Tin) y Zelda (Tan), aceleradas un 10 % en edición.
- **Presupuesto máximo:** el de la voz (los shorts 3, 4 y 5 costaron o se estimaron entre ≈ 2,6 y ≈ 3,7 créditos). Ninguna
  generación sin el sí del dueño con el número a la vista.
- **Idioma:** voz en inglés; subtítulos en español quemados en la imagen. No se sube ninguna pista `.srt` a YouTube.
- **Aprendizaje que aplicamos:** ver «Estadísticas en que se basa».

## Estadísticas en que se basa

Lectura por la API oficial de YouTube del 2026-12-04, 23:49 (-06:00), hecha por el Generador con
`herramientas/leer_studio_api.py`; lectura pública del mismo día, 23:00; y lecturas de Studio del 2026-11-26. Las cifras
están en `video-studio/estadisticas/datos/` (`2026-12-04_2349_api_en.md` y los demás), que no se sube. Es la primera
lectura con un video del formato de acción (el short 4, a una semana de publicado). Un video no decide: son señales.

| Qué dicen | Qué se hace en este video |
|---|---|
| El short 4 (acción) tuvo mejor proporción de vistas interesadas que el short 2 (cuenta): algo más de la mitad frente a algo menos | Se mantiene el arranque: pregunta de Tan y rival en los primeros dos segundos |
| Pero retiene peor: al final llega cerca de un tercio de la audiencia, frente a casi la mitad en el short 2, y su porcentaje medio visto es unos diez puntos menor | El video se construye para que haya una razón nueva para seguir cada pocos segundos: un cruce de portal, un cambio de técnica y un final abierto. Es lo que pidió el dueño el 2026-12-04 |
| La curva del short 4 tiene un escalón de caída hacia la mitad, donde va el pedido de suscripción con voz | El pedido de suscripción se acorta (un segundo como máximo) y se pega a un pico, justo después del cruce; nunca en un respiro |
| Ese mismo video trajo los primeros suscriptores del canal | El pedido con voz no se quita: se mueve |
| El short 4 recibió bastante más tráfico de búsqueda que los demás, casi todo por la pregunta de su gancho | El gancho usa la pregunta tal como se escribe |
| El feed reparte cada Short un solo día y después casi nada | Todo se juega en la primera tanda de reparto: los dos primeros segundos y la retención |
| Ningún comentario y ningún compartido en todo el canal | El final abierto deja una pregunta que se puede contestar en comentarios; no se pide con voz |
| El short 4 se repartió mucho menos en EE. UU. que el short 2 | No se sabe la causa (hora o tema). Se anota para producción y el Manager: revisar la hora de publicación |

**Demanda medida** (Google Trends «Explorar», búsqueda de YouTube, EE. UU.; lecturas del Generador del 2026-11-26 y del
2026-12-04, 22:06; valores relativos, ninguno es volumen absoluto):

- «how big is the universe» es la única pregunta completa de las medidas que se busca todas las semanas del año, y es la
  primera sugerencia de «how big is » en el autocompletado de YouTube.
- «the universe» se mantiene estable todo el último mes, mientras «gta 6 pc» cae a menos de la mitad de su pico. El tema no
  depende de una fecha: no pierde valor si la publicación se mueve unos días.
- Es el tema de menor demanda de los cinco estables medidos (iphone, ps5, marvel, xbox, universe), y hoy GTA 6 los supera
  a todos. Se elige por la combinación, no por ser el más buscado.
- **Puntuación del Motor** (`comercial/2026-11-27_puntuacion_de_nichos_tanda_01.md`): 80 como Short y 85 como video largo.
- **Potencial de pago del nicho** (`comercial/2026-11-27_potencial_de_pago_por_nicho.md`): ciencia y educación, nivel alto.
  En Shorts el nicho casi no cambia el ingreso; pesa en qué suscriptores junta el canal y en el video largo.

## Tema y pregunta validada

| Renglón | Valor | Fuente y fecha |
|---|---|---|
| Tema y por qué ahora | Tema estable todo el año; primer tema del canal fuera de los videojuegos y de nicho de pago alto | Trends, 12 meses y 30 días; Generador |
| La pregunta, tal como se escribe | **«how big is the universe»**, primera sugerencia de su inicio en YouTube en EE. UU., Filipinas e India | Autocompletado; Motor, 2026-11-26, 23:34 |
| Preguntas secundarias | por qué mide más de lo que su edad dejaría recorrer a la luz; cuántas galaxias hay; si se acaba | Hechos, secciones 4 a 6 |
| Consultas descartadas | «the universe» como término recoge series y canciones con ese nombre: no se usa como frase | Trends, consultas relacionadas, 2026-11-26 |
| Hechos | Tabla de abajo | `comercial/2026-11-27_hechos_short6_how_big_is_the_universe.md` |
| Fecha límite | Ninguna por el tema. En calendario: 2026-12-06, que ya no es realista (ver «Calendario») | calendario de publicación |
| Riesgos | Cifras de un modelo, no medidas directas; un final abierto mal dicho puede sonar a misterio inventado; el portal puede parecerse al de obras ajenas | filtro de políticas, abajo |

### Forma: documental abierto, una sola cifra (A15 y A16)

**La cifra del video (única dicha y escrita): «93 billion light-years»**, el diámetro del universo observable; en voz,
«about ninety-three billion light-years». Ninguna otra cifra aparece en pantalla ni se dice con número.

| Tramo | Qué se cuenta | Cómo se cuenta | Hecho y fuente | Qué NO se afirma |
|---|---|---|---|---|
| 1. Pregunta | De qué tamaño es el universo | Tan pregunta; el rival aparece; el telescopio del short 5 está ahí | — | — |
| 2. Lo que se alcanza a ver | Hay un borde de lo que nos puede llegar | Tin mira por el telescopio; al enfocar, se abre el portal y cruzan | El universo **observable** es una esfera centrada en quien mira | Que sea el tamaño del universo |
| 3. La cifra | Cuánto mide lo observable | Al otro lado, con otra técnica: una esfera que se dibuja alrededor de ellos y la cifra, una sola vez | ≈ 93 mil millones de años luz de diámetro (NRAO; revista Astronomy; dos fuentes independientes) | Que sea una medida directa: es una estimación del modelo estándar |
| 4. La paradoja, sin números | Es más grande de lo que la luz habría recorrido | Una hoja cuadriculada que se estira bajo sus pies mientras un punto de luz avanza: el suelo crece más rápido que el paso | El espacio se expandió mientras la luz viajaba (NRAO; Astronomy) | Que algo viaje más rápido que la luz; la edad en cifras |
| 5. Lo que hay dentro, sin números | Está lleno de galaxias | Cada punto que salta en un choque resulta ser una galaxia entera al acercarse la cámara | Hay muchísimas más galaxias de las que se contaban antes (NASA, comunicado de Hubble; NPR) | Una cantidad |
| 6. Final abierto | Más allá del borde nadie sabe | El rival no se borra: sale por el borde de la esfera hacia el papel en blanco. Queda un asterisco | El tamaño total no se conoce; puede ser infinito o muy grande y finito (Astronomy; Popular Science) | Ninguna hipótesis propia: solo «nobody knows» |

**Gancho:** la pregunta tal cual, «How big is the universe?», dicha por Tan antes del segundo 2. La primera respuesta
(«we can only measure the part we can see») entra antes del segundo 5.

**Lo que puede cambiar antes de publicar:** nada. Las cifras no cambian en semanas.

## Filtro de políticas de YouTube (F1 a F13)

| # | Resultado | Nota |
|---|---|---|
| F1, F2, F4, F5 | Pasa | Violencia de dibujo; armas de tinta; sin sangre |
| F3 | Pasa con condición | Tema de ciencia con dibujos: el video va «no creado para niños» y ni el título ni las etiquetas apuntan a niños |
| F6 | Pasa | Tema, forma, técnica y entorno nuevos; es el video más distinto del canal hasta hoy |
| F7, F12 | Pasa | Todo propio; ninguna imagen de agencias ni de telescopios |
| F8 | **Pasa con condición** | El final abierto dice «nobody knows» y nada más: no se insinúa ninguna teoría. Lo que es estimación se dice como estimación |
| F9 | **Pasa con condición** | El título promete «la parte que nadie puede medir» y el video la entrega en el tramo 6 |
| F10 | Pasa | No se nombra a ninguna persona; las instituciones solo como fuente en la descripción |
| F11, F13 | Pasa | Como en los videos anteriores |

Pendiente: releer F8 y F9 sobre el guion final (comercial).

## Estrategia

- **A qué acerca:** vistas calificadas de Shorts y suscriptores de un nicho que paga mejor en video largo.
- **Lo que se prueba:** la forma nueva completa (A15 a A18). Por decisión del dueño cambian varias cosas a la vez, así que
  **este video no puede decir cuál de ellas funcionó**: dice si el conjunto retiene más que el short 4. Se anota.
- **Contra qué se compara:** el short 4 y el short 5 (si ya está público), a la misma edad del video.
- **Lo confirma «a prueba»:** llega al final más de un tercio de la audiencia (el short 4 llega con cerca de un tercio);
  el porcentaje medio visto sube frente al short 4; no hay escalón de caída en el fotograma del cruce del portal ni en el
  del pedido de suscripción; la fila «SHORTS» presente en el tráfico; ningún aviso.
- **Lo descarta:** retención final igual o menor que la del short 4, o un escalón de caída en el cruce.
- **Lugar en la tanda:** H03, «primer adelanto pagado»: el objeto que cayó en el short 5 importa aquí.

## Universo

- **Hoja y paleta de partida:** hoja **Noche**, paleta B, por ser un tema de espacio. Es la segunda seguida con esa hoja
  (el tope es tres). La confirma el director de fotografía.
- **Entorno de partida:** nuevo, con altura, como pide el plan: **la azotea de un edificio de cartón, de noche**, con un
  tanque de agua, una antena, una escalera de mano y el borde de la cornisa. Se rompen la antena, el tanque y la cornisa.
- **El portal (A17; primera vez):** se abre cuando Tin enfoca el telescopio. Es de otras dimensiones, de diseño propio: lo
  define el director de fotografía (forma, color dentro de la paleta, cómo se abre) con el límite de 3 destellos por
  segundo y nunca blanco puro a pantalla completa. Tin, Tan y el rival lo cruzan una vez, hacia el segundo 8 a 10, y no
  vuelven: el video termina del otro lado.
- **Técnica del otro lado: plano técnico** (cuadrícula, cotas y línea fina sobre azul). Es la única técnica nueva de este
  video. Tin, Tan y el rival conservan rasgos y colores; cambia el trazo.
- **Conexión que cobra** (filas del registro de pistas, privado): P-006, **el telescopio de cartón** está desde el primer
  cuadro y es lo que abre el portal (único pago activo); P-004, la pestaña con **dos marcas**; P-005, el rival **entra
  trepando por el borde izquierdo**; P-007, la `torre_de_pc_rota` del short 5, quieta en un extremo.
- **Conexión que siembra:** P-008, cae **un paraguas** (comodín para el short 7), después del cruce y lejos de la cifra;
  P-009, el rival **sale como humo**: aquí, hacia el papel en blanco de fuera de la esfera; la tercera marca de la pestaña,
  que es **un asterisco** porque el tamaño total no se sabe; una pieza de la azotea queda rota con nombre propio
  (propuesta: `antena_rota`).
- **Ajuste del repertorio que aplica (regla de adaptación):** (1) los pagos dependen del short 5, que todavía no está
  público: se mantienen tal cual, porque son piezas del decorado que no piden haber visto nada; (2) el plan de tanda decía
  «un mecanismo nuevo por video» y aquí el mecanismo nuevo es el portal: la caída del paraguas ya no es nueva (se estrena
  en el short 5); si producción ve que dos eventos activos más el portal son demasiado, el paraguas pasa a estar quieto
  desde el cruce y se anota.
- **Control «se entiende solo»:** quien no haya visto ningún otro video tiene que entender pregunta, respuesta y final.

## Piezas: qué existe y qué hay que construir

| Pieza | Estado | Quién | ¿Bloquea? |
|---|---|---|---|
| Tin, Tan y el rival en cartón armado; paleta B; locomoción, cámara por planos, jugadas | Existen (shorts 4 y 5) | — | — |
| Telescopio de cartón, `torre_de_pc_rota`, pestaña con marcas, caída de objeto | Los construye el short 5 | Producción | Dependen de que el short 5 esté construido |
| Entorno «azotea de cartón» con piezas que se rompen | **No existe** | Producción | No |
| **El portal** | **No existe** | Director de fotografía lo define; producción lo construye | No el paquete; sí la producción |
| **Técnica «plano técnico»**: mundo en cuadrícula con cotas, esfera que se dibuja, hoja que se estira | **No existe** | Producción | No el paquete; sí la producción |
| **Hojas de Tin, Tan y el rival en plano técnico** | Hay una prueba sin aprobar de Tin y Tan («plano azul», Creador de personajes, 2026-12-04); del rival no hay | Creador de personajes; las aprueba el dueño | **Sí bloquea producir el tramo del otro lado**: ningún prompt puede pedir una hoja sin aprobar |
| Entrada del rival trepando por el borde y salida como humo | **No existen** | Animación y producción | No |
| Comodín «paraguas» y su versión rota | **No existe** | Producción | No |
| Voz | Por generar, una vez | Producción, con el sí del dueño | — |

## Requisitos del formato (se marcan antes de presentar la prueba)

A1 a A14, como en los shorts 4 y 5, más: **A15** una sola cifra en pantalla y en voz · **A16** forma de documental abierto
(el short 4 fue definición por capas y el 5, línea de tiempo: no se repite) · **A17** un cruce de portal con cambio de
técnica y su fotograma · **A18** cada tramo con su idea visual. Más lo fijo: firma del lápiz bumerán, subtítulos en español
quemados, cada dato con su fuente. Y lo aprendido: nadie corre en el sitio, nadie queda clavado, el rival no tapa caras.

## Calendario

El calendario tiene este video el 2026-12-06. No es realista: el paquete se cierra el 2026-12-05, el short 5 todavía no
está público y este video pide dos piezas grandes nuevas (el portal y la técnica) y hojas por aprobar. El tema es estable y
no pierde valor por moverse. La fecha nueva la proponen producción y el Manager de redes, y la decide el dueño.

## Decisiones del equipo (se informan al dueño; no se le preguntan)

| Decisión | Porqué |
|---|---|
| La única cifra es el diámetro de lo observable | Es la respuesta directa a la pregunta que se busca; la edad y el número de galaxias se muestran sin número |
| Un solo cruce de portal y una sola técnica nueva | Cada técnica es construcción nueva; con una se puede leer el resultado y producción puede hacerla |
| El video termina del otro lado, sin volver | El final abierto pide no cerrar el círculo; y ahorra un segundo cruce |
| Técnica del otro lado: **plano azul**, elegida entre los once estilos disponibles el 2026-12-05 (dueño: «con base en el tema del video y nicho elegí el tipo de animación») | **Por el tema:** el video trata de lo que se puede medir y de dónde se acaba la medida; un plano dibuja exactamente eso, con cotas, y el papel sin dibujar de fuera del plano es el final abierto. **Por el nicho** (ciencia y educación): es el aspecto de «cómo funciona», el que pide un público que viene a que le expliquen. **Por producción:** es el mismo dibujo con otra línea, cabe en el esqueleto del motor y conserva los colores de Tin y Tan. |
| Descartados para este video | Neón y synthwave: lo más parecido a «espacio», pero es oscuro sobre oscuro frente a la azotea de noche (el cruce casi no se vería), su color es luz y no los tonos de la paleta, y suma riesgo de destellos con el portal. Collage editorial: es la reserva si el plano azul no se distingue lo bastante del lado A; encaja mejor con noticias y comparaciones de productos. Papel recortado: mejor para comparar tamaños de objetos. Plastilina: tono de humor. Bloque e isométrico: no caben en el esqueleto del motor. Las 24 luces cambian la luz, no la técnica. |
| El pedido de suscripción se acorta y se pega al cruce | La curva del short 4 cae donde iba el pedido; aun así ese video trajo los primeros suscriptores |
| La marca final es un asterisco | El tamaño total no se sabe |

**Decisiones del director creativo (2026-12-05; detalle en `02_prompt/direccion.md`, sección 10).** No cambian nada de lo
ya decidido arriba.

| Decisión | Porqué |
|---|---|
| Emoción dominante: asombro, con vértigo tranquilo al final (no tensión) | El tema es de escala; el short 5 fue tensión; el plano que lo produce es el alejamiento final |
| En el gancho Tin responde con un límite («We can only measure the part we can see.»), no con el dato | Abre una segunda pregunta antes de pagar la primera; la cifra llega en ≈ 12 s |
| La cifra no va en la portada ni en el título | Con una sola cifra, es el pago del video: si está en el fotograma 0 no queda qué esperar |
| La voz dice «our best estimate» y la pantalla «model estimate» | El archivo de hechos pide que no suene a medida directa |
| El pedido de suscripción («Subscribe: facts, checked.», ≈ 0,9 s) va en f290–f317: después del cruce (f270, ≈ 9,0 s) y antes de la cifra | La curva del short 4 cae donde iba el pedido; aquí cae con la pregunta todavía abierta y mientras se dibuja la esfera. Costo: el cruce y el pedido quedan a ≈ 0,5 s y este video no podrá separar sus efectos en la curva |
| Las cotas del plano técnico van vacías; solo la del diámetro lleva número | Vuelve A15 una imagen y evita cifras de adorno en una técnica que las pide |
| El arma del video es un compás de tinta que dibuja la esfera | Mide en vez de pegar; no repite bastón, mazo ni regla; la cifra sale de un instrumento |
| La paradoja se cuenta con cuadros que se ensanchan (no se añaden) y nada adelanta al punto de luz | Es lo que dicen las fuentes y lo que el archivo de hechos prohíbe insinuar |
| Fuera de la esfera no se dibuja nada y la última cota no tiene segundo extremo, con «?» | «Nobody knows» y nada más (F8): papel sin dibujar no es una teoría |
| El rival no baja de tamaño con la última línea y sale por su cuenta | «Nadie sabe» no es un dato que lo venza |
| Tin y Tan cruzan por decisión (mirada y asentimiento), no arrastrados | Persiguen la pregunta; arrastrados, el portal parecería una amenaza |
| Ocho contactos en todo el video (tres son fallos del rival) y ≈ 653 f de voz en 900 | El dueño pidió reforzar con animación; el video se sostiene por imagen y se siente distinto de los shorts 4 y 5 |
| El paraguas cae en ≈ 19,0 s (f570–f583), casi el mismo segundo que el objeto del short 5 | Permite comparar los dos videos en ese punto de la curva; queda a 153 f de la cifra dicha |
| Texto de portada: «The Universe: How Big?» / «Facts, Checked» | Cuatro palabras y el lema; la pregunta tal como se busca va en la voz |

**Pendientes que abrió la dirección** (no son decisiones): la firma del lápiz al cerrar en plano técnico choca con su
especificación («sin cuadrículas», mismo fondo y mismas caras en el empalme) y pide una solicitud de cambio con el sí del
dueño; el pago activo del telescopio cae en los segundos 5 a 10 y lo revisa continuidad; la ficha del rival no recoge
todavía la salida como humo.

## Decisiones cerradas con investigación (el dueño no elige: regla del 2026-12-05)

| Qué | Decisión | Qué la decide | Qué la cambiaría |
|---|---|---|---|
| Color del rival en el lado B (collage) | **El fucsia de siempre, `#FF2BD6`, con contorno de tinta `#141B33` de 4 px** | Canon: el rival toma el color de la hoja en que está (biblia, 2.2) y el lado B sigue siendo la hoja Noche, cuyo color fijó el dueño el 2026-11-27; cruzar el portal cambia la técnica, no la hoja. Accesibilidad: el criterio de contraste de elementos gráficos (WCAG 2.1, 1.4.11) pide 3:1 contra el color contiguo, y con el contorno el color contiguo es la tinta (≈ 5:1, cálculo del Generador a repetir con `revisar_color.py`) | Que en la prueba en teléfono el rival no se distinga del papel: entonces pasa el magenta `#C4147F` que propuso fotografía, por solicitud de cambio |
| Cómo sale el rival | **Como dice su ficha: se borra empezando por la cabeza, y lo último de su trazo sale como humo** hacia el papel sin dibujar; deja resto (el asterisco) | Canon: ficha de `@duda` (versión 2, cerrada el 2026-12-04) y biblia 2.2 («sale por donde entra»; «lo que sale es lo último del trazo»). La identidad de un personaje no se cambia sin una razón medida, y no hay ninguna | Un dato de retención que muestre una caída en ese fotograma |
| Entrega del paquete | Se entrega a producción sin pedir aprobación | Regla del dueño del 2026-12-05; el método 1, paso G9, pasa a «informar» | — |
| Declaración de contenido sintético al subir | La que fija el método de metadatos del Manager de redes (quien publica) | La política de YouTube leída por el comercial exime de declarar la animación no realista; el método del Manager ya está aprobado | Un cambio de la política |

## Decisiones del dueño sobre este video

| Decisión | Textual | Fecha |
|---|---|---|
| La firma del lápiz cierra en la variante **«sin retorno»** (`FIRMA_LAPIZ_BUMERAN.md`, 4.2): Tan lanza el lápiz, sale del cuadro y el video no hace bucle. La especificación de la firma no cambia | «Sí, sin retorno» | 2026-12-05 |
| El otro lado del portal va en el estilo **collage** (catálogo `ESTILOS_DE_DIBUJO.md`), no en plano azul. El plano azul que había elegido el Generador no estaba entre los cinco estilos que le gustan al dueño; pasa a ser la reserva. Donde este brief dice «plano técnico» o «plano azul», léase collage sobre papel claro cuadriculado: se conservan cotas, compás y la hoja que se estira | «Cambia a collage» | 2026-12-05 |
| El rival sigue en **fucsia** `#FF2BD6` sobre el papel claro, con fundamento medido (`02_prompt/evaluacion_rival_lado_b.md`) | «Prefiero fucsia, pero basado en estadísticas o psicología» | 2026-12-05 |

## Lo que necesita el sí del dueño

1. El paquete de prompt completo, cuando esté.
2. Las hojas de Tin, Tan y el rival en plano técnico (las presenta el Creador de personajes).
3. La fecha nueva de publicación.
4. Los créditos de la voz, con la cotización (lo pide producción).
