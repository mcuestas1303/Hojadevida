# Prueba de alineación · «Tin espera el internet» · lo que hizo Producción

**Qué es:** la escena que el dueño pidió el 2026-12-11 («otra escena usando todo el método […] solo quiero ver si
estamos alineados»). El texto es del Motor: `historias/pruebas/2026-12-11_escena_internet_bajo_el_mar.md`.
Es una prueba, no una pieza del canal: no pasa por la puerta de presentación ni lleva firmas, voz ni sonido.

**Costo:** 0 USD, 0 créditos, sin descargas, sin Creador. Una muestra de 12 fotogramas, una pintada de 570 y tres
repintadas por tramos (plano 3 y plano 5) para corregir un error mío. Tokens: ≈ 95 mil estimados; el tope del Motor era
70 mil y lo pasé por esas correcciones.

## 1. Lectura antes de dibujar

No hubo que inventar historia, lugar ni causa. El texto trae qué quiere cada uno, el lugar con sus tres detalles,
los seis tiempos del toque y una línea de medidas por plano. Con eso se pudo construir sin preguntar.

Respuesta a la duda del Motor: `GES-tin-E14-2-erguido-levanta` **sirve de pie**.

## 2. Lo que se construyó en el motor

| Qué | Dónde |
|---|---|
| Espigón al anochecer: cielo oscuro con estrellas, puerto apagado, piedra y agua de noche | `agua`, opción `hora: "anochecer"` |
| Farol encendido: halo, cono de luz y canto de la piedra iluminado; farol, argolla y caja movibles | `agua`, opciones `farol_x`, `farol_z`, `farol_alto`, `argolla_x`, `caja_x` |
| Caja de hierro con tapa oxidada | `objetosEspigon` |
| Cable sobre la piedra y por el muro, onda del toque, punto de luz que viaja, destello del farol, punto que cruza el cielo | verbo nuevo `cable` |
| Lápiz en la mano sin la firma del bumerán (escena suelta) | verbo nuevo `lleva_lapiz` |

Guion: `motor_de_accion/guiones/acciones/prueba_internet.pieza.json` y `prueba_internet_e1.json`.

## 3. Lo que tuve que inventar (medidas menores)

1. **El toque del pie.** No existe una pose de «tocar con la punta del pie» y el verbo `tocar` es de personaje a
   personaje. Tan pasa el peso de una pierna a la otra dos veces (`POS-espera-1` ↔ `POS-espera-2`) sobre el punto
   donde el cable cede. La causa y la consecuencia se dibujan; el cuerpo es aproximado.
2. **Dónde va el farol.** El texto pone a Tin «bajo el farol»; ahí el poste le tapaba el cuerpo. Quedó a la
   izquierda de Tan y más bajo (2,35 de alto) para que la lámpara entre en cuadro.
3. **Filo claro del cable.** Negro y fino sobre piedra de noche no se veía; lleva un filo gris.
4. **Cuánto cede el cable** (3 cm), alto de la onda (4 cm) y ancho (14 cm).
5. **Tamaño del destello:** el halo crece casi al triple en 6 fotogramas.
6. **Recorrido de la luz:** aparece a 5 m de hondo, llega a la superficie al volver arriba, 8 fotogramas por el muro
   y 7 por la piedra hasta la caja.
7. **Plano 2:** la cámara se acerca un poco (de 38 a 44) para que se lea el pie. El texto pide «qué se mira: el pie
   de Tan» sin decir cómo.
8. **Plano 3 y plano 5 sin desplazamiento.** Tin no da el paso hacia el borde ni se corre al saltar atrás: el verbo
   `mover` deja al personaje hundido al llegar si no se le da `pose_al_llegar`. Salta en el sitio.
9. **Altura y recorrido del punto del cielo.**
10. **Colores de la noche** (cielo, agua, piedra): los de la paleta de noche del canal, a ojo.

## 4. En qué quedó por debajo de lo escrito

- **«Dos segundos de negro» no caben** junto con «la cámara baja 1 m cada 0,6 s» y «la luz aparece en el 13,0»:
  quedó cerca de 1,2 s. Las tres medidas no cierran entre sí; conviene que el texto elija dos.
- **El toque del pie** es un cambio de peso, no una punta de pie que baja (ver punto 1).
- **Tin no está «bajo el farol»**; está en la punta, con el farol detrás de Tan.
- **La cara de Tin** casi no cambia: el motor tiene pocas caras y la escena se apoya en el cuerpo.
- **Sin voz ni sonido.** La línea de Tin y las del narrador van como subtítulo en español.
- **El punto de luz del cielo** es chico; en celular puede perderse.

## 5. Sugerencias para el método

- Cuando un plano trae tres medidas de tiempo, sumarlas antes de entregarlo.
- Falta en el banco un gesto de **pie que toca algo en el suelo**. Si el canal va a usarlo, es un pedido al Creador.
- «Bajo el farol», «al pie de», «pegado a»: decir también de qué lado, para que el objeto no tape al personaje.

## 6. Error mío y su causa

La primera pintada dejó a Tin achaparrado en el plano 3 y al final. Dos causas: `mirar` sin `pose` usa la postura de
vuelo, y `mover` sin `pose_al_llegar` deja al personaje hundido. La muestra de 12 fotogramas ya lo mostraba y no lo
vi. Queda para el control previo: toda acción `mirar` y `mover` debe traer su pose, y el compilador debería avisarlo.

## 7. Repintada sin traje (misma fecha)

El dueño vio la primera versión y fijó la regla: Tin y Tan sin trajes especiales. El «traje» y el brillo ancho eran
el contorno blanco de `espacio: true` (5 px por lado, ≈ 0,08 R), que además engordaba el lápiz y los miembros. Se
quitó, se puso el candado (`control_de_traje.py`, compilador) y se repintaron 432 fotogramas; el plano 4 no cambia.
Medida del lápiz sin contorno: razón largo ÷ ancho 5,5 a 5,6 (ficha: ≈ 5,9), mismo tamaño en todos los cuadros medidos.
Sigue corto: el lápiz «como antena» queda a la altura del pecho; sin contorno los cuerpos son finos y hay que mirar
cómo se leen en celular. Salida: `metodo/pruebas/salida/prueba_internet_sin_traje.mp4`.

## 8. Nota de estado · océano TIN-EN-L-002, pasos 1 a 3 (2026-12-11)

- **Tramo A (f0 a f379), pintado y presentado como tramo en prueba:** `guiones/acciones/oceano_p13_a.pieza.json`. Espigón de
  día, codazo, lápiz que cae, los dos saltos. Corto: Tan de pie, sin tropezón, Tin corre por delante de Tan, sin sonido.
- **Tramo B (f380 a f680), lugar hecho y NO presentado:** `guiones/acciones/oceano_p13_b.pieza.json`. El muro con la escala
  que baja (opciones nuevas de `agua`: `tinte`, `metros_por_raya`, `escala_desde`), luz de verde a azul crepúsculo, verbo
  `burbujas`. Los cuerpos están de pie flotando: el dueño lo objetó; se repintan cuando existan poses de nadar (pedido del
  Motor al Creador). Falta la cornisa con el ancla del texto: no está construida.
- **Pasos 4 a 8:** autorizados por el dueño, sin empezar. Antes de pintar: poses decididas y cuenta afinada por tramo al Motor.
- Los fotogramas pintados están en la carpeta temporal de la conversación, no en el repositorio: si se pierde, se repinta
  con `FORMATO=16x9 node render.js <salida> <N> b_noche_de_tinta patio_tienda_de_computadoras 1 <guion>` (A: 380; B: 301).

## 9. Nota de estado: océano, sonido y tramo 4 (2026-12-14)

- Pasos 1 a 3 presentados completos (22,7 s): el tramo B ya usa las seis poses de agua del Creador (bajan de cabeza, flotan remando). El dueño: «con respecto a Tin y Tan mejoramos la animación»; pidió el sonido al entrar al agua «en este y otros videos».
- Sonido que nace de la acción: `herramientas/sonidos_de_accion.py` (tabla MARCA → SONIDO), `sonido_canal.py` lo suma y bloquea una marca muda, `herramientas/armar_tramo.py` arma cada tramo con subtítulos, voz y sonido. Sonidos sintetizados; el dueño oyó el tramo y dijo «Si seguí».
- Tramo 4 (f680–1010, líneas 5 y 6), `oceano_p13_c`: verbo nuevo `oscuridad` (velo negro con hueco donde está el farol; punto de luz lejano para el lápiz) y `encender_luz` con `pasa` (el farol cambia de mano). Presentado como prueba.
- Corto en el tramo 4: «tantea, tirita, tropieza» va con la pose de flotar y un temblor (no hay pose propia); no se ve la hoja de la que Tan despega el farol; el farol es chico; unos 6 s casi a oscuras (velo 0,8).
- Tramo 5: NO se pinta achatando la figura sin permiso escrito (Motor): primero una muestra de 2 o 3 fotogramas.
- **Regla del dueño (2026-12-14): «los cuerpos de Tin y Tan no se ven afectados por leyes físicas, todo lo demás sí».** El tramo 5 se pintó SIN `achatarse` (paré la pintada que lo llevaba). La presión va en el farol (`encender_luz` con `aprieta`: se achica a 0,55) y en burbujas más chicas.
- Tramo 5 (f1010–1320, líneas 7 y 8), `oceano_p13_d`: presentado como prueba. La primera pintada salió demasiado oscura dentro del círculo; se aclaró el tinte del agua y se repintó.
- Pendiente para el armado final: quitar el `temblar` (frío) del tramo 4, que también toca el cuerpo; igualar la luz del círculo entre el tramo 4 (más apagada) y el 5; revisar los tramos 6 a 10 con la regla antes de pintar.
- Tramo 6 (f1320–1625, líneas 9 y 10), `oceano_p13_e`: la fosa. Opción nueva `fosa_x` en `agua` (segunda pared enfrente, sin escala). Primera muestra: la pared quedaba fuera de la luz; se acercó a 4,75. Presentado como prueba. Corto: la regla con los metros no se lee (queda fuera del círculo), Tin no abraza el farol, y se parece mucho al tramo 5.
- Tramo 7 (f1625–2187, líneas 11 y 12), `oceano_p13_f`: caída y hallazgo. Nuevo en el motor: `agua` con `escala_brilla` (metros legibles sobre la oscuridad), `alto_muro` y `escala_hasta`; verbo `fondo` (barro, lápiz clavado, cifra que se enciende); farol con `cuelga`; `posarse` con `nube: "blanda"`; si el farol ya viene prendido, el tramo no arranca con fundido. La cámara baja unas 9 unidades dentro del tramo. Presentado como prueba. Corto: el giro lento «espalda con espalda» va sin giro; la cifra entra a mitad de la línea 12.
- Subtítulos: `armar_tramo.py` reparte los renglones parejos. Los tramos 4 y 6 tienen una palabra suelta; se corrige al rearmarlos.
- Pase de arreglo de 4, 5 y 6 (acordado con el Motor, al final y solo si cabe en el tope): metros con `escala_brilla`, descenso y cámara con movimiento, zunchos en el 5, quitar `temblar` del 4, igualar la luz.
- Tramo 8 (f2187–2573, líneas 13 y 14), `oceano_p13_g` (2026-12-15): Tan saca el lápiz, dibuja una sola mancha y la hoja se dobla: el mundo pasa al cuaderno. Nuevo en el motor: verbo `hoja` (papel en la mano con `traza` y `gira`), `fondo` con `lapiz_hasta` y `cifra_hasta`, `doblar_hoja` con `mapa` y recorte del mundo que queda por delante de la hoja (`localClippingEnabled` en `escena.html`; solo actúa si la pieza tiene agua, fondo u oscuridad). Sonidos nuevos: lápiz que sale del barro, papel, trazo y doblez. Presentado como prueba. Corto: silencio de voz antes del doblez ≈ 2,1 s (la partitura pide 3; la voz ya está fija); la cámara se acerca y la regla sale de cuadro.
- Sigue el tramo 9 (f2573–2790, línea 15), ya en trazo de cuaderno.
- Tramo 9 (f2573–2790, línea 15), `oceano_p13_h` (2026-12-15): ya en el cuaderno, Tan invita a suscribirse, lanza el lápiz y este sube por la regla dejando una raya amarilla; Tin apaga el farol y los dos suben nadando hasta la línea del agua. Verbos nuevos: `cuaderno` (mapa y regla dibujada), `lanzar_lapiz` y `subir_nadando`. Sonidos nuevos: lanzamiento, farol que se apaga, burbujas de la subida. Presentado como prueba. Corto: en la subida los personajes ocupan ≈ 24 % del alto (la partitura pide 45) para que entre la regla; el subtítulo cruza el marco del mapa. Para la mezcla final: `lanzar_lapiz` no deja la marca `firma_lanza` de la firma del canal; revisar que no falte ni suene doble.
- Sigue el tramo 10 (f2790–final, línea 16): el muelle, con el encuadre del tramo 1 en trazo de cuaderno.
- Tramo 10 (f2790–2997, línea 16), `oceano_p13_i` (2026-12-15): el muelle del primer plano en trazo de cuaderno; Tin dice que desde ahí ve la parte de arriba, Tan le muestra la hoja casi en blanco, el lápiz sale del agua y se va por arriba; el último fotograma es el papel liso (#F3E9D2). Nuevo: `cuaderno` con `muelle`, `lapiz_sale`, `papel_final`, `hoja` con `mano`. Presentado como prueba. Corto: no hay poses de sentado ni de visera en el banco (los dos quedan de pie, como en el tramo 1; la visera es un brazo arriba); faltan la argolla y los colores del muelle original.
- Con esto los 10 tramos existen como prueba. Falta para la pieza: música y fondo, armado completo, control previo y las cinco firmas; y decidir el pase de los tramos 4, 5 y 6.

- **Pase de arreglo de los tramos 4, 5 y 6 (2026-12-15, con el sí del dueño para pasar el tope en unos 14 mil tokens):** salidas `oceano_paso_4_tramo_{4,5,6}_v2.mp4`. Metros con brillo propio y enteros en cuadro; la regla corre mientras bajan (≈370 → 1 050 m, ≈1 700 → 4 000 m, ≈4 000 → 6 000 m) y coincide con lo que se dice (unas 400 veces a ≈4 000 m; zona hadal desde 6 000 m); sin `temblar`; mismo tinte de agua en los tres; zunchos de hierro en el muro del 5 (`agua` con `flejes`, también por el canto); farol con `cuelga`; subtítulos sin palabra suelta.
- Corto del pase: en las uniones 3→4 y 4→5 el número de la regla salta (204 → ≈370 y ≈1 050 → ≈1 700) y en la 3→4 la regla pasa de blanca a amarilla; del cincho del 5 solo se ve el canto. Se mira en el armado completo.

## 10. Unión de prueba de los 10 tramos (2026-12-15, orden del Motor)

- `metodo/pruebas/salida/oceano_union_de_prueba.mp4`: 2 997 fotogramas, 99,9 s, sin repintar y sin música. Herramienta nueva `herramientas/unir_tramos.py`: voz colocada una vez sobre la pieza, sonidos de las marcas de todos los tramos en una sola pista (el ambiente bajo el agua no se corta en las uniones) y comprobación de fotogramas, bordes y voz. 0 fallas. `oceano_pasos_1_a_3_con_sonido.mp4` traía el f680 repetido: se usan sus primeros 680.
- Visto en las uniones: 3→4 la regla salta de ≈175 a ≈370 y pasa de blanca a amarilla; 4→5 de ≈1 050 a ≈1 700; **6→7 retrocede de ≈6 000 a ≈5 500 (lo causó la renumeración del tramo 6 en el pase de arreglo)**; 8→9 cambia el encuadre del mapa; las poses no empalman en varias uniones. Volumen −21,2 LUFS (falta la mezcla final).
- La firma del lápiz se ve al abrir y al cerrar; le falta el sonido.
- Cotización del cierre (estimada, sin ejecutar; 0 créditos). Obligatorio: unión 6→7, 4 000 tokens; música y fondo por código según la partitura, con mezcla a −14 LUFS, 38 000; sonidos de la firma, 3 000; control previo adaptado a varias carpetas, 20 000; cinco firmas con tope de 60 000 cada una, 300 000; puerta, 2 000. Total ≈ 367 000. Mejora: uniones 3→4 y 4→5, 4 000; Tin por detrás de Tan, 8 000; subtítulo del 9, 3 000; tamaño en la subida, 14 000. Total ≈ 29 000. No incluye una segunda vuelta de firmas.

## 11. Océano: prueba con música y arreglos (2026-12-16)

Orden del Motor, con el sí del dueño que él transcribió («Si terminalo»): música, tres uniones, firma del lápiz y subtítulo del tramo 9; tope 52 000 tokens, 0 créditos.
Estado: **video de prueba**, `metodo/pruebas/salida/oceano_prueba_con_musica.mp4` (fuera del repositorio). Sin control previo, firmas ni puerta.

- **Uniones 3→4, 4→5 y 6→7:** el tramo que entra abre 1 s de cerca, sin la regla, y en medio segundo abre al cuadro entero
  (`herramientas/acercar_fotogramas.py`, ampliación ≈ 1,5 a 1,6 veces sobre lo ya pintado). En 6→7 la regla ya no retrocede a la altura de
  los personajes: ≈ 5 900 m al cortar y ≈ 6 300 m cuando vuelve a leerse. Durante unos 5 fotogramas los números entran cortados por el borde.
- **Subtítulo del tramo 9:** arriba, fuera del marco del mapa (`armar_tramo.py --subtitulo x,y`).
- **Música:** `herramientas/musica_por_tramos.py`, por código; las secciones de esta pieza, en `05_audio/musica_por_tramos.json`. Se corta en
  seco con el codazo, vuelve tapada bajo el agua, queda en una nota que baja medio paso, no resuelve en la fosa, resuelve al hallar el lápiz,
  calla 2 s antes del doblez y vuelve con percusión en el cuaderno.
- **Sonidos añadidos:** firma del lápiz al volver (f5 y f13) y al lanzarlo (f2677), codazo, pasos de Tin, agua del muelle y hoja que pasa de mano.
- **Medidas:** 2 997 fotogramas, 99,9 s, 16 líneas completas, −14,2 LUFS, pico real −1,6 dBTP, voz 16 LU sobre la música. Nadie lo ha oído.
- **Queda corto:** los primeros 6 fotogramas son hoja en blanco; las poses no calzan en las uniones; Tin pasa por delante de Tan; personajes
  chicos en la subida; los efectos que caen bajo la voz (el trazo del lápiz) quedan muy bajos.
- **Error evitable:** `np.convolve` con ventanas largas tardó más de 10 minutos; se cambió por suma acumulada (`suaviza`).
