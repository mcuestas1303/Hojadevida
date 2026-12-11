# Cómo organizar al equipo para que la historia llegue bien escrita (2026-12-11)

> **Estado: investigación y propuesta de Producción, pedida por el dueño. No rige.** El sub-cerebro de historias, el
> método 1 y las definiciones de agentes son del Motor, del Generador y de Keter; este estudio es insumo para ellos.

## 1. De dónde sale

Dueño, textual (2026-12-11, en Producción, después de ver la prueba de orilla y agua):

«Es que cada vez te doy indicaciones sobre la escena que estamos creando y eso deberías poder definirlo vos o el
generador de prompts; para mí es prioritario crear el sub cerebro y aumentar las habilidades de escritura de prompts con
base a lo que te describo como expectativa. Podría parecerse a cortos tipo Disney, o como Pixar, como algún video de
referencia en los trends de YouTube, o en las ideas de YouTube, con base a los videos que te he pasado como referencia;
todas esas son fuentes de animación, siguiendo con la estructura que te pasé de los 8 pasos, y la historia podría ser
montada en cualquiera de esos escenarios. […] no es lo que yo quiera ver antes, es cómo se debería escribir el prompt
para generar la historia que busco y para aprovechar al máximo las herramientas que tenés de generación de videos; por
eso no considero que el problema sea la herramienta […] el problema es cómo el prompt lo está pidiendo; por eso te decía
que hay que buscar cómo capacitar más al equipo; igual siento que está desconectado el equipo; hay que considerar dejar
en un solo lugar los agentes que investigan y en otro solo los agentes que crean, o lo que consideres más adecuado;
también investigá eso».

## 2. Lo que encontré dentro del estudio (hechos, comprobados hoy)

1. **La investigación de Disney y Pixar ya existe y nadie la usa al escribir.**
   `estudios/2026-12-06_oficio_de_la_emocion_animacion_y_accion.md` (449 renglones, con fuentes) trae el método de
   historia (qué está en juego, «2 + 2», la espina de «por eso», un solo corazón por pieza), siete cortos sin diálogo
   como casos y reglas por oficio. Busqué su nombre en `metodo/1_generador_de_prompts.md`, en `MOTOR_DE_CONTENIDO.md` y
   en las definiciones de `director-creativo` y `director-de-prompts`: **cero menciones**. Se investigó y quedó en un
   estante. Lo mismo vale para `estudios/2026-12-06_gesticulacion_y_actuacion_de_personajes.md` (638 renglones).
2. **No hay nadie cuyo oficio sea escribir la historia de Tin & Tan.** En el equipo hay `guionista-interactivo`, pero es
   del canal infantil. Para adultos, el `director-creativo` fija público, emoción y gancho, y el `director-de-prompts`
   arma el prompt con la estructura fija. Entre los dos falta el oficio que en un estudio se llama historia: el que
   decide dónde pasa, qué hace cada cuerpo, qué quiere y qué siente cada personaje.
3. **La escritura pasa por dos relevos antes de llegar a quien dibuja** (Motor → Generador → Producción), y los oficios
   que saben qué se puede dibujar (animación, fotografía, el inventario de Producción) opinaban al final. La regla 6c/6d
   del Motor (2026-12-10) ya los mete antes del «texto final»; es un parche correcto sobre una cadena larga.
4. **El resultado medible de hoy:** el paquete decía «al borde del agua» y Producción inventó una masa de tierra. El
   dueño imaginaba un puerto o un acantilado. Nadie escribió el lugar.

## 3. Cómo lo hacen los estudios de animación

- **La historia tiene su propio departamento y trabaja antes que todos.** En Pixar toda película empieza en el
  departamento de historia; guionistas y directores trabajan *junto con* los dibujantes de guion gráfico, no antes que
  ellos. De ahí sale un carrete de historia (la película entera en dibujos fijos con sonido provisional) que recién
  entonces pasa a los que ponen el fondo y a los que animan
  ([Longreads](https://longreads.com/2014/03/13/the-secret-behind-pixars-storytelling-process/),
  [Bostonia](https://bu.edu/bostonia/summer14/pixar/)).
- **El dibujante de historia se pregunta dos cosas por escena:** cuál es el punto de la escena y qué debe sentir el
  público ([VCU Magazine, 2025](https://magazine.vcu.edu/2025-summer/the-inside-out-of-valerie-lapointes-story)).
- **Hay una mesa de crítica fija.** El «Braintrust»: colegas con experiencia que ven la obra en desarrollo y dicen qué
  no funciona; su trabajo, en palabras de Ed Catmull citadas por la prensa, es empujar hacia la excelencia y arrancar la
  mediocridad. No ordenan la solución: el autor la busca
  ([Longreads](https://longreads.com/2014/03/13/the-secret-behind-pixars-storytelling-process/)).
- **Del guion sale una lista de todo lo que hay que fabricar.** En las series, alguien hace el «desglose del guion»:
  la lista de personajes, fondos y objetos del episodio, y con esa lista se dibuja lo que falta antes de animar
  ([CGWire](https://blog.cg-wire.com/stages-of-an-animation-production-or-how-to-better-anticipate-problems),
  [Toon Boom](https://learn.toonboom.com/modules/animation-workflow/topic/pre-production)).
- **Disney investiga antes de escribir:** viajes y estudio del tema alimentan la historia
  ([No Film School](https://nofilmschool.com/2016/11/how-research-and-development-drive-story-creation-disney-pixar)).

Límite de estas fuentes: son artículos y entrevistas, no manuales internos. Lo del «Braintrust» viene del libro
*Creativity, Inc.* citado por terceros.

## 4. Cómo conviene repartir agentes (lo publicado por Anthropic)

- **Investigar se reparte bien; crear, no.** Un agente coordinador con ayudantes en paralelo rinde mucho en
  investigación, pero ese esquema «no encaja» cuando todos necesitan el mismo contexto o hay muchas dependencias entre
  ellos; además gasta alrededor de 15 veces más tokens que una conversación simple
  ([Anthropic, sistema de investigación multiagente](https://www.anthropic.com/engineering/multi-agent-research-system)).
- **Un encargo vago se malinterpreta.** Sus ayudantes repetían trabajo o entendían mal hasta que cada encargo llevó:
  objetivo, formato de salida, fuentes y herramientas, y límites (misma fuente). Es lo que nos pasó con «al borde del
  agua».
- **Empezar por lo más simple** y agregar agentes solo cuando haga falta; un texto que pasa por pasos fijos con un
  control entre paso y paso («cadena») da resultados predecibles; y un par «uno escribe, otro critica» funciona cuando
  los criterios de evaluación están escritos y claros
  ([Anthropic, «Building effective agents»](https://www.anthropic.com/research/building-effective-agents); es de
  diciembre de 2024, vale como principio).

## 5. Recomendación: tres salas, no dos

La intuición del dueño (separar a los que investigan de los que crean) coincide con lo investigado, con un ajuste: en
la sala donde se crea tienen que estar sentados también los oficios que producen, porque la historia depende de lo que
se puede dibujar y eso es «mucha dependencia» (sección 4).

| Sala | Quiénes | Qué entrega | Por qué así |
|---|---|---|---|
| **1. Investigación** | Motor con `comercial-inteligencia-digital`, `analista-de-video` y los expertos de canal | **Hoja de materia prima**: estadísticas, tendencia, preguntas reales, hechos comprobados, referencias desarmadas (qué hacen los videos que funcionan, plano por plano) | Se reparte bien en paralelo; no necesita saber dibujar |
| **2. Sala de historia** | Un escritor de historia (oficio nuevo o el `director-creativo` capacitado), `director-de-animacion`, `director-de-fotografia`, `disenador-de-sonido`, con el inventario de Producción a la vista | **Un solo documento: el guion de producción** (sección 6), más la lista de lo que no existe y a quién se le pide | Todos leen y escriben el mismo texto en la misma conversación; no hay relevo en medio de la escritura |
| **3. Producción** | La de hoy | La pieza | Ejecuta lo escrito. **Si le toca inventar un lugar, un gesto o una causa, devuelve el guion; no rellena** |

Y una **mesa de crítica** entre la sala 2 y la 3: un agente que no escribió el guion lo lee con la lista de la
sección 7 y dice PASA o qué falta. Es el «uno escribe, otro critica» con criterios escritos.

Qué cambia frente a hoy: el Generador deja de ser un relevo aparte y pasa a ser la sala de historia (o se funde con
ella); la regla 6c/6d deja de ser «llamar a animación y fotografía a revisar» y pasa a ser «escriben juntos». El
Estudio PYP ya trabaja en una sola conversación por la misma razón.

Lo que **no** recomiendo: meter todo (investigar, escribir y producir) en una sola conversación. La investigación llena
el contexto de datos que la escritura no necesita, y producir llena el contexto de código.

## 6. Cómo se escribe: el guion de producción

Cada escena lleva, en este orden (amplía las cinco capas del borrador del Motor con lo que Producción necesita):

1. **El punto de la escena y qué debe sentir el público**, en una frase cada uno.
2. **Qué está en juego:** qué quiere cada personaje aquí y qué pierde si falla.
3. **El lugar, con nombre propio:** qué es, de qué está hecho, a qué altura está cada cosa, qué hora es, qué luz hay,
   qué se oye, qué se mueve solo (olas, gaviotas, una cuerda). Y **qué objetos del lugar van a usarse** en la acción.
4. **La acción, plano por plano, una acción por plano**, cada una con su ficha de seis tiempos (`manual/18`): apoyo,
   anticipación, acción, contacto, consecuencia en el medio, recuperación y reacción del otro. Entre plano y plano tiene
   que caber un **«por eso»**; si solo cabe «y luego», falta la causa.
5. **La manera propia de cada personaje** de hacer esa acción (Tin presume; Tan mide), no «los dos se tiran».
6. **Lo que se ve en vez de decirse («2 + 2»):** qué deduce el público solo. La voz agrega el dato, no narra la imagen.
7. **La cámara y el encuadre** que lleva esa emoción, y **el sonido** de cada contacto.
8. **Con qué se hace cada cosa:** recurso del inventario, o «no existe: se pide a …» con su costo estimado.

Para las herramientas de generación de video por texto (Higgsfield), el mismo guion se traduce plano por plano a la
fórmula que piden esas herramientas: sujeto, acción, lugar, cámara, luz y estilo; **un sujeto, una acción y un
movimiento de cámara por plano**, entre 50 y 80 palabras
([Adobe Firefly](https://helpx.adobe.com/firefly/generate-video/generate-video-clips/writing-effective-text-prompts-for-generative-video.html),
[PixVerse](https://pixverse.ai/en/blog/ai-video-prompt-guide-7-tested-fixes),
[Magic Hour](https://magichour.ai/blog/write-effective-text-prompts-to-generate-ai-videos)).
Son guías de los fabricantes, sin estudio independiente; ya hay una base en `manual/09_prompts_maestros.md`.

### Ejemplo: los pasos 2 y 3 de «How Deep Is the Ocean», como estaban y como deberían estar

**Como llegó a Producción:** «Tin y Tan al borde del agua. A Tan se le cae el lápiz. Se tiran a buscarlo.»

**Como debería llegar** (ejemplo de Producción para mostrar el nivel; la historia la decide la sala de historia):

> **Punto de la escena:** el lápiz de Tan es lo único que ella no presta, y lo pierde por culpa de Tin.
> **El público siente:** el «uy» de ver caer algo que no se puede recuperar fácil; después, risa.
> **En juego:** Tan sin lápiz no puede terminar su mapa; Tin no puede quedar como el culpable.
>
> **Lugar: el muelle viejo del faro, al atardecer.** Un muelle de tablas grises, con dos tablas flojas y una que falta;
> pilotes con percebes; un farol de hierro al final; un bote de remos amarillo amarrado con una cuerda que cruje.
> El muelle está a un cuerpo y medio sobre el agua. Marea alta, agua verde oscura, casi quieta; el sol bajo pinta una
> franja naranja. Se oye la cuerda, el agua contra los pilotes y una gaviota parada en el farol.
>
> 1. **Tan dibuja.** Sentada en la punta del muelle, piernas colgando, la hoja en las rodillas. Saca la lengua al
>    trazar. *Por eso* no ve venir a Tin.
> 2. **Tin llega presumiendo.** Camina de espaldas contando algo con los brazos, pisa la tabla floja; la tabla se
>    levanta, él manotea para no caer *y por eso* su codo le da en el brazo a Tan.
> 3. **El lápiz sale.** La mano de Tan se abre; el lápiz gira en el aire, rebota una vez en el borde del bote (toc) y
>    cae al agua de punta. Corona pequeña de gotas, un anillo que llega hasta el pilote. La gaviota levanta vuelo.
> 4. **Silencio.** Tan se mira la mano vacía. Mira el agua. Mira a Tin, despacio. Tin sonríe con todos los dientes y
>    esconde el codo detrás de la espalda. (El público entiende quién fue sin que nadie lo diga.)
> 5. **Tin se tira primero, de bomba,** para arreglarlo a su manera: tres pasos de carrera, salto con las rodillas al
>    pecho, columna de agua que moja la hoja de Tan. *Por eso* Tan guarda la hoja mojada en el bote, se pone de pie en el
>    canto, mide con el pulgar, y entra de clavado limpio, casi sin salpicar.
>
> **Cámara:** plano general del muelle al abrir (se entiende el lugar); plano medio en el codazo con los dos en cuadro;
> el lápiz se sigue en un solo movimiento hasta el agua; en el silencio, la cámara no se mueve.
> **No existe y se pide:** muelle con bote (Producción, dibujado, porque el agua tiene que reaccionar); gaviota
> (Creador); posturas del pedido de `metodo/pruebas/2026-12-11_prueba_orilla_y_agua.md`.

La diferencia entre los dos textos es la que el dueño describe: el segundo no deja nada por inventar.

## 7. Lista de la mesa de crítica (PASA solo con todo en sí)

1. ¿Se dice en una frase qué quiere cada personaje y qué pierde?
2. ¿El lugar tiene nombre, materiales, alturas, hora, luz y sonido? ¿Podría dibujarlo alguien que no leyó nada más?
3. ¿Cada acción tiene sus seis tiempos y un apoyo de dónde sale?
4. ¿Entre cada plano y el siguiente cabe «por eso»?
5. ¿Cada personaje actúa a su manera, distinta de la del otro?
6. ¿Hay al menos un momento donde el público entiende algo que nadie dice?
7. ¿El giro lo causa una decisión o un descubrimiento, no una casualidad que salva?
8. ¿Cada cosa nombrada está en el inventario o tiene su pedido con dueño y costo?
9. ¿La escena sirve al paso del círculo de ocho pasos que le toca y al dato de la estadística que la motivó?
10. ¿Se puede contar la pieza entera en una frase con un solo corazón?

## 8. Lo que queda por decidir y de quién es

| Qué | De quién |
|---|---|
| Adoptar las tres salas y fundir o no el Generador con la sala de historia | Dueño, con el Motor |
| Crear el oficio de escritor de historia o capacitar al `director-creativo` | Keter y el Motor; cambiar una definición de agente la hacen ellos |
| Enlazar los estudios del 6 de diciembre al método 1 y a los agentes que escriben | Motor y Generador |
| El guion de producción como formato del paquete (reemplaza o absorbe la «hoja de producción» del 10 de diciembre) | Motor |
| Probarlo: reescribir L-002 completo con este formato antes de dibujar nada más | Motor; Producción no dibuja hasta recibirlo |

Costo de este estudio: ≈ 45 mil tokens estimados, 7 búsquedas, sin ayudantes, 0 USD.
