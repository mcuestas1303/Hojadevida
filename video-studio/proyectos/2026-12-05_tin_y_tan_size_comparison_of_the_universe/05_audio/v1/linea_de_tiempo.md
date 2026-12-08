# Línea de tiempo con la voz real — piloto del universo (TIN-EN-L-001) (2517 f = 83.90 s)

Hecha por `herramientas/linea_de_tiempo.py` con `voz_tan.wav` y `voz_tin.wav` (una generación cada una; no se
regeneran). Cada línea al 100 % (`atempo=1.00`), pausas internas cerradas, respiro de 2 f entre líneas. **Ninguna persona ha escuchado el audio.**

| Línea | Quién | f inicio | f fin | s inicio | Dura (f) | Texto | Subtítulo |
|---|---|---|---|---|---|---|---|
| 1 | Tan | 8 | 48 | 0.27 | 40 | How big is everything? | ¿Qué tan grande es todo? |
| 2 | Tin | 100 | 125 | 3.33 | 25 | Start with Earth. | Empecemos por la Tierra. |
| 3 | Tan | 520 | 558 | 17.33 | 38 | Is Jupiter bigger? | ¿Júpiter es más grande? |
| 4 | Tin | 572 | 620 | 19.07 | 48 | Jupiter is much wider than Earth. | Júpiter es mucho más ancho que la Tierra. |
| 5 | Tan | 628 | 654 | 20.93 | 26 | And the Sun? | ¿Y el Sol? |
| 6 | Tin | 660 | 749 | 22.00 | 89 | The Sun is about 109 times wider than Earth. | El Sol es unas 109 veces más ancho que la Tierra. |
| 7 | Tan | 760 | 798 | 25.33 | 38 | Is any star bigger? | ¿Hay estrellas más grandes? |
| 8 | Tin | 835 | 900 | 27.83 | 65 | One giant star is far wider than the Sun. | Una estrella gigante es mucho más ancha que el Sol. |
| 9 | Tan | 960 | 1008 | 32.00 | 48 | How far is the heliopause? | ¿Qué tan lejos está la heliopausa? |
| 10 | Tin | 1030 | 1150 | 34.33 | 120 | Voyager 1 crossed it about 19 billion kilometers from the Sun. | La Voyager 1 la cruzó a unos 19 000 millones de kilómetros del Sol. |
| 11 | Tin | 1200 | 1264 | 40.00 | 64 | The Oort Cloud. Predicted, far beyond. | La Nube de Oort. Predicha, mucho más allá. |
| 12 | Tan | 1290 | 1327 | 43.00 | 37 | Nobody has seen it. | Nadie la ha visto. |
| 13 | Tan | 1390 | 1433 | 46.33 | 43 | How wide is our galaxy? | ¿Qué tan ancha es nuestra galaxia? |
| 14 | Tin | 1452 | 1474 | 48.40 | 22 | Count the hits. | Cuenta los golpes. |
| 15 | Tin | 1565 | 1676 | 52.17 | 111 | The Milky Way is more than 100,000 light-years across. | La Vía Láctea mide más de 100 000 años luz de ancho. |
| 16 | Tan | 1680 | 1720 | 56.00 | 40 | Is our galaxy alone? | ¿Nuestra galaxia está sola? |
| 17 | Tin | 1740 | 1812 | 58.00 | 72 | No. Andromeda is a neighbor in the Local Group. | No. Andrómeda es vecina en el Grupo Local. |
| 18 | Tin | 1850 | 1965 | 61.67 | 115 | Both sit in Laniakea, a supercluster mapped in 2014. | Las dos están en Laniakea, un supercúmulo trazado en 2014. |
| 19 | Tan | 1986 | 2036 | 66.20 | 50 | Subscribe for facts, checked. | Suscríbete: aquí los datos van comprobados. |
| 20 | Tan | 2046 | 2087 | 68.20 | 41 | What's the farthest light? | ¿Cuál es la luz más lejana? |
| 21 | Tin | 2150 | 2194 | 71.67 | 44 | The oldest light in the universe. | La luz más antigua del universo. |
| 22 | Tin | 2258 | 2308 | 75.27 | 50 | That's as far as we can see from Earth. | Hasta ahí alcanzamos a ver desde la Tierra. |

## Contactos y momentos (fotogramas)

| Clave | f | s |
|---|---|---|
| toque1 | 128 | 4.27 |
| gancho1 | 224 | 7.47 |
| empuja | 522 | 17.40 |
| coloca2 | 622 | 20.73 |
| gancho3 | 692 | 23.07 |
| agarre | 878 | 29.27 |
| gancho5 | 1160 | 38.67 |
| jab1 | 1476 | 49.20 |
| jab2 | 1486 | 49.53 |
| gancho7 | 1548 | 51.60 |
| toque8 | 1842 | 61.40 |
| gancho9 | 1940 | 64.67 |
| remate | 2200 | 73.33 |
| relevo | 2300 | 76.67 |
| rampa | 2310 | 77.00 |
| plano | 2485 | 82.83 |
| N | 2517 | 83.90 |
| cierre | 2517 | 83.90 |

## Decisiones del equipo (con su porqué)

1. **La voz no se acelera** (Kokoro local: Tin `am_fenrir` a 1,0 y Tan `af_sarah` a 0,9; receta, «voces»). Suma ≈ 39,4 s en 83,9 s.
2. **Cada línea cae en su parada** con los fotogramas objetivo de la receta, corridos solo donde la acción medida lo pidió.
3. **La llamada (línea 19) va en f1986–f2036**, en vuelo y antes de la parada 10; nunca sobre el plano final.
4. **Silencio de voz desde f2308 hasta el corte (f2517)**: pedido del guion; la rampa empieza en f2310.
5. Las tres cifras dichas (líneas 6, 10 y 15) llevan su tarjeta con la cifra en placa; las demás cifras van solo en tarjeta.
