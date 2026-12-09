# Revisión de edición v3 (segundo render) — TIN-EN-L-001 «Size Comparison of the Universe»

- **Pieza:** `06_final/tin_en_l_001_size_comparison_of_the_universe_v2.mp4` · sha256 (12) `610700880ba1` (comprobado con `sha256sum`).
- **Fecha:** 2026-12-08 · **Oficio:** editor de video.
- **Veredicto: APROBADO con observaciones** (ninguna bloquea; ningún error de texto).
- **Alcance:** fotogramas y medidas con ffmpeg/ffprobe, no reproducción: no oigo ni juzgo la sincronía fina con la voz. Miniatura fuera de esta firma.

## Contenedor (ffprobe)

- H.264 High, yuv420p, 1920x1080, 30/1 fps, 2.652 fotogramas, 88,400 s. AAC LC 48 kHz mono, presente, 88,400 s (misma duración que el video). Un solo contenedor mp4, inicio en 0.
- Mezcla −14,1 LUFS integrados, pico −1,8 dBFS en mi medida (ebur128 sin sobremuestreo; el control dio −1,9 dBTP): dentro de lo pedido.
- `blackdetect` (≥ 0,1 s): ninguno. Cierre: f2600 con contenido; f2632 y f2651 son crema plano uniforme (≈ #F0E7D1 tras la compresión; paleta papel). No hay negro al final. En f0 hay un fotograma de papel vacío antes de que entren los personajes (f1): irrelevante.
- Ningún `.srt` entra en la entrega: los de `02_prompt/` son de trabajo y el texto va quemado en la imagen.

## Texto leído letra por letra (fotogramas del mp4 a 1920 px)

**Portada (f12–f48, f30 leído a tamaño completo):** «Size Comparison / of the Universe» (subrayado cian). Bien. Entra con un fundido corto (f7 semitransparente, gris: 1–2 fotogramas, menor).

**Tarjetas y etiquetas** (coinciden con `receta.json` y `codigo/video.py`):
- f1180 «Heliopause» (tarjeta f1128–f1244, arriba a la izquierda; no toca a la Voyager ni a ningún personaje).
- f1390 «Oort Cloud» (f1339–f1433).
- f1560 «illustration» (f1460–f1660, mientras la lámina de la Vía Láctea está a la vista; es el rótulo obligatorio de la receta).
- f2060 «Observable universe»; f2130 y f2300 «Observable universe» + placa cian «≈ 20 km» (con «≈»; la cifra entra en f2079 según el cambio de la caja; ver observación 5).
- **Laniakea: en esta versión no hay tarjeta de Laniakea ni cifra alguna de Laniakea en pantalla** (la receta v2 solo lleva cuatro rótulos de nombre y la cifra del remate; el subtítulo 15 dice «el supercúmulo que nos rodea», sin número). La nota del Motor («about 500 million light-years across») queda sin objeto en esta pieza: si más adelante vuelve una tarjeta con cifra, debe decir eso.
- Sin cifras sueltas, sin año, sin fuente en pantalla (regla A15 de la orden).

**Subtítulos en español (20), leídos en el fotograma central de cada línea, a tamaño real:** coinciden letra por letra con `receta.json` (`voz[].es`) y con `02_prompt/subtitulos_es.srt`:
1 «Si nuestra galaxia cupiera en tu mano, ¿qué tan grande es todo lo que podemos ver?» · 2 «Ese garabato retrocede cada vez que puedes sentir un tamaño.» · 3 «La Tierra en avión de pasajeros, sin escalas: casi dos días para darle la vuelta.» · 4 «Mismo avión, planeta más grande: ¿días o semanas? Haz tu apuesta.» · 5 «Semanas, no días, solo para rodear Júpiter una sola vez.» · 6 «¿Y el Sol? Más de seis meses sin aterrizar nunca.» · 7 «Mismo avión, una vuelta a una estrella gigante: fácil, ¿no?» · 8 «No vivirías lo suficiente para terminar una vuelta.» · 9 «Creció. Entonces hace falta otra regla: tu propia vida.» · 10 «¿Naciste el día que despegó la Voyager 1? Tendrías casi treinta y cinco años cuando cruzó por aquí.» · 11 «Nadie que viva hoy verá llegar esa sonda.» · 12 «¿Y esta nube de aquí afuera? Nadie la ha visto jamás.» · 13 «Entonces olvida la sonda. Viajemos en un rayo de luz.» · 14 «Nuestra galaxia igual te cuesta más de mil vidas.» · 15 «Más allá de nuestras vecinas, el Grupo Local; después Laniakea, el supercúmulo que nos rodea.» · 16 «Último salto. Suscríbete y abre la mano: esta moneda es nuestra galaxia.» · 17 «Todo lo que podemos ver: unos veinte kilómetros. Casi cuatro horas a pie.» · 18 «Hasta ahí alcanzamos a ver desde la Tierra.» · 19 «Somos pequeños. Y aun así somos parte de eso.» · 20 «¿Y cuál de esos tamaños pudiste sentir de verdad?»

Ortografía, tildes, signos de apertura y mayúsculas de nombres propios (Tierra, Sol, Júpiter, Voyager 1, Grupo Local, Laniakea) correctos. Cifras en palabras y aproximadas («casi», «unos», «más de»): bien. `revisar_texto.py` sobre `subtitulos_es.srt` (es): 0 errores (1 aviso: «tan» adverbio en la línea 1, no es el personaje); sobre `subtitulos.srt` (en): 0 errores. Todos en una o dos líneas, centrados abajo; en ninguno de los 20 fotogramas tapan manos, pies ni caras (el más cercano: f1180, la estela de puntos de Tin a ≈ 20 px por encima del panel, sin tocarlo). Tiempos: la entrada y la salida salen de los `.srt` y las vi en los cortes: línea 17 entra en f2043 y sale en f2190 (voz f2043–f2186); línea 20 entra en f2369; sale en f2443 (voz hasta f2439): cola de 3–4 fotogramas, normal.

## Cortes contra la partitura

Los 10 cambios bruscos del control, vistos par a par (fotograma anterior y fotograma del cambio):

| f | Qué es | ¿Lo pide la partitura? |
|---|---|---|
| 7 | La hoja baja y entra la portada (apertura, firma del lápiz) | Sí (apertura f6–f17, tramo 1) |
| 159 | Corte de plano t1→t2: de plano medio con la Tierra a plano abierto | Sí, es el inicio del tramo 2 |
| 1251 | Corte t6→t7: de plano medio con el sistema solar a plano abierto | Sí, inicio del tramo 7 |
| 1504 | Corte dentro del tramo 8: de la galaxia entera con los tres diminutos a la galaxia grande en el tercio izquierdo, personajes al centro y rival a la derecha | Lo pide en sustancia (tramo 8: «plano de acción, sujeto al 42 %», lámina en el tercio izquierdo, rival a la derecha), pero la partitura no escribe el fotograma. Cae 66 f antes del primer toque (f1570): prepara la ráfaga. Ver observación 2 |
| 1826 | Corte t9→t10: del campo de galaxias con Laniakea a plano cerrado de los tres con la moneda | Sí, inicio del tramo 10 |
| 2002 | Salida del subtítulo 16 (voz terminó en f1998) y pose del remate | Sí: silencio total f2000–f2012, remate f2012 |
| 2043 | Entra el subtítulo 17 y la tarjeta «Observable universe» (misma composición que f2042) | Sí: la voz entra en f2043 |
| 2190 | Sale el subtítulo 17; la composición no cambia | No es corte de imagen (ver nota) |
| 2369 | Entra el subtítulo 20; la composición no cambia | No es corte de imagen |
| 2443 | Sale el subtítulo 20; la composición no cambia | No es corte de imagen |

**Nota de medida:** 4 de los 10 «cambios bruscos» (f2190, f2369, f2443 y en parte f2043) son el panel de subtítulo que aparece o se va, no cortes de montaje. El corte real al plano de reacción al 52 % (tramo 11, «los últimos 30 fotogramas») está en **f2187** (diferencia media 10,7 sobre 255 entre f2186 y f2187; el detector de luminosidad no lo marca porque es crema contra crema). Cae donde la partitura lo pone: f2187, fin de la voz, y la reacción dura f2187–f2217. Cortes de montaje reales de la pieza: f159, f1251, f1504, f1826, f2187; más el cruce f1884–f1910.

**Cruce de hoja f1884–f1910 (de negro a crema):** vi f1880, 1884, 1887, 1890, 1893, 1896, 1899, 1902, 1905, 1908, 1911, 1915. Se lee como un barrido de la hoja que se corre de derecha a izquierda: el canto de papel (franja beige con sombra) avanza y, a su paso, el rival (primero, f1893), Tin (f1899) y Tan (f1905) pasan de trazo con borde de tijera sobre el cielo a trazo de cuaderno sobre la hoja; la moneda y el subtítulo 16 no cambian y siguen legibles en todos los fotogramas. No parece un error ni un fallo de render. Menor: en f1902 el cuerpo de Tan, ya en tinta oscura, queda sobre la franja negra del cielo (≈ 3 fotogramas, f1900–f1903) y casi se pierde; pasa tan rápido que no se lee como fallo.

## Ritmo contra la partitura (por fotogramas, sin reproducir)

- **Gancho:** movimiento y portada desde f1–f7, pregunta de Tan desde f8. El hueco muerto de la v1 (f54–f100) ya no existe: la línea 1 llena hasta f145 y la 2 entra en f161.
- **Silencios de voz** (huecos entre líneas, leídos de `linea_de_tiempo.md`): todos ≤ 18 f (0,6 s) salvo tres, y los tres están escritos en la partitura: f1998–f2043 (1,5 s, antes del dato), f2187–f2217 (1,0 s, reacción) y f2439–f2652 (6,9 s, plano final sin voz). Ningún silencio sin intención.
- **Cortes por tramo:** t1 y t2–t5 y t6 sin corte propio (el ritmo lo dan los golpes y los objetos, no el montaje); un corte en t7 (inicio), uno extra en t8 (f1504), uno en t10 (inicio) y uno en t11 (f2187). Aceleración t8–t9 y frenos en t10–t11 como pide la partitura (acelera, acelera, frena, frena casi a cero). Remate con el plano del inicio: t13 de nuevo crema y los dos personajes, sin voz, y cierre plano desde f2632.
- **Salto del punto de interés** (a ojo, sobre miniaturas de 640 px, ±3 %): en f159 Tan pasa de ≈ 77 % a ≈ 37 % del ancho y el plano retrocede (escala ≈ ×0,55); en f1251 el rival pasa de ≈ 71 % a ≈ 49 % y el plano retrocede (≈ ×0,45); en f1504 el rival de ≈ 51 % a ≈ 58 %, Tan de ≈ 26 % a ≈ 20 % y el plano se acerca; en f1826 el rival de ≈ 65 % a ≈ 74 % y el plano se acerca (≈ ×1,8). Los dos primeros saltos (≈ 30 y ≈ 22 puntos de ancho) son los mayores; los dos últimos, chicos. Todos caen en límite de tramo o en un corte pedido; ninguno deja al espectador sin referencia, porque personajes y rival conservan su orden (Tin, Tan, rival).
- **Racha quieta:** el control da 3,9 s (tope 4 s) y 50 % de imagen quieta; la racha larga de f2059 en adelante ya estaba explicada en la partitura (tramo 11). Los fotogramas de f2043–f2187 muestran pocos cambios, pero el caminante y el desplazamiento de personajes ocurren como se escribió.

## Observaciones (ninguna bloquea)

1. **Cuenta de cortes del control.** La cifra «10 cambios bruscos» mezcla paneles de subtítulo con cortes reales y no detecta f2187. Conviene que `control_de_destellos.py` distinga las dos cosas o que la partitura escriba los cortes por fotograma (f159, f1251, f1504, f1826, f2187).
2. **f1504 no está escrito en la partitura con su fotograma.** El reencuadre es el del tramo 8 («plano de acción, sujeto al 42 %»), pero el número no aparece. Que el director creativo lo anote; el reencuadre en sí funciona y prepara los toques de f1570–f1614. Corte en mitad de la línea 13: lo ayuda el subtítulo, que sigue puesto.
3. **Saltos del punto de interés en f159 y f1251** (≈ 30 y ≈ 22 puntos del ancho, plano que retrocede): grandes, pero coinciden con el límite de tramo; es el estilo «cortar para aclarar» y no hay confusión de personajes. Si en la medición de retención cae el minuto 0:05 o 0:41, empezaría por aquí.
4. **Cruce, f1902:** el cuerpo oscuro de Tan sobre el negro (≈ 3 fotogramas). Visible, sin efecto en la lectura.
5. **Cifra «≈ 20 km» en f2079.** La partitura dice «hacia f2105»; la caja de la tarjeta cambia en f2079, 26 f (0,9 s) antes, dentro de la línea 17 (f2043–f2186). No puedo oír cuándo dice Tin «about twenty»; que sonido o continuidad confirmen que la cifra no se adelanta a la voz.
6. **Fundido de portada en f7–f8:** el cuadro de título se ve gris semitransparente 1–2 fotogramas sobre el crema. Menor.
7. **Pendientes de la v1 que esta versión cierra en la parte de edición:** E2 (segundo 2 vacío, resuelto con el guion nuevo), E3 y E4 (ya no hay tarjetas «Laniakea» ni «The Sun»), E6 (sin tarjeta Laniakea). Siguen sin tocar los de imagen/sonido de otros oficios y la miniatura (E1: fuera de esta firma).

## Qué no cubre

- Sincronía fina con la voz (solo comprobé que en cada línea aparece su subtítulo y sus tiempos en los cortes).
- Sonido y mezcla más allá de las medidas de ffmpeg, color con `revisar_color.py`, miniatura, descripción y etiquetas.
- No recorrí las 30 hojas de contacto una por una: miré las de inicio (hoja_00) y cierre (hoja_29) y, a tamaño real extraído del mp4, los 20 subtítulos, las tarjetas/etiquetas, los 10 cortes (par a par), el cruce y el cierre. El juicio de ritmo del medio de la pieza se apoya en los controles automáticos y en la partitura, no en una lectura hoja por hoja.
