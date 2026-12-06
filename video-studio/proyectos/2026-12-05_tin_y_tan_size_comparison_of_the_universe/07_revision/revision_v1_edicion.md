# Revisión de edición v1 — piloto TIN-EN-L-001 «Size Comparison of the Universe»

- **Fecha:** 2026-12-06 · **Oficio:** editor de video (revisión combinada de tres oficios; veredicto propio).
- **Pieza:** `06_final/tin_en_l_001_size_comparison_of_the_universe_v1.mp4` · sha256 (12) `ae9ed1721c5e` (comprobado con `sha256sum`).
- **Control previo:** los 8 controles en pasa, incluido el de textos.

## Veredicto: CAMBIOS

Un solo cambio, y se arregla en edición, gratis: **la tarjeta de la heliopausa tapa la sonda Voyager**.

## El cambio que bloquea

- **Dónde:** f1036–f1070 (≈ 1,2 s). Visto en los fotogramas compuestos f1038, f1044, f1050, f1056, f1062 y f1068; limpio en f1032 (aún sin tarjeta) y en f1074.
- **Qué se ve:** la sonda cruza de izquierda a derecha pegada al borde inferior de la tarjeta «Heliopause», que le tapa la mitad superior de la antena; en f1068 sale por la esquina inferior derecha de la tarjeta. Es el objeto que la tarjeta nombra («where Voyager 1 crossed») y que la voz nombra en ese momento (línea 10, desde f1030). La orden la define como ilustración del dato.
- **Por qué pasó el control:** `control_de_textos.py` cruza las tarjetas con los personajes, no con los objetos de paso ni con las ilustraciones del dato.
- **Arreglo (edición, 0 créditos, sin rehacer fotogramas):** en `codigo/video.py`, la tarjeta `heliopausa` entra en f1076 en vez de f1034 (queda f1076–f1150, 71 f quieta; sigue acompañando la cifra dicha). Se recompone; el motor no se toca. La regla del oficio es mover la tarjeta en el tiempo, no achicarla.
- **Consecuencia:** al recomponer cambia el sha256. Las firmas de animación y fotografía de hoy valen para `ae9ed1721c5e`; sobre la pieza nueva basta una vuelta acotada (solo cambia la capa de texto en f1034–f1076).
- medible: caja de cada tarjeta contra la caja de todo objeto de paso e ilustración, no solo de los personajes.

## Qué miré

Video compuesto completo cada 12 fotogramas. **Todas las tarjetas y todos los subtítulos leídos letra por letra** sobre los fotogramas compuestos sueltos (960 px de ancho): f30, f114, f540, f606, f642, f720, f780, f864, f984, f1092, f1236, f1308, f1410, f1464, f1620, f1698, f1776, f1920, f2010, f2064, f2172, f2280, y los recortes ampliados de f1032–f1074, f1584, f1590, f1944–f1962. Miniatura a tamaño completo.

## Texto: correcto

- **Portada:** «Size Comparison / of the Universe». Bien.
- **Tarjetas (10):** Earth · 12,756 km wide — Jupiter · 11 times wider than Earth (sin «≈» por decisión del Motor) — The Sun · ≈ 109 times wider than Earth — WOH G64 · roughly 2,000 times the size of our Sun · ESO, Nov 21, 2024 — Heliopause · ≈ 19 billion km from the Sun · where Voyager 1 crossed — Oort Cloud · predicted · never observed — Milky Way · more than 100,000 light-years across · illustration — Local Group · nearly 10 million light-years — Laniakea · 500 million light-years in diameter · as mapped in 2014 — Observable universe · more than 90 billion light-years across · NASA says about 92. Sin errores de ortografía; nombres propios con mayúscula; coinciden con `codigo/video.py`.
- **Subtítulos en español (22):** los 22 coinciden letra por letra con `linea_de_tiempo.md` y corresponden a la voz en inglés. Tildes y signos de apertura bien; «Tierra», «Sol», «Júpiter», «Vía Láctea», «Nube de Oort», «Grupo Local», «Andrómeda», «Laniakea», «Voyager 1» con mayúscula. `revisar_texto.py` sobre `subtitulos_es.txt`: 0 errores (los 3 avisos de «tan» son el adverbio, no el personaje).
- Cifras dichas: tres (líneas 6, 10 y 15), cada una con su placa. Ninguna en el último bloque.

## Ritmo y estructura: bien

- Gancho en el primer segundo: movimiento desde f6, portada desde f7, pregunta de Tan desde f8.
- Diez paradas en orden de tamaño; 83,9 s (pedido: 80 a 88); llamada en f1986–f2036, antes de la parada 10; nada escrito desde f2308; tono plano f2484–f2516.
- Ninguna tarjeta ni subtítulo tapa a un personaje en los fotogramas mirados. Tarjetas arriba a la izquierda, subtítulos abajo al centro en una línea (la más larga ocupa ≈ 77 % del ancho).

## Observaciones (no bloquean)

- **E1. Miniatura.** `06_final/miniatura.png` es el fotograma 30 tal cual: lleva quemado el subtítulo en español «¿Qué tan grande es todo?» y el título queda chico en una esquina, con dos tercios del cuadro en negro. Para un largo que se busca en inglés conviene una miniatura propia, sin subtítulo y con el título grande. No toca el sha de la pieza; decidir antes de publicar (Motor y Manager).
- **E2. Segundo 2 sin nada.** f54–f100 (1,5 s): sin voz, sin texto y sin acción, justo después del gancho. La línea 2 podría entrar antes; hoy depende del guion del motor (rehacer fotogramas), así que queda para la medición de retención y para el siguiente video.
- **E3.** En f1950 los pies del rival despedido quedan bajo el borde derecho de la tarjeta «Laniakea» (un fotograma de los mirados; pasa rápido). Menor. medible con el mismo control del cambio que bloquea.
- **E4.** La tarjeta «The Sun» entra en f694 y el Sol entra a cuadro ≈ f716: durante ≈ 22 f rotula una pantalla donde solo se ve Júpiter. Menor.
- **E5.** `revisar_texto.py codigo/video.py --idioma en` informa «0 textos»: no está leyendo las tarjetas. Hoy el texto en inglés quedó revisado a ojo, no por la herramienta.
- **E6.** «500 million light-years in diameter» va sin «about» ni «≈», igual que la de Júpiter; es cifra redonda de la fuente. Que el Motor lo deje escrito como hizo con Júpiter.
- **E7.** Los créditos de las cinco imágenes integradas no van en pantalla: deben estar en la descripción (`publicacion.md`); no lo revisé.

## Lo que esta revisión no cubre

- Si cada subtítulo aparece y se va a tiempo con la voz (no puedo reproducir video ni oír): solo comprobé que en los fotogramas mirados está el subtítulo de la línea que toca.
- Sonido, mezcla, recortes verticales, descripción y etiquetas.

## Vuelta 2 (9c3a2371982e) — APROBADO

Pieza `9c3a2371982e` (sha comprobado con `sha256sum`). Único cambio de imagen: la tarjeta `heliopausa` entra en f1076 (`git diff` de `codigo/video.py`: una cifra). Comparé 30 fotogramas compuestos nuevos contra los de la primera vuelta (f30 a f2280): 27 idénticos; solo difieren f1044, f1056 y f1068, que es donde antes estaba la tarjeta. Miré además f30, f702, f1074, f1080, f1950 y f2400 y la hoja f1026–f1158.
- **La tarjeta ya no tapa la sonda.** De f1032 a f1074 la sonda cruza entera, sin tarjeta. En f1080 la tarjeta ya está puesta y la sonda queda a su derecha, completa, con aire entre el borde y la antena (≈ 180 px a tamaño real): se lee bien, no bloquea. Después se aleja hacia la derecha.
- **Duración:** f1076–f1150, 74 f (≈ 2,5 s; ≈ 71 f quieta) para tres renglones cortos: suficiente, y más que las de Júpiter y el Sol.
- **Sigue sobre la cifra dicha:** la línea 10 va de f1030 a f1150 y la cifra cae en su segunda mitad; la tarjeta termina con la línea. El subtítulo cubre toda la línea desde f1032.
- El resto del texto no cambió (mismos fotogramas). Siguen abiertas, sin bloquear, las observaciones E1 a E7; la de f1950 (pies del rival bajo «Laniakea») se ve igual.
- No cubre: la sincronía fina con la voz ni la línea 11 rehecha (sonido).
