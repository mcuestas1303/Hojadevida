# Prueba: hojas de Tin y Tan en otros estilos (2026-12-04, segunda tanda)

- **Pidió:** el dueño, en la conversación del Creador de personajes. Textual: «Necesito que revises los estilos de
  grabación y luz de videos que le he pasado a Kether porque quiero que armes los sheets de Tin y Tan en otros estilos»
  y después: «Le acabo de reenviar a Keter los videos que te menciono para que los tomes como referencia».
- **Estado:** PRUEBA, sin aprobar. Ninguna hoja es diseño oficial ni entra a `personajes/*/referencias/` hasta que el
  dueño diga cuáles valen.
- **Costo:** 0 créditos. Todo es código: `herramientas/palitos_estilos.py` sobre el dibujo oficial (`palitos.py` 1.4).
- **Se rehace con:** `python video-studio/herramientas/palitos_estilos.py <carpeta> [hoja…]`.
- **Primera tanda (sin efecto):** seis hojas hechas solo con lo escrito en el Cerebro, antes de ver los reels. Las de
  neón, contraluz, persianas y brillo de pantalla se retiraron: la hoja de 24 luces las reemplaza.

## Referencias (lectura de Keter)

Drive «Canal YouTube - Entregas / 2026-12-04 Estilos de luz y grabación (Keter)»:
https://drive.google.com/drive/folders/1AaQx7zclMdgRVjcyc62-qHSGkRVHkaoX (empezar por `LEEME.md`).

| Reel | Qué es | Qué se tomó |
|---|---|---|
| ninodirector `DgDaJPvRdzc` (reenviado hoy) | 24 luces sobre la misma toma, con rótulo «NN / 24» y nombre | **El formato entero** de la hoja de 24 luces: todo fijo, cambia solo la luz. De su tabla: de dónde viene cada luz, si es dura o suave, color de luz y fondo, y qué pasa en el borde |
| happygen607 `DgLkBjIMsEp` (reenviado hoy) | 9 estilos de animación | Papel recortado y synthwave. «Cartoon Explainer» es lo que Tin y Tan ya son |
| mr.pynk `Df9uo26uQqj` (reenviado hoy) | Collage tipo «Vox» y una skill de prompts | El collage (recorte con borde blanco, papel cuadriculado, acentos lisos) y la regla de **la misma dirección de luz en todos los planos** |
| willrvail `DfCmMZ7RBz4` y `Df2NAP3R7KC` (reenviados hoy) | 14 y 10 efectos de edición | Nada para las hojas: son de edición, van para producción |
| rourke `DfXaQcyoaJ5` | 34 luces con nombre | Los nombres en inglés de cada luz, para el prompt |
| kevin.rf99 `DffUyWKxD_X` | 10 estilos de una escena | Plano azul y papel recortado |
| happygen607 `DgLkBi3s-rT` | 12 movimientos de cámara y una lámina de personaje de 6 vistas | Ver «Lo que falta» |

**Vi** las hojas de contacto de ninodirector, happygen607 `DgLkBjIMsEp` y mr.pynk, y leí sus informes. De los demás
reels solo leí el `LEEME.md` de Keter. **Nadie escuchó el audio** (Keter no tiene WhisperX). Ningún reel nombra el lente.

## Qué no cambia

Rasgos, medidas, pose y **colores de Tin y Tan** (decisión del dueño, 2026-11-26). La línea pasa a clara sobre fondo
oscuro, como en la hoja B del motor. En la hoja de 24 luces los personajes reciben sombreado según de dónde viene la
luz: es un efecto encima del dibujo plano, no un rediseño.

## Las hojas

| Archivo | Qué es |
|---|---|
| `tin_y_tan_luces24.png` | **La principal.** Tin y Tan en la misma toma con las 24 luces del reel, numeradas y con el mismo nombre |
| `tin_y_tan_papel.png` | Papel recortado: cada figura flota sobre el papel y deja sombra |
| `tin_y_tan_collage.png` | Collage editorial: recorte con borde blanco, papel cuadriculado, sol amarillo y franja lisos |
| `tin_y_tan_plano_azul.png` | Plano azul: línea blanca sobre papel de plano con cuadrícula |
| `tin_y_tan_synthwave.png` | Retro de los 80: sol en contraluz, malla de alambre magenta y cian, resplandor |

## Las 24 luces, una por una (opinión del Creador, sin probar en video)

| Sirven tal cual | Sirven con cuidado | No sirven para palitos |
|---|---|---|
| 01 clave alta, 10 luz suave, 19 volumétrica, 21 teal y naranja (los colores quedan intactos) | 02 clave baja, 04 mariposa, 05 lazo, 14 hora azul, 15 noche americana, 16 luna: se leen, pero entre sí casi no se distinguen en un palito | 03 Rembrandt: no hay mejilla donde caiga el triángulo; queda como media cabeza a oscuras |
| 13 hora dorada, 18 persianas, 20 neón, 24 teatral: cambian mucho la imagen y los colores se reconocen | 06 claroscuro, 09 luz dura: media cabeza negra; la cara de Tan casi se pierde | 22 rojo monocromo: Tin y Tan dejan de tener sus colores; choca con la decisión del 2026-11-26 |
| 08 luz de recorte, 11 cenital, 12 desde abajo, 17 fuego, 23 pantalla: funcionan porque la fuente se ve en cuadro | 07 silueta: el naranja de Tin pasa a marrón oscuro | |

Coincide con lo que Keter anotó del reel: las luces que más cambian la imagen son las que tienen la fuente a la vista
o un color fuerte.

## Lo que falta

- **Lámina de 6 vistas** como la de happygen607 `DgLkBi3s-rT` (3/4 caminando, frente, 3/4 de frente, perfil, 3/4 de
  espalda, espalda). `palitos.py` solo dibuja frente, perfil y espalda: las vistas de 3/4 no existen. Añadirlas es
  ampliar el diseño oficial y pide el sí del dueño.
- **Isométrico, explicativo 3D, gráfico 3D, plastilina, anime, acuarela:** piden otro dibujo o un generador. No se
  hicieron.
- Revisión del director de fotografía y de `revisar_color.py`, y llevar la luz elegida al motor de acción (producción).
- Los efectos de edición de willrvail y los 12 movimientos de cámara son de producción (método 2).

## Dudas para el dueño

1. De las 24 luces, ¿cuáles pasan a ser oficiales para el canal? Cada una que apruebe se guarda como hoja propia en
   `personajes/tin/` y `personajes/tan/` y en Drive.
2. ¿Cuáles de los cuatro estilos (papel, collage, plano azul, synthwave) valen?
3. ¿Añado las vistas de 3/4 a Tin y Tan para armar la lámina de 6 vistas?
4. `manual/14` dejó fuera el neón y los degradados cuando el canal era papel y años 70. Si aprueba neón, hora dorada o
   synthwave, hay que enmendar ese renglón.
