CORREGIR

# Revisión de firma — Continuidad y calidad — short 5 «GTA 6 on PC», video v1 (paso A9b)

Pieza: `06_final/tin_y_tan_short05_v1.mp4` · sha256 `75ed375c3fe92f77…` (comprobado con `sha256sum`) · 930 f · 31,0 s ·
1080×1920 · 30 f/s · pistas: 1 de video (h264) y 1 de audio (aac); **ninguna pista de subtítulos**.
Firma: supervisor de continuidad, 2026-12-05. **No firmo esta versión:** hay tres bloqueos (abajo).

## Qué revisé y con qué límite

- Las ocho hojas `hoja_v1_00` a `_07` completas y, a tamaño completo (los 930 fotogramas extraídos con ffmpeg fuera del
  repositorio), f0, f10, f84, f352, f500, f510, f519, f546, f684, f701–f705, f709, f716, f730, f815, f822, f830, f850 y f929.
- Contra: `PARAMETROS.md` 2.4 (secciones 2, 7 y 8), `FIRMA_LAPIZ_BUMERAN.md`, fichas de Tin, Tan y `@duda`,
  `cambios/2026-11-27_rival_fucsia_neon.md`, `prompt.md` secciones 10 y 12, `00_brief.md`,
  `comercial/2026-11-27_hechos_short5_gta_6_on_pc.md`, `05_audio/linea_de_tiempo.md`, `control_encuadre_v1.md`.
- Herramientas: `revisar_texto.py --idioma es subtitulos_es.srt` → **PASA, 0 errores** (11 textos, sin avisos).
  `postpro.py destellos` → **OK**, ningún segundo pasa de 3 (2 cambios fuertes de brillo en todo el video).
  `revisar_color.py --paleta b_noche_de_tinta.json` → ≈ 86 % dentro de la paleta, fríos ≈ 87 %, cálidos ≈ 5 %,
  luminosidad entre segundos ±3 %.
- **Límite:** no oigo. Todo lo que es sonido (voz, golpes pegados al fotograma, mezcla) no lo puedo comprobar; solo
  comprobé que la pista existe y dónde hay silencio (`silencedetect`). No medí fotogramas congelados con herramienta: en
  las hojas no vi ninguno.

## Pedidos del canal → cumple / no cumple / no se puede comprobar

| # | Pedido (fuente) | Estado | Evidencia |
|---|---|---|---|
| Fijo | Tin y Tan, sus rasgos y colores (sección 2; fichas) | **Cumple** | Naranja, gorra marrón con visera y lente; verde azulado, rodete y bufanda mostaza, en todos los planos. Medido en f0, f320, f445, f701–f716, f929: los colores de ficha están presentes y no cambian |
| Fijo | Firma del lápiz bumerán (apertura y cierre) | **Cumple, con una nota** | f0: lápiz en el aire, nítido, Tin sin lápiz; Tan lo atrapa en f10; voz desde f14. Cierre f900–f929: Tan lanza. f929 y f0: Tan, Tin y el lápiz coinciden. **Nota:** el mundo no coincide (ver hallazgo 6) |
| Fijo | Subtítulos en español quemados, voz en inglés | **Cumple** | 11 subtítulos leídos uno por uno en las hojas; sin faltas, tildes y signos de apertura correctos. Defecto de corte de renglón: hallazgo 4 |
| Fijo | Ninguna pista `.srt` para YouTube | **Cumple** | El mp4 no lleva pista de subtítulos; `publicacion.md` línea 183 lo repite. Los `.srt` quedan en `02_prompt/` como trabajo |
| Fijo | Cada dato con fuente y fecha; veracidad | **Cumple** | Recalculado: 2013-09-17 → 2015-04-14 = **574 días** (≈ 1,57 años: «about a year and a half» es correcto); 2018-10-26 → 2019-11-05 = 375 días → «≈ 1 year», con «≈» y sin número de días. Malwarebytes Aug 24, 2026 y Huntress Sep 9, 2026 coinciden con el archivo de hechos. Barras: 375/574 en código y a ojo en f546 |
| Fijo | «No afirmar» (prompt 12) | **Cumple** | La respuesta es «not announced» y «no official date»; ninguna fecha, año ni proyección para GTA 6; dos barras, sin tercera, sin eje común, sin flecha ni suma; nada del port ni de la filtración |
| Fijo | Personas reales, marcas solo como texto | **Cumple** | Ninguna persona. Marcas solo en la capa de datos, con subrayado, sin placa cian llena. Monitores apagados, cajas y torres lisas; paquete liso sin texto, icono ni lazo |
| Fijo | Máximo 3 destellos por segundo; sin blanco puro a pantalla completa | **Cumple** | `postpro.py destellos` OK; claro de f709–f712 con máscara circular y translúcido |
| Fijo | Línea editorial | **Cumple** | Nada que la toque |
| Fijo | Nombres propios con mayúscula | **Cumple** | GTA, PC, Rockstar, PlayStation, Xbox Series X\|S, Red Dead Redemption, Malwarebytes, Huntress, en pantalla y en subtítulos |
| A1 | Pelea «casi idéntica» a las referencias | **No se puede comprobar** | Pide comparar plano por plano con la referencia; yo veo hojas. Hay guardia, golpe, pausa, vuelo y caída en los seis golpes |
| A2 | Aceleración y desaceleración | **No se puede comprobar sin ver el video** | En hojas se ven borrones y pausas; la curva de velocidad es de animación |
| A3 | 2D con interacción 3D con el mundo | **Cumple** | Sombra del rival sobre las cajas (f84), torres y cajas que se caen, persiana abollada, pasan por delante y detrás |
| A4 | **Fuego y humo** | **NO cumple** | Bloqueo 1 |
| A5 | Choques | **Cumple** | Contra torre (f102), cajas (f150), farol (f348), persiana (f500) |
| A6 | Explosión e implosión | **A medias** | Implosión f814–f831: se lee (anillos y rival que se encoge). Explosión f704–f722: se lee como racimo de bolas, sin fuego (bloqueo 1) |
| A7 | Sonidos de golpes | **No se puede comprobar** | No oigo; lo firma sonido |
| A8 | Daños que se quedan | **Cumple** | f929: torre rota, monitor torcido, persiana abollada, mancha en el suelo, grietas, telescopio caído |
| A9 | Rival con cuerpo, manos y pies | **Cumple** | En todos los planos |
| A10 | Color: paleta B por tema; **color del rival pedido por el dueño** | **NO cumple (rival)** | Bloqueo 2. El resto de la paleta B cumple (≈ 86 %) |
| A11 | Entorno por tema | **Cumple en pantalla** | Patio de tienda de computadoras, distinto del short 4. Catálogo al día: no lo revisé |
| A12 | Armas dibujadas; sin armas de fuego ni sangre | **Cumple** | Regla y bastón de tinta; 0 px de rojo en los fotogramas medidos; nada rojo sobre el rival |
| A13 | Universo conectado | **Cumple** | Pestaña con un asterisco (f30) y dos al final (f840); telescopio que cae (f588–f594) y queda; rival que entra por la grieta y sale encogido (f830–f850); caja registradora al fondo izquierdo (f546) |
| A14 | Escala: página vertical | **Cumple** | 1080×1920 |
| A15–A18 | Una cifra, forma que rota, portal, más gráfica | **No aplica** | `PARAMETROS.md` sección 8: el short 5 queda con el formato anterior |
| S8 | Ninguna prueba sin todos los cambios, **incluidos los colores** | **NO cumple** | Por los bloqueos 1 y 2 |

## Hallazgos con fotograma

**1. (BLOQUEA) No hay fuego en el video; la explosión es azul grisácea. A4, pedido del dueño.**
f704–f722: la explosión del paquete es un racimo de esferas azul grisáceas con contorno crema. Medido en f352, f701,
f704, f710, f716 y f815: **0 píxeles** del borde de fuego `#B81414`; el amarillo `#FFE45C` solo está en las estrellas de
impacto y en las chispas del farol (f348–f372). `revisar_color.py`: cálidos ≈ 5 % en todo el video. El prompt (12) fija
fuego núcleo `#FFE45C` y borde `#B81414`, y humo pardo `#9A6A45` con contorno `#0B0F1F`; lo que sale no es ni uno ni otro.
Coincido con fotografía (B1) y animación.

**2. (BLOQUEA) El cuerpo del rival es crema; solo la cabeza es fucsia.**
Todos los planos (se ve bien en f84 y f352). La ficha de `@duda` dice «un solo color de línea, el de la hoja» y, para la
hoja Noche, «fucsia neón `#FF2BD6`»; el dueño pidió «con el rival ocupa un color fucsia neon». El cuerpo sale con la misma
línea crema de Tin y Tan. La duda está anotada desde la animática v3 (2026-12-04) y nadie la cerró. Contra lo escrito, no
cumple; además confunde: en f500–f519 lo que se ve del rival son dos piernas crema, iguales a las de Tin y Tan.
El paquete liso fucsia lleno (f600–f701) difiere de «contorno fucsia» del cambio, pero se lee mejor: solo declararlo.

**3. (BLOQUEA) La tarjeta de medidas tapa la cabeza del rival en el plano del golpe 5, f500–f519 (20 f).**
Visto a tamaño completo en f500, f510 y f519: la tarjeta «GTA 5 → PC / 574 days» cubre la madeja entera; asoma el rizo
por encima y cuelgan las piernas por debajo. Es el plano de su choque contra la persiana. Prompt 12, prohibido 6: «Texto
sobre un personaje o sobre un contacto». El control de encuadre lo avisó (E2, rival alto f500–f519).
Mismo defecto, menor, en f678–f696: la tarjeta «not from Rockstar» tapa el rizo y el borde superior de la madeja (no
bloquea solo; se arregla en la misma pasada).

**4. (Mejora, gratis) Dos subtítulos parten un nombre propio entre renglones.**
f486–f548: «Red Dead Redemption / 2: cerca de un año.» (el segundo renglón se lee «2: cerca de un año»).
f600–f699: «…que dicen ser “GTA / 6 para PC” no son de Rockstar.». Ortografía correcta; es corte de renglón.

**5. Cuadros invertidos f702–f703: correcto.** A tamaño completo, la inversión queda en un círculo sobre la caja
(≈ x 380–730, y 1050–1440; ≈ 4 % del cuadro). Tin (naranja y gorra marrón) y Tan (verde azulado) iguales que en f701; el
conteo de píxeles de sus colores no cambia. La madeja del rival queda fuera del círculo. Una sola vez y con máscara.

**6. (Nota, no bloquea) El empalme une a los personajes y al lápiz, no al mundo.**
f929 contra f0: Tan, Tin y el lápiz coinciden; el fondo no (torre de 2 pisos contra 3, monitor torcido, persiana abollada,
mancha). La firma (4.1) pide fondo igual y A8 pide que el final muestre el daño: A8 es pedido directo del dueño y manda.
Que quede escrito como decisión en el brief.

**7. (Nota) Tramo sin voz de f196 a f288 (3,07 s, de 6,5 a 9,6 s)** por la salida de la línea 4. La tarjeta «out on:
PlayStation 5 / Xbox Series X|S» (f216–f299) queda sin voz y sin subtítulo en español. El dato es correcto y está en el
prompt. Cae justo en la franja de 5 a 10 s donde el brief mide la mayor caída de retención: es de edición y sonido
decidir si se acorta; yo no lo bloqueo.

**8. Decisiones de producción que doy por buenas:** sello «as of Dec 5, 2026» (legible; **condición:** si se publica otro
día, cambia el sello, cambia el sha y se vuelve a firmar); subtítulo de la línea 9 desde f600; subrayado de marcas debajo
de la letra; portada con tarjeta opaca; subtítulos abajo (y ≈ 1380–1552, reparto del short 4). Diferencia menor: el prompt
pide sin subtítulo en f695–f727 y hay subtítulo en f696–f699 y desde f724 (sigue a la voz).

**9. Portada:** «GTA 6 PC? / Facts, Checked», mayúscula inicial, sin la respuesta, texto en y ≈ 380–760. Son cinco
palabras si «6» cuenta (la regla dice máximo 4); es el texto del prompt. `miniatura.png` es 1080×1920 y es el fotograma 0.

## Preguntas fijas

| Pregunta | Respuesta |
|---|---|
| ¿Movimiento y corte antes del segundo 1? | Movimiento sí (lápiz desde f0). El primer corte cae en f30 = 1,00 s justo: lo impone la firma (primer plano de 30 f) |
| ¿Plano héroe cerca de la mitad? | Sí: f438–f449 (≈ 47 %) |
| ¿Picos y respiros? | Sí: respiro f541–f599, pico f700–f732 |
| ¿Final que empalma con el inicio? | Personajes y lápiz sí; mundo no (hallazgo 6) |
| ¿Cada corte con su sonido? | No lo puedo comprobar (no oigo) |
| ¿Algo genérico? | No |
| ¿Más de 3 destellos por segundo? | No |
| ¿Todo con licencia? | Sí: todo propio más voz sintética. Al empezar esta revisión `licencias.md` estaba en «por generar / por hacer»; producción lo confirmó el 2026-12-05 mientras revisaba (releído: ninguna fila pendiente) |

**Añadido tras la entrega (mediciones que terminaron después):** blanco casi puro, máximo 0,03 % del cuadro (f220): sin
blanco a pantalla completa. Tramos sin cambio de 8 f o más: **f21–f29** (9 f, portada en reposo tras la atrapada; es la
firma) y **f501–f517** (17 f, 0,57 s). Este segundo es el plano 16 del bloqueo 3: el cuadro queda congelado justo con la
cabeza del rival tapada por la tarjeta; al corregir el encuadre, que algo se mueva en ese plano.

## Correcciones que bloquean (lista mínima; todas por código, 0 créditos)

1. **Fuego:** que la explosión del paquete (f704–f722) y el fuego pequeño (f344–f437 y f733–f831) salgan con núcleo
   `#FFE45C` y borde `#B81414`, y el humo en pardo `#9A6A45` con contorno oscuro; sin rojo sobre el rival. Después,
   `postpro.py destellos` de nuevo.
2. **Rival:** cuerpo en fucsia `#FF2BD6`, como la cabeza (ficha de `@duda`). Si el equipo prefiere dejarlo en dos colores,
   es un cambio de lo aprobado: solicitud en `cambios/` y sí del dueño antes de presentar.
3. **Plano 16 (f500–f519):** bajar el encuadre o alejar la cámara para que la cabeza del rival quede fuera de la tarjeta.

## Mejoras (no bloquean; conviene hacerlas en la misma pasada)

- Subtítulos: espacio de no separación en «Red Dead Redemption 2» y «GTA 6» (hallazgo 4).
- f678–f696: que el rizo del rival no quede bajo la tarjeta.
- Subtítulo final «A hoy.»: se entiende; «Hasta hoy.» es más natural para todos los países.
- Anotar en el brief la decisión del empalme (hallazgo 6) y el paquete fucsia lleno.
- Antes de publicar: sello con la fecha de la relectura.

Veredicto general: `CAMBIOS` (CORREGIR). La v2 cambia de sha: se revisa de nuevo completa.
