# Producción en masa — sistemas para hacer más videos, con menos errores y al menor costo

> **Origen:** pedido del dueño (2026-12-04): «Necesito que crees sistemas para que podás producir en masa; nos tardamos
> demasiado produciendo un video y cometés muchos errores; necesito producir en masa y con el menor costo posible».
> Versión 0.1, del Equipo de producción audiovisual. Lo que ya existe se dice; lo demás es plan con su medida.

## 1. Dónde se va el tiempo hoy (medido en el short 5, no estimado)

| Qué pasa | Dato | Por qué cuesta |
|---|---|---|
| Cada short es una pelea escrita a mano | Guion del short 5: 304 líneas de coordenadas, ≈ 25 planos | Cada posición, cámara y fotograma se decide de cero |
| La animática se corrige muchas veces | v0: 29 fallos · v1: 19 · v2: 22 · v3: 0 tras seis pasadas · v4: otras cinco | Mover a un personaje rompe otro plano; se descubre midiendo |
| El control pasa y la imagen está mal | v3 con 0 fallos y diez defectos a la vista en las hojas | El control no mide lo tapado por el decorado, ni si un objeto está en escena, ni el tamaño |
| Errores de mano | Un comentario se tragó la línea que metía el paquete en la escena; una lista mal armada lanzó 930 fotogramas en vez de 167 | Pasos manuales repetidos en cada vuelta |
| Las revisiones cuestan más que la imagen | Short 2: ≈ 1,3 M de tokens en firmas, perfil y renders · Short 3: ≈ 2,3 M | Cinco oficios leen cada versión completa |
| No se sabe cuánto cuesta | Shorts 4 y 5: «tokens sin medir» en `consumo.md` | Sin medida no se puede abaratar |

**Conclusión:** lo caro no son los créditos (≈ 3 por short, la voz); es el trabajo a mano y las vueltas. Producir en masa
exige dejar de escribir cada video y pasar a **armarlo con piezas ya aprobadas**.

## 2. Los sistemas, en orden de construcción

| # | Sistema | Qué ahorra | Estado |
|---|---|---|---|
| S1 | **Cadena de un comando** — `herramientas/cadena_animatica.py`: revisa el guion, pasada en seco, control y, solo si pasa, hojas y copia a `07_revision/`. Se detiene en el paso más barato que falle | Los pasos a mano de cada vuelta y sus errores; ≈ 1 min por vuelta sin hojas | **Hecho (2026-12-04)**, usado para cerrar la animática v4 del short 5 |
| S2 | **Control que ve lo que antes solo se veía en las hojas** — `herramientas/control_encuadre.py`: T1 cabeza tapada o cuerpo escondido detrás del decorado (el motor lanza un rayo de la cámara a cada personaje), T2 tamaño mínimo de Tin y Tan por plano, O1 objeto clave en escena y a la vista, D1 plano de detalle que enseña algo | Las vueltas de hojas | **Hecho (2026-12-04).** Probado: frena la v3 del short 5 (rival escondido f630–f677 y f733–f764; plano al 10,4 % del alto), que antes pasaba con 0 fallos; encontró solo una cabeza tapada en la v4 (f541–f548) |
| S2b | **Una sola copia de todo lo que llevan todos los videos** (pedido del dueño, 2026-12-04: «estás repitiendo la producción de cosas que salen en todos los videos»). `herramientas/componer_canal.py` pone la firma del lápiz bumerán, la portada, los subtítulos quemados, la tarjeta de datos y los cuadros de impacto; `control_encuadre.py` y `hojas_de_contacto.py` también son comunes. Cada video aporta **un** archivo corto: `codigo/video.py` (plantilla `plantillas/video_de_accion.py`) | Copiar y retocar ≈ 1 100 líneas por video (composición, control, hojas) y los errores de cada copia | **Hecho (2026-12-04).** Comprobado: con los datos del short 4 da los mismos fotogramas, byte a byte, en 21 de 21 probados. **Audio y tiempos también (2026-12-04):** `herramientas/linea_de_tiempo.py` (corta y coloca la voz, fotogramas clave, subtítulos de trabajo) y `herramientas/sonido_canal.py` (banco de 40 efectos, percusión, sonidos de la firma, mezcla a −14 LUFS). Con los datos del short 4 dan la misma voz colocada, la misma línea de tiempo y las mismas tres pistas (efectos, música, mezcla), byte a byte. Un video nuevo ya no copia ningún programa: llena `codigo/video.py` |
| S2c | **La capa fija sirve para cualquier paleta y la voz entra sin rehacer la animática** (2026-12-05, short 5). `componer_canal.py` lee `ESTILO` de `video.py` (tarjetas, subtítulos, firma, radiales y claro con los colores de la paleta), dibuja barras de medida y une el video con la mezcla; `sonido_canal.py` ganó ocho sonidos en el banco, el patrón de música «tic», niveles por video y un tope para todo efecto que empiece bajo la voz; `linea_de_tiempo.py` acepta un subtítulo que espera | Otra copia del compositor por cada paleta; una vuelta entera de animática cuando la voz sale más larga | **Hecho.** El short 4 sigue saliendo igual, byte a byte (21 fotogramas y las tres pistas). En el short 5 la voz real se colocó en la animática v5 sin mover un fotograma clave: el control siguió en PASA a la primera |
| S3 | **Molde de short por receta:** el video se describe en ≈ 40 líneas (tema, datos, entorno y una lista de escenas del banco) y el guion de coordenadas se genera solo. Cada escena del banco trae su coreografía **y su cámara** ya medidas | El grueso: escribir y depurar 300 líneas por video. Un short nuevo con escenas ya aprobadas debería pasar el control a la primera o segunda | Por hacer. Se saca del short 5 cuando pase la puerta (una pieza solo entra al banco si pasó en un video real) |
| S4 | **Lotes:** un entorno por tanda de 3 a 5 shorts; las voces de la tanda se cotizan y se generan juntas; la revisión de los oficios se hace sobre el molde y las escenas nuevas, no sobre lo que ya firmaron | Entornos (uno en vez de cinco), cotizaciones y lecturas repetidas | Por hacer. Firmas por molde: aprobadas y puerta adaptada (2026-12-05, sección 4) |
| S5 | **Medidor de costo:** la cadena anota tiempo por paso; cada fase anota tokens y créditos en `consumo.md` | Saber qué abaratar; hoy está «sin medir» | Tiempo: hecho en S1. Tokens: por hacer |

**Límite conocido del S2:** el control no ve color (un objeto del mismo color que el decorado pasa O1) ni lee si una acción se entiende; por eso sigue
habiendo una vuelta de hojas, pero una.

**Meta medible (hipótesis, se revisa a los 5 videos):** con S2 y S3, un short con escenas del banco llega a animática en PASA
en ≤ 2 pasadas (hoy: 11) y el costo de créditos se mantiene en ≈ 3 por short (solo la voz).

## 3. Reglas que salen de aquí (rigen ya)

1. Ninguna vuelta de animática se corre a mano: se corre la cadena (S1).
2. Las hojas se sacan solo con el control en PASA; para comprobar un arreglo, solo el tramo (`--tramo`).
3. **Nada que salga en todos los videos se escribe en la carpeta de un video.** Firma, subtítulos, tarjeta de datos, voz colocada, banco de sonidos, mezcla, control y hojas viven
   en `herramientas/`; el video solo trae `codigo/video.py`. Si algo de un video sirve para el siguiente, se sube a `herramientas/` antes de usarlo dos veces.
4. Nada se escribe detrás de un comentario en la misma línea de código (lo detiene el paso 0 de la cadena).
6. La voz real se coloca en la animática ya medida (fotogramas clave fijos). Si una línea no cabe, manda el orden de recorte de la dirección; no se regenera voz ni se rehace la animática.
5. Una escena nueva se escribe pensando en el banco: parámetros arriba (quién, dónde, hacia qué lado), no números sueltos.

## 4. Lo que es decisión del dueño

- **Cuánto varía cada video.** El molde abarata porque repite estructura (mismas escenas en otro orden, otro entorno,
  otros datos). El pedido en revisión `cambios/2026-12-04_menos_numeros_mas_narrativa_y_tecnicas.md` (técnicas de animación
  cambiantes) va en sentido contrario: cada técnica nueva es trabajo a medida. Las dos cosas caben si las técnicas nuevas
  entran **una por tanda** y pasan al banco; no caben si cada video estrena una.
- **Firmas por molde: decidido (2026-12-05).** A «¿Confirmás que cambie la puerta a firmas por molde y por escena nueva?» el
  dueño respondió «Sí, cambiala». La puerta tiene desde hoy dos vías (método 2, A9b): firmas sobre la pieza, o firmas del banco
  (`motor_de_accion/banco/firmas.md`) más controles automáticos en PASA. La vía 2 no sirve todavía para ninguna pieza: hace
  falta el molde (S3), el banco firmado y la cadena que escriba el manifiesto. Límite dicho al dueño: en la vía 2 nadie del
  equipo mira la pieza entera, y el control no ve color ni si una acción se entiende.
- **Ciclo para abaratar (dueño al Motor, 2026-12-05).** Cada fase anota su fila en `costos/registro.csv` desde el short 6; lo
  que se usa por segunda vez sube al banco; el fallo que se repite dos veces se vuelve control. Inventario: `costos/sistematizacion.md`.
