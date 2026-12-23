# Cotización: el cohete de juguete se vuelve real (video privado del dueño)

Pedido del Motor del 2026-12-22. Dueño, textual: «Pásaselo para q el cohete se convierta en uno real con fuego y luego que la cámara siga 3l cohete».

Es material privado con un menor. Este archivo no lleva imágenes ni fotogramas, solo el pedido, el costo y la ruta local. El video de origen está en la carpeta de subidas de Claude, en la PC del dueño. El resultado queda fuera del repositorio, en `Proyectos Claude/Banco de recursos externos/privado/cohete/`. No es una pieza del canal y no se publica.

Origen: 19,0 s, 30 fps, vertical (720x1546 a la vista), con audio. El pedal se pisa hacia los 13,5 s y el cohete sale a los ≈ 13,75 s. Entre 14 y 15 s es un punto en lo alto del cielo, y después la cámara sube y lo pierde. Los últimos ≈ 2 s son cielo y copas de árboles.

## Camino elegido: código propio sobre el video, más una sola imagen del cohete

1. **Hasta los 13,75 s no se toca nada.** El niño, la cancha y el sonido quedan como están. Se comprueba con programa, comparando píxel por píxel, que esa parte no cambió.
2. **El cohete real:** una sola imagen generada de un cohete metálico, hecha solo con texto (nano_banana_3, **0,75 créditos**). **No se sube nada del video**, porque la imagen no parte de ningún fotograma. Se recorta y se pega con código.
3. **El vuelo, de 13,75 a 19 s:** se sigue con programa el punto del cohete real y el movimiento de la cámara. El cohete metálico se pega ahí con su llama y humo por partículas, más una estela que queda fija en el cielo y se mueve con el paneo. Así, cuando la cámara sube, parece que lo sigue. **La llama y el humo nacen cuando el cohete ya va por encima de las copas de los árboles, lejos del niño.** Debajo de esa línea no se dibuja nada.
4. **La prolongación, ≈ 4 s:** se sigue subiendo sobre el último cielo con un paneo hecho por código. El cohete se achica entre las nubes, que pasan por delante, y la estela queda atrás. Total ≈ 23 s.
5. **Sonido:** encendido con soplido de fuego al despegar y rugido que se aleja y se apaga mientras sube. Va hecho por programa (`motor_de_accion/sonidos/sonido.py`) y mezclado sobre el audio original, que no se borra.

### Por qué no generar el video entero

Un modelo de video que toca toda la imagen rehace también al niño, y se deforma. Además habría que subir el video con el menor a un servicio externo. Con este camino el niño no pasa por ningún modelo y nada privado sale de la PC.

### Alternativa, solo si la prolongación por código no convence

Generar los ≈ 5 s finales con un modelo de video (seedance_2_6, **35 créditos**), partiendo del último fotograma, que es solo cielo y copas de árboles, sin el niño. **Para eso habría que subir ese fotograma a Higgsfield**, y el dueño tendría que aprobar esa subida aparte de los créditos. No va en la cotización principal.

## Costo

- **Créditos: 0,75** (una imagen, una sola generación). Saldo actual: 588,93.
- **Tokens: ≈ 180 mil (rango 150 a 230 mil). Tope: 230 mil**, con aviso al 80 % (≈ 185 mil).

| Paso | Tokens |
|---|---|
| Seguimiento del cohete y de la cámara, con medida | ≈ 40 mil |
| Recorte de la imagen, composición con llama, humo y estela, y prolongación | ≈ 60 mil |
| Sonido y mezcla | ≈ 20 mil |
| Controles (niño intacto hasta 13,75 s, nada de fuego bajo las copas, sonoridad) y una vuelta de los cinco oficios | ≈ 50 mil |
| Notas y entrega | ≈ 10 mil |

- **Máquina:** ≈ 15 a 20 min.

## Riesgos

- **El cohete pegado puede verse falso.** Por eso se iguala la luz, se agrega desenfoque de movimiento y el tamaño baja con la distancia. Si no convence, rehacerlo cuesta solo tokens, salvo que se pida otra imagen.
- **Las nubes de la prolongación salen del último cuadro**, que es una imagen quieta. Si se nota que es una foto, la alternativa es la de los 35 créditos.
- **El sonido por programa** suena correcto pero no idéntico a un cohete real. Si no alcanza, un efecto de biblioteca con licencia se cotiza aparte.
- **El niño:** no hay riesgo de deformación, porque ningún modelo lo toca. El control lo comprueba.

## Lo que pasó (2026-12-22)

- El dueño cambió de camino en esta conversación: «Genera de una sola vez el video para q no parezca asi por eso te decia q la cámara siga el cohete», «Hasta q se pierde en el cielo». Cuando le pregunté qué camino seguía, respondió «Hacelo con higgsfield», con el costo y la subida a la vista.
- Gasto: **56,75 créditos**. Son 0,75 de la imagen del cohete y 56 de una sola generación de 8 s con seedance_2_6, que parte del cuadro del despegue. **Se subió a Higgsfield solo ese cuadro**, con el niño de espaldas, y la imagen del cohete.
- Armado gratis: original reencuadrado a 9:16 hasta 13,97 s, más la parte generada; rampa ×3,5 donde el cohete parecía caer; ambiente original debajo y rugido desde que aparece el fuego.
- Revisión: tres vueltas cortas con los cinco oficios en un solo agente (≈ 71 mil tokens medidos; la conversación principal no se midió). Puerta: **PASA** sobre `b1e6f1a92ff6`. Nadie la oyó.
- Resultado: 21,0 s, fuera del repo, en `Banco de recursos externos/privado/cohete/cohete_v3.mp4`. No se publica.

## Vueltas 4 y 5 (2026-12-22 y 2026-12-23)

- Vuelta 4: el dueño dijo «se ve que el cohete se acerca a la cámara lo que te pedi es que la cámara se acerque al cohete». Arreglo en edición (empuje de cámara digital en el corte), 0 créditos. Puerta PASA (02914a308314). No le gustó: «lo que quiero es como si un dron lo comenzará a seguir hasta un punto q solo se aleja y no se ve».
- Vuelta 5: con el sí del dueño («Sí, 56 créditos») se generó una sola vez un clip de 8 s con seedance 2.6 que arranca del cuadro del cohete ya encendido (en ese cuadro no aparece nadie; es lo único que se subió). Se unió en el segundo 16,2; audio con fundido. Puerta PASA (a917be18a816), cinco oficios APROBADO; nadie lo oyó.
- Gasto acumulado del video: 112,75 créditos (0,75 imagen + 56 primer vuelo + 56 vuelo con dron). Saldo después ≈ 476,18.
- Lección: «la cámara sigue al cohete» era un plano de seguimiento tipo dron (la cámara sube, el suelo queda abajo). Un giro desde el piso o un zoom no lo dan; conviene preguntar con esas dos palabras antes de generar.
