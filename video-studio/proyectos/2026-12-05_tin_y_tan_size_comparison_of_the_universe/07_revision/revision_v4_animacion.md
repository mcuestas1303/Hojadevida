# Revisión v4 — Animación — TIN-EN-L-001 «Size Comparison of the Universe» (pieza armada por partes)

- Pieza: `06_final/tin_en_l_001_size_comparison_of_the_universe_v2.mp4`, sha256 (12) **2fe6e91d2bd3**, 2.652 fotogramas, 1920x1080.
- Fecha: 2026-12-09. Oficio: animación (director de animación).
- **Veredicto final: APROBADO con observaciones** (corrige mi primera lectura, que era NO APROBADO; ver «Corrección»).
- Alcance: solo fotogramas (hojas de contacto y fotogramas sueltos de `v2c/pieza/` y `render_v2b/fotogramas/`). No vi la pieza en movimiento.

## Corrección a mi primera lectura

Primero declaré NO APROBADO por tres saltos de toda la escena (f415/416, f476/477, f1006/1007) y dos objetos «nacidos» (descapotable f416, Marte f477). El Motor midió que en `pistas.json` el centro y el radio de Tin, Tan y el rival son idénticos al segundo render (que firmé APROBADO) en todos los fotogramas salvo f2023–f2651. Lo comprobé abriendo `render_v2b/fotogramas/f_0415`, `f_0416` y `f_0477`: son el mismo píxel que los de la pieza (Tin, Tan, el rival, el telescopio, el descapotable en f416 a (≈855, 150) y Marte en f477). Los tres saltos son los cambios de plano del guion, ya presentes y ya aprobados, y no los empeoró la mezcla. Mi error fue leerlos como un desajuste de la mezcla en vez de cortes de plano.

## Respuestas

1. **Los tres saltos** son cortes de plano heredados del segundo render, sin cambio en la pieza nueva. Los empalmes 415/416, 476/477 y 1006/1007 son además los límites de tramo del guion. No veo nada que la mezcla haya empeorado.
2. **Descapotable en f416:** es el primer fotograma de un plano nuevo y el coche ya está en cuadro (en el segundo render estaba en el mismo sitio, (≈855, 150), en f416). La regla «nada nace dentro del cuadro» vale dentro de un plano continuo; un plano que abre con el objeto ya presente no lo viola, siempre que salga por el borde (el Motor dice que sale por el borde derecho en f473, que no pude comprobar con mis hojas). Lo mismo vale para Marte en f477.
3. Veredicto: APROBADO con observaciones.

## Empalmes (hoja «bordes»)

| Empalme | Qué se ve | Juicio |
|---|---|---|
| 415 → 416 | Corte de plano: el reparto se reencuadra (≈ −100 a −165 px) y empieza el plano con el descapotable en cuadro | Corte del guion, heredado |
| 476 → 477 | Corte de plano (≈ −80 a −90 px), Marte ya en cuadro | Corte del guion, heredado |
| 685 → 686 | Sin salto | Limpio |
| 1006 → 1007 | Corte con reencuadre (Tan y Tin ≈ +200 px, escala ≈ −20 %), el rival cruza el corte | Corte del guion, heredado; ver observación 1 |
| 1128 → 1129 | Sin salto | Limpio |
| 1244 → 1245 | Sin salto | Limpio |
| 2022 → 2023 | Sin salto (cartón a cuaderno ya resuelto) | Limpio |

## Saltos de pose descontados (17)

Los de tramos no tocados (f21, f200, f1094, f1098, f1568, f1574, f1578, f1612, f1656) son idénticos al segundo render y valen lo de `revision_v3_animacion.md`: intención legible, sin error visible. En zonas nuevas:

| Fotograma | Qué es | Juicio |
|---|---|---|
| f900 | Tan pasa de brazos caídos con el lápiz horizontal a lápiz en alto y cabeza atrás (≈ 100 px) mientras Tin empuja al rival contra la estrella | Reacción legible al golpe, pero seca, sin anticipación. Observación 2 |
| f998–f1002 | Tin sigue con el brazo en alto al rival lanzado y Tan gira hacia él | Reacción legible; acción y reacción en el mismo cuadro. Aceptable |

## Actuación en las zonas nuevas

- **Fuego (f686–f1006):** el empuje de Tin al rival contra la estrella se lee; el rival se hace pequeño y sale lanzado por la derecha. El aro más fino de la onda (f896–f912) se ve y no estorba. Las llamas corren por el borde.
- **Sonda (f1129–f1244):** el recorrido de Tan con estela de polvo y el golpe a ≈ f1191 (estrella amarilla, estela fucsia) se leen. La sonda cruza ahora arriba a la derecha, sin pegarse a una cabeza (a ojo; lo confirma continuidad).
- **T11 (f2023–f2217):** el gesto de Tin se ve en el cuaderno; el rival, borrón pequeño, no compite. Tamaños de T11 ya decididos por el Motor.
- **T12–T13 (f2217–f2651):** Tin y Tan se miran y se retiran con el rival pequeño; el lápiz sale volando a ≈ f2490 y el reparto se aleja y sale. La firma del lápiz bumerán está. Con la cámara tan abierta al final no se lee la cara.
- **Cartón a cuaderno (f1884):** sigue funcionando.

## Observaciones (no bloquean)

1. Los cortes de f416, f477 y sobre todo f1007 son cortes secos sin transición motivada (sin obturador lento, desenfoque ni destello) y el de f1007 corta a mitad del vuelo del rival con un cambio de escala de ≈ 20 %. Heredado y aprobado en el segundo render; para próximas piezas, motivar el corte (regla 13 del manual 11) o llevarlo a un cambio de tramo con destello.
2. f900: darle 2–3 fotogramas de anticipación a Tan en una próxima pasada.

## Ya decidido por el Motor (no cuenta contra)

Estrella saliendo por el borde (f991–f995), cambios secos f1002, f1094, f1656, Tan casi invisible 2 fotogramas en el doblez, el corte de f1504, el gancho del rival tocando el borde superior, los tamaños de T3, T4, T7, T9 y T11. El defecto de filo de cabeza (fracción de píxel) no lo veo en ningún empalme.

## Lo que no pude comprobar

Movimiento real (todo viene de fotogramas fijos; suavidad, muelle y ritmo no los vi), cuánto se nota cada corte en teléfono, sonido y sincronía voz-gesto, la salida del descapotable en f473 (no tengo ese fotograma abierto), y los fotogramas intermedios que las hojas no muestran. Los píxeles son lectura a ojo; las coordenadas exactas de `pistas.json` las dio el Motor y no las recalculé.
