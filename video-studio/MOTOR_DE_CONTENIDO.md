# Motor de contenido — cómo se arma un universo que se ajusta con estadísticas

> **Origen:** ideas del dueño del 2026-11-26, trabajadas con Tin & Tan. Textual: «en la medida que vayamos generando
> videos todos los elementos los vayas almacenando, por si caben o se quieren reutilizar»; «todas las limitantes que se
> presenten se resuelvan con creatividad […] es parte de la naturaleza del motor: al trabajar con estadísticas debe saber
> ajustarse»; «si el universo es un cuaderno, podrían haber más cuadernos; lo que generamos en Shorts, ¿cómo se transforma
> en un video más largo? […] se vuelve parte de cómo definimos conceptualización, universo de los personajes y contexto
> para el motor […] dejando definido, en caso tomemos otro caso de otros personajes o marcas […], qué es lo que tendríamos
> que definir al principio con otra marca o personajes para aprovechar al máximo el motor».
>
> **Qué es este archivo:** el método, sin secretos de ningún universo. Sirve para Tin & Tan y para cualquier otro
> personaje o marca. El caso de Tin & Tan está en `canales/nostalgia-tin-y-tan/PARAMETROS.md`; la pieza técnica que dibuja
> la acción, en `motor_de_accion/`. El dueño tiene otra conversación llamada «Motor generador de contenido»: cuando
> explique lo que falte, se integra aquí.
>
> **Estado:** versión 1.1 (2026-12-05: formato por bloques de pelea, largo y Shorts; sección 9e). Antes: versión 1.0
> (2026-12-05: el Motor sistematiza los sistemas de los tres oficios y vigila costo contra objetivo; sección 9d). Antes: versión 0.9 (2026-12-05: ciclos para abaratar cada tanda, con registro de costos; sección 9c).
> Antes: versión 0.8 (2026-12-05: el Motor dirige la producción por tandas con una orden de tanda; sección 9b).
> Antes: versión 0.7 (2026-12-05: Google Trends se contrasta con YouTube y el contraste propone los títulos a
> evaluar; sección 7b). Antes: versión 0.6 (2026-12-04: niveles de categoría, nicho, subnicho y micronicho; señales «Rising», «Breakout»,
> «Trending now» y outlier; freno de los saltos de nicho; sección 7b y `estudios/2026-12-04_subnichos_y_micronichos.md`).
> Antes: versión 0.5 (2026-12-04: el subnicho manda y el canal puede saltar de nicho siguiendo las tendencias;
> dirección de la tendencia y caducidad de la puntuación, sección 7b). Antes: versión 0.4 (2026-11-27: añade la puntuación de nicho y subnicho, sección 7b, escrita por la conversación
> «Motor generador de contenido»). Antes: versión 0.3 (añade el filtro de políticas de YouTube, sección 5b; los tres métodos que siguen al motor,
> sección 9; y el mapa en forma de grafo, sección 10). Antes: versión 0.2 (2026-11-26: se añade el método de investigación completo, secciones 6 a 9, por pedido del
> dueño: «Todo lo que investigaste este día en las diferentes plataformas debe quedar en el método del motor para poder
> definir el tema y con ello el prompt que lleva todos los detalles y fichas técnicas, incluida la estrategia, y con ello
> el Short o el video, y todo lo anterior considerando el universo definido»). Lo que es método probado lo dice; lo demás es **[hipótesis del equipo]**: hay dos videos
> medidos.

## 1. Las siete capas

Cada capa se define una vez, se guarda y se ajusta con datos. Ninguna se da por cerrada.

| # | Capa | Qué decide | Dónde vive (Tin & Tan) | Qué la ajusta |
|---|---|---|---|---|
| 1 | **Estadísticas y demanda** | A quién se le habla, qué busca, cuándo y desde dónde | `estadisticas/datos/` (no se sube), `comercial/radar_de_tendencias.md`, calendario de temporadas por país | Cada lectura de Studio; autocompletado y Trends antes de fijar una pregunta |
| 2 | **Conceptualización** | La metáfora que contiene todo (el «contenedor») y sus reglas | Biblia del universo (privada) | Limitantes y hallazgos: se resuelven dentro de la metáfora |
| 3 | **Personajes** | Quiénes son, qué no cambia nunca, quién es el rival o conflicto | `personajes/` | Solo el dueño cambia identidad; lo demás, variaciones permitidas |
| 4 | **Forma** | Cómo se cuenta: acción, pelea, tiempos, cámara, sonido | `PARAMETROS.md` sección 7; estudios de referencia | Retención por segundo; se quedó a mirar |
| 5 | **Biblioteca** | Todo elemento hecho: paletas, entornos, utilería, efectos, sonidos, poses, guiones | `motor_de_accion/catalogo.json` | Se añade tras cada video; nada se borra, se retira |
| 6 | **Conexión y plan** | Qué une un video con otro; tandas de 15 días a un mes; formatos por duración | Registro de pistas y plan de tanda (privados) | Regresos, suscriptores, comentarios; el tema entra tarde desde el radar |
| 7 | **Adaptación** | Qué se hace cuando algo falla o cambia | `PARAMETROS.md` sección 9 | Es la capa que mueve a las demás |

## 2. El contenedor: una metáfora con escalas

Un universo aguanta cualquier tema si su metáfora tiene **escalas**: cada tamaño de contenido es una unidad de la
metáfora. En Tin & Tan la metáfora es el papel:

| Escala | En el mundo real | En el universo de Tin & Tan | Formato |
|---|---|---|---|
| La unidad mínima | Un Short | **Una página** | 9:16, hasta ≈ 30 s |
| La unidad abierta | Un video largo | **El cuaderno abierto en doble página** (dos páginas lado a lado: por eso es horizontal) | 16:9, varios minutos |
| El universo alterno | Un tono o tipo de tema | **Una hoja** de otro papel (una por paleta) | cualquiera |
| La tanda | 15 días a un mes de producción | **Un cuadernillo** cosido: lo que se siembra y se cobra junto | — |
| La línea de contenido | Una serie, una temporada o un tema mayor | **Un cuaderno** | — |
| Todo lo del dueño o de la marca | Varios canales, personajes o marcas | **El estante**: cuadernos distintos que pueden prestarse hojas | — |

Reglas del contenedor:

1. **Lo corto y lo largo son la misma historia a otra escala.** El Short muestra una página; el video largo abre el
   cuaderno y deja ver lo que la página sola no muestra: cómo se tocan las páginas, qué quedó en los márgenes, por qué
   pasó lo que pasó. Un video largo nunca es un pegado de Shorts (política de contenido reutilizado): es la doble página.
2. **Para qué sirve el video largo:** (a) explicar el universo a quien ya vio varias páginas; (b) explicar con
   estadísticas un escenario actual de la realidad que no cabe en 30 segundos (varios asaltos, varias fuentes); (c) abrir
   el camino de horas del Programa de socios. Cuándo empieza lo decide el dato (regresos, comentarios), no el calendario.
3. **Más cuadernos:** cuando un tema mayor, una temporada u otro personaje no quepa en el cuaderno actual, se abre otro.
   Cada cuaderno tiene sus reglas; el estante dice cuáles pueden cruzarse. **Lo infantil está en otro estante y nunca se
   cruza** (regla del dueño).
4. **Toda limitante se traduce a la metáfora** (capa 7): un video sin distribución es una página arrancada; un orden
   roto, un cuaderno desencuadernado; un remake, pasar en limpio.

Otra marca u otros personajes no usan el papel: eligen **su** metáfora con el mismo criterio (sección 4, punto 5).

## 3. El ciclo de cada video

1. **Leer** estadísticas y demanda (capa 1). La pregunta del video se valida en datos de búsqueda, no en que existan
   videos parecidos.
2. **Recorrer el repertorio de ajustes** (capa 7): ¿algo cambió o falló desde el último video?
3. **Elegir** tema, paleta y entorno; decir qué conexión se cobra y cuál se siembra (capas 5 y 6).
4. **Brief** que abre con «Estadísticas en que se basa»; prompt validado; prueba completa (ninguna prueba a medias).
5. **Producir** con lo que haya en la biblioteca; lo nuevo entra al catálogo.
6. **Publicar** con el sí del dueño; **medir** a 48 horas, 7 días y 28 días.
7. **Ajustar** parámetros y universo con el dato, y anotarlo.

## 4. Qué hay que definir al principio con otra marca u otros personajes

La plantilla para llenar está en `plantillas/arranque_de_universo.md`. En resumen, antes del primer video:

| # | Qué | Por qué no se puede saltar |
|---|---|---|
| 1 | **Objetivo comercial** con métrica, meta y plazo | Todo se justifica contra él |
| 2 | **Accesos a los datos**: quién lee las estadísticas, cada cuánto y dónde se guardan | Sin dato no hay prompt |
| 3 | **Público y países reales** (o la hipótesis, marcada como hipótesis) y su calendario de temporadas | Tema, horario, idioma y color salen de aquí |
| 4 | **Lo que no se mueve**: identidad, manual de marca, tono, lo legal, lo que la marca no dice nunca, línea editorial | Es el borde de la creatividad |
| 5 | **La metáfora contenedora** y sus escalas (corto, largo, universo alterno, tanda, línea, estante) | Es lo que permite conectar y crecer |
| 6 | **Personajes**: quiénes, rasgos fijos, hoja de personaje, y **el conflicto o rival** (qué se enfrenta en cada pieza) | Sin conflicto no hay acción ni serie |
| 7 | **La firma**: lo que se repite en todos los videos y une uno con el siguiente | Reconocimiento y primera conexión |
| 8 | **La forma**: referencias medidas cuadro a cuadro, nivel de intensidad permitido, idioma, subtítulos | «Parecido a» sin medir es adivinar |
| 9 | **Paletas por tema**, con estudio de color sobre el público real | El color también se justifica |
| 10 | **Qué se promete y cómo se comprueba**: fuentes, qué se afirma y qué no | Confianza y políticas |
| 11 | **Canales y permisos**: cuentas, verificación, funciones disponibles, quién publica | Define qué conexiones existen |
| 12 | **Dinero y herramientas**: créditos, qué se puede instalar, en qué máquina se produce | Ruta de producción |
| 13 | **Quién decide qué** y qué necesita el sí del dueño o de la marca | Evita rehacer |
| 14 | **Dónde viven los secretos** del universo (nunca en un repositorio público) | Las teorías dependen de eso |
| 15 | **Qué se hereda del estante**: elementos de la biblioteca que sirven tal cual y cuáles nunca se cruzan | Aprovechar lo ya hecho |

Lo que el motor ya trae hecho y una marca nueva puede usar desde el primer día: el método de validación de preguntas, el
esqueleto de personajes 2D en mundo 3D, los efectos de acción, el sonido por código, la gramática de golpe medida, el
formato de biblia, registro de pistas y plan de tanda, el repertorio de ajustes y los controles de calidad.

## 5. De la investigación al video: la cadena completa

Cada eslabón sale del anterior. Si falta uno, no se pasa al siguiente (reglas «ningún prompt sin estadísticas» y
«ninguna prueba a medias»).

| Paso | Qué se hace | Con qué (sección 6) | Qué queda escrito |
|---|---|---|---|
| 1 | **Leer el canal** | Studio | Lectura con fecha y hora en `estadisticas/datos/` |
| 2 | **Leer el calendario** | Calendario de temporadas por país; radar | Qué fecha manda en la ventana y con cuánta antelación |
| 3 | **Medir el interés por tema** | Google Trends comparado | Qué tema domina y si sube o baja |
| 4 | **Sacar las preguntas reales** | Consultas relacionadas de Trends (las 25 + 25, web y YouTube) y autocompletado de YouTube y de Google | Lista de preguntas tal como se escriben |
| 5 | **Filtrar** | Lo que no se mueve del canal | Se quitan: lo que pide metraje ajeno, lo que no tiene fuente abierta, lo que choca con la línea editorial o con el tramo de 13 a 17 |
| 6 | **Mirar la oferta** | Listados de YouTube y pestaña «Investigación» de Studio | Qué hay ya hecho y cuánto rinde. Es oferta, **no** prueba de demanda |
| 7 | **Fijar tema y pregunta** | Pasos 3 a 6 | La pregunta del video, escrita como se busca, con su puesto en la lista |
| 7a | **Puntuar nicho y subnicho** | Sección 7b; estudio de potencial de pago | Tabla puntuada de candidatos, que es lo que recibe el Generador |
| 7b | **Filtro de políticas de YouTube** | Sección 5b | Cada renglón marcado «pasa», «pasa con condición» o «no pasa», con la cita |
| 8 | **Comprobar los hechos** | Fuente primaria o dos independientes | Cada dato con URL y fecha; qué se afirma y qué no |
| 9 | **Colocar el video en el universo** | Biblia, registro de pistas, plan de tanda, repertorio de ajustes | Hoja y paleta, entorno (nuevo o de la biblioteca), qué pista cobra y cuál siembra |
| 10 | **Brief** | Plantilla del proyecto | Abre con «Estadísticas en que se basa»; objetivo comercial; decisiones del equipo |
| 11 | **Dirección y fichas** (sección 8) | Equipo | Dirección, ficha técnica, perfil emocional, publicación, título, licencias |
| 12 | **Prompt** | `director-de-prompts`; `validar_prompt.py` | Prompt validado con todos los detalles; se archiva |
| 13 | **Prueba completa** | Motor de acción | Lleva todos los pedidos vigentes; se le presenta al dueño |
| 14 | **Producir, entregar, publicar** | Motor, `entrega.py`, publicador | Con el sí del dueño; en privado primero |
| 15 | **Medir y ajustar** | Studio a 48 h, 7 y 28 días | Bitácora de parámetros; biblioteca y registro de pistas al día |

## 5b. Filtro de políticas de YouTube (paso 7b; se repite sobre el guion final)

Un tema o un guion solo sigue si pasa todos los renglones. La cita exacta de cada política, con su enlace y fecha de
lectura, está en `estudios/2026-11-26_accion_stickman_y_tin_y_tan.md` (sección 1) y en
`estudios/2026-11-26_universo_conectado_investigacion.md`; se vuelven a leer cuando cambie una regla de la plataforma.

| # | Política | Qué se comprueba | No pasa si… |
|---|---|---|---|
| F1 | Contenido violento o gráfico | La violencia es de ficción animada, no gráfica | Hay tortura, desmembramiento, o intención de impactar o dar asco |
| F2 | Restricción por edad | Nada que la provoque: perdería a quien no inició sesión y a los menores de 18 | El foco es la violencia; un dibujo de aspecto familiar con temas adultos |
| F3 | Seguridad infantil y «creado para niños» | El canal y el video van «no creado para niños»; título y etiquetas no apuntan a niños | Aspecto infantil con violencia, muerte o armas realistas |
| F4 | Apto para anunciantes | Golpes sin herida visible, sin sangre como foco | Heridas graves a la vista; violencia contra personas reales con nombre |
| F5 | Armas de fuego | Solo armas dibujadas que no sean de fuego (decisión del canal) | Armas de fuego; instrucciones sobre armas |
| F6 | Contenido repetitivo o de plantilla | Cada video tiene tema, guion y desenlace propios; algo cambia y se queda | La misma situación con el mismo desenlace video tras video |
| F7 | Contenido reutilizado | Todo el dibujo, el sonido y la voz son propios o con licencia | Metraje, música o personajes ajenos; un video largo hecho pegando Shorts |
| F8 | Desinformación y teorías conspirativas dañinas | Una teoría como tema se explica y se contrasta con fuentes, con el contexto dentro del video | Se promueve; es de salud, elecciones, tragedias o señala a grupos (decisión del dueño) |
| F9 | Engañoso o clickbait | El video cumple lo que prometen el título y la portada; un adelanto no promete lo que no se va a cumplir | Promesa que el video no paga |
| F10 | Personas reales y marcas | Solo hechos públicos verificables; marcas solo nombradas | Cara, voz o frases inventadas de una persona real; logotipos o colores de marca |
| F11 | Contenido alterado o generado | Se declara lo que la plataforma pida declarar | Realismo generado sin declarar |
| F12 | Derechos de autor | Licencia de cada recurso en `licencias.md` | Un recurso sin origen |
| F13 | Requisitos del Programa de socios | Sin avisos activos; nada de vistas o suscriptores comprados | Cualquier atajo que cueste la admisión |

Si un renglón no pasa, se aplica la regla de adaptación: se cambia el ángulo, no se fuerza el tema.

## 6. Las fuentes: qué da cada una, cómo se lee y qué no da

Probado el 2026-11-26. «Nube» = la sesión de Claude en la nube; «PC» = una sesión en la computadora del dueño (Keter),
que tiene Chrome con su sesión iniciada.

| Fuente | Qué da | Qué **no** da | Cómo se lee | Quién puede |
|---|---|---|---|---|
| **YouTube Studio → Estadísticas** (modo avanzado, 28 días y «desde que se publicó») | Por video: vistas, vistas interesadas, usuarios únicos, horas, duración media, % medio visto, se quedó a mirar frente a descartado, suscriptores, me gusta, compartidos, comentarios. Curva de retención punto por punto (al pasar el cursor). Audiencia: edad, sexo, países, nuevos frente a recurrentes, dispositivos, uso de subtítulos. Tráfico por fuente y términos de búsqueda | Impresiones y CTR de Shorts; hora del público con poco volumen; muchos cortes dicen «No hay suficientes datos» en videos pequeños | A mano en el navegador; las páginas pueden no cargar: se reintenta y se dice | Solo PC |
| **Studio → Contenido y página del video** | Visibilidad, columna «Avisos», público («no creado para niños»), derechos de autor, uso de IA declarado | Por qué el feed no repartió un video | A mano | Solo PC |
| **Studio → Alcance del video** | Cómo encontraron el video (si falta la fila «Feed de Shorts», el feed no lo repartió) | Cifra de «mostrado en el feed» | A mano | Solo PC |
| **Studio → «Investigación»** | Cuadrícula de videos por tema, con filtros y multiplicador de éxito | **Ya no da** volumen de búsqueda, «búsquedas de tu público» ni «brecha de contenido» (comprobado el 2026-11-26) | A mano | Solo PC |
| **Google Trends, Explorar** | Interés relativo de hasta 5 términos (0 a 100) por país y periodo; curva por día; **consultas relacionadas** principales y en ascenso (25 + 25), con filtro «Búsqueda web» o «Búsqueda de YouTube»; 5 años para estacionalidad | Volumen absoluto. Recalcula entre lecturas: vale la última | A mano o CSV. Desde la nube devuelve error 429 | Solo PC |
| **Google Trends, RSS diario** | Lo más buscado en las últimas horas por país | Nada histórico ni por tema | `https://trends.google.com/trending/rss?geo=US` (cambiar país) | Nube y PC |
| **Autocompletado de YouTube** | Qué se escribe a partir de un inicio, en su orden, por país e idioma | Volumen. Una frase completa se devuelve a sí misma: solo cuentan las extensiones de un inicio parcial | `https://www.youtube.com/complete/search?client=youtube&ds=yt&hl=en&gl=US&q=<inicio>` | Nube y PC |
| **Autocompletado de Google** | Igual, para la búsqueda web | Volumen | `suggestqueries.google.com/complete/search?client=firefox&hl=en&gl=us&q=<inicio>` (no abre desde la nube) | Solo PC |
| **Listados de búsqueda de YouTube** | Título, canal, vistas y antigüedad de lo ya publicado; la fecha exacta de un Short en `youtube.com/shorts/<id>` | Demanda: es oferta. Ordena por relevancia; los ceros no salen | `https://www.youtube.com/results?search_query=<consulta>&hl=en&gl=US` | Nube y PC |
| **Página «Gaming» de YouTube** | Qué juegos encabezan | — | `https://www.youtube.com/gaming` | Nube y PC |
| **Videos de referencia** (YouTube, Instagram) | La forma, medida cuadro a cuadro: tiempos del golpe, cámara, mundo, efectos, color, sonido | El audio no se «escucha»: se miden picos y silencios | Se bajan en la PC con autorización del dueño, se sacan hojas de contacto a 2 f/s y cuadro a cuadro; informe y hojas van al Drive, nunca al repositorio | Solo PC |
| **Ayuda oficial de YouTube** | Políticas (violencia, edad, niños, anunciantes, monetización, desinformación), umbrales del Programa, funciones | Cómo se aplican en la práctica | `support.google.com/youtube/answer/<n>?hl=en`, citando textual | Nube y PC |
| **Fuentes de hechos** | El dato del video | — | Primaria, o dos independientes. Abren desde la nube: Wikipedia en inglés, Box Office Mojo, timeanddate. **No abren** (hay que pedir permiso de red o leerlas en la PC): `sec.gov`, sitios de empresas y de prensa, sitios académicos | Según el sitio |
| **Estudios propios** | Color por estadísticas y psicología; universo conectado; calendario de temporadas | Artículos académicos completos (bloqueados): van como resumen o Wikipedia | `estudios/` y `comercial/` | Nube |

**Reglas de lectura que salieron de los errores del 2026-11-26:**

1. **Que existan videos sobre algo no prueba que se busque.** La pregunta del video sale de las consultas relacionadas de
   Trends y del autocompletado. Dos preguntas redactadas por el equipo se cayeron así en un día.
2. **Se pide la lista completa** (las 25 + 25), no las cinco primeras.
3. **Ninguna fuente da volumen absoluto.** Se dice siempre. Lo que hay es orden, peso relativo y tendencia.
4. **Un video sin la fila «Feed de Shorts» en Alcance no sirve para juzgar nada** de su tema ni de su forma.
5. **Toda lectura lleva fecha, hora y quién la hizo**, y se guarda tal cual donde no se sube. La copia que dura es la del
   Drive privado: la carpeta de datos de una sesión en la nube se pierde al cerrarla.
6. **Lo que una sesión no puede abrir se le pide a la otra** y se anota qué no abrió; no se rellena.
7. **Se cita el número que corresponde al tema**: no se presta la cifra de un video parecido.
8. **El mismo término pesa distinto en la web y en YouTube.** Se comparan los dos; para un Short manda la búsqueda de
   YouTube (caso del 2026-11-26: «gta 7» por encima de «what is gta 6» en YouTube y muy por debajo en la web).

## 7. Qué lleva la definición del tema

Un tema está definido cuando se puede escribir, con su fuente, cada renglón:

| Renglón | Ejemplo de la forma (no del contenido) |
|---|---|
| Tema y por qué ahora | Interés relativo frente a los otros candidatos y su curva; fecha del calendario que lo empuja |
| La pregunta, como se escribe | Texto exacto, fuente (Trends o autocompletado), puesto y valor relativo |
| Las preguntas secundarias | Otras de la misma lista que el video responde de paso (cada una puede ser un golpe) |
| Lo que se descartó y por qué | Consultas más altas que no se pueden usar |
| Los hechos | 3 a 5 datos con URL y fecha; qué se afirma y qué no |
| Fecha límite para publicar | Con la regla de antelación del calendario |
| Riesgos | Marca, persona real, dato que cambia, política de la plataforma |
| Lugar en el universo | Hoja, paleta, entorno, pista que cobra y pista que siembra |

## 7b. Puntuación de nicho y subnicho (lo que el Motor le entrega al Generador)

> **Regla del dueño (2026-11-27), textual:** «Pásale ese dato al motor generador de contenido, porque para pasarte a ti los
> análisis de nicho o subnicho debe considerar el potencial de monetización con base a casos documentados; así va
> generando dentro de su método un scoring». Insumo de pago: `comercial/2026-11-27_potencial_de_pago_por_nicho.md`.
>
> **Qué es probado y qué no:** las tres puertas y las reglas de lectura salen de reglas del dueño y de errores ya
> ocurridos. Los pesos, las escalas de 0 a 3 y los cortes de 70 y 50 son **[hipótesis del equipo]**: ningún video se ha
> elegido todavía con esta puntuación. Se revisan cada 5 videos contra el resultado (se quedó a mirar y suscriptores por
> mil vistas).

**Dos niveles.** El **nicho** es el tema corto que se mide en Trends («gta 6», «iphone»); el **subnicho** es la pregunta
tal como se escribe («is gta 6 coming to pc»). El nicho aporta el potencial de pago y el encaje con el público; el
subnicho aporta la demanda de la pregunta, los hechos y las políticas. Un subnicho hereda el nivel de pago de su nicho,
salvo que tenga un puente escrito a otro nicho (una pregunta de videojuegos que se responde con piezas de PC toma el
nivel de tecnología de consumo, y se dice).

**Primero, tres puertas. No puntúan: si una no pasa, el candidato no se entrega.**

| Puerta | No pasa si… | Excepción |
|---|---|---|
| P1 · Demanda medida | No hay lectura con fecha del tema corto en Trends (búsqueda de YouTube) ni de la pregunta en autocompletado. Un listado de videos no cuenta: es oferta | Fecha conocida del calendario: entra marcada «por revalidar» y se mide la semana de publicar |
| P2 · Políticas | Algún renglón de la sección 5b queda en «no pasa» | Ninguna: se cambia el ángulo y se vuelve a puntuar |
| P3 · Hechos y lo que no se mueve | No hay fuente primaria ni dos independientes, o choca con la línea editorial o con lo fijo del canal | Ninguna |

**Después, cinco criterios, cada uno de 0 a 3.** «Sin dato» vale 0 y se escribe «sin dato»: nunca se rellena con un valor
intermedio ni con la cifra de un tema parecido.

| Criterio | 3 | 2 | 1 | 0 |
|---|---|---|---|---|
| **D · Demanda medida** | El tema corto lidera su tablero de Trends (YouTube, país principal) o está dentro del doble del líder, y la pregunta sale en las 25 consultas y en autocompletado | Tema líder, o estable a 12 meses con al menos una décima parte del líder hoy, y la pregunta sale en autocompletado | Tema por debajo de eso, solo autocompletado, o solo fecha conocida por revalidar | La pregunta marca cero o no hay lectura |
| **M · Potencial de pago documentado** | Nicho ALTO | Nicho MEDIO | Nicho BAJO | Nicho sin clasificar por el experto en monetización |
| **H · Hechos comprobables** | Fuente primaria abierta y dato que no cambia | Dos fuentes independientes | El dato cambia antes de publicar, o la fuente solo abre en la PC | (lo saca la puerta P3) |
| **P · Políticas** | Los 13 renglones en «pasa» | Una condición | Dos o más condiciones, o riesgo de marca o de persona real | (lo saca la puerta P2) |
| **E · Encaje con el público medido** | El autocompletado lo confirma en los tres países principales del canal, sirve para el tramo de 13 a 17 y el nicho ya se midió en el canal con buen «se quedó a mirar» | El autocompletado lo confirma en los tres países, pero el canal no ha medido ese nicho | Solo el país principal, o es una hipótesis sin dato del canal | Choca con el público medido |

Regla de H: si nadie ha comprobado los hechos, H vale 0 «sin comprobar» y la puntuación se da dos veces: «hoy» y «techo»
(lo que alcanzaría con los hechos comprobados). La puerta P3 queda «pendiente», no «no pasa».

Segunda aplicación (barrido de cuatro rubros, con Trends leído en el navegador): `comercial/2026-12-05_barrido_cuatro_rubros_tanda_02.md`.

Primera aplicación, con las tres correcciones a la escala que salieron de ella (corte de tamaño en D, nicho medido en E,
par «hoy» y «techo» en H): `comercial/2026-11-27_puntuacion_de_nichos_tanda_01.md`.

Reglas de M: el nivel sale de la tabla del experto, con su fila citada y su marca de solidez copiada tal cual
(«provisional», «evidencia débil»). Las estimaciones de terceros no suben un nivel. Si el nivel es provisional, se
entrega con esa palabra al lado del número.

**Los pesos cambian con el formato**, porque el pago no funciona igual: en Shorts YouTube reparte por vistas dentro de
cada país y el nicho casi no cambia el ingreso; en video largo el anuncio se vende contra el tema. Antes de entrar al
Programa de socios no se cobra nada, así que lo que acerca al umbral es la demanda.

| Criterio | Peso en Short | Peso en video largo |
|---|---|---|
| D · Demanda | 40 | 30 |
| E · Público | 20 | 15 |
| M · Pago | 15 | 30 |
| H · Hechos | 15 | 15 |
| P · Políticas | 10 | 10 |

Puntuación = suma de (peso × puntos ÷ 3); va de 0 a 100 y se calcula dos veces, una por formato. En Short, M no se lee
como ingreso del video: se lee como el tipo de suscriptor que se junta para el video largo.

| Puntuación | Veredicto |
|---|---|
| 70 o más | Se propone para ese formato |
| 50 a 69 | Reserva: entra si falta un hueco o si una lectura nueva lo sube |
| Menos de 50 | No se entrega, salvo fecha conocida, y se dice por qué |

**El subnicho manda y el canal puede saltar de nicho (regla del dueño, 2026-12-04).** Textual: «la idea contigo es
identificar de forma estadística y con base a tendencias los subnichos; no importa que saltemos entre nichos, el punto
es irnos apegando a las tendencias». Qué cambia:

1. **La unidad que se elige es el subnicho.** El nicho queda como etiqueta: da el nivel de pago (M) y dice si el canal
   ya lo midió (E). Ningún candidato se descarta por ser de un nicho distinto al del video anterior.
2. **Los candidatos salen de un barrido de tendencias, no de una lista de nichos del canal.** Cada tanda, y cada jueves
   para la semana siguiente: RSS diario de Trends de los tres países; consultas «en ascenso» de los temas del tablero;
   radar y calendario; página de juegos y listados de YouTube solo como pista de qué medir. Todo lo que aparezca se
   mide igual (tema corto en Trends, sus 25 consultas, la pregunta en autocompletado) antes de puntuar.
3. **La tendencia entra en D.** Junto al peso del tema se anota su dirección en la última lectura (sube, estable o
   cae). Un tema que cayó a menos de la mitad de su pico dentro de la ventana leída baja un punto de D; uno que sube
   gana los desempates. **[hipótesis del equipo]**; caso que la motivó: «gta 6 pc» pasó de su pico a menos de la mitad
   en ocho días con el Short todavía sin publicar (lecturas del 2026-11-26 y del 2026-12-04).
4. **Toda puntuación caduca.** Lleva la fecha de su lectura; pasada una semana en un tema de tendencia, o un mes en uno
   estable, se vuelve a medir antes de producir. Si al revalidar cae por debajo del corte, el hueco lo hereda el
   siguiente de la tabla y el paquete desplazado se guarda.
5. **Lo que el salto no puede tocar:** la identidad de Tin & Tan y su universo, la línea editorial, las tres puertas, el
   tramo de 13 a 17 y que lo infantil nunca se cruza. Saltar de nicho cambia el tema, no quién lo cuenta ni cómo.
6. **Lo que no se sabe y se mide:** si saltar de nicho cuesta suscriptores o regresos. Por cada video se anotan
   suscriptores por mil vistas y «se quedó a mirar» junto a su nicho; a los 5 videos se compara por nicho. Hasta
   entonces E sigue dando un punto menos a un nicho que el canal no ha medido: no lo prohíbe, lo pone a prueba.

**Subnicho y micronicho: niveles y señales (estudio del 2026-12-04, pedido del dueño: «Considera subnichos o
micronichos; capacítate acerca de eso»).** Fuentes, citas y marcas de evidencia:
`estudios/2026-12-04_subnichos_y_micronichos.md`. Ninguna página oficial ni proveedor define estas palabras; el motor
las define por cómo se miden **[hipótesis del equipo]**:

| Nivel | Qué es | Cómo se mide | Qué aporta a la puntuación |
|---|---|---|---|
| Categoría | El rubro que fija el pago (videojuegos, ciencia) | Tabla del experto en monetización | M |
| Nicho | El tema corto («gta 6») | Trends, búsqueda de YouTube | D (tamaño y dirección) |
| Subnicho | La pregunta tal como se escribe | 25 consultas del tema y autocompletado | D, H, P |
| Micronicho | El subnicho con una acotación más: país, tramo de edad, formato o ángulo | Autocompletado por país; después, corte de Studio | E |

Reglas que salen del estudio:

1. **El subnicho que sube se busca en «Rising» (en ascenso)** del tema corto, con filtro de búsqueda de YouTube: ordena
   por crecimiento contra el periodo anterior, no por tamaño **[oficial, Google]**. Una consulta en «Rising» cuenta
   como dirección «sube» en D.
2. **«Breakout» es novedad, no volumen** (creció 5000 % o más; casi siempre venía de casi nada) **[oficial, Google]**.
   Entra como candidato solo si el autocompletado de YouTube la confirma.
3. **«Trending now»** se suma al barrido: se lee el «trend breakdown» (las consultas que forman la tendencia son
   subnichos ya agrupados) y el estado. Una tendencia «Ended» no se produce como tendencia.
4. **El cero y los números bajos de Trends no deciden.** Cero es «poco volumen», no «nadie busca», y Google agrega ruido
   que se nota más en consultas pequeñas **[oficial, Google]**. Por eso el micronicho no se mide en Trends y una
   diferencia de pocos puntos entre dos temas pequeños no desempata.
5. **Outlier** (video que rinde varias veces el promedio de su propio canal; así lo define vidIQ **[proveedor]**): es
   oferta que respondió, no demanda. Sirve de pista de qué medir y de desempate, más si el canal es pequeño. No abre la
   puerta P1 y no tiene corte fijo: los «3×» o «5×» de los blogs no están medidos.
6. **Freno de los saltos** **[hipótesis del equipo]**, apoyado en lo que YouTube sí dice: cada video se evalúa con datos
   nuevos y un experimento fallido no hunde el canal, pero «frequently sharing content that doesn't resonate» sí pesa
   con el tiempo **[oficial, YouTube]**. Si dos videos seguidos de un nicho nuevo quedan por debajo de la mediana del
   canal en «se quedó a mirar», no hay tercero en ese nicho sin una lectura nueva que lo justifique. Saltar no es el
   riesgo; insistir en lo que no gustó, sí.
7. **Lo que da continuidad al saltar es la forma**, no el tema: personajes, firma y estilo de título reconocibles
   **[oficial, YouTube: «a consistent title and thumbnail style makes your videos instantly identifiable»]**.
8. **No cuentan:** el pago por mil estimado de NexLev o vidIQ (no suben M), las cifras de «pérdida de alcance por
   cambiar de nicho» y las listas de «nichos sin competencia». Están en la sección 7 del estudio como «sin comprobar».

**Contraste con YouTube y títulos a evaluar (regla del dueño, 2026-12-05).** Textual: «Necesito que google trends se
contraste con las tendencias de youtube» y «ese contraste que proponga los títulos a evaluar». Ningún candidato se
entrega solo con Trends. Primera aplicación: `comercial/2026-12-05_contraste_trends_youtube_tanda_02.md`.

1. **Qué se lee en YouTube.** Su página de tendencias hoy abre vacía y la de listas es solo de música
   **[observación, 2026-12-05]**. Se lee la búsqueda de YouTube de cada subnicho con el filtro «este mes», ordenada por
   vistas, por país: los cinco primeros títulos, sus vistas y su edad. Es oferta que respondió, no búsqueda.
2. **Cómo se cruza** **[hipótesis del equipo]**:

   | Trends | YouTube | Lectura | Qué se hace |
   |---|---|---|---|
   | Sube o es estable | Hay videos recientes con muchas vistas | Coinciden | Se propone |
   | Sube | Nadie lo titula así, pero el tema amplio rinde | Hueco | Se propone como prueba de un Short |
   | Sube | Pocas vistas, o solo público que no es el del canal | Despegue desde casi nada | Sale de la tabla |
   | No se mide | Muchas vistas | Se mira en el feed, no se busca | Reserva; se mide el tema corto |
   | No se mide | Pocas vistas | Nada | No se entrega |

3. **No cambia los pesos.** Mueve el veredicto y se escribe al lado de la puntuación, con las cifras leídas. Si el
   contraste revela un hecho que cambia el tema (un lanzamiento que ya ocurrió), se vuelve a puntuar H y P.
4. **Títulos a evaluar.** Por cada candidato que se propone, dos o tres títulos: salen de la frase de búsqueda
   (autocompletado) y de la forma de los videos que ya rindieron, sin copiarlos. Cada uno pasa
   `herramientas/revisar_titulo.py` con 0 errores y lleva sus avisos, su frase y en qué se apoya. Son propuestas: el
   título final lo escribe y lo registra quien arma el paquete (`comercial/titulos.md`). El Motor no los registra en
   `titulos_usados.json`.
5. **Lo que el título no puede prometer:** nada que el hecho comprobado no sostenga. Un título con «We Measured It» solo
   vale si el video mide.

**Desempates y cupos** (del experto en monetización, sección 4 de su estudio; el cupo es propuesta suya, sin medir):

1. Con demanda parecida (una dentro del doble de la otra en el mismo tablero), gana el nicho de mayor nivel de pago.
2. Demanda alta y pago bajo: va como Short y se escribe «demanda X; pago bajo; se elige por vistas hacia el umbral». No
   pasa a video largo sin un puente a un nicho medio o alto.
3. Demanda baja y pago alto: no ocupa un Short de crecimiento; se guarda para el video largo o se busca dentro del nicho
   la pregunta que sí tenga demanda.
4. De cada tres Shorts de la tanda, al menos uno de nivel medio o alto cuando haya uno con demanda comparable.

**Qué se le entrega al Generador de prompts.** Una tabla por tanda, con un renglón por candidato; cada celda con su
fuente y su fecha:

| Columna | Qué lleva |
|---|---|
| Nicho y subnicho | El tema corto y la pregunta exacta, con el puente si lo hay |
| Puertas | P1, P2 y P3: «pasa» o qué falta |
| D, M, H, P, E | Los puntos y, al lado, el dato que los respalda (lectura, fila del estudio de pago, URL del hecho, renglones del filtro, corte de Studio) |
| Puntuación en Short y en video largo | Los dos números |
| Veredicto | Se propone, reserva o no se entrega; y el desempate aplicado |
| Contraste con YouTube | Los videos más vistos del mes del subnicho, con cifras y fecha, y si coincide con Trends |
| Títulos a evaluar | Dos o tres por candidato propuesto, con el resultado del filtro de títulos |
| Qué falta y quién lo consigue | Lecturas que esta sesión no pudo abrir (Trends «Explorar», Studio) y a quién se le piden |

El Motor no redacta el brief ni el prompt: entrega esta tabla y ahí termina. Los datos de Studio se describen en
palabras; las cifras exactas se quedan en `estadisticas/datos/`.

## 8. Qué lleva el prompt y sus fichas

El prompt de un video es una carpeta, no un texto suelto. Mínimo, y todo con su porqué:

| Pieza | Archivo del proyecto | Qué contiene |
|---|---|---|
| **Brief** | `00_brief.md` | «Estadísticas en que se basa» (cifras descritas, fecha y fuente); objetivo comercial con métrica, meta y plazo; tema y pregunta (sección 7); decisiones del equipo |
| **Estrategia** | dentro del brief y de la ficha técnica | A qué umbral acerca; qué se prueba en este video (un solo cambio grande) y contra qué se compara; qué resultado lo confirma y cuál lo descarta; lugar en la tanda |
| **Dirección** | `02_prompt/direccion.md` | Público, emoción y arco; guion por segundos con el dato fuerte antes del segundo 5; coreografía con los tiempos de golpe medidos; cámara; color (3b); sonido |
| **Ficha técnica** | `02_prompt/ficha_tecnica.md` | Objetivos por disciplina; formato y duración; elenco; entorno y paleta; efectos; requisitos del formato (A1 en adelante) marcados uno por uno; es la rúbrica con que se puntúa |
| **Partitura emocional** (reemplaza al perfil emocional; dueño, 2026-12-07) | `02_prompt/partitura_emocional.md` y `partitura.json` | Por cada tramo: qué se comunica, emoción, intensidad, ritmo, voz, sonido, gesto, imagen y la medida que lo comprueba (9b.3) |
| **Universo** | sección del brief | Hoja, conexión que cobra, conexión que siembra (segundo y zona de pantalla), control «se entiende solo» |
| **Prompt** | `02_prompt/prompt.md` | El texto para producir, validado con `validar_prompt.py` |
| **Publicación** | `publicacion.md`, `ficha.json` | Título con su bloque de ficha (pasa `revisar_titulo.py`), descripción con fuentes, portada, etiquetas, subtítulos |
| **Licencias y costos** | `licencias.md`, `costos.md` | Origen de cada recurso; créditos cotizados y aprobados |

**Aplicado en la plantilla del brief** (`plantillas/proyecto/00_brief.md`): tema y pregunta validada, estrategia, universo y
requisitos del formato. **Pendiente:** que `validar_prompt.py` y la plantilla de la ficha técnica exijan esas secciones;
hasta entonces el director de prompts las revisa a mano y el supervisor de continuidad las firma.

## 9. Los tres métodos que siguen al motor

| Método | Recibe | Entrega | Archivo |
|---|---|---|---|
| **Generador de prompts** | El resultado del motor (tema validado, filtro de políticas, lugar en el universo) | El paquete de prompt: brief, dirección, fichas, prompt validado, publicación, lista de piezas y pedidos | `metodo/1_generador_de_prompts.md` |
| **Equipo de producción audiovisual** | El paquete de prompt | El video revisado, la entrega, la biblioteca y los registros al día, y la medición | `metodo/2_produccion_audiovisual.md` |
| **Creador de personajes** | Un pedido de personaje, cuando el prompt necesita uno que no existe | Ficha, hoja aprobada, fila en el elenco y dibujo en el motor | `metodo/3_creador_de_personajes.md` |

Para los primeros tres segundos hay un método aparte, con su banco de ganchos medidos: `metodo/ganchos.md`.

Cada método tiene su tabla de **bifurcaciones**: qué se hace cuando falta algo, a quién se le pide, qué se le entrega,
qué devuelve y si bloquea. Regla común: lo que toca identidad, hechos o reglas del universo bloquea; lo que es
construcción viaja como pedido.

## 9b. El Motor dirige: la orden de tanda (producción en masa)

> **Origen:** pedido del dueño (2026-12-05): «Esta semana necesito que quede planificado y si es posible implementado lo
> de la generación de prompts, de personajes, y del equipo audiovisual en masa. Vos solo el director de orquesta y con
> base a tus investigaciones solicitás a tu equipo desde la construcción de los personajes hasta la producción del video
> con base a la estrategia que hayas definido del canal […] está saliendo muy caro producir videos y es muy lento».
> Versión 0.1. Lo medido se dice; lo demás es **[hipótesis del equipo]** y se revisa a los 5 videos.

**Qué cambia.** Hasta aquí el Motor entregaba temas puntuados y cada video recorría la cadena solo. Desde hoy el Motor
**pide por tanda**: un solo documento, la *orden de tanda*, para el Creador de personajes, el Generador de prompts, el
Equipo de producción audiovisual y el Manager de redes. El Motor sigue sin escribir prompts, dibujar, producir ni
publicar («cada conversación, su oficio»): investiga, pide, pone topes, mide y decide la tanda siguiente.

**Por qué por tanda (medido en el short 5, método 4):** los créditos no son el costo (≈ 3 por Short, la voz). Lo caro es
el guion de coordenadas a mano (304 líneas, 11 pasadas de animática), las firmas de cinco oficios sobre cada versión
(≈ 1,3 M de tokens) y los cambios tardíos. En el paquete de prompt, el Generador estima que del 60 al 70 % del texto se
repite de un video a otro (sin medir). Una tanda comparte todo eso.

| Paso | Quién | Qué hace | Sale |
|---|---|---|---|
| T1 | Motor | Barrido, contraste con YouTube y puntuación (7b); elige de 3 a 5 temas que compartan forma y entorno | Candidatos |
| T2 | Motor | **Comprueba los hechos** de cada tema y corrige la puntuación con H real. Tema sin hoja de hechos no entra | Hojas de hechos |
| T3 | Motor | Escribe la **orden de tanda** (`plantillas/orden_de_tanda.md`): videos, lo común, elenco y objetos, fechas, topes y decisiones que le tocan al dueño | `comercial/<fecha>_orden_de_tanda_NN.md` |
| T4 | Creador de personajes | Entrega **de una vez** el elenco y los objetos de la tanda, con colores cerrados y contraste medido sobre el entorno | Elenco de tanda |
| T5 | Generador de prompts | **Paquete de tanda:** lo común se escribe y se valida una vez; cada video aporta una hoja corta; un programa los funde y el resultado pasa el validador de siempre | Paquete de tanda |
| T6 | Producción audiovisual | Arma cada video con la receta y el banco de escenas, por lote (método 4, S3 y S4): un entorno, voces cotizadas juntas | Piezas firmadas |
| T7 | Manager de redes | Publica (solo él) y pasa las lecturas de Studio a 48 h y 7 días | Mediciones |
| T8 | Motor | Cierra la tanda: costo por video y rendimiento; aplica el freno de 7b y ajusta la orden siguiente | Orden NN+1 |

**Reglas de la orden de tanda.**

1. **Una sola pregunta de vuelta.** Lo que falte en la orden se le pide al Motor una vez y junto, no video por video.
   Los campos que cada oficio necesita están en la plantilla; salieron de sus respuestas del 2026-12-05.
2. **Nada empieza con algo abierto.** Elenco, colores y entorno se cierran antes de la animática.
3. **Lo común se decide una vez:** dos formas alternadas, un entorno, una paleta, una técnica de llegada. Como mucho
   **dos escenas nuevas por tanda**, escritas con parámetros y reutilizadas entre sus videos, y una técnica nueva por
   tanda; lo nuevo entra al banco solo si pasó en un video real. Antes de elegir las formas, el Motor mira qué escenas
   tiene el banco: una forma que el banco no cubre es trabajo a medida (corrección de Producción, 2026-12-05).
9. **El título no promete lo que la pieza no cumple:** una duración o una cifra en el título tiene que ser la del video.
10. **Las fechas de la orden son orden de trabajo:** cada conversación avanza cuando el dueño la abre.
4. **Una cifra por video (A15):** la hoja de hechos propone cuál; el Generador decide. La cifra **contesta la pregunta
   del título** y no repite el remate de otro video del canal; si no hay una así, el video va sin cifra dicha.
5. **Se prefieren hechos que no caduquen en la semana.** Un video con sello de fecha obliga a publicar ese día y rompe el lote.
6. **Topes a la vista y en número:** créditos, tokens y tiempo por tanda y por video; la orden trae también el objetivo
   con métrica, meta, plazo y línea base, y la fecha de publicación propuesta de cada video. Quien vaya a pasar uno, para y avisa al Motor.
   Cada oficio anota tiempo y tokens por fase en `consumo.md`.
7. **Una variable por tanda.** La orden dice qué prueba la tanda; lo demás se deja igual para poder leer el resultado.
8. **Lo que no cambia:** gastar créditos, instalar, rehacer una pieza y publicar necesitan el sí del dueño; la puerta
   de presentación rige mientras él no decida otra cosa sobre las firmas.

**Metas (hipótesis, se revisan a los 5 videos):** una tanda de 3 a 5 Shorts por semana (hoy: 1 a 2 videos); ≤ 2 pasadas
de animática por video (hoy: 11); ≤ 0,5 M de tokens de producción por video si las firmas son por molde (hoy ≈ 1,3 M
solo en firmas); cada hoja de video al 10–15 % del costo de un paquete actual; créditos ≈ 3 por video.

**Primera aplicación:** `comercial/2026-12-05_orden_de_tanda_02.md`, con los hechos en
`comercial/2026-12-05_hechos_tanda_02.md`.

### 9b.1 La orden se cruza con un programa (2026-12-06)

> **Regla del dueño (2026-12-06, dicha a Producción y relatada por ella), textual:** «lo que no quiero es q soluciones
> solo temas del video sino de una sola vez quien del equipo esta provocando ese porblema por aplicar cierto método
> por ende hay q corregir el método y si no existe crear el sistema o loop».

**Qué falló en el método del Motor (piloto TIN-EN-L-001):** la orden decía quién hace cada jugada y cómo abre y cierra
la pieza **solo en prosa**. La receta le dio a Tin un agarre que la orden y `personajes/JUGADAS.md` dan a Tan, y el
cierre en tono plano era una frase que ningún control medía. Los dos fallos llegaron al video renderizado.

**Corrección:** toda orden lleva su parte cruzable (`plantillas/orden_de_tanda.md`, anexo C) y pasa
`herramientas/cruzar_orden.py` en tres momentos: al emitir (Motor), al entregar la receta (Generador) y antes del
render (Producción). En la orden, cada exigencia de forma es **puerta** u **objetivo**, con esa palabra; «controles
antes de firmas» deja de ser una frase: es el PASA de `control_previo.py` de Producción.

**Probado el 2026-12-06:** con la receta anterior el cruce señala el agarre de Tin; sobre el piloto actual dice NO PASA
por dos cosas reales: los golpes de la receta no traen quién pega como campo, y `forma.json` mide el tono `#F3E8D2`
donde la orden dice `#F3E9D2`. **Lo que no cubre:** que la jugada se vea bien, la altura del golpe y lo que solo se
juzga mirando; eso sigue siendo de los controles de imagen y de las revisiones.

### 9b.2 Lo que retiene se ordena y se mide: voz, silencio, ritmo y dato palpable (2026-12-06)

Feedback del dueño al piloto `TIN-EN-L-001` (citas en `REGLAS_CEREBRO.md`, 2026-12-06): la imagen está bien; la voz es
plana, hay tramos largos callados, el ritmo es lento para una escena de acción, se ve cortado y los datos solos aburren.

**Qué falló en el método, y de quién:**

| Fallo | Quién lo provocó | Por qué |
|---|---|---|
| Tramos callados | **El Motor** | La orden puso «sin cifra dicha» en siete de diez paradas y un tope de palabras por línea para no afirmar de más; cuidó el hecho y dejó la parada sin voz |
| Ritmo lento | **El Motor** | La orden fijó ≈ 6–7 s por parada y nunca midió el ritmo de las referencias del dueño |
| Dato sin comparación | **El Motor** | La orden pidió cifra con fuente; solo Júpiter llevaba equivalencia («eleven Earths») |
| Voz plana | El método 2 y el Motor | Nadie oyó la voz: las firmas de sonido miden niveles, no emoción; el Motor lo anotó como «sin probar» y no lo convirtió en puerta |
| «Se ve cortado» | **Sin diagnosticar** | Puede ser el empalme entre bloques, los cortes de cámara o poses mantenidas; lo diagnostica Producción con fotogramas |

**Corrección (rige desde la próxima orden; todo número es hipótesis hasta medir):**

1. **Cada parada lleva línea de voz.** «Sin cifra dicha» quiere decir que la voz no dice la cifra, no que calle: dice
   la comparación, la pregunta o la consecuencia. La orden trae una columna «qué dice la voz» llena en todas las filas.
2. **Tope de silencio de voz.** La orden fija el máximo de fotogramas seguidos sin voz (hipótesis de arranque: 1,5 s
   salvo el cierre) y Producción lo mide en `control_de_voz.py` sobre la línea de tiempo, antes del render.
3. **Dato palpable.** Cada dato lleva su equivalencia con algo que el público ya conoce (cuántas Tierras caben, cuánto
   tardaría un avión, cuántos estadios), con la cuenta escrita y la fuente de las dos medidas en la hoja de hechos. Una
   equivalencia sin cuenta comprobada no sale. La cifra exacta va en la tarjeta; la voz dice la equivalencia.
4. **Ritmo medido contra las referencias.** Antes de la orden, el Motor mide en las referencias del dueño los golpes
   por cada 10 s y los segundos por tramo, y la orden fija esos dos números como objetivo. Sin esa medida la orden no
   se emite.
5. **La voz se oye antes de firmar.** Ninguna pieza con voz pasa a firmas sin una prueba de voz de 10–15 s (el gancho
   y una parada) que **el dueño escucha**: es lo psicológico y emocional, que es suyo. Cambiar de motor de voz es
   instalar o gastar: lo decide él con la cotización.
6. **Razón para quedarse.** El gancho abre una pregunta que solo se contesta al final y cada parada la recuerda o la
   sube; la orden la escribe en una línea.

**Sin probar:** ninguno de los seis puntos se ha probado en un video. Los topes (1,5 s; golpes por 10 s) salen de la
medida de las referencias, que aún no está hecha.

### 9b.3 La emoción se ordena con estudio, se escribe en partitura y se mide (2026-12-06)

Pedido del dueño (citas en `REGLAS_CEREBRO.md`, 2026-12-06): el diseño no descansa en su opinión, sino en la
psicología del nicho, en las estadísticas y en la ingeniería inversa de los videos que saltan; el ritmo acelera y
frena según lo que se comunica y provocarlo es tarea del director; el equipo queda capacitado para todas las
emociones y formatos, con calidad de estudio y lógica de producción en masa.

**De qué se alimenta** (todo en `estudios/2026-12-06_*`, y ordenado para consulta en el manual):

| Pieza | Qué da | Dónde |
|---|---|---|
| Psicología del nicho | Por qué mira este público y doce reglas de diseño | `estudios/2026-12-06_psicologia_del_nicho.md` |
| Atípicos de las referencias | Qué videos saltan sobre la mediana de su canal y diez patrones | `estudios/2026-12-06_atipicos_de_referencias.md` |
| Manual de emociones | Una ficha por emoción con sus palancas | `manual/15_manual_de_emociones.md` |
| Bancos | Entradas de voz, música, efectos y gesto, medibles y firmadas una vez | `manual/16_bancos_de_emocion.md` |
| Capacitación | Qué debe saber y firmar cada oficio | `manual/17_capacitacion_por_oficio.md` |
| Partitura emocional | La curva del video, tramo por tramo | `plantillas/partitura_emocional.md` |

**Qué añade la orden del Motor desde ahora** (además de 9b.2):

1. **Lectura del nicho con fecha.** La orden abre con qué busca este público y qué video del género está saltando,
   medido como vistas ÷ mediana de su canal (corte de arranque: 3 veces, hipótesis) y, para emoción provocada, la
   relación «me gusta» ÷ vistas frente a la de un video normal del mismo canal. Un atípico no visto por fotogramas da
   solo hipótesis de título y tema; para leer su curva hay que verlo, y descargarlo lo autoriza el dueño.
2. **La curva pedida.** La orden fija la pregunta abierta, lo que está en juego, cuántas caídas y subidas lleva el
   video (arranque: dos en 60–90 s, a probar contra tres), la emoción del remate y las emociones que no se usan. Es la
   sección 1 de la partitura.
3. **Dato palpable en segunda persona.** Cada cifra lleva equivalencia con un referente que el espectador lleva
   encima (su cuerpo, su paso, un día, una vida, un viaje). «Tu ciudad» solo con el supuesto dicho («si tu ciudad
   mide unos 10 km…»): nunca se finge saber dónde vive. Se dice la dimensión (volumen, ancho o distancia), se usa
   «unos / casi», y la cuenta con sus dos fuentes va en la hoja de hechos. Referentes válidos para todos los países
   del público.
4. **Los tres topes medidos.** Golpes por 10 s (en ráfaga y en respiro), segundos por tramo, y tope de silencio de
   voz y de imagen quieta: salen de medir las referencias del dueño, no de una estimación. Sin esa medida la orden no
   se emite (igual que en 9b.2, punto 4).
5. **La voz sale del banco, no de una prueba pagada.** Corrige el punto 5 de 9b.2: la voz de cada tramo se pide por
   su entrada del banco y se comprueba con medida, dentro de cada línea y **entre líneas** (cuánto cambian rango,
   intensidad, registro y velocidad de un tramo al siguiente; en el piloto las líneas eran tan cortas, menos de 1,5 s de voz en 16 de 22, que no dejan medir ni mover la voz; por eso cada línea de voz dura lo bastante para medirse).
   Generar voz con créditos o cambiar de motor sigue pidiendo el sí del dueño con la cotización.
   **Motor de voz y forma de pedirla (decisiones del dueño, 2026-12-08; `REGLAS_CEREBRO.md`):** para Tin y Tan en
   inglés, Gemini `gemini-3.8-flash-tts` en su nivel gratuito, Tin = Puck y Tan = Kore. La orden pide la voz **por
   guion o pasaje entero en un solo pedido**, los dos personajes juntos, con **un estilo por línea** en inglés (dos a
   cuatro palabras) que sale de la partitura; nunca frase por frase. Se genera por programa, nunca se enlaza una clave
   de pago, y si el servicio falla se cae al respaldo local. Cuota: 10 pedidos al día; el texto se revisa antes de
   generar. La voz va antes del render. Ningún secreto de universo ni dato personal en el texto. La línea infantil,
   el narrador y los otros universos no tienen voz decidida. Estudio: `estudios/2026-12-08_voz_de_nivel_alto_sin_costo.md`.

6. **Tamaño del sujeto y dos topes de quietud** (medida de Producción, 2026-12-06, commit 5e992cc). En el piloto
   un personaje ocupa 14 % del alto del cuadro (4 % en vuelo): a ese tamaño ninguna actuación de cuerpo se ve en un
   teléfono, y la prueba de las poses nuevas dio 100 % de fotogramas «quietos» aun con respiración y vuelo en ciclo. La
   orden fija por tramo el **tamaño del sujeto** (alto del personaje ÷ alto del cuadro; un tramo de emoción no va en
   plano abierto) y **dos topes distintos**: imagen quieta como área del cuadro (castiga el plano abierto) y
   **personajes congelados** (`personajes_congelados_s`: ningún punto se mueve más de 2 px respecto a la cadera en medio
   segundo; piloto: 19 % del tiempo, racha de 5,4 s en el paso de Marte). Los valores salen de las referencias.

**Quién hace qué:** el Motor ordena la curva y los topes con su dato; el director creativo escribe la partitura;
animación, edición, sonido y fotografía firman su columna antes de producir; el analista mide la pieza contra la
partitura; el Creador de personajes llena el banco de expresiones y poses. Los agentes y el método 2 son de
Producción, el método 1 del Generador y las hojas de personaje del Creador: el Motor propone el cambio y cada oficio
lo incorpora a lo suyo.

**Para producir en serie:** los estudios, el manual, los bancos y la capacitación se hacen una vez y se corrigen con
medida; por video solo se escriben la curva pedida y la partitura, y se mide. La partitura tiene copia de forma fija
(`partitura.json`) para que un programa la cruce con la receta y con las medidas; ese programa
(`herramientas/partitura_medida.py`) todavía no existe.

**Sin probar y sin saber:** ninguna regla, umbral ni dosis de los estudios se ha probado en un video del canal;
buena parte de las fuentes de tensión y de calidez son de segunda mano y hay 123 páginas pendientes de abrir
(`estudios/2026-12-06_fuentes_pendientes_de_abrir.md`); no se ha visto por fotogramas ningún atípico; no se sabe
cuánto cuesta en tokens firmar contra partitura. Se prueba primero en una nueva versión del piloto con las reglas 1,
3 y 4 del estudio del nicho (pregunta abierta, ninguna cifra sola, equivalencia en segunda persona), que es lo mejor
respaldado, y esa versión no se produce sin el sí del dueño.

**Primera medida de las referencias (2026-12-07).** El dueño autorizó la descarga; se midieron los cinco atípicos y
el piloto con `herramientas/medir_referencia.py`: `estudios/2026-12-07_medida_de_las_referencias.md`. Topes de
arranque que lleva la orden, **como hipótesis**: golpes de imagen por 10 s con mediana de 3 o más y ráfaga de 12 o más;
la mitad o menos de las ventanas de 10 s sin golpe; racha de imagen quieta de 4 s como máximo; sonido callado el 5 % o
menos del tiempo y 1,5 s como silencio más largo fuera de los escritos; tamaño del sujeto 35–45 % en acción, 50 % o más
en emoción y abierto solo para mostrar escala, con al menos tres tamaños por video. **Sin número todavía:** la voz
(estos cinco casi no tienen narrador) y la imagen quieta por área (no separa al piloto de las referencias). De las diez
piezas de estudio se midieron tres fragmentos de canales oficiales o con licencia (sección 6 del estudio): casi no
tienen voz y confirman los topes.

## 9c. Abaratar sin parar: los ciclos de medida y mejora

> **Origen:** el dueño (2026-12-05), al aprobar las firmas por molde: «Sí apruebo, e incorpora un método para seguir
> viendo cómo hacerlo cada vez más barato; debes sistematizar todo y diseñar los loops necesarios».
> Versión 0.1. Los ciclos son diseño de hoy; ninguno ha dado todavía una vuelta completa.

**Idea.** El costo de un video no se baja opinando: se mide, se ordena de mayor a menor, se ataca **una** partida por
tanda con una meta en número, y se comprueba que el rendimiento no cayó. Lo que funciona se vuelve regla o programa; lo
que no, se retira.

**Dónde vive la medida.** `costos/registro.csv`: una fila por fase de cada video (fecha, tanda, video, oficio, fase,
tokens, créditos, minutos, pasadas, cuánto salió del banco). Lo llena cada oficio al terminar su fase; una celda vacía
es «sin medir», nunca cero. `python video-studio/herramientas/costo_tanda.py [--tanda NN]` da el costo por video, la
comparación con el short 5 (línea base) y las tres partidas más caras. `consumo.md` sigue siendo la bitácora en prosa.

| Ciclo | Cada cuánto | Quién | Qué hace | Qué produce |
|---|---|---|---|---|
| **C1 · Medida** | Cada fase de cada video | Cada oficio | Anota su fila en `costos/registro.csv`. Fase sin fila = fase sin cerrar | El dato |
| **C2 · Cierre de tanda** | Cada tanda | Motor | Corre `costo_tanda.py`, llena `plantillas/cierre_de_tanda.md`: costo por video, las tres partidas más caras y si la mejora anterior cumplió su meta | **Una** mejora para la tanda siguiente, con meta, dueño y forma de comprobarla |
| **C3 · Banco** | Cada video | Producción, Generador y Creador | Lo que se usa por segunda vez (escena, objeto, bloque de texto, paso manual) sube a lo común antes de usarse una tercera | Sube el porcentaje de cada video que sale del banco |
| **C4 · Fallos** | Cada video | El oficio que lo sufrió | Anota el fallo en `metodo/registro_de_fallos.md`. Un fallo que aparece dos veces se convierte en control automático o en campo obligatorio de la orden | Menos vueltas |
| **C5 · Guardarraíl de rendimiento** | Cada tanda, a 7 días | Motor con el Manager de redes | Compara la mediana de la tanda con la línea base del canal. Si un recorte coincide con una caída, se revierte y se prueba otro | Abaratar no cuesta vistas |
| **C6 · Semana del Motor** | Cada semana | Motor | Jueves: barrido y contraste. Viernes: hechos y orden de tanda. Lunes siguiente: los oficios arrancan. Al cumplirse 7 días del último video: cierre (C2 y C5) | Cadencia fija |

**Reglas de los ciclos.**

1. **Una mejora por tanda.** Si se cambian dos cosas a la vez no se sabe cuál bajó el costo. (La tanda 02 ya lleva la
   suya: armar por lote con molde y firmas por molde.)
2. **Toda mejora nace con meta en número y fecha de revisión.** Si en dos tandas no la cumple, se retira.
3. **Se ataca la partida más cara que se pueda medir.** Lo «sin medir» se mide primero: es la primera tarea, no una excusa.
4. **Lo que se abarata nunca es** la calidad de la pieza (controles de `manual/12`), la comprobación de hechos, el filtro
   de políticas, la seguridad, la línea editorial ni el sí del dueño. Condiciones de calidad: sección 9d, Q1 a Q6.
5. **Medidas que se siguen de tanda en tanda:** tokens por video, créditos por video, minutos por video, pasadas de
   animática, porcentaje del video que sale del banco, videos por semana y costo por cada mil vistas a 7 días.
6. **El cierre se le presenta al dueño** como decisión tomada y su razón, con el costo antes y después.

**Línea base (short 5, tanda 01):** 2,9 créditos; ≈ 1,3 M de tokens solo en firmas; 11 pasadas de animática; 0 % del
banco; el resto, sin medir. Contra eso se compara la tanda 02.

**Decisión del dueño que ya rige (2026-12-05): firmas por molde.** Los cinco oficios firman el molde y cada escena
nueva; lo ya firmado lo vigila el control automático. Producción adapta la puerta de presentación (método 2 y método 4).

## 9d. El Motor sistematiza a los tres oficios y vigila costo contra objetivo

> **Origen:** el dueño (2026-12-05): «Tu sistema, luego de definir qué con la investigación, debe sistematizar los
> sistemas del creador de personajes y entornos, generador de prompts y del equipo de producción audiovisual para que
> podamos producir de la manera más barata posible y estar monitoreando qué se puede ir sistematizando cada vez más
> hasta hacerlo lo más barato posible y que consiga los objetivos estratégicos y de monetización».

**Lo principal es sistematizar y repetir en ciclo; contar es el apoyo.** El dueño (2026-12-05): «Está bien
contabilizar, pero el método que considero más importante es sistematizar y loopear». La medida de 9c sirve para saber
qué atacar y si funcionó; el trabajo de fondo es este recorrido, que se le aplica a **cada paso que se repite**:

| Vuelta | Qué pasa con el paso | Señal de que toca la siguiente |
|---|---|---|
| 1 | Se hace a mano y se anota cómo | Se va a hacer por segunda vez |
| 2 | Se vuelve **plantilla** o pieza del banco con parámetros | Se usa en dos videos sin retoques |
| 3 | Se vuelve **programa** que alguien lanza | Da el mismo resultado que a mano en un video real |
| 4 | Se **encadena**: corre solo dentro de una cadena, con un control que frena y avisa | El control atrapa los fallos sin que nadie mire |
| 5 | Se **repite en ciclo**: la salida de un video alimenta el siguiente (banco, hojas de hechos, líneas de voz, entornos) | — |

Cada tanda tiene que dejar al menos un paso una vuelta más arriba. Un paso que lleva dos tandas en la misma vuelta y
sigue costando es el primer candidato de la lista.

**Qué manda.** El Motor tiene dos encargos, en este orden: (1) con la investigación, definir **qué** se produce; (2)
hacer que los sistemas del Creador de personajes y entornos, del Generador de prompts y de Producción lo produzcan
**cada vez más barato**, sin perder de vista el objetivo: entrar al Programa de socios y monetizar. Cada oficio sigue
siendo dueño de su método y construye sus propias herramientas; el Motor lleva el inventario, elige qué se sistematiza
en cada tanda, pone la meta y comprueba el resultado. No construye las herramientas de otro oficio.

**Con qué lo hace.** `costos/sistematizacion.md`: una tabla por oficio (incluido el propio Motor) con cada paso, su
nivel hoy (0 a mano · 1 plantilla · 2 programa · 3 automático con control), su costo, el siguiente escalón y su estado;
el tablero de costo contra objetivo; y la lista ordenada de candidatos.

| Ciclo | Cada cuánto | Qué hace el Motor |
|---|---|---|
| **C7 · Inventario** | Cada cierre de tanda | Pide a cada oficio que corrija su tabla; sube el nivel de lo que se sistematizó y anota lo que apareció nuevo a mano |
| **C8 · Elección** | Cada orden de tanda | Toma de la lista el candidato que ataca la partida más cara medida y lo escribe en la orden como la mejora de la tanda, con su meta (regla 1 de 9c) |
| **C9 · Costo contra objetivo** | Cada cierre de tanda | Llena el tablero: videos por semana, costo por video, costo por mil vistas calificadas, costo por suscriptor y avance hacia el umbral. Si el costo baja y el avance no sube, lo que hay que cambiar es el **qué** (vuelve a 7b), no el cómo |

**Reglas.**

1. **Se sistematiza lo repetido y caro; no lo que se hace una vez.** Antes de pedir un programa, el paso tiene que
   haberse hecho a mano al menos dos veces y tener costo anotado.
2. **Un sistema nuevo se prueba en un video real** antes de darse por bueno, y debe dar el mismo resultado que el paso
   a mano (como hizo Producción con el short 4, byte a byte).
3. **El mismo formato en los dos lados de cada entrega:** la orden del Motor alimenta la hoja del Generador, y la hoja
   del Generador es la receta de Producción. Cada vez que alguien reescribe lo que otro ya escribió, hay un candidato.
4. **El Motor también se sistematiza:** su barrido, su puntuación y su orden están en el mismo inventario.
5. **Barato no es el objetivo; es el medio.** La medida que manda es el avance hacia el umbral por unidad de costo.

**La calidad no se negocia (dueño, 2026-12-05):** «Sistematizar y loopear deben ser diseñados de manera que no se pierda
la calidad que ya te dije que buscamos». La vara es la de siempre: «Estamos produciendo en alta calidad, no amateur»
(`manual/12_controles_de_calidad.md`). Por eso cada escalón de sistematización se diseña con estas condiciones:

| # | Condición | Cómo se comprueba |
|---|---|---|
| Q1 | **Igual o mejor que a mano.** Un paso sistematizado tiene que dar el mismo resultado que el paso manual, o uno mejor | Prueba en un video real contra la versión a mano (fotograma a fotograma, o comparación a ciegas cuando es voz o imagen) |
| Q2 | **Los controles de calidad no se quitan: se suben de vuelta.** Texto, cifras, voz, imagen, color, entrega y marca siguen pasando sus controles bloqueantes; sistematizar un control es hacerlo automático, nunca saltarlo | La pieza pasa los mismos controles que antes del cambio |
| Q3 | **Lo que entra al banco entra firmado.** Una escena, un objeto, una línea de voz o un bloque de texto solo se reutiliza si pasó la puerta en un video real | Firma de los oficios sobre la pieza de origen |
| Q4 | **El molde no puede oler a molde.** Lo que se repite es la estructura que el espectador no ve; lo que ve (hecho, gancho, imagen, remate) cambia en cada video | Dos formas alternadas y una técnica por tanda; revisión de la tanda completa vista seguida, no solo pieza por pieza |
| Q5 | **Una mirada humana por tanda.** Ningún control automático mide si se entiende o si gusta | El dueño o un oficio ve y oye al menos el primer video de cada molde antes de producir el resto |
| Q6 | **Si la calidad baja, el escalón se deshace.** Se vuelve al paso anterior y se anota por qué | Guardarraíl C5 (rendimiento) y los controles de Q2 |

**Q4 es también política de YouTube** (https://support.google.com/youtube/answer/1311392, leída el 2026-12-05): no
monetiza el contenido de IA hecho con plantillas genéricas que den impresión de producción en masa, y sí permite una
serie con los mismos personajes si cada video tiene «a distinct storyline, focus, or concept». Producir por tandas es
compatible solo mientras cada video tenga su propio hecho, su propia historia y su propia imagen. Se suma al filtro 5b.

En la orden de tanda, la mejora elegida lleva dos metas: la de costo **y** la de calidad que no puede empeorar.

## 9e. Formato por bloques: pelea robusta, video largo y Shorts que salen de él

> **Origen:** el dueño (2026-12-05): robustecer las peleas, «si para eso es necesario hacer más largo el video pues
> hagámoslo y del video comenzamos a sacar shorts fuera de contexto para atraer la atención al canal». Estudio:
> `estudios/2026-12-05_peleas_robustas_y_largo_a_shorts.md`. Versión 0.1; nada de esto está medido en el canal.

1. **La calidad de la pelea va primero.** No se saca un molde ni se produce en lote con peleas que el dueño considera
   básicas (Q6). Primero el esqueleto del muñeco y una **biblioteca de jugadas** con parámetros, tiempos, reacción,
   sonido y cámara propios, con entrada y salida declaradas para que el motor encadene solo. Esa biblioteca es el molde.
2. **La unidad de producción es el bloque de pelea** (15 a 30 s, de pose limpia a pose limpia, con construcción, golpe
   fuerte y reacción), escrito como lista de jugadas.
3. **Cada bloque es un Short vertical** que se entiende solo y enlaza al largo con «video relacionado». «Fuera de
   contexto» quiere decir que no necesita la historia, no que quede sin remate (guía oficial de YouTube).
4. **El largo es la suma de bloques con historia** y se renderiza en 16:9: las horas vistas en Shorts no cuentan para
   el umbral de horas del Programa de socios, y un vertical de hasta 3 minutos es un Short.
5. **Se publica primero el largo y después los Shorts**, uno por día.
6. **Escalera de pruebas:** prueba de 3 a 5 s (dos jugadas encadenadas, comparada con lo actual) → piloto de 60 a 90 s
   → largo de historia. Cada peldaño lo ve el dueño antes de subir al siguiente (Q5).
7. **El plan de monetización se recalcula contra el umbral que rige desde el 2027-02-01** (8 000 horas o 20 millones
   de vistas de Shorts, más 1 000 suscriptores) y contra el nivel intermedio; lo hace quien lleva
   `plan_programa_de_socios.md`, con el aviso del Motor.

## 9f. La pelea explica: el golpe es el vehículo del dato

Decisión del dueño (2026-12-05, textual en `REGLAS_CEREBRO.md`): la pelea es un gran atractivo del canal y no puede ser
un adorno ni repetirse. **La pelea se integra a la explicación:** cada golpe hace avanzar el tema.

- **Regla del golpe con consecuencia.** Todo golpe fuerte produce una consecuencia que *es* el dato del video. Ejemplo del
  dueño, para «qué tan grande es el universo»: Tin le da a Duda un gancho ascendente y Duda sale despedido; se aleja del
  planeta, del sistema solar, de la galaxia… mientras Tin y Tan vuelan detrás explicando cada escala. El golpe es la
  cámara que recorre la comparación.
- **Tabla que el Motor entrega con cada tema** (entra en la orden de tanda, por video): `dato o paso de la explicación →
  jugada que lo provoca → qué se ve como consecuencia → qué dice la voz encima`. Si un dato no tiene jugada, o una jugada
  no tiene dato, se quita o se cambia. La voz sigue diciendo la pregunta y el hecho con su fuente; lo que cambia es que
  el hecho llega empujado por la pelea.
- **Jugadas de género.** Se usan los arquetipos de los juegos de pelea famosos (gancho ascendente que levanta, proyectil,
  patada giratoria, agarre y lanzamiento, combo en el aire, rebote contra la pared, remate): son lenguaje común del
  género. **No se copia** el nombre de la jugada, el grito, el efecto de sonido, la pose exacta, la interfaz (barras de
  vida, rótulos de «K.O.») ni los personajes de ningún juego: eso tiene dueño y además cae en el filtro 5b.
- **Cada tema, otra pelea.** Como la consecuencia depende del dato, la pelea toma un tinte distinto en cada video: en
  tamaños, el golpe aleja o agranda; en comparaciones, el golpe pone a los dos objetos lado a lado; en cuentas, cada
  golpe suma uno. Esto es también la condición Q4 (lo que ve el espectador cambia en cada video): el esqueleto y las
  jugadas salen del banco, la consecuencia no.
- **Quién hace qué.** El Motor entrega la tabla dato→jugada. Producción construye la jugada en su biblioteca
  (`banco/DISENO_DE_JUGADAS.md`) con parámetros, para que la siguiente vez salga del banco. El Generador escribe el
  bloque con la tabla. El Creador revisa que la jugada no rompa la ficha de Tin, Tan y Duda (quién pega, quién recibe,
  qué puede hacer cada uno).
- **Hipótesis del equipo, a medir:** que la pelea integrada sube la retención frente a la pelea de adorno. Se compara
  contra los Shorts ya publicados cuando haya lectura de Studio.

### 9f.1 Cómo entra en la producción en masa (acordado con Producción, 2026-12-05)

- **Jugada y consecuencia son dos piezas.** La jugada termina cuando el que recibe queda en un estado (`en_el_aire`,
  `en_el_suelo`…); ahí toma el control la **consecuencia**, que mueve al que recibe, la cámara y los objetos del tema, y
  devuelve en qué estado deja a cada uno para que la siguiente jugada encadene. La jugada sale del banco; la
  consecuencia se elige por tema.
- **Tipos de consecuencia:** `despedido_por_escalas` (el rival se aleja y el fondo cambia de escala), `lado_a_lado` (el
  golpe deja dos objetos juntos), `contador` (cada golpe sube una cifra o una barra de **dato**, nunca de vida),
  `rompe_y_revela` (el golpe rompe algo y aparece el dato), `transforma` (el objeto cambia de estado). Las escenas
  «comparar A contra B» y «un objeto se transforma» de la tanda 02 pasan a ser consecuencias.
- **La tabla del Motor** (anexo B de `plantillas/orden_de_tanda.md`), una fila por dato: n · dato (texto de la tarjeta y
  fuente) · voz (línea, quién, texto, subtítulo) · jugada · pega · recibe · altura · fuerza 1–3 · con (objeto) ·
  consecuencia · parámetros de la consecuencia · objetos del tema · ancla (qué línea dispara el contacto) · estado final
  de Tin, Tan y el rival. El programa de Producción comprueba que los estados encadenan, que la duración cabe en el
  bloque y que **dos filas seguidas no repiten jugada + consecuencia**.
- **Se construye por tanda lo que la tanda usa**, no la docena de jugadas antes. Costo estimado por Producción en
  «pruebas» (1 prueba = lo que costó la prueba del 5 dic; se vuelve número cuando anote tokens en `costos/registro.csv`):
  gancho con parámetros 0,3 · rebote contra pared 0,3 · remate 0,2 · proyectil 0,5 (será **tinta**, dibujada con el lápiz; el lápiz
  nunca es el proyectil ni un arma: es herramienta y firma) · combo aéreo 0,6 · agarre 0,7 · patada giratoria 1,0 con riesgo de que no convenza (el muñeco es de
  perfil): **se deja para el final**. Todo a 0 créditos.
- **Quién hace qué jugada** lo fija `personajes/JUGADAS.md` (Creador): Tan pregunta → abre y coloca (agarre, barrida,
  provoca el rebote, primeros golpes del combo aéreo); Tin responde → cierra (gancho ascendente, remate, último golpe del
  combo); el rival empuja, crece y aparta, nunca remata. Un remate por pelea; termina cuando el rival se borra. De ahí
  salen las columnas «pega» y «recibe» de la tabla.
- **Primer caso, tamaños del universo:** falta el entorno «espacio» con láminas que se encogen (1,5–2), poses de vuelo de
  Tin y Tan (0,4; tocan la ficha → Creador) y cámara que sigue al rival hacia el fondo (0,2): 2,5–3 pruebas. Deja en el
  banco `despedido_por_escalas`, que sirve a cualquier tema de tamaños. Orden real de paradas: planeta → sistema solar →
  Vía Láctea → Grupo Local → universo observable («galaxia» y «Vía Láctea» son la misma parada).

## 9g. Producir o integrar: cuándo se empalma un recurso de fuera

Decisión del dueño (2026-12-05, textual en `REGLAS_CEREBRO.md`): el golpe mejoró mucho, pero la Tierra y el universo
dibujados por el estudio no le gustan. La sistematización tiene que saber **cuándo combinar lo que producimos con lo que
ya está producido fuera**, porque el estudio tiene límites para producir; empalmando recursos de fuera se puede lograr
algo impresionante, bien hecho y bien animado. Va con su pedido anterior: el entorno es gancho indirecto y da sensación
de real.

**La regla de decisión (se aplica a cada pieza del video, en la orden de tanda):**

| Pregunta | Si la respuesta es sí |
|---|---|
| ¿Es identidad del canal? (Tin, Tan, Duda, el lápiz, la tinta, el cuaderno, las jugadas, las tarjetas de dato) | **Se produce.** Nunca se reemplaza por material ajeno |
| ¿El espectador sabe cómo se ve de verdad? (la Tierra, el espacio, una ciudad, un producto, un mapa, un animal) | **Se integra** un recurso real, salvo que no exista con licencia válida |
| ¿Nuestra versión, vista en teléfono junto a la referencia real, se ve más pobre? | **Se integra** |
| ¿No existe fuera, o es una idea que solo se puede dibujar? (lo que nadie ha fotografiado, una metáfora) | **Se produce**, en el estilo del cuaderno |

**Condiciones para que un recurso de fuera entre (todas):**
1. **Licencia** que permita uso comercial y modificación, comprobada en la página del propio recurso (no en la portada
   del sitio). Fila en el registro de licencias: fuente, URL, autor, licencia, fecha de consulta, crédito exigido.
2. Sin marcas, logotipos ni personas reconocibles; sin música ni material que dispare reclamos automáticos.
3. **Transformado, no reutilizado:** encima van nuestros personajes, la pelea, la voz y el dato. Un recurso ajeno nunca
   va solo en pantalla más de un instante (política de contenido reutilizado de YouTube y filtro 5b).
4. **Empalme con oficio:** los personajes se leen sobre el fondo (contraste ≥ 3:1 donde actúan), comparten dirección de
   luz y sombra, y el fondo se mueve con la cámara de la jugada. Si el empalme se nota, no pasa la firma.
5. Descargar archivos de fuera y pagar por recursos necesitan el sí del dueño, por lista y por tanda.

**Sistematizado:** los recursos aprobados entran a un **banco de recursos externos** por tema (espacio, ciudades,
objetos…), con su licencia; la siguiente tanda del mismo tema los toma del banco sin volver a buscar. La orden de tanda
dice por cada pieza «se produce / se integra / del banco». El Motor investiga y propone las fuentes; el Creador decide
el entorno y lleva las licencias; Producción empalma; el Generador lo escribe en el brief.

**Hipótesis del equipo, a medir:** que el fondo real sube la retención frente al fondo dibujado.

### 9g.1 Qué tiene que cumplir un recurso para poder empalmarlo (Producción, 2026-12-05; sin probar todavía)

- **Imagen fija:** JPG o PNG, sin texto, logotipos ni marca de agua; lado corto ≥ 4096 px (ideal 8192, no más). Con
  cada una: dónde vive la parada anterior dentro de ella (ancla) y si es foto, ilustración o simulación.
- **Clip de video:** mp4 a velocidad de cuadro constante, sin texto ni logotipos, 4K si es horizontal, cámara quieta o
  muy lenta, ≈ 6 s como tope por clip. Es lo más incierto.
- **Zoom entre dos imágenes reales:** se puede (empalme tapado por movimiento), con razón en pantalla ≤ 6–8 entre
  paradas; la cifra real de escala la dicen la voz y la tarjeta, no la geometría.
- **Para que no se note:** contraste medido donde actúan (sobre la Tierra iluminada puede fallar: contorno o lado
  oscuro); la imagen entra por movimiento, no por fundido (destellos); el mismo grano, corrección de color y borrón de
  movimiento sobre las dos capas; sin luz realista fingida sobre los palitos.
- **En el espacio actúan sobre el negro**, nunca encima del cuerpo iluminado (Creador, cálculo con tonos típicos, a
  medir al bajar los archivos: sobre negro Tin ≈ 6,7, Tan ≈ 4,3 y el rival ≈ 6,3; sobre océano, nubes o el núcleo de
  una galaxia alguno cae bajo 3:1). El astro o la galaxia ocupa como mucho medio cuadro; no se les cambia el color a
  los personajes ni se oscurece el astro. Detalle por recurso en `entornos_reales/README.md`.
- **Veracidad:** del sistema solar, la Vía Láctea, el Grupo Local y el universo observable vistos desde fuera **no
  existen fotos**; son ilustraciones o simulaciones, y se dice en la descripción (y en pantalla si el filtro lo pide).
- **Costo estimado:** 1 «prueba» para imagen fija con 2–3 paradas, 1 más para clip; el primer caso no pide suelo real.
- **Dónde vive el banco:** `video-studio/entornos_reales/` (Creador): `fondos.json` con tema, tipo, universo, título,
  autor, licencia, enlace y fecha. En el repositorio va solo una **vista** de cada foto (≤ 1920 px de alto); el
  **original** a tamaño de producción (≥ 4096 px) y los videos van fuera del repositorio, y la fila dice dónde.
- **Cómo se ven los personajes sobre un fondo real:** `entornos_reales/README.md`, sección 0.1 (Creador): son recortes
  de papel puestos dentro del lugar — borde blanco de tijera, colores planos sin teñir, sombra de papel; nunca volumen
  ni brillo. Si el contraste no llega, se mueve la figura o se cambia la foto, nunca su color. Sin probar sobre video.

### 9g.2 El ciclo del banco de recursos (autorizado con condición por el dueño, 2026-12-05)

El dueño autorizó la descarga de la lista del espacio y, **si el empalme funciona**, que el equipo descargue o tenga
acceso a bancos de recursos de forma sistemática. Hasta que la primera prueba de empalme pase y él la vea, cada lista
nueva sigue pidiendo su sí. Cuando pase, el ciclo es:

1. **Pedir:** la orden de tanda marca cada pieza «se integra»; el Motor propone fuente ya comprobada (lista de fuentes
   válidas y descartadas, que se relee cada trimestre porque las licencias cambian).
2. **Bajar:** el Creador baja de la ficha original, sin audio, a tamaño de producción; fila en `fondos.json` con
   licencia, crédito, naturaleza y captura. Solo fuentes de la lista válida; una fuente nueva se comprueba antes.
3. **Medir:** contraste de los personajes zona por zona; lo que no llega se reencuadra o se cambia.
4. **Empalmar y firmar:** Producción; el recurso firmado queda «del banco» para las tandas siguientes.
5. **Contar:** cuántas piezas salieron del banco frente a nuevas, y costo en `costos/registro.csv`; el tema que más se
   repite se llena primero.

No entra en el ciclo sin el sí del dueño: pagar por un banco, abrir una cuenta en un servicio y cualquier fuente que
no permita uso comercial y modificación.

## 9h. Guiños vivos: el detalle que conecta con lo que está pasando

Decisión del dueño (2026-12-05, textual en `REGLAS_CEREBRO.md`): los videos **cuidan los detalles**, y el equipo
creativo del Motor tiene que saber conectar detalles con elementos en tendencia, noticias o cosas que generan
controversia, **de forma indirecta**: son ganchos indirectos, igual que el entorno real. Su ejemplo: al salir del
planeta y pasar por Marte, una bandera de SpaceX y un Cybertruck, y se sigue saliendo. Pide un cerebro vivo, que se
esté informando.

**Qué es un guiño.** Un detalle que está en el cuadro y que nadie nombra: no lo dice la voz, no lleva rótulo, no está en
el título. Quien lo reconoce lo comenta, lo pausa o vuelve a ver; quien no, no pierde nada. Dura lo que tarda en pasar.

**Reglas (todas):**
1. **Indirecto.** Nunca es el tema ni se explica. Si hace falta explicarlo, no es un guiño.
2. **Pertinente al lugar.** Vive donde tiene sentido en el recorrido del video (algo de Marte, al pasar por Marte).
3. **No miente.** El canal da datos con fuente; un guiño no puede hacer creer un hecho falso. Dos clases:
   **guiño real** (algo que de verdad está o pasó ahí, con su fuente: es el más fuerte, porque además resiste al que lo
   comprueba) y **guiño de broma** (algo que no está ahí): este va **dibujado en el estilo del cuaderno**, nunca como
   foto ni empalmado como real, para que se lea como chiste. Ninguno de los dos se afirma con la voz.
4. **Marcas y personas: se evoca, no se reproduce.** Silueta y rasgo reconocible dibujados por nosotros; sin logotipo
   oficial, sin sugerir patrocinio ni respaldo, sin caras de personas reales. (Límite propio del estudio, no asesoría
   legal; pasa por el filtro 5b.)
5. **Controversia, de lejos.** El guiño señala que algo existe; no toma partido, no se burla de un grupo, no toca
   tragedias, violencia real, política electoral ni salud. Si la tendencia es de ese tipo, no se usa.
6. **Con fecha.** Cada guiño lleva vigencia. En un video que se va a ver durante meses, la mayoría son de larga vida;
   como mucho uno «de la semana» por video.
7. **Medida.** De 2 a 4 por Short y hasta uno por bloque en el largo; nunca tapan a los personajes ni la tarjeta de dato.

**Precisiones del Generador (2026-12-05), que cierran huecos de las reglas 3 a 5:**
- **La forma también es marca.** Un producto reconocible va de fondo y de paso: no es el centro del plano, no recibe
  golpes, no se muestra fallando, nadie lo usa ni lo promociona; sin nombre ni lema. Una bandera, como banderín genérico.
- **Personas reales, ninguna.** Ni cara, ni silueta, ni peinado, ni frase. El guiño es un objeto o un lugar.
- **La broma nunca va** en el fotograma 0 (es la portada), ni junto a una tarjeta de dato, ni con acabado de foto.
- **No entra:** tragedias, muertes, salud, elecciones y partidos, religión, menores. Parte del público del canal es
  adolescente (dato de Studio, en palabras). Cada guiño pasa el filtro 5b por separado. **Sin comprobar todavía:** si un
  tema controvertido que solo aparece de fondo limita los anuncios; hasta leerlo en la fuente oficial, se evita.
- **Vigencia en el formato largo:** los recortes salen uno por día durante semanas; un guiño de noticia puede caducar
  antes del último. El recorte que sale después de la fecha de vigencia va sin ese guiño.
- **En la orden, por guiño:** qué es, clase, fuente si es real, fecha de vigencia y el renglón del 5b ya pasado.

**El radar de guiños (el cerebro vivo).** `comercial/radar_de_guinos.md` es un banco que se alimenta en el barrido
semanal del Motor (el mismo de la demanda): por cada entrada — el guiño, dónde encaja (lugar o tema), por qué engancha,
el hecho real que hay detrás con fuente y fecha, clase (real o broma), vigencia, riesgo (marca, persona, controversia)
y cómo se hace (se produce o se integra, motor 9g). En cada barrido se añaden los nuevos y se dan de baja los vencidos.
La orden de tanda toma de ahí los guiños de cada video (plantilla, sección 3) y el Generador los escribe como detalle
de cuadro, no como línea.

**Cómo entra en el cuadro (Producción, sin probar):** cada guiño es un «objeto de paso» pegado a su parada (PNG con
transparencia ≥ 512 px, posición, tamaño, capa y clase); se encoge y cruza solo con el alejamiento. Para leerse en
teléfono necesita ≥ 8 % del ancho y ≥ 12–15 fotogramas visibles: cada guiño suma ≈ 0,5 s. No cae sobre la trayectoria
del despedido ni sobre la tarjeta. Costo ≈ ⅓ de «prueba» dentro de la prueba de empalme.

**Quién hace qué.** El Motor mantiene el radar y elige. El Creador dibuja o evoca la pieza y vigila marcas. El
Generador la coloca en el brief sin nombrarla. Producción la pone en el cuadro y continuidad comprueba que no se
afirma. **Cómo se sabrá si sirve [hipótesis del equipo]:** comentarios que mencionan el detalle, repeticiones en la
curva de retención y el «visto frente a deslizado», contra videos sin guiños.

## 9i. Claves de estructura y de número: una segunda lectura que no se publica

Regla del dueño (2026-12-05), para el video del universo y los siguientes: cada video lleva, por debajo, una segunda
lectura indirecta que solo reconoce quien conoce la tradición de la que sale. **Qué tradición es, las palabras del
dueño, el banco de conceptos y la clave de cada video son secretos del universo: viven en la carpeta privada
(`canales/nostalgia-tin-y-tan/universo/`, que no se sube) y no se escriben en ningún archivo de este repositorio,
en ninguna firma ni en ninguna nota a un oficio.**

Lo que sí es método, y por eso está aquí:
1. **Nunca se nombra ni se explica:** ni en voz, subtítulos, rótulos, título, descripción, etiquetas, comentarios del
   canal, notas de dirección ni firmas. La lista de palabras que el programa vigila vive en la carpeta privada.
2. **El dato manda.** Lo que se dice y se muestra como dato es siempre el hecho, con su fuente. Ninguna cifra se tuerce
   para que dé un número. La clave vive en lo que el estudio decide libremente: cuántos elementos se declaran, cuántas
   paradas, cuántos golpes, duraciones, la forma de un plano, el orden, el final.
3. **El plano que cumple una clave no afirma nada** ni contradice la lista de «lo que no se puede decir» del video.
4. **Poco:** por video, una clave de estructura y como mucho dos de número.
5. **En conteos y en la forma del plano; nunca reproduciendo un símbolo, un diagrama reconocible, un nombre ni una letra.**
6. **Con respeto** por la tradición de origen: no como chiste, no pegada al rival como burla, sin prometer nada.
7. **El número se persigue, no se impone** (dueño, 2026-12-05: «no seas rígido en todo si salen 208 fotogramas esta
   bien persigue esa logica pero no límites la acción q eso se puede reflejar de otra forma»). Los números van sobre
   elementos declarados (no sobre lo que trae una foto) y Producción los **mide y reporta** contra `eventos.json`
   (`control_de_forma.py`, por construir): una diferencia pequeña se anota, no frena. Si cumplir el número limita la
   acción, el ritmo o la retención, **manda la acción** y la clave se refleja de otra forma (otra cuenta, otra forma del
   plano). Lo que sí frena siempre es lo de las reglas 1 a 3 y 5.
8. No cambia la puntuación del tema (7b) ni el título, y pasa el filtro 5b como todo lo demás.

**Cómo viaja:** la orden de tanda lleva solo instrucciones ejecutables («N elementos», «el plano final tiene tal
forma»), sin su porqué. El Motor propone la clave y la valida con el dueño; el Generador la coloca; el Creador dibuja;
Producción ejecuta y cuenta.

## 10. El mapa: el estudio como grafo

Idea tomada de Graphify (herramienta que convierte una carpeta en un grafo de conocimiento con un informe que se lee
primero; el dueño vio cómo funciona y le gustó como método de organización). Se adopta **el método**, sin instalar la
herramienta:

1. **Todo lo del motor es un nodo con tipo** (regla, método, personaje, paleta, entorno, efecto, estudio, video, fuente,
   conversación) y **toda relación es una arista con verbo** (usa, sale de, entrega a, bloquea, aprueba, se mide en).
2. **Hay un informe que se lee primero:** `mapa/MAPA.md`. Dice cuáles son los nodos centrales, qué depende de qué, qué
   está pendiente y qué quedó suelto. Una sesión nueva lo lee antes de buscar en archivos.
3. **El grafo se guarda en un archivo** (`mapa/grafo.json`, en formato de nodos y enlaces, el mismo que usa Graphify) y
   el informe se genera con `herramientas/mapa.py`. Se actualiza al cerrar cada video y cuando cambia una regla.
4. **Cada arista dice si es un hecho o una hipótesis**, igual que los sellos del estudio.

**Graphify instalado el 2026-11-26** (el dueño: «Sí, instala Graphify»; paquete `graphifyy` 0.9.121; queda en el guion de
inicio del entorno de la nube, sin probar todavía en una sesión nueva). Hay dos mapas y se usan juntos:

| Mapa | Cómo se hace | Qué da | Qué no da |
|---|---|---|---|
| **Estructural** (`graphify-out/GRAPH_REPORT.md`) | `graphify update video-studio`, ≈ 9 s, sin modelo externo ni costo | Todos los archivos, funciones y encabezados y cómo se enlazan (3.455 nodos y 5.713 relaciones en la primera pasada); consultas con `graphify query`, `explain`, `path`, `affected` | El significado: no sabe que un estudio respalda una regla. Respeta `.gitignore`, así que no ve estadísticas ni el universo |
| **De significado** (`mapa/MAPA.md`) | A mano en `mapa/grafo.json`, se genera con `herramientas/mapa.py` | Las relaciones que importan para decidir: quién entrega a quién, qué bloquea, qué está pendiente | No cubre todo el repositorio |

La pasada de significado de Graphify (leer los documentos con un modelo) pide una clave de API o correrlo como habilidad
dentro de una sesión; no se ha hecho. Solo se sube el informe; el grafo pesa ≈ 14 MB y se regenera.

## 11. Lo que no sé todavía

- **Producción por tandas (9b):** todas las metas de costo y de ritmo son hipótesis del equipo; no hay ninguna tanda
  medida. Falta la respuesta del Creador de personajes y tres decisiones del dueño (firmas por molde, cuánto varía cada
  video, mirar el short 5). Tampoco sé si un lote con la misma forma rinde igual que videos distintos: es lo que prueba la tanda 02.
- Si las conexiones entre videos convierten en regresos y suscriptores: no hay ningún video conectado publicado.
- Cuánto del método sirve para una marca comercial con productos reales (logotipos, precios, promesas de venta): el caso
  de Tin & Tan no tiene nada de eso.
- Si los pesos y los cortes de la puntuación (sección 7b) eligen mejor que la regla anterior: ningún video se ha elegido
  con ella.
- Cuánto baja la puntuación de pago un público de 13 a 17 y cuánto vale el fondo de Shorts por país: el estudio de pago
  lo deja «sin dato».
- Si la escala de D castiga de más lo que despega: en el barrido del 2026-12-05 un «Breakout» confirmado en
  autocompletado en tres países recibió 1 porque su tema era pequeño (`comercial/2026-12-05_barrido_cuatro_rubros_tanda_02.md`,
  sección 7). Se decide con resultados.
- Si el freno de dos videos por nicho nuevo es el número correcto, y si el outlier predice algo en este canal: no hay
  medición propia.
- Si el canal ya tiene en Studio el «research feed» que YouTube anunció el 2026-09-23 (solo confirmado por prensa) y qué
  muestra: lo mira Keter.
- El método de la fuente de nichos que envió el dueño (carrusel del 2026-11-27): solo trae doce categorías con
  estimaciones de NexLev; el método está en una clase aparte que no se pidió. Evaluación: sección 9 del estudio de
  subnichos.
- Cómo se une esto con lo que el dueño llama «Motor generador de contenido» en su otra conversación.
