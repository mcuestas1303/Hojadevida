# Solicitud de cambio: estela de vuelo (2026-12-05)

- **Pidió:** el dueño, en la conversación del Equipo de producción audiovisual, al ver la prueba del bloque B del piloto del
  universo. Primero: «Me gusta». Después, textual: «Lo único es que se ve que van volando pero no hay nada que haga alusión a
  eso tipo como el aire q se ve salir de los cohetes me explico».
- **Estado:** aplicado en el motor de acción; se ve por primera vez en la prueba del bloque A. Falta que el dueño lo vea.
  **Costo: 0 créditos.** No se rehace la prueba del bloque B (era prueba de mecanismo; el piloto armado ya lo traerá).

## Qué cambia

Quien vuela por su cuenta (Tin y Tan) deja una **estela**: bocanadas que salen de los pies hacia atrás y se encogen hasta
desaparecer, sin gravedad. Es el mismo dibujo de polvo plano que ya usa el motor en las caídas, con el color de polvo de la
paleta en uso. **Corrección (continuidad, bloque A):** en la paleta «noche de tinta» ese polvo no es color papel sino azul
pizarra, ≈ RGB (90, 102, 144), con contorno claro.

**Color elegido por el dueño (2026-12-05):** se le mostró un mismo fotograma del bloque A con las dos opciones y respondió, textual:
«Papel». Desde ahora la estela usa el color de la línea de la paleta (color papel en «noche de tinta»), sin contorno. Fotografía
había recomendado lo mismo (el azul pizarra es el tono de la Tierra dibujada) y pide separarla de la mano de Tan, que también es
crema. La prueba del bloque A (firmada con la estela azul) no se rehace: el color nuevo se ve en el bloque C y en el piloto armado.

- En un viaje por escalas (`despedidoPorEscalas` con `siguen`) la llevan solos quienes siguen al despedido.
- En cualquier otro vuelo la declara el guion: `B.estela(q, f0, f1, [vx, vy])`.
- El rival despedido **no** lleva estela: no vuela, lo lanzaron; su movimiento lo dicen el giro y los calcos.

## Por qué este efecto y no otro (decisión del equipo, `manual/14`)

- **Qué comunica:** «este personaje se impulsa y avanza», aunque en pantalla casi no se desplace (en el viaje lo que se aleja
  es el fondo). Es la alusión que pidió el dueño: el escape del cohete.
- **Qué emoción busca:** empuje y velocidad; que el viaje se sienta como persecución y no como tres figuras colgadas.
- **Por qué bocanadas y no fuego o líneas de velocidad:** el fuego no pertenece a un cuaderno ni a muñecos de palitos y
  metería un color ajeno a la paleta; las líneas de velocidad sobre negro se confunden con las estrellas de los fondos reales. La bocanada
  ya existe en el lenguaje del canal.
- **Fundamento:** convención de oficio de la animación (rastro de polvo o humo tras quien corre o vuela). **Sin fuente de
  investigación releída:** queda marcado `[oficio]` en `manual/14_efectos_y_emocion.md`; si el comercial o el director
  creativo encuentran estudio, se cita ahí.
- **Con qué se verá:** retención en el tramo del viaje (curva de Studio, segundo a segundo) frente al resto del video.

## Qué toca de lo ya definido

| Qué | Efecto | Quién |
|---|---|---|
| Prueba del bloque B (firmada, sha `185abce6eca6`) | No se toca ni se rehace | — |
| Bloques A, C, D, E y el piloto armado | Llevan estela en todo vuelo de Tin y Tan | Producción |
| `despedidoPorEscalas` (molde del banco) | Cambia: quienes siguen dejan estela. Las piezas que lo usen vuelven a pedir firmas (vía 1) | Los cinco oficios, sobre el piloto armado |
| Animación: «vuelo de Tin y Tan todavía rígido» (observación del bloque B) | La estela ayuda pero no lo resuelve: el vaivén del cuerpo sigue pendiente | Director de animación |
| Sonido | La estela pide un soplo continuo durante el vuelo | Diseñador de sonido, en el piloto armado |
| Perfil emocional del piloto (`02_prompt/perfil_emocional.md`) | Añadir la fila del efecto | Director creativo / Generador |

## Dudas

Ninguna que detenga. Si al dueño le parece poca o mucha, se ajusta con dos números (tamaño y cadencia) sin tocar nada más.
