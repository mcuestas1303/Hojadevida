# Origen y licencia de cada recurso

Todo lo que entra al video se anota aquí: imágenes, clips, música, efectos, voces, tipografías.
No se usa metraje ni audio ajeno sin permiso; dar crédito no da derechos.

> Escrito el 2026-12-05 por el comercial, **antes de producir**: es el plan de origen de cada recurso. Ningún archivo existe todavía;
> la columna «Archivo» dice dónde quedará. Cuando producción construya y genere, confirma cada fila con la herramienta y el trabajo
> real (en la voz, el número de trabajo de Higgsfield) y la fecha. **Resumen: todo propio, hecho por código, salvo la voz, que es
> sintética; ninguna imagen de agencias espaciales ni de telescopios, ninguna música, tipografía ni metraje ajeno.**

| Recurso | Archivo | Origen (generado, propio, comprado, libre) | Herramienta o autor | Licencia o condiciones | Fecha |
|---|---|---|---|---|---|
| Voz de Tin (Kevin), 6 líneas | 05_audio/voz_tin_kevin.wav | **generado** (una generación, por hacer, con el sí del dueño; estimación ≈ 1,7 a 1,8 créditos) | Higgsfield `seed_audio`, voz Kevin (`f1373f24-3b96-433f-9a68-e595810ef608`); trabajo: por generar | Uso comercial según el centro de ayuda de Higgsfield (misma base que los shorts 3, 4 y 5); se vuelve a confirmar al generar | por generar |
| Voz de Tan (Zelda), 6 líneas | 05_audio/voz_tan_zelda.wav | **generado** (una generación, por hacer, con el sí del dueño; estimación ≈ 0,9 a 1,0 créditos) | Higgsfield `seed_audio`, voz Zelda (`b7aaea29-0c88-5925-90c0-8f66754cda53`); trabajo: por generar | Ídem | por generar |
| Aceleración de la voz al 110 % | 05_audio/ (mezcla) | propio, edición por código | `codigo/audio.py` del proyecto | Propio. Es ritmo, no evasión de detecciones | por hacer |
| Efectos de sonido (golpes, choques, antena, tanque, cornisa, portal, compás, punto de luz, estallido, paraguas, papel que se rasga, firma) | 05_audio/efectos.wav (no se sube; se regenera) | hecho por código (numpy), 0 créditos; ningún sonido grabado ni de biblioteca; **ningún sonido de telescopio, de sonda ni de agencia** | `codigo/audio.py` y el catálogo del motor | Propio | por hacer |
| Música (cama y pulso sin melodía reconocible) | 05_audio/musica.wav (no se sube; se regenera) | hecho por código, 0 créditos; ninguna música ajena ni generada | `codigo/audio.py` | Propio | por hacer |
| Mundo del lado A: azotea de cartón, tanque, antena, escalera, cornisa, telescopio de cartón, pestaña, `torre_de_pc_rota`, fuego y humo | fotogramas del motor | hecho por código (three.js, MIT, instalado con el sí del dueño el 2026-11-26; Chromium de la sesión) | `motor_de_accion/` | Propio; three.js, licencia MIT | por hacer |
| **El portal** (disco de papel azul trazado con compás, aro del cruce) | fotogramas del motor | hecho por código; **diseño propio**: no copia forma, color ni sonido del portal de ninguna obra (dirección, regla 12) | `motor_de_accion/`, definido por el director de fotografía | Propio | por hacer |
| **Mundo del lado B: plano técnico** (cuadrícula, cotas, esfera, punto de luz, galaxias en espiral, compás de tinta, cajetín, asterisco) | fotogramas del motor | hecho por código; técnica nueva por construir | `motor_de_accion/` | Propio | por hacer |
| Tin, Tan y el rival (`@duda`) en cartón armado y sus poses | fotogramas del motor | propio: dibujo por código sobre las hojas de personaje aprobadas por el dueño | `motor_de_accion/personajes/`, `palitos.py` | Propio | por hacer |
| **Tin, Tan y el rival en plano técnico** | hojas por aprobar | **pendiente.** Existe una prueba sin aprobar de Tin y Tan («plano azul», Creador de personajes, 2026-12-04); del rival no hay hoja. **No entran al video hasta que el dueño las apruebe**; su origen y herramienta se anotan aquí cuando existan | Creador de personajes | Sin dato hasta que existan | por aprobar |
| Firma del lápiz bumerán, textos, cifra, subtítulos y portada | composición | hecho por código (`componer.py`); tipografía Inter Display | `codigo/componer.py` del proyecto | Propio; Inter, SIL Open Font License 1.1 | por hacer |
| Paleta B, noche de tinta, y su variante de plano técnico (azul `#1F4E8C`) | `motor_de_accion/paletas/b_noche_de_tinta.json` y variante `plano_tecnico` por añadir | propio | Fotografía y producción del canal | Propio. El azul lo fijó el Generador el 2026-12-04 | 2026-12-05 |
| Datos y fuentes de la descripción | `publicacion.md` | **no son un recurso gráfico:** hechos con fuente y fecha (NRAO, Astronomy, Wikipedia, NASA, NPR, Popular Science); las frases son propias, no se copian de ninguna nota | `comercial/2026-11-27_hechos_short6_how_big_is_the_universe.md` | Se citan, no se reproducen. Ninguna imagen, gráfico, fotografía ni texto de las fuentes entra al video | 2026-11-27 |

**Lo que no entra, por regla:** ninguna imagen ni fotografía de la NASA, la ESA, Hubble, Webb ni de ningún telescopio u observatorio;
ningún gráfico de las fuentes; ninguna música ajena; el portal no copia el de ninguna obra; ningún personaje fuera de
`personajes/REGISTRO.md` (Tin, Tan y el rival). Si alguna pieza que se agregue no es propia, se anota aquí antes de usarla.
