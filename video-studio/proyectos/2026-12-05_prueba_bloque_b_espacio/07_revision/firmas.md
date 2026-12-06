# Firmas de los oficios — prueba del bloque B del piloto del universo (2026-12-05)

Lo lee `herramientas/puerta_de_presentacion.py`. **No es una pieza terminada:** es una prueba de mecanismo de 9 s (272 fotogramas,
16:9), muda, sin subtítulos, voz ni datos (orden de arranque del Motor de contenido, sección 12, bloque B: pelea sin suelo, combo en
el aire y viaje encadenado con Tin y Tan detrás). Los oficios aprueban que se le muestre al dueño, no que se publique.
Pieza: `06_final/prueba_bloque_b_espacio.mp4` (no va al repositorio).

| Oficio | Pieza (sha256, 12 primeros) | Veredicto | Informe | Fecha |
|---|---|---|---|---|
| animacion | `185abce6eca6` | APROBADO | `revision_v3_animacion.md` | 2026-12-05 |
| fotografia | `185abce6eca6` | APROBADO | `revision_v3_fotografia.md` | 2026-12-05 |
| sonido | `185abce6eca6` | APROBADO | `revision_v3_sonido.md` | 2026-12-05 |
| edicion | `185abce6eca6` | APROBADO | `revision_v3_edicion.md` | 2026-12-05 |
| continuidad | `185abce6eca6` | APROBADO | `revision_v3_continuidad.md` | 2026-12-05 |

**Historia:** continuidad dijo NO dos veces. La primera (`revision_v1_continuidad.md`) por seis motivos: rival cortado por el borde,
Tin detrás de Tan, cabeza de Tin sobre la pierna del rival, calcos de 9 fotogramas, Tin sin lápiz ni brazos a la vista y rival más
grande que el tope. La segunda (`revision_v2_continuidad.md`) por uno nuevo: el gancho de Tin no conectaba. El tercer intento lo
autorizó el dueño a través del Motor. En esta versión el motor coloca a quien pega para que el puño de atrás llegue al mentón del
que recibe, mida lo que mida, y el brazo sale largo y a la vista.

**Controles automáticos previos a las firmas** (PASAN sobre esta versión): `control_empalme.py` (borde de imagen 0 de 255 en las
tres paradas, 0 cruces sobre un astro, contraste mínimo 3,35:1, ninguna aparición de golpe) y `control_de_personajes.py`, ahora con
nueve comprobaciones; las dos nuevas: todo golpe de fuerza 2 o 3 conecta (aquí: puño a 9 px y estrella a 1 px del rival, cabezas
separadas) y la mano del lápiz de Tin no queda sobre su cara. Control de destellos: PASA.

**Límites de estas firmas:** todos revisaron hojas de fotogramas, no el video en movimiento. Fotografía no miró f40–f79, animación
no miró f200–f239 y sonido miró tres de las siete hojas; edición y continuidad vieron las siete. Anotado sin bloquear, para el video
real: vuelo de Tin y Tan todavía rígido y rival quieto al llegar (animación); cuadro cargado arriba a la izquierda y astros tenues
(fotografía); viaje de 4 s con pulso plano, arranque y deriva recortables, exportar en rango tv (edición); los eventos se marcan un
fotograma antes del impacto visible y las paradas del viaje no llevan marca visual en su fotograma (sonido); visera de Tin rozando
al rival en la anticipación, puño tapado por la estrella en el contacto, Tan sobre la cabeza del rival tras el segundo toque y
tramo casi negro f200–f222 (continuidad). La llegada floja a la Vía Láctea quedó como «no tocar» por orden del Motor.
