# Línea de tiempo con la voz real — short 5 (930 f = 31.00 s)

Hecha por `herramientas/linea_de_tiempo.py` con `voz_tan_zelda.wav` y `voz_tin_kevin.wav` y `voz_tin_kevin_linea1.wav` (una generación cada una; no se
regeneran). Cada línea al 110 % (`atempo=1.10`), pausas internas cerradas, respiro de 2 f entre líneas. **Ninguna persona ha escuchado el audio.**

| Línea | Quién | f inicio | f fin | s inicio | Dura (f) | Texto | Subtítulo |
|---|---|---|---|---|---|---|---|
| 1 | Tan | 14 | 73 | 0.47 | 59 | Is GTA 6 coming to PC? | ¿GTA 6 va a salir en PC? |
| 2 | Tin | 90 | 108 | 3.00 | 18 | Not announced. | No está anunciado. |
| 3 | Tin | 132 | 196 | 4.40 | 64 | Rockstar hasn't announced a PC version. | Rockstar no ha anunciado ninguna versión de PC. |
| 5 | Tan | 288 | 330 | 9.60 | 42 | How long last time? | ¿Cuánto tardó la vez pasada? |
| 6 | Tin | 338 | 421 | 11.27 | 83 | GTA 5 took about a year and a half to reach PC. | GTA 5 tardó cerca de un año y medio en llegar a PC. |
| 7 | Tan | 423 | 481 | 14.10 | 58 | Subscribe for facts, checked. | Suscríbete: aquí los datos van comprobados. |
| 8 | Tin | 486 | 543 | 16.20 | 57 | Red Dead Redemption 2: about a year. | Red Dead Redemption 2: cerca de un año. |
| 9 | Tin | 579 | 694 | 19.30 | 115 | Files that say 'GTA 6 for PC' are not from Rockstar. | Los archivos que dicen ser “GTA 6 para PC” no son de Rockstar. |
| 10 | Tin | 724 | 766 | 24.13 | 42 | Some carry malware. | Algunos traen programas maliciosos. |
| 11 | Tan | 768 | 807 | 25.60 | 39 | Don't download them. | No los descargues. |
| 12 | Tin | 814 | 885 | 27.13 | 71 | No official PC date. As of today. | No hay fecha oficial para PC. A hoy. |

## Contactos y momentos (fotogramas)

| Clave | f | s |
|---|---|---|
| rival_entra | 30 | 1.00 |
| K1 | 88 | 2.93 |
| K2 | 130 | 4.33 |
| K3 | 212 | 7.07 |
| K4 | 336 | 11.20 |
| regla_a_tan | 438 | 14.60 |
| K5 | 484 | 16.13 |
| KB | 652 | 21.73 |
| KR | 700 | 23.33 |
| K6 | 812 | 27.07 |
| implosion | 814 | 27.13 |
| implosion_fin | 831 | 27.70 |
| cierre | 900 | 30.00 |
| N | 930 | 31.00 |

## Decisiones del equipo (con su porqué)

1. **La animación no se movió.** La animática v5 ya pasó el control; la voz real se colocó en los huecos de esa
   animación (método 2, sección 0: imagen primero). Los 14 fotogramas clave son los de la línea estimada.
2. **Sale de la voz la línea 4 («It's on PlayStation 5 and Xbox Series X and S.»).** Es el primer recorte que manda la
   dirección (2.1) cuando la voz real pide más tiempo: salió de 3,3 s al 110 % contra 2,7 s de hueco, y la pregunta de
   Tan habría caído encima del golpe 4. El dato queda en pantalla («out on: PlayStation 5 · Xbox Series X|S») y en la
   descripción. No se regeneró nada.
3. **«How long last time?» entra en f288** (estimada: f302) para terminar antes de la pausa del golpe 4 (f330).
4. **La suscripción va en f423–f481** (14.1 s; 45 % del video): termina antes de la
   pausa del golpe 5. Salió más larga que la estimada (56 f contra 33) y por eso empieza antes de que Tan atrape la regla.
5. **La línea 9 entra en f579** (estimada: f600): mide 115 f y tiene que terminar antes del silencio del toque
   (f692–f699). Empieza durante la caída del telescopio; su subtítulo espera a f600 para no taparlo.
6. **Líneas 10 y 11:** f724 y f768; la 11 termina en f807, antes de la pausa del golpe 6.
7. No se movieron: los desfases de cada golpe ni las reglas 2.1. Tempo 110 %, el de los shorts anteriores.
