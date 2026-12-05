# Origen y licencia de cada recurso

Todo lo que entra al video se anota aquí: imágenes, clips, música, efectos, voces, tipografías.
No se usa metraje ni audio ajeno sin permiso; dar crédito no da derechos.

> Escrito el 2026-11-27 por el comercial antes de producir y **confirmado por producción el 2026-12-05** con la herramienta y el
> trabajo real de cada fila. **Resumen: todo propio, hecho por código, salvo la
> voz, que es sintética; ninguna música, imagen, tipografía ni metraje ajeno; nada del juego, de la filtración ni del port.**

| Recurso | Archivo | Origen (generado, propio, comprado, libre) | Herramienta o autor | Licencia o condiciones | Fecha |
|---|---|---|---|---|---|
| Voz de Tin (Kevin) | 05_audio/voz_tin_kevin.wav y voz_tin_kevin_linea1.wav (no se suben) | **generado**, una generación (2,1 créditos) más la línea 1, que el generador omitió (0,1 créditos, una generación) | Higgsfield `seed_audio`, voz Kevin (`f1373f24-3b96-433f-9a68-e595810ef608`); trabajos `20526306-4e57-4b00-aea9-4a7352f6e6e8` y `e3fdca85-ba41-480e-b6bc-c795214ab03b` (las dos voces, una tanda) y `290c1931-705d-481c-9c15-0d2e1e651732` (línea 1) | Uso comercial según el centro de ayuda de Higgsfield (misma base que los shorts 3 y 4). Se declara en YouTube como contenido alterado o sintético (voz) | 2026-12-05 |
| Voz de Tan (Zelda) | 05_audio/voz_tan_zelda.wav (no se sube) | **generado**, una generación (0,7 créditos) | Higgsfield `seed_audio`, voz Zelda (`b7aaea29-0c88-5925-90c0-8f66754cda53`); misma tanda que la de Tin | Ídem | 2026-12-05 |
| Aceleración de la voz al 110 % | 05_audio/ (mezcla) | propio, edición por código | `herramientas/linea_de_tiempo.py` (común) | Propio. Es ritmo, no evasión de detecciones | 2026-12-05 |
| Efectos de sonido (golpes, choques, grieta, regla, papel que se rasga, caída, explosión, implosión, goteo, firma) | 05_audio/efectos.wav (no se sube; se regenera) | hecho por código (numpy), 0 créditos; ningún sonido grabado ni de biblioteca | `herramientas/sonido_canal.py` (banco común) | Propio | 2026-12-05 |
| Percusión (música sin melodía: patrón «tic») | 05_audio/musica.wav (no se sube; se regenera) | hecho por código, 0 créditos; ninguna música ajena ni generada | `herramientas/sonido_canal.py`, patrón «tic» | Propio | 2026-12-05 |
| Mundo, entorno `patio_tienda_de_computadoras`, piezas y versiones rotas, regla y paquete de tinta, telescopio de cartón, pestaña, fuego plano (`fuego_plano.js`), humo | fotogramas del motor | hecho por código (three.js, MIT, instalado con el sí del dueño el 2026-11-26; Chromium de la sesión) | `motor_de_accion/` | Propio; three.js, licencia MIT | 2026-12-05 |
| Tin, Tan y el rival (`@duda`, hoja v2) y sus poses | fotogramas del motor | propio: dibujo por código sobre las hojas de personaje aprobadas por el dueño | `motor_de_accion/personajes/`, `palitos.py` | Propio | 2026-12-05 |
| Firma del lápiz bumerán, textos, datos, subtítulos y portada | composición | hecho por código; tipografía Inter Display | `herramientas/componer_canal.py` (común) | Propio; Inter, SIL Open Font License 1.1 | 2026-12-05 |
| Paleta B, noche de tinta | `motor_de_accion/paletas/b_noche_de_tinta.json` | propio | Fotografía y producción del canal | Propio. No usa colores ni tipografía del juego | 2026-11-26 |
| Datos y fuentes de la capa de datos y de la descripción | `publicacion.md` | **no son un recurso gráfico:** hechos con fuente y fecha (Rockstar, PlayStation, Take-Two, Wikipedia, Steam, Malwarebytes, Huntress); las frases son propias, no se copian de ninguna nota | `comercial/2026-11-27_hechos_short5_gta_6_on_pc.md` | Se citan, no se reproducen. Ninguna imagen, logotipo, captura ni texto de las fuentes entra al video | 2026-11-27 |

**Lo que no entra, por regla:** nada del juego (imágenes, capturas, música, tipografía, logotipos, nombres de sus personajes);
nada del port no oficial ni de la filtración (ni su nombre, ni su imagen, ni cómo conseguirlo); ninguna marca como objeto del
mundo (las marcas son solo texto en la capa de datos); ninguna persona real. Si alguna pieza que se agregue no es propia, se anota
aquí antes de usarla.
