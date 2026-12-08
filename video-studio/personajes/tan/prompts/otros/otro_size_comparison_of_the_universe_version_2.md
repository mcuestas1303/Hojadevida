<!-- Copia archivada. Se edita en proyectos/2026-12-05_tin_y_tan_size_comparison_of_the_universe/02_prompt/prompt.md y se vuelve a archivar. -->
# Prompt de video para redes — Size Comparison of the Universe (versión 2)

Paquete del Generador de prompts para la versión 2 del piloto largo de Tin & Tan. La orden es
`comercial/2026-12-08_orden_piloto_universo_v2.md` (v1.2); la curva es `partitura_emocional.md` y `partitura.json`
(director creativo); la hoja ejecutable es `../receta.json`. Este prompt dice lo mismo en prosa, tramo por tramo.
**Si este texto no coincide con la partitura o con la receta, mandan ellas y se avisa al Generador.** Los fotogramas
son objetivos a 30 f/s: los finales salen de la toma de voz, que va antes del render. La coreografía fina (`accion`) y
el sonido son de Producción. El prompt de la versión 1 está en `v1/prompt.md`.

## 1. Ficha técnica

- **Proyecto:** 2026-12-05_tin_y_tan_size_comparison_of_the_universe
- **Tipo:** otro
- **Número:** —
- **Serie:** ninguna
- **Objetivo de aprendizaje:** no aplica
- **Generador:** ninguno: dibujo por código con el motor de acción (`motor_de_accion/`, `FORMATO=16x9`), imágenes integradas de dominio público o CC BY y voz de Gemini en el nivel gratuito (Tin = Puck, Tan = Kore), generada por Producción con `herramientas/voz_gemini.py`
- **Aspecto:** 16:9
- **Duración total:** 88,4 s (objetivo 2 652 fotogramas a 30 f/s; tolerancia 80 a 90 s, tope duro 2 700 fotogramas (Motor, 2026-12-08); se recalcula con la toma de voz)
- **Resolución de borrador:** 960x540 a 30 f/s
- **Resolución final:** 1920x1080 a 30 f/s, H.264
- **Precio por segundo:** 0 (render propio y voz gratuita; 0 créditos)
- **Intentos estimados por toma:** 1
- **Código previsto:** TIN-EN-L-001, versión 2; recortes verticales TIN-EN-S-007 a TIN-EN-S-010
- **Publicación:** la decide el dueño después de ver la pieza; la hace el Manager de redes

## 2. Elenco

| Personaje | Papel en este video | Vestuario | Referencia que se sube |
|---|---|---|---|
| @tan | Pregunta y apuesta (diez líneas). Atrapa el lápiz al abrir y se lo pasa a Tin a la vista; abre y coloca al rival con toques de fuerza 1; lo aparta con un agarre en la parada 4; pide la suscripción con una palabra en el tramo 10; saca la moneda, dobla la hoja y lanza el lápiz al cerrar | Base, paleta del espacio (tinta clara sobre negro) | personajes/tan/referencias/ y `canales/nostalgia-tin-y-tan/pruebas/2026-12-05_piloto_universo_creador/hoja_vuelo_y_acciones_del_rival.jpg` |
| @tin | Responde (diez líneas). Lleva el lápiz en vuelo y nunca golpea con él: cierra cada salto con la mano libre; traza la Nube de Oort a puntos; da el único remate y dice la respuesta | Base, paleta del espacio | personajes/tin/referencias/principal_tin_y_tan.png y la misma hoja de vuelo |
| @duda | El rival. Crece por escalones cuando una escala no se puede sentir (≈ 1,4 en la parada 4; 1,5 en la Nube de Oort) y cede cuando la equivalencia se siente; empuja a Tin en el paso de Marte y a Tan en la parada 2. Nunca remata y no se borra: tras el remate implosiona y queda pequeño, quieto y atrás. Sin nombre en pantalla ni en voz (la voz lo llama «that scribble») | Fucsia `#FF2BD6` sobre negro, contorno solo en la silueta exterior | personajes/duda/referencias/hoja_v2_2026-11-26.png y la misma hoja de vuelo |

Técnica de los tres: en los tramos 1 a 9 y en el 10 hasta el cruce, como en la versión 1 (trazo de palitos con borde de
tijera); desde el cruce, trazo de cuaderno con el mismo diseño (forma y proporciones), cabezas de la hoja clara y el rival en
tinta oscura `#2B2420`; el cuerpo en trazo de cuaderno tiene el visto bueno del Creador y queda como hipótesis que la
doble línea se lea en movimiento y al 15 % de alto. El cruce es dentro del mismo cuaderno (dueño: «Sí, mismo cuaderno»). Las poses y gestos de cada tramo, y los que faltan en el banco, están en `partitura.json` (`gesto` y
`gesto_falta_en_el_banco`). Ningún personaje sostiene una pose más de 1,5 s.

Objetos: `lapiz` (herramienta, nunca arma; cambia de mano siempre a la vista), `sonda_con_disco_dorado` (parada 5),
`moneda_dibujada` (tramos 10 y 11; sin nombre, país ni valor) y `figura_que_camina_a_lapiz` (tramo 11).

## 3. Idea en una línea

Si la galaxia cupiera en tu mano, ¿cuánto mediría todo lo que alcanzamos a ver? Tin y Tan persiguen la respuesta hacia
afuera: el rival crece cada vez que un tamaño no se puede sentir y cede cada vez que sí, hasta que la respuesta cabe en
una caminata.

## 4. Estilo global

La pieza se dibuja por código; este bloque fija el aspecto para el motor y para cualquier pieza que produzca el Creador.

```text
Hand-drawn stick figures flying through real space, then inside a drawn notebook page. Stops 1 to 9: characters are
flat, opaque, bold-outlined paper cut-outs with a thin white scissor edge, over real astronomy imagery (public domain
or CC BY, credited) or cardboard sheets with to-scale discs and dotted ink drawings; a produced drawing never imitates
a photograph. Fire and smoke on the Sun and the giant star; ink smoke on the rival when it grows. At frame 1884 the
page folds from right to left and the world becomes a pencil-drawn notebook; the three characters keep the same design
(shape, proportions) drawn in pencil with a slightly trembling double line, no scissor edge, with their light-page
heads (ink outline, visor and glasses visible); Tin and Tan keep their colours and the rival turns dark ink #2B2420. Marks made on the
page stay until the last frame. Black space, no lens flare, no glow on characters. One accent colour: the rival's
magenta #FF2BD6 (until the fold). 16:9, 1920x1080, 30 fps. Opening and closing frame: flat paper tone #F3E9D2, no border, no texture.
```

**Negativo global:**

```text
pure white full-screen frame, more than 3 flashes per second, a flash or light burst at the fold, logos, brand names,
real people, flags, watermark, any number on screen other than "≈ 20 km", any year or source on screen, text not listed
in section 12, photo-realistic characters, pencil used as a weapon, the rival erased or mocked, a threatening rival,
a visible edge or wall of the universe, a centre point or light burst in the final shot, a still final shot
```

## 5. Escenarios

- **tono_plano:** cuadro lleno de `#F3E9D2`, sin borde, textura, rayas ni margen. Solo en la apertura (f0–f5) y al final del cierre.
- **espacio_cercano:** negro con la Tierra abajo (se integra NASA SVS 4550), luego Júpiter y el Sol como discos a escala producidos.
- **espacio_estelar:** la estrella gigante producida; el sistema solar con heliopausa (se integra NASA SVS 4790, sin el rótulo de fecha); la Nube de Oort a puntos, en tinta, nunca fucsia.
- **espacio_galactico:** Vía Láctea (se integra ESO eso1339g, transformada, con «illustration»); Grupo Local producido con Andrómeda de inserto (ESA/Hubble heic2501a); Laniakea a trazos de cuaderno.
- **campo_profundo:** universo observable (ESA/Webb weic2209a reducido, o producido si no pasa el contraste que mide Producción).
- **cuaderno:** desde el cruce del tramo 10: el mundo a lápiz sobre la hoja; la marca del choque y el pliegue del doblez se quedan hasta el final.

**Real y dibujado:** los pasos de lámina de la versión 1 siguen (`real_y_dibujado` en la receta), siempre con un gesto
a la vista. **El único cambio de técnica (A17) es el cruce del tramo 10**, por doblez de la hoja, sin luz ni destello.

**Tamaño del sujeto:** cada tramo trae el suyo (alto del personaje ÷ alto del cuadro). Acción 35 a 45 %, emoción 50 % o
más, abierto solo para mostrar escala; tres tamaños o más en el video.

## 6. Tomas

Una toma por tramo de la partitura. «Voz» remite al número de línea de la receta; el estilo de cada línea es el de la
partitura, letra por letra. La jugada es la de la orden; Producción la baja a fotogramas con el banco.

### Toma 1 — Apertura: la pregunta en la mano

- **Duración:** 5,3 s
- **Personajes:** @tan, @tin, @duda
- **Método:** edición
- **Escenario:** tono_plano y espacio_cercano
- **Encuadre:** sujeto al 50 % del alto del cuadro; bloque B1, fotogramas 0 a 159
- **Cámara:** estable, acompaña a los personajes (ritmo: sostiene; intensidad 3 de 5; objetivo de 3 golpes de imagen por 10 s)
- **Acción:** Hay una pregunta que te toca a ti: si la galaxia cupiera en tu mano, cuánto mediría todo lo que alcanzamos a ver. Jugadas de la orden: sin golpe. La imagen dice lo que la voz no: la mano abierta de Tan, vacía: el lugar donde al final va a caber la galaxia. Técnica: trazo con borde de tijera sobre fondo real o láminas. Pedidos del canal: A16, A17, A18.
- **Audio:** Tan, línea 1 (curious, leaning in, desde f8): "If our galaxy fit in your hand, how big is everything we can see?"
- **Referencia:** —

### Toma 2 — Parada 1: la Tierra

- **Duración:** 8,6 s
- **Personajes:** @tan, @tin, @duda
- **Método:** edición
- **Escenario:** espacio_cercano
- **Encuadre:** sujeto al 38 % del alto del cuadro; bloque B1, fotogramas 159 a 416
- **Cámara:** acompaña la acción; cortes más cortos (ritmo: acelera; intensidad 4 de 5; objetivo de 4 golpes de imagen por 10 s)
- **Acción:** El rival retrocede cada vez que un tamaño se puede sentir, y el primero se siente: dar la vuelta a la Tierra en avión. Jugadas de la orden: Tan: Tan coloca al rival con la mano; Tin: Tin, con la mano libre; la Tierra queda abajo. La imagen dice lo que la voz no: el rival, de su tamaño, retrocediendo con cada golpe en el momento en que la Tierra queda abajo: la regla se ve cumplirse en el mismo tramo. Técnica: trazo con borde de tijera sobre fondo real o láminas. Pedidos del canal: A7, A16, A17, A18.
- **De fondo (guiños; nunca en voz, subtítulo, tarjeta, título ni descripción; sin marca, logotipo ni nombre; no reciben golpes):** telescopio dorado de espejo hexagonal, lejos, tercio superior derecho, lejos, a la vista de f350 a f410 (45 fotogramas o más), en el plano el del despegue.
- **Tamaño del rival:** de_su_tamano (≈ 1,25)
- **Audio:** Tan, línea 2 (playful, conspiratorial, desde f161): "That scribble backs off whenever you can feel a size." · Tin, línea 3 (confident, punchy, desde f270): "Earth by passenger jet, nonstop: almost two days to fly around."
- **Referencia:** —

### Toma 3 — Paso de Marte: la apuesta

- **Duración:** 4,2 s
- **Personajes:** @tan, @tin, @duda
- **Método:** edición
- **Escenario:** espacio_cercano
- **Encuadre:** sujeto al 35 % del alto del cuadro; bloque B1, fotogramas 416 a 542
- **Cámara:** estable, acompaña a los personajes (ritmo: sostiene; intensidad 3 de 5; objetivo de 4 golpes de imagen por 10 s)
- **Acción:** Apuesta tú: el mismo avión alrededor de un planeta más ancho, días o semanas. Jugadas de la orden: el rival: el rival empuja a Tin en vuelo (paso de Marte); Tan: Tan recoloca al rival en vuelo. La imagen dice lo que la voz no: el rival estorbando en pleno vuelo mientras pasan objetos reales del camino, que nadie nombra. Técnica: trazo con borde de tijera sobre fondo real o láminas. Pedidos del canal: A7, A16, A17, A18.
- **De fondo (guiños; nunca en voz, subtítulo, tarjeta, título ni descripción; sin marca, logotipo ni nombre; no reciben golpes):** descapotable rojo con maniquí, fondo, cruza de izquierda a derecha por debajo de la línea de vuelo, detrás de la acción, a la vista de f420 a f467 (45 fotogramas o más), en el plano primero del tramo (f416–f477): el rival empuja a Tin; camioneta angular con banderín genérico, dibujada a lápiz, fondo, tercio inferior izquierdo, quieta sobre un Marte pequeño que pasa, detrás de la acción, a la vista de f487 a f535 (45 fotogramas o más), en el plano segundo y posterior del tramo (f477–f542): Tan recoloca y lanza la apuesta.
- **Tamaño del rival:** de_su_tamano (≈ 1,25)
- **Audio:** Tan, línea 4 (teasing, quick, desde f418): "Same jet, bigger planet: days or weeks? Place your bet."
- **Referencia:** —

### Toma 4 — Paradas 2 y 3: Júpiter y el Sol

- **Duración:** 7,7 s
- **Personajes:** @tan, @tin, @duda
- **Método:** edición
- **Escenario:** espacio_cercano
- **Encuadre:** sujeto al 35 % del alto del cuadro; bloque B1, fotogramas 542 a 772
- **Cámara:** acompaña la acción; cortes más cortos (ritmo: acelera; intensidad 4 de 5; objetivo de 4 golpes de imagen por 10 s)
- **Acción:** El avión sigue alcanzando: semanas para Júpiter, más de seis meses para el Sol; Tin y Tan van ganando. Jugadas de la orden: el rival: el rival empuja a Tan con las manos abiertas; Tan: Tan coloca; Tin: Tin, con la mano libre; Júpiter se vuelve un punto junto al Sol. La imagen dice lo que la voz no: la Tierra de cartón al lado de Júpiter y luego Júpiter vuelto un punto junto al Sol, con sus llamas: cuánto más ancho es cada uno, sin número. Técnica: trazo con borde de tijera sobre fondo real o láminas. Pedidos del canal: A4, A7, A16, A17, A18.
- **Tamaño del rival:** de_su_tamano (≈ 1,25)
- **Audio:** Tin, línea 5 (dry, amused, desde f544): "Weeks, not days, just to circle Jupiter one single time." · Tan, línea 6 (impressed, rising, desde f661): "And the Sun? More than six months without ever landing."
- **Referencia:** —

### Toma 5 — Parada 4: una estrella gigante

- **Duración:** 7,8 s
- **Personajes:** @tan, @tin, @duda
- **Método:** edición
- **Escenario:** espacio_estelar
- **Encuadre:** sujeto al 50 % del alto del cuadro; bloque B2, fotogramas 772 a 1007
- **Cámara:** se detiene y se acerca despacio (ritmo: frena; intensidad 4 de 5; objetivo de 3 golpes de imagen por 10 s)
- **Acción:** El avión deja de servir: no vivirías para terminar una vuelta, y por eso el rival crece. Jugadas de la orden: el rival: aguanta el primer toque y crece a ≈ 1,4 dentro del plano, con onda y humo de tinta; Tan: Tan lo aparta con las manos; aparta, no estrella. La imagen dice lo que la voz no: el Sol vuelto un punto junto a la estrella y el rival creciendo con una onda y humo de tinta: la causa (la regla falló) y el efecto en el mismo plano. Técnica: trazo con borde de tijera sobre fondo real o láminas. Pedidos del canal: A4, A6, A7, A16, A17, A18.
- **Tamaño del rival:** de_su_tamano (≈ 1,25) → crecido (≈ 1,4)
- **Audio:** Tin, línea 7 (cocky, expecting yes, desde f774): "Same jet, one lap around a giant star? Easy, right?" · Tan, línea 8 (slow, stunned, desde f912): "You would not live long enough to finish one lap."
- **Referencia:** —

### Toma 6 — Parada 5: la heliopausa

- **Duración:** 8,1 s
- **Personajes:** @tan, @tin, @duda
- **Método:** edición
- **Escenario:** espacio_estelar
- **Encuadre:** sujeto al 40 % del alto del cuadro; bloque B2, fotogramas 1007 a 1251
- **Cámara:** estable, acompaña a los personajes (ritmo: sostiene; intensidad 3 de 5; objetivo de 4 golpes de imagen por 10 s)
- **Acción:** Regla nueva porque la anterior falló: tu propia vida; una sonda tardó casi 35 años en cruzar hasta aquí. Jugadas de la orden: Tan: Tan coloca antes del gancho; Tin: Tin, con la mano libre; el golpe entra y el rival sigue crecido. La imagen dice lo que la voz no: la sonda cruzando sola y pequeña, y el rival que recibe el golpe sin achicarse: la regla nueva todavía no alcanza. Técnica: trazo con borde de tijera sobre fondo real o láminas. Pedidos del canal: A7, A16, A17, A18.
- **Tamaño del rival:** crecido (≈ 1,4)
- **Audio:** Tin, línea 9 (determined, regrouping, desde f1009): "It grew. So we need a new ruler: your own lifetime." · Tan, línea 10 (steady, storytelling, desde f1128): "Born the day Voyager 1 launched? Almost thirty-five when it crossed here."
- **Referencia:** —

### Toma 7 — Parada 6: la Nube de Oort

- **Duración:** 6,3 s
- **Personajes:** @tan, @tin, @duda
- **Método:** edición
- **Escenario:** espacio_estelar
- **Encuadre:** sujeto al 20 % del alto del cuadro; bloque B2, fotogramas 1251 a 1440
- **Cámara:** se detiene y se acerca despacio (ritmo: frena; intensidad 2 de 5; objetivo de 0 golpes de imagen por 10 s)
- **Acción:** Aquí ninguna regla alcanza: nadie vivo verá llegar esa sonda y nadie ha visto esta nube; el rival llega a su tope. Jugadas de la orden: Tin: Tin traza la nube a puntos, sobre el aire; no golpea; el rival: nadie responde y llega a 1,5. La imagen dice lo que la voz no: la nube hecha de puntos, no de línea continua: es una hipótesis, nadie la ha visto; y el rival en su tamaño máximo, humeando quieto. Técnica: trazo con borde de tijera sobre fondo real o láminas. Pedidos del canal: A4, A16, A17, A18.
- **Tamaño del rival:** crecido (≈ 1,4) → 1,5, su tope, solo aquí
- **Audio:** Tin, línea 11 (quiet, sober, desde f1253): "No one alive today will watch that probe arrive." · Tan, línea 12 (hushed, wondering, desde f1339): "And this cloud out here? Nobody has ever seen it."
- **Referencia:** —

### Toma 8 — Parada 7: la Vía Láctea

- **Duración:** 7,3 s
- **Personajes:** @tan, @tin, @duda
- **Método:** edición
- **Escenario:** espacio_galactico
- **Encuadre:** sujeto al 42 % del alto del cuadro; bloque B3, fotogramas 1440 a 1660
- **Cámara:** acompaña la acción; cortes más cortos (ritmo: acelera; intensidad 4 de 5; objetivo de 6 golpes de imagen por 10 s)
- **Acción:** Con la luz como vehículo y tu vida como regla, la galaxia vuelve a sentirse: más de mil vidas como la tuya. Jugadas de la orden: Tan: dos toques de Tan; Tin: Tin cierra con la mano libre; el rival cede un escalón y sigue crecido. La imagen dice lo que la voz no: la galaxia entera a medio cuadro y los tres diminutos delante; el rival cede un escalón justo cuando la frase termina. Técnica: trazo con borde de tijera sobre fondo real o láminas. Pedidos del canal: A7, A16, A17, A18.
- **Tamaño del rival:** 1,5 → crecido (≈ 1,4)
- **Audio:** Tin, línea 13 (defiant, fired up, desde f1442): "Then forget the probe. Let us ride a beam of light." · Tan, línea 14 (bold, landing it, desde f1554): "Our galaxy still costs you over a thousand lifetimes."
- **Referencia:** —

### Toma 9 — Paradas 8 y 9: el Grupo Local y Laniakea

- **Duración:** 5,5 s
- **Personajes:** @tan, @tin, @duda
- **Método:** edición
- **Escenario:** espacio_galactico
- **Encuadre:** sujeto al 35 % del alto del cuadro; bloque B3, fotogramas 1660 a 1826
- **Cámara:** acompaña la acción; cortes más cortos (ritmo: acelera; intensidad 4 de 5; objetivo de 13 golpes de imagen por 10 s)
- **Acción:** Ya entendiste la regla; ahora solo se siente: dos saltos seguidos, casi sin palabras. Jugadas de la orden: Tan: Tan coloca, en ráfaga; Tin: Tin, con la mano libre, en ráfaga. La imagen dice lo que la voz no: la Vía Láctea como un punto entre sus vecinas y luego un hilo entre miles: dos saltos de escala que la voz solo nombra. Técnica: trazo con borde de tijera sobre fondo real o láminas. Pedidos del canal: A7, A16, A17, A18.
- **Tamaño del rival:** crecido (≈ 1,4) → de_su_tamano (≈ 1,25)
- **Audio:** Tin, línea 15 (fast, breathless, desde f1662): "Past our neighbors, the Local Group; then Laniakea, the supercluster around us."
- **Referencia:** —

### Toma 10 — Antes del remate: la moneda y el doblez

- **Duración:** 5,8 s
- **Personajes:** @tan, @tin, @duda
- **Método:** edición
- **Escenario:** campo_profundo y cuaderno
- **Encuadre:** sujeto al 55 % del alto del cuadro; bloque B4, fotogramas 1826 a 2000
- **Cámara:** se detiene y se acerca despacio (ritmo: frena; intensidad 3 de 5; objetivo de 2 golpes de imagen por 10 s)
- **Acción:** Vuelve la pregunta del principio, ahora en tu mano: esta moneda es toda la galaxia. Jugadas de la orden: sin golpe. La imagen dice lo que la voz no: la hoja que se dobla y deja a los tres dentro del cuaderno, y la galaxia entera convertida en una moneda sobre la palma. Técnica: como en la versión 1 hasta f1884; ahí la hoja se dobla y los tres pasan a trazo de cuaderno. Pedidos del canal: A16, A17, A18.
- **Tamaño del rival:** de_su_tamano (≈ 1,25)
- **Audio:** Tan, línea 16 (slow, inviting, desde f1828): "Last jump. Subscribe, then hold out your hand: this coin is our galaxy."
- **Referencia:** —

### Toma 11 — Parada 10: el remate

- **Duración:** 7,2 s
- **Personajes:** @tan, @tin, @duda
- **Método:** edición
- **Escenario:** cuaderno
- **Encuadre:** dos tamaños: 18 % (abierto: el remate, la escala, la cifra y la caminata) y después 52 % (la reacción de Tin y Tan); bloque B4, fotogramas 2000 a 2217
- **Cámara:** casi quieta; un solo movimiento lento (ritmo: frena casi a cero; intensidad 5 de 5; objetivo de 2 golpes de imagen por 10 s)
- **Acción:** La respuesta: con la galaxia como moneda, todo lo que alcanzamos a ver mide unos 20 km; casi cuatro horas a pie. Jugadas de la orden: Tin: el único; Tin, con la mano libre. El rival choca contra la hoja, implosiona y queda diminuto y atrás. La imagen dice lo que la voz no: la moneda quieta y grande sobre la hoja mientras todo lo demás se achica: es la unidad de medida; una figura a lápiz recorre paso a paso lo que la cifra dice, y el rival, implosionado, queda más chico que la moneda. Técnica: trazo de cuaderno sobre la hoja. Pedidos del canal: A5, A6, A7, A8, A16, A17, A18.
- **La moneda:** en el plano abierto va como objeto propio sobre la hoja, quieta, de 12 % del alto del cuadro o más (en la mano de Tan solo en el tramo 10); el rival, después del remate, queda más chico que la moneda (≈ 0,35).
- **Tamaño del rival:** de_su_tamano (≈ 1,25) → pequeno (≈ 0,35), después del remate
- **Audio:** Tin, línea 17 (slow, awed, quiet, desde f2043): "Everything we can see: about twenty kilometers. Almost four hours on foot." Silencio escrito: silencios escritos: 0,4 s de silencio total antes del remate (f2000–f2012); la voz entra en f2043, 45 fotogramas (1,5 s) después del fin de la línea anterior (f1998); tras la voz, 1,0 s de silencio de voz para la reacción (f2187–f2217); el fondo sigue debajo salvo en el silencio total.
- **Referencia:** —

### Toma 12 — Cierre con voz

- **Duración:** 7,6 s
- **Personajes:** @tan, @tin, @duda
- **Método:** edición
- **Escenario:** cuaderno
- **Encuadre:** sujeto al 50 % del alto del cuadro; bloque B4, fotogramas 2217 a 2445
- **Cámara:** estable, acompaña a los personajes (ritmo: sostiene; intensidad 3 de 5; objetivo de 1 golpes de imagen por 10 s)
- **Acción:** Somos pequeños y somos parte de eso; hasta ahí alcanzamos a ver. Y queda una pregunta para ti. Jugadas de la orden: sin golpe. La imagen dice lo que la voz no: la marca del choque y el doblez de la hoja siguen ahí, y el rival pequeño no se ha ido: nada se borra. Técnica: trazo de cuaderno sobre la hoja. Pedidos del canal: A8, A16, A17, A18.
- **Tamaño del rival:** pequeno (≈ 0,35)
- **Audio:** Tan, línea 18 (soft, settled, desde f2219): "That's as far as we can see from Earth." · Tin, línea 19 (warm, smiling, desde f2278): "We are small. And we are still part of it." · Tan, línea 20 (bright, curious, desde f2369): "So which of those sizes could you actually feel?"
- **Referencia:** —

### Toma 13 — Plano final

- **Duración:** 6,9 s
- **Personajes:** @tan, @tin, @duda
- **Método:** edición
- **Escenario:** cuaderno y tono_plano
- **Encuadre:** sujeto al 15 % del alto del cuadro; bloque B4, fotogramas 2445 a 2652
- **Cámara:** estable, acompaña a los personajes (ritmo: sostiene; intensidad 3 de 5; objetivo de 1 golpes de imagen por 10 s)
- **Acción:** Los dos siguen juntos, pequeños y enteros, mientras la pregunta queda en el aire y el lápiz vuelve a irse. Jugadas de la orden: sin golpe. La imagen dice lo que la voz no: la hoja entera con su daño acumulado alejándose, y los dos que siguen el lápiz con el cuerpo. Técnica: trazo de cuaderno sobre la hoja. Pedidos del canal: A8, A16, A17, A18.
- **Audio:** sin voz: silencio de voz escrito de 6,9 s (todo el plano); el sonido no calla.
- **Referencia:** —

## 7. Audio

- **Voz:** Gemini `gemini-3.8-flash-tts`, nivel gratuito; Tin = Puck, Tan = Kore. Las 20 líneas en **un solo pedido**, los dos juntos y en orden, cada una con su estilo; si el servicio no lo devuelve entero, por bloque (cuatro pedidos, el tope), nunca por frase. La toma no se recorta al ras, no se reordena ni se pega con otra. Cada línea dura 2 s o más. El texto no lleva secretos del universo ni datos personales.
- **Música:** la del canal más el fondo sostenido que pide la orden (Producción; 0 créditos).
- **Efectos:** un efecto por golpe, pegado a su fotograma; lista por tramo en `partitura.json`.

## 8. Montaje

Cuatro bloques recortables: B1 f0–f772 (tramos 1 a 4), B2 f772–f1440 (5 a 7), B3 f1440–f1826 (8 y 9), B4 f1826–f2652
(10 a 13). En cada frontera los tres están en el aire y el lápiz cambia de mano por el aire (`firma_en_recortes`).
Los recortes 9:16 se vuelven a renderizar con su cámara; no se sacan del centro del 16:9. Los recortes 008 y 009 tienen
un pendiente de texto (sección 10 del brief): no bloquea el largo.

## 9. Presupuesto

| Concepto | Cantidad | Costo |
|---|---|---|
| Segundos generados (tomas × intentos) | 0 | 0 créditos |
| Keyframes | 0 | 0 créditos |
| Voz gratuita | 20 líneas, 1 a 4 pedidos | 0 créditos |
| **Total estimado** | | 0 créditos; el costo es de tokens y tiempo (orden, sección 7) |

## 10. Restricciones críticas

```text
CRITICAL: the only number written on screen is "≈ 20 km"; no other figure, year or source appears on screen.
CRITICAL: only the text listed in section 12 appears on screen; no logos, brand names, real people, flags or watermarks.
CRITICAL: the characters keep the same design and proportions in every shot; only the drawing technique changes, once, at the fold (Tin and Tan keep their colours; the rival goes from magenta to dark ink #2B2420).
CRITICAL: the pencil is a tool, never a weapon; it changes hands only on screen; Tin strikes with his free hand.
CRITICAL: one finishing blow in the whole piece; the rival is never erased, never mocked and never lands a finishing blow.
CRITICAL: the rival changes size inside a shot, never between shots; before the finishing blow it never gets smaller than about 1.25.
CRITICAL: no character holds a pose longer than 1.5 s; the final shot keeps moving and the sound never goes silent.
CRITICAL: never a pure white full-screen frame; never more than 3 flashes per second; no flash at the fold.
CRITICAL: the background winks are never named in voice, subtitles, labels, title, cover or description.
```

## 11. Gancho, ritmo y cierre

- **Gancho (0 a 5,5 s):** la pregunta abierta, dicha por Tan dentro del primer segundo, con su mano vacía en cuadro.
- **Ritmo:** el de la partitura, tramo por tramo. Dos caídas (tramos 5 y 7) y dos subidas (4 y 8); una ráfaga (tramo 9); el tramo 10 frena antes del pico.
- **Apuestas:** dos («Place your bet», tramo 3; «hold out your hand», tramo 10).
- **Remate (tramo 11):** 0,4 s de silencio total, el golpe, la cifra y hasta 1,5 s de silencio de voz para la reacción.
- **Cierre (tramos 12 y 13):** calidez, una sola pregunta para comentar y el lápiz que se va; empalma con el lápiz que llega en el fotograma 0.

## 12. Texto en pantalla y sistema de diseño

Todo lo que se lee en pantalla, y nada más:

| Texto | Dónde | Regla |
|---|---|---|
| `Size Comparison` / `of the Universe` | portada, f7 | dos renglones |
| `≈ 20 km` | tramo 11, con la línea 17 | **la única cifra escrita** (A15) |
| `Heliopause` | tramo 6 | rótulo de nombre, pequeño |
| `Oort Cloud` | tramo 7 | rótulo de nombre, a puntos |
| `illustration` | tramo 8, sobre la imagen de la Vía Láctea | obligatorio |
| `Observable universe` | tramo 11 | rótulo de nombre, pequeño |
| Subtítulos en español | todo el video | traducen la voz; cantidades con letras; texto en `receta.json`, campo `es` |

Tipografía y colores de tarjeta: los de la versión 1 (Inter, tinta clara sobre oscuro, a la retícula). Los rótulos de
nombre son decisión del Generador y se quitan si el director creativo los ve de más.

## 13. Sonido

Lo llena Producción con la partitura. Topes: sonido callado 5 % del tiempo o menos y 1,5 s seguidos o menos; silencio
de voz de 1,5 s o menos fuera de los escritos (0,4 s antes del remate, hasta 1,5 s después de la cifra y 6,9 s en el
plano final, con el sonido sin callar).

## 14. Motor y revisión

`cruzar_orden.py --receta` y `validar_prompt.py` antes de entregar (Generador). Producción: `control_previo.py` con los
topes, firmas de las cinco columnas de la partitura antes de producir, medida en seco, `control_de_voz.py` sobre la
toma, `partitura_medida.py` sobre la pieza y `puerta_de_presentacion.py` en PASA antes de mostrarla.
