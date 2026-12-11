# Tin, Tan y el rival en otros universos

> **Versión 0.4 · 2026-12-11 · sin trajes especiales (regla del dueño). Versión 0.3 · 2026-12-05 · regla vista por el dueño con los cuatro universos de ejemplo: «Sí, van bien».**
> Lo lleva el Creador de personajes, que desde hoy **vela por la secuencia de la historia** en lo que toca a los personajes.

## Pedido del dueño (2026-12-05), textual

«Esto ultimo que vi de los personajes me parece porque algo a lo que no le habiamos puesto cabeza y es algo que necesito
que tengas cuidado con la secuencia de la historia de hecho debes velar por la secuencia de la historia es que si tin y
tan cruzan un portal es como si estuvieran cruzando a otra dimensión por lo mismo podria manter sus caracteristicas pero
deberia cambiar algo lo que se me ocurre es que cambie su voz porq bajo la teoria de universos en realidad es otro
personaje entonce define a tin, tan y duda en esos universos por ejemplo, tin y tan de la prehistoria por poner un
ejemplo y que algunos delementos de sus accesorios cambien por ejemplo tin y tan con tapa rabos. Los entornos tambien te
dije que quiero que lo mezclemos con la realidad entonces busca bancos de fotos y videos que sean gratis de lugares
turisticos, de fotos y videos panoramicas, fotos y videos del universo etc y mezcles nuestro cartoon lo que ya tenemos
planificado».

## Lo que el dueño ya respondió (2026-12-05, en la conversación del Motor), textual

«2. Sí son otros cuadernos ahora que ya aclaramos esto en el video largo eso se debe explicar obviamente no como algo
informativo sino como entender el universo sin explicarlo, 3. Otra vez elegí la voz con base a voces que atraen atención
por aspectos psicologicos y de frecuencia de sonido lo de la velocidad tambien tomala en cuenta una vez las tengas me
las mostras pero seria solo para saber y darte un feedback si es necesario ajustar algo de lo contrario basalo en lo que
te menciono 4. si en los casos donde lo decidas con base a tu analisis desde mi perspectiva es crear un hook indirecto y
tambien darle ese tinte que no es solo cartoon es como generar cierta sensación que es real».

- **Son otros cuadernos.** En el video largo se entiende viéndolo; nadie lo explica.
- **La voz de cada universo la elige el equipo** por investigación (qué atrae la atención, frecuencia, velocidad). A él
  se le muestran para opinar. Los perfiles de abajo son el punto de partida para esa elección, que lleva el Motor.
- **La lámina del entorno** se hace cuando el análisis del equipo lo decida. Para el dueño el entorno es un gancho
  indirecto y lo que le da al video la sensación de que no es solo caricatura.
- Qué universo se visita en cada video lo decide el equipo con el tema y las estadísticas; al dueño se le muestra.

## Sin trajes especiales (regla del dueño, 2026-12-11)

Textual: «tin y tan se adecua al escenario o historia que se esta trabajando de hecho evita que tengan trajes especiales
es como si tuvieran super poderes para esta en el espacio y al fonde del mar o dentro de un volcan activo sin trajes».

- **Ningún universo ni escenario les pone equipo de protección o de supervivencia:** casco, mochila de aire, escafandra,
  máscara, traje ignífugo. En el espacio, bajo el mar o dentro de un volcán van con su aspecto de base. Vale también para el rival.
- Aplicado el 2026-12-11 al universo «espacio» de `universos.json`: fuera casco de burbuja, mochila de aire, antena y cinturón.
- **La voz del espacio va sin radio** (orden del Motor, 2026-12-11): la radio era la del traje. Tin, la de origen sin filtro y con
  la misma energía; Tan, la de origen sin filtro y más pausada. En el espacio la voz deja de ser un cambio del universo.
- **Las prendas de época se quedan (dueño, 2026-12-11).** A la pregunta «¿Se quitan solo los trajes de protección, o también
  las prendas de época?» respondió, textual: «2. Los trajes de protección». Taparrabo, faldellín, túnica, yelmo y capa no se tocan.
- La biblioteca de `herramientas/fabrica.py` conserva las piezas `casco_burbuja`, `mochila` y `antena`; no se usan en Tin, Tan ni el rival.

## La regla

Quien sale del portal **no es el mismo Tin ni la misma Tan: es el Tin y la Tan de ese universo.** Se reconocen a primera
vista y a la vez algo cambió. Para que eso se cumpla siempre igual, cada rasgo está en una de dos listas.

| No cambia nunca (por eso se les reconoce) | Cambia en cada universo (por eso es otro) |
|---|---|
| Forma y color de la cabeza: Tin naranja `#E07A2E`, Tan verde `#2F7F7A` (decisión del dueño del 2026-11-26: conservan sus colores) | **La voz** (perfil por universo, abajo) |
| Lentes redondos de Tin; pestañas de Tan | **El material de cada accesorio**, no su lugar |
| Proporciones del cuerpo de palitos y la mano del gesto | **La ropa**: aparece una prenda del universo (taparrabo, faldellín, túnica); nunca un traje de protección |
| **El lugar de cada accesorio**: Tin lleva siempre algo en la cabeza con una saliente al frente (donde va la visera); Tan lleva siempre un rodete arriba y algo al cuello, y el mostaza sigue siendo suyo | La técnica de dibujo del mundo (requisito A17) |
| **El lápiz.** Hay un solo lápiz y es el mismo en todos los universos | El sonido con que entra el rival |
| El rival: madeja, rizo de pregunta sin punto, dos huecos, sin boca y sin voz | Lo que el rival trae pegado de ese universo |

**El rival es el mismo en todos los universos.** No hay «un rival de la prehistoria»: es la misma pregunta, que cruza
detrás de ellos y se lleva enredado algo del lugar. Así lo pide el registro de pistas («el rival es siempre el mismo»).

## Cómo se define un universo nuevo

1. Una entrada en `universos.json`: por cada uno de los tres, sus accesorios (de la biblioteca de `herramientas/fabrica.py`,
   `python herramientas/fabrica.py piezas`), una frase de qué cambió, su perfil de voz y el entorno.
2. `python herramientas/fabrica.py universo <carpeta> personajes/universos/universos.json <id>` dibuja la lámina:
   el de origen al lado del de ese universo, de frente, perfil, espalda, gesto, camina y corre. 0 créditos.
3. Se mira la lámina con la lista de arriba: si en miniatura Tin deja de ser Tin, sobra un cambio.
4. Se le muestra al dueño. Cuando un prompt lo usa, pasa a la tabla «Universos visitados» y Producción lo lleva al motor.

## Voz

La voz es el cambio que el dueño pidió primero. Lo más barato es **no generar otra voz**: se toma la misma grabación y
se le cambia el tono, la velocidad o el espacio en edición (0 créditos). Si la prueba a ciegas de voces locales que
lleva el Motor sale bien, cada universo puede tener además su propia voz local, también sin créditos.

| | Tin | Tan | El rival |
|---|---|---|---|
| **Origen (el cuaderno)** | Hombre joven, timbre medio y brillante, rápido, entusiasta: el que se lanza primero | Mujer joven, timbre medio, clara y con ironía: la que comprueba | Sin voz |
| **Lo que no debe sonar en ningún universo** | Voz de ardilla o de niño, robot, locutor de anuncio, acentos imitados de pueblos reales, la voz de una persona real | Lo mismo | Nunca habla |

El perfil de cada universo está en `universos.json` (campo `voz`). Cómo se hace en audio lo decide el diseñador de sonido.
**Ninguna estadística del canal dice todavía que cambiar la voz retenga más: entra como hipótesis.**

## Universos visitados (continuidad)

Una fila por cruce, desde que el prompt se escribe; se confirma cuando el video se publica. Antes de escribir un prompt con portal se mira esta tabla: un universo
ya visitado tiene que verse y sonar igual que la primera vez.

| Video | Universo | Quién cruza | Qué se llevó o dejó cada uno | Estado |
|---|---|---|---|---|
| Short 6 (en producción; código según `registro_codigos.md`) | Lado B en collage | Tin, Tan y el rival | Cambió la técnica; **no cambiaron voz ni accesorios**: se escribió antes de esta regla | No se toca. Si hace falta explicarlo: fue el primer cruce y todavía eran ellos |
| `TIN-EN-L-001` versión 2 (piloto, en producción) | **No es otro universo:** doblez de la misma hoja del cuaderno (tramo 10) | Tin, Tan y el rival | Cambia la técnica (trazo de cuaderno: sin borde de tijera, línea de lápiz repasada; el rival pasa a tinta por estar en hoja clara). **No cambian voz, accesorios ni diseño** | Confirmado por el dueño el 2026-12-08: «Sí, mismo cuaderno» (`REGLAS_CEREBRO.md`). Vale para este piloto; no decide los portales a otros universos ni sus voces |

## Dónde toca la historia ya escrita

La biblia del universo está en el Drive («Tin & Tan - Universo…»), no en este repositorio. El Generador de prompts la
revisó contra esta regla el 2026-12-05.

1. **Coincide con lo sellado:** «otro personaje con los mismos rasgos», un solo lápiz y un solo rival. No hay que cambiar nada.
2. **Son otros cuadernos, no hojas nuevas** (confirmado por el dueño el 2026-12-05). Las tres hojas (Día, Noche,
   Voltaje) siguen siendo paletas.
3. **No es un viaje en el tiempo.** La biblia dice que el Cuaderno no tiene pasado ni futuro inventados y que las fechas
   del video son siempre las del mundo real. El dueño dijo «otra dimensión» y «universos», no «el pasado». Por eso:
   - el universo de llegada es **un lugar con esa estética**, no una época visitada: «el universo de piedra», no «el año 10 000 a. C.»;
   - nadie dice ni se rotula «viajamos a», un año ni «hace X años» como si estuvieran allí;
   - los hechos que dice Tin llevan fecha del mundo real («lo que sabemos hoy…»);
   - el Tin y la Tan de ese universo **viven ahí**: no vienen del pasado.
4. **Lo que el rival trae pegado es una pista** y va al registro de pistas (lo anota el Generador): prehistoria, un hueso
   bajo la madeja y una piel a la cintura; Egipto, una banda dorada y un collar que no le cierra; Edad Media, una corona
   de hierro y un cinturón con hebilla; espacio, nada (antes era un casco de burbuja: se quitó el 2026-12-11 por la regla
   «sin trajes especiales»; el Generador decide si esa pista se reemplaza por otra que no sea protección).

## Claves de estructura y de número (motor 9i)

El método está en `MOTOR_DE_CONTENIDO.md`, 9i. La revisión del Creador contra la historia base y las condiciones para
los personajes son secreto del universo: están en la carpeta privada del canal (`canales/nostalgia-tin-y-tan/universo/`,
que no se sube) y en el Drive.

## Costo y control

- **Voz.** Cambiar tono, velocidad o espacio de la misma grabación en edición: 0 créditos por universo. Una voz nueva
  generada por universo cuesta créditos por frase y hay que firmarla; choca con el pedido del dueño de abaratar la voz.
  Se decide junto con la prueba de voces locales que lleva el Motor.
- **Aviso (2026-12-11): el borde blanco de recorte quedó bajo candado.** La ficha de Tin fija «sin halo ni borde añadido»;
  la regla de partida de abajo (collage con borde blanco sobre foto real) no se aplica sin `traje_autorizado` del dueño.
  Mientras tanto el contraste se busca en el fondo (oscurecer, desenfocar o elegir la zona donde actúan).
- **Contraste sobre fondo real.** Ya no se mide contra un color plano. Regla de partida: sobre foto o video real las
  figuras van **en collage, con su borde blanco de recorte**, que las separa de cualquier fondo; aun así se mide ≥ 3:1
  en la zona donde actúan, fondo por fondo, antes de la animática.
- **Cada fondo real** lleva su fila en `entornos_reales/fondos.json` y en el `licencias.md` del proyecto, y pasa el
  filtro de políticas: sin personas reconocibles y sin marcas.

## Ejemplos dibujados

Prehistoria, antiguo Egipto, Edad Media y espacio: `canales/nostalgia-tin-y-tan/pruebas/2026-12-05_universos_y_fondos_reales/`.
Son ejemplos para ver la regla funcionando. Qué universo se visita lo pone el tema del video, y el tema lo pone la demanda.
