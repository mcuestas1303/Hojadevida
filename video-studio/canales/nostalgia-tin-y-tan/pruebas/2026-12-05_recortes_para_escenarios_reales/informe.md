# Recortes de Tin y Tan para escenarios reales (2026-12-05)

- **Pidió:** el dueño («Sí, prepáralas»). Solicitud: `video-studio/cambios/2026-12-05_tin_y_tan_en_escenarios_reales.md`.
- **Estado:** herramienta hecha y revisada sobre fondos lisos. **No se ha probado sobre ninguna foto ni clip real**: no hay
  ninguno en el repositorio.
- **Costo:** 0 créditos. Todo es código.
- **Se hace con:**
  `python video-studio/herramientas/palitos_variantes.py <carpeta> --recortes [papel collage] [--sol=35] [--largo=0.7]`
  (tarda unos 3,5 minutos los dos estilos; 13 MB). Los PNG no se subieron: se rehacen con ese comando.

## Qué escribe

Por cada estilo, personaje y pose, una carpeta `<estilo>/<personaje>_<pose>/` con:

| Archivo | Qué es |
|---|---|
| `figura.png` | La figura entera sin fondo (1800 × 1300; el pie queda en x = 900, y = 930) |
| `sombra.png` | La sombra tendida en el piso, aparte. Va debajo de la figura |
| `capa_1_cuerpo.png`, `capa_2_cabeza.png`, `capa_3_brazo.png` | Las capas sueltas, de atrás hacia adelante: piernas, torso y brazo de atrás; cabeza con cara y accesorios; brazo de adelante (con el lápiz de Tin) |
| `capa_4_lapiz.png` | Solo en «lanza»: el lápiz bumerán en vuelo y su estela |
| `capa_1_borde.png` | Solo en collage: el borde blanco de tijera de toda la figura (las demás capas se corren un número) |

Y `recortes.json` (medidas, punto del pie, orden) y `hoja_recortes_<estilo>.jpg` (todas las poses sobre fondo claro y oscuro).

- **Estilos:** papel recortado y collage. Neón, bloque e isométrico no tienen recortes.
- **Poses:** Tan y Tin: frente, gesto, saluda, señala, perfil, camina, corre y espalda; Tan lanza el lápiz; Tin mira el
  vuelo. El rival: frente, perfil y guardia.
- **La sombra:** `--sol` es hacia dónde cae (0 a la derecha, 90 hacia la cámara, 180 a la izquierda, -90 hacia el fondo) y
  `--largo` cuánto mide en alturas de la figura (sol alto ≈ 0,3; sol bajo ≈ 1,5). Hay que rehacerla para cada toma, con
  el sol de esa toma. La función `sombra_piso` también deja cambiar qué tan difusa y qué tan oscura es.

## Aquí

- `hoja_recortes_papel.jpg` y `hoja_recortes_collage.jpg`: las 21 poses de cada estilo.
- `detalle_bordes.jpg`: cuatro figuras de cerca sobre negro azulado, magenta y verde, para ver el borde.
- `ejemplo_papel_tan_camina/`: un juego completo de muestra.

## Lo que vi al revisar

- El borde sale limpio sobre claro, oscuro, magenta y verde: sin halo ni resto del papel de fondo.
- La sombra arranca en los pies y sigue la pose.

## Límites

- **Papel sobre fondo oscuro:** el cuerpo marrón casi no se ve y el rival (tinta) se pierde del todo. En tomas oscuras
  conviene collage, que lleva borde blanco.
- **Collage:** la estela del lápiz es de tinta y no se ve sobre fondo oscuro. El borde blanco es una sola capa de toda la
  figura: si se mueve la cabeza sola, el borde no la sigue.
- **Papel:** la sombra que la cabeza deja sobre el cuerpo va pintada en la capa de la cabeza; si la cabeza se mueve
  mucho, esa sombra queda flotando.
- La sombra es plana: no se dobla sobre escalones ni paredes, y los perfiles miran a la derecha (al espejar la figura
  hay que espejar también la sombra).
- El rival va al 78 %; en escena mide ≈ 1,25 veces a Tin y Tan. El color fucsia del rival se pasa con `rival=` en `recorte`.
- Son poses fijas, no animación. La figura no recibe la luz ni el color de la toma: igualarlos es de Producción.
- El diseño oficial (`palitos.py`) no se tocó.
