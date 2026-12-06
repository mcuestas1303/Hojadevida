# Revisión de edición, v3 (prueba de mecanismo, muda)

Pieza: `06_final/prueba_bloque_b_espacio.mp4`, sha256 `185abce6eca6…`.
Medido con ffprobe: h264, 1920x1080, 30 fps, 272 fotogramas (9,07 s), píxel yuvj420p.
Miré las siete hojas `hoja_v3_00` a `hoja_v3_06` (los 272 fotogramas). No oí audio (no lo hay) ni reproduje.

## Veredicto: APROBADO como prueba de mecanismo (no para publicar)

Sin bloqueantes para mostrarla como prueba. El encadenado sin corte se sostiene: no hay saltos ni fundidos, y
la Tierra, el sistema solar y la galaxia entran y salen por movimiento y escala.

## Mapa de ritmo observado

| Fotogramas | Tramo | Lectura |
|---|---|---|
| 0–29 (1,0 s) | Pose de espera casi quieta | Largo para un arranque |
| 30–49 (0,7 s) | Toques de Tan con chispas | Denso, bien |
| 50–101 (1,7 s) | Tan se aleja y Tin se acerca, deriva lenta | Tramo flojo: poca acción |
| 102–119 (0,6 s) | Gancho de Tin, estela, Tan sale volando | El mejor tramo; las estelas se leen |
| 120–239 (4,0 s) | Viaje | Pulso plano |
| 240–271 (1,1 s) | Llegada a la Vía Láctea | Sin remate (ya anotado, no se toca) |

## Bloqueantes

Ninguno.

## Observaciones no bloqueantes (para el montaje del video largo)

1. **Viaje, f120–239:** los tres personajes mantienen la misma formación casi congelada durante 4 s, y solo Tan
   rota despacio. Es el único tramo largo con tempo uniforme. Al montar: acortar a unos 2,5–3 s
   (quitar f150–200 aprox., en que no cambia nada legible) o meter un respiro/aceleración intencionada, con el
   remate de la llegada.
2. **Parada del sistema solar, f125–200:** órbitas y Sol son casi negros y diminutos sobre negro (f140–199). La
   parada "existe" mecánicamente pero casi no se lee como sistema solar. Subir contraste o tamaño de órbitas y
   Sol, o cortar el tramo oscuro, antes de usarlo.
3. **Arranque, f0–29:** 1 s de pose casi estática. Dentro de un video largo, recortar a unos 0,4 s o entrar
   directo en el primer toque (f30), que es el gancho.
4. **Deriva, f50–101:** 1,7 s lentos entre los toques y el gancho. Recortable a la mitad (p. ej. f60–85) sin perder
   la causa y el efecto.
5. **Empalme como pieza de un video largo:** abre y cierra sobre fondo negro y formación distinta (inicio con
   Tierra grande abajo a la izquierda; fin con galaxia pequeña). La salida (f271) deja a los personajes sin
   movimiento de salida: el siguiente tramo debe recoger la galaxia ya en escala y posición f271, o necesita
   un movimiento de despedida de 5–8 fotogramas.
6. **Formato:** píxel `yuvj420p` (rango completo). Para la entrega final exportar `yuv420p` rango tv, o puede
   verse con contraste distinto según la plataforma.
7. Sin fotogramas muertos al principio ni al final: f0 y f271 ya tienen acción o composición viva.

Qué intenté en edición antes de pedir nada: todo lo anterior se arregla recortando y reordenando; no pido
regenerar nada, salvo el contraste de la parada del sistema solar (punto 2), que si no se logra con
`postpro.py color` pasa al render del guion.
