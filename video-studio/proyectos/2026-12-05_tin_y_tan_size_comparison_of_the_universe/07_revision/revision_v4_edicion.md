# Revisión de edición v4 — firma de la pieza armada por partes — TIN-EN-L-001 «Size Comparison of the Universe»

- **Pieza:** `06_final/tin_en_l_001_size_comparison_of_the_universe_v2.mp4` · sha256 (12) `2fe6e91d2bd3` (comprobado con `sha256sum`).
- **Fecha:** 2026-12-09 · **Oficio:** editor de video.
- **Veredicto: APROBADO con observaciones** (ninguna bloquea).
- **Alcance:** fotogramas y medidas con ffmpeg/ffprobe y por píxeles sobre los 2.652 fotogramas extraídos del mp4; no reproduje ni oí la pieza.

## Contenedor (ffprobe, ffmpeg)

H.264, 1920x1080, 30/1 fps, 2.652 fotogramas, 88,400 s. AAC 48 kHz mono, presente, 88,400 s. `blackdetect`: 0 tramos negros. Mezcla −14,2 LUFS. Ningún .srt entra en la entrega (el subtítulo va quemado).

## Texto, letra por letra (a tamaño completo, fotogramas del mp4)

- **Portada** «Size Comparison / of the Universe» (f0–f51; comprobada con `p_0030`; esos fotogramas son idénticos a los de la versión anterior).
- **Tarjetas:** «Heliopause» (f1129–f1241), «Oort Cloud» con subrayado de **puntos** (f1340–f1430), «illustration» (f1461–f1718: cubre f1460–f1720 salvo 1–2 fotogramas de fundido en los bordes), «Observable universe» (entra f2044) y placa «≈ 20 km» desde f2079 hasta f2184; con «≈», sin cifra de más, mayúsculas correctas. Ninguna tapa personaje ni la sonda (la sonda cruza arriba a la derecha).
- **Laniakea:** sin tarjeta ni cifra en pantalla (el subtítulo 15 dice «el supercúmulo que nos rodea»): la nota de «about 500 million light-years across» no aplica.
- **Subtítulos (20)** leídos en el fotograma central de cada línea (f76, 210, 340, 475, 600, 713, 834, 956, 1064, 1186, 1292, 1386, 1494, 1604, 1740, 1913, 2115, 2245, 2320, 2404): coinciden letra por letra con `receta.json`/`subtitulos_es.srt`; tildes, «¿?», mayúsculas de nombres propios (Tierra, Sol, Júpiter, Voyager 1, Grupo Local, Laniakea) y cifras en palabras («casi», «unos», «más de») correctas. Ninguno tapa manos, pies, caras ni la moneda (en f2046 la moneda queda a ≈ 24 px del panel).

## Los siete empalmes (hoja de bordes: f415/416, 476/477, 685/686, 1006/1007, 1128/1129, 1244/1245, 2022/2023)

Todos continuos: mismas poses, mismos objetos y mismo subtítulo a ambos lados; los saltos de plano de f416 y f1007 son los de inicio de tramo de la partitura. No veo salto de color, de borde ni de posición en ninguno. El filo corrido de media fracción de píxel de la cabeza de Tin/Tan que declara el Motor no se aprecia a tamaño completo en ningún borde.

## Corte de f477 y descapotable

f470–f482 completos: el descapotable entra pequeño arriba a la derecha (f410–f464), sale por el borde derecho (f470–f472), f474–f476 sin nada, y en f477 aparece Marte con el corte. Ningún resto del coche al cortar.

## Cierre

Medido por diferencia contra f2651: f2618 153 px, f2622 75 px, f2623 37 px, **f2624 en adelante 0 px**: crema plano desde f2624 (el pliegue y los personajes se van de f2613 a f2623). Sin negro. T12→T13: el rival sigue en cuadro, pequeño junto a la marca del choque, sin corte en f2445 (comprobado en seco con los mismos fotogramas, que coinciden con la pieza).

## Control contra los fotogramas ya firmados en seco

De 327 fotogramas de la firma en seco, 321 son iguales en la pieza armada (diferencia < 300 px). Los que cambian: f270, f1192 y f1620 (estela fantasma del rival al ser golpeado, algo distinta; no toca texto) y f898, f904, f910 (el aro de la onda más fino que declara el Motor). Todos vistos; sin defecto de edición.

## Observaciones (no bloquean)

1. La placa «≈ 20 km» entra en f2079; la partitura dice «hacia f2105». No oigo cuándo dice Tin «about twenty»: que sonido o continuidad lo confirmen contra la voz.
2. El corte de f1504 y los saltos del punto de interés de f159 y f1251 siguen como en la firma anterior (decididos por el Motor/partitura).
3. Las estelas fantasma del rival en f270, f1192 y f1620 cambian ligeramente respecto de la firma en seco; animación y continuidad las miran.

## Qué no pude comprobar

- Sincronía fina de subtítulos, rótulos y voz, ritmo y fluidez en movimiento (nadie ha visto ni oído la pieza).
- No leí a tamaño completo cada uno de los 2.652 fotogramas: sí las hojas de bordes, descapotable, sonda, la lectura programática de las tarjetas y el cierre sobre todos, y la comparación con los 327 fotogramas ya firmados.
- Sonido, color con `revisar_color.py` y miniatura (fuera de esta firma).
