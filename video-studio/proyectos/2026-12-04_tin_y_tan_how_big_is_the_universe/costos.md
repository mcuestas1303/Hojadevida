# Registro de costos

Anota cada generación, también las fallidas: es lo que permite ver qué tomas están
quemando el presupuesto y corregir el prompt en vez de seguir tirando intentos.

| Fecha | Toma | Tipo (keyframe / borrador / final) | Segundos | Intento # | Costo | ¿Sirvió? | Qué falló |
|---|---|---|---|---|---|---|---|

**Hasta el 2026-12-05, nada gastado:** no hay ninguna generación; la tabla está vacía a propósito.

## Costos previstos (2026-12-05)

| Pieza | Voz | Estimación | Estado |
|---|---|---|---|
| Líneas de Tin (6 líneas, 62 sílabas) | Kevin (`f1373f24-3b96-433f-9a68-e595810ef608`) | ≈ 1,7 a 1,8 créditos | **Estimación del diseñador de sonido, no cotización**; falta cotizar y falta el sí del dueño |
| Líneas de Tan (6 líneas, 32 sílabas) | Zelda (`b7aaea29-0c88-5925-90c0-8f66754cda53`) | ≈ 0,9 a 1,0 créditos | Ídem |
| **Total de voz** | | **≈ 2,6 a 2,8 créditos** | Nada gastado |

- **De dónde sale la estimación:** `02_prompt/_parte_sonido.md`, sección 5.4: 94 sílabas, ≈ 26 a 28 s de voz generada (la voz se
  genera sin acelerar: dura ×1,10 lo que dura en el video, más ≈ 0,3 s de aire por línea) a unos 0,1 créditos por segundo
  (`video-studio/consumo.md`). Referencia: el short 5 costó 2,8 créditos con una cuenta parecida (los shorts 3 y 4 costaron
  ≈ 3,7 y ≈ 3,1).
- **Cómo se convierte en gasto:** producción cotiza con `estimate_audio_cost` (`seed_audio`) con el texto final, muestra el número al
  dueño y espera su sí. **Sin ese sí no se genera.** Recomendación del comercial, como en los shorts 4 y 5: escribir las cifras y las
  siglas del texto que se manda a la voz en letras («ninety-three billion light-years»), para que la voz no pueda leerlas de otra
  manera. Lo decide producción.
- **Una sola generación por personaje.** Si al oírla falla una palabra, se arregla en edición por código (gratis); regenerar solo la
  línea que falló necesita un nuevo sí del dueño con el número a la vista. La línea con más riesgo es la 6 (la única cifra).
- **Tope del brief:** el de la voz.

| Concepto | Costo previsto |
|---|---|
| Imagen y video (keyframes, clips, remates) | 0 créditos: dibujo por código con el motor de acción (cartón armado y plano técnico) |
| Música y efectos de sonido | 0 créditos: por código |
| Composición, subtítulos, portada, portal y firma | 0 créditos: por código |
| Hojas de Tin, Tan y el rival en plano técnico | **Sin dato:** las presenta el Creador de personajes; si generarlas cuesta créditos, es costo de ese método y necesita el sí del dueño |
| **Total previsto del video** | **≈ 2,6 a 2,8 créditos** (solo voz) |

Costo de Claude (tokens) del equipo: **sin dato**, no se lleva en este registro (el resumen del consumo del estudio está en
`video-studio/consumo.md`).
