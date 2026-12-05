APROBADO

# Refirma — Continuidad y calidad — short 5 «GTA 6 on PC», video v2 (paso A9b)

Pieza: `06_final/tin_y_tan_short05_v2.mp4` · sha256 `dcbd2172dfc4fa65…` (comprobado con `sha256sum`) · 930 f · 1080×1920 ·
1 pista de video y 1 de audio; **ninguna pista de subtítulos**.
Firma: supervisor de continuidad, 2026-12-05, sobre ese sha. Vale para publicar **hoy** con el sello «as of Dec 5, 2026»;
si se publica otro día cambia el sello, cambia el sha y se firma de nuevo.

## Qué revisé y con qué límite

- A tamaño completo (930 fotogramas extraídos fuera del repositorio): f0, f330, f352, f500, f510, f684, f702, f714, f720,
  f760, f840 y f929. Hojas `hoja_v2_04` (f504–f624) y `hoja_v2_06` (f726–f846) completas. **No repasé las otras seis hojas**:
  lo que no cambió respecto de la v1 lo doy por revisado en `revision_v1_continuidad.md`.
- `postpro.py destellos` → OK, ningún segundo pasa de 3 (1 cambio fuerte en todo el video).
  `revisar_texto.py --idioma es subtitulos_es.srt` → PASA, 0 errores.
- **Límite:** no oigo (el audio lo firma sonido). El hecho nuevo de Take-Two no lo leí en la fuente: juzgo las frases del
  video contra lo que producción dice haber leído hoy y dejó escrito en `publicacion.md`.

## Mis tres bloqueos de la v1

| # | Bloqueo | Estado | Evidencia |
|---|---|---|---|
| 1 | No había fuego (A4) | **Resuelto** | f714 y f720: bola con núcleo amarillo y borde rojo (f720: ≈ 44.700 px de `#FFE45C` y ≈ 19.600 de `#B81414`; en la v1 el rojo medía 0). Llama pequeña sobre las cajas en f522–f594 y f744–f798. El rojo no toca al rival. Sin blanco puro (f720: 0 %) |
| 2 | Cuerpo del rival crema | **Resuelto** | f352, f500, f510, f684 y las dos hojas: cuerpo, manos y pies en fucsia, igual que la madeja. Un solo color de línea, como pide la ficha |
| 3 | Tarjeta «574 days» sobre la cabeza del rival, f500–f519 | **Resuelto** | f500 y f510: sin tarjeta; madeja, rizo y cuerpo enteros contra la persiana. La tarjeta vuelve en f534 con las dos medidas y no tapa a nadie |

## Reglas del canal (lo que podía haberse movido con los cambios)

- Tin y Tan: mismos colores y accesorios en todos los fotogramas vistos. Cuadros invertidos f702: solo sobre la caja.
- Firma del lápiz: f929 y f0 coinciden en Tan, Tin y lápiz (el mundo no, por el daño que se queda: decisión ya anotada).
- Subtítulos quemados, leídos en las dos hojas: sin faltas. «Red Dead Redemption 2:» ya va entero en un renglón.
- Ningún texto, logotipo ni persona en el mundo; paquete liso; sin armas de fuego ni sangre; nombres con mayúscula.
- Datos en pantalla iguales a la v1: 574 days, ≈ 1 year, fechas y fuentes sin cambio.

## Veracidad de las frases con el hecho nuevo

Según la relectura de hoy de producción: Rockstar sigue sin mencionar PC, y un aviso legal de Take-Two (2026-12-03,
publicado por GitHub) habla de una versión de PC no autorizada «prior to Take-Two's commercial release».

| Frase del video | ¿Sigue siendo cierta? |
|---|---|
| «Not announced.» / «Rockstar hasn't announced a PC version.» | Sí: un aviso legal no es un anuncio y no viene de Rockstar |
| «No official PC date. As of today.» / «no official date · as of Dec 5, 2026» | Sí: el aviso no trae fecha |
| «Files that say 'GTA 6 for PC' are not from Rockstar.» / «Some carry malware.» | Sí; el aviso habla justamente de una versión no autorizada |
| 574 days, ≈ 1 year | Sin cambio |

El video nunca dice que no vaya a salir, así que no queda desmentido si esa lectura de los medios resulta cierta. La
descripción (`publicacion.md`, líneas 124 y 135) cuenta el aviso y dice lo que es y lo que no. **Condición:** si antes de
las 16:00 aparece un anuncio de verdad, no se publica esta pieza.

## Lo que queda (no bloquea)

1. **Humo azul grisáceo, f732–f744.** Lo pedí en pardo `#9A6A45` dentro del bloqueo 1 y sigue en `#5A6690` con borde claro.
   Lo acepto: A4 se cumple (hay fuego y hay humo, y se leen), el color está en la paleta B y no tapa a nadie. Es una
   diferencia con el prompt 12 que hay que dejar declarada en el brief.
2. **Fotograma de mezcla en f330.** El prompt 10 dice «hard cuts only». Es un fotograma, declarado por producción; se ve
   la cara de Tin fundida con el plano siguiente. No lo bloqueo; que quede anotado como excepción.
3. **«“GTA / 6 para PC”»** sigue partido entre renglones en f600–f694.
4. **f684:** la tarjeta «not from Rockstar» sigue tapando el rizo del rival (la madeja se ve).
5. **«A hoy.»** en el último subtítulo: se entiende; «Hasta hoy.» es más natural.

Veredicto general: `APROBADO`.
