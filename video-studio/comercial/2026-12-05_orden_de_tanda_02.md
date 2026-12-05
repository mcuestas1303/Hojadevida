# Orden de tanda — Tin & Tan · tanda 02 · 2026-12-05

> La emite el Motor de contenido (`MOTOR_DE_CONTENIDO.md`, sección 9b; plantilla `plantillas/orden_de_tanda.md`).
> **EN ESPERA desde el 2026-12-05 (no cancelada).** El dueño pidió antes peleas más robustas, un video más largo si
> hace falta y Shorts fuera de contexto sacados de él: «las peleas se siguen viendo sumamente básicas con respecto a los
> videos que les he pasado de referencia». El molde no se saca de las peleas del short 5 (condición Q6). Primero se
> define el formato largo y el banco de movimientos de pelea; esta orden se retoma o se reescribe con ese resultado.
> **Estado: versión 0.4: las cuatro decisiones del dueño están tomadas (sección 8); falta el elenco del Creador.** Antes, versión 0.3 (2026-12-05: correcciones de Producción y del Generador, sección 9). Nadie gasta créditos ni produce por esta orden hasta que estén cerradas las
> tres decisiones del dueño (sección 8) y el elenco (sección 4).
> Pedido del dueño (2026-12-05): «Esta semana necesito que quede planificado y si es posible implementado lo de la
> generación de prompts, de personajes, y del equipo audiovisual en masa. Vos solo el director de orquesta […] está
> saliendo muy caro producir videos y es muy lento».

## 1. En qué se basa

- **Estadísticas del canal:** las de la lectura vigente de Studio (`estadisticas/datos/`, no se sube). Antes de cerrar el
  paquete de tanda hace falta la lectura de 7 días del short 4 y la de 48 h del short 5 (Manager de redes).
- **Demanda medida:** `2026-12-05_barrido_cuatro_rubros_tanda_02.md` y `2026-12-05_contraste_trends_youtube_tanda_02.md`.
- **Hechos:** `2026-12-05_hechos_tanda_02.md` (anexo A de esta orden).
- **Objetivo comercial (fijado por el dueño):** entrar al Programa de socios lo antes posible.
- **Métrica, meta y plazo de la tanda (decisión del equipo, hipótesis):** la tanda prueba **una** variable, si un lote
  armado con piezas ya aprobadas rinde igual que un video hecho a mano. *Rendimiento:* la mediana de los cinco videos a
  7 días, en vistas y en «se quedó a mirar», es igual o mayor que la mediana de los shorts 4 y 5 a 7 días (línea base
  en `estadisticas/datos/`, no se sube). *Costo:* tokens de producción por video ≤ 40 % de los del short 5 (≈ 1,3 M en
  firmas) y créditos ≈ 3. *Plazo:* 7 días después de publicar el quinto.
- **Aviso sobre la línea base (lectura del Generador, 2026-12-05; cifras en `estadisticas/datos/`):** hay solo dos
  videos de referencia, así que la «mediana» es el promedio de dos y no una medida firme. El feed de Shorts repartió
  cada video en un solo día: la cifra a 7 días es la misma que a 48 horas. Casi todas las vistas del canal vienen del
  feed y muy pocas de búsqueda; los suscriptores ganados se cuentan con los dedos de una mano. **Lo que más falta para
  el umbral son suscriptores**, no solo vistas: el cierre de la tanda mira los dos.
- **Estadísticas:** la lectura de 7 días del short 4 la saca el Generador con `leer_studio_api.py`; la de 48 h del
  short 5 existe desde el 2026-12-07 a las 16:00. El brief común abre con la del 4 y se actualiza con la del 5.

## 2. Los videos

| Orden | Tema | Puntuación (Short) | Título a evaluar | Cifra única propuesta | Forma |
|---|---|---|---|---|---|
| 1 | iPhone Duo: size comparison | 72 | «iPhone Duo vs Galaxy Z Fold8: Which Is Bigger?» | La decide el Generador contra el gancho: debe contestar el título (pantalla de 7,6" en los dos, o el peso: 254 frente a 201 g) | Comparación que se ve |
| 2 | How does AI use water? | 70 | «How Much Water Does One AI Question Use?» | Cinco gotas (Google), con su condición | Un solo hecho, con giro |
| 3 | GTA 6 map size | 68, prueba | «How Long to Cross the GTA 6 Map on Foot?» | 3 h 21 min caminando | Comparación que se ve |
| 4 | GTA 6 animals | 68, prueba | «GTA 6 Animals: How Many Can You Find?» | «Over 170» | Un solo hecho |
| 5 | Size comparison of the universe | 75 | «Size Comparison of the Universe in 30 Seconds» | **Sin cifra dicha** (A15 admite cero): los 93 mil millones ya son el remate del short 6; la comparación es toda imagen | Comparación que se ve |

- **Fechas de publicación propuestas** (16:00, El Salvador; las fijan Producción y el Manager por capacidad): video 1,
  sáb 2026-12-19 · video 2, mié 2026-12-23 · video 3, sáb 2026-12-26 · video 4, mié 2026-12-30 · video 5, sáb
  2027-01-02. Si el molde no está probado el vie 2026-12-11, todo corre los mismos días.
- **Medidas comprobadas de los dos teléfonos (oficiales):** iPhone Duo abierto 117,8 × 164,6 × 5,2 mm, cerrado 11,3 mm,
  254 g, pantallas de 7,6" y 5,4". Galaxy Z Fold8 abierto 123,9 × 161,4 × 4,5 mm, cerrado 9,7 mm, 201 g, 7,6" y 5,5".
  La misma pantalla interior; el Duo es más ancho, más grueso y más pesado; el Fold8, más alto.
- El orden pone primero lo mejor comprobado y deja el universo al final para no pegarlo al short 6 (recomendación del
  Generador) y para decidirlo con la medición del short 6.
- El short 6 («How Big Is the Universe?») **no es de esta tanda**: ya tiene paquete y es la pieza con la que Producción
  construye el molde por receta.
- Códigos `TIN-EN-S-0xx`: los asigna el Generador en `registro_codigos.md`.
- Los títulos son propuestas del Motor; la portada y la primera frase las ajusta el Generador contra el gancho y, si
  cambia un título, lo devuelve revisado.

## 3. Lo común de la tanda (se define una vez)

| Qué | Decisión del Motor | Por qué |
|---|---|---|
| Formas | **Dos, alternadas:** «comparación que se ve» y «un solo hecho» | Tres de los cinco temas son comparaciones de tamaño; alternar cumple A16 (no más de dos seguidos con la misma forma) sin escribir cinco direcciones |
| Entorno | **Uno para los cinco.** Propuesta de Producción: el del short 6, si su paleta da ≥ 3:1 con los objetos nuevos; lo confirma con el Generador cuando exista | Un entorno por tanda es el ahorro que pide el método 4 (S4) |
| Hoja y paleta | Una, la que ya esté medida sobre ese entorno | Los colores cerrados antes de empezar: el cambio tardío del rival costó una vuelta entera en el short 5 |
| Técnica de llegada tras el portal | **Cada video sigue cruzando el portal** (el cambio de técnica dentro del video se mantiene), pero la técnica de llegada es **la misma en los cinco**. Lo común lleva dos técnicas: la de salida y la de llegada. Producción propone la de llegada junto con la receta | A17 pide que no se repita de un video a otro; se propone al dueño leerlo «de una tanda a otra» (sección 8) |
| Duración y voz | ≤ 31 s; voces de siempre; líneas numeradas y finales, con orden de recorte | Campo que pidió Producción |
| Escenas | **Dos escenas nuevas en toda la tanda**, escritas con parámetros y reutilizadas: «comparar A contra B» (videos 1, 3 y 5; el short 6 puede ser su primera prueba) y «un objeto se transforma» (videos 2 y 4). Lo demás, del banco | El banco actual solo tiene escenas de pelea (shorts 4 y 5): no cubre las dos formas de la tanda (Producción) |
| Lugar en el universo | Lo fija el Generador con el plan de tanda (privado); las pistas van en la hoja de cada video, no en lo común | Corrección del Generador |
| Filtro de políticas (5b) | Sin bloqueos en los cinco temas. Avisos: GTA 6 es un juego para adultos (nada de violencia realista ni imágenes del juego: se dibuja); marcas de Apple, Samsung, Google y Rockstar solo nombradas, sin logotipos | Motor 5b; se repite sobre el guion final |

## 4. Elenco y objetos (pedido al Creador de personajes, todo junto)

| Pieza | ¿Existe? | En qué videos | Qué hace |
|---|---|---|---|
| Tin, Tan y el rival | Existen | Todos | Lo de siempre |
| Dos teléfonos plegables de cartón (uno más grueso) y un teléfono normal | Nuevos, por código | 1 | Se abren, se apilan, se comparan de canto |
| Gota de agua, torre de enfriamiento y botella | Nuevos, por código | 2 | La gota se evapora; la torre suelta vapor |
| Mapa en forma de tablero y regla o cinta de medir | Nuevos, por código | 3 | Tin lo cruza caminando; la regla marca el tiempo |
| Dos a cuatro animales de cartón (flamenco, caimán, manatí, iguana) | Nuevos, por código | 4 | Aparecen y se cuentan **sin caminar** (el movimiento propio es lo más caro de la lista) |
| Escalera de esferas (Luna, Tierra, Júpiter, Sol, estrella gigante, galaxia) | Se adapta de lo del short 6 | 5 | Cada una deja pequeña a la anterior |

**Quién dibuja qué (Producción):** los objetos por código los dibuja Producción en el motor, en cartón plano; el Creador
entrega forma, proporciones y colores medidos sobre el entorno, no recortes por capas, salvo que un objeto actúe como personaje.

**Pendiente:** el Creador de personajes no había respondido al cierre de esta versión. La lista es propuesta del Motor;
él dice qué sale por lote con código y 0 créditos, qué no, y para cuándo. Ninguna pieza copia el diseño de una marca.

## 5. Qué entrega cada oficio y cuándo (semana del 7 al 13 de diciembre)

| Oficio | Entrega | Fecha propuesta | Depende de |
|---|---|---|---|
| Motor | Esta orden, hechos y títulos | Hecho (2026-12-05) | — |
| Creador de personajes | Respuesta y elenco de la tanda: hojas, recortes por capas y contraste medido (≥ 3:1) sobre el entorno elegido | Mié 2026-12-09 | Entorno elegido |
| Producción | Formato de la receta (S3), sacado del guion del short 5, y técnica de llegada propuesta | Lun 2026-12-07 | Que el dueño abra esa conversación |
| Generador de prompts | Plantillas `comun_de_tanda.md` y `hoja_de_video.md`, y `armar_prompt.py` (común + hoja → prompt que pasa `validar_prompt.py`) | Mié 2026-12-09 | Formato de la receta |
| Producción | Molde por receta (S3) construido con el short 6; banco de escenas del short 5 pasado a parámetros | Vie 2026-12-11 | **El sí del dueño a ≈ 3 créditos de voz del short 6**: sin short 6 no hay molde probado |
| Generador de prompts | Paquete de tanda 02: lo común una vez y cinco hojas | Vie 2026-12-11 | Elenco, plantillas |
| Producción | Las cinco piezas por lote (S4): voces cotizadas y generadas juntas | Semana del 14 de diciembre | Paquete; el sí del dueño al costo de las voces |
| Manager de redes | Publicación y lecturas de Studio a 48 h y 7 días | Huecos «radar» del calendario desde el 2026-12-13 | Piezas firmadas; el sí del dueño |

Las fechas son **orden de trabajo, no compromiso de calendario**: cada conversación avanza solo cuando el dueño la abre.
El orden sí está confirmado por Producción: formato de la receta → molde y banco con el short 6 → tanda.

## 6. Topes y medida

| Qué | Tope de la tanda | Por video | Estado |
|---|---|---|---|
| Créditos | ≈ 15 | ≈ 3 (solo voz) | Medido en los shorts 4 y 5. Se cotiza y se pide el sí antes de generar |
| Tokens de producción | ≤ 2,5 M | ≤ 0,5 M | **Hipótesis** de Producción; hoy ≈ 1,3 M solo en firmas |
| Tokens del paquete | **≤ 1,1 M**: lo común ≤ 0,6 M y cada hoja ≤ 0,1 M | ≈ 0,22 M | **Hipótesis del Motor**, sin medida del Generador: toma de referencia el prompt del short 3 (≈ 0,6 M entre prompt y firma, `consumo.md`). Se corrige con la primera medida |
| Pasadas de animática | — | ≤ 2 con escenas del banco; más la primera vez de las dos escenas nuevas (sin medir) | Hoy: 11 |
| Tiempo | Tanda completa en una semana | — | Hoy: 1 a 2 videos por semana |

Cada oficio anota su fila por fase en `costos/registro.csv` (y la prosa en `consumo.md`) desde esta tanda; el cierre se
hace con `plantillas/cierre_de_tanda.md` (motor 9c). Quien vea que va a pasar un tope, para y
avisa al Motor. Rehacer una pieza, gastar créditos, instalar y publicar siguen necesitando el sí del dueño.

## 7. Cómo se mide y qué se decide después

- Lecturas de Studio de cada video a 48 h y a 7 días.
- **Freno (motor 7b):** si los dos primeros videos de un nicho nuevo quedan bajo la mediana del canal, no hay tercero
  de ese nicho sin lectura nueva. Aquí aplica a los dos de GTA 6 como «prueba» y a tecnología de consumo e IA.
- Al cerrar: costo por video (créditos, tokens, tiempo) frente al short 5, y rendimiento. Con eso el Motor decide el
  tamaño y la forma de la tanda 03.

## 8. Decisiones del dueño que destraban la tanda

| # | Decisión | Qué propone el equipo | Qué ahorra |
|---|---|---|---|
| 1 | Firmas por molde — **APROBADA por el dueño el 2026-12-05** («Sí apruebo…») | Los cinco oficios firman el molde y cada escena nueva; lo ya firmado lo vigila el control automático | De ≈ 1,3 M a ≤ 0,5 M de tokens por video (hipótesis) |
| 2 | Cuánto varía cada video — **APROBADA por el dueño el 2026-12-05** («1. si») | Dos formas alternadas por tanda. Cada video sigue cruzando el portal, pero la técnica de llegada es la misma en los cinco videos de la tanda y cambia de una tanda a otra (A16 y A17) | Una dirección y un entorno en vez de cinco |
| 3 | Voz del short 6 — **APROBADA** («2. si esta bien hay que buscar alternativas para loopear la voz y bajar el costo por video sin perder la calidad»). Producción cotiza y dice el número antes de generar | Autorizar ≈ 3 créditos cuando Producción los cotice | Es la pieza con la que se prueba el molde |
| 4 | Mirar y oír el short 5 — **el dueño dijo que sí** («3. si») | Que una persona lo vea antes de sacar el molde de él | Evita copiar cinco veces un defecto |

## 9. Correcciones recibidas

- **Producción (2026-12-05), aceptadas las cinco:** fechas como orden de trabajo; dos escenas nuevas por tanda en vez de
  una por video; el título 5 no puede prometer 40 segundos en una pieza de ≤ 31 s (pasa a «…in 30 Seconds», PASA con 0
  errores; la duración real del video debe cumplirlo); los objetos los dibuja Producción y los animales no caminan;
  entorno del short 6 y técnica de llegada junto con la receta.

- **Generador de prompts (2026-12-05), aceptadas:** la cifra del video 1 debe contestar el título (la decide él); el
  video 5 va sin cifra dicha, porque repetía el remate del short 6; la decisión sobre A17 se dice con sus palabras (se
  sigue cruzando el portal; lo que no cambia dentro de la tanda es la técnica de llegada); el entorno se cierra con
  Producción el lun 2026-12-07 (el lado B en collage del short 6 no está probado en el motor; si se elige, la tanda
  depende de que el short 6 pase primero); entran el objetivo con métrica, las fechas por video y el tope de tokens del
  paquete en número. **Sus fechas:** plantillas el mié 9 si la receta llega el lun 7 (cada día de atraso corre un día);
  paquete el vie 11 si el mié 9 están el elenco, el entorno y las decisiones 1 y 2 del dueño (si no, dos días hábiles
  después de la última).

## Anexo A. Hojas de hechos

`comercial/2026-12-05_hechos_tanda_02.md`, sección 3 (una hoja por tema, con lo que no se puede decir y las frases seguras).
