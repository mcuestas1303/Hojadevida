# Revisión de continuidad — prueba del bloque C (remate y cierre) · v1

- **Fecha:** 2026-12-05 · **Revisa:** supervisor de continuidad
- **Pieza:** `06_final/prueba_bloque_c_remate_y_cierre.mp4` · sha256 comprobado `c67ceacebb06384581a52a800185eb1d507a4140f04022e6237be1153f0165b9` (corto `c67ceacebb06`)
- **Qué es:** prueba de mecanismo, 326 fotogramas (≈ 11 s), 16:9, muda, sin voz ni datos. No es una pieza terminada.
- **Contra qué se comparó:** orden del Motor `comercial/2026-12-05_orden_piloto_universo.md` (sección 4 y parada 10), guion
  `motor_de_accion/guiones/prueba_bloque_c_remate_y_cierre.js`, «Lo que nunca cambia» de las fichas de Tin, Tan y el rival.
- **Qué se vio:** las nueve hojas `hoja_v1_00` a `hoja_v1_08` (los 326 fotogramas, completas) y, a tamaño nativo, f7, f9, f12, f15,
  f21–f25, f27, f66, f72, f76–f82, f84, f88, f96, f110, f112–f133, f140, f150, f156, f160, f164, f170, f175, f184, f187–f191, f193,
  f195, f197, f199, f202, f226, f240, f256, f268, f276, f292, f296, f300, f306. Mediciones propias sobre los fotogramas nativos
  (fondo, rampa, caja del rival, restos). No se repitieron los controles automáticos ya pasados.

## Veredicto: NO APROBADO (`CAMBIOS`) — un bloqueante y una corrección menor, las dos en código (cero créditos)

El mecanismo cumple la orden casi entero: apertura, relevo de entrada, remate, relevo de salida, lanzamiento, rampa y salida de
Tin y Tan se leen y respetan lo escrito. Falla un punto, justo en lo que la parada 10 pide con más cuidado (cómo queda el rival).
Como lo firmado pasa al banco y se reutiliza sin nueva firma, no se deja «para el piloto»: se corrige en esta prueba.

## Bloqueante

**B1 · f126 → f127 · el rival se da vuelta 180° y salta en un solo fotograma.** Después del remate el rival se achica y se asienta
**cabeza abajo** (f118–f126: madeja abajo, piernas arriba). En f127 aparece **de pie**, sin fotogramas intermedios, y su centro salta
≈ 13 px hacia arriba respecto del Sol, con el rival midiendo ≈ 9 px de alto (salta más que su propio tamaño). Medido contra el
centro del Sol: posición relativa (−48,1; −45,6) en f126 y (−47,0; −58,5) en f127; de f127 en adelante no se mueve. Coincide con el
fin de la consecuencia `quedaAtras` (78 + 46 + ≈ 2): es el empalme entre la animación de caída y la pose de reposo.
Es un tirón en el único objeto que el espectador sigue en ese momento, y contradice «termina de quedarse quieto».
**Qué cambiar:** que la consecuencia termine ya en la orientación y la posición de reposo (o que el reposo herede las del último
fotograma de la caída). Decidir cuál de las dos vale: cabeza abajo o de pie; hoy se ven las dos.

## Corrección menor (se hace en la misma vuelta)

**C1 · f296 – f310 · quedan aros de la estela sobre el tono ya plano.** La rampa llega al tono en f296 (fondo 243, 232, 210), pero
hasta f310 siguen visibles los contornos de las últimas burbujas de la estela de Tin, a la derecha del cuadro (x 1480–1919,
y 622–671): 235 px fuera de tono en f296, 215 en f300, 87 en f304, 20 en f308, 4 en f310; diferencia máxima 34. El relleno coincide
con el papel; lo que queda es el borde, color ≈ (220, 209, 187). El primer fotograma realmente plano es f311. Es sutil, pero son
puntos sobre el plano final y la orden dice «sin punto». **Qué cambiar:** que la estela termine de apagarse antes de f296, o que
pierda el borde cuando el fondo aclara.

## Por tramo

| Tramo | Personaje fiel | Se lee sin sonido | Cámara | Actuación | Continuidad | Defectos | Veredicto |
|---|---|---|---|---|---|---|---|
| Apertura f0–f16 | Sí | Sí, desde f9–f10 | Fija, cerca | Tan atrapa en f15–f16 | Tono plano f0–f5 (distancia 1, confirmado); fundido lineal f6–f13, negro en f14 | El lápiz casi no se ve en f6–f8 | APROBADA |
| Relevo de entrada f17–f32 | Sí | Sí | Fija, cerca | Brazos se estiran, salto f22–f25, Tin lo recibe | El lápiz cambia de mano a la vista | Ninguno | APROBADA |
| Vuelo y guardia f30–f77 | Sí | Sí | Se aleja f27–f52 | Tan sube, Tin vuela por debajo, se agacha (f72) y sube | No se cruzan | Visera de Tin roza el pie del rival f72–f77 | APROBADA |
| Remate f78–f81 | Sí | Sí | Corte cerca f78, vuelta abierta f81 | Un solo gancho, mano libre; lápiz abajo en la otra mano | Rival con los brazos recogidos (guardia) hasta f77 | Eco doble de Tin y del rival f80–f83 | APROBADA |
| Rival despedido f82–f127 | Sí | Sí hasta f100; después es un punto | Abierta, se aleja | Sale de cabeza, entra al Sol, se achica | **Se voltea y salta en f127** | **B1** | **CORREGIR (código)** |
| Espera f100–f140 | Sí | — | Abierta | Tin y Tan quietos ≈ 1,3 s | Rival quieto desde f127 | Tiempo sin cambio (lo llenará la voz) | APROBADA |
| Reagrupación f141–f176 | Sí | Sí | Abierta | Tan pasa por arriba y baja delante de Tin | Tan cruza por delante del Sol f152–f167 sin tapar al rival | Ninguno | APROBADA |
| Relevo de salida f177–f191 | Sí | Sí, justo | Abierta | Tin estira, salto f180–f183, Tan recibe atrás, carga f184–f188, lanza f189–f192 | A la vista, lejos del rival | Lápiz chico en plano abierto | APROBADA |
| Lanzamiento f192–f213 | Sí | Sí | Abierta | El lápiz gira y sale por el borde derecho en f213 | Pasa por el borde inferior del Sol f197–f203, lejos del rival | Lápiz amarillo sobre Sol amarillo | APROBADA |
| Rampa y salida f176–f310 | Sí, opacos y con su color | Sí | Sigue alejándose al mismo ritmo | Tan sale f222–f263, Tin f234–f278 | Una sola rampa lineal f176–f296, pareja en todo el cuadro, sin centro ni destello | **C1** (aros f296–f310) | **CORREGIR (código)** |
| Tono final f311–f325 | — | — | — | — | Plano (distancia 1, confirmado) | Ninguno | APROBADA |

## Lo que pidió comprobar la orden

1. **Apertura.** Cumple. f0–f5 plano. El fundido de 8 fotogramas **se lee bien**: parece el papel que se levanta y hace simetría con
   la rampa del cierre; no hay salto. Costo: el sujeto está lavado en f6–f9 (velo de 89 % a 56 %) y la «portada en el fotograma 7»
   de la orden queda a media opacidad. Es un desvío de lo escrito (corte → fundido) con causa medida; hay que informarlo al Motor.
2. **Remate.** Cumple. Un gancho, de Tin, con la mano libre; el lápiz está en la otra mano, abajo, y no toca al rival. Cámara de
   impacto f78–f80 y vuelta en f81. El rival está en guardia (brazos recogidos al pecho) de f64 a f77. No se borra: sale despedido,
   entra al Sol y queda adentro. Falla solo el empalme final (B1).
3. **Relevo de salida.** Cumple, con una precisión: el salto de mano a mano se ve en **f180–f183**, no en f188–f191 (R = 176 según
   la rampa medida; f184–f188 es la carga de Tan y f189–f192 el lanzamiento). El lápiz no atraviesa ni toca al rival.
4. **Cierre.** Cumple salvo C1. Rampa única y lineal (luminancia del fondo 0 en f176, 114 en f236, 228 en f296). El rival está quieto
   desde f127, 49 fotogramas antes de que empiece. Tin y Tan no se disuelven: cabezas con su color pleno hasta el último fotograma
   en que se ven, y salen volando por la derecha.
5. **Identidad.** Tin: cabeza naranja, gorra marrón con visera clara, lentes. Tan: cabeza verde azulado, rodete, bufanda mostaza.
   Rival: madeja fucsia, rizo de pregunta, sin cara, más alto que Tin y Tan. Sin personajes, texto ni marcas ajenas.
   **Estela en color papel:** sobre negro se lee muy bien (f36–f75, f141–f172). Cuando el fondo aclara sigue leyéndose como burbujas
   más claras hasta ≈ f270; de f270 a f295 se va perdiendo sola con el fondo, lo cual acompaña el cierre. El único problema es el
   borde que sobrevive (C1).

## Observaciones no bloqueantes, para el piloto armado

1. **El rival en reposo mide ≈ 9 × 8 px en 1920 × 1080** (escala 0,13). En un teléfono en vertical son ≈ 2 px: se va a leer como
   «desapareció», que es lo contrario de lo que pide la parada 10. Cumple la letra («muy pequeño»), no la intención. Probar una
   escala de reposo mayor o un asentamiento más lento. Decide animación; lo dejo como la observación más importante.
2. **Llegada del lápiz (f6–f16):** en f6–f8 el lápiz, crema y amarillo, casi no se distingue sobre el velo. El vuelo legible dura
   ≈ 6 fotogramas (f9–f14). Además arranca a ≈ 40 px del rival y viene desde su lado: puede leerse como que lo lanzó el rival.
3. **Relevo de salida en plano abierto:** los personajes miden ≈ 190 px de alto contra ≈ 255 px en la apertura, y el lápiz ≈ 35 px.
   El criterio del propio guion («se tiene que leer en teléfono») aquí queda justo.
4. **Lanzamiento, f197–f203:** el lápiz cruza el borde del Sol y pierde contraste (amarillo sobre amarillo). Conviene que la
   trayectoria pase por debajo del Sol.
5. **Eco de impacto, f80–f83:** aparece una copia tenue del rival y también de Tin. En el rival se lee como estela del golpe; en
   Tin, que no se desplaza, parece imagen doble. Confirmar con animación si el eco de Tin es intencional.
6. **f72–f77:** la visera de Tin roza o tapa el pie del rival. Leve, antes del corte.
7. **f47–f140:** Tan queda ≈ 3 s en la misma pose de planeo con una nube fija en los pies; en miniatura el conjunto parece un
   solo objeto. Un movimiento mínimo de la nube o de las puntas de la bufanda lo arregla.
8. **f100–f140:** ≈ 1,3 s sin nada que cambie salvo el rival. En el piloto ese hueco lo ocupa la frase de la voz; sin voz es tiempo
   muerto.
9. **f236–f250:** Tin despega metido entre las burbujas de la estela de Tan y las suyas; se enciman. Separar más las alturas o
   retrasar la salida de Tin.
10. **Sol al final:** es lo último dibujado que se ve (disco pálido hasta f295) y se apaga parejo con el fondo. No funciona como
    centro ni punto; se anota por si el Motor lo quiere fuera de cuadro antes.

## Preguntas fijas

Aplican a medias porque es una prueba muda de mecanismo.

- ¿Movimiento antes del segundo 1? Sí: lápiz en vuelo desde f6 y relevo en f22. ¿Corte antes del segundo 1? No, hay fundido; el
  primer corte es f78.
- ¿Plano héroe? Sí, el remate en f78–f80, al 24 % de la prueba (en el piloto va al final).
- ¿Picos y respiros? Sí: pico en f78, respiro f100–f140, pico menor en el lanzamiento, respiro en la rampa.
- ¿Final que empalma con el inicio? Sí: termina y empieza en el mismo tono plano.
- ¿Cada corte con su sonido? No aplica, es muda.
- ¿Algo genérico? No.
- ¿Más de 3 destellos por segundo? Control ya pasado por Producción; no repetido. A la vista no hay.
- ¿Todo con licencia? No revisado en esta vuelta (prueba interna; el Sol es lámina propia del motor).

**Veredicto general: `CAMBIOS`** — corregir B1 (volteo y salto del rival en f127) y C1 (aros de estela f296–f310); las dos en
código, sin créditos. Con eso corregido y sin tocar lo demás, la segunda vuelta de continuidad solo necesita mirar f110–f135 y
f290–f312. No firmo sobre `c67ceacebb06`.
