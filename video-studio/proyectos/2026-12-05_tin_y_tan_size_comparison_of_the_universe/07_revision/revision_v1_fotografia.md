# Revisión de fotografía v1 — piloto TIN-EN-L-001 «Size Comparison of the Universe»

- **Fecha:** 2026-12-06 · **Oficio:** director de fotografía (revisión combinada de tres oficios; veredicto propio).
- **Pieza:** `06_final/tin_en_l_001_size_comparison_of_the_universe_v1.mp4` · sha256 (12) `ae9ed1721c5e` (comprobado con `sha256sum`).
- **Control previo:** los 8 controles en pasa (destellos: 1 cambio brusco en f7, salto de 29,8 con límite 40).

## Veredicto: APROBADO

Encuadre, cámara, luz y color cumplen la sección 3 y 3b de la dirección. Nada se lee como error de imagen.

## Qué miré

Video compuesto completo cada 12 fotogramas; apertura f0–f30 y cola f2300–f2516 a detalle; remate f2196–f2211 fotograma a fotograma; f198–f222 a tamaño completo. Medí el contraste de las piernas de Tin contra el globo en f194–f226.

## Hallazgos

| Punto | Resultado |
|---|---|
| Hoja de papel que se corre, f6–f17 | Bien. Se lee como una hoja que baja y descubre el espacio; borde recto y horizontal, sin fundido. En f12 los tres quedan a caballo del borde y se leen en las dos mitades |
| Encuadre 16:9 | Bien. Personajes a la izquierda y al centro, lámina o imagen a la derecha en todas las paradas; nada cortado por el borde salvo láminas que entran o salen |
| Lo real frente a lo dibujado | Bien. Tierra, sistema solar, Vía Láctea, Andrómeda (dentro de la lámina) y campo de galaxias son imagen; Júpiter, Sol, estrella, Marte, Nube de Oort y Laniakea son dibujo con contorno claro. No se confunden |
| Personajes sobre fondo | Bien. Siempre sobre negro salvo las piernas de Tin en f196–f226 (abajo) y el rival sobre la nube a puntos y sobre Laniakea, donde el fucsia lleno con filo claro se separa sin esfuerzo |
| Piernas de Tin sobre la Tierra real, f194–f226 | **Medido (aproximado):** contraste del tono papel contra lo que rodea las piernas, mediana 3,35:1 a 4,27:1 según el fotograma; entre el 28 % y el 44 % del contorno queda bajo 3:1 (nubes). A tamaño completo las piernas se leen por el contorno oscuro. No bloquea; dura 1 s |
| Rival y estrella roja, parada 4 | Bien. El rival sube y cae sobre negro; nunca cruza el disco rojo |
| Cortes del remate, f2200 y f2203 | Bien. Mismo eje, mismos lados y mismo fondo; solo cambia la escala. Sin salto de posición al volver |
| Alejamiento y rampa final, f2310–f2516 | Bien. Una sola rampa del negro al tono papel, sin centro ni destello; el campo de galaxias y el rival se aclaran con el fondo; Tin y Tan no se aclaran y salen antes de que el fondo se acerque a su tono (≈ f2408). Tono plano desde f2484 |
| Color | Bien. Negro y tinta clara como neutros; el fucsia es solo del rival y se sigue con el ojo incluso diminuto (f2244–f2460). La Nube de Oort va en tinta, no en fucsia. Sin blanco puro a cuadro completo |

## Observaciones (no bloquean)

- **F1.** La capa de tarjetas usa cian (79, 227, 255) en el subrayado y en la placa de las tres cifras dichas. Es la paleta B aprobada del canal, pero la sección 3b de la dirección declara un solo acento (fucsia) y no nombra el cian. Hay que escribirlo en 3b: el cian es de la capa de texto, el fucsia es del rival.
- **F2.** El fondo real del sistema solar (f948–f1210) es casi negro: las órbitas apenas se ven en la hoja y en un celular pueden no verse. «Donde estamos» queda débil en la parada 5. medible: luminancia media de cada fondo integrado.
- **F3.** La medida de las piernas de Tin es mía, con un anillo alrededor del tono papel; conviene que la haga la herramienta (comprobación 16 de `control_de_personajes.py` sobre imagen real, no solo sobre láminas). Con esto la observación abierta de continuidad queda medida.
- **F4.** En f2364–f2400 el cuerpo color papel de Tin y Tan pierde contraste contra el gris de la rampa; los sostiene el contorno oscuro y salen a tiempo. Si otro cierre los deja más tiempo, se verá.

## Lo que esta firma no cubre

- `revisar_color.py` no se corrió: `--help` falla en esta consola por la codificación (cp1252). La paleta está mirada a ojo.
- El movimiento real: velocidad de la hoja, del alejamiento y de la rampa (no puedo reproducir video).
- Sonido, texto, miniatura y recortes verticales.

## Vuelta 2 (9c3a2371982e) — APROBADO

Pieza `9c3a2371982e` (sha comprobado con `sha256sum`). Único cambio de imagen: la tarjeta `heliopausa` entra en f1076 (`git diff` de `codigo/video.py`: una cifra). Comparé 30 fotogramas compuestos nuevos contra los de la primera vuelta (f30 a f2280): 27 idénticos; solo difieren f1044, f1056 y f1068, que es donde antes estaba la tarjeta. Miré además f30, f702, f1074, f1080, f1950 y f2400 y la hoja f1026–f1158. Encuadre, luz, color, cortes y rampa son los mismos; la sonda ahora cruza completa sobre negro en f1032–f1074. Vale todo lo dicho arriba, con sus observaciones y sus límites (`revisar_color.py` sigue sin correr).
