# Prueba de orilla y agua (2026-12-11)

Orden: el dueño, en Producción, «Hace la prueba» (2026-12-11). Motor: por partes; parte 1 hasta 120 mil tokens, una pasada,
sin ayudantes; el pedido de poses sale DESPUÉS de que el dueño vea la parte 1. 0 USD. No es una pieza del canal.

Archivos: `motor_de_accion/guiones/acciones/prueba_agua.pieza.json` y `prueba_agua_e1.json`; verbos `agua` y `salpicar`
en `motor_de_accion/acciones.js` (sección «AGUA CON ORILLA»). Física: `manual/18_fisica_basica_de_las_acciones.md`.

## Parte 1: el lápiz cae al agua

### Ficha de seis tiempos (manual 18, sección 4) y revisión 0e-1

| Tiempo | Qué pasa | ¿Dibujado? |
|---|---|---|
| 1. Apoyo antes | Tan y Tin de pie sobre la orilla (pasto, canto marcado), Tan a un paso del borde con el lápiz en la mano; el agua queda ≈ 0,9 por debajo | Sí |
| 2. Anticipación | Tin mira hacia abajo, da dos pasos hacia Tan y levanta el brazo para señalar | Sí, con poses del banco (`GES-tin-E02-4`, `senalar`); **no hay pose de codazo** |
| 3. Acción | El brazo de Tin llega al de Tan; el lápiz sale de la mano en arco hacia el agua, girando; 20 fotogramas de la mano al agua (≈ 2,2 m: 0,67 s) | Sí; el golpe se lee por cercanía, no por una pose propia |
| 4. Contacto | El lápiz toca el agua de punta a 1 unidad del canto | Sí |
| 5. Consecuencia en el medio | La superficie se hunde, corona de 8 gotas, chorrito central 5 fotogramas después, anillos que se abren y se apagan (≈ 1,5 s), burbujas que suben y revientan; bajo el agua el lápiz se frena y baja lento con un hilo de burbujas; el agua se oscurece hacia abajo | Sí |
| 6. Recuperación y reacción | Tan se sobresalta (`GES-tan-E05-5`, cara de sorpresa) y mira hacia abajo; Tin, sorpresa suave; la cámara baja siguiendo al lápiz | Sí; **falta** «mirarse la mano vacía» (no hay pose) |

Resultado de la revisión: PASA con dos huecos declarados que son de pose (codazo; mano vacía). Van en el pedido de abajo.
No se giró ni se forzó ninguna pose para taparlos.

### Qué se construyó en el motor

Orilla con canto y cara dibujada (pasto, capas de tierra, piedras, raíces), cielo con degradado, sol y nubes planas, orilla
lejana, agua de fondo que se oscurece con haces de luz, tapa del agua vista desde arriba, agua de delante translúcida (lo
que queda bajo la línea se ve a través), línea de superficie que ondula y responde a cada golpe, salpicadura con la
partícula `gota` del motor, burbujas propias. Todo dentro del mundo, sin postproducción.

## Parte 2 (espera el visto del dueño a la parte 1): los dos se tiran

Carácter (Motor, 2026-12-11): **Tin de bomba** (presumido) y **Tan clavado limpio** (metódica).

### Pedido único de poses al Creador de personajes (lo manda el Motor)

Formato de `bancos/pose/FORMATO.md`. De perfil, mirando a la derecha. Cada una con su ficha de seis tiempos resumida:
apoyo · anticipación · acción · contacto · consecuencia · recuperación.

| # | Pose | Para | Descripción |
|---|---|---|---|
| 1 | Sentada en el borde, dibujando | Tan | Apoyo: sentada en el canto, piernas colgando hacia el agua, hoja sobre las rodillas. Brazo de delante con el lápiz sobre la hoja, cabeza inclinada a la hoja. Es pose de reposo: tiene que poder respirar sin que los pies se muevan. |
| 2 | De pie con visera | Tin | Apoyo: los dos pies en el pasto, peso atrás. Mano de delante en visera sobre los ojos, la otra a la cadera; pecho afuera. Dos claves: visera arriba y visera bajando. |
| 3 | Codazo al señalar | Tin | Anticipación: gira el torso. Acción: el brazo de delante se extiende señalando abajo y el codo del otro brazo sale hacia atrás (hacia Tan). Contacto: codo. Recuperación: se queda señalando, sin enterarse, 6 fotogramas; después gira la cabeza. |
| 4 | Brazo golpeado, mano que se abre | Tan | Contacto: recibe el codo en el antebrazo. Consecuencia: el brazo se va hacia delante y arriba, la mano se abre (el lápiz sale con ese impulso). Torso que cede hacia el agua sin perder el apoyo. |
| 5 | Se mira la mano vacía | Tan | Apoyo: sentada o de pie. Mano de delante abierta, palma arriba, a la altura del pecho; cabeza inclinada a la mano. Después levanta la vista al agua (segunda clave). |
| 6 | Anticipación de salto | Tin y Tan | Apoyo: pies juntos en el canto. Rodillas dobladas, torso inclinado, brazos atrás. Tin: exagerada, con carrerita previa posible. Tan: contenida, mira el punto de entrada. |
| 7 | Bomba | Tin | En el aire: abrazado a las rodillas, espalda redonda, cabeza metida; gira un poco hacia atrás. Contacto: espalda y nalgas. Tiene que leerse como bola a 150 px. |
| 8 | Vuelo de clavado | Tan | En el aire: cuerpo estirado en una línea, brazos al frente con las manos juntas, piernas juntas, punta de pies; dos claves (arco arriba y casi vertical). Contacto: manos. |
| 9 | Recién entrado al agua | Tin y Tan | Bajo el agua, frenado: Tin sale de la bomba con brazos y piernas abiertos, mejillas infladas; Tan sigue la línea del clavado y abre los brazos al frenar. La bufanda de Tan queda hacia arriba. |
| 10 | Brazada hacia abajo | Tin y Tan | Bajo el agua, cabeza abajo: un brazo adelante y otro atrás, patada; dos claves alternadas por personaje, para hacer ciclo. |

Cuenta: 10 poses, 15 dibujos contando las que son para los dos y las de dos claves marcadas arriba.

### Lo que Producción pondrá en la parte 2 (motor)

Verbo `tirarse` (quien, desde, manera: bomba | clavado | de_pie | sentado; manual 18, 5.1) con su arco, su duración por
altura y su `salpicar` (fuerza 2 la bomba, 1 el clavado), burbujas que salen del cuerpo y bufanda que queda arriba. Costo
estimado: 60 a 100 mil tokens después de recibir las poses.

## Costo

Parte 1: ≈ 125 mil tokens estimados (tope 120 mil: pasado por poco, avisado al Motor), sin ayudantes; 3 muestras de fotogramas sueltos y 3 pintadas cortas (180, 200 y 200 fotogramas, ≈ 6 min cada una). La tercera pintada corrigió un error de Producción: Tin quedaba encimado sobre Tan. Control de personajes: lo único que marca es «cortados por el borde» desde f137, que es la cámara bajando con el lápiz (a propósito).

Salida (no va al repositorio): `metodo/pruebas/salida/prueba_agua_parte1.mp4` y su hoja.
