# Qué jugada de pelea puede hacer cada uno

> **Versión 0.3 · 2026-12-08 · Creador de personajes.** Pedido del Motor por la regla del dueño «la pelea se integra a
> la explicación» (`MOTOR_DE_CONTENIDO.md`, 9f; textual en `REGLAS_CEREBRO.md`). Sale de las fichas de Tin, Tan y el
> rival: no añade rasgos, reparte las jugadas según lo que cada uno ya es. El Creador revisa con esta tabla cada fila
> «jugada · pega · recibe» de la orden de tanda. **Hipótesis del equipo; ninguna estadística la respalda todavía.**

## El reparto sale del papel de cada uno

- **Tan pregunta: abre y coloca.** Es la que pone al rival donde el dato lo necesita.
- **Tin responde: cierra.** El golpe que provoca la consecuencia (el dato) es suyo, como la respuesta.
- **El rival estorba:** empuja, crece y aguanta. Nunca remata y nunca es cruel.

| Jugada (arquetipo) | Tin | Tan | El rival | Por qué |
|---|---|---|---|---|
| Gancho ascendente | **Sí, es la suya** (es su «eureka»: el dato que levanta) | Solo si Tin no está en el plano | No | El golpe que despide al rival es la respuesta |
| Remate | **Sí** | A dúo con Tin | **Nunca** | El rival no se ensaña; Tin y Tan tampoco: un remate por pelea y ahí termina: el rival se borra o queda atrás, quieto y pequeño, según diga la orden del video (cómo sale el rival lo revisa el Generador contra la biblia). Después del remate nadie lo vuelve a tocar |
| Proyectil | **De tinta:** dibuja con el lápiz y lanza lo dibujado | De tinta, si Tin le pasa el trazo | Un cabo de su propia línea, corto | **El lápiz nunca es el proyectil** (ficha del rival: «el lápiz es herramienta y firma, no arma») |
| Agarre y lanzamiento | No (tiene el lápiz en la mano) | **Sí, es la suya** (es la que lanza el lápiz en la firma) | Solo aparta: agarra y suelta, no estrella | Tan coloca |
| Barrida o empujón | Sí | **Sí** | **Sí, es lo suyo** | Lo que el rival hace siempre: estorbar |
| Combo en el aire | Sí, da el último golpe | Sí, da los primeros | Recibe | Tin y Tan pelean juntos, nunca entre sí |
| Rebote contra la pared | Remata al rebote | **Lo provoca** | Recibe; crecido, el rebote rompe utilería | Abre Tan, cierra Tin |
| Crecer y ceder (solo el rival) | — | — | **Sí:** crecido aguanta un golpe sin moverse; cede (vuelve hacia su tamaño) cuando la respuesta llega | Crece mientras nadie responde. Cuándo y cuánto: sección «Qué está en juego» |
| Jab de colocación | Solo si Tan no está en el plano, y con la mano libre | **Sí, es la suya** | No | Colocar es de Tan; Tin lo hace cuando está solo, igual que Tan da el gancho cuando falta Tin |
| Trazo con el lápiz (no es golpe) | **Sí:** dibuja | **No:** lo atrapa, lo pasa y lo lanza en la firma, pero no dibuja con él | No | El lápiz es de Tin. Lo que Tan lanza es tinta que Tin ya dibujó (fila «Proyectil») |
| Patada giratoria | Al final de la lista (el muñeco es de perfil) | Igual | No | Riesgo de Producción |

**Para programas:** esta tabla está transcrita en `comercial/reparto_de_jugadas.json`, que usa
`herramientas/cruzar_orden.py`. Manda esta tabla; quien la cambie cambia el archivo en el mismo commit.

## El rival también juega, y el lápiz cambia de mano a la vista (2026-12-05)

Salió de revisar la orden del piloto del universo (`comercial/2026-12-05_orden_piloto_universo.md`):

- **En una pelea larga el rival estorba en al menos una de cada cuatro paradas** (empuja, aguanta crecido, crece). Si
  solo recibe, deja de ser pelea y se lee como paliza.
- **Crece donde nadie puede responder:** un dato que nadie ha observado es su parada. Crecido mide hasta 1,5.
- **Tin pega con la mano libre.** El lápiz va en la otra y nunca toca al rival.
- **El lápiz cambia de mano a la vista.** La firma dice que Tan lo atrapa al empezar y lo lanza al terminar
  (`canales/nostalgia-tin-y-tan/FIRMA_LAPIZ_BUMERAN.md`); en el cuerpo del video lo lleva Tin. Por eso hay dos relevos y
  los dos se ven: Tan se lo pasa a Tin después de atraparlo, y Tin se lo devuelve antes del lanzamiento. Nunca aparece
  en otra mano de un plano al siguiente.

## Qué está en juego: cuándo crece el rival y cuándo cede (2026-12-08)

Salió de revisar la orden de la versión 2 del piloto (`comercial/2026-12-08_orden_piloto_universo_v2.md`, sección 3).
**Visto bueno del Creador:** coincide con la ficha del rival («crece mientras nadie responde y cede con cada dato
comprobado»; «puede ganar un asalto»). Lo que la orden añade es qué cuenta como respuesta, y queda como regla:

| Qué | Regla | Por qué |
|---|---|---|
| Cuándo crece | Cuando la pregunta sigue sin respuesta **para quien mira**: un dato que nadie ha observado, o una escala que ninguna equivalencia logra hacer sentir | Una cifra que no se siente no responde |
| Cuándo cede | Cuando una equivalencia se siente **y está comprobada en la hoja de hechos del Motor** (cifra, supuesto y fuente; van en la descripción del video). En pantalla no hace falta tarjeta: `PARAMETROS.md` A15 deja una sola cifra escrita por video. Una comparación sin dato detrás no lo achica | La ficha dice «dato comprobado», no «frase bonita» |
| Cuánto crece | Por escalones, de ≈ 1,25 hasta **1,5 como tope**. Si el video lo hace crecer dos veces, la primera se queda por debajo (≈ 1,4) y el tope se guarda para la parada donde nadie puede responder | Si llega al tope a la primera, la segunda crecida no se ve |
| Cuánto cede | «Achicarse» antes del remate es **volver hacia ≈ 1,25**, nunca menos: sigue siendo más alto que Tin y Tan | Su tamaño es parte de cómo se le reconoce (ficha, «Tamaño») |
| Pequeño | **Solo después del remate:** queda atrás, quieto y pequeño (o se borra), según diga la orden. Nadie lo vuelve a tocar | Fila «Remate» |
| Cómo se ve el cambio | A la vista, dentro del plano, con su sonido. Nunca aparece con otro tamaño de un plano al siguiente | Igual que el lápiz: lo que cambia, se ve cambiar |
| Tono | Crece terco y juguetón, no amenazante: sin miedo ni vértigo. Tin y Tan no se burlan de él cuando cede | Ficha del rival y línea del canal |

**Hipótesis del equipo:** ninguna estadística dice todavía que ver crecer y ceder al rival retenga más. Los tamaños
intermedios (≈ 1,4) son norma de partida; Producción puede pedir otros con la prueba a la vista.
`cruzar_orden.py` **no comprueba nada de esta sección** salvo el tope de 1,5 escrito en el reparto: lo revisa el
Creador a mano en la orden y en la receta.

## Lo que ninguna jugada puede hacer

- Usar el lápiz como arma, ni romperlo. Hay un solo lápiz.
- Sangre, rojo sobre el rival, ensañarse con el caído, golpear a una persona real.
- Copiar el nombre, el grito, el sonido, la pose exacta o la interfaz de un juego (ni barras de vida ni «K.O.»).
- Que Tin y Tan se peguen entre sí, o que el rival dé miedo.
- En otro universo valen las mismas jugadas: cambia la ropa, no quién hace qué.

## Poses de vuelo de Tin y Tan

Tres poses de perfil, como datos en `herramientas/palitos_variantes.py` (`ACCION`): `vuela` (tendido, brazos al frente),
`vuela_sube` (sube con el puño arriba) y `planea` (brazos atrás). Hoja:
`canales/nostalgia-tin-y-tan/pruebas/2026-12-05_jugadas_y_poses_de_vuelo/hoja_vuelo_tin_y_tan.jpg`.
En vuelo Tin lleva el lápiz en la mano; Tan no lleva nada.

**Lo que no quedó bien en la hoja:** la bufanda de Tan cuelga en vez de ir hacia atrás con el aire; en `vuela_sube` el
brazo alzado queda en parte tapado por la cabeza; los brazos se ven cortos. Son poses para fijar la intención: la
versión que se anima es la del motor (Producción), que ya tiene su pose `vuela`.

## Tres permisos de animación en pelea (Tin, Tan y el rival)

Los pidió continuidad tras la prueba de pelea de Producción. Son deformaciones de animación, no cambios de diseño: en
reposo el personaje es idéntico a su ficha.

| Permiso | Límite |
|---|---|
| La cabeza se estira y se aplasta | Hasta ±20 % y durante 4 fotogramas como máximo por golpe; vuelve a redonda. Gorra, lentes, rodete y cara se deforman con ella, sin separarse |
| La cabeza se inclina más de ±25° | Hasta ±60°, solo al recibir, al volar y al rematar. Para mirar sigue valiendo ±25° |
| Puños marcados | La mano de punto crece hasta 1,4 veces solo en los fotogramas del golpe. No se dibujan dedos |

Los límites son norma de partida del Creador; Producción puede pedir otros con la prueba a la vista.

**Los cuerpos de Tin y Tan no obedecen a las leyes físicas del ambiente (regla del dueño, 2026-12-14).** Textual: «Ojo recorda que los cuerpos de tin y tan no se ven afectados por leyes fisicas todo lo demas si». La presión, el frío, el calor, el peso o el vacío no deforman, no aplastan ni hacen temblar sus cuerpos. La física se muestra en los objetos, en el entorno y en la actuación (la cara, el gesto, la pose). `achatarse` y la escala del cuerpo no se usan por causas del ambiente. Los permisos de la tabla de arriba son de gags y golpes propios y quedan como están.
