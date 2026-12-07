# Medida de las referencias: ritmo, sonido y tamaño de plano (2026-12-07)

> **Quién y por qué:** Motor de contenido. El dueño autorizó el 2026-12-07 descargar los videos de referencia para
> medirlos (`REGLAS_CEREBRO.md`, misma fecha). La orden (motor 9b.3) pide topes medidos, no opinados.
>
> **Qué se hizo:** se bajaron a 360p los cinco atípicos de `2026-12-06_atipicos_de_referencias.md`, sección 7, y se
> midieron con `herramientas/medir_referencia.py`, junto con el piloto `TIN-EN-L-001` v1, **con la misma vara**.
> **Los videos no están en el repositorio** ni sus fotogramas: aquí solo hay números. 0 créditos.
>
> **Las diez piezas de estudio:** el dueño dijo después que se buscaran en YouTube y se vieran desde aquí (sección 6).
> Solo se bajaron las que publica el propio estudio o un canal con licencia; las copias de terceros no.

## 1. Las cuentas

Cómo se cuenta cada cosa está en la cabecera del programa. «Golpe de imagen» es un **sustituto**: pico de movimiento de
más del 15 % del cuadro, o corte. «Quieta en rachas» cuenta solo tramos de 0,5 s o más con menos del 2 % del cuadro
cambiando.

| Video | Dura | Quieta en rachas | Racha quieta más larga | Cortes por min | Golpes de imagen por 10 s: mediana (p10–p90) | Ventanas de 10 s sin golpe | Sonido callado (< −45 dB) | Silencio más largo |
|---|---|---|---|---|---|---|---|---|
| **Piloto TIN-EN-L-001 v1** | 84 s | 62 % | 6,8 s | 0 | **0 (0–0,3)** | 7 de 8 | **36 %** | 2,3 s |
| 2 Gods vs 3000 Stickmen! (2026) | 85 s | 15 % | 4,0 s | 15,5 | 13 (10–28) | 0 de 8 | 4 % | 1,2 s |
| STRENGTH VS SPEED: ROUND 2 (PIERCE.) | 283 s | 21 % | 12,6 s | 4,9 | 11 (2–21) | 2 de 28 | 9 % | 14,4 s |
| The Real Scale of the Universe (2026) | 494 s | 32 % | 4,0 s | 0 | 3 (0–16) | 22 de 49 | 3 % | 5,4 s |
| Universe Size Comparison 3D (2017) | 308 s | 59 % | 24,5 s | 0 | 3 (0–12) | 11 de 30 | 9 % | 26,5 s |
| Animation vs. Math (2023) | 842 s | 58 % | 24,2 s | 1,6 | 0 (0–6) | 50 de 84 | 1 % | 3,6 s |

Los silencios y rachas de más de 10 s de las referencias no se ubicaron en el video (pueden ser aviso inicial o
créditos): **sin comprobar**.

## 2. Tamaño del sujeto (leído a ojo en 24 fotogramas por video; no es medida de programa)

| Video | Alto del personaje ÷ alto del cuadro |
|---|---|
| Piloto | Un solo tamaño todo el video: ≈ 15–25 % (Producción midió 14 % en Tin y Tan). Nunca cambia |
| 2 Gods vs 3000 Stickmen! | De ≈ 25 % en el plano de multitud a más del 100 % (la cabeza llena el cuadro). Cerca de la mitad de los fotogramas son plano medio o cercano |
| STRENGTH VS SPEED: ROUND 2 | Plano normal ≈ 35–45 %; unos 8 de 22 fotogramas son primer plano (cabeza o puño de más del 50 % del cuadro) |
| Animation vs. Math | ≈ 50–60 % cuando el personaje actúa; baja a ≈ 5–10 % solo cuando lo que se muestra es la idea (el círculo, la gráfica) |
| Los dos de escala del universo | No hay personajes. El objeto ocupa entre la mitad y todo el alto del cuadro |

## 3. Lo que dicen las cuentas

1. **La imagen quieta no separa al piloto de las referencias.** Dos de cinco (el clásico de 2017 y «Animation vs.
   Math») están tan quietas como el piloto por esa medida. La medida por área del cuadro castiga al sujeto pequeño
   sobre fondo liso: no sirve sola como tope.
2. **Lo que sí lo separa son los golpes y su vaivén.** El piloto tiene 0 golpes de imagen por 10 s y nunca pasa de 1.
   Las cinco referencias tienen ráfagas (p90 de 6 a 28) y respiros (p10 de 0 a 10). Las de escala del universo, que
   son el género del piloto, descansan mucho (cuatro de cada diez ventanas sin golpe) pero llegan a 12–16 en ráfaga.
   Eso es el «se acelera y se desacelera» que pidió el dueño, en número.
3. **El sonido de las referencias casi no se calla** (1 a 9 % del tiempo). El archivo del piloto está en silencio
   digital el 36 % del tiempo, en huecos de ≈ 0,34 s cada medio segundo: el sonido llega a pulsos y entre pulso y pulso
   no hay nada. **Lo comprueba Producción** (puede ser la música o la mezcla); el Motor solo da la cuenta.
4. **Ninguna referencia mantiene un solo tamaño de sujeto.** Las de palitos van de plano abierto a primer plano; el
   piloto no cambia nunca.
5. **De la voz no se puede decir nada con estos cinco.** Tres no tienen subtítulos automáticos (indicio de que no hay
   narración, sin comprobar), de «Animation vs. Math» YouTube no dejó bajar los subtítulos y «2 Gods…» trae 71
   palabras en 85 s. Los atípicos del nicho cargan la emoción con imagen y música, no con narrador. **Los topes de voz
   siguen sin número**: salen de referencias con narrador, que no están en esta lista.

## 4. Topes de arranque para la orden (hipótesis; n = 5, medidas sustitutas)

Se miden en la pieza terminada con `medir_referencia.py`, igual que las referencias.

| Tope | Valor de arranque | De dónde sale | Piloto v1 |
|---|---|---|---|
| Golpes de imagen por 10 s, mediana | 3 o más | las dos de escala del universo | 0 |
| Golpes de imagen por 10 s, ráfaga (p90) | 12 o más | mínimo del p90 de las de escala | 0,3 |
| Ventanas de 10 s sin golpe | la mitad o menos | la peor de las de escala: 45 % | 7 de 8 |
| Racha de imagen quieta más larga | 4 s | las dos referencias recientes | 6,8 s |
| Sonido callado | 5 % o menos del tiempo, fuera de silencios escritos | cuatro de cinco entre 1 y 9 % | 36 % |
| Silencio de sonido más largo | 1,5 s, fuera de silencios escritos | «2 Gods…»: 1,2 s; las demás, sin ubicar | 2,3 s |
| Tamaño del sujeto | acción 35–45 %; emoción 50 % o más; abierto (15 % o menos) solo cuando lo que se muestra es la escala; al menos tres tamaños en el video | lectura a ojo | uno solo, ≈ 14 % |
| Imagen quieta por área | **sin tope** hasta tener una medida que no castigue al sujeto pequeño | punto 1 | — |
| Voz (silencio, cambio entre líneas) | **sin número** | punto 5 | — |

## 5. Límites

- Cinco videos, uno de ellos de 2017 (sesgo de antigüedad). Son atípicos por vistas; no se midió ningún video normal
  de los mismos canales, así que no se sabe si estas cuentas los distinguen de los que no despegaron.
- El golpe de imagen y la zona en movimiento son sustitutos; el tamaño del sujeto es lectura a ojo.
- Ninguna de estas cuentas dice que una pieza emocione: filtran lo que se sabe que falla.

## 6. Las piezas de estudio (añadido el mismo día)

El dueño, textual: «Podes buscarlas en youtube y verlas desde acá solo instala whisper par que podas escucharlo». No
hizo falta instalar nada: el «oído» del estudio (Whisper small.en con sherpa-onnx, autorizado el 2026-11-23) ya estaba.

**Qué se encontró en un canal oficial o con licencia, y qué no:**

| Pieza | Qué hay | Estado |
|---|---|---|
| «Piper» | Fragmento de 95 s en el canal Disney UK | medido |
| «Bao» | Escena inicial, 135 s, canal Pixar, en pantalla partida con el guion gráfico | medido (la pantalla partida deforma las cuentas de imagen) |
| *John Wick*, club nocturno | Clip de 208 s en Movieclips (los últimos ≈ 30 s son la cortinilla del canal) | medido |
| *Spider-Verse* | «First 9 Minutes», canal Sony Pictures Animation | YouTube lo da como no disponible desde aquí |
| *Mad Max: Fury Road* | Clips en Movieclips | piden iniciar sesión por edad; no se usó la cuenta del dueño |
| «For the Birds», «Presto», «Paperman», «Feast», «Bilby» | Completos solo en copias de terceros; de «Paperman» el estudio publica el avance | **no se bajaron** |

| Pieza | Dura | Quieta en rachas | Racha quieta más larga | Cortes por min | Plano: mediana (p10–p90) | Golpes de imagen por 10 s: mediana (p10–p90) | Sonido callado | Tramos de 4 s con palabras |
|---|---|---|---|---|---|---|---|---|
| «Piper» (fragmento) | 95 s | 16 % | 4,9 s | 5,7 | 9,0 s (3,0–18,0) | 9 (2–23) | 18 % | 0 % |
| «Bao» (escena inicial) | 135 s | 39 % | 10,0 s | 12,5 | 3,7 s (1,7–7,8) | 5 (1–8) | 20 % | 0 % |
| *John Wick* (club) | 208 s | 4 % | 5,3 s | 9,5 | 3,0 s (0,8–12,5) | 18,5 (11–25) | 1 % | 8 % |
| Piloto v1, para comparar | 84 s | 62 % | 6,8 s | 0 | un solo plano | 0 (0–0,3) | 36 % | 81 % |

**Tamaño del sujeto, a ojo:** «Piper» pasa de la cara llenando el cuadro (más del 100 %) a cuerpo entero al 40–60 % y a
la bandada en plano abierto: al menos cuatro tamaños en 95 s. *John Wick* trabaja casi todo en plano medio (de la
cintura hacia arriba).

**Lo que añaden:**

1. **Las piezas de estudio casi no hablan.** «Piper» y «Bao», cero palabras; *John Wick*, 15 palabras en 208 s. El
   piloto tiene palabras en ocho de cada diez tramos de 4 s. El nivel que el dueño puso como vara lleva la emoción con
   cuerpo, plano y sonido; la voz no es lo que la carga. (El oído cuenta tramos con palabras, no segundos exactos:
   Producción mide 49 % de voz en el piloto por línea de tiempo.)
2. **Confirman los topes de arranque** de la sección 4: racha quieta de 4 a 5 s en las piezas enteras, golpes de imagen
   con mediana de 5 a 18 y ráfaga de 8 a 25.
3. **El sonido de un corto de estudio sí calla** (18–20 % en «Piper» y «Bao», con silencios de 1,8 a 3,0 s): son
   silencios dentro de un fondo de ambiente, no huecos entre pulsos. El tope de 5 % sale de los atípicos del nicho y
   queda como hipótesis; lo que no aparece en ninguna referencia es el patrón de pulso y vacío del piloto.
4. Son fragmentos, no las piezas completas: no sirven para la curva entera (giros por minuto, dónde cae el pago).
