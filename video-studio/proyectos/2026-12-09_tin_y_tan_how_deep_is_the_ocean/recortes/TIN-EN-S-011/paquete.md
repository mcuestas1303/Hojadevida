# Paquete del Short del océano · TIN-EN-S-011

Generador de prompts, 2026-12-20, por orden del Motor. Short recortado del largo `TIN-EN-L-002` (pieza `4a02e13806ee`).
No se graba voz ni se cambia ninguna línea. Formato y precio: `costos/2026-12-20_cotizacion_remake_universo_y_short_oceano.md`.

**Aprobación del dueño:** llegó relatada por el Motor, que la recibió de Producción («Se entiende Hades, seguí con el
Short»). Al escribir este paquete no estaba anotada en `COORDINACION.md` ni en `REGLAS_CEREBRO.md`: la anota quien la oyó.

## Estadísticas en que se basa

- **Canal, lectura por la API oficial del 2026-12-11** (periodo del 2026-11-13 al 2026-12-11; archivo en
  `estadisticas/datos/`, que no se sube): en promedio se ve cerca de dos tercios de cada Short y unos veinte segundos por
  vista; menos de la mitad de las vistas cuentan como interesadas; los suscriptores todavía se cuentan con los dedos.
- **Dónde se va la gente** (`PARAMETROS.md`, registro del 2026-11-26): en los dos Shorts medidos la caída más fuerte está
  entre los segundos 5 y 10. Por eso el dato que sorprende entra antes del segundo 5.
- **De dónde llega la gente** (misma fuente): casi todo viene del feed de Shorts; la búsqueda es marginal.
- **Duración** (`PARAMETROS.md`): el rango de partida de los Shorts es de 15 a 45 s.
- **Lo que no hay:** ningún dato del largo del océano (se publicaba el 2026-12-20) ni de un Short recortado de un largo.
  Las lecturas diarias de la página pública del 13 al 20 de diciembre llegaron sin cifras. Este Short es el primero de su
  tipo: lo que se mida aquí es la base del siguiente.

## Lo que se entrega

| Pieza | Archivo |
|---|---|
| Partitura del Short (bloques, líneas, origen en el largo, franja, emoción) | `partitura.json` |
| Subtítulos en español de las nueve líneas | `subtitulos_es.txt` |
| Voz en inglés de las nueve líneas, como referencia | `voz_en.txt` |
| Título, filtro y descripción | `publicacion.md` y `descripcion_en.txt` |

## 1. Texto de la franja de arriba (gancho)

**`Is This the Hades Zone?`** (5 palabras)

- Es la pregunta que Tin dice en la línea 3, en los primeros cinco segundos: la franja y la voz dicen lo mismo.
- Detonante primero, como pide `historias/gancho_titulo_e_imagen.md`: lo que golpea es el nombre, no la profundidad.
- No contesta nada: la respuesta de la línea 4 es «ni cerca» y la zona Hades recién se nombra en la línea 9.
- Prueba del ancla: esto está en el video en el segundo 0 a 5, cuando Tin lo pregunta, y se contesta hacia el segundo 21.
- Debajo, en letra chica, la profundidad de cada bloque, que reemplaza a la regla del largo (queda fuera de la ventana):
  ≈ 200 m, ≈ 4,000 m, ≈ 6,000 m y, desde la línea 15, **≈ 10,935 m**, que es la única cifra protagonista.

## 2. Texto del cierre (durante la línea 19)

**`Watch the full dive`** y debajo, más chico, **`Full video on our channel`**.

- Entra cuando Tan dice «Subscribe» y se queda hasta el último fotograma, mientras lanza el lápiz.
- No dice «enlace abajo» ni señala un botón: dónde aparece el video relacionado depende de la aplicación.

## 3. Corte y duración

Orden del Motor: líneas 3, 4, 7, 8, 9, 15, 16, 17 y 19, en seis bloques (`partitura.json`).

| Bloque | Líneas | Qué hace | ≈ s |
|---|---|---|---|
| 1 | 3 y 4 | Gancho: la pregunta y «ni cerca» | 11,0 |
| 2 | 7 y 8 | El peligro: el farol se achica; sin submarino nadie sobrevive | 9,9 |
| 3 | 9 | La respuesta: qué es la zona Hades | 4,4 |
| 4 | 15 | El fondo: casi once kilómetros | 6,4 |
| 5 | 16 y 17 | Ubicación: la fosa de las Marianas es parte del Hades | 8,4 |
| 6 | 19 | Cierre hacia el largo, con el lápiz saliendo | 5,2 |

- **Suma: 45,2 s** sin aire entre bloques, medida sobre la pieza unida. Pasa por poco la meta de 40 a 45 s y queda bajo
  el tope de 50 s.
- Para caer en la meta: acortar la pausa entre las líneas 3 y 4 (35 fotogramas en el largo). Sin la línea 7 quedaría en
  ≈ 42 s, pero la línea 8 perdería a quién le contesta; no se quitó porque la orden la incluye.

## Decisiones del equipo (con su porqué)

| Decisión | Porqué |
|---|---|
| La franja repite la pregunta de Tin en vez de anunciar el dato | La caída más fuerte está entre los segundos 5 y 10: una pregunta abierta dicha y escrita a la vez da razón para quedarse hasta la línea 9 |
| La cifra grande aparece recién en la línea 15 | Si está desde el primer fotograma, contesta la pregunta de la profundidad antes de tiempo |
| Título con la frase de búsqueda aunque el tráfico sea del feed | No cuesta nada: el detonante va primero igual, y el Short queda emparejado con la miniatura del largo |
| Los recortes viven en la carpeta del largo (`recortes/`) | Es lo que el registro de códigos ya hacía con los recortes del piloto |

## Lo que queda abierto

- **El farol entra sin presentación** (bloque 2). Si en la prueba no se entiende, la salida barata es que la ventana lo
  muestre encendido un instante antes de la línea 7.
- **El arranque de la firma del lápiz:** la variante «dentro de la acción» pide el lápiz en el aire en el primer
  fotograma; en la línea 3 el lápiz va cayendo delante de ellos. Lo resuelve Producción con el molde firmado.
- **«Hades» puede sonar a «Haiti»** en las líneas 3 y 9 (aviso de la cotización). La franja y el subtítulo lo escriben.
- **Formato de las cifras de la franja:** el mismo que la regla del largo; aquí van escritas a la inglesa.
