## 4. Actuación y coreografía — director-de-animacion

> Escrita el 2026-12-05 por el director de animación, sobre el pedido de esta sección, el guion por fotogramas de 2.2 y
> las secciones 2.3 a 2.5, 9.1 y 9.3. **Lee de la carpeta del motor:** `README.md`, `catalogo.json` y `jugadas.js`;
> **de los shorts anteriores:** `revision_v4_animacion.md` y `revision_v5_animacion.md` del short 4 y `control_encuadre_animatica_v3.md`
> del short 5. **Fichas:** Tin, Tan y la Duda (versión 2). **Firma:** `FIRMA_LAPIZ_BUMERAN.md`.
> Sellos de `manual/14`: (investigación), (oficio), (hipótesis del equipo). **Toda medida marcada «medida nueva» no está en el
> banco del motor: es una propuesta que se valida en la animática con `comprobar()` y `control_encuadre.py` antes de renderizar;
> las que no llevan marca salen de `MEDIDAS` de `jugadas.js` o de la firma.**
>
> **Los fotogramas son los del plan con la voz estimada.** Con la voz real se recalculan sin mover el orden ni las
> distancias. **En el lado B cada fotograma de contacto K tiene que ser par** (ver 4.1, regla B2): si la voz real lo deja
> impar, se redondea al par más cercano.
>
> **Cosas que Tin y Tan «hacen siempre» y que este video respeta:** Tan pregunta y se asombra (su cuerpo es la cabeza
> ladeada, la mirada y la bufanda); Tin responde con el lápiz en la mano (señala, mide, dibuja). Nadie le pone a un
> personaje el gesto de otro. **El banco de gestos de `manual/04` no trae gestos propios de Tin ni de Tan** (la firma es el
> único); este video propone dos para añadir cuando pasen la puerta: Tin «mide con el lápiz» (lápiz horizontal a la
> altura del ojo) y Tan «pregunta con la cabeza ladeada» (cabeza a 25°, mano abierta a la altura del pecho).

### 4.1 Dos maneras de moverse (A17: se ve en el movimiento, no solo en el color)

Rasgos, colores, proporciones (≈ 5,5 R de alto) y voces **no cambian**. Cambia el trazo y cómo se mueve el trazo.

| | Lado A · cartón armado (f0–f269) | Lado B · plano técnico (f276–f899) |
|---|---|---|
| Cadencia del dibujo | **A unos:** una pose nueva en cada fotograma, como en los shorts 4 y 5 | **A dos:** cada pose se sostiene 2 f (15 poses por segundo). Es lo que más se nota y lo más barato |
| Cómo se anuncia un movimiento | Anticipación del cuerpo: K−13 a K−7 el cuerpo se echa atrás 0,09 u; K−6 a K−1 pausa quieta | **Lo mismo en tiempo** (K−13 a K−7 y pausa de 6 f: tiempos medidos del canal) **más una línea de construcción** (trazo y punto fino) que se dibuja desde la mano o el pie hasta el destino en esos 6 f y se borra desde el origen entre K+6 y K+11 |
| Trayectoria | Curvas con peso: arranque y frenada de 3 f (`trayecto`), arcos de vuelo (`despedido`) | **Arcos de compás:** cada vuelo y cada brazo que barre sigue un arco de círculo con su centro marcado por una cruz fina que dura lo que dura el arco. Las carreras siguen rectas de `trayecto`, con la misma velocidad |
| Llegada | Frenada con restos: polvo, trozos, rebote | **Asentamiento «clic»:** llega, pasa 1 f de la marca (≤ 10 % del recorrido, sin rebote) y se fija; una cruz fina de 4 f marca el apoyo. Sin polvo |
| Peso | Sombra, polvo y caída pesada | **Sin sombra y sin polvo** (2.5: no hay sombra arrojada). El peso se dice con la frenada y con la cruz de apoyo, no con una mancha |
| Daño | Se rompe cartón; salta tinta | Se rompe una **línea** (queda rota y con las dos puntas sueltas); salta tinta |
| Reposo vivo | Cambio de peso cada 18–24 f, amplitud ×2 (nota M1 del short 4) | El mismo cambio de peso, **pero en pasos:** 1 desplazamiento de 0,1 u cada 18–24 f, dos poses de hold. Fuera de K−14 a K+8 |
| Lo que sigue igual | Bufanda de Tan con muelle; hervor de la madeja del rival; las caras | **La bufanda sigue con su muelle** (se calcula a 30 f/s y se dibuja a dos) y **el hervor de la madeja mantiene su cadencia de siempre**: es lo que dice «es el mismo rival» |

**Reglas del lado B** (todas medibles; las cuatro primeras cambian el movimiento, no solo el dibujo):

- **B1. A dos.** Poses sostenidas 2 f. El grosor de la línea fina lo fija la hoja de plano técnico, que **todavía no está
  aprobada** (bloquea; no lo invento).
- **B2. Las claves caen en fotogramas pares.** K, K−13, K−7, K−1 y K+5 se redondean al par; los contactos del lado B son
  f318, f520, f640, f724 y f790 (todos pares) y los de la salida (f806, f820) también.
- **B3. La línea de construcción es la anticipación visible.** Sin ella, el lado B se parecería al A. No se añade en lo
  que no es un movimiento nuevo (reposo vivo, mirada).
- **B4. Arcos de compás.** Salto, patada, lanzamiento del lápiz (f856–f866) y vuelo del rival siguen arcos con centro.
- **B5. Sin sombra ni polvo.** El contacto con el suelo es una cruz fina de 4 f.
- **B6. El humo y la tinta no cambian de oficio:** la tinta salta (gotas), el humo es de contorno (`humoC`).
- **B7. Nada de deformación del cuerpo fuera de un golpe** (regla del estudio): los cuerpos no se estiran. Lo único que
  se estira en este video es el suelo (tramo 4) y los cuerpos **no se estiran con él**: están ligados, como Tin y Tan.

**Riesgo y plan B (se prueba primero, 2 s de prueba, gratis):** el «a dos» puede leerse como pérdida de fotogramas justo
después del cruce y bajar la retención. La prueba compara «a dos» con «a unos». Si «a dos» se lee como fallo, **se
conserva todo lo demás (B3 a B7) y se dibuja a unos**; el cambio de movimiento queda en las líneas de construcción,
los arcos y la ausencia de peso. El supervisor de continuidad lo firma con el cruce ya hecho.

**Cómo se reconocen Tin y Tan sin su color, en los dos lados:** Tin actúa con el lápiz (todo lo que hace pasa por la mano
del lápiz: señala, mide, dibuja, clava); Tan actúa con la cabeza y la mirada (cabeza ladeada hasta 25°, dirección distinta
en cada una de sus cinco preguntas) y con la bufanda. El rival actúa con el rizo (se inclina hacia lo que le interesa).

### 4.2 Los ocho contactos (K = fotograma del contacto)

Tiempos medidos del canal para todos: anticipación K−13 a K−7 (6 f), pausa quieta K−6 a K−1 (6 f), contacto K con salto de
pose, sostén 5 f, recuperación 6 f; distancias de `MEDIDAS` (puño o patada 0,6 u; recupera a 1,1 u; doble 1,4 y 1,5 u;
carril libre 1,1 u; cuerpos 0,45 u; carrera ≥ 1,8 u y ≥ 4 u/s). **Quién, con qué y contra qué cambian en cada uno.** El rival
**nunca alcanza** a Tin ni a Tan; tres de los ocho son fallos suyos.

| K | Lado | Quién pega · con qué · contra qué | Lo que se ve y la voz no dice (A15/A18) | Jugada | Fallos de oficio que se vigilan |
|---|---|---|---|---|---|
| **f84** | A | **Rival** · puño · **antena**. Tin lo esquiva (`esquiva`, f79–f83, sale al carril libre 1,1 u) | El rival golpea al aire donde estaba Tin: **la respuesta que busca (la pregunta) no lo alcanza a él**; la antena se rompe, chispas y fuego pequeño (única luz cálida) | Nueva `falloContraMundo` (parte de `ataque`) | Tin habla durante todo el golpe (línea 2): su esquiva no tapa la voz ni la cara; la antena queda a 0,6 u del puño |
| **f104** | A | **Tin y Tan juntos** · empujón de manos · **rival contra el tanque**. Mismo lado, cada uno en su carril (separados 1,1 u) | El tanque se abolla: el mundo tiene volumen y responde | Nueva `empujeConjunto` (de `golpeDoble`, pero del mismo lado; **medida nueva**) | Tan llega corriendo f80–f90 (2,4 u a 6 u/s, dentro de lo medido en el short 5); Tin camina 0,6 u. Ninguno tapa la cabeza del rival ni al otro |
| **f170** | A | **Rival** · puño en carga · **cornisa**. Tan lo esquiva (`esquiva`, f163–f169, 1,1 u de carril) | La cornisa se parte: el borde de la azotea cede donde Tan estaba | `falloContraMundo`; carga con `trayecto` f150–f169 (≥ 3 u a ≈ 4,5 u/s) | Carga que termina a ≥ 0,6 u de Tan. Tan pregunta mientras esquiva (línea 3): su cara no cambia |
| **f318** | B | **Tin** · pata del compás de tinta · **rival**. Barrido a ras de suelo, a la altura de las piernas | **La esfera se está dibujando con el mismo gesto que barre**: medir y golpear son lo mismo. El rival cede hacia dentro de la esfera | Nueva `barridoDeCompas` | Tropieza dos pasos (f322–f332) y queda en `guardiaBaja`; no cae al suelo (nada se mueve cerca de la cifra: ver 4.6). **Distancia Tin–rival = radio de la esfera, no los 1,4 u del banco** (medida nueva: `comprobar()` lo avisará) |
| **f520** | B | **Rival** · salto sobre el punto de luz · **suelo**. Cae corto y rompe una línea de la cuadrícula | **El hueco entre el rival y el punto creció entre el despegue y la caída: el suelo se estiró.** Nada adelanta al punto | Nueva `caidaCorta` | Anticipación f499–f505, pausa f506–f511, vuelo f512–f519 en arco de compás, K520 aterriza ≥ 0,5 u antes del punto. El rival no queda delante del punto en ningún fotograma |
| **f640** | B | **Tin y Tan juntos** · golpe doble, por lados opuestos · **rival hacia la línea de la esfera** (por dentro, hacia el fondo) | **Lo que salta no es daño: son galaxias** (puntos de tinta que se quedan) | `golpeDoble` + `despedido` (6 f de vuelo) + estallido de tinta f640–f646 | Quien está del lado de la cámara pega erguido (`golpeErguido`) para no tapar al rival; ninguno cruza al otro (sin armas: no hay M3 del short 4) |
| **f724** | B | **Tan** · patada por la espalda · **rival** que pasa de largo, hacia el borde | La patada lo deja junto a la línea, donde saldrá | `patadaPorDetras` + `despedido` corto (≈ 1,1 u) | Carga del rival que acaba a ≥ 0,6 u de Tan. Tin no está en el carril (1,1 u) |
| **f790** | B | **Tin** · pata del compás · **rival** junto a la línea. **Un roce: no lo borra** | **La pregunta no se vence: el barrido no hace nada.** Tin parpadea de sorpresa (f791–f796) | Nueva `barridoDeCompas` (versión roce: el rival se inclina, 3 gotas de tinta, queda en pie) | Contacto a ≥ 0,45 u de cuerpos, sin sangre, sin rojo |

**Cuántos contactos por línea de Tin (control de A18):** línea 2 (f72–f147) lleva f84 y f104; línea 4 (f198–f259) lleva
el gesto del telescopio (f204–f215) en lugar de un golpe; línea 6, f318 (antes de que la cifra entre); línea 8, f520;
línea 10, f640 (que abre la línea) y f724; línea 12, f790 (que la antecede). Los ocho caben; ninguno cae en f343–f472
(la cifra y su ventana de 20 f).

### 4.3 Entrada del rival trepando y salida como humo (piezas nuevas)

**Entrada (f30–f45, 16 f; no dura más que la entrada normal del short 5, que era f30–f45):** por el borde izquierdo de la
cornisa.

| Tiempo | f | Qué hace el rival | Por qué no da miedo |
|---|---|---|---|
| Anticipación | f30–f33 | Dos **manos de punto** se agarran al borde (una, luego la otra) | Se ve primero a alguien que sube, no una figura que aparece |
| Acción | f34–f41 | Asoma la madeja de lado y el rizo se dobla **hacia el telescopio** (f34–f37, sus huecos miran el instrumento: la pregunta ve la herramienta que la responde); luego un pie se engancha en el borde y trepa con un tirón de brazos (f38–f41) | Torpe y curioso, no amenazante; no mira a Tan primero |
| Pose final | f42–f45 | Pisa la cornisa y se endereza a tamaño 1,25 | Termina de pie, no «parado frente a ella» |

Después crece a 1,5 (f46–f69, camina 1,9 u a 3,1 u/s, como en el short 5). **E1 (rival cortado por el borde) en f30–f40 es
inevitable** y se acepta; E4 (cuerpo sobre una cabeza) se vigila: Tan está a ≥ 1,1 u de carril. Tan retrocede 0,45 u
(`saltito`, f44–f50) cuando el rival termina de subir; Tin camina 1,1 u hacia él (f50–f62) y llega a `guardiaBaja`.
**Sin voz y sin texto.** Es la inversa de la salida goteando del short 5 (el rival sube en vez de caer).

**Salida como humo (f806–f819, 14 f):**

| Tiempo | f | Qué hace | Regla |
|---|---|---|---|
| Preparación | f800–f805 | Se pone de pie en `guardiaBaja` y el rizo se vuelve hacia fuera de la línea (ya lo estaba mirando desde f760) | No huye: **va** |
| Salida | f806–f819 | Camina dos pasos hacia la línea (≈ 0,9 u a ≈ 2,2 u/s) y la cruza; su trazo se suelta en **hilos de humo de contorno que suben y se van hacia el papel sin dibujar**, **empezando por los pies y subiendo**; **la madeja con el rizo y los dos huecos es lo último que desaparece, y lo es en f819** | Ningún fotograma lo muestra caído, quemado, sin rizo o sin huecos; no se encoge (sale con 0,8 desde f731) |
| Marca | f820–f823 | En el punto exacto donde la madeja cruzó la línea, **un asterisco** (4 f); nadie más se mueve esos 4 f (solo reposo vivo y mirada) | Una sola cosa nueva en pantalla (se dibuja a la vez la marca de la pestaña) |

**Enmienda que pide la ficha del rival (hace falta el sí del dueño: es su personaje y toca «lo que nunca cambia»):** hoy dice
«se borra, empezando por la cabeza». Para que el rizo y los dos huecos duren hasta el último fotograma, **la salida de este
video se deshace desde los pies**. Texto propuesto para «Variaciones permitidas»: *«Salida (short 6): puede irse caminando
mientras su trazo se deshace en humo desde los pies; la madeja, con su rizo y sus dos huecos, es lo último que se ve. No muere:
sale hacia lo que no está dibujado.»* Sin enmienda no se puede hacer la salida como está pedida.

**Tamaño del rival** (marcador de avance; cede con un `guardiaBaja` y 12 f de escala con `eo`, nunca en un golpe):
1,25 → 1,5 (f46–f69); **1,35 en f148–f158**; 1,2 mientras cae en el portal (f258–f263) y 1,1 al aterrizar; **1,0 en f453–f464
(después de que la cifra sale de cuadro, no mientras se lee)**; **0,9 en f551–f562**; **0,85 en f731–f742 (después de la
patada, no en medio)**; 0,8 al salir. Es un ajuste respecto de 2.3 (que decía «tras la línea»): evita mover algo mientras
la cifra está quieta (f363–f452) y en medio del f724.

### 4.4 El cruce (f258–f289)

**Quién cruza primero: el rival.** Luego Tan, luego Tin (la que pregunta va primero; el que abrió el portal, último). Cruzan
una sola vez, por decisión. El orden y la causa se ven; la voz calla (f260–f289).

| f | Rival | Tan | Tin | Cámara y aro (lo define fotografía; aquí solo lo que el cuerpo necesita) |
|---|---|---|---|---|
| f240–f246 | La mano que se metió en el círculo (f228–f236) se retira de golpe al abrirse el portal; retrocede un paso | Mira el portal | Se separa del ocular (3 f) y mira el aro | Portal se abre delante del objetivo |
| f247–f257 | **Carga** hacia Tin pasando junto al telescopio (≥ 2,4 u en 11 f no cabe: carga corta de ≈ 1,5 u, no cuenta como carrera) | Mira a Tin (f251–f256, cara `curiosidad` fija, sin cambiar) | f257–f261: **asiente una vez** (cabeza abajo y arriba 12°, 5 f) | El tirón: fuego, humo y trozos van hacia dentro de f258 a f269 |
| f258–f263 | **No frena y cae dentro** (`vuela`, de f258): lo que está dentro del aro se dibuja ya en trazo B | Se agacha en `recogido` (f259–f261) | Se agacha en `recogido` (f260–f262) | El aro no tapa la cara de ninguno: los dos están a ≥ 1,1 u de carril entre sí |
| **f262–f269** | Cae por dentro del mundo B (a dos); **aterriza en f271** y se levanta f271–f297 (`levantada`) | **Salta en f262** (arco, 8 f en el aire) | **Salta en f264** (2 f después, otro carril); sin armas | **f270: el aro pasa por la cámara.** Fuera del aro, trazo A; dentro, trazo B; **cada cuerpo se convierte por la parte que ya cruzó el borde, de pies a cabeza en el sentido del salto** |
| f270–f275 | De pie en lado B | Aterriza en f273 con cruz de apoyo, sin rebote | Aterriza en f275 | Desde f276 todo el cuadro es lado B |
| f276–f289 | Se levanta en `levantada` (f271–f297) | f276–f281: **mira sus manos** (cabeza a 14°, 6 f) y luego a Tin | f276–f279: mira el lápiz y el suelo cuadriculado | Plano general fijo |

**Cuerpo al pasar:** nadie queda clavado en el aro (el aro se cruza en ≤ 8 f por cuerpo); **ningún aro, resto de la implosión
o trazo de transición cae sobre una cara** (E4 y E5 de `control_encuadre.py` sobre f236–f289). Los tres entran con el
cuerpo hacia delante (nunca de espaldas). **Tan salta primero y Tin segundo: no se tocan** (cuerpos ≥ 0,45 u en f262–f275).
La implosión (f258–f269) tira de **fuego, humo y trozos**; **no tira de Tin ni de Tan**: su bufanda y la cola de
humo del rival apuntan hacia el aro, pero ellos saltan por su pie. Es lo que sostiene «cruzan por decisión» (C11).

**El gesto del telescopio (f204–f215, 12 f; lo único que Tin hace en el pico de ese tramo):**

| Tiempo | f | Qué hace Tin |
|---|---|---|
| Anticipación | f204–f207 | Llega a `quieto` junto al tubo, apoya la mano del anillo y acerca el ojo al ocular |
| Acción | f208–f212 | Gira el anillo de enfoque (2 giros de muñeca de ≈ 30°, uno por cada 2 f) |
| Pose final | f213–f215 | Se detiene con el ojo pegado; el círculo queda en foco |

Mirada: al ocular, **sin mirar a Tan**. Cara `concentrado` (no `enojo`: se comprueba en el panel de `expresiones.png`; si
se lee como enojo, `curiosidad`). En f216–f239 el tubo se mueve (f222–f234, giro de 12° y vuelta) y el círculo del ocular se
mueve entero con él; la mano del rival entra al círculo desde f228 (lo hace el rival, que se acerca al objetivo del
telescopio con `acecha` desde f204: 2,0 u a ≈ 3 u/s). **Aviso a continuidad (9.3): el telescopio no es una siembra, es
un pago.** Cae en los segundos 5 a 10, donde la regla del universo no deja nada nuevo; aquí **es la acción del tramo**, no un
guiño. No se mueve el cruce.

### 4.5 El pedido de suscripción de Tan (f290–f317), con acción propia

**Una acción:** invita a la cámara. Es su única acción de la toma; en el fondo Tin dibuja y el rival se levanta, pero
la cámara de la toma es Tan.

| Tiempo | f | Qué hace Tan |
|---|---|---|
| Anticipación | f286–f289 | Termina de mirar a Tin y se vuelve a la cámara; echa el cuerpo 0,09 u atrás (el mismo retroceso del banco) y toma aire |
| Acción | f290–f309 | Brazo de la mano abierta **a un lado de la cara** (pose `invita`, `aF` 104°/168°) y, con las cuatro sílabas: «Sub-» (f290), «-scribe» (f297), «facts» (f304) y «checked» (f310), un pulso corto de la mano (≈ 6 f cada uno). Mira a la cámara; es el único momento del video en que lo hace |
| Pose final | f310–f317 | Sostiene la mano abierta, con un cambio de apoyo (0,1 u) en f312 y un asentimiento de cabeza de 8° (f314–f317). Cara: la de siempre, **sin sonreír más** (no suplica) |

**Mirada:** a cámara f290–f317 (el cuerpo no se queda en pose: la mano pulsa y hay cambio de apoyo en f312). **Qué se evita:**
la mano no cruza su propia cara (a ≥ 1,2 R del centro de la cabeza, como el brazo de la firma a 1,46 R); no hace la pose de la
firma (`saluda` con el lápiz) ni sostiene ningún objeto. **Detrás:** Tin dibuja el compás (f280–f293) y lo clava (f294–f296); el
rival se levanta (hasta f297) y camina hacia la línea (f299–f311). **Tres cosas se mueven a la vez, pero solo una es de primer
plano.** El contacto f318 cae **un fotograma después de la última sílaba**: sonido, ver el pedido.

### 4.6 El compás de tinta (f280–f340 y f784–f866)

| Tiempo | f | Qué pasa |
|---|---|---|
| Se dibuja | f280–f293 | Tin traza con el lápiz (pose `dibuja`) dos líneas en el aire: pata fija, pata móvil y la bisagra; la tinta se queda como objeto. **El lápiz sigue en su mano** |
| Se clava | f294–f296 | Pone la punta de la pata fija a sus pies (pose `mazoAbajo`, el arma abajo): **la punta toca el suelo, no a nadie** |
| Gira | f296–f340 | **Tin no gira sobre sí** (un dibujo plano no da una vuelta): sostiene la bisagra y **el compás gira entre sus dedos** en el plano del suelo, ≈ 8,6°/f (360° en 45 f con arranque y frenada de 3 f; medida nueva). Su cabeza sigue la pata (±25°). La pata ocupa ≈ 2,5 u como el bastón y la regla |
| Barre | f318 (K) | Ver 4.2. A los 22 f de empezar, el giro lleva ≈ 176°: el rival tiene que estar **al lado opuesto del arranque** |
| Trazo | f296–f340 | La esfera se traza por donde pasa la pata; queda |
| Reposa | f341–f783 | El compás queda **clavado y abierto en el centro**, parte del plano (no en la mano de Tin: tiene libre la mano para señalar, explicar y pasar el lápiz) |
| Se retoma | f777–f783 anticipación, K790 roce | Tin lo toma por la bisagra y lo pasa por la línea una vez (medio giro, f784–f796) |
| Se deshace | f856–f866 | En gotas de tinta que se pierden; no caen sobre nadie ni sobre el lápiz |

**La pata nunca tapa una cara:** va a ras de suelo; la parte que está hacia la cámara cruza las piernas de Tan, no su
cabeza. Pido a fotografía una cámara que lo permita y se comprueba con E4 y E5.

### 4.7 El tramo 4 (la idea que se prueba primero)

**Lo que debe entenderse sin voz:** el suelo se estira y los cuerpos no. Se prueba **antes de producir lo demás** (2 s
de prueba, gratis, con la voz estimada, sin sonido: si no se lee sin sonido, se rediseña antes de seguir).

| f | Qué se mueve | Cómo |
|---|---|---|
| f440 | Nace el punto de luz en el borde de la esfera (el borde opuesto a la cifra) | Se enciende con `pop` pequeño. **Aviso:** f440 cae dentro de la quietud de la cifra (f363–f452) y a 12 f de su salida; es pequeño, está lejos de la casilla y no se mueve hasta f446. Si la prueba de lectura de la cifra dice que distrae, se retrasa a f452 (el punto camina 94 f en vez de 100) |
| f446–f540 | El punto camina **con paso parejo** (velocidad constante con arranque y frenada de 3 f; nada lo adelanta ni él acelera) | Un trazo corto por cada paso, **anclado al suelo** (no se estira): forma el rastro de trazos |
| f470–f540 | **Cada cuadro de la cuadrícula se ensancha** (los mismos, más grandes; no aparecen cuadros nuevos) | Curva con arranque y frenada, sin muelle. Los cuerpos no se estiran ni se separan (B7). El factor de ensanche **lo fija la prueba** con este criterio: el rival aterriza en f520 a ≥ 0,5 u del punto y el cuadro nunca cambia tan rápido que la cuadrícula parpadee (fotografía mide) |
| f470–f540 | La **marca de origen** (el pequeño círculo donde nació el punto) **va anclada a la cuadrícula**, así que se aleja con ella | Es lo que dice «el lugar de donde salió ya no está donde estaba» |
| f499–f520 | El rival salta y cae corto (4.2) | |
| f544 | El punto llega a los pies de Tan | Tan lo mira (cabeza a 10°, f544–f549) y vuelve |
| f546–f555 | Dos cotas **sin número**: la corta (el rastro) y la larga (de la marca de origen al punto) | Cada una con sus dos flechas y la casilla vacía; la corta f546–f550 y la larga f551–f555 |

**Tin (línea 8, f482–f550):** gesticula con la cabeza y los brazos: el lápiz **mide el rastro** (lápiz horizontal paralelo
a los trazos, f492–f504) y luego abre los dos brazos mientras los cuadros se ensanchan (f512–f540). **Tan (línea 7, f426–f474):**
cabeza ladeada 25° mirando hacia el borde de la esfera; mano abierta a la altura del pecho; cara `curiosidad`.

### 4.8 Tabla por toma (actuación)

Una acción por personaje por toma. La emoción es la de la fila del cap. 01 que fijó el director creativo. «Panel» es la
expresión del panel `personajes/<id>/referencias/expresiones.png` (Tin y Tan) o la pose de la hoja v2 de la Duda.

| # | f | Personaje | Emoción | Pose inicial (keyframe) | Acción: anticipación → acción → pose final | Acción secundaria | Mirada | Timing | Panel |
|---|---|---|---|---|---|---|---|---|---|
| T1 | 0–13 | Tan | Curiosidad | `saluda`, brazo de firma (95°/108°), cabeza 25° | La mano abierta espera → el lápiz vuelve y lo atrapa (f10) → sostén | Retroceso del brazo −10° y del cuerpo −6 px; Tin sube 5 px (saltito) | Sigue el lápiz | **La firma, sin cambios** (apertura) | `curiosidad` |
| T2 | 14–29 | Tan | Curiosidad | Lápiz en la mano | Inhala → pregunta con cabeza ladeada → sostiene | Oscilación del lápiz en la mano, bufanda | Cabeza 0° → 25° (f14–f22): al telescopio, luego arriba | Voz desde f14 | `curiosidad` |
| T3 | 30–69 | **Rival** | Curiosidad | Nada en cuadro | Manos agarran → asoma y mira el telescopio → sube y se endereza (4.3) → camina y crece | Rizo oscila con muelle `SLIDE` | Hacia el telescopio, luego hacia Tan | 16 f de entrada + 24 f de crecer | Duda, `parado` |
| T3b | 44–62 | Tan · Tin | Alerta / Determinación | `pregunta` · `pregunta` | Tan retrocede 0,45 u; Tin se adelanta 1,1 u | Tan cabeza a 14° hacia el rival | Los dos al rival | Tan f44–f50; Tin f50–f62 | `sorpresa` · `curiosidad` |
| T4 | 70–84 | Rival · Tin | Terquedad · Determinación | `acecha` · `guardiaBaja` | Brazo atrás (f71–f77) → pausa 6 f → puño K84; Tin esquiva (f79–f83) | Chispas y fuego en la antena | Rival a Tin; Tin al brazo | **K84** | Duda, `guardia`; `curiosidad` |
| T5 | 85–109 | Tin · Tan | Determinación | `esquiva` · `corre` | Tan corre (f80–f90) y Tin camina; empujón conjunto K104 | El rival sacude la mano chamuscada (f92–f98) | Los dos al rival | **K104** | `concentrado`/`curiosidad` |
| T6 | 110–149 | Tin | Curiosidad | `explica` | Cambio de apoyo → **lápiz en círculo delante del ojo** (f120–f135) → baja el lápiz | Rival se despega del tanque (f110–f125) y cede 1,5 → 1,35 | Del lápiz al rival | Línea 2 (f72–f147) | `pensando` |
| T7 | 150–185 | Rival · Tan | Terquedad · Sorpresa leve | `acecha` · `pregunta` | El rival carga (f150–f169) → Tan esquiva (f163–f169) → K170; rival atascado (f171–f177) | Cornisa se parte; Tan pregunta mientras esquiva | Tan sigue al rival | **K170**, línea 3 | `curiosidad` |
| T8 | 186–203 | Tin | Determinación | `quieto` | **Corre** ≥ 2,4 u a 4,3–5 u/s hasta el telescopio | Lápiz en la mano; Tan gira la cabeza y da un paso de 0,14 u (f200) | Al telescopio | 18 f; no corre en el sitio | `concentrado` |
| T9 | 204–215 | Tin | Determinación | Junto al tubo | Apoya la mano → gira el anillo → detiene (4.4) | Se estira la bufanda de Tan | Al ocular | Pago del telescopio | `concentrado` |
| T10 | 216–239 | Tin · Rival | Curiosidad que sube | Ojo pegado | Tin gira el tubo 12° y vuelve; la mano del rival entra al círculo | Tan mira al rival (f230) | Al ocular · al telescopio | Subjetivo | `curiosidad` |
| T11 | 240–261 | Rival · Tin · Tan | Sorpresa → Determinación | Aro abierto | Rival retrocede y carga; Tin se separa; Tan mira a Tin; Tin asiente | Tirón de fuego y humo | Tan a Tin; Tin al aro | Asentimiento f257–f261 | `sorpresa` · `eureka` leve |
| T12 | 258–275 | Los tres | Sorpresa | `recogido` | Rival cae → Tan salta (f262) → Tin salta (f264) → aterrizan (4.4) | Bufanda hacia el aro | Al aro | **Cruce f270** | `sorpresa` |
| T13 | 276–289 | Tan · Tin · Rival | Asombro leve | `quieto` | Mira sus manos → mira el suelo; el rival se levanta | Cruces de apoyo, 4 f | A manos, suelo | Plano general fijo | `sorpresa` |
| T14 | 280–296 | Tin | Determinación | `dibuja` | Dibuja el compás (f280–f293) → lo clava (f294–f296) | Cabeza sigue la pata | Al compás | 14 f + 3 f | `concentrado` |
| T15 | 286–317 | Tan | Calidez | `invita` | Anticipa → invita (4 pulsos) → sostiene (4.5) | Cambio de apoyo f312; asentimiento 8° | **A la cámara** | Línea 5 (f290–f317) | `curiosidad`; sin sonrisa extra |
| T16 | 296–357 | Tin · Rival | Determinación | `mazoAbajo` | El compás gira; K318 barre; Tin señala la casilla (f356–f362) | Rival tropieza (f322–f332); quietud viva desde f343 | Tin a la pata; Tan al rival | **K318**; nada se mueve en f343–f472 | `concentrado` → `eureka` (f358) |
| T17 | 358–425 | Tin · Tan | Asombro | `senala` → `explica` | Tin sostiene `explica` con cambios de apoyo cada 20 f; Tan mira de la cifra al rival (f380) y vuelve | Pestañeo de la casilla: ninguno (quieta) | Tin a Tan, Tan a la cifra | Línea 6 (f322–f417) | `eureka` / `sorpresa` |
| T18 | 426–474 | Tan | Curiosidad | `pregunta` | Cabeza ladeada 25° → pregunta mirando el borde → sostiene | Punto nace (f440) | Al borde | Línea 7 | `curiosidad` |
| T19 | 475–555 | Tin · Rival | Sorpresa de entender | `explica` | Tin mide el rastro con el lápiz → abre los brazos; el rival salta y cae corto (K520) | Línea rota de la cuadrícula | Tin a los trazos | **K520**; línea 8 | `pensando` |
| T20 | 556–599 | Tan · Rival | Extrañeza leve | `quieto` | El paraguas cae (f570–f579), rebota (f580–f583) → **Tan lo mira 6 f sin cambiar la cara** | El rival se levanta en f551–f562 y se queda de pie | Tan al paraguas (f580–f585) | **Respiro**: solo rival y objeto | `curiosidad` fija |
| T21 | 600–639 | Tan · Tin | Curiosidad · Determinación | `pregunta` · `guardia` | Tan pregunta caminando 1,5 u; Tin y Tan se colocan a 1,4 y 1,5 u del rival | Tin gira la cabeza al rival | Tan hacia dentro (abajo, f610) | Línea 9 (f604–f631) | `curiosidad` |
| T22 | 640–735 | Tin · Tan · Rival | Asombro | `golpeDoble` | Golpe doble, estallido (f640–f646); la cámara se acerca y el punto es galaxia (f672); patada de Tan (K724) | Tin **señala la galaxia** (f666–f676) | Tin y Tan al punto | **K640**, **K724**; línea 10 | `sorpresa` · `eureka` leve |
| T23 | 736–781 | Tan | Vértigo tranquilo | `pregunta` | Pregunta mirando **hacia fuera** → sostiene | Rival sentado con el rizo vuelto hacia fuera (desde f760) | Hacia fuera de la esfera | Línea 11 | `sorpresa` |
| T24 | 782–799 | Tin · Rival | Sorpresa leve | `quieto` | Toma el compás (f777–f783) → roce K790 → parpadea | 3 gotas de tinta | Tin al rival | **K790**, silencio de voz | `sorpresa` (6 f) → `pensando` |
| T25 | 800–819 | Tin · Rival | Calma | `pensando` | Tin dice la línea en calma; el rival se levanta y sale (4.3) | Humo de contorno | Tin y Tan al rival | Línea 12 | `pensando` |
| T26 | 820–869 | Tan · Tin | Vértigo tranquilo | `quieto` | Los dos miran el asterisco; Tin pasa el lápiz (f856–f866) | Compás en gotas (f856–f866) | Hacia la cota abierta | Asterisco f820; cota f826 | `sorpresa` / `curiosidad` |
| T27 | 870–899 | Tan · Tin | Curiosidad | `saluda` | La firma de cierre | — | Firma | Ver 4.10 | — |

### 4.9 Frases de actuación en inglés (para el registro y el prompt; estas tomas se dibujan con código)

- **T1:** Tan holds her open hand still, catches the spinning pencil with a small recoil of her arm and body, and lifts her chin.
- **T2:** Tan tilts her head toward the cardboard telescope, then up, and asks the question with an open palm.
- **T3:** Two ink dots grab the edge of the roof, a tangled head peeks out and turns toward the telescope, then the rival hauls one foot up, stands, and swells.
- **T3b:** Tan steps back one pace and turns her head to the rival; Tin walks forward and drops into a low guard.
- **T4:** The rival pulls its arm back and freezes for six frames, then swings and smashes the antenna; Tin steps sideways out of the line.
- **T5:** Tan sprints in, Tin walks to her side, and both shove the rival with open hands into the water tank until it dents.
- **T6:** Tin makes a loop with his pencil in front of his eye, then lowers it; the rival yanks its burnt fist free of the antenna.
- **T7:** The rival charges with its fist cocked; Tan sidesteps while she asks; the fist splits the roof ledge and gets stuck.
- **T8:** Tin sprints across the roof in a straight line to the telescope and brakes beside it.
- **T9:** Tin rests his hand on the focus ring, presses his eye to the eyepiece, twists the ring twice, and holds still.
- **T10:** Tin swings the tube left and back; a pink hand creeps into the circle; Tan turns her head to the rival.
- **T11:** The rival jerks its hand back, then charges; Tan looks at Tin and Tin nods once.
- **T12:** The rival is pulled over the ring and falls in; Tan crouches and leaps, Tin crouches and leaps two frames later; they land with a thin cross under each foot.
- **T13:** Tan turns her hands over and stares at them, then at Tin; Tin looks at his pencil and at the grid under his shoes.
- **T14:** Tin draws two lines in the air with his pencil, closes them at a hinge, and plants the needle point on the floor at his feet.
- **T15:** Tan turns to the camera, breathes in, holds an open hand beside her face and pulses it on each syllable, then nods once.
- **T16:** Tin turns the compass between his fingers; its leg sweeps low across the floor and knocks the rival into two stumbling steps; Tin points at the empty box.
- **T17:** Tin shifts his weight every twenty frames and holds the pencil like a ruler; Tan looks from the number to the rival and back.
- **T18:** Tan tilts her head to the edge of the circle and asks with an open palm.
- **T19:** Tin lays his pencil along the row of dashes, then spreads both arms as the squares widen; the rival crouches, leaps, and lands short on a grid line that snaps.
- **T20:** A tear opens in the paper; an umbrella drops, bounces once, and lies still; Tan turns her head to it for six frames without changing her face.
- **T21:** Tan walks to her mark asking the question with her eyes on the ground; Tin and Tan square up on either side of the rival.
- **T22:** Tin and Tan hit the rival from both sides; ink dots scatter; Tin points at one growing spiral; Tan kicks the rival from behind toward the line.
- **T23:** Tan looks out past the circle and asks with an open palm; the rival sits with its curl turned to the blank paper.
- **T24:** Tin lifts the compass and brushes the rival's side with its leg; the rival leans, three drops fly, and it stands unharmed while Tin blinks.
- **T25:** Tin speaks calmly; the rival stands, walks two slow steps, and crosses the line as its body unravels into thin smoke from the feet up, the curl last.
- **T26:** Tan and Tin stand still and look at the asterisk; Tin tosses the pencil in a small arc into Tan's raised hand as his compass breaks into drops.
- **T27:** Tan swings her arm back and snaps it forward, releasing the pencil.

### 4.10 Universo, firma y lo que depende de otros

**Paraguas (f566–f585).** El mismo mecanismo de caída de objeto del short 5 (por construir allí; no existe en el motor),
con el timing del lado B: rasgadura f566–f568, caída f570–f579 **a dos**, un rebote de 4 f (f580–f583) y queda quieto.
Tan lo mira 6 f (f580–f585) con la cabeza a 14° y **la cara que ya tenía**. Debe leerse en un teléfono: mide al menos
**40 px de alto** (los 30 px del lápiz del short 5 por 1,3, nota b1 de esa revisión). Nadie del plano reacciona más que Tan.

**Pestaña, asterisco y torre rota:** la pestaña con sus dos marcas y la `torre_de_pc_rota` están quietas desde f0;
la tercera marca (asterisco) entra en f820–f823 a la vez que el asterisco del rival, y en ese tramo **nada más se mueve**.
En el lado B la pestaña existe dibujada en trazo B (lo define fotografía; lo firma continuidad).

**Lápiz del paso (f856–f866).** Tin lo lanza en un arco corto (≈ 10 f) a la mano de Tan, **que ya está en la pose de la firma
(`saluda` 95°/108°)**: la atrapa sin mover más el brazo, para llegar a f870 con el reposo de la firma. Cruza el pasillo entre las
dos cabezas: despeje de 8 px a las cabezas como `comprobar_firma`. **Lo que no puedo asegurar:** que un objeto chico cambie
de mano sin que se pierda en el modelo; por eso va por arco y no por contacto de manos.

**La firma de cierre en el lado B (9.1): no la resuelvo. Lo que la animación necesita en cada opción**

| Opción (9.1) | Qué necesita la animación | Qué no puede garantizar |
|---|---|---|
| (a) Bucle con excepción declarada | Tan y Tin en trazo B en las poses exactas de la portada (el mismo `saluda` 95°/108° de Tan, cabeza a 25°, caras de la portada, Tin con `objeto=False`); **el lápiz dibujado en trazo A como siempre** (en una capa propia: ya lo es, es una `Capa`); sus dos sombras y la sombra de suelo **no existen en el lado B** (B5): hay que decidir si el lápiz las conserva (identidad de la firma) o las pierde (coherencia del lado); cuadrícula atenuada o ausente en el pasillo (fotografía); empalme del lápiz sin salto (6,8 px/f); la excepción a «mismo fondo y mismas caras» (§4.1 y §11 punto 1). **Si el cierre lleva el telescopio de la portada, hay que dibujarlo en trazo B: quedó en la azotea del lado A** | Que el salto de fondo y de trazo entre f899 y f0 no se vea: es un corte seco; solo el lápiz es continuo |
| (b) Sin retorno (§4.2, no programada) | Programar `lapiz_bumeran(variante="sin_retorno")`; el cierre empieza 3 f antes (c −27, f873); el lápiz sale por el borde derecho por encima de la cabeza de Tin con despeje ≥ 50 px y escala hasta ≈ 3,4; silencio de 9 a 15 f al final. **La «pregunta abierta» ya la dice la cota con «?»: no se añade texto** | Que el pedido de §4b.3 (hecho público, con fecha, que el canal se compromete a responder) se cumpla: lo dice 9.1 y lo decide el director creativo y el dueño |
| Cualquiera | Voz terminada en f861 (c −39) y sin movimiento nuevo de f870 a f899, salvo la firma (la salida del rival termina en f819, las marcas en f823, la cota abierta en f834 y el compás en f866) | — |

**Opinión del dueño de la especificación (la que se pidió):** la firma sigue siendo de Tan en las dos opciones (la lectura
B del borrador); lo que se rompe en (a) es solo §4.1/§11 punto 1 y la regla «sin cuadrículas». No es una decisión: la
solicitud de cambio la abre el Generador y la firma el dueño.

### 4.11 Transferencia de movimiento

**Ninguna toma de este video depende de un movimiento exacto** (no hay baile, tendencia ni gesto de precisión). Todo se
dibuja por código, sin modelo de video. **No hay que pedirle nada al dueño** y `motion_control` y `hf_mult_motion_control`
**no se usan** en este video.

### 4.12 Gráficos con código

No se usan HyperFrames ni Remotion (no están aprobados): todo va en el motor (3D, para lo que tiene profundidad) y en
`codigo/componer.py` del proyecto (2D: cifra, cotas, asterisco, líneas de construcción). Muelles por elemento, como en la
firma: **POP = rigidez 220, amortiguación 20, masa 1; SLIDE = 120, 16, 1** (los nombres de la firma). Donde el elemento es un
trazo que se dibuja o un movimiento con frenada, **va con curva sin muelle** (arranque y frenada de 3 f, `eo` o `eio`), como el
vuelo del lápiz. Ningún elemento usa interpolación lineal.

| Elemento | Entra (f) | Sale (f) | Rigidez · amort. · masa | Qué hace |
|---|---|---|---|---|
| Línea de construcción (cada movimiento del lado B) | K−13 | Se borra K+6 a K+11 | Sin muelle (`eo`, 6 f de trazado) | Anuncia el movimiento |
| Cruz de apoyo (cada contacto con el suelo, lado B) | Al apoyar | +4 f | POP (220 · 20 · 1) | Dice «aquí se apoyó»; sustituye a la sombra |
| Cruz del centro de un arco | Con el arco | Con el arco | Sin muelle | Marca el centro del arco de compás |
| Trazo de la esfera | f296 | Queda hasta el final | Sin muelle (velocidad angular pareja, arranque y frenada de 3 f) | Es el rastro de la pata |
| Cota del diámetro | f344 (flechas, 6 f) | Queda | Flechas: sin muelle; casilla: POP | Dos flechas y casilla vacía |
| **Cifra** «≈ 93 billion light-years» | **f358–f362** | Sale f453–f458 (sin muelle, 6 f) | POP (220 · 20 · 1) | **Quieta f363–f452 (90 f)**; **nada pasa por delante ni cae entre f343 y f472** |
| Apoyo «observable universe · model estimate» | Con la cifra | Con la cifra | POP | Mismo timing |
| Punto de luz | f440 | f544 llega y se queda | POP pequeño para nacer; luego sin muelle (paso parejo) | Un trazo corto por paso |
| Rastro de trazos | f446 | Queda | Sin muelle (3 f por trazo) | Anclado al suelo |
| Cuadrícula que se ensancha | f470 | f540 | Sin muelle (`eio`) | Los mismos cuadros, más grandes |
| Marca de origen | f440 | Queda | Sin muelle | Anclada a la cuadrícula |
| Dos cotas del tramo 4 | f546 y f551 | Quedan | Flechas: sin muelle; casillas: POP | Sin número |
| Puntos de tinta | f640 | Quedan | Sin muelle; deriva lenta | Estallido de f640 a f646 |
| Galaxia (espiral de líneas de construcción) | f660–f672 (una), f690–f730 (el resto, una cada 2 a 3 f) | Quedan | Sin muelle (`eo`, 12 f por espiral); **giro máximo 1°/f** (medida nueva; evita parpadeo de patrón) | Se dibuja desde el centro |
| Asterisco | f820–f823 | Queda | POP | 4 f |
| Cota abierta con «?» | f826 (flecha, 6 f) y f832 (casilla) | Queda hasta f869 | Flecha: sin muelle; casilla: POP | Quieta f831–f869 (39 f) |
| Gotas del compás | f856 | f866 | Sin muelle | Se pierden, sin caer sobre nadie |

### 4.13 Lo que existe en el motor y lo que hay que construir

**Existe** (`README.md`, `catalogo.json`, `jugadas.js`): `POSES` y `MEDIDAS`; `trayecto`, `ataque`, `corre`, `camina`, `corre_arma`;
`golpeDeFrente`, `patadaPorDetras`, `ganchoAlQueSalta`, `golpeDoble`, `despedido`, `levantada`, `saltito`, `puntoDeBloqueo`,
`reposoVivo`; `comprobar()`; efectos `humo`, `humoC`, `polvo`, `fuego` (llama plana), `chispa`, `tinta`, `gota`, `onda`
(implosión y choque), `estrella`, `grieta`, `quemadura`, `garabatoResto`, `romperCajones`, `respira`, `calcos`, `contacto(...)`,
`asterisco y salida por la grieta`, `temblor`, `velocidad(S)`; armas de tinta (`baston`, `mazo`, `espada`); cámara por planos
(`PLANOS`, `encara`); pistas (`SECO=1`); `control_encuadre.py` (en `codigo/` del short 4); la hoja Noche (paleta B);
sonidos `trazo_de_tinta`, `asterisco_tic`, `implosion`, `gotas`, `escurre`, `golpe`, `golpe_doble`, `atrapa`, `fuego_enciende`.

**Hay que construir** (cada una con su prueba antes de renderizar):

1. **Trazo de plano técnico de Tin, Tan y el rival** (hojas sin aprobar: **bloquea el lado B**) y el modo «a dos» (`cadaCuadro`
   del contrato del guion, si lo permite; si no, un reloj de poses en el motor).
2. `trepaPorBorde` (entrada del rival, 16 f) y `salidaComoHumo` (hilos de humo desde los pies, madeja al final).
3. `falloContraMundo` (K84 y K170), `empujeConjunto` (K104), `caidaCorta` (K520), `barridoDeCompas` (K318 y K790, **con
   medida nueva** de distancia al radio de la esfera).
4. Objeto **compás de tinta** (dibujarse, clavarse, girar entre los dedos, quedar abierto, deshacerse en gotas).
5. **Aro del portal** como máscara por personaje (lo que está dentro se dibuja en trazo B), tirón de fuego, humo y trozos
   hacia dentro, y `saltoAlAro` / caída del rival.
6. **Líneas de construcción y cruces de apoyo** del lado B como una capa 2D conectada a `ataque`.
7. **Tramo 4:** punto de luz de paso parejo, cuadrícula que se ensancha, marca de origen anclada a la cuadrícula y rastro
   anclado al suelo; cotas sin número.
8. **Puntos de tinta que persisten** y **galaxia en espiral** que se dibuja cuando la cámara se acerca.
9. Caída de objeto (**paraguas**; la construye el short 5) y rasgadura de papel.
10. Gesto del **telescopio** (anillo de enfoque) y **subjetivo por el ocular**.
11. Verificar que el esqueleto de `escena.html` admite **inclinación de cabeza hasta ±25° y asentimiento** (`palitos.py` ya los
    tiene; el motor, no lo he comprobado).
12. Entorno **azotea de cartón** con antena, tanque y cornisa que se rompen (no existe).

### 4.14 Lista de comprobación contra los defectos de los shorts 4 y 5

| Defecto visto | Dónde se vigila aquí | Cómo se comprueba |
|---|---|---|
| Cuerpos clavados (A1, M1, M2 del short 4) | Reposos largos: f105–f149, f171–f185, f343–f425, f556–f599, f736–f781, f800–f869 | Cambio de apoyo cada 18–24 f, amplitud ×2, una micro-acción por reposo (mirada, giro de cabeza, gesto); `control_encuadre` M4/M5 |
| Correr en el sitio / carreras cortas | Carreras: Tan f80–f90, rival f150–f169, Tin f186–f203, rival f247–f257 (carga corta, no cuenta) | Cada carrera por `trayecto`, ≥ 1,8 u y ≥ 4 u/s; Tin f186–f203 pide ≥ 2,4 u |
| Rival tapa caras o cabezas (E4, E5, b1, b2) | K84, K104, K170, cruce, K640, K724 | Carril libre 1,1 u; separación en z de 0,2 u y lateral de 0,5 u si avisa; E4/E5 limpios en f236–f289 |
| Armas que se cruzan (M3 del short 4) | Solo hay un compás y el golpe doble de f640 es sin armas | Lados opuestos; ninguna punta cruza a la otra |
| Saltos de posición (M2 del short 5) | Recolocaciones: Tin f84–f90, rival en el cruce | Todos tapados por un movimiento o por el borde; M2 de 0,36 u |
| Patinaje y carrera hacia atrás | Tropiezo f322–f332, salida f806–f819 | Pasos de `camina`, no deslizamiento; pie de apoyo ≤ 0,10 u |
| Giros de un solo fotograma | El gesto de f204–f215 y los de la cabeza de Tan | Mínimo 3 f por giro |
| Inclinación excesiva de Tin (b2 del short 5) | Tin al clavar el compás | Inclinación del torso a la mitad de la del short 5 |
| Objeto que cae pequeño (b1 del short 5) | Paraguas, asterisco, galaxias | Paraguas ≥ 40 px; asterisco ≥ 40 px |
| Cuerpo tendido casi negro (b4/b3) | Rival caído f271–f279 (cae al aterrizar) | Contorno claro en el lado B: lo mide fotografía |
| Polvo que parece rueda (b5 del short 4) | No hay polvo en el lado B | B5 |
| Estrella sobre una cara | K84, K318, K640 | La estrella va en el punto real del contacto; ninguna sobre una cara |
| Rival «tapa» el sonido o el golpe de f318 | K318 | El contacto cae un fotograma después de la última sílaba del pedido |
| Una acción por toma / varias cosas a la vez | f290–f317 (Tan, Tin y rival se mueven) | Solo una es de primer plano: Tan |

### 4.15 Lo que pido a fotografía, sonido, edición y continuidad

**Fotografía:**
(1) cámara que no deje a la pata del compás cruzar una cabeza (4.6); (2) que el aro, al pasar por los cuerpos, convierta
el trazo por la parte que ya cruzó, y que ninguna cara quede bajo el borde (4.4); (3) planta en el tramo 4 en la que se
vean los cuadros y que **el hueco entre el rival y el punto se lea** (se prueba sin sonido); (4) la casilla de la cifra
**fuera de los carriles de Tin y Tan** y sin nada entre f343 y f472; (5) la cota abierta y el asterisco fuera del pasillo
de la firma; (6) grosor de la línea fina de los tres personajes **según la hoja aprobada**; (7) el telescopio de la
portada de cierre, si se decide dibujarlo; (8) contraste del rival en fucsia sobre el azul **al desvanecerse**: los hilos
de humo y el rizo deben leerse hasta f819.

**Sonido:** el sonido del lado B es de **clic de instrumento y lápiz sobre papel**, no golpe de cartón (los de cartón quedan
en el lado A). Puntos de sincronía: sonido del golpe en K o en K−1 (estudio de Keter); **roce de lápiz de 6 f** en cada línea de
construcción (K−13 a K−7); manos del rival agarrando el borde (f30, f34); rizo y madeja al asomar (f34–f37); implosión
(f258–f269); clic de aterrizaje en f273 y f275; giro del compás entre f296 y f340, con una subida de la velocidad a los
22 f; **roce, no golpe, en f790**; humo de contorno en f806–f819 (aire seco, no «goma»); asterisco (`asterisco_tic`) en f820; clic
de la casilla en f826 y f832; paraguas y `papel_rasga` en f566–f583. **Silencio de música en f318–f357 y f782–f799:** el
golpe de f318 se oye aunque la música calle.

**Edición y continuidad:**
(1) **Cifra:** la dirección la hace entrar en f358 «cuando se dice», pero con ≈ 6,8 f por sílaba «ninety-three» cae en
≈ f370–f390 y f358 coincide con «about»; confirmar con la voz real. (2) El lápiz pasa de la mano de Tan (f10–f29) a la de
Tin (f46 en adelante): pido que el corte del gancho cubra ese paso, como en los shorts 4 y 5. (3) El rival y el número de
siembras (9.3, avisos 1 y 2). (4) A8: dos fotogramas, f263 y f869. (5) **El «a dos» se firma con la prueba de 2 s** (4.1).

**Pendientes de otros (no los resuelvo):** hojas de plano técnico sin aprobar (Creador de personajes y dueño); enmienda de la
ficha del rival (dueño); solicitud de cambio de la firma de cierre (Generador y dueño); caída de objeto del short 5
(producción); decisión sobre el telescopio en el cierre (director creativo).
