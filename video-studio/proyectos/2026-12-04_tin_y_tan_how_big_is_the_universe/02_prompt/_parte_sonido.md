## 5. Sonido — disenador-de-sonido

> **Pedido del director creativo (resumen):** dos mundos sonoros (cartón/noche/fuego frente a otro material); portal
> propio, con subida antes de f264 y nada estridente; silencio antes de la cifra y del remate; el pedido de suscripción
> (f290–f317) sin tapar ni subrayar; lista de golpes para los ocho contactos y los demás eventos; `papel_rasga` y la caída
> del paraguas, bajos; música sin melodía reconocible; marcar lo que necesita la escucha de una persona.

> Escrita el 2026-12-05 por el diseñador de sonido sobre `00_brief.md`, `perfil_emocional.md`, `cambios/2026-12-04_menos_numeros_mas_narrativa_y_tecnicas.md`
> y las secciones 1, 2, 9 y 10 de esta dirección. Aquí solo se **diseña**: no se ha generado voz, música ni efectos, no hay
> cotización ni mezcla. **Nadie del equipo ha oído nada** (efectos, camas y música son sintéticos, por código): los valida
> el oído de una persona antes de publicar (5.10).
> **Los fotogramas son los del guion de 2.2 y 2.3 (voz estimada). Se ajustan a los de animación (sección 4) y a la voz
> real: cada sonido va atado a su K de animación, no a un número escrito aquí.** Regla de atado: el pico del golpe cae
> en **K −1**. Sellos de `manual/14`: (investigación), (oficio), (hipótesis del equipo); lo que no lleva sello es norma
> de partida, o sea (hipótesis del equipo).

### 5.1 Lo que se aprendió de los shorts 4 y 5 y se aplica aquí

| Defecto o lección (`revision_v3_sonido.md`, `revision_v4_sonido.md` del short 4; sección 5 del short 5) | Qué se hace aquí |
|---|---|
| Un mazazo a −9,5 dBFS cayó sobre la última sílaba de una frase y la perdió | **Ningún efecto pasa de −24 dBFS de pico mientras suena una palabra**; **y ninguno suena sobre la cifra ni a menos de 20 f de ella** (5.5). Los golpes de más de −12 dBFS solo caen donde no hay voz |
| `choque_pilar` bajo «GTA six» hizo oír una sílaba de más («it») | Todo efecto que caiga bajo una palabra va **sin transitorio entre 300 Hz y 4 kHz**: solo grave, con ataque ≥ 6 ms. Se comprueba con `revisar_voz.py` y con el oído |
| La línea de suscripción de Tan salió 3 a 5 dB por debajo de Tin; la voz de Tan llegó a +4,4 dBFS antes del limitador | La línea 5 (el pedido) se iguala al RMS activo de Tin (±2 dB) **comprimiendo**, no subiendo ganancia; pico de voz ≤ −1,5 dBFS antes del limitador |
| La cola de una explosión pisó el arranque de la voz siguiente | Toda cola que cruce el arranque de una línea se corta con fundido ≤ 80 ms y queda bajo −26 dBFS en K+2 |
| Sin pausa limpia antes de un golpe (5 f en vez de 6) | **6 f de pausa de música y de efectos antes de cada K** que caiga sin voz; si hay voz, ver 5.8 |
| Percusión a 120 (short 4) y tic de regla a 90 con latido cada 40 f (short 5) | **Aquí no hay pulso**: un bordón que respira y se va llenando (5.7) |
| Sonidos del objeto que cae: nada de campana ni barrido que suba | El paraguas cae sin tono definido, sin metal y bajo (5.6) |

### 5.2 Voz: texto final por personaje, para el generador

**Una generación por personaje** (regla del canal), modelo `seed_audio`, ajustes por defecto, como en la prueba del
2026-11-21 (`canales/nostalgia-tin-y-tan/voces.md`). Cada línea va **en su propio párrafo**, con su puntuación; las
palabras son **exactamente** las de 2.2, sin añadir ni cambiar nada. Se cortan en edición por las pausas **y se oye cada
corte**. Después `atempo=1.10` y −14 LUFS por personaje. **La voz es la misma en los dos lados: sin reverberación, sin
filtro y sin cambio de tono al cruzar** (A17: lo que cambia es el mundo, no quien habla).

**Tin = Kevin** (`f1373f24-3b96-433f-9a68-e595810ef608`). Trato: seco, de hechos; las frases bajan al final, ninguna
sube como pregunta; energía despierta, sin gritar; la línea 6 es la más pausada del video.

```text
We can only measure the part we can see.

Only as far as light has reached us.

Our best estimate: about ninety-three billion light-years.

No. Space stretched while the light was on its way.

Galaxies. Far more than we used to think.

Nobody knows how big the rest is.
```

**Tan = Zelda** (`b7aaea29-0c88-5925-90c0-8f66754cda53`). Trato: curiosa en las preguntas, simple en lo demás; las
cinco preguntas suben al final, **cada una un poco menos que la anterior** (la última, «And past what we can see?», sube
apenas y queda suspendida: es la que abre el final).

```text
How big is the universe?

How far can we see?

Subscribe: facts, checked.

Did light travel all that way?

And what's inside?

And past what we can see?
```

**Orden de los dos textos en el video** (para cortar): Tan 1 (f14), Tin 2 (f72), Tan 3 (f156), Tin 4 (f198), [cruce, sin voz],
Tan 5 (f290), Tin 6 (f322), Tan 7 (f426), Tin 8 (f482), [respiro, sin voz], Tan 9 (f604), Tin 10 (f646), Tan 11 (f740),
[silencio de voz], Tin 12 (f800).

Cambios de puntuación respecto de 2.2: **ninguno**. Las palabras y la puntuación son las del guion tal cual, para que
`revisar_voz.py` compare sin ruido.

**Entonación y pausas** (nota de dirección para producción; el generador recibe solo el texto de arriba, así que la
entonación se consigue con la puntuación y **se comprueba al oír**; si no sale, es regenerar esa línea, cotiza producción
y necesita el sí del dueño):

| Línea | Quién | Cómo suena | Pausa que debe tener |
|---|---|---|---|
| 1 «How big is the universe?» | Tan | Curiosa, clara, sin prisa; **sube en «universe»**; «big» con peso, que se entienda la pregunta tal como se busca | Termina limpia; Tin entra 10 f después |
| 2 «We can only measure the part we can see.» | Tin | Plana y tranquila; **«only» y «measure» marcadas**, baja en «see». No es una queja: es un límite dicho con calma | Sin respiración audible antes |
| 3 «How far can we see?» | Tan | Pregunta corta, sube en «see» | — |
| 4 «Only as far as light has reached us.» | Tin | Más lenta en «light has reached us»; baja y **cierra en f259**: lo que sigue (f260–f289) es silencio de voz | Corte limpio al final (nada de cola de respiración) |
| 5 «Subscribe: facts, checked.» | Tan | Amable, normal, **sin súplica, sin grito y sin subrayar**; dicha en movimiento, como un lema; los dos puntos son una micro-pausa de ≤ 3 f, no un silencio; «checked» cierra seco | Termina en f317; Tin entra en f322 |
| 6 «Our best estimate: about ninety-three billion light-years.» | Tin | **La más pausada del video**: «Our best estimate» como aviso de que es un cálculo (baja un poco); pausa de 6 a 8 f en los dos puntos; «about» ligero, **«ninety-three» y «billion» claros, uno por uno**; «light-years» cierra bajando | Pausa de los dos puntos (6 a 8 f); nada de sonido durante toda la línea |
| 7 «Did light travel all that way?» | Tan | Pregunta con asombro leve; sube en «way» | — |
| 8 «No. Space stretched while the light was on its way.» | Tin | «No.» **corto y seco, con punto**; pausa de 8 f; luego explicación tranquila, «stretched» alargada un poco (que la palabra se estire) | Pausa de 8 f entre «No.» y «Space» |
| 9 «And what's inside?» | Tan | Pregunta corta, ligera, curiosa | — |
| 10 «Galaxies. Far more than we used to think.» | Tin | «Galaxies.» solo, con pausa de 8 f y peso (es el momento de la imagen: f672); luego la segunda frase, tranquila; **baja en «think»** | Pausa de 8 f tras «Galaxies.» |
| 11 «And past what we can see?» | Tan | La pregunta más lenta y la que menos sube: **queda abierta**, sin rematar | Termina en f781 |
| 12 «Nobody knows how big the rest is.» | Tin | Tranquila, **sin dramatismo, sin susurro y sin suspenso**; «Nobody knows» con peso, el resto bajando; **no es una conclusión triste: es un dato** | Termina en f861; después, nada |

### 5.3 Riesgos de pronunciación y cómo escribirlos

| Palabra o frase | Riesgo | Cómo va escrita | Si sale mal (regenerar solo esa línea; cotiza producción) |
|---|---|---|---|
| **«about ninety-three billion light-years»** (línea 6; **es la única cifra**) | Que lea «ninety three» como «nine, three», que se coma «billion» o que diga «bil-yun» atropellado; que «light-years» salga «light years» con pausa rara; que se oiga «ninety-free»; **que suene atropellada: es la frase más importante** | `Our best estimate: about ninety-three billion light-years.` (con guion en «ninety-three» y «light-years») | 1.º `ninety three billion light years` (sin guiones); 2.º `Our best estimate. About ninety-three billion light-years.` (dos frases; la línea sigue siendo la misma al oído) |
| **«How big is the universe?»** (la pregunta inicial) | Que Zelda acentúe «is» o «the» en vez de «big» y «universe», o que la lea afirmando; que «universe» pierda la «s» final | `How big is the universe?` | `How big is the universe?` con la pregunta sola en su propia generación de prueba (≈ 0,2 créditos); no se cambia el texto |
| **«galaxies»** | Que diga «ga-LAX-eez» con la «x» débil, o «gal-ax-ees» con acento en la primera; con punto final suele salir plana | `Galaxies.` | `Galaxies,` (coma) o `Gal-ax-ies.`; el segundo es el último recurso |
| **«stretched»** | Que pierda el grupo «-tched» y diga «stre-ch» | `stretched` | — (se oye al verificar) |
| **«light-years»** (línea 6) | Pausa entre «light» y «years» | con guion | `light years` |
| **«Subscribe: facts, checked.»** | Que los dos puntos produzcan una pausa larga o un tono de lista; que «checked» pierda la «t» («check») | `Subscribe: facts, checked.` | `Subscribe, facts, checked.` (coma; **pide el sí del director creativo: toca la puntuación del guion, no las palabras**) |
| **«Nobody knows how big the rest is.»** | Que «knows how» se junte («noze-how»); que «rest is» suene «res-tiz»; que lea con dramatismo | `Nobody knows how big the rest is.` | — |
| **«And past what we can see?»** | Que suba tanto que parezca otra pregunta nueva, o que baje y suene a afirmación | `And past what we can see?` | — |
| **«universe», «measure»** | «Measure» como «may-sure»; sin riesgo grave | tal cual | — |
| **«what's», «Space stretched»** | Contracción `what's` bien; «Space stretched» puede pegarse («spacestretched») | apóstrofo recto `'`; punto tras «No.» separa | — |

Se compara la voz **palabra por palabra** con el guion con `revisar_voz.py` y, **además**, la oye una persona (el control 3
lo exige; en el short 4 el reconocedor inventó un «it» que solo el oído confirmó).

### 5.4 Voz: segundos y créditos (estimación para producción; **no es cotización**)

Cuenta sobre los fotogramas de 2.2 (que ya cuentan el 110 %): el modelo genera la voz **sin acelerar**, así que lo que
genera dura **×1,10** lo que dura en el video, más el aire entre líneas.

| Personaje | Líneas | Sílabas (cuenta de sonido) | Fotogramas de voz en el video (al 110 %) | Segundos en el video | **Segundos que genera el modelo** (×1,10 + aire de 0,3 s por línea) | ≈ créditos a 0,1 por segundo |
|---|---|---|---|---|---|---|
| Tin (Kevin) | 6 | 62 | 76 + 62 + 96 + 69 + 69 + 62 = 434 f | ≈ 14,5 s | **≈ 17 a 18 s** | ≈ 1,7 a 1,8 |
| Tan (Zelda) | 6 | 32 | 49 + 35 + 28 + 49 + 28 + 42 = 231 f | ≈ 7,7 s | **≈ 9 a 10 s** | ≈ 0,9 a 1,0 |
| **Total** | 12 | 94 | 665 f (el director creativo cuenta 653 con otro redondeo) | ≈ 22,2 s | **≈ 26 a 28 s** | **≈ 2,6 a 2,8** |

- Fuente de la tarifa: `video-studio/consumo.md` («unos 0,1 créditos por segundo de voz»). En la prueba de voces el
  precio dependió del largo del texto (2,2 créditos por 21,8 s de Tin; 0,8 por 12,5 s de Tan, o sea ≈ 0,06 a 0,10 por
  segundo). **El número real lo da la cotización de producción.** El short 5 costó ≈ 2,8 con una cuenta parecida.
- Una pieza de este video **no se regenera** si cuesta: con los riesgos de 5.3 lo que pasa más probable es la línea 6.
  Si producción quiere cubrir ese riesgo antes de generar todo: una **prueba de la línea 6 sola** de Tin (≈ 4 s,
  ≈ 0,4 créditos) cuesta casi lo mismo que regenerarla una vez. Recomendación: generar completo y regenerar solo esa
  línea si falla; lo decide el dueño.
- Si la voz real pide más tiempo, el orden de recortes es el de 2.2 (respiros de 4 f; línea 9 fuera de la voz; línea 3).
  Con la línea 9 y la línea 3 fuera se ahorran ≈ 1,3 s de voz de Tan (≈ 0,15 créditos). **Nunca** se recorta la línea 5.

### 5.5 Niveles objetivo

| Medida | Objetivo | Cómo se comprueba |
|---|---|---|
| Mezcla final | **−14 LUFS integrado (±1)** y pico real **≤ −1 dBTP** (apuntar a −1,5) | `postpro.py info` |
| Voz activa (cada línea, en la mezcla) | −12,5 a −13,5 dBFS RMS activo; Tan dentro de ±2 dB de Tin, **incluida la línea 5** | RMS de cada línea en la mezcla |
| Voz antes del limitador | Pico ≤ −1,5 dBFS; el limitador no actúa sobre la voz | pico por línea |
| Efectos **con voz encima** (no clave) | Pico **≤ −24 dBFS**, sin transitorio de 300 Hz a 4 kHz, ataque ≥ 6 ms; cola cortada antes de K+2 | pico por ventana de 100 ms |
| Efectos bajo **palabras clave** («measure», «ninety-three billion light-years», «No», «stretched», «Galaxies», «Nobody knows») | **Ningún efecto por encima de −34 dBFS**; si el oído duda, **ninguno** | escucha y medida |
| **La cifra** (palabras «about ninety-three billion light-years»: ≈ f356–f417 con voz estimada) | **Silencio total de efectos, camas y música desde f337 hasta f437**, o sea 20 f antes de «about» y 20 f después de «light-years» (regla del director creativo: nada encima ni a menos de 20 f); solo suena la voz. **Las ventanas se recalculan con la voz real: 20 f antes del primer fotograma de «about» y 20 f después del último de «light-years»** | medida por fotograma, −90 dBFS fuera de la voz |
| Efectos **sin voz** | Golpes de contacto −12 a −10 dBFS; el cruce hasta −10; nada por encima de −8 | por evento |
| Música | ≈ −32 LUFS a corto plazo en el lado A; **≈ −30 en el lado B** (más abierta); **≥ 14 dB bajo la voz**; agachada 6 dB más cada línea de voz (envolvente de 60 ms) | contra la voz |
| El pedido de suscripción (f290–f317) | **Nada por encima de la voz**: efectos a ≤ −38 dBFS, música a su mínimo (≥ 20 dB bajo la voz), **sin efecto propio** | escucha y medida |
| Silencio de música antes de la cifra | f318–f437 (5.7) | medida |
| Silencio antes del remate | f782–f799 **sin música** y con un solo sonido (el barrido blando de f789, 5.8) | medida |

**Regla central: ningún sonido tapa una palabra, y menos la cifra.** Si un golpe de animación se mueve y cae sobre una
palabra, **se mueve el sonido un fotograma o se acorta su cola**, o se pide a animación mover el K; nunca se sube la voz
ni se regenera.

### 5.6 Dos mundos sonoros y el portal (A17)

**Idea.** El cambio de técnica se oye antes de verse del todo: el lado A es un lugar **con cuerpo y con ruido** (cartón,
noche, fuego) y el lado B es un lugar **dibujado, que se oye hacerse** (lápiz, compás, papel, aire seco). Lo único que
suena igual en los dos lados es lo que no cambia en pantalla: **la voz** y **los sonidos de la firma**.

| | **Lado A (f0–f269) · azotea de cartón, de noche** | **Lado B (f270–f899) · plano técnico** |
|---|---|---|
| Materiales | Cartón corrugado, madera, tela de lona, fuego chico (`fuego_crepita`), viento | Lápiz sobre papel de dibujo, compás (bisagra y punta que gira), papel tenso, tinta, aire seco |
| Registro de los efectos | **Medio y grave** (60 Hz a 2,5 kHz); golpes huecos y sordos; sin brillo por encima de 5 kHz | **Fino y agudo** (1,5 kHz a 9 kHz) con un solo grave (los contactos, 70 a 250 Hz): trazos, clics, rasgados |
| Espacio (efectos y música; **la voz no cambia**) | Corto y cálido: sala de azotea, RT60 ≈ 0,3 s, nada de eco | **Amplio y frío**: hoja grande, RT60 ≈ 1,6 s con pre-retardo de 25 ms; la cola reverberante pasa filtro alto de 250 Hz y va a −20 dB bajo el seco, **y se corta donde hay voz** |
| Cama de fondo | `viento_noche`: ruido de 100 a 600 Hz, −46 dBFS, que respira cada 4 s; `fuego_crepita` desde f90, −44 | `aire_seco`: ruido de 2 a 9 kHz, −48 dBFS, casi inmóvil, **sin fuego y sin viento**; se corta del todo en la ventana de la cifra |
| Cómo suena un golpe | `golpe` (cartón) + restos que caen | un golpe de papel tenso (`linea_esfera`) y un «tic» de línea que se rompe; **los restos no caen: se quedan quietos** |
| Música (5.7) | Bordón cerrado y mate (filtro a 380 Hz), solo la quinta | El mismo bordón **abierto**: filtro a 6 kHz, ancho, y con armónicos que se van añadiendo |
| Lo que **no** cambia | La voz (misma pista, sin proceso), los sonidos de la firma, y el nivel general (−14 LUFS) | |

**Qué se evita, y por qué.** El portal de este video es de diseño propio. **No se hace ninguno de estos sonidos de
obras ajenas** (la lista es de familias de sonido, no de nombres de obras): (1) el «whoosh» que arranca con golpe de
chorro de agua y explosión de arranque, típico de los portales de ciencia ficción de tipo puerta estelar; (2) la
**chispa eléctrica y crepitar** de los portales de hechicería; (3) el «bwoop/pop» con caída de tono, de pistola de
portales; (4) el **«shimmer» de teclas o campanillas** que sube brillante, de los teletransportadores; (5) el zumbido
sinusoidal de sable o campo de fuerza; (6) los **graves de trompa tipo «BRAAM»** de tráiler, y cualquier coro. El
portal de aquí **no tiene tono brillante, no tiene chispa, no tiene golpe de arranque y no tiene bajo de tráiler**:
suena a **papel grande que se tensa y a un lápiz dando vueltas, cada vez más rápido, en un compás**, que es lo que el
video dibuja a continuación.

**El portal, por fotogramas** (voz de Tin en f198–f259; **sin voz f260–f289**):

| f | Qué pasa en imagen | Sonido | Pico | Nota |
|---|---|---|---|---|
| 204–215 | Tin enfoca el telescopio (gira el anillo) | **`enfoque_clics`**: cuatro «tic-tic» de anillo de cartón que gira (cada 3 f), el último, más lento, **en foco** en f215 | **−32** (hay voz) | Caen **entre palabras** de la línea 4 («Only as far as light has reached us»): se miden con la voz real; si un clic cae sobre una sílaba, se corre ±2 f |
| 216–239 | Subjetivo por el ocular: círculo con cielo; el círculo se mueve con Tin; la mano del rival entra | **`ocular_aire`**: todo el sonido del lado A se **encierra** (filtro paso bajo a 900 Hz y 6 dB menos) y suena un tubo hueco: resonancia de 120 a 300 Hz, −36 dBFS, y un roce de tubo cuando el círculo se mueve (f224, f232); la mano que entra, un roce grave (f236) | −32 | El oído lee «estoy mirando por dentro de algo»; la voz sigue igual |
| 240–259 | **El portal se abre** delante del objetivo | **`portal_inhala`**: un soplo de papel grande que se tensa; **solo grave** (40 a 180 Hz) que sube de −46 a −28 dBFS, más ruido de 100 a 220 Hz. **Ninguna energía por encima de 250 Hz** mientras suena la voz | **−28** (hay voz hasta f259) | Es la «subida antes de f264» que pidió el director creativo, **por debajo de la voz** para no tapar «reached us». La música sube a la vez (5.7) |
| 258–269 | **Tira hacia dentro** (implosión: fuego, humo, trozos) | `implosion` (existe), **sin voz desde f260**: el fuego y el viento del lado A se **succionan**: sus filtros se cierran hasta 200 Hz y su nivel baja a 0 en f269 | −14 | La voz termina en f259: aquí ya no hay nada que tapar |
| 260–269 | **Aro del portal** | **`portal_aro`**: un rasguño de lápiz en círculo, **cada vez más rápido** (1,5 a 6 vueltas por segundo), que pasa de un oído a otro con el giro; ruido de 1 a 6 kHz con envolvente creciente de −26 a −14 dBFS | −14 | Suena a compás girando, no a máquina. Es el eco anticipado de f296 (el compás de Tin) |
| 258–263 | El rival cae dentro | `silbido_caida` (existe) | −22 | Se queda tapado por el aro |
| **264–275 (cruce en f270)** | El aro pasa por la cámara | **`cruce_hoja`**: en f269 (K −1) un **pliego grande de papel que se tensa de golpe** (golpe de papel tenso de 70 a 180 Hz + soplo de aire de 1 a 5 kHz de 120 ms), **−10 dBFS**; a la vez **todo el lado A se corta en 2 f** (viento, fuego, música cerrada). En f270–f275 queda **solo la cola del soplo**, que se va hacia los lados | **−10** | **Este es el momento más fuerte del video** y cae en el único tramo sin voz y sin cifra. No es blanco: el interior del portal es azul, y suena a papel, no a luz |
| 270–289 | Se abre el lado B | La música se **abre** (filtro de 380 Hz a 6 kHz en 8 f); entra `aire_seco` en f272 | — | Ver 5.7 |
| 276–289 | **El mundo se traza**: el plano técnico se dibuja desde el punto donde caen | **`trazos_mundo`**: muchos trazos de lápiz finos, secos, uno tras otro (cuadrícula, cotas, horizonte), cada vez más densos; **los clics de instrumento** (regla y escuadra) marcan los trazos largos; con la reverberación de hoja grande | **−22** → −30 en f289 | **El mundo se oye dibujarse**: es la señal de A17 por el oído. Se corta limpio en f289 (Tan entra en f290) |
| 280–293 | Tin dibuja el compás | **`compas_traza`**: bisagra del compás que se abre (un «clic» fino de 2 kHz) y la punta que raya; ≤ −24 en f280–f289; **baja a −40 desde f290** | −24 → −40 | A partir de f290 hay voz: el compás se oye apenas |

**Después del portal.** El portal no vuelve a sonar. Su cola de reverberación termina en f288, **a −45 dBFS o menos**:
Tan dice «Subscribe: facts, checked.» sobre un lado B que ya está en calma.

**Sonidos nuevos del paraguas.** El objeto de la siembra (f566–f583) usa **`papel_rasga`** (definido en el short 5) y
**`caida_objeto`** (también del short 5) **con el cuerpo cambiado**: el short 5 hacía caer un telescopio de cartón; aquí cae
un paraguas, así que **dos golpes huecos de varilla de madera sin metal y un roce de tela** (descrito en 5.8). Sin tono
definido, sin campana, sin barrido que suba: **no debe sonar a dato ni a error**.

### 5.7 Música: bordón que respira y se llena, sin pulso, distinto de los shorts 4 y 5

- **Qué es.** No hay melodía, ni percusión, ni pulso audible. **Un solo elemento:** un **bordón en quinta** (La 1 y Mi 2:
  55 Hz y 82,4 Hz; tonalidad de La, sin tercera, o sea ni mayor ni menor), de timbre mate (triángulo con un poco de
  ruido, por código con `numpy`, **0 créditos**), con **una respiración lenta**: el nivel sube y baja 3 dB cada 240 f
  (8 s). Nada de acordes, nada de arpegio, nada de pasos que resuelvan: **nada que pueda parecerse a la música de una
  obra ajena**; ni coro, ni cuerdas de tráiler, ni «braam».
- **Por qué es distinta de los shorts 4 y 5** (política de contenido repetitivo; F6 del brief). El short 4 era un bombo a
  120; el short 5, un reloj a 90 con un latido. Los dos tenían **pulso**: eran música de espera o de baile. Este video
  **no espera nada y no empuja**: se **abre**. Tres videos seguidos con pulso se sentirían iguales; este se oye como un
  espacio.
- **Por qué esa emoción** (asombro; final abierto). El asombro pide «sonido que se abre» (cap. 01, fila «Asombro (wow)»,
  oficio): el lado A es el bordón **cerrado** (filtro a 380 Hz: se oye como una pared cercana), y al cruzar el filtro se
  abre hasta 6 kHz y el bordón se ensancha en estéreo. Después **se va llenando de armónicos sin acento y sin contarlos**:
  cada 90 f entra un parcial más (octava, quinta alta, novena…), muy bajo, que se queda; es la versión sonora de la
  esfera que se llena y de las galaxias que no se numeran. **El final no se resuelve:** el bordón se queda en la quinta
  (sin tónica que cierre, sin cadencia) y se apaga. «Nadie sabe» no tiene un acorde final. Es una pregunta, no un remate
  (R34 y R48, investigación: el final pesa; R39, oficio: el silencio agranda el pico).
- **Cambia de carácter al cruzar: sí, en una sola cosa** (el director creativo preguntó): de cerrado a abierto. No
  cambia de nota ni de timbre base.
- **Dónde hay silencio** (la música calla del todo; se mide):

| f | Qué suena | Nivel (corto plazo) |
|---|---|---|
| 0–29 | Nada de música (la firma, con sus sonidos de siempre) | — |
| 30–203 | **Bordón cerrado** (filtro 380 Hz) que entra en fundido de 20 f en f30 (el rival trepa). Se agacha 8 dB durante 8 f en cada contacto (K −6 a K +2), **no hay golpe de música** | ≈ −32 LUFS |
| 204–269 | **Subida:** el filtro se abre despacio de 380 a 900 Hz y un segundo bordón sube de Mi 2 a La 3 en 60 f (**es la única cosa que sube en todo el video**; desde f240 se funde con `portal_inhala`) | de −32 a −28 |
| 269–270 | Se corta en 2 f | silencio de 2 f |
| 270–289 | **Se abre:** el filtro llega a 6 kHz en 8 f; bordón ancho; **sin voz** | ≈ −30 LUFS (el nivel más alto de la música) |
| 290–317 | Pedido: el bordón baja a su mínimo (**≥ 20 dB bajo la voz**), solo la quinta | ≈ −42 LUFS |
| **318–437** | **Silencio de música total** (es 20 f antes y 20 f después de la cifra: 5.5). **Sin cama, sin efectos**, solo la voz | −∞ |
| 438–555 | Vuelve el bordón en fundido de 12 f; entran los parciales (uno cada 90 f); bajo cada línea de voz, 6 dB menos | ≈ −31 LUFS |
| 556–599 | **Respiro:** el bordón en su nivel más bajo, sin parciales nuevos; que el paraguas se oiga sin competir | ≈ −38 LUFS |
| 600–735 | Los parciales siguen entrando; **cada galaxia que aparece (f690–f730) no añade música**, solo el efecto | ≈ −30 LUFS |
| 736–781 | El bordón baja poco a poco (de −32 a −40) mientras Tan pregunta; los parciales ya no entran | ≈ −36 LUFS |
| **782–799** | **Silencio de música total (18 f)** antes del remate | −∞ |
| 800–861 | **Solo la quinta**, estable, sin parciales, sin subida, **muy baja** (≥ 20 dB bajo la voz). Ni suspenso ni música de espera en la última línea | ≈ −42 LUFS |
| 862–875 | La quinta se apaga en fundido de 14 f | → −∞ |
| 876–899 | **Nada de música.** La firma, con los sonidos de siempre, y el aire del lado B baja a cero | — |

- **Fuera de la música:** nada de sintetizador con notas que se reconozcan, ni bajo con notas, ni arpegio, ni loop
  grabado. **La música la pone el dueño salvo que pida generarla**; esto es el diseño por código, sin gasto.
- **Prompt para el generador de música solo si el dueño lo pide** (no se genera sin su sí y sin cotización):
  género ambiental minimalista, **bordón sin melodía**; sin tempo ni pulso (no usar BPM); tonalidad de La, solo la
  quinta La–Mi, sin tercera; instrumentos: bordón mate tipo triángulo o arco grave muy suave, sin percusión, sin coro,
  sin cuerdas de película; emoción: asombro contenido que se abre y termina sin resolver; estructura: 0:00 a 0:09
  bordón cerrado y mate que sube suave al final; 0:09 el timbre se abre de golpe y se ensancha, 0:10 a 0:14 casi
  nada; 0:14 a 0:26 el bordón se va llenando de armónicos muy bajos; 0:26 a 0:27 silencio; 0:27 a 0:29 la quinta sola
  que se apaga; duración 30 s; sin voz. **Riesgo:** un generador suele añadir acordes y un final que resuelve:
  probablemente habrá que descartar o editar; por eso se prefiere por código.

### 5.8 Lista de golpes: efecto por fotograma (voz y efectos, tal como se pegarán)

«K» es el de 2.3 y 2.4; **se ajusta a los K de la sección 4**. Pico en K −1 salvo que se diga. «Sin voz» y «voz» se
refieren a la voz estimada de 2.2; con la voz real se vuelve a medir. Toda cola que cruce el arranque de una línea de
Tin se corta con fundido ≤ 80 ms y queda bajo −26 dBFS en K+2.

| f | Qué pasa en imagen | Sonido | Pico | Voz que suena |
|---|---|---|---|---|
| 0–10 | **Firma:** el lápiz vuelve y Tan lo atrapa | Los de siempre: `firma_whoosh_regreso`, `firma_atrapada` en f10, `firma_chasquido` | de la firma | — |
| 14–62 | Tan pregunta | Sin efectos arriba de −26 | — | **Línea 1, Tan** |
| **30–45** | **El rival trepa por el borde izquierdo** | **`trepa_borde`** (nuevo): tres agarres de cartón en f31, f36, f41 (tup grave de 70 a 250 Hz, ataque ≥ 6 ms, **sin transitorio sobre 600 Hz**) y un roce muy bajo entre ellos; entra `viento_noche` y la música en f30 | **−26** | Línea 1 («is the universe?»): **aviso, un golpe grave bajo la palabra «universe» puede hacer oír una sílaba de más**; se mide con `revisar_voz.py` y se baja a −30 si hace falta |
| 46–69 | Crece a 1,5 veces | Resto de `trepa_borde`: un `roce_suelo` muy bajo (−34) y un grave que sube 3 dB hasta f69 | −30 | Línea 1 termina en f62 |
| 72–147 | Tin responde: «We can only measure the part we can see.» | Solo cama y música | — | **Línea 2, Tin** |
| **81–83** | El rival lanza el golpe y Tin esquiva | `silbido_corto` | −32 | Línea 2 |
| **83 (K −1; K = f84)** | **Contacto 1: el golpe falla y rompe la antena** | **`antena_rompe`** (nuevo): un chasquido de varilla de cartón, **solo de 80 a 450 Hz, ataque ≥ 6 ms**, y `chispas` bajas; **sin metal** | **−22** (hay voz) | **«only measure»**: hay voz encima. Es la dosis más baja que se oye (ver nota A) |
| 84–105 | Fuego pequeño | `fuego_enciende` (en f86, −32) y desde f90 `fuego_crepita` continuo, −44 | −44 | Línea 2 |
| **103 (K −1; K = f104)** | **Contacto 2: los dos empujan al rival contra el tanque** | `choque_madera_bajo` (cartón hueco, **paso bajo a 500 Hz**) + un cuerpo hueco de tanque abollado de 90 a 220 Hz | **−22** (hay voz) | Línea 2 («measure the part»): ver nota A |
| 106–147 | El rival se despega y carga | `roce_suelo` muy bajo (−34) | −34 | Línea 2 |
| 150–155 | Tan esquiva | `silbido` | −32 | — |
| **169 (K −1; K = f170)** | **Contacto 3: el rival falla y su puño parte la cornisa** | `choque_madera` (en banda baja) + `cajas_caen` bajo para los restos; **sin vidrio** | **−22** (hay voz) | **Línea 3, Tan (f156–f190)**: ver nota A |
| 186–203 | Tin corre hasta el telescopio | `roce_suelo` (pasos graves y sordos, uno por zancada; **cuenta los pasos que de verdad se vean**) | −34 | Línea 3 hasta f190 |
| 204–215 | Tin enfoca | `enfoque_clics` (5.6) | −32 | Línea 4 |
| 216–239 | Subjetivo por el ocular | `ocular_aire` (5.6) | −32 | Línea 4 |
| 240–269 | **Portal: apertura, tirón, cruce** | Tabla de 5.6 | hasta **−10** en f269 | Línea 4 hasta f259; **sin voz f260–f289** |
| 276–289 | Aterrizaje y mundo que se traza | `trazos_mundo` + `compas_traza` (5.6) | −22 → −30 | Sin voz |
| **290–317** | **Tan: «Subscribe: facts, checked.»** | **Ningún efecto propio.** Bajo la voz: `aire_seco` a −48 y `compas_traza` muriendo (−40); música a su mínimo (≥ 20 dB bajo la voz) | **≤ −38** | **Línea 5, Tan**: no se tapa, no se subraya |
| 296–336 | Tin clava el compás y gira | **`compas_gira`** (nuevo): un rasguño suave y continuo de punta sobre papel que da vueltas (ruido de 800 Hz a 2,5 kHz en giro de 1,2 vueltas por segundo, **sin tono**); **−38 hasta f317**, **−34 de f322 a f336**; se corta con fundido de 6 f en f336 | −38 / −34 | Líneas 5 y 6 |
| **317 (K −1; K = f318)** | **Contacto 4: la pata del compás barre al rival** | **`compas_barrido`** (nuevo): un barrido de aire con arrastre de papel, **un solo golpe de 120 a 300 Hz suave y una cola corta**, sin metal | **−24** | **Atención: la voz de Tan termina en f317, o sea en el mismo fotograma del contacto**: hay que dar **4 f de aire** (ver nota B) |
| **337–437** | **La esfera termina, la cota se traza (f344–f356), la casilla se llena (f358): «about ninety-three billion light-years»** | **Silencio total.** Ni cama, ni música, ni efectos: **solo la voz**. La cota, la casilla que se llena y la cifra que aparece **no suenan** (la imagen y la voz hacen el trabajo; el silencio es el efecto) | **−∞ (voz sola)** | **Línea 6, Tin (f322–f417)** |
| 438–445 | Vuelve el aire del lado B | `aire_seco` en fundido de 8 f; música vuelve | −48 | Línea 7 (Tan, f426–f474) |
| 440–445 | **Nace el punto de luz** en el borde de la esfera | **`punto_pasos`** (nuevo): un «tic» de punta de lápiz muy limpio, **sin tono** | **−36** (hay voz) | Línea 7 |
| 446–540 | El punto camina con paso parejo, dejando trazos | `punto_pasos`: **un tic cada 10 f, exactamente a 10 f, sin acelerar ni frenar**, −36; **nada lo adelanta ni lo sigue: ningún sonido pasa por encima de su ritmo** (A15/C8: nada va más rápido que la luz) | −36 | Líneas 7 y 8 |
| **470–540** | **Los cuadros de la cuadrícula se ensanchan** | **`suelo_estira`** (nuevo): el sonido de una hoja grande que se estira, **descendente y lento**: grave de 60 a 200 Hz que **baja** de tono (≈ −3 semitonos) más un crujido de papel de 400 Hz a 1,2 kHz muy bajo; **no sube nunca** (una subida sugiere velocidad); es la banda que más trabaja para la idea más difícil de leer, **y se oye aunque no se oiga la voz** | −34 (con voz) / −26 en f541–f555 | Línea 8 («stretched» en ≈ f497): **el nivel baja a −40 sobre la palabra «stretched»** |
| **519 (K −1; K = f520)** | **Contacto 5: el rival cae corto y rompe una línea de la cuadrícula** | **`linea_rota`** (nuevo): un «tic» seco de línea que se rompe + un golpe sordo de papel tenso de 70 a 200 Hz; **el sonido de un fallo, no de un golpe** | **−26** (hay voz) | **Línea 8**: sobre «light» o «was»: nota A |
| 544 | El punto llega a los pies de Tan | El último `punto_pasos` en f540; en f544 **nada** | — | Línea 8 acabó en f550 |
| 556–561 | Respiro: quietud | Solo `aire_seco` (−48) y el bordón al mínimo | — | Sin voz |
| **562–568** | **Rasgadura del papel** (de donde cae el objeto; 7 f) | **`papel_rasga`** (short 5; ≈ 7 f) **que termine en f568**; si animación mueve la rasgadura, se mueve | **−26** | Sin voz |
| **570–579** | **Cae el paraguas** (10 f) | **`caida_objeto` con el cuerpo del paraguas**: roce de tela que **baja** de tono; sin campana | −28 | Sin voz |
| **579 (impacto; K = f580)** | Impacto del mango | **Un golpe hueco de madera**: 90 → 60 Hz, ≈ 130 ms, **sin metal ni campana** | **−22** | Sin voz |
| 580–583 | Rebote | **Un segundo golpe más corto y más bajo** (−8 dB) en f583 y un roce de tela de ≈ 120 ms | −30 | Sin voz |
| 580–585 | Tan lo mira 6 f; no hay sonido | **Nadie reacciona con sonido**: ninguna entrada de música, ningún acento. Que el paraguas quede en el oído sin explicarse | — | Sin voz |
| 586–603 | Quieto | `aire_seco` solo | — | Línea 9 empieza en f604 |
| 604–631 | «And what's inside?» | Cama y música (-36) | — | **Línea 9, Tan** |
| **639 (K −1; K = f640)** | **Contacto 6: los dos golpean y el rival choca contra la línea de la esfera por dentro** | **`golpe`** (grave, de papel; **−12 dBFS**) + **`linea_esfera`** (nuevo): un golpe de membrana de papel tenso, 80 a 300 Hz, cola de 6 f (**hay 9 f de pausa de voz, f632–f645**) | **−12** | Pausa de voz (la línea 9 acaba en f631; Tin entra en f646) |
| **640–646** | **Saltan los puntos de tinta** | **`tinta_salpica`** (nuevo): ráfaga de 12 a 16 gotas de tinta que salen a la vez, «plic» de ruido (**sin tono definido**) que se reparten de lado a lado, −16 a −30 dBFS; **cola bajo −26 en f644** (K+4) | −16 | Pausa de voz |
| 647–667 | Los puntos quedan flotando | `punto_pasos` solo, un tic cada 18 f, **−38** | −38 | **Línea 10: «Galaxies.»** (f646–f667) |
| **668–680** | **La cámara se acerca a un punto y el punto es una galaxia** (f672) | **`galaxia_florece`** (nuevo): un soplo de aire de 150 Hz a 1,2 kHz que se abre de un punto a un círculo, **sin tono y sin campana**, +4 dB a lo largo de 10 f; **cae en la pausa de 8 f entre «Galaxies.» y «Far more»**; **−30** como máximo | **−30** | Línea 10 (pausa tras «Galaxies.») |
| 680–714 | Se acerca y se aleja | Cama, música y nada más | — | **Línea 10: «Far more than we used to think.»** |
| **690–730** | **Todos los puntos son espirales; siguen apareciendo** | **`galaxias_aparecen`** (nuevo): lluvia de pequeños soplos de la misma familia que `galaxia_florece`, **cada vez más densos** (de 1 cada 12 f a 1 cada 3 f), con un nivel creciente de **−44 a −30**; **no se cuentan y no se acentúan**; sin música que acompañe | −44 → −30 | Línea 10 hasta f714; luego sin voz |
| **723 (K −1; K = f724)** | **Contacto 7: patada que deja al rival junto al borde** | **`golpe_grave`** + `silbido_corto` en f721; **−12 dBFS**; cola corta y seca | **−12** | **Sin voz (f715–f739)**: 6 f de pausa de música (f717–f725) |
| 726–739 | El rival se queda junto al borde | **Silencio de efectos** (14 f) | — | Sin voz |
| 740–781 | Tan: «And past what we can see?» | Música baja (5.7); **la cámara se aleja** (f770–f799): `aire_seco` **baja de −48 a −60** poco a poco (**el espacio se hace más grande**: es el único cambio) | −48 | **Línea 11, Tan** |
| **782–799** | **Silencio de voz (18 f) y de música** | **Silencio.** El único sonido de todo el tramo: | — | — |
| **789 (K −1; K = f790)** | **Contacto 8: Tin barre con el compás; el rival no se borra** | **`compas_barrido` blando** (5.8, K318 con otros niveles): **un barrido de aire con arrastre de papel, sin golpe**, **−18 dBFS**, cola bajo −40 en f798 | **−18** | Sin voz; **Tin entra en f800 (10 f después)** |
| 800–861 | Tin: «Nobody knows how big the rest is.» | Cama y la quinta sola (≥ 20 dB bajo la voz) | — | **Línea 12, Tin** |
| **806–819** | **El rival sale como humo** hacia el papel sin dibujar | **`humo_sale`** (nuevo): **una exhalación grave que se aleja**: ruido de 60 a 220 Hz, **−34 dBFS**, que baja a −50 y pierde brillo; **no sube y no tiene eco**: suena a algo que **se va y no queda** | **−34** | Línea 12 («Nobody knows how»): **palabras clave**: ver nota D |
| **820–823** | **Asterisco y tercera marca de la pestaña** | **`asterisco_tic`** (existe; aquí **dos tics**, no seis; **−40**); **si no cabe en un hueco de la voz, se omite** | **−40** | Línea 12: nota D |
| 826–838 | La cota abierta con «?» sale del asterisco | `trazo_de_tinta` suave (existe), **−36**, una sola línea sin remate | −36 | Línea 12 |
| 856–866 | El compás se deshace en gotas y Tin pasa el lápiz a Tan | `gotas` (existe, tono bajado), **−40**, f860–f866; **ningún sonido de entrega del lápiz** | −40 | Línea 12 acaba en f861 |
| 862–875 | La voz terminó | La quinta se apaga (5.7) y el aire del lado B baja a cero | — | Sin voz |
| 870–899 | **Firma:** texto de portada; el lápiz se lanza | **Los de siempre, sin tocar:** `firma_chasquido` y `firma_whoosh_ida` en c −15 (f885). Nada de música | de la firma | — |

**Nota A: los ocho contactos (el primer tramo de tres está bajo voz).** K84, K104 y K170 caen **dentro de una línea de voz**
(líneas 2 y 3). Es el mismo riesgo del mazazo del short 4. Ni se sube la voz ni se regenera: **los tres golpes se
diseñan solo en grave** (paso bajo a 450 a 600 Hz, ataque ≥ 6 ms, pico de −22 dBFS). Siguen contando como «contacto» por la
imagen y por la caída del grave. **Antes de la prueba se pide al director de animación**: (1) que el K de f170 pase a
**f192–f196** (hueco de 7 f entre la línea 3 y la 4, f191–f197) o al menos fuera de «can we»; (2) que K84 y K104 se
alineen con las pausas naturales de la línea 2, que se miden con la voz real. Si no se mueven, **se hace lo de arriba**.
**Estos tres golpes necesitan la escucha de una persona** (5.10).

**Nota B (el compás y el pedido).** El contacto 4 (f318) y la voz de Tan (que termina en f317) **coinciden**; la línea 6
de Tin entra en f322, 4 f después. **Se pide a animación que el K pase a f322–f324** (aunque implique que el
barrido caiga un poco antes de «Our best estimate»). Si no se mueve, `compas_barrido` baja a −26 y su cola se corta en
f321. **El director creativo debe confirmar** si la línea 6 entra más tarde.

**Nota C (silencio de la cifra).** La ventana de silencio total (f337–f437) quita el sonido de **la cota que se traza
(f344–f356) y de la casilla que se llena (f358)**. Es intencional: la cifra no lleva sonido propio, el peso lo da la
voz. **Si la persona que escucha dice que el trazo mudo se siente como un error de render**, se prueba un único trazo
a −46 dBFS y **solo hasta f336**; no más tarde, nunca bajo «about».

**Nota D (la salida del rival y el asterisco bajo «Nobody knows how»).** `humo_sale` (f806–f819) y el asterisco
(f820–f823) caen sobre las primeras palabras de la línea 12 (la voz estimada va de f800 a f861; «Nobody knows» ≈
f800–f827). **Tienen la dosis más baja**: `humo_sale` solo grave (<250 Hz) a −34; el asterisco, a −40 y solo si cae
entre palabras. Si al oír «Nobody knows» se pierde algo, **se quitan los dos** (la imagen y el silencio de música
hacen el trabajo), no se baja la voz.

### 5.9 Sonidos: qué existe y qué hay que hacer por código

`motor_de_accion/catalogo.json` lista 27 sonidos y «percusión a 120 pulsos» (todos del short 4; nadie los ha oído);
`fuego_crepita`, `papel_rasga`, `caida_objeto` y los otros nueve que definió el short 5 **todavía no están en el
catálogo**: están descritos en la sección 5.6 de `proyectos/2026-11-26_tin_y_tan_gta_6_on_pc/02_prompt/direccion.md`
(**no se sabe si ya se programaron**: se confirma con producción). El código de los del short 4 está en
`proyectos/2026-11-26_tin_y_tan_what_is_gta_6/codigo/audio.py` y, más simple, en `motor_de_accion/sonidos/sonido.py`.

**Existen y se reutilizan:** `golpe`, `golpe_grave`, `silbido`, `silbido_corto`, `silbido_caida`, `choque_madera`,
`choque_madera_bajo`, `cajas_caen`, `roce_suelo`, `chispas`, `fuego_enciende`, `implosion`, `trazo_de_tinta`, `gotas`,
`asterisco_tic` y los de la firma (`firma_whoosh_regreso`, `firma_atrapada`, `firma_chasquido`, `firma_whoosh_ida`).
**Del short 5 (definidos; se reutilizan si ya se programaron):** `fuego_crepita`, `papel_rasga`, `caida_objeto`.
**No se usan:** `explosion`, `cola_explosion`, `mazo_golpe`, `baston_golpe`, `golpe_doble`, `estallido_final`,
`campanilla_caja` (tonal y amable: sonaría a aviso), `subida` (un barrido que sube sonaría a velocidad o a aviso), la
percusión a 120 y `tic_de_regla`/`latido` (los pulsos son de los shorts 4 y 5).

**Hay que hacerlos por código (nuevos; 0 créditos).** Todos con ruido filtrado y barridos de tono, **sin ningún tono puro
agudo** (que no suene a notificación) y sin metal. Se añaden a la tabla `SONIDOS` con su nivel:

| Nombre | Qué suena | Material | Duración | Intensidad (pico sin voz / con voz encima) |
|---|---|---|---|---|
| **`viento_noche`** (cama A) | Viento de azotea | Ruido de 100 a 600 Hz que respira cada 4 s | continuo f30–f269 | −46 / −46 |
| **`aire_seco`** (cama B) | Aire seco de papel grande | Ruido de 2 a 9 kHz casi inmóvil | f272–f336 y f438–f869 (se corta en f337–f437) | −48 / −48; baja a −60 en f770–f799 |
| **`trepa_borde`** | Tres agarres del rival que trepa | Golpes graves de cartón, 70 a 250 Hz, ataque ≥ 6 ms, y un roce | 16 f + 24 f de resto | −26 (hay voz) |
| **`antena_rompe`** | La antena de cartón que se parte | Varilla de cartón (chasquido de 80 a 450 Hz) + 3 `chispas` | 10 f | −22 (con voz) |
| **`enfoque_clics`** | Anillo de enfoque: cuatro clics | Cartón y plástico mate; clics de 1,5 a 3 kHz de 8 ms, **cada 3 f** | 12 f | −32 |
| **`ocular_aire`** | Dentro del tubo | Resonancia de 120 a 300 Hz + paso bajo de todo lo demás a 900 Hz | f216–f239 | −36 |
| **`portal_inhala`** | El papel grande que se tensa | Grave de 40 a 180 Hz + ruido de 100 a 220 Hz con rampa de −46 a −28 | 20 f (f240–f259) | −28 (con voz) |
| **`portal_aro`** | El lápiz que gira cada vez más rápido | Ruido de 1 a 6 kHz con envolvente circular que acelera de 1,5 a 6 vueltas por segundo, y paneo | 10 f (f260–f269) | −14 (sin voz) |
| **`cruce_hoja`** | El pliego que se tensa de golpe | Golpe de papel tenso de 70 a 180 Hz + soplo de 1 a 5 kHz de 120 ms con paneo hacia los lados | ≈ 12 f (f264–f275) | **−10** (sin voz) |
| **`trazos_mundo`** | El mundo se dibuja | 30 a 40 trazos de lápiz de ruido de 2 a 9 kHz con reverberación de hoja y 6 clics de instrumento | 14 f (f276–f289) | −22 → −30 |
| **`compas_traza`** | El compás que se dibuja | Bisagra (clic de 2 kHz, 6 ms) + punta que raya | 14 f | −24 → −40 |
| **`compas_gira`** | La punta que da vueltas | Ruido de 800 Hz a 2,5 kHz, giro de 1,2 vueltas por segundo | f296–f336 | −38 / −34 |
| **`compas_barrido`** | El barrido (K318 y K790) | Aire con arrastre de papel; golpe suave de 120 a 300 Hz opcional | 12 f | −24 (K318) / −18 (K790, sin golpe) |
| **`punto_pasos`** | Pasos del punto de luz | Un tic de punta de lápiz, 1,8 a 4 kHz, 8 ms, **sin tono** | un tic cada 10 f | −36 |
| **`suelo_estira`** | La hoja que se estira | Grave que **baja** 3 semitonos (60 a 200 Hz) + crujido de papel de 400 Hz a 1,2 kHz | 70 f (f470–f540) | −34 (con voz) / −26 sin ella |
| **`linea_rota`** | La línea de la cuadrícula que se rompe | Tic seco + golpe de papel tenso (70 a 200 Hz) | 10 f | −26 |
| **`linea_esfera`** | El golpe contra la línea de la esfera | Membrana de papel tenso de 80 a 300 Hz, cola de 6 f | 10 f | −12 |
| **`tinta_salpica`** | El estallido de puntos | 12 a 16 «plic» de ruido sin tono, repartidos en estéreo | 7 f (f640–f646) | −16 a −30 |
| **`galaxia_florece`** | Un punto que es una galaxia | Soplo de 150 Hz a 1,2 kHz que se abre | 12 f | −30 |
| **`galaxias_aparecen`** | Muchas, sin contarlas | Soplos pequeños de la misma familia, de 1 cada 12 f a 1 cada 3 f | f690–f730 | −44 → −30 |
| **`humo_sale`** | El rival se va | Exhalación grave de 60 a 220 Hz que se aleja | 14 f | −34 |
| **`bordon_musica`** | La música | Quinta La–Mi (55 y 82,4 Hz) de timbre mate; filtro a 380 Hz (A) y a 6 kHz (B); respiración de 3 dB cada 240 f; parciales cada 90 f | Mapa de 5.7 | −32 LUFS (A) / −30 (B) |

Además se cambian: **`caida_objeto`** para el paraguas (varilla de madera y tela, ver tabla de 5.8), y **`asterisco_tic`**
(solo dos tics). **Son 21 sonidos nuevos (19 efectos y 2 camas) más la música**; si producción quiere recortar trabajo, los que **más se
pueden fundir** son `compas_traza` con `compas_gira`, `linea_rota` con `linea_esfera` y `galaxia_florece` con
`galaxias_aparecen`, **sin cambiar lo que se oye**; **los que no se pueden quitar** son `portal_inhala`, `portal_aro`,
`cruce_hoja`, `trazos_mundo`, `suelo_estira` y el silencio de la cifra.

**Qué se hace por código y qué no:** todo lo de arriba, con `numpy` y mezcla en `postpro.py mezclar` (voz, música y
efectos con `@fotograma`); **no se genera nada con créditos** (ni música ni `mirelo_text_to_audio`). Si alguno no suena bien
a la persona que escucha, **se pide una variante generada** solo con el sí del dueño: cotización de producción.

### 5.10 Lista de comprobación de escucha humana (nadie del equipo ha oído nada)

Una persona oye la mezcla **completa con auriculares y con el altavoz del teléfono**, y marca:

1. **Voz:** cada línea de 5.2 se oye completa y con el sentido del guion: «How big is the universe?», «only measure», «about
   ninety-three billion light-years» (sin que «ninety» o «billion» se coman una sílaba), «stretched», «Galaxies.» y «Nobody
   knows how big the rest is». **No sobra ninguna palabra ni sílaba** (el «it» del short 4).
2. **La cifra:** durante «about ninety-three billion light-years» **solo se oye la voz**, sin cama ni música, y los **20 f antes y
   después**, también. Que el silencio **no se sienta como un corte de audio** (que no «se caiga» el sonido de golpe: el
   fundido de salida de la cama es de 6 f en f331–f336).
3. **Los dos mundos:** si, **con los ojos cerrados**, se nota que el cambio de f270 es un cambio de lugar. Lado A, con
   cuerpo y ruido; lado B, fino y seco, y se oye dibujarse.
4. **El portal:** que **no recuerde a ningún sonido conocido** (puerta estelar, portal de pistola, hechicería, teletransportador), que
   **no sea estridente** y que **no asuste en el tramo de 13 a 17**; que la subida (f240–f269) se sienta como «va a pasar algo»
   y no como alarma; que el pliego de f269 sea **fuerte pero no un susto**.
5. **El pedido (f290–f317):** «Subscribe: facts, checked.» se oye claro y a la altura de Tin (±2 dB), **sin que nada lo subraye
   ni lo tape**.
6. **Los tres golpes bajo voz (K84, K104, K170) y el K520:** se sienten como golpes **sin hacer oír una sílaba de más** ni quitar
   una; si tapan, se aplica la nota A de 5.8.
7. **La caída del paraguas (f562–f583):** se oye, es bajo y **no suena a error, a aviso ni a dato**, y nadie «lo comenta» con el
   sonido.
8. **El suelo que se estira (f470–f540):** si **sin voz y sin imagen** se entiende que algo **se agranda y baja**; si suena a que
   algo «corre» (subida o aceleración), **no pasa**.
9. **Las galaxias (f668–f730):** **la cantidad se siente sin contarla**, no se oye ni una campanilla ni un tono; que no
   se sienta como «magia».
10. **El silencio antes del remate (f782–f799)** y el **final:** que el barrido de f789 sea lo único que se oye, que **«Nobody knows»**
    entre limpio y que el final **no suene a misterio fabricado ni a remate**: queda la quinta sola y se apaga.
11. **La música:** que **no tenga pulso ni melodía reconocible** y que no se parezca a la de los shorts 4 y 5 ni a la de
    películas de espacio.
12. **Volumen:** `postpro.py info` da −14 LUFS ±1 y pico ≤ −1 dBTP; sin clics ni saturación; Tan y Tin al mismo nivel
    percibido; el pico del pliego (f269) **no sobresale de forma desagradable** en el altavoz del teléfono.

**Riesgos que dejo anotados.** (1) La línea 6 es la más delicada de pronunciar (5.3). (2) Los tres golpes de la pelea caen
sobre palabras de las líneas 2 y 3 (nota A). (3) K318 coincide con el último fotograma de la voz de Tan (nota B). (4) El
silencio de la cifra es de ≈ 3,3 s y puede sentirse largo (nota C). (5) El pliego del cruce es el sonido más fuerte y
el que más puede asustar. (6) Sin pulso, **el lado B puede sentirse flojo tras la pelea**: se compensa con los trazos y
el suelo que se estira, y se mide con la curva de 17 a 21 s. (7) Los fotogramas son los del guion con la voz estimada:
**se ajustan a los de animación (sección 4) y a la voz real**.
