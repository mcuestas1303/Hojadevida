# Publicación — Size Comparison of the Universe

> Piloto largo de Tin & Tan (`TIN-EN-L-001`) y sus cuatro recortes (`TIN-EN-S-007` a `TIN-EN-S-010`). Escrita el
> 2026-12-05 por el Generador con `00_brief.md`, `receta.json` y la orden del Motor. **Estado: borrador. El video no
> existe todavía. No se publica ni se sube nada:** el piloto terminado se le muestra al dueño y publicar es otra
> decisión suya; la ejecuta solo el Manager de redes, con su método y su búsqueda del día.

## Antes de publicar

1. **Hechos.** El día de publicar se reabren las diez fuentes de la orden (sección 3). La cifra de WOH G64 está
   cambiando: si ESO publica otra, se cambia la tarjeta o se quita, no se deja sin fecha.
2. **Créditos.** Las líneas de abajo son las exactas de cada página, confirmadas por el Creador el 2026-12-05
   (`licencias.md`, con URL y fecha). Si la parada 10 se produce en vez de integrarse, se borra el renglón de Webb.
3. **Revisión humana** del título contra el video terminado.
4. **En Studio:** «No, it's not made for kids»; sin restricción de edad; la respuesta de contenido alterado la fija el
   Manager según su método (la voz es sintética y las imágenes reales van transformadas).
5. **Ningún `.srt`** se sube: los subtítulos van quemados.
6. **Orden de salida propuesto:** el largo primero; los recortes después, uno por día, cada uno con el largo como
   «video relacionado». Las fechas las propone el Manager y las decide el dueño; van al calendario y a Google Calendar.
7. **Firma en los recortes:** «dentro de la acción» (aprobada por el dueño el 2026-12-05); continuidad comprueba en cada
   recorte que el lápiz está en el aire en el primer fotograma y saliendo en el último.

## Largo — `TIN-EN-L-001`

- **Título:** Size Comparison of the Universe
- **Título (ficha):** frase buscada «size comparison of the universe» completa y al inicio; 31 caracteres; `revisar_titulo.py --formato largo`, 0 errores, 2026-12-05.
- **Portada (dentro del video, f7):** dos renglones, «Size Comparison» / «of the Universe».
- **Miniatura propia (definida el 2026-12-06; la arma Producción, 0 créditos, sin render del video):** especificación completa en `receta.json`, bloque `miniatura`.
  - **No es un fotograma del video:** el fotograma 30 lleva subtítulo quemado y no sirve.
  - **Formato:** 1280×720, menos de 2 MB.
  - **Texto:** «Size Comparison» / «of the Universe», el mismo de la portada, letra por letra. Sin subtítulo, tarjeta, cifra, fuente ni fecha; nunca todo en mayúsculas.
  - **Imagen:** el contraste de la parada 3: el borde del Sol llenando un lado y la Tierra como una canica junto a él; Tin y Tan volando hacia ellos con su estela y el rival en fucsia por delante.
  - **Composición:** texto en la mitad izquierda, legible al 25 %; nada importante en la esquina inferior derecha (marca de duración); sin blanco puro; sin guiños.
  - **Por qué:** título y miniatura fijan la expectativa y los primeros segundos la cumplen (`comercial/titulos.md`, Y8 y regla 5). No hay ningún largo medido en el canal: es hipótesis.
  - **Se mide con:** porcentaje de clics de las impresiones a 7 y 28 días (línea de base). Si queda bajo, primero se prueba sin texto.
  - **Controles antes de entregar al Manager:** `revisar_texto.py`, legibilidad al 25 %, nada tapado ni cortado (`manual/12`).

**Descripción:**

```text
From Earth to the oldest light we can see, in ten stops. Tin and Tan chase one doubt across the universe, and every hit is a jump in scale.

Earth: 12,756 km wide (NASA NSSDCA)
Jupiter: 11 times wider than Earth (NASA)
The Sun: about 109 times wider than Earth (NASA Space Place)
WOH G64: roughly 2,000 times the size of our Sun (ESO, Nov 21, 2024)
Heliopause: Voyager 1 crossed it about 19 billion km from the Sun (NASA)
Oort Cloud: predicted, never observed (NASA)
Milky Way: more than 100,000 light-years across (NASA)
Local Group: nearly 10 million light-years (NASA Goddard)
Laniakea: about 500 million light-years across, as mapped in 2014 (University of Hawaii)
Observable universe: more than 90 billion light-years across (NASA)

Sizes on screen are not to scale between stops. The Milky Way image is an illustration.

Image credits:
Earth and heliosphere: NASA's Scientific Visualization Studio
Milky Way (illustration): NASA/JPL-Caltech/ESO/R. Hurt, CC BY 4.0, modified
Andromeda: NASA, ESA, B. Williams (University of Washington), CC BY 4.0, modified
Deep field: NASA, ESA, CSA, and STScI, CC BY 4.0, modified
NASA, ESO and ESA do not endorse this video.

Voices are synthetic. Subtitles in Spanish are part of the video.
```

## Recortes

Cada recorte lleva su descripción corta, el dato con su fuente, la línea de crédito de las imágenes que contiene y el
largo como «video relacionado». Ninguno nombra los guiños.

| Código | Bloque | Título (`revisar_titulo.py --formato short`, 0 errores) | Frase buscada | Portada | Primera línea | Créditos que lleva |
|---|---|---|---|---|---|---|
| `TIN-EN-S-007` | apertura + B1 | How Big Is the Sun Compared to Earth? | how big is the sun compared to earth | Sun vs Earth / Facts, Checked | «How big is everything?» | NASA SVS |
| `TIN-EN-S-008` | B2 | Voyager 1: Where It Entered Interstellar Space | voyager 1 | Voyager 1 / Where It Crossed | «Is any star bigger?» | NASA SVS |
| `TIN-EN-S-009` | B3 | How Big Is the Milky Way? Wider Than You Think | how big is the milky way | Milky Way / How Wide? | «How wide is our galaxy?» | ESO; ESA/Hubble |
| `TIN-EN-S-010` | B4 | Oldest Light in the Universe: As Far as We Can See | oldest light in the universe | Oldest Light / Facts, Checked | «What's the farthest light?» | ESA/Webb, si se integra |

**Avisos sobre los títulos de los recortes:** el `008` lleva el título que coincide con lo que el video da (dónde cruzó la Voyager 1, no dónde está hoy): decisión del Motor del 2026-12-05, por la regla de que el título no promete lo que el video no da. «How Far Is Voyager 1 From the Sun?» queda como candidato solo si el recorte muestra además la distancia de hoy (tarjeta opcional `voyager_hoy` de la receta) y el barrido de demanda del Motor lo respalda. El `010` pasó con un aviso menor de mayúsculas («As»). El `008` abre con la pregunta de la estrella y no con la de su título: debilidad anotada para medir, no para corregir ahora.

## Qué se mide

Largo: retención, porcentaje visto, fuentes de tráfico (cuánto llega desde los recortes), suscriptores. Recortes:
«visto frente a deslizado», porcentaje visto contra el short 4, suscriptores, clics al video relacionado. Lecturas a
las 48 h y a los 7 días.
