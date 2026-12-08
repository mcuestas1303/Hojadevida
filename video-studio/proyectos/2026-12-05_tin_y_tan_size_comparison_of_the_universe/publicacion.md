# Publicación — Size Comparison of the Universe (versión 2)

> Piloto largo de Tin & Tan (`TIN-EN-L-001`, versión 2) y sus cuatro recortes (`TIN-EN-S-007` a `TIN-EN-S-010`).
> Escrita el 2026-12-07 por el Generador con `00_brief.md`, `receta.json`, la partitura y la orden v1.2. La de la
> versión 1 está en `v1/publicacion.md`. **Estado: borrador. El video no existe todavía. No se publica ni se sube
> nada:** la pieza terminada se le muestra al dueño con la puerta de presentación en PASA y publicar es otra decisión
> suya; la ejecuta solo el Manager de redes, con su método.

## Antes de publicar

1. **Hechos.** El día de publicar se reabren las fuentes de la orden (anexo A). La cifra de WOH G64 está cambiando:
   si ESO publica otra, se cambia el renglón de la descripción.
2. **Créditos.** Las líneas de abajo son las confirmadas por el Creador el 2026-12-05 (`licencias.md`). Si el campo
   profundo de la parada 10 se produce en vez de integrarse, se borra el renglón de Webb.
3. **Revisión humana** del título y de la miniatura contra el video terminado.
4. **En Studio:** «No, it's not made for kids»; sin restricción de edad; la respuesta de contenido alterado la fija
   el Manager según su método (la voz es sintética y las imágenes reales van transformadas).
5. **Ningún `.srt`** se sube: los subtítulos van quemados.
6. **Orden de salida propuesto:** el largo primero; los recortes después, uno por día, cada uno con el largo como
   «video relacionado». Las fechas las propone el Manager y las decide el dueño.
7. **Guiños:** el Motor relee su vigencia el 2026-12-10; el que haya vencido sale antes del render.

## Largo — `TIN-EN-L-001`

- **Título:** Size Comparison of the Universe
- **Título (ficha):** frase buscada «size comparison of the universe» completa, sola y al inicio; 31 caracteres;
  `revisar_titulo.py --canal tin-y-tan --idioma en --formato largo`: PASA, sin errores ni avisos, 2026-12-07.
  Variante descartada: «Size Comparison of the Universe: The Galaxy in Your Hand» (pasa de la longitud recomendada y
  no tiene demanda medida).
- **Portada (dentro del video, f7):** dos renglones, «Size Comparison» / «of the Universe».
- **Miniatura propia** (la arma Producción, 0 créditos, sin render del video; especificación en `receta.json`,
  bloque `miniatura`):
  - **No es un fotograma del video** (llevan subtítulo quemado). Formato 1280×720, menos de 2 MB.
  - **Texto:** «Size Comparison» / «of the Universe», el mismo de la portada. Ninguna cifra: «≈ 20 km» es la
    respuesta y no se adelanta.
  - **Imagen:** la mano abierta de Tan con la galaxia sobre la palma, del tamaño de una moneda (la ilustración de la
    Vía Láctea ya integrada, reducida); Tin al lado mirando la mano; el rival, fucsia, detrás y grande.
  - **Por qué:** es la misma mano que abre el video y deja la respuesta fuera: título y miniatura fijan la
    expectativa y el primer segundo la cumple (`comercial/titulos.md`, Y8 y regla 5). Hipótesis: no hay largo medido.
  - **Se mide con:** porcentaje de clics de las impresiones a 7 y 28 días (línea de base).

**Descripción** (lleva lo que la pantalla ya no lleva: cifras exactas, supuestos y fuentes; orden v1.1):

```text
If our whole galaxy fit in your hand, how big would everything we can see be? Tin and Tan chase the answer across ten stops, from Earth to the farthest light we can see.

The numbers behind each comparison (our own arithmetic on the sources named):
1. Earth: 40,075 km around the equator (NASA NSSDCA). A passenger jet at 900 km/h would need ≈ 45 hours.
2. Jupiter: 142,984 km wide, about 11 times wider than Earth (NASA NSSDCA). Same jet: about 21 days.
3. The Sun: about 109 times wider than Earth (NASA). Same jet: about 202 days.
4. WOH G64, a giant star: roughly 2,000 times the size of our Sun (ESO, Nov 21, 2024). Same jet: more than 800 years.
5. Heliopause: Voyager 1 launched on Sept 5, 1977 and entered interstellar space on Aug 25, 2012, about 122 times the Sun-Earth distance (NASA). That is almost 35 years.
6. Oort Cloud: predicted, never observed. NASA says Voyager 1 will not reach it for about 300 years.
7. Milky Way: more than 100,000 light-years across (NASA). At the speed of light, that is more than 1,000 lifetimes of 100 years.
8. Local Group: nearly 10 million light-years (NASA Goddard), about 100 Milky Ways across.
9. Laniakea: about 500 million light-years across, as mapped in 2014 (University of Hawaii), about 50 Local Groups across.
10. Observable universe: about 92 billion light-years across (NASA, 2025). If a galaxy 100,000 light-years wide were a 2 cm coin, that is ≈ 18 km (we round it to about twenty): almost four hours walking at 5 km/h.

The jet speed (900 km/h), the walking speed (5 km/h) and the coin size (2 cm) are our assumptions. Sizes on screen are not to scale between stops. The Milky Way image is an illustration.

Image credits:
Earth and heliosphere: NASA's Scientific Visualization Studio
Milky Way (illustration): NASA/JPL-Caltech/ESO/R. Hurt, CC BY 4.0, modified
Andromeda: NASA, ESA, B. Williams (University of Washington), CC BY 4.0, modified
Deep field: NASA, ESA, CSA, and STScI, CC BY 4.0, modified
NASA, ESO and ESA do not endorse this video.

Voices are synthetic. Subtitles in Spanish are part of the video.
```

## Recortes

Cada recorte lleva su descripción corta, los renglones de la lista de arriba que le tocan, el crédito de las imágenes
que contiene y el largo como «video relacionado». Ninguno nombra los guiños.

| Código | Bloque (fotogramas) | Título (`revisar_titulo.py --formato short`) | Frase buscada | Portada | Primera línea | Renglones | Estado |
|---|---|---|---|---|---|---|---|
| `TIN-EN-S-007` | B1 (0–735) | How Big Is the Sun Compared to Earth? | how big is the sun compared to earth | Sun vs Earth / Facts, Checked | «If our galaxy fit in your hand…» | 1 a 3 | Se sostiene solo |
| `TIN-EN-S-008` | B2 (735–1335) | Voyager 1: Where It Entered Interstellar Space | voyager 1 | Voyager 1 / Where It Crossed | «Same jet, one lap around a giant star?» | 4 a 6 | **Decidido por el Motor (orden v1.2, 5b):** suelto empieza una línea antes (línea 6) o no se corta; con una sola línea el referente sigue flojo (`receta.json`, `suelto_aviso`) |
| `TIN-EN-S-009` | B3 (1335–1695) | How Big Is the Milky Way? Wider Than You Think | how big is the milky way | Milky Way / How Wide? | «Then forget the probe…» | 7 a 9 | **Decidido por el Motor (orden v1.2, 5b):** suelto empieza una línea antes (línea 12) o no se corta; con una sola línea el referente sigue flojo (`receta.json`, `suelto_aviso`) |
| `TIN-EN-S-010` | B4 (1695–2592) | How Big Is the Universe If the Galaxy Is a Coin? | how big is the universe | Galaxy = a Coin / Universe = ? | «Last jump. Subscribe, then hold out your hand…» | 10 | Se sostiene solo; título nuevo, sin demanda medida. Título provisional: el Motor lo mide el 2026-12-10; no se publica antes |

**Avisos sobre los recortes:**

- **007:** el título promete el Sol frente a la Tierra y el bloque lo da como tiempo de vuelo («más de seis meses»),
  no como tamaño lado a lado en palabras; la imagen sí los pone lado a lado. Revisar contra el video terminado.
- **008 y 009:** no cumplen la regla de escribir sin referencias hacia atrás. El texto de voz es de la partitura:
  si el director creativo no cambia el arranque de las líneas 7 y 13, esos dos recortes no salen como Shorts sueltos.
  El largo no cambia.
- **010:** el título de la versión 1 («Oldest Light in the Universe…») prometía algo que este bloque ya no da; el
  nuevo pasó el filtro sin avisos el 2026-12-07. El Motor mide su demanda antes de publicarlo.

## Qué se mide

Largo: retención media y por tramo, quién sigue a los 30 s, suscriptores por mil vistas, fuentes de tráfico (cuánto
llega desde los recortes) y porcentaje de clics de la miniatura. Recortes: «visto frente a deslizado», porcentaje
visto contra los Shorts 2 a 5, suscriptores y clics al video relacionado. Lecturas a las 48 h y a los 7 días.
