# Atípicos de los canales de referencia — qué videos saltaron y qué se puede decir sin verlos

- **Fecha de lectura de todas las cifras:** 2026-12-06 (primera pasada de listas cerrada a las 18:26, hora del PC; el resto, el mismo día después; páginas públicas de YouTube, sin sesión y sin llave de API).
- **Pedido del dueño (textual):** «si un video en promedio tiene 15,000 likes, pero hay un video que saltó a 25,000, a
  50,000 likes o más, deberíamos hacerle ingeniería inversa para tratar de entender las emociones que se provocaron en
  ese video».
- **Alcance de este archivo:** encontrar y describir los videos atípicos. **No se vio ni se descargó ningún video, ningún
  audio, ninguna miniatura y ninguna transcripción.** Todo lo que se dice de un video sale de su título, sus cifras
  públicas, su duración, su fecha y de qué hablan sus comentarios destacados. Toda emoción atribuida es **[hipótesis del
  equipo]** hasta que alguien vea el video fotograma a fotograma (eso requiere descargarlo y lo decide el dueño).
- **Sellos:** los de `manual/14_efectos_y_emocion.md`. Las cifras son lecturas; las emociones, hipótesis.

---

## 0. Resumen de una pantalla

1. **El salto existe en todos los canales y es mucho mayor que el del ejemplo del dueño.** Con corte de 3× la mediana,
   los 12 canales tienen atípicos; los más grandes multiplican la mediana de su canal por decenas o por cientos
   (PIERCE. ≈ 937×, Alex Evett ≈ 808×, Global Data ≈ 252×, StickFigure Explains ≈ 151×).
2. **El tema del piloto es, él mismo, un atípico histórico del género.** «Universe Size Comparison 3D» (Alex Evett,
   162.496.509 vistas) y «Universe Size Comparison | 3d Animation Comparison | Stars Real Scale Comparison» (Global Data,
   50.083.845) son el video más visto de sus canales; y la versión reciente «The Real Scale of the Universe: 3D Size
   Comparison (2026)» (Global Data, 3.826.687 en 11 meses) vale 22,1× la mediana de los videos recientes de ese canal.
3. **En pelea de muñecos de palitos, el atípico es un «versus» de dos arquetipos que la gente ya discute** («STRENGTH VS
   SPEED», dos veces en PIERCE. y otra vez republicado en Hyun's Dojo; «2 Gods vs 3000 Stickmen!»). Los comentarios
   destacados de esos videos discuten quién debería ganar.
4. **Los «me gusta» suben con el salto, pero menos que las vistas.** En 17 de los 24 videos largos con dato, la relación
   me gusta / vistas del atípico es igual o menor que la de un video normal del mismo canal: el atípico llega a gente que
   no es seguidora. Donde la relación sube es en contenido que toca algo personal (Sticko Explains: ≈ 5,7 % frente a
   ≈ 2,3 %).
5. **Lo que falta para la «curva de emociones»:** ver los videos. La sección 7 da los 5 que conviene revisar primero.

---

## 1. Método

**Canales (12).** Los tres del dueño (`estudios/2026-11-26_referencias_de_pelea_estudio_de_keter.md`): PIERCE., Hyun's
Dojo Community y Alan Becker. Seis de comparación de tamaños y escala, hallados con la búsqueda de YouTube («universe size
comparison», «size comparison 3d», leídas el 2026-12-06): Global Data, Alex Evett, MetaBallStudios, RED SIDE, Reigarw
Comparisons y Kurzgesagt. Tres de explicación con muñecos de palitos (búsquedas «stickman explains» y «stick figure
explained facts animation»): The Paint Explainer, StickFigure Explains y Sticko Explains. Todos se abrieron; el candidato
«Harry Evett» **no abrió** (`https://www.youtube.com/@HarryEvett/videos` devolvió 404): el video «Universe Size Comparison
3D» aparece hoy bajo el canal «Alex Evett» (`@AlexEvett55`), que es el que se midió.

**Lectura.** Script propio en el scratchpad (fuera del repositorio), con la técnica de `herramientas/barrido.py`: `urllib`,
un User-Agent genérico, `ytInitialData` de `https://www.youtube.com/<canal>/videos` y `/shorts` con `hl=en&gl=US`. Por
canal: la vista «Latest» (primera página y hasta dos continuaciones: hasta 90 videos; en Shorts solo la primera página,
≈ 48) y la vista «Popular» (primera página, 30 videos o 48 Shorts). Las continuaciones y «Popular» se piden a la misma
dirección interna que usa la página (`/youtubei/v1/browse`) con el testigo de continuación que trae la propia página; no
lleva llave ni sesión. Pausa de 2 s entre peticiones. Ninguna petición lleva datos del dueño ni del canal propio.

**Cifras.** Las listas dan vistas redondeadas («14K», «1.1M») y antigüedad en texto («3 weeks ago», «2y ago»): todas las
medianas llevan «≈». Para los atípicos elegidos se abrió además la página del video
(`https://www.youtube.com/watch?v=<id>`), que da vistas exactas, fecha de publicación, duración en segundos y «me gusta».

**Medida.** Por canal y pestaña: mediana de vistas de la muestra «Latest» (sin duplicados y sin los videos «solo para
miembros», que no muestran vistas) y, para cada video, su múltiplo sobre esa mediana. **Atípico = 3× la mediana o más.
Es una hipótesis de corte**, no una norma: sale de la proporción del ejemplo del dueño (de 15.000 a 50.000 es ≈ 3,3×) y
habrá que revisarla cuando haya datos propios.

**Sesgo de antigüedad, antes de leer las tablas.** Un video viejo lleva años acumulando vistas. Por eso hay dos medianas:
la **total** (toda la muestra «Latest») y la de **recientes** (solo los publicados hace menos de 12 meses, cuando hay al
menos 5). Tres avisos concretos:

- La muestra «Latest» no abarca lo mismo en cada canal: en Hyun's Dojo Community y en Sticko Explains 90 videos son 8 o 9
  meses; en Reigarw Comparisons son ≈ 10 años. La columna «Alcance» lo dice.
- Los videos que solo aparecen en «Popular» (marcados en la tabla) son los de mayor sesgo: suelen ser viejos y se
  comparan contra una mediana más joven. En Hyun's Dojo Community, por ejemplo, «Popular» trae videos de hace 10 y 11 años
  con ≈ 76 M y ≈ 34 M de vistas frente a una mediana reciente de ≈ 14.000; ese múltiplo no mide un salto, mide otra época
  del canal, y no se incluyó.
- En los Shorts la lista **no da antigüedad**: no se pudo separar recientes de viejos.

**«Me gusta» de comparación.** El dueño habla de «me gusta», y la lista de un canal no los muestra. Para tener una base
mínima se abrieron dos videos normales por canal (los dos más cercanos a la mediana) y se leyó su cifra. Es n = 2 por
canal: sirve para ver el orden de magnitud, no para afirmar un promedio.

---

## 2. Tabla por canal (leída el 2026-12-06)

### 2.1 Videos largos

| Canal | Suscriptores (página) | Videos: n | Alcance de la muestra | Mediana de vistas (total) | Recientes < 12 m: n | Mediana recientes | Duración mediana | Atípicos ≥ 3× (total / recientes) | «Popular» leída |
|---|---|---|---|---|---|---|---|---|---|
| [Alan Becker](https://www.youtube.com/@alanbecker/videos) | sin dato | 85 | ≈ 8 años | ≈ 37.000.000 | 7 | ≈ 23.000.000 | 10:37 | 14 / 0 | sí (30) |
| [Hyun's Dojo Community](https://www.youtube.com/@hyunsdojo/videos) | sin dato | 90 | 8 meses | ≈ 14.000 | 90 | ≈ 14.000 | 3:34 | 16 / 16 | sí (30) |
| [PIERCE.](https://www.youtube.com/@peirceanimations6596/videos) | 48.1K | 90 | ≈ 4 años | ≈ 4.350 | 1 | sin dato (n < 5) | 0:17 | 19 / sin dato | sí (30) |
| [Global Data](https://www.youtube.com/@globaldata1/videos) | 804K | 90 | ≈ 2 años | ≈ 199.000 | 20 | ≈ 173.000 | 8:05 | 28 / 7 | sí (30) |
| [Alex Evett](https://www.youtube.com/@AlexEvett55/videos) | 732K | 59 | ≈ 9 años | ≈ 201.000 | 1 | sin dato (n < 5) | 5:36 | 18 / sin dato | sí (30) |
| [MetaBallStudios](https://www.youtube.com/@MetaBallStudios/videos) | 1.98M | 75 | ≈ 5 años | ≈ 1.100.000 | 9 | ≈ 428.000 | 5:40 | 18 / 2 | sí (29) |
| [RED SIDE](https://www.youtube.com/@REDSIDEofficial/videos) | 1.02M | 90 | ≈ 6 años | ≈ 399.000 | 15 | ≈ 362.000 | 5:55 | 30 / 6 | sí (30) |
| [Reigarw Comparisons](https://www.youtube.com/@reigarw/videos) | sin dato | 90 | ≈ 10 años | ≈ 4.150.000 | 0 | sin dato (n < 5) | 3:55 | 16 / sin dato | sí (30) |
| [Kurzgesagt](https://www.youtube.com/@kurzgesagt/videos) | 25.9M | 90 | ≈ 3 años | ≈ 8.850.000 | 20 | ≈ 6.800.000 | 11:54 | 0 / 2 | sí (30) |
| [The Paint Explainer](https://www.youtube.com/@ThePaintExplainer/videos) | 2.02M | 90 | ≈ 1 año | ≈ 832.500 | 48 | ≈ 628.000 | 13:53 | 15 / 10 | sí (30) |
| [StickFigure Explains](https://www.youtube.com/@StickFigure_Explains/videos) | 116K | 19 | ≈ 2 años | ≈ 34.000 | 2 | sin dato (n < 5) | 7:15 | 4 / sin dato | sí (19) |
| [Sticko Explains](https://www.youtube.com/@StickoExplains/videos) | 134K | 90 | 9 meses | ≈ 9.100 | 90 | ≈ 9.100 | 12:26 | 15 / 15 | sí (30) |

Lectura de la tabla:

- **La mediana reciente es más baja que la total en los seis canales donde se pudo calcular por separado** (en Hyun's
  Dojo y Sticko coinciden porque toda la muestra es reciente). Es el sesgo de antigüedad a la vista: en MetaBallStudios,
  ≈ 428.000 frente a ≈ 1.100.000.
- **Kurzgesagt no tiene ningún atípico con la mediana total** y solo 2 con la reciente: es un canal de piso alto y poca
  dispersión. En el otro extremo, RED SIDE y Global Data tienen ≈ un tercio de la muestra por encima de 3×: su
  distribución es muy desigual y la mediana describe mal «un video típico».
- **Alan Becker no tiene atípicos entre sus 7 videos recientes**: sus saltos son históricos.

### 2.2 Shorts

| Canal | Shorts: n | Mediana de vistas | Atípicos ≥ 3× | «Popular» de Shorts leída |
|---|---|---|---|---|
| [Alan Becker](https://www.youtube.com/@alanbecker/shorts) | 47 | ≈ 17.000.000 | 2 | sí (48) |
| [Hyun's Dojo Community](https://www.youtube.com/@hyunsdojo/shorts) | 48 | ≈ 25.500 | 5 | sí (48) |
| [PIERCE.](https://www.youtube.com/@peirceanimations6596/shorts) | 11 | ≈ 9.700 | 1 | sí (11) |
| [Global Data](https://www.youtube.com/@globaldata1/shorts) | 8 | ≈ 93.000 (n < 10: solo orientativa) | 0 | no: la página no trajo el botón |
| [Alex Evett](https://www.youtube.com/@AlexEvett55/shorts) | 3 | ≈ 153.000 (n < 10: solo orientativa) | 1 | no: la página no trajo el botón |
| [MetaBallStudios](https://www.youtube.com/@MetaBallStudios/shorts) | 4 | ≈ 43.500 (n < 10: solo orientativa) | 1 | no: la página no trajo el botón |
| RED SIDE | — | — | — | el canal no tiene pestaña Shorts |
| Reigarw Comparisons | — | — | — | el canal no tiene pestaña Shorts |
| [Kurzgesagt](https://www.youtube.com/@kurzgesagt/shorts) | 48 | ≈ 1.300.000 | 4 | sí (48) |
| The Paint Explainer | — | — | — | el canal no tiene pestaña Shorts |
| StickFigure Explains | — | — | — | el canal no tiene pestaña Shorts |
| [Sticko Explains](https://www.youtube.com/@StickoExplains/shorts) | 3 | ≈ 1.700 (n < 10: solo orientativa) | 1 | no: la página no trajo el botón |

### 2.3 «Me gusta» de dos videos normales por canal (base de comparación, n = 2)

| Canal | Video normal (cerca de la mediana) | Vistas | Me gusta | Me gusta / vistas |
|---|---|---|---|---|
| Alan Becker | [Lush Caves - Animation vs. Minecraft Shorts Ep 24](https://www.youtube.com/watch?v=yPCSUE0-4qI) | 37.592.686 | 672.710 | ≈ 1,8 % |
| Alan Becker | [Hardcore Manhunt - Animation vs. Minecraft Shorts Ep 37](https://www.youtube.com/watch?v=iSFDlT43bxw) | 38.928.151 | 431.559 | ≈ 1,1 % |
| Hyun's Dojo Community | [EYES FOR EYES (by Questline)](https://www.youtube.com/watch?v=CQqQfjvAC2E) | 14.752 | 417 | ≈ 2,8 % |
| Hyun's Dojo Community | [Flesh and Blood · dojo duel · animated by: Valtrixity](https://www.youtube.com/watch?v=sRDyL66JpSw) | 14.477 | 378 | ≈ 2,6 % |
| PIERCE. | [👀 · StickNodes ·](https://www.youtube.com/watch?v=SAOxpuUIfkQ) | 4.285 | 134 | ≈ 3,1 % |
| PIERCE. | [POWER STANCE · StickNodes ·](https://www.youtube.com/watch?v=W0yLHc-cd2E) | 4.527 | 144 | ≈ 3,2 % |
| Global Data | [Legendary Sea Monsters Size Comparison 2025 · 3d Animation comparison 2025](https://www.youtube.com/watch?v=ZEzb_UxHbUM) | 198.590 | 1.375 | ≈ 0,7 % |
| Global Data | [TALLEST People from Different Countries Height Comparison 3d](https://www.youtube.com/watch?v=DeRS0Gr6f9M) | 200.572 | 1.508 | ≈ 0,8 % |
| Alex Evett | [Rocket Size Comparison](https://www.youtube.com/watch?v=HHnor0pns2o) | 201.618 | 2.615 | ≈ 1,3 % |
| Alex Evett | [Mass Comparison · How Heavy is the Universe?](https://www.youtube.com/watch?v=0manL_rdAkk) | 190.931 | 1.943 | ≈ 1,0 % |
| MetaBallStudios | [MICRO-WORLD on a Human Scale 🔬 🦠 (3D Animation)](https://www.youtube.com/watch?v=k0l1kLt917A) | 1.196.135 | 23.483 | ≈ 2,0 % |
| MetaBallStudios | [These SIZES will BLOW your MIND 👽😱 (3D without AI)](https://www.youtube.com/watch?v=ih_CBXSbn-M) | 1.238.629 | 17.158 | ≈ 1,4 % |
| RED SIDE | [🌋 Most Powerful VOLCANIC ERUPTIONS Ever 🌋💥 Size Comparison](https://www.youtube.com/watch?v=h249QuthV7Y) | 362.862 | 5.659 | ≈ 1,6 % |
| RED SIDE | [ANIMALS into a MEATBALL · Volume Comparison 3D](https://www.youtube.com/watch?v=Eyb0ztwyNPY) | 362.109 | 5.118 | ≈ 1,4 % |
| Reigarw Comparisons | [Dinosaur Size Comparison 3D](https://www.youtube.com/watch?v=YeCGYIoqUQM) | 4.210.603 | 31.025 | ≈ 0,7 % |
| Reigarw Comparisons | [Ship Size Comparison 3D](https://www.youtube.com/watch?v=DN1F5RSIsqE) | 4.173.186 | 38.158 | ≈ 0,9 % |
| Kurzgesagt | [Why Earth Sucks Compared to the Planet Hestia](https://www.youtube.com/watch?v=8qQW4LTWgtc) | 8.955.622 | 214.899 | ≈ 2,4 % |
| Kurzgesagt | [This Is the Scariest Place in The Universe](https://www.youtube.com/watch?v=yDAAlojz8NU) | 8.881.666 | 277.174 | ≈ 3,1 % |
| The Paint Explainer | [Criminals Who Accidentally Picked the Worst Possible Victims](https://www.youtube.com/watch?v=RZtCvhmWG6o) | 818.948 | 14.293 | ≈ 1,7 % |
| The Paint Explainer | [What If We Replaced Our Sun With Other Suns?](https://www.youtube.com/watch?v=rh9VEV-YMqQ) | 847.138 | 8.433 | ≈ 1,0 % |
| StickFigure Explains | [how to actually STOP Doomscrolling in 15 mins (explained by a stickfigure)](https://www.youtube.com/watch?v=fOUf00UhYUA) | 34.969 | 1.496 | ≈ 4,3 % |
| StickFigure Explains | [How to actually lose weight](https://www.youtube.com/watch?v=G9OPye9xS1U) | 34.876 | 1.955 | ≈ 5,6 % |
| Sticko Explains | [Your Kid Keeps Asking For Things. That's The Good News.](https://www.youtube.com/watch?v=Ohgl28QJffA) | 9.260 | 146 | ≈ 1,6 % |
| Sticko Explains | [Your Teen Left One Door Open. It's A Test.](https://www.youtube.com/watch?v=Uh5ckOlh1FY) | 9.059 | 279 | ≈ 3,1 % |

---

## 3. Tabla de atípicos (25 principales + 3 de apoyo; leídos el 2026-12-06)

Las filas 1 a 25 son los 2 o 3 atípicos principales de cada canal. Las filas 26 a 28 se leyeron también y quedan como
apoyo. «Frente a un video normal» compara con la media de los dos videos de la tabla 2.3.

| # | Canal | Título exacto | Tipo y duración | Publicado | Vistas | Múltiplo sobre la mediana total | Múltiplo sobre recientes | Me gusta | Me gusta / vistas | Frente a un video normal del canal | Comentarios | Fuera de la muestra «Latest» |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Alan Becker | [Cave Spider Roller Coaster - Animation vs. Minecraft Shorts Ep. 14](https://www.youtube.com/watch?v=pCBP4M08ndE) | Video · 7:35 | 2019-09-21 | 547.536.114 | 14,8× (mediana ≈ 37.000.000) | no aplica (> 12 m) | 3.065.603 | ≈ 0,6 % | 6× los me gusta; ratio 0,6 % frente a ≈ 1,4 % | sin dato | no |
| 2 | Alan Becker | [Animation vs. Math](https://www.youtube.com/watch?v=B1J6Ou4q8vE) | Video · 14:02 | 2023-06-24 | 177.651.133 | 4,8× (mediana ≈ 37.000.000) | no aplica (> 12 m) | 1.626.763 | ≈ 0,9 % | 3× los me gusta; ratio 0,9 % frente a ≈ 1,4 % | 67.496 | no |
| 3 | Alan Becker | [Ricochet - An Actual Short](https://www.youtube.com/watch?v=iBzLtNUspY0) | Short · 0:40 | 2023-08-19 | 94.423.429 | 5,6× (mediana ≈ 17.000.000) | no aplica (> 12 m) | 4.150.291 | ≈ 4,4 % | sin dato (no se leyó un Short normal) | 14.328 | sí (viene de «Popular») |
| 4 | Hyun's Dojo Community | [STRENGTH VS SPEED: ROUND 2 (by Peirce Animations)](https://www.youtube.com/watch?v=iI3QOxAnOEE) | Video · 4:25 | 2026-06-05 | 1.010.751 | 72,2× (mediana ≈ 14.000) | 72,2× | 23.743 | ≈ 2,3 % | 60× los me gusta; ratio 2,3 % frente a ≈ 2,7 % | 1.868 | no |
| 5 | Hyun's Dojo Community | [2 Gods vs 3000 Stickmen! (by BuuBARI)](https://www.youtube.com/watch?v=5fKMJ38rV7A) | Video · 1:25 | 2026-10-07 | 998.351 | 71,3× (mediana ≈ 14.000) | 71,3× | 16.022 | ≈ 1,6 % | 40× los me gusta; ratio 1,6 % frente a ≈ 2,7 % | 473 | no |
| 6 | Hyun's Dojo Community | [How to animate SPEED](https://www.youtube.com/watch?v=lNaOY1yJLUg) | Short · 0:57 | 2024-10-16 | 2.260.351 | 88,6× (mediana ≈ 25.500) | no aplica (> 12 m) | 174.770 | ≈ 7,7 % | sin dato (no se leyó un Short normal) | 449 | no |
| 7 | PIERCE. | [STRENGTH VS SPEED · StickNodes ·](https://www.youtube.com/watch?v=cDoo53YgQhY) | Video · 0:21 | 2023-10-07 | 4.074.769 | 936,7× (mediana ≈ 4.350) | no aplica (> 12 m) | 78.154 | ≈ 1,9 % | 562× los me gusta; ratio 1,9 % frente a ≈ 3,2 % | 4.747 | no |
| 8 | PIERCE. | [STRENGTH VS SPEED: ROUND 2 · StickNodes](https://www.youtube.com/watch?v=AmUVnNezogc) | Video · 4:43 | 2025-11-12 | 1.931.103 | 443,9× (mediana ≈ 4.350) | no aplica (> 12 m) | 49.826 | ≈ 2,6 % | 358× los me gusta; ratio 2,6 % frente a ≈ 3,2 % | 4.056 | no |
| 9 | Global Data | [The Real Scale of the Universe: 3D Size Comparison (2026)](https://www.youtube.com/watch?v=fiKQp07faSg) | Video · 8:14 | 2026-01-02 | 3.826.687 | 19,2× (mediana ≈ 199.000) | 22,1× | 30.625 | ≈ 0,8 % | 21× los me gusta; ratio 0,8 % frente a ≈ 0,7 % | 2.126 | no |
| 10 | Global Data | [Usain Bolt vs Cheetah · 3D Speed Comparison](https://www.youtube.com/watch?v=noQOCE6B9v8) | Video · 1:20 | 2025-03-19 | 13.384.207 | 67,3× (mediana ≈ 199.000) | no aplica (> 12 m) | 35.818 | ≈ 0,3 % | 25× los me gusta; ratio 0,3 % frente a ≈ 0,7 % | 798 | no |
| 11 | Global Data | [Universe Size Comparison · 3d Animation Comparison · Stars Real Scale Comparison](https://www.youtube.com/watch?v=5zlcWdTs2-s) | Video · 4:28 | 2022-10-19 | 50.083.845 | 251,7× (mediana ≈ 199.000) | no aplica (> 12 m) | 384.336 | ≈ 0,8 % | 267× los me gusta; ratio 0,8 % frente a ≈ 0,7 % | 15.031 | sí (viene de «Popular») |
| 12 | Alex Evett | [Universe Size Comparison 3D](https://www.youtube.com/watch?v=i93Z7zljQ7I) | Video · 5:08 | 2017-11-10 | 162.496.509 | 808,4× (mediana ≈ 201.000) | no aplica (> 12 m) | 2.322.034 | ≈ 1,4 % | 1019× los me gusta; ratio 1,4 % frente a ≈ 1,2 % | 164.874 | no |
| 13 | MetaBallStudios | [🌙 MOON IMPACT ► First person view](https://www.youtube.com/watch?v=NN_mGhLEg5c) | Video · 5:33 | 2023-12-28 | 32.138.488 | 29,2× (mediana ≈ 1.100.000) | no aplica (> 12 m) | 193.255 | ≈ 0,6 % | 10× los me gusta; ratio 0,6 % frente a ≈ 1,7 % | 10.027 | no |
| 14 | MetaBallStudios | [🌊 The biggest TSUNAMIS in History 🌊 3D Comparison](https://www.youtube.com/watch?v=23svmUzGXI4) | Video · 5:25 | 2024-04-04 | 29.520.322 | 26,8× (mediana ≈ 1.100.000) | no aplica (> 12 m) | 105.857 | ≈ 0,4 % | 5× los me gusta; ratio 0,4 % frente a ≈ 1,7 % | 2.819 | no |
| 15 | MetaBallStudios | [This is the actual SIZE of the BUILDING from FICTION! 😱🤯(3D Comparison)](https://www.youtube.com/watch?v=B3xW1w1hfH0) | Video · 7:24 | 2026-01-30 | 1.867.188 | 1,7× (mediana ≈ 1.100.000) | 4,4× | 27.832 | ≈ 1,5 % | 1× los me gusta; ratio 1,5 % frente a ≈ 1,7 % | 1.824 | no |
| 16 | RED SIDE | [🏁 Fastest Running Cartoon Characters Ever! 💨🏃3D Comparison](https://www.youtube.com/watch?v=3wVvwd4oI1Y) | Video · 11:50 | 2026-08-14 | 20.892.092 | 52,4× (mediana ≈ 399.000) | 57,7× | 216.396 | ≈ 1,0 % | 40× los me gusta; ratio 1,0 % frente a ≈ 1,5 % | 18.170 | no |
| 17 | Reigarw Comparisons | [Sea Monsters Size Comparison](https://www.youtube.com/watch?v=5mnb4PppvmE) | Video · 3:38 | 2018-11-02 | 53.364.216 | 12,9× (mediana ≈ 4.150.000) | no aplica (> 12 m) | 418.713 | ≈ 0,8 % | 12× los me gusta; ratio 0,8 % frente a ≈ 0,8 % | 24.231 | no |
| 18 | Reigarw Comparisons | [Beyond Infinity Number Comparison](https://www.youtube.com/watch?v=RJS3Z2DYEO4) | Video · 7:00 | 2020-06-07 | 41.166.246 | 9,9× (mediana ≈ 4.150.000) | no aplica (> 12 m) | 488.324 | ≈ 1,2 % | 14× los me gusta; ratio 1,2 % frente a ≈ 0,8 % | 39.742 | no |
| 19 | Kurzgesagt | [AI Just Crossed the Terrifying Line - Now What?](https://www.youtube.com/watch?v=ujkD4SxPKOI) | Video · 21:44 | 2026-10-05 | 24.730.822 | 2,8× (mediana ≈ 8.850.000) | 3,6× | 533.668 | ≈ 2,2 % | 2× los me gusta; ratio 2,2 % frente a ≈ 2,8 % | 40.908 | no |
| 20 | Kurzgesagt | [The Largest Star in the Universe – Size Comparison](https://www.youtube.com/watch?v=3mnSDifDSxQ) | Video · 11:59 | 2020-09-22 | 35.874.477 | 4,1× (mediana ≈ 8.850.000) | no aplica (> 12 m) | 783.956 | ≈ 2,2 % | 3× los me gusta; ratio 2,2 % frente a ≈ 2,8 % | 39.976 | sí (viene de «Popular») |
| 21 | Kurzgesagt | [The Deadly Power of a Coin-Sized Black Hole](https://www.youtube.com/watch?v=n2sn4kkkGQM) | Short · 0:56 | 2024-07-04 | ≈ 20.000.000 (lista; la página no dio la cifra exacta) | 15,4× (mediana ≈ 1.300.000) | no aplica (> 12 m) | 928.131 | sin dato | sin dato (no se leyó un Short normal) | sin dato | sí (viene de «Popular») |
| 22 | The Paint Explainer | [The Most Disturbing Scientific Anomalies We Can’t Find An Explanation For (Pt. 2)](https://www.youtube.com/watch?v=cnZT9QMiJx4) | Video · 15:32 | 2026-04-15 | 5.120.912 | 6,2× (mediana ≈ 832.500) | 8,2× | 100.769 | ≈ 2,0 % | 9× los me gusta; ratio 2,0 % frente a ≈ 1,4 % | 4.617 | no |
| 23 | The Paint Explainer | [What Dying on Every Planet Would Be Like](https://www.youtube.com/watch?v=n9HAAFBT3AA) | Video · 8:15 | 2025-01-31 | 13.279.868 | 16,0× (mediana ≈ 832.500) | no aplica (> 12 m) | 161.058 | ≈ 1,2 % | 14× los me gusta; ratio 1,2 % frente a ≈ 1,4 % | 7.615 | sí (viene de «Popular») |
| 24 | StickFigure Explains | [how to actually quit any addiction in 9 minutes (explained by a stick figure)](https://www.youtube.com/watch?v=Yh_7y2PYH1o) | Video · 9:11 | 2024-07-07 | 5.125.347 | 150,7× (mediana ≈ 34.000) | no aplica (> 12 m) | 230.489 | ≈ 4,5 % | 134× los me gusta; ratio 4,5 % frente a ≈ 4,9 % | 8.655 | no |
| 25 | Sticko Explains | [This Is How Kids Learn They’re Only Tolerated](https://www.youtube.com/watch?v=0cHtmGwagFo) | Video · 13:30 | 2026-02-24 | 769.195 | 84,5× (mediana ≈ 9.100) | 84,5× | 43.664 | ≈ 5,7 % | 205× los me gusta; ratio 5,7 % frente a ≈ 2,3 % | 4.718 | no |
| 26 | RED SIDE | [☢️ Most DESTRUCTIVE EXPLOSIONS Ever 💥💣 Size COMPARISON](https://www.youtube.com/watch?v=AdsndH6rWms) | Video · 12:33 | 2026-04-23 | 4.738.295 | 11,9× (mediana ≈ 399.000) | 13,1× | 38.682 | ≈ 0,8 % | 7× los me gusta; ratio 0,8 % frente a ≈ 1,5 % | 1.257 | no |
| 27 | Alex Evett | [The Size of Space in 60 Seconds](https://www.youtube.com/watch?v=AEzkLAWd_YI) | Short · 0:59 | 2021-12-28 | 4.099.783 | 26,8× (mediana ≈ 153.000) | no aplica (> 12 m) | 190.904 | ≈ 4,7 % | sin dato (no se leyó un Short normal) | 5.898 | no |
| 28 | Sticko Explains | [Why Teens Stop Trusting Their Parents (Without Saying a Word)](https://www.youtube.com/watch?v=FBEyvIpgfo8) | Video · 12:07 | 2025-09-03 | 1.661.400 | 182,6× (mediana ≈ 9.100) | no aplica (> 12 m) | 76.381 | ≈ 4,6 % | 359× los me gusta; ratio 4,6 % frente a ≈ 2,3 % | 7.998 | sí (viene de «Popular») |

**Transcripción automática: sin dato en todos.** La página dice si el video tiene pista de subtítulos (20 de los 28
anuncian alguna pista; 18, una automática), pero el texto de la pista no se pidió: es una descarga aparte y no formaba parte
de lo autorizado. **Miniaturas: sin dato**: no se abrió ninguna imagen, así que lo que sigue sale del título.

---

## 4. Qué se puede decir de cada atípico sin verlo

Para cada uno: **fórmula** del título, **promesa**, **emoción que vende el título [hipótesis del equipo]**, **en qué se
diferencia** de los videos normales del canal y **de qué hablan los comentarios destacados** (los 5 primeros que muestra
la página, resumidos; no se transcriben). «Normal» se refiere a los títulos cercanos a la mediana de la muestra.

### Alan Becker (normal: episodios numerados de «Animation vs. Minecraft Shorts» y «Animator vs. Animation», ≈ 10 min)

1. **Cave Spider Roller Coaster - Animation vs. Minecraft Shorts Ep. 14.** Fórmula: objeto concreto + nombre de serie y
   número de episodio. Promesa: un paseo en montaña rusa dentro de un juego conocido. Emoción: vértigo y diversión de
   parque, con la criatura que da miedo en el juego [hipótesis]. Diferencia: mismo formato y algo más corto que la mediana
   (7:35 frente a 10:37); cambia el tema: un recorrido, no un conflicto. Comentarios: sin dato (la página no trajo la
   sección).
2. **Animation vs. Math.** Fórmula: «X vs. Y» donde Y es una materia escolar. Promesa: un muñeco de palitos se enfrenta a
   las matemáticas. Emoción: curiosidad por lo improbable y, después, deleite de entender [hipótesis]. Diferencia: el
   rival deja de ser un juego o un programa y pasa a ser un saber abstracto; es acción **con** información. Su hermano
   «Animation vs. Geometry» está en la mediana del canal (≈ 34 M), así que el salto no lo da solo la fórmula. Comentarios:
   que con clases así las matemáticas serían la materia favorita; que el formato serviría para enseñar a niños; elogio
   breve; el autor atribuye el contenido matemático a su animador principal.
3. **Ricochet - An Actual Short** (Short). Fórmula: una sola palabra que nombra una mecánica física + marca de serie.
   Promesa: un rebote que se sale de control. Emoción: sorpresa en cadena y risa [hipótesis]. Diferencia: igual formato
   que los demás «An Actual Short»; destaca uno construido sobre una sola regla física fácil de seguir. Comentarios: un
   chiste de clase de física, elogio de detalles pequeños que premian volver a mirarlo, y una observación de que el
   recorrido respeta el cambio de día y noche.

### Hyun's Dojo Community (normal: duelos y colaboraciones con nombres propios de la comunidad, ≈ 3:34, ≈ 14.000 vistas)

4. **STRENGTH VS SPEED: ROUND 2 (by Peirce Animations).** Fórmula: «ATRIBUTO VS ATRIBUTO» en mayúsculas + «ROUND 2».
   Promesa: la revancha de una pelea entre fuerza y velocidad. Emoción: tomar partido y esperar el desenlace
   [hipótesis]. Diferencia: los videos normales del canal enfrentan a personajes con nombre propio que solo conoce la
   comunidad; este enfrenta dos ideas que cualquiera entiende. Comentarios: lo comparan con una pareja de personajes de
   videojuego famosa por lo mismo; celebran que el fuerte no sea lento ni el veloz débil; discuten cómo podría ganar cada
   uno.
5. **2 Gods vs 3000 Stickmen! (by BuuBARI).** Fórmula: «número pequeño vs número enorme» + signo de admiración. Promesa:
   una desproporción resuelta a golpes. Emoción: asombro por la escala y gusto por el exceso [hipótesis]. Diferencia: es
   corto (1:25 frente a 3:34) y su título no necesita conocer a nadie. Comentarios: esperaban que durara mucho más;
   bromas sobre los que caen; el autor del sonido cuenta que disfrutó hacerlo.
6. **How to animate SPEED** (Short). Fórmula: «How to» + una palabra en mayúsculas. Promesa: aprender un truco de oficio
   en menos de un minuto. Emoción: curiosidad práctica y satisfacción de «ahora lo veo» [hipótesis]. Diferencia: enseña en
   vez de mostrar una pelea; los tres Shorts más vistos de la muestra son consejos de animación. Tiene la relación me
   gusta / vistas más alta de todo lo leído (≈ 7,7 %). Comentarios: ejemplos de otras obras que usan el mismo recurso,
   gente que toma nota aunque no anima, nostalgia por la comunidad y debate técnico sobre anticipación.

### PIERCE. (normal: pruebas y fragmentos de ≈ 17 s con nombres internos, ≈ 4.350 vistas)

7. **STRENGTH VS SPEED | StickNodes |.** Fórmula: «ATRIBUTO VS ATRIBUTO». Promesa: saber cuál de los dos gana. Emoción:
   tensión de una sola incógnita y sorpresa en el desenlace [hipótesis]. Diferencia: dura lo mismo que un video normal
   del canal (0:21); lo único distinto es que el título plantea una pregunta universal en vez de un nombre interno.
   Comentarios: una réplica de una palabra, dos frases tipo máxima sobre precisión y sincronía frente a fuerza y
   velocidad, y una lección de táctica sobre atacar con un patrón: el público sacó una moraleja.
8. **STRENGTH VS SPEED: ROUND 2 | StickNodes.** Fórmula: la misma + «ROUND 2». Promesa: revancha. Emoción: expectativa de
   quien vio la primera y simpatía por los dos [hipótesis]. Diferencia: 4:43 en un canal cuya mediana es 0:17: es una
   pelea completa, no un fragmento. Comentarios: aprecian que cada uno tenga algo del atributo del otro, señalan el
   momento en que uno se frustra, la comparación con los personajes de videojuego y detalles de recuperación.

### Global Data (normal: «<marca o tema> SPEED/Size Comparison 3D», ≈ 8 min, ≈ 199.000 vistas)

9. **The Real Scale of the Universe: 3D Size Comparison (2026).** Fórmula: «The Real…» (promesa de verdad) + el objeto
   más grande posible + año. Promesa: ver por fin el tamaño real de todo. Emoción: asombro con un fondo de vértigo
   [hipótesis]. Diferencia: mismo formato y duración que la mediana (8:14); cambia el tema, del nicho (una marca de autos,
   un anime) al más universal. Comentarios: humor sobre que cada objeto supera al anterior, que estos videos se sienten
   como pequeñas películas de miedo, la broma del camarógrafo y alguien que pasó del entusiasmo a la ansiedad.
10. **Usain Bolt vs Cheetah | 3D Speed Comparison.** Fórmula: «persona famosa vs animal». Promesa: una carrera que no se
    puede ver en la vida real. Emoción: curiosidad por una pregunta que mucha gente ya se hizo [hipótesis]. Diferencia:
    mucho más corto que la mediana (1:20 frente a 8:05) y con dos nombres propios en vez de una lista. La relación me
    gusta / vistas es la más baja de todo lo leído (≈ 0,3 %): se mira y se sigue. Comentarios: admiración por el atleta,
    variantes imaginadas de la carrera y las dos cifras de velocidad.
11. **Universe Size Comparison | 3d Animation Comparison | Stars Real Scale Comparison.** Fórmula: palabras de búsqueda
    apiladas. Promesa: la comparación de tamaños del universo. Emoción: asombro y pequeñez [hipótesis]. Diferencia: es el
    tema madre del género en un canal que casi siempre trata nichos; solo aparece en «Popular» (4 años). Comentarios: que
    es absurdo pensar que estamos solos, la broma del camarógrafo, y **dos de cinco dicen que da miedo**.

### Alex Evett (normal: comparaciones de un solo tipo de objeto y videos de refutación, ≈ 5:36, ≈ 201.000 vistas)

12. **Universe Size Comparison 3D.** Fórmula: tres palabras de búsqueda, sin adjetivos. Promesa: todo, de lo más pequeño
    a lo más grande. Emoción: asombro y pequeñez, con miedo [hipótesis]. Diferencia: duración normal (5:08); es el tema
    total frente a comparaciones parciales (cohetes, biomasa). Sus secuelas con año («2018», «3D 2019», «2020») son
    también atípicas en el canal (≈ 9,8 M, ≈ 7,1 M y ≈ 20 M). Comentarios: una broma sobre la pantalla, **«¿a quién más le
    dio un poco de terror?» como comentario con más me gusta**, nostalgia de haberlo visto de niño y la idea de que lo
    que asusta es lo que falta por conocer.

### MetaBallStudios (normal: comparaciones 3D con emojis y una palabra en mayúsculas, ≈ 5:40, ≈ 1.100.000 vistas)

13. **🌙 MOON IMPACT ► First person view.** Fórmula: catástrofe en mayúsculas + «First person view». Promesa: verlo como
    si uno estuviera ahí. Emoción: pavor e indefensión [hipótesis, apoyada por los comentarios]. Diferencia: no es una
    comparación: es una simulación vista desde el suelo. Comentarios: que ninguna película de catástrofes dio tanta
    angustia, sorpresa por el cambio de formato y pedido de más videos en primera persona.
14. **🌊 The biggest TSUNAMIS in History 🌊 3D Comparison.** Fórmula: superlativo + «in History». Promesa: los más
    grandes, ordenados. Emoción: miedo con base real [hipótesis]. Diferencia: mismo formato y duración; el tema es un
    desastre que ocurrió. Comentarios: **dos de cinco son de sobrevivientes** que cuentan su caso, y otro recuerda el
    número de víctimas: el video toca memoria, no solo curiosidad.
15. **This is the actual SIZE of the BUILDING from FICTION! 😱🤯(3D Comparison).** Fórmula: «This is the actual…» + caras
    de asombro. Promesa: el tamaño verdadero de edificios de películas y series. Emoción: sorpresa y reconocimiento de
    mundos queridos [hipótesis]. Diferencia: solo es atípico entre los recientes (4,4×; 1,7× sobre la total): ejemplo de
    por qué hacen falta las dos medianas. Comentarios: bromas de aficionados sobre edificios concretos.

### RED SIDE (normal: «Most … Ever … Size COMPARISON» y «SPEED COMPARISON 3D», ≈ 5:55, ≈ 399.000 vistas)

16. **🏁 Fastest Running Cartoon Characters Ever! 💨🏃3D Comparison.** Fórmula: superlativo + «Ever!» + personajes
    conocidos. Promesa: una carrera entre los dibujos animados de la infancia. Emoción: nostalgia, tomar partido por el
    favorito y risa [hipótesis]. Diferencia: mismo formato de carrera que el canal ya hacía con trenes o aviones; cambia
    quién corre. Es el atípico reciente más fuerte de todo el estudio (57,7× en menos de 4 meses) y el canal lo repitió
    enseguida con monstruos (≈ 2,2 M) y personajes de videojuegos (≈ 1,4 M). Comentarios: bromas de comunidad, y uno que
    justifica con una escena del material original por qué un personaje es tan rápido: el público verifica el dato.

### Reigarw Comparisons (normal: «<tema> Comparison», ≈ 3:55, ≈ 4.150.000 vistas)

17. **Sea Monsters Size Comparison.** Fórmula: criatura temida + «Size Comparison». Promesa: qué tan grandes son.
    Emoción: miedo a lo profundo, con humor [hipótesis]. Diferencia: mismo formato; hermano directo de «Dinosaur Size
    Comparison 3D», que está en la mediana. Comentarios: casi todos sobre la figura humana que camina junto a los
    monstruos sin mirarlos, y el susto cuando uno no lleva la etiqueta «prehistórico».
18. **Beyond Infinity Number Comparison.** Fórmula: una contradicción («más allá del infinito»). Promesa: números más
    grandes de lo que uno cree posible. Emoción: vértigo intelectual [hipótesis]. Diferencia: tema abstracto en un canal
    de cosas tangibles (precios, velocidades); es de los pocos atípicos con relación me gusta / vistas **mayor** que la
    normal del canal (≈ 1,2 % frente a ≈ 0,8 %). Comentarios: bromas con nombres de números gigantes, una «advertencia» en
    tono de juego y una corrección larga de un matemático.

### Kurzgesagt (normal: pregunta o afirmación inquietante sobre ciencia, ≈ 11:54, ≈ 8.850.000 vistas)

19. **AI Just Crossed the Terrifying Line - Now What?.** Fórmula: noticia urgente («Just») + adjetivo de miedo +
    pregunta. Promesa: entender algo que acaba de pasar y qué hacer. Emoción: ansiedad de actualidad [hipótesis].
    Diferencia: tema de noticia, no intemporal, y casi el doble de largo (21:44). Solo es atípico entre recientes (3,6×).
    Comentarios: el canal cuenta que lo hizo en cuatro semanas; el resto es humor de resignación sobre el futuro.
20. **The Largest Star in the Universe – Size Comparison.** Fórmula: superlativo absoluto + «Size Comparison». Promesa:
    conocer el extremo. Emoción: asombro [hipótesis]. Diferencia: es el único del canal que usa en el título la etiqueta
    del género de comparación; solo aparece en «Popular» (6 años). Comentarios: citan chistes del guion y la referencia de
    tamaño cotidiana que usa el video.
21. **The Deadly Power of a Coin-Sized Black Hole** (Short). Fórmula: peligro + objeto cotidiano como medida. Promesa:
    algo diminuto que mata. Emoción: miedo con curiosidad [hipótesis]. Diferencia: une lo cósmico con algo que cabe en la
    mano; los Shorts más vistos del canal repiten el recurso («…in Your Kitchen», «…a Sandwich»). Comentarios y vistas
    exactas: sin dato (la página del Short no los trajo).

### The Paint Explainer (normal: «Every…», «The Worst…», «The Most…», ≈ 13:53, ≈ 832.500 vistas)

22. **The Most Disturbing Scientific Anomalies We Can't Find An Explanation For (Pt. 2).** Fórmula: superlativo + adjetivo
    de inquietud + misterio sin resolver + «Pt. 2». Promesa: cosas reales que la ciencia no explica. Emoción: inquietud
    y curiosidad sin cierre [hipótesis]. Diferencia: mismo formato y duración; la segunda parte (5.120.912) supera a la
    primera (≈ 2,8 M). Comentarios: ideas inquietantes a partir de un caso, humor y desconfianza hacia las explicaciones.
23. **What Dying on Every Planet Would Be Like.** Fórmula: hipotético en segunda persona implícita + «Every». Promesa:
    recorrer todos los planetas por lo que te harían. Emoción: morbo y humor negro [hipótesis]. Diferencia: más corto que
    la mediana (8:15) y une los dos temas fuertes del canal: muerte y espacio. Solo aparece en «Popular» (22 meses).
    Comentarios: chistes sobre un planeta, y el más votado señala el que «faltó»: el público completa la lista.

### StickFigure Explains (normal: «how to actually … in N minutes (explained by a stick figure)», ≈ 7:15, ≈ 34.000 vistas)

24. **how to actually quit any addiction in 9 minutes (explained by a stick figure).** Fórmula: «how to actually» +
    problema personal + tiempo exacto + quién lo explica. Promesa: una salida concreta y breve. Emoción: esperanza y
    alivio de vergüenza (lo explica un muñeco, no un experto) [hipótesis]. Diferencia: ninguna de forma: todos los
    títulos del canal son la misma plantilla; lo que cambia es el problema. Los tres primeros del canal (adicción,
    ordenar la vida, disciplina) son los de dolor más general. Comentarios: **compromisos públicos** de dejar un hábito y
    pedidos de que les recuerden su meta: el video se usa como testigo.

### Sticko Explains (normal: frases dirigidas a padres, «Your Kid…», ≈ 12:26, ≈ 9.100 vistas)

25. **This Is How Kids Learn They're Only Tolerated.** Fórmula: «This Is How…» + una revelación dolorosa. Promesa:
    entender un daño que pasa sin que nadie lo note. Emoción: tristeza y reconocimiento; culpa en los padres [hipótesis].
    Diferencia: mismo formato y duración; los normales le hablan al padre («Your Kid…»), este describe la experiencia
    del hijo. Comentarios: recuerdos de infancia propios, y uno que resume que estos videos sirven como padre y duelen
    como antiguo hijo: **lo mira el público del otro lado**. Su relación me gusta / vistas (≈ 5,7 %) es más del doble de
    la normal del canal.

### De apoyo

26. **☢️ Most DESTRUCTIVE EXPLOSIONS Ever 💥💣 Size COMPARISON** (RED SIDE; 13,1× entre recientes). Superlativo de
    destrucción; mismo formato que sus vecinos de mediana (volcanes, tornados), que no saltaron. Comentarios: datos
    históricos añadidos por el público.
27. **The Size of Space in 60 Seconds** (Alex Evett, Short; la muestra de Shorts es de 3: orientativo). Tema total +
    tiempo exacto. Comentarios: casi todos sobre el objeto cotidiano que el video usa como unidad de medida.
28. **Why Teens Stop Trusting Their Parents (Without Saying a Word)** (Sticko Explains; solo en «Popular», 15 meses).
    Pregunta «Why…» + paréntesis de intriga. Comentarios: adolescentes que dicen estar mirando un video hecho para sus
    padres.

---

## 5. Patrones que se repiten entre atípicos

Cada patrón es una **[hipótesis del equipo]** leída en títulos, cifras y comentarios; ninguno está comprobado mirando el
video. Los números entre paréntesis son las filas de la tabla 3.

1. **Un «versus» entre dos cosas que la gente ya compara, sin nombres que haya que conocer.** (4, 5, 7, 8, 10, 2.) En
   PIERCE. y en Hyun's Dojo lo normal son nombres internos; lo que salta es «fuerza contra velocidad» o «2 contra 3.000».
   Los comentarios discuten quién debería ganar y por qué: el público toma partido. Coincide con la vía A del estudio del
   2026-11-26 (los dos términos de la comparación como combatientes).
2. **El tema más grande de la categoría le gana al nicho.** (9, 11, 12, 20, 27.) En los canales de comparación el video
   más visto es el del universo entero, no el de una marca o una serie. Es el tema del piloto.
3. **El asombro viene con miedo, y el público lo dice.** (9, 11, 12, 13, 14, 17, 21.) En seis de esos siete videos los
   comentarios destacados usan palabras de miedo, terror o angustia. Lo que se comparte no es solo «qué grande», es «qué
   pequeño soy». Encaja con la alta activación de `estudios/2026-11-26_accion_stickman_y_tin_y_tan.md`, sección 3.3.
4. **Una medida humana dentro de la escala.** (13, 17, 20, 21, 27, y la broma del camarógrafo en 9 y 11.) «First person
   view», una persona caminando junto a los monstruos, un objeto cotidiano como unidad, «del tamaño de una moneda»: los
   comentarios se quedan con el testigo, no con la cifra. Para Tin & Tan: los dos muñecos pueden ser esa medida.
5. **Personajes o mundos que el público ya quiere, metidos en un formato de datos.** (16, 15, 1, y en Global Data los
   atípicos de anime leídos en la lista: «Attack on Titan Size Comparison 3D 2024», ≈ 10 M.) El formato no cambia; cambia
   quién aparece. Ojo: para el canal propio esto choca con derechos de terceros; aquí solo se anota como causa probable.
6. **Superlativo más palabra de peligro.** (13, 14, 19, 21, 22, 23, 26: «biggest», «Most Destructive», «Deadly»,
   «Terrifying», «Most Disturbing», «Dying».) Pero no basta: en RED SIDE los videos de volcanes y tornados llevan la misma
   fórmula y están en la mediana.
7. **El atípico engendra secuela, y la secuela también salta.** (8 y 4 tras 7; las versiones con año de 12; 22 es una
   «Pt. 2» que superó a la primera; en RED SIDE, tres carreras de personajes seguidas.) Cuando algo salta, repetirlo con
   una variación es la jugada que estos canales hacen y que vuelve a funcionar.
8. **Acción que enseña.** (2, 6, 3.) «Animation vs. Math» y «How to animate SPEED» son los dos casos donde el salto llega
   al cruzar acción con algo que se aprende; los comentarios hablan de aprender. Es el cruce exacto de Tin & Tan.
9. **Lo personal multiplica los «me gusta»; lo espectacular multiplica las vistas.** (24, 25, 28 frente a 10, 13, 14.) Las
   comparaciones 3D atípicas tienen entre ≈ 0,3 % y ≈ 1 % de me gusta por vista; los explicativos con muñecos de palitos
   sobre problemas propios, entre ≈ 4,5 % y ≈ 5,7 %, y sus comentarios son confesiones y compromisos. Si lo que se quiere
   medir es emoción provocada (el pedido del dueño), **la relación me gusta / vistas dice más que el total de vistas**.
10. **La duración no explica el salto.** (7 dura lo mismo que un video normal de su canal; 5 y 10 son mucho más cortos; 8
    y 19, mucho más largos; el resto, parecido a la mediana.) En esta muestra salta el tema y la promesa del título, no el
    largo.

---

## 6. Lo que falló o no se pudo leer

- **Harry Evett:** `https://www.youtube.com/@HarryEvett/videos` y `/shorts` devolvieron 404. No se midió; se midió Alex
  Evett.
- **«Popular» de Shorts** en Global Data, Alex Evett, MetaBallStudios y Sticko Explains: la página no trajo el botón (en
  dos pasadas). Sus muestras de Shorts son además muy pequeñas (8, 3, 4 y 3).
- **Sin pestaña de Shorts:** RED SIDE, Reigarw Comparisons, The Paint Explainer y StickFigure Explains.
- **Primera pasada:** Hyun's Dojo Community `/videos` vino sin datos legibles (se leyó bien en la segunda); en ocho
  canales el botón «Popular» venía en otra variante de la página y hubo que releerlo; la primera página de `/videos` vino
  en una variante con vistas y antigüedad abreviadas («6.5M», «3d ago») que el lector no entendía: se corrigió el lector y
  se releyó. Nada se rellenó a mano.
- **Videos «solo para miembros»** (4 de Alan Becker, 14 de MetaBallStudios en la muestra, 1 Short de Alan Becker): no
  muestran vistas y quedaron fuera de las medianas. Por eso MetaBallStudios tiene n = 75 y Alan Becker n = 85.
- **Suscriptores** de Alan Becker, Hyun's Dojo Community y Reigarw Comparisons: sin dato en esta lectura.
- **Antigüedad de los Shorts:** la lista no la da. Sin comparación de recientes en Shorts.
- **«Me gusta» de videos normales:** solo 2 por canal y solo en videos largos; ningún Short normal.
- **«Cave Spider Roller Coaster»:** la página no trajo la sección de comentarios. **Short de Kurzgesagt (fila 21):** la
  página no dio vistas exactas ni comentarios; la cifra es la de la lista.
- **Transcripciones y miniaturas:** no se pidieron (sección 3). **Ningún video se vio.**
- **Límites de fondo:** las vistas de las listas están redondeadas; la mediana es de la muestra leída, no del canal
  entero; el corte de 3× es una hipótesis; n pequeño en StickFigure Explains (19 videos, que según la página son todos
  los del canal); y un múltiplo alto en un canal chico (PIERCE., mediana ≈ 4.350) no es comparable con uno en un canal
  grande.

---

## 7. Los 5 que conviene ver fotograma a fotograma (decide el dueño; requiere descargarlos)

Criterio de orden: cercanía a lo que Tin & Tan va a hacer (muñecos de palitos, pelea que explica, piloto de escala del
universo), tamaño del salto y, a igualdad, que sea reciente (menos sesgo de antigüedad) y corto (menos costo de análisis).

| Prioridad | Video | Canal | Duración | Múltiplo | Por qué este |
|---|---|---|---|---|---|
| 1 | [Animation vs. Math](https://www.youtube.com/watch?v=B1J6Ou4q8vE) | Alan Becker | 14:02 | 4,8× la mediana total | Es el cruce exacto de acción de muñeco de palitos con un contenido que se aprende; los comentarios hablan de aprender. Sirve para ver dónde cae cada «entendí» respecto de cada golpe |
| 2 | [STRENGTH VS SPEED: ROUND 2 \| StickNodes](https://www.youtube.com/watch?v=AmUVnNezogc) | PIERCE. | 4:43 | 443,9× la mediana total (y 72,2× republicado en Hyun's Dojo Community) | Pelea completa de dos arquetipos, en el estilo que el dueño ya eligió como referencia; el primero (0:21) ya lo midió Keter. Sirve para la curva de tensión de un duelo largo: cuándo cambia la ventaja y cuándo descansa |
| 3 | [The Real Scale of the Universe: 3D Size Comparison (2026)](https://www.youtube.com/watch?v=fiKQp07faSg) | Global Data | 8:14 | 22,1× entre recientes; 19,2× total | Es el tema del piloto, publicado hace 11 meses: el atípico de escala del universo menos afectado por la antigüedad. Los comentarios describen el paso del entusiasmo a la ansiedad: hay que ubicar en qué objeto ocurre |
| 4 | [Universe Size Comparison 3D](https://www.youtube.com/watch?v=i93Z7zljQ7I) | Alex Evett | 5:08 | 808,4× la mediana total (9 años: sesgo de antigüedad alto) | El clásico del género y el video más visto de todo lo leído sobre el tema del piloto. Comparado con el 3 dice qué se conserva de 2017 a 2026: orden, ritmo de aparición, música, uso de la referencia humana |
| 5 | [2 Gods vs 3000 Stickmen! (by BuuBARI)](https://www.youtube.com/watch?v=5fKMJ38rV7A) | Hyun's Dojo Community | 1:25 | 71,3× entre recientes | Dos meses de antigüedad y 85 s: el más barato de analizar y el más limpio de sesgo. Pelea de palitos cuya promesa es una desproporción numérica, que es también la materia de una comparación de tamaños |

**En reserva:** «🌙 MOON IMPACT ► First person view» (MetaBallStudios; 29,2×; el caso más claro de miedo declarado en
comentarios y de cámara en primera persona) y «🏁 Fastest Running Cartoon Characters Ever! 💨🏃3D Comparison» (RED SIDE;
57,7× entre recientes; el mayor salto reciente, pero con personajes de terceros).

**Qué decide el dueño:** si se descargan estos 5 para el análisis fotograma a fotograma (como autorizó para Keter el
2026-11-26) y quién lo hace. Hasta entonces, las emociones de este archivo siguen siendo hipótesis.

---

## 8. Cómo repetir la lectura

Los scripts quedaron en el scratchpad de la sesión (no en el repositorio; se borran al limpiarlo): `atipicos_leer.py`
(lista por canal), `atipicos_parche.py` y `atipicos_parche2.py` (segunda y tercera pasada), `atipicos_medir.py` (medianas
y múltiplos), `atipicos_detalle.py` (página de cada atípico), `atipicos_normales.py` (dos videos normales por canal) y
`atipicos_tablas.py` (las tablas de este archivo). Si el dueño quiere repetir la medida cada mes, lo que corresponde es
pasar el lector a `video-studio/herramientas/` como hermano de `barrido.py`; no se hizo porque no se pidió.
