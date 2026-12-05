# Contraste de Google Trends con YouTube y títulos a evaluar (tanda 02)

> **Pedido del dueño (2026-12-05), textual:** «Necesito que google trends se contraste con las tendencias de youtube» y
> «ese contraste que proponga los títulos a evaluar». Continúa `2026-12-05_barrido_cuatro_rubros_tanda_02.md`. Método:
> `MOTOR_DE_CONTENIDO.md`, sección 7b (motor 0.7). Lo hizo la conversación «Motor generador de contenido».
>
> **Qué es y qué no:** los títulos son **propuestas para evaluar**, no títulos aprobados. El título final lo escribe y lo
> registra quien arma el paquete, con `comercial/titulos.md`. Ningún hecho está comprobado todavía.

## 1. De dónde sale «la tendencia de YouTube»

- La página de tendencias de YouTube (`/feed/trending`) abrió **vacía** y la de listas (`charts.youtube.com`) es solo
  de música **[observación, 2026-12-05]**. No hay hoy una lista pública general de tendencias.
- Lo que sí se puede leer: la **búsqueda de YouTube con el filtro «este mes», ordenada por vistas**. Dice qué videos
  recientes de ese tema juntaron vistas. Leído el 2026-12-05 entre las 00:25 y las 00:35, hora del PC, para EE. UU. en
  inglés, sin sesión iniciada.
- **Límites:** es oferta que respondió, no búsqueda; mezcla video largo con Shorts y casi todo lo que sale es largo; es
  la foto de una sesión; el buscador devuelve videos del tema amplio aunque la pregunta sea estrecha.

Por eso se contrastan: **Trends dice qué busca la gente; YouTube dice qué terminó mirando.**

## 2. El hallazgo que cambia la tanda

**GTA 6 ya salió.** Los resultados son partidas del juego con dos y tres semanas de publicadas («Watch Before You
Play», «GTA 6 Gameplay Walkthrough Part 1», «PS5 Pro Gameplay») y las cifras más altas de todo el barrido: un video con
unos 87 millones de vistas en dos semanas y más de una docena por encima de 5 millones **[observación; falta la fuente
oficial del estudio]**. Consecuencias:

- La pregunta «What is GTA 6?» (tanda 01) quedó vieja: ahora la gente lo juega, no pregunta qué es.
- Las preguntas de hechos **dentro del juego** (mapa, animales, comparaciones con GTA 5) ya se pueden comprobar
  jugando o con dos videos independientes: dejan de depender de filtraciones.
- «Is GTA 6 coming to PC?»: entre los más vistos del mes no hay ningún video sobre PC. La caída que Trends ya mostraba
  se confirma en YouTube.

## 3. Contraste por candidato

| Subnicho | Google Trends (búsqueda de YouTube) | YouTube, lo más visto del último mes | ¿Coinciden? |
|---|---|---|---|
| GTA 6 map size | En ascenso: Breakout en Filipinas, +400 % en EE. UU. | «How BIG Is the GTA 6 Map? I Flew Across It» 2,6 M · «How Long Does It Take To Drive Across Leonida» 1,1 M · «Full MAP GUIDE» 6,7 M · comparaciones con GTA 5 de 1 a 2 M | **Sí, fuerte** |
| GTA 6 animals | En ascenso: +1550 % EE. UU., +1700 % India; primera sugerencia en los tres países | Ningún video con «animals» en el título entre los más vistos; lo más cercano, «Deep Sea Fishing» 3,0 M y «50 INSANE Details» 5,0 M | **A medias:** se busca y casi nadie lo titula así. Hueco |
| iPhone Duo (tamaño, vs Fold 8) | Breakout en EE. UU. e India | «The iPhone Duo's Bizarre Comeback» 6,7 M en 9 días · otro de 4,1 M · comparaciones con Fold 8 de 0,2 a 0,9 M | **Sí** |
| Size comparison of the universe | Estable; primera sugerencia en los tres países | «Cutting the Universe in Half Until the Planck Length» 5,7 M en 9 días · «Realistic Size Comparison» 1,5 M | **Sí, fuerte** |
| How does AI use water? | Estable; segunda sugerencia en los tres países | Un video de 2,6 M (cadena de noticias, 4 semanas) y uno de 0,2 M; después, casi nada | **Sí, con poca oferta** |
| ChatGPT vs Gemini | Estable | Un solo resultado, 0,9 M | **Débil** |
| Why do cats purr? | Breakout en EE. UU. | El más visto, 34 mil; casi todo son canales para niños | **No.** El despegue parte de casi nada y el público es infantil |
| How do they build dams? | Solo sugerencias | Un resultado, 38 mil | **No** |

## 4. Cómo queda la tanda después del contraste

| Orden | Subnicho | Antes (Short hoy / techo) | Qué hace el contraste | Veredicto |
|---|---|---|---|---|
| 1 | GTA 6 map size | 55 / 60, reserva | Sube: YouTube lo confirma y el hecho ya se puede comprobar en el juego (H techo pasa de 1 a 2 y P de 1 a 2; techo 70) | **Se propone** |
| 2 | Size comparison of the universe | 80 (tanda 01, «How big is the universe?») | Confirma tema y forma | **Se propone**, con la forma de comparación |
| 3 | iPhone Duo | 57 / 72 | Confirma | **Se propone** |
| 4 | GTA 6 animals | 58 / 73 | Queda como apuesta: demanda de búsqueda sin oferta que la pruebe | **Se propone como prueba de un Short** |
| 5 | How does AI use water? | 60 / 70 | Confirma, con poca competencia | **Se propone** |
| 6 | ChatGPT vs Gemini | 57 / 62 | No mejora | Reserva |
| — | Why do cats purr? | 50 / 60 | Baja: sin vistas y con público infantil | **Sale de la tabla** |
| — | How do they build dams? | 37 / 52 | Baja | Sale de la tabla |

El contraste no cambia los pesos: mueve el veredicto y se anota al lado. Los números «hoy» siguen con H en 0.

## 5. Títulos a evaluar

Todos pasaron `herramientas/revisar_titulo.py` (canal `tin-y-tan`, inglés, Short, filtro 1.1) con **0 errores** el
2026-12-05. Los avisos se copian tal cual. No se registraron en `titulos_usados.json`.

| Subnicho | Título a evaluar | Frase de búsqueda | Avisos del filtro | En qué se apoya |
|---|---|---|---|---|
| GTA 6 map size | How Big Is the GTA 6 Map? We Measured It | how big is the gta 6 map | M11 (marca ajena: falta el descargo en la descripción) | Es casi la forma del video de 2,6 M |
| GTA 6 map size | GTA 6 Map Size vs GTA 5: How Much Bigger? | gta 6 map size | M11 | Sugerencia «gta 6 map size vs gta 5» en los tres países |
| GTA 6 map size | How Long to Cross the GTA 6 Map on Foot? | gta 6 map | M4 (la frase no va al inicio), M11 | Forma del video de 1,1 M, con una medida propia |
| GTA 6 animals | GTA 6 Animals: How Many Can You Find? | gta 6 animals | M11 | Primera sugerencia en los tres países |
| GTA 6 animals | What Animals Are in GTA 6? We Counted | animals are in gta 6 | M4, M11 | La pregunta completa |
| iPhone Duo | iPhone Duo Size Comparison: How Big Is It? | iphone duo size comparison | M6 («iPhone» en minúscula: es la grafía de la marca), M11 | Consulta en Breakout |
| iPhone Duo | iPhone Duo vs Fold 8: Which One Is Bigger? | iphone duo vs fold 8 | M6, M11 | Sugerencia en Filipinas e India |
| El universo | Size Comparison of the Universe in 40 Seconds | size comparison of the universe | ninguno | Primera sugerencia en los tres países |
| El universo | How Big Is the Universe? A Size Comparison | how big is the universe | M6 («A» iría en minúscula) | Une la pregunta de la tanda 01 con la forma |
| IA y agua | How Much Water Does One AI Question Use? | how much water does | ninguno | Lleva la pregunta a una cifra por consulta |
| IA y agua | How Does AI Use Water? The Real Numbers | how does ai use water | M6 («The» iría en minúscula) | Sugerencia exacta |

Cómo evaluarlos:

1. **Que el video cumpla el título.** «We Measured It», «We Counted» y «in 40 Seconds» prometen algo concreto: solo
   valen si el guion lo hace.
2. **Que el hecho exista.** El tamaño del mapa y la lista de animales necesitan fuente (el juego, o dos mediciones
   independientes). La cifra de agua por consulta varía según quién mida: si no hay una fuente primaria, se usa el
   segundo título.
3. **Uno por Short, y se mide.** Con la misma forma se puede probar dos títulos en dos Shorts de subnichos distintos y
   comparar «se quedó a mirar» y vistas desde búsqueda.

## 6. Qué falta y quién lo consigue

| Falta | Quién |
|---|---|
| Fuente oficial de la salida de GTA 6 y de su fecha | Quien compruebe hechos; el Motor solo lo vio en los resultados de YouTube |
| Revisar el calendario de diciembre con ese dato (hay piezas de GTA 6 pensadas para antes del lanzamiento) | Generador de prompts y el dueño |
| Hechos de cada título | Quien compruebe hechos para el Generador |
| Contraste en Filipinas e India (solo se leyó EE. UU.) y separado para Shorts | Motor, en el siguiente barrido |

## 7. Anexo: lecturas de YouTube (EE. UU., inglés, «este mes», por vistas)

- **gta 6 map size comparison:** Full MAP GUIDE (Watch Before You Play) 6,69 M, 3 sem · Does GTA 6 Live Up to the Hype
  5,32 M, 2 sem · How BIG Is the GTA 6 Map? I Flew Across It in a Helicopter! 2,57 M, 2 sem · GTA VI vs GTA V Physics
  and Details Comparison 2,01 M, 2 sem · How Long Does It Take To Drive Across Leonida In GTA 6? 1,07 M, 13 días.
- **gta 6 animals:** Do GTA 6 NPCs Actually Have Lives? 7,03 M · 50 INSANE Details In GTA 6 4,96 M · GTA 6 Deep Sea
  Fishing Is Absolutely INSANE! 2,98 M (todos de 2 sem). Ninguno con «animals» en el título.
- **is gta 6 coming to pc:** solo partidas generales (86,97 M; 72,26 M; 41,12 M); ninguno sobre PC.
- **iphone duo:** The iPhone Duo's Bizarre Comeback 6,66 M, 9 días · Almost literally EVERYONE is wrong about the iPhone
  Duo 4,10 M, 3 sem · iPad Mini 8 … iPhone Duo Comparison 1,48 M, 3 sem.
- **size comparison universe:** Cutting the Universe in Half Until the Planck Length 5,72 M, 9 días · Realistic Size
  Comparison 1,45 M, 3 sem.
- **how does ai use water:** The Truth About How Data Centers Use Water And Power 2,58 M, 4 sem · What AI Data Centers
  Really Do With All That Water 0,23 M, 13 días.
- **chatgpt vs gemini:** un resultado, 0,86 M, 11 días.
- **why do cats purr:** 34 mil, 22 mil, 15 mil, 11 mil; canales para niños.
- **how do they build dams:** un resultado, 38 mil.
