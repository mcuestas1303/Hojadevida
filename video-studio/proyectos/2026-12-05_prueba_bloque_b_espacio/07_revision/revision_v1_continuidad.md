**Veredicto: NO APROBADO** sobre el sha256 (12) `bfa119125089` (continuidad, prueba muda de mecanismo; no es revisión para publicar). Seis hallazgos bloquean; todos se arreglan volviendo a renderizar, 0 créditos.

# Revisión v1 · continuidad · 2026-12-05 · prueba bloque B (16:9, 243 f a 30 f/s, sin audio)

Revisado: `06_final/prueba_bloque_b_espacio.mp4`, sha comprobado con `sha256sum` (`bfa119125089…`). Vistas las 17 hojas
`hoja_v1__00` a `hoja_v1__16` (f1–f243) y, sin deformar, 60 fotogramas a tamaño completo de los tramos f1, f20–f31, f40–f60,
f66–f96, f102–f120, f130–f165, f180–f243. Además medí por color la posición de Tan, Tin y el rival en los 243 fotogramas
(centro y caja en px sobre 1920×1080). **Solo imágenes fijas:** el movimiento lo deduzco de fotogramas consecutivos.
Contra: orden del Motor (sección 12, bloque B), fichas de Tin, Tan y el rival, hoja de poses del Creador,
`entornos_reales/README.md`, `DISENO_DE_JUGADAS.md` (secciones 3, 5 y 9) y mi revisión de la prueba de empalme.

Fuera de alcance, no contado: voz, subtítulos, firma del lápiz bumerán, guiños y tarjetas.

## Hallazgos que bloquean

| # | Fotogramas | Qué se ve | Qué cambiar |
|---|---|---|---|
| 1 | f76–f114 (≈ 1,3 s); peor f82–f89 | **El rival queda cortado por el borde del cuadro.** Rizo fuera por arriba f76–f79; pegado al borde derecho f80–f91 (caja x hasta 1919): en f84–f89 solo se ven las piernas y un gajo de la cabeza; cabeza cortada por arriba f92–f104; rizo cortado por la derecha f105–f114. Mientras está en el borde sube y baja a saltos de ≈ 80 px cada dos fotogramas (f82, f88, f90). No se lee como «sale de cuadro»: se lee como encuadre que no lo alcanza. El diseño dice «plano abierto que acompaña al despedido» (sección 5). Repite, más leve: tope superior f143–f147 y borde derecho f154–f155 | Trayectoria o cámara del despedido para que quede entero dentro del cuadro con margen (hay un cuarto de cuadro vacío a la derecha en el resto de la pieza) |
| 2 | f47–f51 | **Tin cruza por detrás del cuerpo de Tan.** Las piernas y el brazo de Tan pasan por encima de la gorra y la cara de Tin; en f50 queda a la vista menos de la mitad de la cabeza de Tin. No es contacto de golpe | Separar las rutas: Tan sube antes de que Tin entre, o Tin entra más abajo o más tarde |
| 3 | f54–f57 | **La cabeza de Tin se monta sobre el pie y la pierna del rival** al llegar volando (el pie fucsia queda dibujado sobre la cara de Tin en f55). Sin golpe en ese momento | Frenar a Tin ≈ 1 cabeza antes del rival |
| 4 | f76–f84 | **Calcos del rival en el espacio durante 9 fotogramas** (el diseño, sección 3, pide 3–4 f con 3 calcos). En f80–f84 se cuentan 3 a 4 rivales translúcidos quietos en el punto del golpe mientras el real ya está en el borde derecho; también un calco de Tin (pies y cabeza dobles) f77–f79. Sobre el negro se leen como rivales duplicados. Mismo defecto que el «rival duplicado translúcido» de la prueba de empalme v1 | Calcos de 3–4 f que sigan al rival, o sin calcos en el espacio |
| 5 | f1–f243 | **Tin no lleva el lápiz en ningún fotograma.** La ficha lo fija en «lo que nunca cambia» (salvo acción a dos manos); la hoja del Creador lo trae en vuela, sube y planea; el guion dice «cierra con la mano libre», que supone el lápiz en la otra. Además, en la pose de vuelo del arranque (Tan f1–f23, Tin f1–f55) no se les ve ningún brazo: cabeza, tronco y piernas | Lápiz en la mano de Tin en todas las poses de la hoja; brazos visibles al volar. Si fue `objeto=False` a propósito, que quede escrito y lo decida quien firma la ficha |
| 6 | f1–f75 y f216–f243 | **El rival mide más que el tope de 1,5.** Medido en f60: rival 630 px con rizo (≈ 545 sin rizo) contra Tin de pie en guardia 326 px: ≈ 1,9 con rizo, ≈ 1,7 sin él. En la hoja del Creador, el 1,5 da ≈ 1,5 con el rizo incluido; la cabeza del rival sale ≈ 2 cabezas de Tin, y en la hoja ≈ 1,25. Ficha: «entre ≈ 1,25 y ≈ 1,5 veces la altura de Tin y Tan» | Revisar si `escala: 1.5` se aplica sobre la base 1,25 (daría ≈ 1,9) y dejarlo en 1,5 respecto a Tin. Medida a confirmar por animación con el dato del motor |

## Observaciones (no bloquean solas)

- **Hojas de contacto deformadas:** `hoja_v1__NN.jpg` aplasta el 16:9 en celdas verticales (la Tierra sale ovalada). Sirven para contar, no para juzgar forma. Rehacerlas con la celda en 16:9.
- **Saltos de pose con salto de posición en un fotograma:** Tan f23→f24 (−122, −58 px: pasa de volar a guardia y retrocede); Tin f55→f56 (−24, −108) y f57→f58 (−62, −43); Tin al volver a volar f109–f116 avanza en zigzag (+24,+17 / +6,−5 / +32,+36 / +9,−6 / +27,+42). Se leen como anticipación a doses, pero el de Tan en f24 es el más brusco.
- **Puño del rival sobre las cabezas:** en guardia, el puño fucsia queda encima del rodete de Tan (f30–f46) y de la gorra de Tin (f66–f73); la visera de Tin cruza la línea del torso del rival f66–f71. Cuerpo a cuerpo aceptable, pero conviene ≈ 0,3 cabezas más de aire.
- **f40:** mancha gris translúcida (arco de borrón) encima de la cara de Tan.
- **Gancho f74–f77:** el brazo de Tin no se extiende hacia arriba; la estrella sale junto a su cara y la gorra tapa parte de la cabeza del rival. En imagen fija se lee más como cabezazo que como gancho ascendente. Lo decide animación.
- **Vuelo detrás del rival f95–f213:** el brazo adelantado de Tan y el de Tin terminan sobre su propia cara (la mano queda en el ojo de Tan y en el lente de Tin); en la hoja del Creador el brazo pasa por debajo del mentón. Y de f117 a f211 (≈ 3,1 s) los dos quedan en la misma pose, solo con la deriva de 1 px por fotograma: se ven como calcomanías mientras el rival gira.
- **f220→f221:** el rival invierte de golpe su deriva (de +6, −1 a −16, +10 px) al quedar de pie; tirón pequeño.
- **Paradas:** las tres van siempre abajo a la izquierda; la Vía Láctea sigue encogiéndose en el último fotograma (≈ 110 px de celda en f225, ≈ 85 en f243) y termina en ≈ 10 % del ancho, menor que la cabeza del rival: la llegada «a la Vía Láctea» se lee débil. Sistema solar tenue (límite ya declarado) y Tierra con disco mayor que el Sol. Tramo casi negro f181–f193 (≈ 0,4 s).
- **Rival contra la hoja del Creador:** en la hoja los huecos de los ojos son claros y no hay disco detrás de la madeja; aquí hay disco azul noche y huecos oscuros. Es igual a la prueba de empalme ya firmada; lo anoto para que el Creador y animación lo igualen.

## Lo que cumple

- Sin suelo, junto a la Tierra; nadie pasa por encima de un astro iluminado en ningún fotograma (lo más cercano: pies de Tan a ≈ 20 px por encima del globo en f1–f23, sobre negro).
- Combo: dos toques de Tan (contactos f30 y f38), el rival aguanta (se mueve ≤ 28 px y vuelve), Tan se aparta (f47–f60), Tin entra volando (f40–f55) y golpea en f74; el rival sale despedido en f77.
- Paradas encadenadas por movimiento: la Tierra se achica desde f80, el sistema solar se abre alrededor f90–f180 y se cierra en un punto ≈ f192; la galaxia entra por el borde inferior desde f194, primero el halo. Ninguna aparición de un fotograma.
- El rival llega a la última parada sin encogerse ni borrarse: caja 313 × 614 px en f1 y 316 × 601 px en f243, misma pose de frente.
- Borde blanco de tijera presente y parejo en los tres, en todos los fotogramas vistos. Colores de ficha: Tin naranja con gorra marrón, visera clara y lente; Tan verde azulado con rodete y bufanda mostaza; rival fucsia, nada de rojo.
- Miradas: Tin y Tan miran a la derecha, hacia el rival, de principio a fin. Sin texto, marcas, personas ni elementos ajenos.

**Para aprobar:** corregir 1 a 6, pasar otra vez los controles automáticos y enviar el sha nuevo con hojas en 16:9. Rehacer cuesta 0 créditos.

Firma: supervisor de continuidad, 2026-12-05, sobre `bfa119125089`. No firmé en `firmas.md`.
