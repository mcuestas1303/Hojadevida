# Prueba del espigón, paso A (2026-12-11)

Orden: Motor, con la elección textual del dueño «Por código, 0 USD». Texto que manda:
`historias/pruebas/2026-12-11_escena_oceano_pasos_1_a_3.md` (10e9a5d). Qué se mide: la distancia entre lo escrito y lo
que sale. Alcance: fotograma fijo del lugar + plano 3 (el lápiz baja junto a la escala), sin voz, sin personajes.

Archivos: `motor_de_accion/guiones/acciones/prueba_espigon.pieza.json` y `prueba_espigon_e1.json`; en `acciones.js`,
el verbo `agua` acepta `lugar: "espigon"` y `metro`; `lapiz_cae` acepta `de_arriba` y `achica`. Salida (no va al
repositorio): `metodo/pruebas/salida/prueba_espigon_fijo.jpg` y `prueba_espigon_plano3.mp4` (110 fotogramas, 3,67 s).

## Qué salió de lo escrito

| Lo escrito | ¿Salió? |
|---|---|
| Muro de bloques de piedra gris, con musgo en las juntas y manchas de sal | Sí; el musgo y la sal quedaron esquemáticos |
| Borde gastado y redondeado | Apenas: una esquina curva en la línea de tinta |
| Escala con rayas blancas y números que se mete en el agua; se leen 1, 2 y 3 y después nada | Sí |
| El verde se vuelve negro | Sí |
| Farol de hierro en un poste torcido, apagado | Sí, pero flaco y lejano: en celular cuesta leerlo |
| Argolla oxidada con un cabo viejo enrollado | Sí |
| Vista de costado y en corte, escala siempre visible | Sí |
| Mediodía, cielo limpio | Sí |
| Fondo de cielo y mar pintado y desenfocado, puerto chico | A medias (ver «por debajo») |
| El lápiz entra de punta: corona chica de gotas, anillos | Sí |
| La cámara baja pegada al muro, pasa el 1, el 2 y el 3, frena en el 3 | Sí |
| El lápiz sigue solo, se achica y se pierde en lo negro; fila de burbujas | Sí |
| Silencio, solo el agua | No hay sonido en la prueba |

## Tuve que inventar (el texto no lo dice)

1. El «0» en la superficie, las medias rayas entre metro y metro y las rayas sin número por encima del agua.
2. Dónde va la escala en el muro (pegada al canto), el tamaño y el tipo de letra de los números, y que la pintura esté saltada.
3. Cómo se ve la cara del muro bajo el agua en una vista en corte: puse el agua por delante del muro, como si se mirara desde dentro del agua. Sin eso la escala no se oscurece con la profundidad.
4. A qué profundidad exacta el verde llega a negro (≈ 3,7 m) y el tono del verde.
5. El aparejo y el tamaño de los bloques, y las grietas.
6. Dónde están y cuánto miden el farol (a ≈ 4 m del canto, ≈ 3,5 m de alto) y la argolla con el cabo (a ≈ 1,8 m del canto).
7. Qué hay en el puerto: casas claras de techo rojo, una loma, mástiles. El texto dice solo «puerto chico».
8. La velocidad a la que se hunde el lápiz: un metro cada 0,6 s, pareja. El texto no da el tiempo entre raya y raya.
9. A qué distancia del muro entra el lápiz (≈ 0,7 m) y cuánto tarda en volverse un punto (1,3 s).
10. Cada cuánto sale una burbuja (7 fotogramas) y los haces de luz bajo el agua (venían de la prueba anterior).

Diez decisiones para un plano de 3,6 s y un lugar. Ninguna cambia la historia; todas son de las que un texto de
producción puede fijar con una línea cada una (medidas, posiciones y tiempos).

## En qué quedó por debajo de lo escrito (juicio de Producción)

1. **El fondo no es «una fotografía desenfocada»:** es un dibujo borroso. En el plano general el puerto tiene el borde
   izquierdo cortado a la vista y hay una franja azul entre el mar lejano y el agua verde de cerca. Es un defecto mío
   y no lo corregí porque la orden era una sola pintada.
2. **El lápiz es chico** (≈ 2 % del alto del cuadro). En celular se va a perder antes de llegar al 3. Es el tamaño del
   lápiz de la firma; para este plano tendría que ser más grande o el encuadre más cerrado.
3. **El clip no empieza con el lápiz entrando por arriba del cuadro:** el motor abre cada pieza con una cortina clara
   que dura 22 fotogramas, y tuve que empezar el clip 7 fotogramas antes de que toque el agua.
4. **El «4» se adivina** muy oscuro debajo del 3; lo escrito dice que no se lee nada.
5. **Piedra, musgo y sal son planos:** se leen como muro de bloques, pero no como piedra vieja con textura.
6. **Sin sonido**, y sin los personajes: no prueba nada sobre actuación.

## Costo

≈ 68 mil tokens estimados (tope 70 mil; no avisé a los 55 mil, debí hacerlo), 0 USD, sin créditos, sin descargas, sin
poses, sin ayudantes. Tres muestras de fotogramas sueltos (dos fallaron al arrancar por un error mío de escritura del
verbo) y una sola pintada completa de 140 fotogramas.
