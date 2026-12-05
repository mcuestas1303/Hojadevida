# Registro de costos

Anota cada generación, también las fallidas: es lo que permite ver qué tomas están
quemando el presupuesto y corregir el prompt en vez de seguir tirando intentos.

| Fecha | Toma | Tipo (keyframe / borrador / final) | Segundos | Intento # | Costo | ¿Sirvió? | Qué falló |
|---|---|---|---|---|---|---|---|

**Hasta el 2026-11-27, nada gastado:** no hay ninguna generación; la tabla está vacía a propósito.

## Costos previstos (2026-11-27)

| Pieza | Voz | Estimación | Estado |
|---|---|---|---|
| Líneas de Tin (8 líneas, 81 sílabas) | Kevin (`f1373f24-3b96-433f-9a68-e595810ef608`) | ≈ 2,0 a 2,3 créditos | **Estimación del diseñador de sonido, no cotización**; falta cotizar y falta el sí del dueño |
| Líneas de Tan (4 líneas, 23 sílabas) | Zelda (`b7aaea29-0c88-5925-90c0-8f66754cda53`) | ≈ 0,6 a 0,7 créditos | Ídem |
| **Total de voz** | | **≈ 2,6 a 3,0 créditos** | Nada gastado |

- **De dónde sale la estimación:** `direccion.md`, sección 5.4 (sonido) y sección 7: 104 sílabas, ≈ 26 a 30 s de voz generada a unos
  0,1 créditos por segundo de voz (`video-studio/consumo.md`). Referencias de lo que costó la voz de los shorts anteriores: ≈ 3,7 (short
  3) y ≈ 3,1 (short 4, 2026-11-26, con una generación por personaje).
- **Cómo se convierte en gasto:** producción cotiza con `estimate_audio_cost` (`seed_audio`) con el texto final de la dirección,
  muestra el número al dueño y espera su sí. **Sin ese sí no se genera.** Recomendación del comercial, como en el short 4: escribir las
  cifras y las siglas del texto que se manda a la voz en letras, para que la voz no pueda leerlas de otra manera. Lo decide producción.
- **Una sola generación por personaje.** Si al oírla falla una palabra, se arregla en edición por código (gratis); regenerar solo
  la línea que falló cuesta ≈ 8 a 9 s de voz (≈ 0,9 créditos) y necesita un nuevo sí del dueño con el número a la vista.
- **Tope del brief:** el de la voz (los shorts 3 y 4 costaron ≈ 3,7 y ≈ 3,1). La estimación queda por debajo del short 3 y a la
  altura del 4.

| Concepto | Costo previsto |
|---|---|
| Imagen y video (keyframes, clips, remates) | 0 créditos: dibujo y grabación por código con el motor de acción |
| Música y efectos de sonido | 0 créditos: por código |
| Composición, subtítulos, portada y firma | 0 créditos: por código |
| **Total previsto del video** | **≈ 2,6 a 3,0 créditos** (solo voz) |

Costo de Claude (tokens) del equipo: **sin dato**, no se lleva en este registro (el resumen del consumo del estudio está en
`video-studio/consumo.md`).

## Cotización de voz (2026-12-04, `estimate_audio_cost`, `seed_audio`, sin generar)

Texto: el de `02_prompt/prompt.md`, sección 7 («Texto para generar cada voz»), palabra por palabra.

| Pieza | Voz | Créditos | Estado |
|---|---|---|---|
| Líneas de Tin (8) | Kevin (`f1373f24-3b96-433f-9a68-e595810ef608`) | 2,1 | Cotizado; **falta el sí del dueño** |
| Líneas de Tan (4) | Zelda (`b7aaea29-0c88-5925-90c0-8f66754cda53`) | 0,7 | Cotizado; **falta el sí del dueño** |
| **Total** | | **2,8** | Nada gastado. Previsto en el prompt: ≈ 2,6 a 3,0 |

**Decisión de producción:** las cifras van en letras («GTA six», «PlayStation five», «GTA five», «Red Dead Redemption two»), como en el
short 4, donde la voz salió con 0 diferencias; las palabras habladas son las mismas del prompt. Recotizado con ese texto: mismo costo
(Tin 2,1 y Tan 0,7; referencias `quote:e6Vl97J_hkmUuE_xSx0_ew` y `quote:ZxPLL4jHbtkptSz5e4pqvQ`).

## Gasto real de voz (2026-12-05, con el sí del dueño: «Sí, generá la voz»)

| Pieza | Trabajo de Higgsfield (`seed_audio`) | Costo | Estado |
|---|---|---|---|
| Voz de Tin (Kevin), 8 líneas pedidas | `20526306-4e57-4b00-aea9-4a7352f6e6e8` · 33,58 s | 2,1 créditos | Una generación. **Salió sin la primera línea («Not announced.»)**; las otras siete, 0 diferencias. Además trae dos silencios largos (2,75–5,75 s y 10–15,75 s), que se cierran al cortar |
| Voz de Tan (Zelda), 4 líneas | `e3fdca85-ba41-480e-b6bc-c795214ab03b` · 10,50 s | 0,7 créditos | Una generación; 0 diferencias |
| **Total gastado** | | **2,8 créditos** | Saldo: 859,48 → 856,68 |

Revisión con `revisar_voz.py`: `07_revision/voz_voz_tin_kevin.md` y `voz_voz_tan_zelda.md`. Ninguna persona ha escuchado el audio.
Los `.wav` están en `05_audio/` de esta máquina (y en la cuenta de Higgsfield, por su número de trabajo); no se subieron al repositorio.

**La línea que falta.** No se regeneró nada. Regenerar solo «Not announced.» está cotizado en **0,1 créditos**
(`quote:fyfQrZFS4ktHaKc--_2T1A`) y necesita el sí del dueño. Sin ella, Tin responde directamente «Rockstar hasn't announced a PC
version.», que dice lo mismo: el dato no se pierde, se pierde la respuesta corta del gancho.

## Línea que faltaba (2026-12-05, con el sí del dueño para esa pieza: «Sí, generala»)

| Pieza | Trabajo de Higgsfield (`seed_audio`) | Costo | Estado |
|---|---|---|---|
| «Not announced.» (Kevin) | `290c1931-705d-481c-9c15-0d2e1e651732` · `05_audio/voz_tin_kevin_linea1.wav`, 2,28 s | 0,1 créditos | Una generación. La frase va de 0,46 a 1,02 s, 0 diferencias (`07_revision/voz_voz_tin_kevin_linea1.md`); −17,7 LUFS, igual que el resto de la voz de Tin (−17,8). El archivo trae un ruido suelto en 2,18–2,28 s, fuera de la frase: se deja fuera al cortar |
| **Total de voz del video** | | **2,9 créditos** | |

Ninguna persona ha escuchado el audio. Falta comprobar a oído que la línea suelta empalma con la siguiente (misma voz, otra toma).

