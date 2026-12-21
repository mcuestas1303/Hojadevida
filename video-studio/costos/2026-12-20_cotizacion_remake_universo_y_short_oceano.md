# Cotizaciones de Producción · 2026-12-20

Pedido del Motor: cotizar sin producir. Nada se pintó, grabó ni renderizó. Las cifras de tokens son estimaciones de
Producción; los créditos y los dólares son 0 en las dos.

## 1. Remake del universo (guion 1, `historias/2026-12-19_guion_universo_remake.md`)

### Por qué el océano costó ≈ 800 mil y no 300 a 455 mil

Según el registro (`proyectos/2026-12-09_tin_y_tan_how_deep_is_the_ocean/costos.md`) y lo anotado por Producción:

1. **Tres armados en vez de uno** (g2, g3 y g4). Cada vuelta de revisión pidió repintar y volver a unir.
2. **El control con imágenes corrió después de los revisores.** Habían aprobado fotogramas sueltos que no mostraban ocho
   tramos quietos ni un salto de luz. Hubo que repintar y pedir una segunda ronda de firmas.
3. **Revisiones completas en vez de cortas.** Cada oficio costó ≈ 50 mil en revisión completa; retomar al mismo agente
   cuesta ≈ 10 a 12 mil.
4. **La cotización no contó el trabajo de la conversación principal:** leer, medir, armar y reanudar dos veces después
   de quedarse sin contexto.
5. **Pieza más larga:** 116,8 s contra los 105 s planeados.

### Cómo no repetirlo (reglas de esta cotización)

- **Tope por parte.** Al llegar al 80 % del tope de una parte se para y se informa al Motor; no se sigue «hasta terminar».
- **Control previo con imágenes antes de cualquier revisor**, y control de voz por línea antes de armar.
- **Una sola ronda de firmas completa;** las correcciones se revisan retomando al mismo agente.
- **Repintar solo los fotogramas señalados** (`SOLO=`), nunca el tramo entero.
- **Se registran los tokens de la conversación principal** al cerrar cada parte.

### Puerta de recursos

| Recurso | ¿Existe? | Quién lo hace | Nota |
|---|---|---|---|
| Azotea de la panadería (baldosas, tanque que gotea, sábana, telescopio) | No en el motor de acción. La azotea de L-001 se hizo en otro sistema y solo sirve de referencia | Producción, por código | Entorno nuevo, como `patio_tienda_de_computadoras` |
| Foco amarillo que zumba | No | Producción, luz y zumbido por código | Es «casa»: luz que se mide en cada tramo |
| Mapa-alfombra con hueco, y doblarlo | No | Producción (el papel y su pliegue, por código); Creador (Tan tomando las puntas) | El doblez es animación del papel, no del cuerpo |
| Entrar al papel de cabeza | No | Creador (pose de zambullida); Producción (onda del papel) | Después del cruce sirve el banco `vuelo` |
| Golpe con nudillos (en el piso y en el vacío) | No | Creador (pose nueva) | **El del vacío va sin sonido por guion aprobado:** se anota como excepción a propósito en la partitura para que el control no lo marque |
| Tin estirándose al foco, Tin pegado a Tan, caer sentados | Parcial (`sentado`, banco `emociones`) | Creador | El Creador cotiza aparte sus poses |
| Viaje por el espacio | Sí: banco `vuelo` (7 poses y ciclo) | Reutiliza | |
| Sol, Tierra, moneda, caminantes (las «4 horas a pie»), estrella gigante, Grupo Local, Laniakea | Sí, en `entornos_dibujados/espacio/` | Reutiliza | |
| Vía Láctea, Andrómeda y campo profundo | Sí, confirmados en disco el 2026-12-20, fuera del repo: `Banco de recursos externos/espacio/` (`vialactea_eso1339g.tif`, `andromeda_heic2501a_25k.tif`, `webb_weic2209a.tif`); créditos en `proyectos/2026-12-05_tin_y_tan_size_comparison_of_the_universe/licencias.md`, filas 14 a 16 | Reutiliza | Se restan ≈ 30 mil. Por código quedan solo las galaxias que se apagan y el vacío |
| Ciudad a oscuras del plano final | Parcial: `ciudad_de_carton` | Producción adapta | |
| Firma del lápiz bumerán | Sí, molde firmado | Reutiliza | |
| Voz Puck y Kore, nivelado, susurros | Sí: programa del océano | Reutiliza | Gemini gratis, una toma, 0 dólares |

### Precio por partes (tokens de Producción)

| Parte | Tope |
|---|---|
| A. Inventario fino y definición del entorno, el mapa y el foco | 40 mil |
| B. Toma de voz de 21 líneas y control por línea (después de cerrar los faltantes de la sección 7 del guion) | 40 mil |
| C. Azotea, mapa, foco, sábana y gotera por código | 90 mil |
| D. Espacio: galaxias que se apagan y vacío; Vía Láctea y campo profundo reutilizados | 60 mil |
| E. Acciones y dibujo de los 8 pasos, por partes | 300 mil |
| F. Sonido: efectos, zumbido, golpe mudo y música por código | 40 mil |
| G. Armado, firma del lápiz, subtítulos y control previo con imágenes | 70 mil |
| H. Una ronda de cinco firmas y una vuelta corta | 80 mil |
| **Total** | **≈ 720 mil (rango 620 a 820 mil). Al llegar a 820 mil se para y se informa** |

- **Créditos:** 0. **Dólares:** 0.
- **Horas de máquina:** ≈ 7 a 9 h (dibujo, uniones y controles), corriendo de fondo.
- **Aparte, no incluido:** las poses nuevas del Creador (zambullida, nudillos, estirarse, pegarse, Tan con las puntas
  del mapa) y el trabajo del Generador.
- **Antes de pintar:** las poses del Creador y los faltantes de hechos del guion (sección 7). Sin eso, la parte E no arranca.

## 2. Short del océano, desde la pieza `4a02e13806ee`

### Qué se puede pasar a 9:16 sin rehacer (medido sobre 20 fotogramas, uno cada 6 s)

- **Una ventana vertical completa (608 × 1080 recortada del 16:9) no sirve:** en ≈ 14 de 18 planos Tin y Tan están más
  separados que la ventana y uno de los dos queda afuera. La regla de profundidad de la izquierda también queda afuera.
- **Sí sirve una ventana cuadrada de 1080 × 1080, sin agrandar, que sigue a los personajes**, puesta en el lienzo de
  1080 × 1920: arriba una franja con el gancho y la profundidad («≈ 10 935 m»), abajo los subtítulos en español.
  Se ve nítido porque no se amplía la imagen.
- **No se puede reutilizar tal cual:** los subtítulos grabados del video largo son más anchos que la ventana. Se vuelve a
  componer sin subtítulos desde el dibujo ya hecho y se graban de nuevo en la franja de abajo.
- **La firma del lápiz bumerán** tiene que estar al empezar y al terminar el Short. Se arma con el molde firmado del banco.

### Corte propuesto (≈ 40 a 45 s; la decisión del gancho es del Motor y el texto del Generador)

| Bloque | Líneas del largo | ≈ s |
|---|---|---|
| Gancho: «Esta es la zona Hades, ¿verdad?» y «¡Ni cerca!» | 3 y 4 | 11 |
| La presión: «sin un submarino, nadie sobrevive» | 8 | 6,5 |
| Qué es la zona Hades | 9 | 4,5 |
| El fondo: «casi once kilómetros» con «≈ 10 935 m» en pantalla | 15 | 6,5 |
| **Ubicación en el mapa:** el mapa de Tan dice fosa de las Marianas, y la respuesta | 16 y 17 | 8,5 |
| Cierre hacia el video largo, con la firma del lápiz | — | 3 a 5 |

- **Ubicación en el mapa:** el mapa de Tan ya existe en las líneas 16 y 17. Opcional: un mapa chico del Pacífico con el
  punto de la fosa, hecho por código y con fuente (NOAA), ≈ 25 mil más.
- **Voz:** la misma toma, sin grabar nada. Arrastra la misma duda: «Hades» puede sonar a «Haiti» en las líneas 3 y 9,
  y el dueño todavía no lo oyó.

### Precio del Short

| Parte | Tope |
|---|---|
| Lista de cortes y plan de ventana por plano | 15 mil |
| Recomponer sin subtítulos, ventana cuadrada, franjas, subtítulos y firma | 35 mil |
| Control previo con imágenes y medidas | 15 mil |
| Cinco firmas, retomando a los agentes del océano | 55 mil |
| **Total** | **≈ 120 mil (rango 100 a 150 mil); ≈ 145 mil con el mapa del Pacífico** |

- **Créditos:** 0. **Dólares:** 0. **Horas de máquina:** ≈ 1 a 1,5 h.
- Publicarlo es del Manager de redes.
