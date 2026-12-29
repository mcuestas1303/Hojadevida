# Plantilla «reel de frases en red»

Copia de una plantilla en tendencia de CapCut/TikTok, hecha con nuestras herramientas: clip vertical de fondo,
título y seis frases unidas por una línea en zigzag. **Igual a la plantilla** (regla del dueño, 2026-12-29: «necesito
que sea igual a la plantilla»): mismas frases, misma duración, mismas posiciones y el texto quieto en pantalla de
punta a punta, como en el original. Lo único propio es la letra (Inter Display, OFL), el clip y la música con licencia.
TikTok y CapCut solo se consultan; no se operan. 0 créditos.

## Cómo se usa
1. Elegir la plantilla en tendencia (lo decide el Motor) y **medirla en su vista previa**: duración exacta, frases,
   si el texto aparece de a poco o está fijo, y la posición de cada elemento (cuadro a cuadro).
2. Bajar (con el sí del dueño) un clip vertical y una pista sin Content ID; licencias en `licencias.md`.
3. Copiar `reel_frases_ejemplo.json` y llenar clip, música, título, frases, `duracion` y `plantilla_duracion`
   (la medida), `firma` (la cuenta) y el `tramo` del clip. Si la plantilla es otra, va su `disposicion`
   (mismas claves que `DISPOSICION` en `herramientas/reel_frases.py`).
4. `python herramientas/reel_frases.py <config.json>` (≈ 10 min en la PC).
5. **Control bloqueante:** `python herramientas/comparar_con_plantilla.py <config.json>` debe decir PASA
   (duración ± 0,2 s, título y puntos en su lugar del primer al último cuadro). Si no pasa, no va a revisión.
6. Revisión de los cinco oficios y `puerta_de_presentacion.py`; entrega al Manager, que publica.
7. Al publicarse, se borran clip y pista; queda `licencias.md`.

Por qué existe el control: la v1–v5 de REEL-PAI-001 duraban 16 s (la plantilla 15,2) y hacían aparecer las frases
de a una (en la plantilla están fijas); pasaron cinco revisiones porque nadie comparaba contra la plantilla.

Primera pieza: REEL-PAI-001 (meca_trading, 2026-12-29), plantilla CapCut 7681836662057405712 «No es suerte».
