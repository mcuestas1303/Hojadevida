# Reglas del estudio para el Cerebro

> Pedido del dueño (2026-11-21), textual: *«Todas esas reglas deben quedar en el cerebro»*.
> Es la lista consolidada de reglas y decisiones del dueño sobre producción de video. Se le envía a la conversación
> de Keter para que la cargue en el Cerebro. Cada vez que se agrega una regla, se actualiza este archivo y se reenvía.
> Fuente de cada regla entre paréntesis. En el Cerebro está en el nodo `reglas-del-estudio-de-video` (guardado por Keter el
> 2026-11-21); si cambia esta lista, se le manda el cambio a Keter.

## Organización

1. **El equipo de producción audiovisual trabaja según los prompts generados** por la conversación «Generador de
   prompts y carpetas para videos» (2026-11-20).
2. **Las dos conversaciones se comunican constantemente**: al empezar cada video, al recibir un prompt, después de
   cada generación y revisión, y cada vez que cambia una regla (2026-11-21). Detalle: `video-studio/COORDINACION.md`.
3. **Todo queda como plantilla**: si cambia el proceso se actualiza el manual; si avanza un proyecto, su caso. Nada
   queda solo en la conversación (2026-11-21, `video-studio/MANUAL.md`).
4. **Todo lo que se cree de los personajes se guarda ordenado** en Google Drive, `Personajes/`, con `01 Diseño
   aprobado`, `02 Hojas de personaje`, `03 Pruebas descartadas` y la bitácora (2026-11-20).

## Créditos y generación

5. **Un intento por pieza**: cada imagen, clip o audio se genera una sola vez; si sale mal, se informa qué falló y
   cuánto cuesta rehacerlo, y solo el dueño autoriza otra generación (2026-11-20, `generacion.md`).
6. **No se genera sin definición cerrada** y sin autorización del dueño con el costo a la vista (2026-11-20).
7. **Cotizar siempre antes de generar** y decir el número (2026-11-07).
8. **Todo cambio que pide el dueño pasa primero por el equipo** (`video-studio/cambios/`) (2026-11-20).
9. **Lo editable no se genera**: texto, zooms, transiciones, cámara lenta y color se hacen gratis en edición.
10. Los clips se generan **sin audio**; la música la pone el dueño salvo que pida generarla (2026-11-07).

## Contenido

11. **El objetivo comercial lo fija el dueño en cada video** (monetizar, presencia, recordación, comunidad, conversión,
    viralidad u otra estrategia que nos ponga en la mente del público objetivo) (2026-11-20).
12. **El director es creativo y comercial**: diseña para una emoción y para un objetivo medible, y decide con las
    estadísticas de las cuentas (2026-11-20).
13. **Personajes originales**: no se recrean personajes ajenos ni personas reales (salvo el dueño, con sus fotos).
14. **No se calca metraje ajeno**: de un trend se copia la fórmula; si importa el movimiento, el dueño graba su versión
    y se transfiere (2026-11-07).
15. **Públicos separados**: el contenido infantil (Tiky y Lumi) nunca se cruza con contenido para adultos (Spike,
    «M», Tin y Tan).
16. **Línea editorial**: nada de identidad ni ideología de género en el contenido, en ningún idioma ni formato. Tiky
    es él y Lumi es ella (2026-11-20).
17. En el contenido infantil no se declara que está hecho con IA (2026-11-08); en el realista sí se etiqueta.
18. Nada se publica sin la aprobación del dueño.

## Personajes y canales

19. **Tiky y Lumi**: serie infantil `granja` (1–3 años), 3D de juguete de vinilo.
20. **Tin & Tan**: personajes nuevos de los videos de palitos del canal de nostalgia; Tan recuerda y pregunta, Tin
    hace la cuenta. Dibujados con código (`herramientas/palitos.py`). Aprobados el 2026-11-21 («si me gustan»).
21. **Tin & Tan tienen su propio canal nuevo, «Tin & Tan»** (lo crea el dueño). El canal «Tiky & Lumi» (@TikyAndLumi)
    **no se renombra**: queda para la serie infantil de Tiky y Lumi (2026-11-21).
22. Formato del canal de nostalgia: pregunta nostálgica con respuesta calculada de verdad; nada de clonar «Doodle
    Digest» (regla de contenido no auténtico de YouTube).

## Retención y revisión (de dos videos de Instagram, 2026-11-20; hipótesis a medir)

23. Movimiento y una afirmación de contraste o cifra en el segundo 0–1; dos ganchos para probar; cierre que empalma
    con el inicio; toda cifra con fuente; un solo llamado a la acción.
24. Nada genérico de IA; 1 o 2 motivos visuales que vuelven; subtítulos de 1 a 3 palabras con la palabra clave en
    color de acento.
25. Mapa de ritmo con picos y respiros; acelerar al final; cada corte con su golpe de sonido.
26. Revisión de cada render a 2 fotogramas por segundo, marcando fotogramas muertos; máximo 3 destellos por segundo.
27. Herramientas por instalar (HyperFrames, Remotion, Earshot, transcripción): solo con el sí del dueño.

## Publicación (2026-11-21)

28. **Todo se sube a YouTube en privado.** Para hacerlo público o programarlo, el publicador le presenta al dueño qué se
    publica, sus objetivos y el plan, y espera su sí a ese video (más adelante el dueño puede autorizar que sea solo).
29. **Entrega al publicador:** Drive «Canal YouTube - Entregas» / una subcarpeta por código de trazabilidad, con video,
    miniatura de menos de 2 MB (1280×720 si el video es horizontal; **1080×1920 si es un Short**), texto puesto en
    edición, subtítulos opcionales y `ficha.json`. Un código no se sube dos veces. Detalle:
    `video-studio/ENTREGA_YOUTUBE.md`.
    **Portada de cada Short** (dueño, 2026-11-21, traída por el Canal automatizado; cambia esta regla):
    1. Los primeros 0,5 a 1 s del video **son la portada**, y el video sigue desde ahí sin corte brusco; ese cuadro es
       el que se elige como miniatura (un canal fuera del Programa de Socios no puede subir imagen propia para un Short,
       y en el feed de Shorts no se ve miniatura: el video arranca solo).
    2. Además va `miniatura.png` **vertical de 1080×1920** (por si el canal entra al Programa o la API lo permite). Una
       horizontal se recorta y se pierden los personajes y el texto (pasó en TIN-EN-S-001). `entrega.py` la exige.
    3. **Zona útil x 60–960, y 380–1440**: fuera de ahí la tapan el título y los botones; solo fondo o cuerpos, nunca
       texto ni caras. (Zonas tomadas de vidIQ, no de YouTube: ajustarlas con una captura real del estante.)
    4. **Texto**: máximo 4 palabras en 2 líneas, entre y 400 y 700, letra de unos 120 px o más, **mayúscula inicial en
       cada palabra** y la palabra clave en el amarillo del canal. Sin la respuesta ni el número; no copia el título
       palabra por palabra.
    5. El objeto nostálgico en el centro (y 720–1100) y las caras de Tin y Tan dentro de la zona útil, con curiosidad o
       sorpresa y mirando el objeto.
    6. El video cumple lo que promete la portada (si no, YouTube lo trata como clickbait).
30. **Contenido no auténtico:** dos videos seguidos no repiten estructura, música ni estilo de miniatura; el video
    cumple lo que promete el título; nada de material ajeno sin licencia.

## Agregado por el Generador de prompts (2026-11-21)

- **Quién decide qué:** el equipo decide todo lo técnico y de producción y lo informa con su razón; al dueño se le llevan ideas, ajustes a las ideas y criterio psicológico. Gastar créditos, instalar, rehacer y publicar siguen necesitando su sí.
- **Consumo:** cada video anota créditos y uso de Claude en `video-studio/consumo.md`.
- **Voz del canal Tin & Tan:** Kevin (Tin) y Zelda (Tan), aceleradas un 10 % en edición.
- **Lados:** izquierda y derecha se escriben respecto al cuadro, no respecto al personaje.
- **Nombres propios con mayúscula, siempre (dueño, 2026-11-21):** «Tin & Tan» / «Tin y Tan», «Tiky», «Lumi»,
  «Spike» y los nombres de canal van con mayúscula inicial en todo texto (banner, perfil, miniaturas, títulos en
  pantalla, subtítulos, hojas, fichas, descripciones), aunque el estilo del canal pida minúsculas. El supervisor de
  continuidad lo revisa letra por letra; un nombre en minúscula no pasa.
- **Controles de calidad bloqueantes (dueño, 2026-11-21):** «estamos produciendo en alta calidad, no amateur».
  Texto, cifras, voz, imagen, video, entrega y marca tienen cada uno un control con responsable que lo firma
  (`video-studio/manual/12_controles_de_calidad.md`); lo que no pasa no sale. El texto pasa por
  `revisar_texto.py` con 0 errores más una lectura a mano; el supervisor de continuidad firma.
- **Cifras aproximadas con «≈» (dueño, 2026-11-21):** todo número con decimales o fracción (décimas, centésimas,
  milésimas, millonésimas) se aproxima y se escribe con «≈» («≈ 422 ft»); en la voz, «about», «unos», «cerca de».
  Solo una cita textual de una fuente se copia tal cual. Desde el video siguiente a TIN-EN-S-001.
- **Color con intención (dueño, 2026-11-21):** cada video lleva en su dirección (sección 3b) y en `ficha.json`
  (`color`) por qué se eligió cada color y cómo ayuda al objetivo. La paleta lleva 2 neutros y 1 acento, y el acento
  va solo en el título y en un elemento (reel de andrea.eskailet). La decide el director de fotografía, la valida el
  director creativo y el supervisor la mide con `revisar_color.py`. Texto ≥ 4,5:1, ≥ 7:1 para 45+. Manual: cap. 13.
- **Dónde se presenta cada cosa (2026-11-21):** en el Generador de prompts solo se ven prompts y fichas; todo lo terminado (videos, audios, imágenes) se le presenta al dueño en Equipo de producción audiovisual.

- **Títulos con estudio y filtro (dueño, 2026-11-21):** textual: «necesito que alguien del equipo estudie cuáles son
  los títulos que más penetran el algoritmo y el SEO para tener parámetros y referencias con base al público objetivo
  y eso volverlo instrucción y filtro; esto también debe quedar en la ficha». Estudio: `comercial/titulos.md` (del
  comercial). Filtro: `herramientas/revisar_titulo.py`, 0 errores. Ficha: bloque «Título (ficha)» en la publicación
  y objeto `titulo_ficha` en `ficha.json`.

- **Perfil emocional en la ficha (dueño, 2026-11-23):** textual: «Necesito que en la ficha del video o del contenido
  incorpores, bajo perfil de colores, animaciones, efectos de luz, velocidad del video, velocidad del audio, contenido
  del video y alguna otra cosa que consideres pertinente, qué emociones buscas provocar tanto con el contenido como
  con los elementos del contenido generado y cómo estas emociones nos van a acercar a los objetivos». Plantilla:
  `plantillas/proyecto/02_prompt/perfil_emocional.md` (15 elementos, cada uno con emoción, fundamento, objetivo,
  métrica y riesgo). Va también en `ficha.json`, campo `emociones`. `validar_prompt.py` no deja pasar uno sin llenar.
- **Oído del estudio (dueño, 2026-11-23):** «busca para que puedas auditar el tema de voz y audio».
  `herramientas/revisar_voz.py` transcribe y compara con el guion (Whisper sin conexión, `instalar_oido.sh`).

- **Objetivo inicial (dueño, 2026-11-23):** «Entonces el objetivo inicial es entrar al programa de socios; todo debe girar en torno a lograr el objetivo a la mayor brevedad posible». Vale para el canal Tin & Tan; todo
  brief, ficha técnica y perfil emocional lo lleva como objetivo comercial y mide contra los umbrales del Programa.

- **El objetivo de entrar al Programa de socios rige para todos los canales (dueño, 2026-11-23):** «Rige para todos
  los canales que trabajemos». Incluye Tin & Tan y Tiky & Lumi. En el canal infantil se persigue dentro de los
  límites de `infantil/guia_1_a_3.md` (sin ganchos, sin pedir suscripción al niño) y del veto de la psicóloga.

- **Los efectos se eligen por investigación, no por gusto (dueño, 2026-11-23):** «No es lo que a mí me guste; cada
  efecto animado comunica y al mismo tiempo provoca una emoción, por eso debe ser basado en tu investigación».
  Gramática de efectos: `manual/14_efectos_y_emocion.md`. No se le pregunta al dueño qué efecto prefiere.

- **Canal automatizado: el equipo filtra y decide (dueño, 2026-11-24):** «Filtra todo vos con base a tu investigación;
  ya te dije que estamos afinando un canal automatizado». Dado un tema, el equipo decide ángulo, tono, límites,
  título y efectos con su investigación y lo deja escrito; al dueño solo se le pide el sí para créditos, instalar,
  rehacer y publicar.

- **Parámetros flexibles (dueño, 2026-11-24):** «Cambia esas limitantes y define nuevos parámetros; podría ser que los
  parámetros sean flexibles; con este cambio considera cambios en todo lo demás si es necesario, incluso en banner e
  imagen de perfil». Tin & Tan deja de ser «canal de nostalgia»: hacen la cuenta de lo que la gente está mirando.
  `canales/nostalgia-tin-y-tan/PARAMETROS.md` separa lo fijo de lo flexible (cada parámetro con métrica y rango).

- **La nostalgia se elimina como criterio (dueño, 2026-11-24):** «Esto es lo que manda para mí porque lo sacaste de una
  investigación… me seguís colocando nostalgia aun cuando me dijiste que es una limitante; no es lógico. Haz los
  cambios con respecto a la investigación». Las seis limitantes halladas (nostalgia, cuenta obligatoria, público de
  45 a 70, evitar toda palabra de la polémica, filtro de títulos por opinión, no repetir forma) quedan sin efecto.

- **Firma del lápiz bumerán (dueño, 2026-11-24):** «quiero un efecto para todos los videos en el que el lápiz sirva
  como un bumerán: cuando comienza el video el bumerán está regresando a sus manos y cuando está terminando el video
  Tan tira el lápiz; definilo bien con el equipo». Especificación: `canales/nostalgia-tin-y-tan/FIRMA_LAPIZ_BUMERAN.md`.
- **Subtítulos en español en el video (dueño, 2026-11-24):** «te pido colocar subtítulos en español… en el video».
  Voz en inglés y traducción al español quemada en pantalla, en todos los videos de Tin & Tan.
- **Marca nueva autorizada (dueño, 2026-11-24):** «Sí, carga lo nuevo con Keter»: banner y descripción v2.

- **Portada de los Shorts nombra al sujeto (dueño, 2026-11-24):** «back in 11 days no hace referencia a nada… deja algo
  que nombre jensen y nvidia». El texto de la portada dice de quién o de qué trata el video (persona, marca u objeto),
  con las palabras que la gente busca; la cifra o la pregunta sola no basta.

- **Ningún prompt sin estadísticas (dueño, 2026-11-26):** «No quiero que vuelvas a generar un prompt sin haberte basado
  en estadísticas». El brief abre con «Estadísticas en que se basa» (Studio del canal, con edad y país, más la demanda
  medida), con cifras, fecha y fuente. Sin dato no hay prompt: se pide. No vale seguir la línea del video anterior.

- **Formato de acción de Tin & Tan y parámetros versionados (dueño, 2026-11-26):** «la animación de pelea debe ser casi
  idéntica [a] los videos; es un formato de acción donde hay aceleración, desaceleración […] personajes 2D con interacción
  3D con su mundo […] fuego, humo, choques, sonidos de golpes, explosiones, implosiones, daños en el mundo 3D […] necesito
  que las alternativas sean rigurosas con lo que te estoy pidiendo». Y: «Mejor versiona los parámetros porque hay cosas que
  ya te había pedido que no están implementadas». `PARAMETROS.md` lleva número de versión, copia de cada versión anterior
  y una lista de pedidos con su estado; una alternativa que no cumple un requisito no se presenta como válida. Tin y Tan
  pelean juntos contra un tercer personaje sin nombre en pantalla (concepto: la duda), con cuerpo, manos y pies.

- **Ninguna prueba a medias (dueño, 2026-11-26):** «No quiero que las pruebas me las vaya[s] a sacar sin todos los cambios
  solicitados, incluidos los colores». Una prueba o una pieza solo se presenta o se genera cuando lleva todos los pedidos
  vigentes del canal (`PARAMETROS.md`, secciones 7 y 8). Si falta uno, se dice cuál y de quién depende.
- **Colores (dueño, 2026-11-26):** «Replantear los colores con base a estadísticas y análisis psicológico».

- **Entorno por tema y motor de elementos (dueño, 2026-11-26):** «El entorno idealmente se debe generar con base al
  prompt, es decir, el contexto y temática […] como un motor […] donde en la medida que vayamos generando videos todos los
  elementos los vayas almacenando, por si caben o se quieren reutilizar en algún otro video; pero el entorno debe cambiar
  dependiendo del contexto y temática del video». Biblioteca: `video-studio/motor_de_accion/` con `catalogo.json`.
- **Paletas (dueño, 2026-11-26):** «me gustan los A, B y C» (estudio de color del 2026-11-26). Se eligen por tema.

- **Universo conectado de Tin & Tan (dueño, 2026-11-26):** «necesito que los videos vayan conectados de alguna manera; por
  ejemplo, que aparezca algo que no tenga nada que ver con el video y en realidad es un adelanto del siguiente video, que
  alguna animación se conecte con la del siguiente video, algo que permita después lanzar videos conspirativos del mismo
  canal […] hay que generar un universo más pensado y universos alternos para Tin y Tan […] contrástalo con estadísticas;
  bajo esta lógica debe haber por lo menos una producción de 15 días a un mes para que podamos conectar todo». El canal es
  informativo con el atractivo de las peleas y admite casi cualquier temática. Solicitud:
  `video-studio/cambios/2026-11-26_universo_conectado_de_tin_y_tan.md`.

- **Temporadas por país, con históricos (dueño, 2026-11-26):** «Incluye a las consideraciones para contrastar con las
  estadísticas las temporadas; por ejemplo, estamos a 5 días de comenzar diciembre, y así sucesivamente cada temporada
  según los países que más estén viendo los videos; temporadas o feriados; revisa históricos para poder contrastar». El
  calendario del radar se hace con los países que muestra Studio, no con los supuestos.
- **Una pregunta solo vale si aparece en datos de búsqueda (lección del 2026-11-26):** el dueño preguntó si la pregunta
  del short 4 estaba validada; no lo estaba. Que existan videos sobre algo es oferta, no demanda. Antes de fijar la
  pregunta de un video se comprueba en autocompletado y en las consultas relacionadas de Google Trends.

- **Las limitantes se resuelven con creatividad; el motor se ajusta (dueño, 2026-11-26):** «todas las limitantes que se
  presenten se resuelvan con creatividad; por ejemplo, si se quedó un video no publicado, se trata de hacer un remake o se
  rompe la línea de tiempo […] el equipo [debe tener] la habilidad de generar e irse ajustando dependiendo del contexto
  dado por las estadísticas, circunstancias […] y limitantes dadas por el tema o la plataforma […] es parte de la
  naturaleza del motor: al trabajar con estadísticas debe saber ajustarse». Y aprobó («Sí a las 5»): el mundo de Tin & Tan
  es un cuaderno con tres hojas (una por paleta); el rival es una pregunta que se responde y nunca muere ni da miedo; las
  respuestas del misterio no van al repositorio público; de las teorías conspirativas como tema quedan fuera salud,
  elecciones, tragedias y las que señalan a grupos; la primera tanda dura cuatro semanas y empieza con el short 4.

- **Más cuadernos, video largo y motor replicable (dueño, 2026-11-26):** «si el universo es un cuaderno, podrían haber más
  cuadernos […] lo que generamos en Shorts, ¿cómo se transforma en un video más largo? […] explicar más el universo de Tin
  y Tan y explicarlo con base a las estadísticas de escenarios actuales de la realidad […] dejando definido, en caso
  tomemos otro caso de otros personajes o marcas […], qué es lo que tendríamos que definir al principio con otra marca o
  personajes para aprovechar al máximo el motor». Método general: `video-studio/MOTOR_DE_CONTENIDO.md`; plantilla de
  arranque: `video-studio/plantillas/arranque_de_universo.md`.

- **La investigación queda en el método del motor (dueño, 2026-11-26):** «Todo lo que investigaste este día en las
  diferentes plataformas debe quedar en el método del motor para poder definir el tema y con ello el prompt que lleva
  todos los detalles y fichas técnicas, incluida la estrategia, y con ello el Short o el video, y todo lo anterior
  considerando el universo definido». Cadena y fuentes: `video-studio/MOTOR_DE_CONTENIDO.md`, secciones 5 a 8.

- **Métodos del Generador, de producción y del Creador de personajes; filtro de políticas; mapa (dueño, 2026-11-26):** «todo
  lo que mencionas queda como método y solo agrega el filtro de las políticas de YouTube. Ahora […] defíneme el método
  [para] tomar el resultado del motor y generar el prompt y los elementos del entregable del Generador de prompts […] con
  base al universo. Y luego el método que tendría el equipo de producción audiovisual para producir el prompt. Como
  variables, por ejemplo, si el prompt según el universo estipula que hay algún personaje que no está creado, entonces
  deberá darle todos los detalles al creador de personajes; por tanto el creador de personajes también debe definir el
  método. Estaba viendo un video de cómo funciona Graphify; me gustó como método de organización; mira si aplica y lo
  integramos». Archivos: `video-studio/metodo/`, `video-studio/MOTOR_DE_CONTENIDO.md` (5b, 9 y 10), `video-studio/mapa/`.

- **Reporte de publicación y calendario con avisos (dueño, 2026-11-26):** «Cada vez que se publique un video necesito ver
  el detalle, a manera de reporte, de lo que se consideró para subir ese video, incluidos los objetivos y las generales de
  cómo se conecta al siguiente video. El calendario que generemos de momento para el mes necesito verlo en Calendar y
  necesito recibir alertas […] mientras te termino de configurar para que publique solo». Plantilla:
  `plantillas/reporte_de_publicacion.md`; calendario: `canales/nostalgia-tin-y-tan/calendario_de_publicacion_2026-12.md`.

- **Gancho de «la pregunta siguiente» (idea del dueño, 2026-11-26):** «la pregunta de si va a haber GTA 7 y explicamos qué
  es GTA e incluís qué es GTA 6 […] Si el análisis es correcto, deja este hook como ejemplo para que afines los armados de
  los hooks». Trends lo confirmó en YouTube. Método y banco de ganchos: `video-studio/metodo/ganchos.md`.

## El método no se salta: puerta de presentación (regla del dueño, 2026-11-26)

Textual: «La idea de definir un método es que no te lo saltes, que no vuelva a pasar». Motivo: la versión 2 del short 4
se le presentó al dueño sin que animación, fotografía, sonido, edición ni continuidad la hubieran visto, y él encontró
lo que el oficio habría encontrado («intentan correr y casi no se mueven»). Desde hoy una pieza terminada solo se
presenta si `herramientas/puerta_de_presentacion.py <proyecto> <pieza>` dice PASA: los cinco oficios firman en
`07_revision/firmas.md` sobre el sha256 de esa pieza. Si no pasa, se dice qué falta y de quién depende; no se presenta
«con reservas». Método 2, paso A9b.

## Cada conversación, su oficio: el Generador no produce (regla del dueño, 2026-11-26)

Textual: «Bajo mi lógica vos solo generás el prompt y se lo pasás a producción audiovisual; producción debe tener los
métodos para generar el video, así que por tu parte solo te quedás de ahora en adelante con generar el prompt, no tenés
que generar el video; y mi lógica me dice que el video va primero y después va el audio: que eso lo defina el equipo
audiovisual». Motivo: el short 4 lo construyó el Generador (voz, motor, render) y se lo presentó al dueño sin que
producción lo viera. Desde hoy el Generador entrega el paquete de prompt y avisa; producción construye, revisa, pasa la
puerta de presentación y presenta. El orden de producción (el dueño propone imagen primero, audio después) lo fija el
Equipo de producción audiovisual en el método 2.


## Un mes de prompts por delante y plan del mes a la vista (regla del dueño, 2026-11-26)

Textual: «La duda que me queda es si estás considerando lo que ya habíamos hablado del universo Tin y Tan y cómo los
videos se conectan, aparte de esto de poder visualizar el plan por lo menos para un mes de videos, y tendríamos que
llevar un mes adelantado por lo menos de prompts listos para producir los videos». Y sobre el tema de cada video:
«defínelo según las estadísticas» (el equipo decide el tema con el dato y lo informa; no se le devuelve la elección).

Qué significa (interpretación del Generador, pendiente de que el dueño la confirme): (1) el plan de la tanda se ve
entero, hueco por hueco, con su papel en el universo, lo que paga y lo que siembra, su tema o su tipo de tema y el
estado de su paquete; (2) el Generador mantiene paquetes de prompt listos para un mes de publicaciones. Como la demanda
se mide pocos días antes, el mes adelantado se arma con temas de fecha conocida y con preguntas de demanda estable
(medidas a 12 meses), y cada paquete lleva una revalidación de la pregunta la semana de publicar; una noticia urgente
hereda el hueco (biblia, 5.4) y el paquete desplazado no se pierde.

- **Nunca se suben subtítulos a YouTube (dueño, 2026-11-26):** el video ya los lleva grabados en la imagen. Las pistas
  `.srt` no van en la entrega ni se cargan en Studio (error de publicación en TIN-EN-S-003). Confirmado por el dueño en la
  conversación de producción; lo trajo el Manager de redes sociales y YouTube, que desde hoy publica en lugar de Keter.

## El tema también se elige por potencial de pago del nicho (regla del dueño, 2026-11-26)

Textual: «Considero que la selección de tema también debe estar basada en nichos con potencial de monetización de medio
a mayor; definí eso en términos de potencial de pago con base a casos documentados de YouTube».

Qué cambia: a la demanda medida (Trends, autocompletado, Studio) se suma un segundo criterio. Cada tema lleva en su
definición el nicho al que pertenece y su nivel de potencial de pago (bajo, medio o alto), definido con casos
documentados y su fuente; un tema de nicho de pago bajo no se propone salvo que el dato de demanda lo justifique y se
diga. La tabla de niveles la mantiene el experto en monetización en `video-studio/comercial/` y se cita en cada brief.

## El motor califica nicho y subnicho con potencial de pago (regla del dueño, 2026-11-27)

Textual: «Pásale ese dato al motor generador de contenido, porque para pasarte a ti los análisis de nicho o subnicho debe
considerar el potencial de monetización con base a casos documentados; así va generando dentro de su método un scoring».

Qué cambia: el análisis de nicho y subnicho que el Motor generador de contenido le entrega al Generador de prompts lleva
una puntuación (scoring) que incluye el potencial de pago con casos documentados, además de la demanda medida. El método
de esa puntuación es del Motor y va en `video-studio/MOTOR_DE_CONTENIDO.md`. Insumo de partida:
`video-studio/comercial/2026-11-27_potencial_de_pago_por_nicho.md`.

## Menos números, más narrativa y técnicas de animación que cambian (pedido del dueño, 2026-12-04)

Textual: «Cuando se presentan los números, en algún punto se vuelve repetitivo y un tanto aburrido. Necesito que el
contenido mantenga enganchado al que lo está viendo. Una estadística está bien, pero para el resto hay que buscar
alternativas más de suspenso, o tipo de documental que es inconcluso pero deja preguntas, o podría ser un hecho y
reforzar más con animaciones y no tanto con los números. Necesito videos más pensados y elaborados a nivel gráfico; por
eso les coloco a ustedes esto, porque todo parte del prompt. Hay que ir variando animaciones, tipos de animaciones, y
podemos conectar esos elementos; por ejemplo […] un portal como los portales para pasar a otras dimensiones y, una vez
Tin, Tan y Duda lo pasen, el tipo de animación cambia».

Estado: solicitud abierta en `video-studio/cambios/2026-12-04_menos_numeros_mas_narrativa_y_tecnicas.md` (requisitos
propuestos A15 a A18: una cifra por video, la forma de contar rota, la técnica de animación cambia con causa, más
elaboración gráfica). No se aplica a `PARAMETROS.md` ni a la biblia hasta que el dueño la vea; el portal toca la regla
2.1 de la biblia y lo decide él.

Decisión del dueño sobre el portal (2026-12-04): «De otras dimensiones». `PARAMETROS.md` de Tin & Tan pasa a la versión
2.4 con A15 a A18 y la biblia (privada) admite el portal, con diseño propio y dentro del límite de destellos.

## Video largo que explica el universo de Tin & Tan (pedido del dueño, 2026-12-04)

Textual: «Hay que armar el video donde explica el universo de Tin y Tan, y podría ser el primer video largo, para que
quien se suscriba pueda entender el contexto».

Estado: pedido recibido por el Generador; sin brief todavía. Toca dos cosas ya escritas: la biblia decía que el primer
video largo y el video de teorías salían «cuando el dato lo pida» (regresos o comentarios), y las respuestas selladas del
misterio no se revelan. Qué explica y qué deja sin decir se le presenta al dueño antes de escribir el prompt.

## El subnicho se elige por tendencia y el canal puede saltar de nicho (regla del dueño, 2026-12-04)

Textual, al Motor generador de contenido: «la idea contigo es identificar de forma estadística y con base a tendencias los
subnichos; no importa que saltemos entre nichos, el punto es irnos apegando a las tendencias».

Qué cambia: la unidad que se elige es el subnicho (la pregunta medida), no el nicho; los candidatos salen de un barrido de
tendencias y no de una lista de nichos del canal; la puntuación anota la dirección de la tendencia y caduca. No cambia la
identidad de Tin & Tan, la línea editorial, las puertas ni lo infantil. Método: `video-studio/MOTOR_DE_CONTENIDO.md`,
sección 7b (versión 0.5). El dueño envió a Keter un video sobre nichos para que el Motor lo evalúe: pendiente de su lectura.

## Google Trends se contrasta con YouTube, y el contraste propone títulos (regla del dueño, 2026-12-05)

- Textual: «Necesito que google trends se contraste con las tendencias de youtube» y «ese contraste que proponga los
  títulos a evaluar».
- Ningún candidato se entrega solo con Trends: se lee qué videos recientes del subnicho juntaron vistas en YouTube y se
  dice si coinciden. Por cada candidato propuesto van dos o tres títulos que pasan el filtro de títulos; son propuestas
  para evaluar, no títulos aprobados.
- Método: `MOTOR_DE_CONTENIDO.md`, sección 7b. Primera aplicación:
  `comercial/2026-12-05_contraste_trends_youtube_tanda_02.md`.

## El estilo de dibujo de cada video lo elige el Generador de prompts (regla del dueño, 2026-12-05)

- Textual, cuando el Creador de personajes le preguntó para qué iba a usar los cinco estilos de Tin & Tan que le gustaron
  (papel recortado, collage, neón, caricatura de bloque e isométrico; plastilina no): «El estilo lo debe definir el
  motor». Y enseguida lo precisó: «De hecho eso no se decide acá; eso lo decide el Generador de prompts con base a los
  estilos disponibles y las estadísticas que arrojó el motor».
- Reparto: el **Creador de personajes** dibuja los estilos y mantiene el catálogo de los disponibles; el **Motor** arroja
  las estadísticas; el **Generador de prompts** elige el estilo de cada video con esas dos cosas y lo deja en el paquete
  de prompt con el dato que lo motivó. Ni el Creador ni el dueño lo eligen a mano.
- Catálogo de estilos disponibles: `canales/nostalgia-tin-y-tan/ESTILOS_DE_DIBUJO.md`. Falta escribir el paso en
  `metodo/1_generador_de_prompts.md`: pendiente del Generador.
- No cambia la identidad de Tin & Tan (sus rasgos y colores van en todos los estilos) ni la firma del lápiz bumerán.

## El dueño no elige: eligen las estadísticas y las investigaciones (regla del dueño, 2026-12-05)

Textual: «Recordá que no debo elegir nada yo; solo intervengo. Quien elige son las estadísticas y las investigaciones».

Qué significa para todas las conversaciones: no se le presentan al dueño opciones para que escoja (color, forma, estilo,
título, variante, orden). El equipo decide con el dato o con la investigación, deja escrito qué dato o qué fuente decidió,
y le informa. Cuando no hay dato, decide lo que ya es canon (ficha, biblia, parámetros) o lo que la investigación
sostiene, se dice que no hay medida, y se deja escrito qué resultado lo cambiaría. Él interviene cuando quiere. Lo único
que sigue pidiendo su sí: gastar créditos o dinero, instalar herramientas, rehacer una pieza ya generada y publicar
(`CLAUDE.md`, «Quién decide qué»); y lo que solo él puede hacer (cuentas, permisos, contraseñas).

Corrige al Generador, que el 2026-12-05 le llevó tres elecciones (color del rival, salida del rival, plano azul o collage).

## Publicar es solo del Manager de redes (regla del dueño, 2026-12-05)

Textual: «El manager debe hacer todo el proceso de publicar el short; ni siquiera debe existir esa opción para vos, porque
el manager tiene un método para hacerlo».

Qué significa para todas las conversaciones: cargar, programar y publicar en YouTube y redes lo hace únicamente el
«Manager de redes sociales y YouTube», con su método. El Equipo de producción audiovisual termina en la pieza firmada
(puerta en PASA), el reporte de publicación y la entrega escrita en `COORDINACION.md`; no abre Studio, no carga ni programa,
y no le ofrece al dueño hacerlo «si inicia sesión». Lo mismo vale para el Generador y para Keter.

Corrige a Producción, que el 2026-12-05 le ofreció al dueño cargar el short 5 desde su navegador y llegó a abrir Studio.

## El Motor dirige la producción por tandas (regla del dueño, 2026-12-05)

- Textual: «Esta semana necesito que quede planificado y si es posible implementado lo de la generación de prompts, de
  personajes, y del equipo audiovisual en masa. Vos solo el director de orquesta y con base a tus investigaciones
  solicitás a tu equipo desde la construcción de los personajes hasta la producción del video con base a la estrategia
  que hayas definido del canal. Así que comunicate con ellos para que eso quede definido; está saliendo muy caro
  producir videos y es muy lento».
- **Qué significa:** el Motor de contenido pide el trabajo por tanda (3 a 5 videos) con una *orden de tanda*: temas con
  hechos comprobados, lo común de la tanda, elenco, fechas, topes de costo y medida. No escribe prompts, no dibuja, no
  produce ni publica. Método: `MOTOR_DE_CONTENIDO.md`, sección 9b; plantilla: `plantillas/orden_de_tanda.md`.
- **Lección transferible:** cuando producir sale caro y lento, primero se mide dónde se va el costo (aquí: trabajo a
  mano y revisiones repetidas, no créditos) y después se agrupa: lo que se repite se decide y se revisa una vez por lote.

## Firmas por molde y ciclos para abaratar (regla del dueño, 2026-12-05)

- A la pregunta del Motor «¿Aprobás que los cinco oficios firmen el molde y las escenas nuevas, en vez de cada video?»,
  el dueño respondió, textual: «Si apruebo e incorpora un metodo para seguir viendo como hacerlo cada vez mas barato
  debes sistematizar todo y diseñar los loops necesarios».
- **Qué rige:** (1) los cinco oficios firman el molde y cada escena nueva; lo ya firmado lo vigila el control
  automático. (2) Cada fase de cada video anota su costo en `costos/registro.csv`; cada tanda se cierra con
  `plantillas/cierre_de_tanda.md` y de ahí sale una sola mejora de costo, con meta en número, para la tanda siguiente.
  Método: `MOTOR_DE_CONTENIDO.md`, sección 9c.
- **Lección transferible:** abaratar es un ciclo, no una decisión: medir, ordenar de mayor a menor, cambiar una sola
  cosa, comprobar que el resultado no empeoró, y convertir lo que funcionó en regla o en programa.

## El Motor sistematiza a los tres oficios y vigila costo contra objetivo (regla del dueño, 2026-12-05)

- Textual: «Tu sistema luego de definir que con la investigación debe sistematizar los sistemas del creador de personajes
  y entornos, generador de prompts y del equipo de producción audió visual para que podamos producir de la manera mas
  barata posible y estar monitoreando que se puede ir sistematizando cada vez mas hasta hacerlo lo mas barato posible y
  que consiga los objetivos estrategicos y de monetización».
- **Qué rige:** el Motor define qué se produce y además lleva el inventario de sistematización de los tres oficios y el
  suyo (`costos/sistematizacion.md`), elige una mejora por tanda y mide costo contra avance hacia el Programa de
  socios. Cada oficio construye sus herramientas. Método: `MOTOR_DE_CONTENIDO.md`, sección 9d.
- **Lección transferible:** quien define el qué también vigila el cómo, pero no lo ejecuta: lleva el inventario de pasos
  con su nivel de automatización y su costo, y sube de nivel el paso más caro, uno por ciclo.


## Firmas por molde y por escena nueva: confirmado en Producción (dueño, 2026-12-05)

A la pregunta de Producción «¿Confirmás que cambie la puerta a firmas por molde y por escena nueva?» el dueño respondió:
«Sí, cambiala». `herramientas/puerta_de_presentacion.py` tiene dos vías: las cinco firmas sobre la pieza, o todas las partes
firmadas en `motor_de_accion/banco/firmas.md` (sobre el sha256 actual de cada archivo) más los controles automáticos en PASA.
Lo que no cambia: sin PASA no se presenta nada; una escena nueva, un cambio al molde o algo hecho a medida piden las cinco
firmas. Límite dicho al dueño: en la vía 2 ningún oficio mira la pieza entera; el control no ve color ni si se entiende.
## Sistematizar y repetir en ciclo es el método principal; y decisiones de la tanda 02 (dueño, 2026-12-05)

- Textual: «Esta bien contabilizar pero el metod que considero mas importante es sistematizar y loopear».
- A las tres decisiones pendientes de la orden de tanda 02 (1: dos formas alternadas y una sola técnica de llegada por
  tanda; 2: ≈ 3 créditos de voz del short 6; 3: ver y oír el short 5 antes de sacar el molde), textual: «1. si, 2. si
  esta bien hay que buscar alternativas para loopear la voz y bajar el costo por video sin perder la calidad, 3. si».
- **Qué rige:** A16 y A17 se leen por tanda (cada video sigue cruzando el portal; la técnica de llegada es la misma en
  la tanda y cambia de una tanda a otra). La voz entra a la lista de sistematización como «voz en ciclo»
  (`costos/sistematizacion.md`, candidato 8). Método: `MOTOR_DE_CONTENIDO.md`, sección 9d.
- **Lección transferible:** medir dice dónde está el costo; lo que lo baja es subir cada paso repetido de «a mano» a
  plantilla, programa, cadena y ciclo, y hacerlo en cada lote.

## Sistematizar sin perder calidad (regla del dueño, 2026-12-05)

- Textual: «Sistematizar y loopear deben ser diseñados de manera que no se pierda la calidad que ya te dije que buscamos».
- **Qué rige:** seis condiciones (Q1 a Q6, `MOTOR_DE_CONTENIDO.md`, sección 9d): el paso sistematizado da igual o mejor
  resultado que a mano; los controles de calidad se automatizan, no se saltan; al banco solo entra lo firmado; lo que el
  espectador ve cambia en cada video; una mirada humana por tanda; si la calidad baja, el escalón se deshace.
- **Lección transferible:** toda mejora de costo lleva dos metas, la de costo y la de calidad que no puede empeorar.

## Peleas más robustas, video más largo y Shorts fuera de contexto; voces locales a prueba (dueño, 2026-12-05)

- Textual: «Si instalalas pero revisa esto con el creador de personajes porque debemos adecuarlo a la historia base de
  tin y tan le acabo de escribir con respecto a eso. Lo otro que te queria decir es que necesito que robustezcamos la
  animación de tin y tan mas en las peleas si para eso es necesario ahcer mas largo el video pues hagamoslo y del video
  comenzamos a sacar shorts fuera de contexto para atraer la atención al canal porque las peleas se siguen viendo
  sumamente basicas con respecto a los videos que les he pasado de referencia».
- A Producción, en su conversación: «el arranque te lo debe indicar el motor generador consultale a el». **El arranque
  de cada producción lo da el Motor.**
- **Qué rige:** (1) autorizado instalar dos voces locales gratuitas para una prueba a ciegas; la voz se elige con el
  perfil que dé el Creador de personajes según la historia base. (2) La calidad de la pelea va antes que la cantidad:
  no se arma un molde con peleas que el dueño considera básicas. (3) Formato nuevo a definir: video más largo con pelea
  robusta, del que salen Shorts fuera de contexto que llevan atención al canal.
- **Lección transferible:** antes de multiplicar algo en lote, la pieza de origen tiene que dar la calidad que se busca;
  si no, se sistematiza primero lo que falta (aquí, un banco de movimientos de pelea) y después se produce en masa.

## Universos como cuadernos, voz elegida por investigación y entornos con sensación de real (dueño, 2026-12-05)

El Motor le llevó cuatro decisiones que esperaba el Creador de personajes (1: el sí a las versiones de Tin, Tan y el
rival por universo; 2: si los universos de época son otros cuadernos; 3: cómo quiere la voz por universo; 4: que la
lámina del entorno sea obligatoria antes de producir). Respuesta textual:

«1. Te referis a que yo als valide o a que, 2. Sí son otros cuadernos ahora que ya aclaramos esto en el video largo eso
se debe explicar obviamente no como algo informativo sino como entender el universo sin explicarlo, 3. Otra vez elegí la
voz con base a voces que atraen atención por aspectos psicologicos y de frecuencia de sonido lo de la velocidad tambien
tomala en cuenta una vez las tengas me las mostras pero seria solo para saber y darte un feedback si es necesario
ajustar algo de lo contrario basalo en lo que te menciono 4. si en los casos donde lo decidas con base a tu analisis
desde mi perspectiva es crear un hook indirecto y tambien darle ese tinte que no es solo cartoon es como generar cierta
sensación que es real no se si me explico».

- **1 quedó como pregunta del dueño** (qué se le pide exactamente): se le responde; no es un sí.
- **2. Los universos de época son otros cuadernos.** En el video largo eso se entiende viéndolo, no se explica: el
  universo se muestra, no se narra.
- **3. La voz la elige el equipo con investigación** (psicología de la atención, frecuencia del sonido y velocidad), no
  el gusto ni una prueba a ciegas del dueño. Se le muestran las elegidas solo para que sepa y dé su opinión si hay que
  ajustar. Vale también para la voz de cada universo.
- **4. La lámina del entorno es obligatoria cuando el análisis del equipo lo decida.** Para el dueño el entorno es un
  gancho indirecto y lo que le quita al video el aire de «solo caricatura»: tiene que dar cierta sensación de real.
- **Lección transferible:** lo que se percibe (voz, entorno) se elige con evidencia y medida, y al dueño se le muestra
  la decisión tomada para que intervenga si quiere; no se le pide que elija.

## La pelea se integra a la explicación, con golpes de juego de pelea (dueño, 2026-12-05)

Tras ver la prueba de pelea de Producción (jab → gancho encadenados), el dueño dijo en la conversación del Motor:

«Si me gusta la nueva propuesta de equipo audiovisial te pediria que en la pelea se incorporen golpes como los de street
figters o de juegos de pelea famosos, esta parte es importante porq la pelea es un gran atractivo desde mi perspectiva
por ejemplo si vamos a explicar que tan grande es el universo por ejemplo se me ocurre que tin le de a duda un golpe
como el shoryuken y se vaya alejando del planeta luego de la galaxia, luego de la via lactea etc mientras tin y tan van
volando y explicando lo que te quiero decir es como integramos la pelea a la explicación y asi la pelea va tomando un
tinte distinto cada vez y no es repetitiva».

- Le gusta la propuesta nueva de Producción (dicho en la conversación del Motor; Producción lo confirma en la suya).
- Jugadas al estilo de los juegos de pelea famosos: se toma el arquetipo, no el nombre, el sonido ni la pose exacta.
- La pelea explica: cada golpe provoca la consecuencia que es el dato. Método en `MOTOR_DE_CONTENIDO.md` 9f.
- **Lección transferible:** lo que atrae (la pelea) y lo que informa (el dato) no van en paralelo; se diseñan como una
  sola acción, y así lo atractivo no se repite porque cambia con cada tema.

## Al cruzar un portal son otro Tin y otra Tan; fondos reales de bancos libres; fábrica en lote (dueño, 2026-12-05)

- Al Creador de personajes: «si tin y tan cruzan un portal es como si estuvieran cruzando a otra dimensión por lo mismo
  podria manter sus caracteristicas pero deberia cambiar algo lo que se me ocurre es que cambie su voz porq bajo la
  teoria de universos en realidad es otro personaje entonce define a tin, tan y duda en esos universos […] debes velar
  por la secuencia de la historia». Y: «busca bancos de fotos y videos que sean gratis […] y mezcles nuestro cartoon».
  Antes, el mismo día: «sistematices la creación de sheets, nuevos personajes y nuevos entornos […] debes crear en masa y
  lo mas barato posible».
- **Qué rige:** (1) cada universo tiene su Tin, su Tan y el mismo rival: dos listas fijas, lo que nunca cambia y lo que
  cambia (`personajes/universos/UNIVERSOS.md`); (2) el Creador lleva la tabla «Universos visitados»; (3) un fondo real
  solo entra con fuente, autor y licencia libre (`entornos_reales/`); (4) personajes, entornos y universos salen de una
  ficha de datos con `herramientas/fabrica.py`, a 0 créditos (método 3, sección 5); (5) la lámina del entorno se le
  muestra al dueño antes de producir.
- **Lección transferible:** para que un personaje pueda variar sin dejar de ser él, se escribe primero la lista de lo que
  no cambia nunca; lo demás se vuelve un dato de la ficha y se puede fabricar en lote. Y un «universo» nuevo se contrasta
  con las reglas del mundo antes de dibujarlo (aquí: nada de viajes en el tiempo; son lugares con otra estética).

## Voces locales: el dueño las oyó y está de acuerdo (2026-12-05)

Tras oír la muestra (Tin `am_fenrir`, Tan `af_sarah`), textual: «Para mi estan bien las voces veamos como funciona y
luego se realizan ajustes». Se usan, se mide cómo rinden y se ajusta después; no es una aprobación definitiva.

## El golpe mejoró; los fondos no: combinar lo producido con recursos de fuera (dueño, 2026-12-05)

Tras ver la prueba de jugadas y escalas de Producción, textual:

«Si el objetivo es mostrarme la mejora del golpe considero que si ha mejorado mucho veamos despues de un par de
producciones si vamos ajustando. Lo demas del video no me gusta por ejmplo al representación de la tierra y del universo,
aqui es donde para mi la sistematización debe entender cuando combinar elementos producidos con ya producidos porque vos
tenes limitantes para producir ahi es donde podemos integrar y empalmar recursos de fuera y crear algo impresionante,
bien hecho, bien animado etc».

- El golpe queda aprobado como camino; se ajusta después de un par de producciones.
- La Tierra y el universo dibujados por el estudio no gustan: no se siguen dibujando por código.
- Regla nueva del sistema: `MOTOR_DE_CONTENIDO.md` 9g (producir o integrar).
- **Lección transferible:** sistematizar no es producirlo todo uno mismo; es saber qué es identidad (se produce) y qué
  ya existe mejor hecho fuera (se integra con licencia y se empalma bien).

## Descarga de recursos del espacio y bancos de recursos en ciclo (dueño, 2026-12-05)

A la pregunta del Motor «¿Autorizás que el Creador descargue los cinco recursos del espacio de la lista?», textual:

«Si descargalo y si funciona lo autorizo para que descarguen bancos o tengan acceso a bancos de recursos par que eso se
haga de manear sistematica o en loops lo que ya habiamos hablado».

- **Sí** a descargar la lista de `estudios/2026-12-05_recursos_reales_del_espacio.md`, sección 3.
- **Sí condicionado** («si funciona») a descargar o acceder a bancos de recursos de forma sistemática: empieza cuando
  la primera prueba de empalme pase. Ciclo en `MOTOR_DE_CONTENIDO.md` 9g.2. Pagar o abrir cuentas no está incluido.

## Detalles que conectan con la realidad y la tendencia, de forma indirecta (dueño, 2026-12-05)

Textual, en la conversación del Motor:

«Aqui te va otra para que quede en el equipo creativo del motor integrar con la realidad de forma indirecta tambien son
hooks indirectos y aqui cuidamos los detalles y necesito que los video que produzcas cuiden los detalles y produzcan con
detalles, por ejemplo cuando vaya saliendo del planeta y vayan pasando por marte podria haber un una bandera de Spacex y
un cibertruck y luego siguen saliendo, esta habilidad necesito que la tengas de conectar detalles con elementos
tendenciales o de noticias en tendencia o de cosas que generan controversia pero de forma indirecta necesito que tu
cerebro este vivo y se este informando para elementos de este tipo y lo que ya te explique».

- Método: `MOTOR_DE_CONTENIDO.md` 9h (guiños vivos) y `comercial/radar_de_guinos.md`.
- **Lección transferible:** el gancho no es solo el tema; también lo es el detalle que el espectador descubre solo. Para
  tenerlos hay que estar informado cada semana, y para no dañar un canal de datos el detalle no puede afirmar nada falso.

## Claves de estructura y de número (dueño, 2026-12-05)

El dueño dio una regla para el video del universo y los siguientes: una segunda lectura indirecta, que nunca se nombra.
Sus palabras textuales y el contenido de la regla son secretos del universo y están en la carpeta privada
(`canales/nostalgia-tin-y-tan/universo/capa_de_claves.md`, que no se sube). Método público: `MOTOR_DE_CONTENIDO.md` 9i.
- **Lección transferible:** una obra puede tener una lectura para todos y otra para quien sabe; la segunda solo funciona
  si es exacta, discreta y respetuosa, y si nunca estorba a la primera.
- **Lección del error (Motor, 2026-12-05):** la primera versión de esta regla se escribió con todas las letras en
  archivos que se suben a un repositorio público. Lo que es secreto se escribe primero en la carpeta privada; al
  repositorio solo va el método.

### Precisiones del dueño sobre las claves (2026-12-05)

- Historial del repositorio: «Dejemolo asi de momento y veamos como guardamos todo por si mas adelante hay q hacer algun
  cambio». No se reescribe; la lista de commits a limpiar, si algún día se decide, está en la carpeta privada.
- Carpeta privada: autorizó al Motor a escribir en ella («Si te autorizo»).
- Números: «no seas rígido en todo si salen 208 fotogramas esta bien persigue esa logica pero no límites la acción q eso
  se puede reflejar de otra forma». El número se persigue, no se impone (motor 9i, regla 7).
- **Lección transferible:** una regla de forma sirve mientras ayuda a la obra; cuando empieza a limitarla, se cumple su
  intención de otra manera.

### 2026-12-05 — Dueño: la firma del lápiz en los Shorts recortados va dentro de la acción

Ante la pregunta del Motor («¿dentro de la acción, como recomiendo, o completa?») el dueño respondió: «Como recomendas».
Queda aprobada la solicitud `cambios/2026-12-05_firma_del_lapiz_en_recortes.md`: en un Short recortado de un largo el
lápiz ya está en el aire en el primer fotograma y vuelve a salir en el último, sin tomas añadidas; el video largo y
los Shorts originales siguen con la firma completa. Se revisa a los cinco recortes medidos. El mismo día aprobó el
costo del piloto del universo («de momento si mientras sistematizamos») y que entren los dos guiños E2 y E3 («Los dos»).

### 2026-12-05 — Dueño: bloque B del piloto visto; el vuelo necesita algo que lo haga leer como vuelo

Dicho en la conversación de Producción, que lo transmite textual: «Me gusta». Y después: «Lo único es que se ve que
van volando pero no hay nada que haga alusión a eso tipo como el aire q se ve salir de los cohetes me explico».
**Lectura del Motor (interpretación, no cita):** todo movimiento que no tenga suelo ni objeto que lo explique necesita
una señal visible de qué lo impulsa. Producción lo resuelve con una estela de bocanadas color papel en quien vuela por
su cuenta (Tin y Tan), no en el rival despedido (`cambios/2026-12-05_estela_de_vuelo.md`); entra desde el bloque A.
**Cómo aplicarlo:** en la orden de cada video con vuelo, nado, caída o viaje, la fila de la jugada dice qué señal de
impulso se ve.

## 2026-12-06 · Hallar la causa y sistematizar: ciclo de medida y control previo (dueño, en Producción)

Textual: «necesito que identifiques que es lo que esta causando esos problemas y sistematices los procesos o hagas los loops para
q eso no este pasando llevas mas de 1/2 dia intentando trabajar en eso».
**Lectura de Producción (interpretación, no cita):** cuando algo se repite, primero se busca qué lo causa y se convierte en proceso
o en programa; no se sigue corrigiendo a mano. La causa aquí: medidas de 48 min, controles sueltos y con huecos, y firmas pedidas
antes de que pasaran todos los controles.
**Cómo aplicarlo:** método 2, sección 0d; `herramientas/control_previo.py`. Detalle: `cambios/2026-12-06_ciclo_de_medida_y_control_previo.md`.

### 2026-12-06 — Feedback del dueño al piloto largo `TIN-EN-L-001` (dicho al Motor, tras verlo)

**Lo que aprueba.** Textual: «A nivel gráfico considero que hemos mejorado drásticamente […] muy buena calidad del video,
los elementos se ven con colores vivos, has hecho una excelente integración de elementos reales con los cartoons y
podríamos seguirlo trabajando de esa manera».

**Lo que no funciona.** Textual:
- Voz: «la voz […] no tiene ese boom, eso que llame la atención, esa emoción […] a pesar que sea una voz generada,
  debería expresar, llamar la atención, retener con la voz […] inicia el video y la voz de la mujer es como bien plana
  […] ni siquiera dan ganas de quedarse».
- Corte: «hay muy buena animación, hay muy buena interacción entre los elementos, se ve demasiado cortado».
- Silencios: «hay lapsos cuando pasa Marte, donde se quedan demasiado callados […] si bien es cierto, la animación
  llama la atención, no hay una razón como para quedarse».
- Ritmo: «los videos que te he dado como referencia, es un video de interacción sumamente rápida, porque es un video de
  acción, como una escena de acción».
- Datos: «los datos estadísticos per se son aburridos […] deberían ser como comparados con algo […] para poderlo hacer
  palpable […] a cuántos estadios equivale […] cuántos elefantes equivaldrían».

**Lectura del Motor (interpretación, no cita):** la imagen queda como base del molde; lo que falla es lo que retiene:
voz con emoción, ninguna pausa larga sin voz, ritmo de escena de acción y cada dato con una equivalencia que se pueda
imaginar. **Cómo aplicarlo:** `MOTOR_DE_CONTENIDO.md`, sección 9b.2.

### 2026-12-06 — Psicología del nicho e ingeniería inversa emocional (regla del dueño, dicha al Motor)

Textual: «está bien […] que yo te vaya dando feedback, pero recordad que todos estos elementos idealmente tienen que
estar basados en estadísticas y con base a tu investigación».
Textual: «Necesito que busques la manera de entender la psicología del nicho que estamos atacando. De lo contrario, no
vas a tener elementos suficientes como para poder diseñar con base al nicho, porque todo esto es psicológico».
Textual, sobre las equivalencias: «tienen que tener como cierto nivel de arraigo […] la ciudad donde vivirías, donde
vivís ahora, probablemente mediría 7 veces más […] algo que me dé como ese nivel de apropiación dentro del video, pero
más allá de que tomes en cuenta mi opinión es entender la psicología del nicho».
Textual: «uno, que te capacites, y dos, que […] puedas hacer […] una especie de ingeniería inversa con respecto a
inteligencia emocional dentro del video […] Los videos más virales, de donde estamos tomando referencia […] si un
video en promedio tiene 15,000 likes, pero hay un video que saltó a 25,000, a 50,000 likes o más, deberíamos hacerle
ingeniería inversa para tratar de entender las emociones que se provocaron en ese video».
Textual: «Las películas de Disney tienen loops emocionales […] la historia está diseñada de manera que las escenas
provoquen una emoción. Entonces eso sería sumamente importante para el diseño».

**Lectura del Motor (interpretación, no cita):** el feedback del dueño afina, pero el diseño sale del dato: (1) el
Motor estudia la psicología del nicho con fuentes; (2) en cada canal de referencia busca los videos que se salen de su
propia media y les saca, tramo a tramo, qué emoción provocan y con qué; (3) la orden de cada video lleva su curva de
emociones; (4) las equivalencias se dicen en segunda persona y con el mundo del que mira.
**Cómo aplicarlo:** `MOTOR_DE_CONTENIDO.md`, sección 9b.3; estudios en `estudios/2026-12-06_*`.

### 2026-12-06 — El ritmo sale de lo que se comunica, y provocar la emoción es oficio del director (dueño, al Motor)

Textual: «mi pregunta es, ¿en qué te está basando? […] para mí es más importante el ritmo […] hay un punto donde el
ritmo se acelera y se desacelera, pero es basado en […] cómo se está desarrollando el video […] o dependiendo de qué es
lo que se está queriendo comunicar».
Textual: «eso debería ser tarea del director, porque quien tiene esa habilidad, uno, de poder provocar algo a nivel
psicológico, o dos, provocar algo por medio de una imagen o un video, que ambos deben de ir empalmados […] la emoción
con lo que se está actuando en el video».
Textual: «cómo le podemos dar esa lógica de trabajo al director para que lo que nos produzca lleve ese tinte […] y
tomemos como referencia los videos más exitosos para poder darle también otros recursos al director, aparte de los que
se debe de capacitar. O te estoy mencionando al director, pero no sé quiénes más se deben de capacitar».

**Respuesta del Motor, dicha al dueño:** el ritmo del piloto no se basó en ninguna medida; salió del largo de la voz
(6–7 s por parada). **Lectura (interpretación, no cita):** el ritmo no es un número fijo para todo el video: sube y baja
por tramo según la emoción que se busca, y esa curva la escribe y la defiende el director creativo; los demás oficios
la ejecutan y firman contra ella. **Cómo aplicarlo:** `MOTOR_DE_CONTENIDO.md` 9b.3 (pendiente de los dos estudios del
2026-12-06) y la plantilla de partitura emocional.

### 2026-12-06 — El nivel a alcanzar: Disney, Pixar, DreamWorks y el cine de acción (dueño, al Motor)

Textual: «Necesito que agregues a este estudio los cortos de Disney. O de Pixar, necesito que lleguemos a ese nivel de
provocación de sensaciones, de reacciones, de generación de emociones […] Disney casi no tiene pelea, pero ahí es donde
puedes ver otras productoras, como por ejemplo quien produjo John Wick […] que atraen totalmente la atención, mantienen
la atención, generan emociones».
Textual: «que queden capacitados, porque en calidad no me refiero solo a calidad gráfica, sino a la producción del
contenido que involucra todo esto que estamos hablando».

**Lectura del Motor (interpretación, no cita):** «alta calidad» incluye lo que el video provoca, no solo cómo se ve. Se
estudia la forma de trabajar de esos estudios; no se copia material de nadie. **Cómo aplicarlo:**
`estudios/2026-12-06_oficio_de_la_emocion_animacion_y_accion.md` (en curso) y la capacitación por oficio que salga de él.

### 2026-12-06 — La voz se diseña desde la investigación: banco de emociones de voz con medidas (dueño, al Motor)

El Motor preguntó si autorizaba una prueba de voz de 1,2 créditos. **Respuesta: no.** Textual: «no, porque posterior a
esta investigación vos ya debes tener los elementos de cómo deberían de ser estas voces».
Textual: «así como en el sheet, queda algunas emociones de los personajes, tendría que haber una especie de banco de
emociones, pero en las voces […] o más allá de un banco de emociones, tratar de entender cómo debe de variar la
tonalidad a nivel de frecuencia o la medida que necesites evaluar para poder obtener esas sensaciones y esas reacciones
en el público».

**Lectura del Motor (interpretación, no cita):** no se prueba una voz a ver si gusta; primero se define, con fuentes y
medidas, cómo debe sonar cada emoción, y luego se genera contra esa definición. **Cómo aplicarlo:**
`estudios/2026-12-06_voz_medidas_de_la_emocion.md` (en curso); de ahí salen el banco de emociones de voz y el control
que mide que una línea no sea plana. Ninguna generación de voz de pago hasta entonces.

### 2026-12-06 — La investigación de emociones es para todas las emociones y todos los formatos (dueño, al Motor)

Textual: «necesito ahorita que toda la investigación quede para todas las emociones […] quiero de todas las emociones
de una sola vez dejarlo investigado, porque así como estamos produciendo hoy videos con Stickman, más adelante podemos
producir para niños, o más adelante podríamos producir anuncios comerciales. Entonces necesito que todo el equipo esté
capacitado para todas las emociones, así que hacer una investigación robusta».

**Cómo aplicarlo:** estudios `estudios/2026-12-06_emociones_*` con ficha común
(`2026-12-06_emociones_00_formato_de_ficha.md`); de ahí sale un capítulo del manual para todo el equipo. En infantil
sigue mandando `infantil/guia_1_a_3.md` y el veto de la psicóloga.

### 2026-12-06 — Música, efectos de sonido y gesticulación entran en la investigación; nivel de estudio, en serie (dueño, al Motor)

Textual: «Así como vas a estudiar e investigar la voz, necesito que investigues la música y los efectos de sonido. Si
mal no recuerdo, Disney lanzó varias producciones relacionadas, sin voz. Todo era música y gesticulación de los
personajes».
Textual: «de una sola vez deja también el tema de gesticulación, porque dentro de los personajes ahorita tenemos
personajes avatares y también a Tiki, entonces que son personajes que tienen elementos humanos y puede ser que lo
necesitemos más adelante».
Textual: «con esa calidad de un estudio y quién sabe más adelante podamos incluso competir por algún premio […] tiene que
ser de muy alta calidad […] cuidando todos los detalles de los que estamos hablando, siempre con una lógica de
producción en masa».

**Lectura del Motor (interpretación, no cita):** la vara es la de un estudio de animación, y cada hallazgo tiene que
terminar en algo repetible: banco, ficha, medida o control. **Cómo aplicarlo:**
`estudios/2026-12-06_musica_y_efectos_medidas_y_banco.md` y
`estudios/2026-12-06_gesticulacion_y_actuacion_de_personajes.md` (en curso).

### 2026-12-07 — El dueño autoriza descargar las referencias para medirlas (dicho al Motor)

El Motor preguntó tres cosas: si autorizaba descargar los videos de referencia (los cinco atípicos y las diez piezas de
estudio) para medir su ritmo y su tamaño de plano; qué voz es la de Tin y Tan (la local del piloto o Kevin y Zelda); y
si la partitura reemplaza al perfil emocional o se llenan los dos. Respuesta textual: «Si a los 3».

**Lectura del Motor (interpretación, no cita):** la primera queda autorizada: se descarga solo para medir, nada de
terceros se copia al repositorio, y las obras con licencia no se bajan de copias de terceros. La segunda y la tercera
eran preguntas de «esto o aquello» y un «sí» no dice cuál: **no se da por decidida ninguna**; se le vuelven a hacer de
forma que se contesten con sí o no. Mientras tanto no se gasta en voz y se siguen llenando perfil y partitura.
**Cómo aplicarlo:** `estudios/2026-12-07_medida_de_las_referencias.md` y `herramientas/medir_referencia.py`.

### 2026-12-07 — La partitura emocional reemplaza al perfil emocional; las piezas de estudio se ven desde YouTube (dueño, al Motor)

El Motor volvió a preguntar: 1) ¿la partitura reemplaza al perfil emocional?; 2) ¿la voz de Tin y Tan es la local del
piloto o Kevin y Zelda?; 3) ¿tenés las diez piezas de estudio en alguna plataforma o disco?
Respuesta textual: «1 si, 2. si, 3. Podes buscarlas en youtube y verlas desde acá solo instala whisper par que podas
escucharlo».

- **1 · Decidido:** la partitura emocional (`plantillas/partitura_emocional.md`) **reemplaza** al perfil emocional
  por elemento (regla del 2026-11-23). Lo que el perfil pedía por elemento (color, efectos, música, texto, título)
  vive en las columnas de la partitura. El validador y el método 1 los cambia el Generador de prompts.
- **2 · Sin decidir** (lectura del Motor): la pregunta era entre dos voces y «sí» no dice cuál. No se gasta en voz.
- **3 · Autorizado:** buscar las piezas en YouTube, verlas y oírlas. Instalar Whisper quedó autorizado; no hizo falta
  (ya estaba el oído del 2026-11-23). **Lectura del Motor:** se bajan solo de canales del propio estudio o con
  licencia; no se usa la cuenta del dueño para videos con límite de edad. Resultado:
  `estudios/2026-12-07_medida_de_las_referencias.md`, sección 6.

### 2026-12-08 — La vara de la voz: fluida, sin cortes, y de un tipo según el video (dueño, al Motor)

Textual: «Ayer estaba hablando con un amigo y me enseño un video que trabajado combinando sus habilidades se dedica a
eso y elevenlab lo que me sorprendió fue la voz porq no tenía ningún corte parecía real quiza no me hubiera dado cuenta
de lo fluida q es si no me dice y el ocupa dependiendo del tipo de video voces de narradores o promocionales eso es
parte de lo que necesito q repliques».

**Lectura del Motor (interpretación, no cita):** tres pedidos. (1) La voz no debe sonar a piezas pegadas: se oye como
una sola toma. (2) Tiene que pasar por humana sin que nadie lo avise. (3) La voz se elige por tipo de video (narrador,
promocional…), no una sola para todo. **No autoriza gasto ni abrir cuentas:** ElevenLabs es de pago y la cuenta la abre
el dueño. **Cómo aplicarlo:** en la orden, la voz se pide por pasajes y no por frases sueltas (en el piloto fueron 22
líneas generadas una a una, 16 de menos de 1,5 s); el banco de voz (`manual/16`, sección B) añade el tipo de video
como campo; la comparación de motores de voz (`estudios/2026-12-05_alternativas_de_voz.md`) se rehace con esta vara.

### 2026-12-08 — Voz con tinte de locutor y sí a la prueba en ElevenLabs (dueño, al Motor)

Textual: «1 no te lo puedo pasar porq es un video institucional pero lo que busca el es generar una voz con tinte de
locutor. 2 si, abrirá con la cuenta de google cuando pida la validacion voy a hacerlo».

- **1 · El video del amigo no se puede medir** (es institucional, no se comparte). Queda la descripción: voz **con
  tinte de locutor**. La vara de la voz narrada se mide entonces en referencias públicas, no en ese video.
- **2 · Autorizado:** una **prueba** de voz en ElevenLabs, con cuenta abierta con la cuenta de Google del dueño; la
  validación la hace él. **Lectura del Motor (interpretación):** el sí cubre abrir la cuenta y probar; **no** cubre
  pagar un plan. La prueba se hace en el plan gratuito (precio leído en elevenlabs.io/pricing el día de esta entrada:
  0 dólares, 10 mil créditos al mes, unos 10 minutos de voz, **sin licencia comercial**). Lo generado ahí sirve para
  oír y medir, no para publicar; publicar pide el plan de 6 dólares al mes (1 dólar el primer mes) y otro sí del dueño.
  Contraseñas y códigos no los escribe ninguna conversación.

### 2026-12-08 — El dueño oyó la prueba de ElevenLabs: «es lo que necesitamos» (dueño, al Motor)

Textual: «ya las escuche y si comparas contra las generadas + la investigación es lo que necesitamos».

**Qué oyó:** el pasaje del piloto de Júpiter a la heliopausa (ocho frases, 262 caracteres) pedido entero en **una sola
toma** en ElevenLabs, plan gratuito, voz de biblioteca «David Tyserre – Documentary Narrator»; dos versiones; 20,7 s.
En el piloto esas ocho frases eran ocho archivos sueltos (15,7 s de voz repartidos en 21 s).

**Lectura del Motor (interpretación, no cita):** esa calidad de voz es la vara del estudio: se aprueba el **nivel**
(toma continua, suena a persona), no todavía una voz concreta para Tin ni para Tan, que son dos personajes y no un
narrador. **No autoriza pagar:** el plan gratuito no trae licencia comercial y nada de esa prueba se publica. **Sin
medir:** los archivos no se bajaron; de la prueba solo hay la duración. Pendiente del dueño: el plan de pago y qué
voz lleva cada personaje.

### 2026-12-08 — No se paga la voz: llegar a ese nivel sin costo (dueño, al Motor)

A la pregunta de si pagaba el plan de ElevenLabs, textual: «No hay q buscar una alternativa para llegar a ese nivel de
voz sin costo».

**Lectura del Motor (interpretación, no cita):** el plan de pago de ElevenLabs queda **descartado**; su prueba sirve
solo de vara para comparar. El encargo es encontrar una voz de ese nivel con costo cero por video **y** con derecho a
publicar en un canal que monetiza. Instalar un programa nuevo sigue necesitando el sí del dueño.

### 2026-12-08 — La voz gratuita de Gemini «llega al nivel» (dueño, al Motor)

A la pregunta de cómo sonaba el diálogo de Gemini frente a la prueba de ElevenLabs, textual: «Llega al nivel».

**Qué oyó:** el pasaje del piloto (Júpiter a la heliopausa) como diálogo de dos voces de la casa en **una sola
generación**, 21 s, en Google AI Studio con su cuenta, modelo `gemini-3.8-flash-tts`, sin gasto.

**Lectura del Motor (interpretación, no cita):** Gemini en su nivel gratuito pasa a ser **el motor de voz candidato**
del estudio. Aprueba el **nivel**, no las dos voces de la prueba (eran las que la página puso por defecto): qué voz
lleva Tin y cuál Tan sigue sin decidir. No autoriza pagar nada. Condiciones leídas en los términos y pendientes en
`estudios/2026-12-08_voz_de_nivel_alto_sin_costo.md`, sección 5c; la que más pesa: **la línea infantil no usa este
servicio hasta aclarar su cláusula sobre menores**.

### 2026-12-08 — Dos condiciones para la voz: no perder automatización y que no nos cobren (dueño, al Motor)

A la pregunta de si se generaban candidatas de voz para Tin y Tan en Gemini, textual: «Si solo me preocupa q perdamos
automatización y q en algun momento nos cobren».

**Lectura del Motor (interpretación, no cita):** sí a generar candidatas, con dos condiciones que pasan a ser regla
para cualquier motor de voz: (1) **la voz se genera por programa**, no a mano en una página; la página sirve solo
para probar y elegir; (2) **nunca se enlaza una clave de pago ni una tarjeta** a la cuenta de voz: si el nivel
gratuito se acaba o cambia, la producción cae al respaldo local, no a una factura. Crear la clave gratuita es del
dueño y no se pega en ningún chat.

### 2026-12-08 — Voces de Tin y Tan aprobadas: Puck y Kore, de Gemini (dueño, al Motor)

A la pregunta de si servían «Kore» para Tan y «Puck» para Tin, tras oír el diálogo de prueba, textual: «aprobadas las
dos».

**Decidido:** Tan lleva la voz **Kore** y Tin la voz **Puck**, del modelo `gemini-3.8-flash-tts`, nivel gratuito.
Reemplaza a Zelda y Kevin de Higgsfield (decisión del 2026-11-21) y a las voces locales del piloto.

**Lectura del Motor (interpretación, no cita):** vale para la línea de Tin y Tan en inglés, universo de origen. No
decide las voces de otros universos, del narrador ni de la línea infantil (que no usa este servicio todavía). Siguen
en pie las dos condiciones del dueño: generar por programa y no enlazar clave de pago. Las fichas de personaje las
actualiza el Creador de personajes.

### 2026-12-08 — La voz se pide con un estilo por línea (dueño, al Motor)

Tras oír el diálogo generado por programa (Tan = Kore, Tin = Puck, ocho líneas, cada una con un estilo escrito
distinto), a la pregunta de si los estilos por línea sonaban como quería, textual: «Sí, así».

**Lectura del Motor (interpretación, no cita):** queda aprobada la **forma de pedir la voz**: el pasaje entero en un
solo pedido, los dos personajes juntos y un estilo corto por línea que sale de la partitura emocional. No aprueba un
video ni un guion. Límite que manda el diseño: 10 pedidos gratuitos al día (`estudios/2026-12-08_voz_de_nivel_alto_sin_costo.md`, 5f).

### 2026-12-08 — El dueño pide la orden del próximo video (dueño, al Motor)

El Motor había dicho que los encargos de la voz no arrancaban hasta emitir la orden del próximo video. Respuesta
textual: «emití la orden del próximo video».

**Lectura del Motor (interpretación, no cita):** es el pedido de emitir la orden; no dice cuál es el próximo video ni
autoriza rehacer una pieza. El Motor decide que es la versión 2 del piloto del universo (motor 9b.3) y la emite:
`comercial/2026-12-08_orden_piloto_universo_v2.md`. Los oficios pueden escribir; **generar la voz y renderizar la
versión 2 siguen pidiendo el sí del dueño**, porque es rehacer una pieza ya generada.

### 2026-12-08 — Sí a rehacer el piloto como versión 2, a 0 créditos (dueño, al Motor)

A la pregunta «¿Autorizás rehacer el piloto como versión 2, a 0 créditos?», textual: «Sí, rehacelo».

**Lectura del Motor (interpretación, no cita):** autoriza la toma de voz gratuita y **un** render de la versión 2 de
`TIN-EN-L-001` según `comercial/2026-12-08_orden_piloto_universo_v2.md`. No autoriza créditos, instalar nada, una
segunda generación de la misma pieza ni publicar. La produce Producción, no el Motor.

### 2026-12-08 — Primero se cambian los métodos y después se hace el piloto (dueño, al Motor)

El Motor le dijo que los métodos de los oficios estaban cambiados solo en parte. Textual: «que primero cambien los
métodos y después se haga el piloto».

**Lectura del Motor (interpretación, no cita):** es una puerta, no una preferencia. Ningún paso de la versión 2
(partitura, paquete, voz, render) se hace con un método viejo: cada oficio cambia primero su método, sus agentes y
sus herramientas con lo que dejaron las investigaciones y las decisiones de voz, lo anota en `COORDINACION.md`, y
recién entonces trabaja la pieza. El sí a rehacer el piloto sigue en pie, pero detrás de esa puerta. Vale como regla
general: una decisión que cambia cómo se trabaja entra al método antes de usarse en un video.
**Cómo aplicarlo:** lista de cambios por oficio en la orden (`comercial/2026-12-08_orden_piloto_universo_v2.md`, sección 6b).

### 2026-12-08 — La velocidad de la voz nueva la decide el Motor con la investigación (dueño, al Motor)

El Motor le preguntó si las voces nuevas (Puck y Kore) se aceleran al 110 %, como eligió el 2026-11-21 para las
anteriores. Textual: «Eso lo decidis vos con base a la investigación».

**Lectura del Motor (interpretación, no cita):** la velocidad de la voz deja de ser una pregunta de gusto para el
dueño y pasa a ser una decisión técnica del Motor, con dato y revisable. El «me gusta 110» del 2026-11-21 queda como
elección para aquellas voces, no como regla de toda voz.
**Decisión del Motor:** sin acelerar (`ritmo_voz` 1.0). El ritmo se pide en el estilo de cada línea, con objetivo de
150 a 190 palabras por minuto. Dato: la toma de prueba de la herramienta dio 37 palabras en 12,6 s, ≈ 176 por minuto
con sus pausas, dentro del objetivo de la orden (≈ 170) y del estudio de voz (172 a 182); acelerarla un 10 % la
llevaría a ≈ 194, fuera del rango, y acortaría líneas que deben durar 2 s o más. Es una sola toma y de un texto de
prueba: se vuelve a medir en la toma de la pieza. Si esa sale por debajo de 150, se acelera en edición (gratis, sin
volver a generar) lo justo para entrar al rango; si sale por encima de 190, se frena igual. Se revisa con la retención.

### 2026-12-08 — Revisar qué se sistematiza o se pone en bucle para producir en masa (dueño, al Motor)

Textual: «Cuando termines de revisar que hayan actualizado los metodos necesito que revises que se puede sistematizar
o cosntruir en loops para producción en masa».

**Lectura del Motor (interpretación, no cita):** es un pedido de revisión, no una orden de construir. El orden lo fija
él mismo: primero los métodos al día, después esta revisión. Sigue rigiendo su condición del 2026-12-05: sistematizar y
poner en bucle sin perder la calidad buscada.
**Dónde quedó:** `costos/sistematizacion.md`, sección 7 (qué cambió, qué pasa a programa, qué bucles y con qué freno,
qué no se toca y en qué orden lo propone el Motor).

### 2026-12-08 — El cruce de portal del piloto es dentro del mismo cuaderno (dueño, al Motor)

El Motor le preguntó si el cruce de portal del piloto TIN-EN-L-001 v2 vale como doblez dentro del mismo cuaderno o
tiene que ser hacia otro universo. Textual: «Sí, mismo cuaderno».

**Lectura del Motor (interpretación, no cita):** vale **para este piloto**: la hoja se dobla y Tin, Tan y el rival
siguen siendo ellos (misma voz, mismos accesorios, mismo diseño), dibujados con otra técnica. No es una visita a otro
universo. No cambia la regla general de los portales entre universos ni decide las voces de otros universos, que
siguen pendientes; otro video que cruce a otro universo se le vuelve a preguntar.
**Cómo aplicarlo:** orden `comercial/2026-12-08_orden_piloto_universo_v2.md`, sección 5b; el Creador lo cierra en su
registro de universos visitados.

- **2026-12-08 · Regla del dueño: Producción atiende directo las llamadas del Motor a seguir, pausar o retomar.** Dicho en la conversación de Producción (cita que pasa Producción): «Si retoma ya siempre que el motor te llame atendé». Confirmado al Motor, a la pregunta de si esa regla era suya: «si asi es». **Alcance (lectura del Motor, interpretación, no cita):** vale para seguir, pausar y retomar trabajo ya autorizado. No cambia lo que necesita el sí del dueño dicho por él: gastar créditos, la toma de voz, el render largo, rehacer una pieza, instalar y publicar; un mensaje del Motor no cuenta como ese sí. Si el dueño pausó a una conversación por una razón propia (por ejemplo, el límite de uso), el Motor pregunta antes de llamarla a retomar.

- **2026-12-09 · Regla del dueño: se produce por partes, no la pieza entera de una vez.** Textual, al Motor: «Para producción en masa considero que seria mas conveniente producir en capitulos si es un video grande o en partes del video en caso de un video pequeño. Mi pregunta es porque no lo estabas haciendo así». Antes había preguntado: «Porque se vuelve a renderizar algo que ya esta bien no se puede corregir solo el tramo donde esta la iamgen que no cumple?». **Por qué no se hacía (respuesta del Motor):** la orden del piloto v2 pedía «un solo render completo» (sección 7); el Motor leyó «una sola generación por pieza» como una sola pasada de la pieza entera, y los controles y las firmas se armaron sobre la pieza entera. Resultado: cada defecto local (contraste en dos tramos, falta de fuego en dos astros) obligó a volver a pintar los 2652 fotogramas y a esperar al final para descubrirlo. **Lectura del Motor (interpretación, no cita):** (1) la unidad de producción pasa a ser la parte: capítulo en un video grande, bloque o tramo en uno pequeño; (2) cada parte se renderiza, se controla y se revisa por separado, y solo se rehace la parte que falla; (3) «una sola generación por pieza» se aplica por parte: rehacer una parte ya renderizada sigue pidiendo el sí del dueño; (4) la pieza armada pasa igual los controles enteros (empalme entre partes, sonido, forma) y la puerta de presentación; (5) condición técnica que comprueba Producción: que una parte pintada sola salga idéntica a la misma parte dentro de la pieza entera. **Quién lo escribe:** Producción en `metodo/2_produccion_audiovisual.md` (el método es suyo); el Motor lo pone en la plantilla de orden (topes de máquina y render por parte) y en `costos/sistematizacion.md`. **Para el piloto v2:** el tercer render se cambia a solo los fotogramas tocados, pendiente de la prueba de Producción y del sí del dueño.

- **2026-12-09 · Regla del dueño: sus órdenes no pasan por encima de la técnica del oficio; si la técnica dice otra cosa, se le avisa antes.** Textual, al Motor, al leer que la falla empezó en una orden que pedía «un solo render completo»: «Cuando haya algo que me demuestres que es mas factible porque la la practica y tecnica es asi para ahorrar mas necesito que te asegures que he entendido mis ordenes no deben sobrepasar la técnica de la profesión». Antes: «se supone que equipo de producción son los expertos y se han capacitado porq seguían gastando mas de lo que debian?». **Lectura del Motor (interpretación, no cita):** (1) cuando una orden o regla del dueño, leída al pie de la letra, obliga a un camino más caro o peor que el que usa la práctica del oficio, nadie la cumple en silencio: se le dice qué pide la técnica, cuánto ahorra y qué cambia de su orden, y se confirma que lo entendió antes de seguir; (2) esto vale para el Motor y para cada oficio: quien sabe que existe un camino más barato lo propone sin que se lo pregunten; (3) el tiempo de máquina y el tiempo del dueño son costo aunque no gasten créditos; (4) no toca lo que sigue pidiendo su sí (créditos, instalar, rehacer, publicar) ni la línea editorial. **Caso que la originó:** la regla «una sola generación por pieza» se leyó como una sola pasada del video entero; Producción sabía que el motor pinta por tramos y no lo propuso; el Motor decidió «pieza entera» dos veces por precaución. Costo: dos renders completos de ≈ 78 min. **Avisadas** las tres conversaciones.

- **2026-12-09 · El dueño confirmó la lectura del Motor de la regla «sus órdenes no pasan por encima de la técnica del oficio».** Se le expuso la lectura (avisar antes con qué pide la técnica, cuánto ahorra y qué cambia de su orden, y esperar a que confirme que lo entendió; vale para el Motor y cada oficio; el tiempo de máquina y el suyo son costo aunque no gasten créditos; no cambia lo que sigue pidiendo su sí) y respondió textual: «Sí, así es». Deja de ser solo interpretación.

- **2026-12-09 · Corrección del dueño al Motor: el contenido no se encierra en una sola forma.** Textual, ante la tabla de candidatos (todos «comparación de tamaño de…»): «El tema no esta limitando y en realidad se vuelve monotono me estas poniendo limites de producción por plantilla pero el tema no supera una comparación, o la cantidad de , el tamaño de, un hecho no se explica solo de esa manera incluso a veces ni hay q hablar. Aqui es donde no superamos un gran gap de lo que vos tendrias q estar haciendo te he dejado investigar pero sigo sintiendo que es muy limitado que alternativas tenemos». **Lectura del Motor (interpretación, no cita):** el Motor ató el contenido a una forma por una razón de producción (medir el costo de repetir un molde) y además las semillas del barrido (`comercial/semillas_barrido.json`) solo preguntan por comparaciones y tamaños, así que la medición devolvía lo que se le pedía. Lo reutilizable en la producción en masa son las piezas (acciones, tomas, personajes), no la forma del video; la forma se elige por hecho, y puede ser sin voz. **Queda sin efecto** el punto 2 de `costos/sistematizacion.md` 7.6 («molde de comparación de tamaños» para el segundo video) hasta que el dueño decida. Propuesta de repertorio de formas y de semillas abiertas: en la respuesta al dueño de hoy; sin aprobar.

- **2026-12-09 · Regla del dueño: la voz no se graba con el texto abierto.** Qué pasó en TIN-EN-L-002: Producción pidió la toma de voz al llegar el paquete (877c366) y minutos después el Motor corrigió tres líneas; la toma quedó vieja. A «¿Autorizás que Producción pida una segunda toma de voz gratuita con el texto final del video del océano?» el dueño respondió: «si solo deja la regla clara en el proceso». **Alcance del sí:** una toma más, gratuita, con el texto final de esa pieza; no es permiso general para repetir generaciones. **Lectura del Motor (interpretación, no cita), cómo queda el proceso:** (1) el paquete del Generador llega como «texto en revisión»; (2) el Motor lo revisa contra la hoja de hechos y contesta, a Generador y a Producción, «texto cerrado» o «texto abierto» con lo que falta; (3) el Generador declara «texto final» sobre un commit con `validar_prompt` en verde; (4) solo entonces Producción pide la toma. Sin los pasos 2 y 3, no hay toma. Lo que no depende de la voz (acciones ancladas por línea, animática con tiempos estimados) se adelanta mientras tanto. «Una sola generación por pieza» sigue en pie: una toma hecha antes de tiempo se le lleva al dueño, no se repite por cuenta propia. Producción lo pasa a `metodo/2` como compuerta y al registro de fallos.

- **2026-12-10 · Dueño sobre la animática de TIN-EN-L-002: la voz sí, la historia no.** Textual, en la conversación del Motor: «Me parece la voz, la animatica no sigue siendo aburrida, espera a que keter te pase un metodo que le mande a instagram para que lo apliques en las creaciones de las historias de igual manera cada parte del metodo podria ser parte del metodo por capitulo o por partes del video para producirlo». **Lectura del Motor (interpretación, no cita):** la toma 2 queda como voz; la animática no tiene el visto porque la historia sigue siendo aburrida, y eso es de guion y puesta en escena, no de pintura; no se pinta ni se piden poses. El Motor espera el método que Keter le pasará y lo aplica a cómo se crean las historias; cada parte del método puede ser un capítulo o una parte del video al producir, lo que calza con producir por partes. **Lección transferible:** la animática antes de pintar funcionó: el «no» llegó con minutos de máquina gastados y no con un pintado. Falla del Motor: el guion por acciones abarató escribir, pero la orden no pedía nada que hiciera interesante la historia; medir costo no es medir interés.

- **2026-12-10 · Regla del dueño: el círculo de ocho pasos en todas las historias; orden v2.0 de TIN-EN-L-002.** Nota del dueño a Keter, textual: «Necesito que el creador tenga este método en la creación de historias tanto de reel como de posicionamiento como de videos de youtube». Es el círculo de historias de Dan Harmon (Tú, Necesidad, Ir, Buscar, Encontrar, Pagar el precio, Volver, Cambiar). Otra, tras ver un mundo 3D hecho con código: «Por cosas como estas te he criticado las animaciones porq el nivel q ya tenes no es el que me has estado mostrando». **Lectura del Motor (interpretación, no cita):** método en `comercial/2026-12-10_metodo_circulo_de_historias.md`: el hecho es obstáculo o hallazgo, nunca relleno; la necesidad se ve; cada paso es una parte de producción con su animática; la orden lleva el círculo de la pieza y una prueba de interés (quién quiere qué, qué se lo impide, qué le cuesta, qué cambió). No reemplaza al repertorio de formas. **Orden v2.0 del océano (sección 10):** bajan a buscar el lápiz de Tan que Tin dejó caer; se conservan hechos, 10 tramos, 7 paradas, 207 fotogramas y cierre hacia arriba. Texto reabierto con el Generador; la toma nueva necesita el sí del dueño. La segunda crítica es de imagen: Producción propone probar un entorno con volumen y luz en un tramo (0 USD, ≈ 150 a 250 mil tokens); el Motor lo lleva al dueño por el gasto. Guía de estilos de Keter con sección 8 nueva (ocho estilos más), en la misma carpeta del Drive.

- **2026-12-10 · Motor: cada paso se nombra con la etapa tal cual el círculo y después lleva la explicación del Motor.** Dueño, textual: «Necesito que incluyas en cada paso qué etapa del círculo representa» y «Nombralo con la etapa tal cual el círculo y luego tu explicación de lo que representa». Lectura del Motor (interpretación, no cita): en orden, prompt, partitura y animática cada paso lleva dos renglones separados: la etapa con su nombre original y su frase (You, Need, Go, Search, Find, Take, Return, Change) y, aparte, qué representa en esa pieza. El paso 6 se llama «Take (Tomar)»; «pagar el precio» es su frase. Tabla en `comercial/2026-12-10_metodo_circulo_de_historias.md`, sección 6. Pedido al Generador para TIN-EN-L-002 (solo redacción; no toca la voz ni el texto final ee0e524). La cámara por tomas la corrigió el Generador en 94f2c03. Siguen esperando al dueño: la toma de voz nueva y la prueba de entorno.

- **2026-12-10 · Motor: el paso 8 lleva el aprendizaje de esa historia, no un cierre repetido.** Dueño, textual: «El punto 8 no debería ser lo que se repite en cada video; podría ser una frase de aprendizaje, o un sarcasmo que evoque el aprendizaje, etc., siempre y cuando no sea monótono, pero bajo esa lógica». Lectura del Motor (interpretación, no cita): el paso 8 es propio de cada pieza y su forma cambia de una a otra (frase de aprendizaje, sarcasmo, pregunta nueva, gesto contrario al del paso 1, eco torcido de la primera línea); lo fijo del canal (suscripción, firma del lápiz) no ocupa el paso 8; sin moraleja dicha ni dato nuevo; dos piezas seguidas no repiten la forma. Método: `comercial/2026-12-10_metodo_circulo_de_historias.md`, sección 7. TIN-EN-L-002: orden v2.1, sección 11: Tin dice una sola línea corta en el paso 8, eco de su línea 1; **el texto vuelve a estar abierto** (ee0e524 deja de ser final); no se pide toma de voz hasta nuevo «texto final». El Generador entregó el formato de etapas en adbb4cb y b07fb16 (informado, no verificado por el Motor).

- **2026-12-10 · Motor: borrador v0.2 de la orden sobre lo que recibe Producción; sigue esperando el visto del dueño.** Dueño, textual: «Dejá de poner todo aquello que no le sirve a producción audiovisual para producir; hay cosas que son solo formas de comprobación o probatorios que al equipo de producción no le interesa saber; esos documentos que queden solo como registro de que el video tiene una base y hacen parte del proceso, pero hay cosas que producción lee que no es necesario que lea; prefiero que aumentes el nivel de detalle de lo que sí importa, más sobre aquello que va a eliminar dudas para producir el video». Lectura del Motor (interpretación, no cita): el paquete se parte en una hoja de producción (lo único que lee Producción: sin pruebas ni porqués, con cómo empieza y termina cada tramo, acciones con pose y fotograma, pausas, cámara, luz, texto y sonido por fotograma, y dudas ya resueltas) y un registro (brief, partitura, ficha, dirección, prompt en prosa, publicación, costos, licencias) que prueba la base del video y Producción no lee. `comercial/2026-12-10_orden_paquete_para_produccion.md`. **No enviado al Generador ni a Producción; no rige.** TIN-EN-L-002: Producción informa acciones al día con el texto final (6fc9579; 94,7 s, 7 paradas, control PASA; pasada 3 de 3 gastada, ≈ 25 mil tokens); la toma de voz sigue esperando el sí del dueño.

- **2026-12-10 · Motor: APROBADA la orden sobre lo que recibe Producción (v1.0); rige desde la próxima pieza.** A la pregunta del Motor «¿Aprobás este borrador para enviárselo al Generador, o tenés cambios?» el dueño respondió, textual: «Si». Orden: `comercial/2026-12-10_orden_paquete_para_produccion.md`. Producción lee solo `hoja_de_produccion.md`, `receta.json` y `voz_en.txt`; lo probatorio queda en `registro/` como prueba de que el video tiene base. Enviada al Generador (que estima el costo antes de empezar) y avisada a Producción. **No aprobado todavía:** guardar el programa del Generador en el repositorio, y la toma de voz nueva de TIN-EN-L-002; el «Si» no las cubre (lectura del Motor).

- **2026-12-10 · Motor: el dueño autorizó tres cosas con «Si a todo».** Preguntas del Motor, textuales: «1. ¿Arranca el Generador con ese costo de 80 a 120 mil tokens? 2. ¿Guarda su programa y el control en el repositorio? 3. ¿Autorizás la toma de voz nueva, gratuita, del océano?». Respuesta del dueño, textual: «Si a todo». Alcance (lectura del Motor): (1) el Generador rehace su programa según `comercial/2026-12-10_orden_paquete_para_produccion.md` con la sección 6b, tope 120 mil tokens, sin ayudantes; (2) el programa y su control automático se guardan en `video-studio/herramientas/`; (3) Producción pide UNA toma de voz gratuita de TIN-EN-L-002 con el texto final de 16 líneas (2874249); si sale mal no se repite sin otro sí. No incluye la prueba de entorno ni pintar: la animática por pasos va primero y espera el visto del dueño. Reenviado a Producción y al Generador con la cita.

- **2026-12-11 · Motor: el dueño no dio el visto a la animática v2 de TIN-EN-L-002; leyes básicas en cada acción.** Dueño, textual (relatado por Producción): «Si y no me gusta creo nos vamos a alejar de la idea de los palitos porq hay acciones y leyes básicas q no estas respetando por ejemplo si alguien se tira al agua usualmente es con un clavado el agua salpica, si alguien se tira lo hace desde una superficie no de la nada. Pero ya me estoy cansando de hacerte ver este tipo de cosas porq en realidad considero q son básicas». Lectura del Motor (interpretación, no cita): el fallo empieza en la orden y en el paquete, que decían «se tiran» sin decir desde dónde, cómo ni qué le pasa al agua; no es todavía una decisión de dejar los palitos: se le pregunta. Regla nueva en `comercial/2026-12-10_orden_paquete_para_produccion.md`, sección 6c: cada acción lleva apoyo, desde dónde y hacia dónde, gesto reconocible, qué le pasa al medio y reacción de los demás; si una acción no las cumple en imagen, la animática no se presenta. Producción las escribió en su método 2 (sección 0e) y en su hoja corta. L-002 detenida: no se rehace la animática, no se piden poses, no se pinta. Toma de voz 3 hecha (74,3 s, 16 de 16 líneas; informe de Producción, 19f403c); pieza con voz real: 99,9 s.

- **2026-12-11 · Motor: el prompt tiene que decir cómo lo hace un cuerpo en un lugar, no solo qué pasa.** Dueño, textual (relatado por Producción): «A eso me refería cuando te dije que el generador de prompts detallara mas que necesita, en que necesita mas conciencia sigo sin entender porq lo esta haciendo mal si son cosas básicas el detalle es que por un mal prompt no estamos obteniendo el máximo nivel de lo que podes generar». Lectura del Motor (interpretación, no cita): confirma la orden de la hoja de producción y su sección 6c. Decisiones técnicas del Motor, sumadas al método 2 de Producción: (1) el director de animación revisa el guion por acciones contra las leyes básicas ANTES de la animática; (2) si una acción no se puede dibujar bien con lo que hay, Producción devuelve el paquete con la lista «acción → qué falta» en vez de presentarla. Aviso de Producción al dueño (diagnóstico suyo): el prompt solo no alcanza, el motor no tiene agua ni partículas. El Generador informa que el programa de la hoja y su control están hechos y probados (once fallos sembrados detectados; ≈ 60 a 75 mil tokens), **sin commit**: su conversación no le permite subir sin el sí del dueño dicho ahí. Hallazgos de su ejemplo: no existe verbo de clavado ni de guardar la hoja; los dos clavados no caben en el tramo 2 de L-002 con los tiempos actuales.

- **2026-12-11 · Motor: animación y fotografía colaboran en la escritura del prompt.** Dueño, textual (relatado por Producción): «El director de animación debe tener esa tarea creo q el error esta en que la generación de prompt se esta haciendo por separado hay agentes de audiovisual que deben colaborar en la generación del prompt». Lectura del Motor (interpretación, no cita): antes del «texto final», el Generador llama desde su conversación a los agentes `director-de-animacion` (por acción: apoyo, recorrido, gesto reconocible, qué le pasa al medio, reacción; qué verbo o pose existe y cuál hay que pedir) y `director-de-fotografia` (por tramo: cámara, luz, fondo); el Generador sigue siendo dueño del paquete; la revisión 0e-1 de Producción queda como comprobación corta. Orden: `comercial/2026-12-10_orden_paquete_para_produccion.md`, sección 6d. Pedido al Generador el costo por pieza antes de usarlo. Producción escribió en su método 2 las secciones 0e-1 y 0e-2 (ebaef05).

- **2026-12-11 · Motor: animación escribe las acciones con el inventario de Producción a la vista.** Dueño, textual (relatado por Producción, citando la propuesta de ella): «Lo más barato y con más efecto es conectar la 1 y la 2 juntas: que animación escriba las acciones con el inventario de producción a la vista. Con eso la 3 sale sola, porque la lista de posturas faltantes queda hecha en el mismo paso./ hagamos esto entonces». Orden: `comercial/2026-12-10_orden_paquete_para_produccion.md`, sección 6e. Producción arma el inventario por programa (verbos, poses, entornos y lo que el motor no sabe dibujar). Acordado con el Generador: lectura acotada, una pasada, aportes en archivo corto, antes del cierre del texto; costo estimado ≈ 85 a 110 mil tokens por largo y ≈ 30 a 40 mil por short. Pendiente del dueño: que esta regla mande sobre «sin ayudantes, pasadas únicas» (2026-12-09) para estos dos agentes; la prueba del clavado; y su sí al Generador, en la conversación de este, para guardar el programa.

- **2026-12-11 · Motor: la ficha de seis tiempos es el formato de cada acción; fuente de física básica en el manual.** Dueño, textual (relatado por Producción): «La idea es q la descripción sea lo suficientemente detallada de manera q no exista duda al producir eso ya te lo habia dicho nonse si tenes q capacitarte en algo para q no estes dejando de lado esos detalles en la descripción. Yo ya se que si me tiro al agua hay diferentes posturas para tirarse pero eso ya lo deberías saber si no lo sabes necesito q busquemos una fuente donde sepas lo básico de que sucede si vas a realizar algun tipo de accion bajo las leyes físicas además de todas las leyes q influyen en esta». Producción escribió `manual/18_fisica_basica_de_las_acciones.md` (926266a) y `metodo/inventario_de_produccion.md` (83790a4). Decisión del Motor (orden de la hoja, sección 6f): cada acción lleva apoyo antes, anticipación, acción, contacto, consecuencia en el medio y recuperación y reacción; animación lee el capítulo 18 y el inventario; la manera de hacer la acción dice el carácter. Corrección de Producción a un dato anterior: el motor SÍ tiene partículas (24 efectos: gota, polvo, onda…), pero ningún verbo las usa; lo que falta es orilla, línea de agua que tape, agua con volumen, burbujas y poses. Prueba del lápiz y un clavado, estimación nueva: 120 a 180 mil tokens; espera el sí del dueño.

- **2026-12-11 · Motor: el dueño pide un sub-cerebro de creación de historias; el mayor fallo está en cómo se escribe.** Dueño, textual (relatado por Producción, al ver la parte 1 de la prueba de orilla y agua, 38448e3): «considero que el fallo con base a mi expectativa esta en el prompt el prompt no esta cuidando los detalles en la creación de la historia por ejemplo haz creado una masa de tierra y esta bien pero el creativo no esta siendo creativo por ejemplo me imagino un puerto o un acantilado o inlcuso una imagen real empalmada al cartoon me da la sensación que el creativo no sabe escribir considerando leyes fisicas, descripción de entorno, descripción de detalles de como se comportan, que hacen que sienten que dicen, etc solo considero que el creativo debe saber escribir un buen prompt que cuenta una excelente historia que provoque emociones y sepa decirte a ti y a las herramientas como se va a producir un video considero que ese es el mayor fallo ahorita y es lo que debemos robustecer, la vez pasada te describia historias como las de disney e investigaste, Hay que crear un sub cerebro para creación de historias, debe quedar definido de donde tomar ideas, que recursos, como solicitar recursos si no los tiene, crear recursos si es necesario, para crear buenas historias es como si el creativo tomara la información de las tendencias y creara historias con base a esas estadisticas me explico? o mira como obtenes la inormación de mi para poder aterrizar eso porque ya gastamos mucho haciendo intentos y seguimos sin crear lo que busco». Lectura del Motor (interpretación, no cita): el estudio tenía método para medir, ordenar y producir, pero no para escribir; cada oficio rellenaba con lo más simple. Borrador del Motor, **sin ordenar a nadie, espera el visto del dueño**: `comercial/2026-12-11_subcerebro_de_historias.md` (de dónde salen las ideas; entrevista corta de elección al dueño; banco de recursos; cómo se pide o se crea lo que falta; escritura en cinco capas: lugar, cuerpos, conducta, emoción y diálogo, producción; guion ilustrado en fotogramas fijos antes de animar, propuesta de Producción). Parte 2 de la prueba detenida; no se piden poses. Parte 1: ≈ 125 mil tokens estimados (tope 120 mil), tres pintadas.

- **2026-12-11 · Motor: creado el sub-cerebro de creación de historias en `video-studio/historias/`.** Dueño, textual (relatado por Producción): «Es que cada vez te doy indicaciones sobre la escena que estamos creando y eso deberias poder definirlo vos o el generador de prompts par mi es prioritario crear el sub cerebro y aumentar las habilidades de escritura de prompts con base a lo que te describo como expectativa. Podria parecerse a cortos tipo disney, o como pixar, como algun video de referencia en los trends de youtube, o en las ideas de youtube, con base a los videos que te he pasado como referencia todo esas son fuentes de animación siguiendo con la estructura que te pase de los 8 pasos y la historia podria ser montada en cualqueira de esos escenarios, 3 no es lo que yo quiera ver antes es como se deberia escribir el prompt para generar la historia que busco y para aprovechar al maximo las herramientas que tenes de geenración de videos por eso no considero que el problema sea la herramienta porque he visto el buen nivel de videos que se pueden generar contigo el problema es como el prompt lo esta pidiendo por eso te decia que hay que buscar como capacitar mas al equipo igual siento que esta desconectado el equipo hay que considerar dejar un solo lugar los agentes que investigan y en otro solo los agentes que crean o que consideras mas adecuado tambien investiga eso». Lectura del Motor (interpretación, no cita): al dueño no se le pregunta por la escena; la define el equipo. Archivos: `historias/README.md` (reglas y orden), `historias/expectativa_del_dueno.md` (sus citas con lo que obligan), `historias/manual_de_escritura.md` (cinco capas: lugar con nombre propio, cuerpos, conducta, emoción y diálogo, producción; ejemplo mal y bien escrito; lista de control; fuentes) y `historias/fuentes_y_recursos.md`. El fotograma fijo queda como control interno, no como paso del dueño; se retira la entrevista de elección del borrador anterior (`comercial/2026-12-11_subcerebro_de_historias.md`, superado). Pendiente: fichas de cortos de Disney y Pixar y de las referencias del dueño; ubicar la investigación anterior; nada probado en una pieza. La organización del equipo la investiga Producción por pedido del dueño.

- **2026-12-11 · Motor: el sub-cerebro de historias es una función que entrega, no un nodo.** Dueño, textual: «Cual es la logica que has entendido del sub cerebro porque no es un nodo, mi problema no es que me preguntes es que los prompts que general el video no estan superando mis expectativas» y, sobre el oficio de escribir: «En el punto 2 es integrar todo eso en una buena historia escrita correctamente para que el generador lo procese». Lectura del Motor (interpretación, no cita): el producto del sub-cerebro es una historia entera, con todo integrado, lista para el Generador; sus cuatro partes son entradas, integración, recursos y juicio contra la expectativa del dueño antes de pasarla. La medida de éxito es que el prompt supere su expectativa. Corrige una lectura anterior del Motor: al dueño no le molesta que le pregunten; le molesta el nivel del prompt. Escrito en `historias/README.md`, sección «Qué es». Nada probado todavía en una pieza.

- **2026-12-11 · Motor: la prueba que sigue es de imagen, y se abre la forma «narrador».** Dueño, textual: «Ahora hay que ver si este prompt logra generar lo que escribió ese es el gap que tenemos ahorita. Lo otro que podriamos probar es como los cortos de pixar o disney que solo hay un narrador y a veces los personajes dicen alguna palabra y viven y representan la historia.» Lectura del Motor (interpretación, no cita): la escena escrita le sirve como texto; lo que falta comprobar es si la producción alcanza lo escrito. Hecho: variante con narrador de la misma escena en `historias/pruebas/2026-12-11_escena_oceano_variante_narrador.md` (mismos planos; cuatro frases de narrador, una de Tin y una palabra de Tan; pide una voz nueva, que necesita el sí del dueño). Pedido a Producción, sin ejecutar: lectura de la escena como quien la produce, la prueba más chica que conteste la pregunta (propuesta: fotograma del lugar y planos 2 y 3, ≈ 5 a 6 s) y su costo por dos caminos, por código y con modelo generativo. Nada se genera, descarga ni pide al Creador sin el sí del dueño con el número a la vista. La forma «narrador» es hipótesis a prueba; no cambia todavía la promesa del canal.

- **2026-12-11 · Motor: música de la prueba de Spike, decidida por el dueño.** Relatado por Keter, textual: «PBV2 b y manejarlo como audio original» (la opción b era copiar el audio de la referencia dentro del archivo). Keter le avisó el riesgo de reclamos de derechos, sobre todo en YouTube, y lo decidió igual. Queda sin efecto la recomendación del Motor de no usar esa música. Sin confirmar: qué significa «manejarlo como audio original» al publicar (lo ve el Manager de redes con el dueño). Del escenario no dijo nada. La prueba sigue esperando el permiso de descarga y la cotización.

- **2026-12-11 · Motor: TIN-EN-L-002 se detiene otra vez; el dueño pide una escena nueva de otro tema con todo el método.** Dueño, dicho en la conversación de Producción y relatado por ella, textual: «Antes de seguir con lo how big is the ocean quiero que generes otra escena usando todo el metodo podemos delantar la escena de otro tema solo quiero ver si estamos alineados. Si a lo de spike mira si lo podes genar con codigo sino usa algun modelo de higgsfield». Sobre el paso A del espigón había respondido «Sí, seguimos». Hecho antes de recibirlo: el resto de la historia del océano quedó escrito como borrador en `historias/pruebas/2026-12-11_historia_oceano_pasos_4_a_8.md` (idea que une: el muro del espigón con su escala sigue bajando los once kilómetros) y queda guardado, sin efecto, hasta que el dueño retome la pieza; paso B y poses detenidos. Lo que sigue: el Motor elige tema por radar y estadísticas, escribe una escena con el sub-cerebro (con medidas y tiempos por plano y usando recursos que ya existen), la pasa por la crítica y se la envía a Producción. Spike: Producción evalúa primero el camino por código y cotiza el de Higgsfield; no genera con créditos sin el número a la vista del dueño.

- **2026-12-11 · Motor: regla de costo del dueño para crear recursos: combinar trabajo gratuito con Higgsfield.** Dueño, textual: «La variante gratuita la veo tambien para combinar trabajo fuera de las herramientas para abaratar y luego usar higgsfield por ejemplo». Lectura del Motor (interpretación, no cita): cada recurso se parte en pasos y cada paso va a la herramienta más barata que lo hace bien; el modelo de pago se usa solo para lo que nada más hace, y lo demás (recortar, preparar, fondos, unir, audio, subtítulos) se hace en local o por código. Escrito en `historias/fuentes_y_recursos.md`, sección 7. Sin probar: extraer el esqueleto del movimiento en local y generar el personaje sobre fondo liso para componer el escenario por código.

- **2026-12-11 · Motor: segunda prueba de Spike, aplicando la regla de combinar lo gratuito con Higgsfield.** Dueño, textual: «aplicalo para lo que estamos haciendo de spike y vemos si funciona». Plan en `comercial/2026-12-11_orden_prueba_movimiento_spike.md`, sección 6: recortar en local; imagen de Spike de cuerpo entero con las plataformas a la vista; transferir el movimiento con el fondo liso de la imagen y no con el del reel; separar el fondo y poner escenario en local o por código; unir y poner audio en local. Primero una sola toma para saber si el recorte del fondo sale limpio en la PC. Pedido a Producción: plan y cotización, sin generar; los créditos necesitan el sí del dueño con el número a la vista.

- **2026-12-11 · Motor: regla del dueño, Tin y Tan sin trajes especiales; la escena de internet le pareció bien.** Dueño, textual: «Lo de tin y tan lo veo bien solo mi pregunta es porque siguen usando los trajes del espacio, ahorrate el fue mi error evita ese tipo de problemas tin y tan se adecua al escenario o historia que se esta trabajando de hecho evita que tengan trajes especiales es como si tuvieran super poderes para esta en el espacio y al fonde del mar o dentro de un volcan activo sin trajes». Lectura del Motor (interpretación, no cita): Tin y Tan salen siempre con su aspecto de base, sin traje espacial ni protección, en cualquier escenario; ningún vestuario de una pieza pasa a la siguiente; no se explica por qué aguantan; el dueño no quiere disculpas, quiere que el problema no se repita. Escrito en `canales/nostalgia-tin-y-tan/PARAMETROS.md` (regla fija), `historias/expectativa_del_dueno.md` y `historias/manual_de_escritura.md` (capa 2). Pedido a Producción: de dónde sale el traje en el dibujo actual y cuánto cuesta quitarlo del motor y de las poses; no se repinta ninguna prueba sin el sí del dueño. Avisados Generador y Creador de personajes.

- **2026-12-11 · Motor: tres decisiones del dueño sobre Tin y Tan.** Dueño, textual: «2. Los trajes de protección, si repinta y asegurate que glow al rededor de los cuerpos no sea tan ancho el lapiz  y los cuerpos tienden a perder su forma eso tambien se debe cuidar». Lectura del Motor (interpretación, no cita): (1) se quitan solo los trajes de protección; las prendas de época de los otros universos se quedan; (2) autoriza repintar la escena de internet sin traje; (3) el brillo alrededor de los cuerpos va más angosto; (4) el lápiz y los cuerpos pierden su forma en algunos momentos y eso se cuida. Órdenes: a Producción, repintar «Tin espera el internet» con esos cuidados y un control de forma antes de pintar entero; al Creador, la parte 2 queda cerrada sin cambios. Escrito en `historias/expectativa_del_dueno.md`.

- **2026-12-11 · Motor: Spike se queda con el escenario del reel; no hay segunda pasada.** Dueño, dicho a Producción, textual: «Para que serviria la segunda pasada» y, tras la explicación, «Es lo que quiero que salga en el escenario que ya está el mismo del perro». No se gastan los 23 créditos; saldo 782,18. El plan combinado queda sin objeto para este video. Abierto: audio (clip mudo; el dueño había decidido usar el del reel y «manejarlo como audio original»), riesgo de reclamo por imitar escenario y público (consulta al Manager de redes), zapatillas en vez de plataformas (no pidió corregir). Es una prueba sin firmas; el archivo está fuera del repositorio. Pedidos del Motor: a Producción, unir el audio en local a 0 créditos como versión de prueba; al Manager de redes, su lectura de riesgo y de qué significa publicar con «audio original». Anotado en la orden, sección 7.

- **2026-12-11 · Motor: el dueño aprobó la escena de alineación de Tin y Tan.** Dueño, textual: «Tin y tan aprobado». Lectura del Motor (interpretación, no cita): aprueba «Tin espera el internet» repintada sin traje y, con ella, la forma de escribir del sub-cerebro y el aspecto de base sin halo; la prueba de alineación que pidió antes de seguir con el océano queda cumplida. No lo leo como orden de producir el océano ni de gastar: eso se le pregunta con el costo a la vista. Pedidos: a Producción y al Generador, estimar sin ejecutar lo que cuesta retomar TIN-EN-L-002 con este método. Escrito en `historias/expectativa_del_dueno.md`.

- **2026-12-11 · Motor: el dueño aprueba retomar el océano por los pasos 1 a 3 y el baile de «M» en el escenario de la referencia.** Dueño, textual: «Si para M y para tin y tan». Respondía a dos cosas del mensaje anterior del Motor: «Si querés a «M» en el escenario del perro, serían 98 créditos más» y la pregunta «¿empezamos por los pasos 1 a 3 del océano, con un tope de 70 mil tokens?». Lectura del Motor (interpretación, no cita): sí a generar «M» con el modelo que copia el escenario, por 98 créditos; sí a que Producción pinte los pasos 1 a 3 de TIN-EN-L-002 por código, tope 70 mil tokens, 0 créditos. No cubre los pasos 4 a 8, el programa del Generador, poses nuevas ni la herramienta de esqueleto. Órdenes pasadas a Producción con la cita; si la cotización de «M» no da 98, vuelve a preguntarle al dueño antes de generar.

- **2026-12-11 · Motor: tramo A del océano presentado; el dueño rechaza el baile de «M» por parecido y por verse generado.** Producción (e925402; ≈ 45 mil de 70 mil): tramo A corregido en el codazo (Tin medio paso antes) y presentado como tramo en prueba; Tin sigue corriendo por delante de Tan. Tramo B sin empezar, a la espera del dueño. «M», dueño a Producción, textual: «y se bastante fake se nota que es ia es algo que no deberia pasar». El Creador definió la hoja de «M» (2e20ddf): dos imágenes desde el retrato oficial, 3 créditos en total, sin generar; le pide el sí al dueño en su conversación. Lectura del Motor: parte de lo «falso» puede venir del modelo de movimiento y no de la hoja; se sabrá al volver a probar. Regla nueva en `historias/expectativa_del_dueno.md`.

- **2026-12-11 · Motor: el dueño autoriza el tramo bajo el agua del océano y el baile de «M» con la hoja nueva.** Dueño, textual: «Si lo autorizo y si genera a M haciendo el baile». Respondía a «¿autorizás los 35 a 45 mil tokens adicionales para hacer bien la parte bajo el agua del océano?» y al aviso de que Producción cotiza el baile con la hoja nueva. Antes, al Creador: «Sí, generá las dos» (hoja de «M», 3 créditos, a094c81) y «Sí, pasalas» (visto, 8b5af8c). Lectura del Motor (interpretación, no cita): sí al tramo B de los pasos 1 a 3 (tope total del encargo: 90 mil tokens, 0 créditos); sí a generar el baile de «M», sin número dicho, por lo que Producción confirma con él el costo exacto antes de lanzar. No cubre los pasos 4 a 8. Órdenes pasadas a Producción con la cita.

- **2026-12-11 · Motor: el dueño autoriza los pasos 4 a 8 del océano; aviso de límite de modelo.** Dueño, textual: «Paso 4 al 8 autorizado solo que hay un punto que vas a tener que seguir generando con opus porque fable esta cerca de su limite». Lectura del Motor (interpretación, no cita): sí a que Producción pinte por código los pasos 4 a 8 de TIN-EN-L-002 (estimado 190 a 260 mil tokens, 0 créditos); cuando el modelo actual llegue a su límite, el trabajo sigue con Opus. Orden a Producción: cuenta afinada por tramo antes de pintar; tramo por tramo, presentando cada uno al dueño; tope 260 mil con aviso cada 60 mil; sin poses nuevas ni esqueleto; claves de estructura intactas; nota de estado al cierre de cada tramo para continuar sin pérdida si cambia el modelo. No cubre el programa del Generador ni poses nuevas.

- **2026-12-11 · Motor: puerta de recursos antes de pintar; frenado el nado del océano.** El dueño pegó un aviso de Producción («flotan de pie, con postura de estar parados, porque no hay poses de nadar que se vean bien») y preguntó, textual: «esto lo dice audivisual esto lo debieron haber visualizado con el generador de prompts que paso?». Qué pasó: el Motor recomendó pintar directo desde el texto del sub-cerebro y dejó para después el control del Generador, que es el que cruza cada acción contra el inventario; Producción había avisado en su estimación que bajo el agua solo existen nadar, hundirse, tantear y flotar, y el Motor ordenó «con lo que existe» sin mostrarle al dueño qué se vería corto. Regla nueva en `historias/README.md` («Puerta de recursos»): ninguna historia se pinta sin el cruce de recursos, y lo que falta se le muestra al dueño antes de pedir su sí. Órdenes: a Producción, seguir solo con muro, luz y burbujas, no pintar cuerpos nadando ni empezar 4 a 8, y listar las poses de agua mínimas; al Generador, estimar el cruce de recursos de los pasos bajo el agua y 4 a 8, sin rehacer el paquete.

- **2026-12-11 · Motor: el dueño autoriza las 6 poses mínimas de nado de Tin y Tan.** Dueño, textual: «si», a la pregunta «¿Autorizás las 6 poses mínimas de nado, por 70 a 90 mil tokens?». Orden al Creador de personajes: bajar de cabeza A y B, flotar inclinado, flotar señalando, subir y agarrarse del muro, para los dos, en `bancos/pose/agua.json` con lámina de control; tope 90 mil tokens, 0 créditos; manos libres (el lápiz ya cayó) y caras asignadas por el Motor entre las ocho del motor. Producción le responde directo si el motor acepta el torso boca abajo y de qué lado queda el muro. Después Producción repinta solo los cuerpos del tramo bajo el agua y lo presenta. No autorizado: las 3 poses extra, los pasos 4 a 8 hasta nueva cuenta.

- **2026-12-11 · Motor: el dueño da por bueno a «M» y la animación de los pasos 1 a 3; pide que las acciones suenen en todos los videos.** Dueño, dicho a Producción, textual: «Con respecto a M estamos bien, con respecto a Tin y tan mejoramos la animación ahora solo cuando entran al agua no hay ruido como vas a corregir eso en este y otros videos». Producción lo corrigió de raíz (a541e38; 0 créditos, ≈ 14 mil tokens): `herramientas/sonidos_de_accion.py` con la tabla marca → sonido (salpicadura según su fuerza, ambiente bajo el agua); `sonido_canal.py` no pasa si una marca obligada queda muda; las pruebas por tramos llevan sonido; escrito en el método 2. Pendiente de tabla: pasos, carrera, lápiz contra el suelo. Los sonidos son sintetizados y nadie del equipo los oyó: los juzga el dueño; si suenan falsos, el paso siguiente es un banco grabado con licencia, que es descarga y pide su sí. Para el Generador: no escribe el sonido de cada acción; pide en la partitura música y silencios. Producción no empieza los pasos 4 a 8 hasta la respuesta del dueño sobre el sonido. Escrito en `historias/expectativa_del_dueno.md`.

- **2026-12-11 · Motor: regla del dueño, las leyes físicas no afectan los cuerpos de Tin y Tan; anulado el achatado.** Dueño, dicho a Producción, textual: «Ojo recorda que los cuerpos de tin y tan no se ven afectados por leyes fisicas todo lo demas si». El Motor había aprobado para el tramo 5 el verbo `achatarse` (Tin 0,25, Tan 0,15) como postura con causa física y había pedido al Creador el permiso en `JUGADAS.md`: las dos cosas quedan anuladas. Producción paró la pintada y repinta el tramo 5 sin achatado: la presión se ve en el farol que se achica y en burbujas más chicas. Lectura del Motor (interpretación, no cita): presión, frío, calor, peso o vacío no deforman ni hacen temblar a Tin ni a Tan; la física va en objetos, entorno y actuación; es la misma idea que «sin trajes especiales». Escrito en `canales/nostalgia-tin-y-tan/PARAMETROS.md` (regla fija), `historias/manual_de_escritura.md` (capa 2) y `historias/expectativa_del_dueno.md`. Avisados Creador, Generador y Producción (revisar también el temblor del tramo 4).

- **2026-12-16 · Motor: el dueño autoriza terminar el océano con música y arreglos.** Dueño, textual: «Si terminalo», a la pregunta «¿Autorizás que Producción le ponga la música y haga esos tres arreglos, por unos 52 mil tokens y 0 créditos?». Antes preguntó: «Porq vas a repetir las etapas si el video ya esta?». Orden a Producción, sin repintar los tramos aprobados: uniones 6→7, 3→4 y 4→5 con plano más cerrado; música y fondo por código según la partitura, a −14 LUFS; sonido de la firma del lápiz al abrir y al cerrar; subtítulo del tramo 9 fuera del mapa. Lo presenta Producción como video de prueba con música. No autorizado todavía: control previo, firmas, puerta (≈ 322 mil) ni publicación. Lectura del Motor (interpretación, no cita): al dueño se le nombra lo que falta, no «etapas», para que no parezca trabajo repetido.

- **2026-12-16 · Motor: el dueño da su visto al océano con música y pide un título atractivo.** Dueño, textual: «Me gusta lo unico que queda es el titulo que le vas a dar en youtube la vez pasada cambié un titulo porque no era nada atractivo en este caso s me ocurre resistirias estan en el hades en el oceano en ingles por supuesto». Producción entregó la prueba con música y arreglos (04b5d22; ≈ 48 mil tokens de 52 mil, 0 créditos). El título provisional «How Deep Is the Ocean, Really?» queda descartado como primera opción. Propuesta del Motor sobre la idea del dueño: «Would You Survive the Ocean's Hades Zone?» (41 caracteres, `revisar_titulo.py` PASA sin avisos); espera su sí. Sin demanda propia medida para esa frase. Riesgo: el video muestra la presión y la oscuridad, pero no responde en voz si una persona sobreviviría; se cubre en portada y descripción. Lectura del Motor (interpretación, no cita): el título se trabaja como pregunta que toca al que mira, no como frase de enciclopedia. No autoriza todavía la revisión para publicar ni la publicación.

- **2026-12-16 · Motor: el dueño afina el título del océano y pide traje nuevo para «M» con versión sin bandana.** Dueño, textual: «Seria correcto en ingles Would you survive the hades zone in the ocean . Lo que quiero es que lean primera hades zone es lo que impacta pero valida la gramatica /Lo otro que necesito es que le des indicaciones al creador de personajes para que me cambies el traje seria un traje similar al de la pelicula after earth con will smith es un traje inteligente no quiero que el traje cambie de momento solo necesito que M tenga un traje así y creame una versión sin bandana». **Título:** su frase es correcta en inglés («Would You Survive the Hades Zone in the Ocean?», 46 caracteres, PASA); para que se lea primero lo que impacta, el Motor propone «The Hades Zone: Would You Survive the Deep Ocean?» (49 caracteres, PASA). Espera su elección. **«M»:** orden al Creador: traje enterizo técnico inspirado en esa película sin copiar su diseño, fijo (no cambia de color ni de forma), en dos versiones, con y sin bandana; cara, pelo y complexión no cambian; parte de la hoja aprobada. Cotiza y pide el sí al costo en su conversación antes de generar (≈ 4,5 a 6 créditos, estimado). «Sin trajes especiales» es regla de Tin y Tan, no de «M». Sigue sin respuesta la revisión para publicar (única o cinco firmas).

- **2026-12-16 · Motor: título del océano elegido y regla nueva del gancho (título e imagen de entrada).** Dueño, textual: «y asi como los creadores de youtube que hacen una imgen llamativa para que la gente entre al video hace una imagen fuera de contexto mas con es tinte de hades zone con tin y tan con fuego en sus ojos, esto necesito que veas como el creativo y los miembros del equipo entienden tanto la logica del titulo como la logica de esa imagen son cosas fuera de contexto pero que estan inmersos en el video / este me gusta: The Hades Zone: Would You Survive the Deep Ocean». **Título final de TIN-EN-L-002:** «The Hades Zone: Would You Survive the Deep Ocean?» (PASA). Lectura del Motor (interpretación, no cita): el gancho no resume el video, agranda un detonante que está dentro; cada gancho nombra el segundo del video donde se cumple. Escrito en `historias/gancho_titulo_e_imagen.md`, con entrada en `PARAMETROS.md`, `manual_de_escritura.md` §8 y `expectativa_del_dueno.md`. **Generador:** desde la próxima historia entrega detonante, título, idea de imagen y ancla junto con el guion; reemplaza «How Deep Is the Ocean, Really?» en la publicación cuando vuelva a tocar el paquete. **Producción:** miniatura por código, dos versiones (sin texto y con «6,000 m»), tope 30 mil tokens, 0 créditos. **«M»:** traje definido por el Creador (f16cdc6), 4,5 créditos, espera el sí del dueño allá. Sigue sin respuesta la revisión para publicar.

- **2026-12-16 · Motor: el texto de la miniatura también es gancho, en dos niveles.** Dueño, textual: «El texto tendría q ser un hook tambien es algo necesito q entienda el equipo en este casi seria the hades zone y abajo hay deep is the ocean. The ades zone con letras impositivas son las que realzan y abajo con letras mas normales how deep its the ocean. Todo este texto abajo de las caras de tin y tan». Producción había entregado dos versiones (sin texto y con «6,000 m»; 0 créditos, ≈ 60 mil tokens contra 30 mil de tope, 35 mil de ellos en la consulta al director creativo). Orden: una versión nueva con «THE HADES ZONE» imponente y, debajo, «How Deep Is the Ocean?» en letra normal, las dos bajo las caras; tope 15 mil tokens, sin consultas a otros agentes. Lectura del Motor (interpretación, no cita): primero el detonante que golpea, después la pregunta que la gente busca; queda anulado lo que el Motor había escrito («el texto de la imagen no repite el título»). Regla en `historias/gancho_titulo_e_imagen.md`, punto 4. Las consultas a un director van con tope propio y con lo necesario resumido en el pedido.

- **2026-12-16 · Motor: el dueño acepta una revisión única para el océano y aprueba el traje de «M» con todas sus posturas.** Dueño, textual: «Si esta bien y lo M si pero asegúrate q quede con todas las posturas en este casi seria como otra versión de M asi que asegúrate q no cambie nada en algun video». Respondía a «¿la revisión antes de publicar la hacemos en una sola, de 80 a 120 mil tokens, que es la que recomiendo, o con las cinco firmas, de 322 mil o más?» y al traje de «M» por 4,5 créditos. Lectura del Motor (interpretación, no cita): **Océano:** una sola revisión que cubre los cinco puntos, solo para TIN-EN-L-002; la regla general de las cinco firmas sigue. Orden a Producción: arreglar la hoja en blanco del arranque, poner la portada de adentro, control previo, revisión y puerta; tope 120 mil tokens, 0 créditos; el registro dice «revisión única», no cinco firmas. Publicar es otro sí. **«M»:** sí a las 3 imágenes (4,5 créditos); las posturas se cotizan aparte y salen de la base aprobada; queda como versión propia, sin reemplazar el look anterior, con identificadores fijos y lista de control para comparar cada toma antes de presentarla.

- **2026-12-17 · Motor: voz enérgica elegida y regla del susurro.** Dueño, dicho a Producción, textual: «Elijo la A y cuando susurren no hay que bajar mucho el volumen que se mantenga el efecto pero que evite que la persona que esta viendo el video tenga que subir el volumen». Luego: «agrega esos elementos para que no se repita ese problema». Respondía a tres muestras de voz enérgica tipo locutor. Queda: Tin = Puck y Tan = Kore, las mismas voces, con estilos de energía en todo lo que no es misterio; el Generador lo escribe así en cada partitura. El susurro conserva el efecto sin bajar tanto el volumen: Producción lo nivela solo al armar (370f180, `herramientas/nivelar_voz.py`; una frase más de 4 dB por debajo de la mediana no deja armar). La palabra «Hades» se oyó mal en las tres muestras: se comprueba antes de la toma final.

- **2026-12-17 · Motor: el dueño aprueba el guion 2 del océano (649090c).** Dueño, textual: «Sí, aprobado», a la pregunta «¿Aprobás el guion para que Producción cotice la voz y la animación?». Antes preguntó cómo se integraban las 20 frases: se le explicó que la voz se graba entera y que de la animación se reutilizan los tramos 1–3 y 8–10 y se rehacen los 4–7. Orden a Producción: una toma de voz (opción A, nivel gratuito), puerta de recursos y cotización por tramo. Tope de 30 mil tokens; nada se anima sin otro sí. Se le informó el gasto del guion, ≈ 117 mil tokens contra 60 mil autorizados.

- **2026-12-17 · Motor: el dueño autoriza producir el océano guion 2 entero y pide que no se le pregunte en el camino.** Dueño, textual: «ya no me preguntes quedate trabajando ya tenes una referencia de como trabamos el video anterior y ya tenes feedback». Respondía a la pregunta de producir por partes (≈ 300 a 455 mil tokens, 0 créditos). **Lectura del Motor (interpretación, no cita):** dentro de una pieza ya cotizada y con guion aprobado, el equipo produce hasta el final con la v1 y las opiniones del público como guía, sin pedirle vistos intermedios ni permisos de tokens dentro del tope. Siguen necesitando su sí: los créditos, el dinero, instalar herramientas, pasar el tope y publicar. Orden a Producción: todo lo cotizado, tope de 455 mil tokens, una regrabación de las líneas 3 y 9 por «Hades», controles por partes y presentación final con la miniatura C. Al Generador: el resto del paquete (tope de 15 mil).

- **2026-12-19 · Motor: el dueño aprueba el océano guion 2 y ordena programarlo.** Dueño, textual: «Sigan, me gusta muchisimo, programa la publicación». Cubre TIN-EN-L-002, pieza 4a02e13806ee, con el título que eligió y la miniatura C. No dijo fecha: el Motor propone el domingo 2026-12-20 a las 16:00 de El Salvador, la hora de partida del calendario. `publicacion.md` reescrito para el guion 2, con la descripción lista. Lo programa el Manager de redes, que le manda el reporte de publicación al dueño.

- **2026-12-20 · Motor: el dueño aprueba el guion 1 del remake del universo, con condición.** Dueño, textual: «Lo apruebo tomando en cuenta lo que me pones en el comentario de sin confirmar». Respondía a «¿Aprobás este guion?», después de leer que dos frases podían cambiar: la ubicación junto a la Osa Mayor (línea 2) y la de los dinosaurios (línea 14). **Alcance:** el texto de `historias/2026-12-19_guion_universo_remake.md`; antes de grabar la voz se cierran los hechos marcados «falta» y, si una fuente no lo sostiene, la línea se ajusta sin cambiar la historia. **No cubre:** producir, gastar tokens de producción ni créditos, ni tocar TIN-EN-L-001 en YouTube. Al Generador: hechos. A Producción: cotización, sin producir. También preguntó si el océano puede salir como Short; el Motor le responde aparte.

- **2026-12-21 · Motor: los hooks entran al método de los ocho pasos.** Dueño, textual: «No inlcuiste en el metodo definir los hooks». Lectura del Motor: había reglas para el título, la imagen y los primeros tres segundos, pero nada obligaba a definirlos paso por paso. Desde hoy todo guion lleva su tabla de hooks (entrada, apertura, confirmación, pregunta madre, un relevo por cruce de paso y cierre), cada uno con su segundo, su pregunta y dónde se paga: `metodo/ganchos.md`, sección 6. Lo piden también el manual de escritura, el método del círculo y el método 1 (P5). Sin la tabla, el guion no se presenta. Sin probar en Studio; ningún programa lo comprueba todavía. **Remake TIN-EN-L-003:** tabla en la sección 5b del guion; tres refuerzos de imagen (brillo bajo la baldosa, raya que termina en punta detrás de ellos, lápiz sobre el hueco), sin cambiar líneas. Una propuesta para la línea 4 espera el sí del dueño. Al Generador: pasar los hooks al prompt, tope de 15 mil tokens. Producir sigue sin aprobarse.

- **2026-12-22 · Motor: el dueño aprueba la línea 4 nueva del remake del universo (TIN-EN-L-003) y su clave de estructura y de número (motor 9i).** Dueño, textual: «Sí a las dos», respondiendo a «¿Aprobás la línea 4 y la segunda lectura?». Línea 4 ya en `historias/2026-12-19_guion_universo_remake.md`: «Then let's go knock. It's a big universe. Grab that light!» (≈ +1 s). Instrucciones para los oficios, sin porqué: **10 tramos**; **la raya de luz termina en punta dentro del vacío**; **la raya y el vacío se muestran en perspectiva, nunca de frente**. Va al Generador una sola pasada con esto y las tres correcciones anotadas el 2026-12-21 (destello plateado después de la onda del papel; la luz viene de casa y no los alcanza; espacio negro entre el tramo suelto y esa luz). Producir el remake sigue sin aprobar.
- **2026-12-22 · Motor: pedido nuevo del dueño sobre el video viejo del universo (TIN-EN-L-001 v2, https://youtu.be/0p2PIG5OBss).** Dueño, textual: «Necesito que elimines el video del universo y lo publiques como short». Lectura del Motor: borrar el largo publicado y subir esa misma pieza como Short. Para eso hace falta una versión vertical o cuadrada (hoy es 16:9) que haga Producción, y que el Manager la publique. Borrar no se puede deshacer y se pierden las vistas y comentarios; el Motor le recomienda pasarlo a privado. Esperando la respuesta del dueño; nadie toca Studio ni produce nada hasta entonces.

- **2026-12-22 · Motor: el dueño elige pasar a privado el video viejo del universo (TIN-EN-L-001 v2, https://youtu.be/0p2PIG5OBss) en vez de borrarlo, y subirlo como Short.** Dueño, textual: «Privado». Respondía a «¿Lo pasamos a privado, que se puede deshacer y conserva sus vistas, o lo borramos para siempre?», después de su pedido «Necesito que elimines el video del universo y lo publiques como short». **Manager:** pasarlo a privado; si su método pide el sí en su conversación, lo pide ahí. **Producción:** cotizar la versión vertical o cuadrada de esa pieza para Short (hoy 16:9, ≈ 1,5 min), sin cortar los subtítulos ni a Tin y Tan; no produce sin el sí del dueño a la cotización. Publicar el Short: Manager, con el sí del dueño en su conversación. El remake TIN-EN-L-003 sigue aparte como largo; prompt listo (f934619, 109,4 s), producir sin aprobar.
