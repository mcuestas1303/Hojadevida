Veredicto: APROBADO

Firma de sonido (diseño). Vista: hojas nueva_01 a 03 (f24–f95) y lista de `motor_de_accion/sonidos/`.
(1) Conforme con mostrar la prueba MUDA al dueño como prueba de animación; hay que decirle que el silencio es a propósito (orden del Motor: «sin voz») y que no trae efectos. No hay diálogo que cotejar ni nivel que medir; el control 3 queda «no aplica, pieza muda».
(2) Las hojas confirman los eventos: contacto del jab con destello f34, pausa hasta f37; carga del gancho f38–f51; contacto del gancho con destello f52, pausa hasta f54; vuelo con estela y giro f54–f89; impacto en el suelo f90 con anillo de polvo. El rebote y el derrape (f104–f116) quedan fuera de las hojas vistas; los doy por el guion del encargo.
Banco: el banco es un generador (`sonido.py`) con: golpe, golpe_doble, silbido, silbido_caida, choque_suelo, choque_madera, choque_pilar, explosion, implosion, fuego_enciende, estallido_final. No hay archivos de muestra.

| Jugada | Fotograma | Sonido | Estado en el banco |
|---|---|---|---|
| Anticipación del jab | f20–f33 (silbido sale en f31–f33, termina en el contacto) | silbido corto del brazo, sube de tono, bajo (0.35) | Hay `silbido`; sirve |
| Contacto del jab | f33 (uno antes del contacto f34) | golpe sordo al cuerpo, grave, tipo bofetón en la panza | Falta; `golpe` es parcial (tono 110, sirve de base, pero es seco y no sordo) |
| Carga del gancho | f38–f51 | sin golpe; silencio casi total o roce de ropa muy bajo; la pausa de impacto sube la tensión | Roce: falta (opcional) |
| Silbido del gancho | f49–f51 | silbido más largo y rápido que el del jab | Hay `silbido` (variar duración) |
| Contacto del gancho | f51 (uno antes del contacto f52) | golpe seco al mentón, agudo y corto, más fuerte que el jab, con `golpe_doble` como alternativa | Falta; `golpe_doble` parcial |
| Vuelo | f54–f89 | silbido de caída/viaje, bajo y largo con leve descenso al final | Hay `silbido_caida` (0.4 s: hay que alargarlo a ≈1.2 s o repetirlo) |
| Caída | f90 | choque contra el suelo, golpe sordo y polvo | Hay `choque_suelo`; sirve |
| Rebote | tras f90, hasta el segundo toque f104 | golpe más suave que la caída, cortos, 1 o 2 | Falta (se puede hacer con `golpe` a nivel bajo) |
| Segundo toque | f104 (el sonido, un fotograma antes si se ve el contacto) | choque suave contra el suelo | Falta (`choque_suelo` más bajo) |
| Derrape | f104–f116 | roce largo que decae, ruido filtrado | Falta |

Faltan en el banco: golpe sordo al cuerpo, golpe seco al mentón, rebote (suave), derrape y roce de ropa (opcional). Silbido del vuelo: existe, hay que alargarlo.
Aviso de diseño: la pausa de impacto (f34–f37 y f52–f54) debe llevar el golpe en su primer fotograma y silencio después; no repetirlo.
