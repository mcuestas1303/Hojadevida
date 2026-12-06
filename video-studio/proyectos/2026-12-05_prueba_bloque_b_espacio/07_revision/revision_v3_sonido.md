# Revisión v3, sonido (prueba del bloque B, piloto «Size Comparison of the Universe»)

Pieza: `06_final/prueba_bloque_b_espacio.mp4`, sha256 `185abce6eca6…`. ffprobe: solo una pista de video (h264, 9.07 s); no trae audio, como corresponde a una prueba muda.

## Qué se revisó
Eventos del motor (30 fps) contra las hojas `hoja_v3_00`, `_02` y `_05`. Las hojas `_01`, `_03`, `_04` y `_06` no se abrieron, así que lo que dependa de ellas queda marcado «por confirmar».

| Evento | Cuadro | Segundo | Qué se ve | ¿Se puede sonorizar? |
|---|---|---|---|---|
| golpe 1 (toque de Tan) | 29 | 0.97 | Contacto con destello amarillo en f30–f33 | Sí. El sonido debe caer en f30, un cuadro después del marcado: el cuadro 29 es de aproximación. |
| golpe 2 | 39 | 1.30 | Chispas que se dispersan f34–f39; el contacto del segundo toque está en la hoja `_01` | Por confirmar. Con lo visto en la hoja `_00`, f39 parece cola de partículas del primer toque y no un contacto nuevo. |
| golpe_grave (gancho de Tin) | 101 | 3.37 | Estrella de contacto en f102–f105, Tan se despega con estela | Sí, con claridad. Va en f102, un cuadro después del marcado. |
| despegue | 104 | 3.47 | Tan sale volando con estela y chispas f105–f119 | Sí. Es un barrido que arranca justo con el golpe grave. |
| escala_tierra | 108 | 3.60 | La Tierra está fija y visible todo el tramo; no se ve cambio en f108 | Débil. Sin señal visual, el sonido sería arbitrario. |
| escala_sistema_solar | 121 | 4.03 | Hoja `_03`, no abierta | Por confirmar. |
| escala_via_lactea | 202 | 6.73 | En f202 no pasa nada visible: la galaxia entra desde abajo en f226–f240 | No como está. El cambio visible llega unos 24 cuadros (0.8 s) después del evento. |

## Tramo casi negro f200–f222
Solo se ven los tres personajes y un punto casi invisible. No hay efecto ni destello al que anclarse. El sonido tendrá que sostener ese tramo (aprox. 0.75 s) con un bajo o un zumbido de viaje que crezca, y resolverlo cuando entra la galaxia en f225.

## Veredicto: APROBADO
Se aprueba como prueba de mecanismo, para mostrársela al dueño; no se aprueba para publicar. La imagen da con qué trabajar en los tres eventos principales: el primer toque, el gancho y el despegue (f30, f102, f105).

## Bloqueantes para la prueba
Ninguno.

## Pedidos a la imagen y notas para el video real
1. Hacer que el cuadro marcado coincida con el contacto visible. Hoy los eventos caen 1 cuadro antes (f29→f30, f101→f102). Para el sonido es tolerable, pero conviene que el motor marque el cuadro del impacto.
2. El golpe 2 (f39): confirmar en la hoja `_01` que hay un contacto visible. Si no lo hay, darle un destello como al primero, o moverlo al cuadro del contacto real.
3. Cada parada del viaje debe llevar una marca visual en el mismo cuadro del evento: un destello, un cambio de brillo o la entrada del cuerpo celeste. Eso aplica a la Tierra (f108) y a la Vía Láctea (f202 contra la entrada real en f226). Sin marca visual, el sonido de cada escala suena desfasado.
4. Los cortes de escala pueden sonorizarse con un barrido tipo «whoosh» que sube de tono y asienta en el cuadro del cuerpo. La música, si la hay, tiene que dejar silencio o un hueco en el cuadro del gancho para que el golpe grave se oiga.
5. Cuando el video real tenga voz, ninguno de los golpes debe coincidir con una palabra clave. Revisar la mezcla a −14 LUFS cuando exista el video completo.
