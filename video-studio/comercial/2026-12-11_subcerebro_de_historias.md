# Sub-cerebro de creación de historias · borrador v0.1 · 2026-12-11

> **Estado: SUPERADO el 2026-12-11 por `video-studio/historias/` tras la respuesta del dueño. Queda como registro.**

## 1. De dónde sale

Dueño, textual (2026-12-11, al ver la prueba de orilla y agua; relatado por Producción):

«considero que el fallo con base a mi expectativa está en el prompt; el prompt no está cuidando los detalles en la
creación de la historia; por ejemplo, has creado una masa de tierra y está bien, pero el creativo no está siendo
creativo; por ejemplo me imagino un puerto o un acantilado o incluso una imagen real empalmada al cartoon; me da la
sensación que el creativo no sabe escribir considerando leyes físicas, descripción de entorno, descripción de detalles
de cómo se comportan, qué hacen, qué sienten, qué dicen, etc.; solo considero que el creativo debe saber escribir un
buen prompt que cuenta una excelente historia que provoque emociones y sepa decirte a ti y a las herramientas cómo se
va a producir un video; considero que ese es el mayor fallo ahorita y es lo que debemos robustecer; la vez pasada te
describía historias como las de Disney e investigaste. Hay que crear un sub cerebro para creación de historias; debe
quedar definido de dónde tomar ideas, qué recursos, cómo solicitar recursos si no los tiene, crear recursos si es
necesario, para crear buenas historias; es como si el creativo tomara la información de las tendencias y creara
historias con base a esas estadísticas, ¿me explico? O mirá cómo obtenés la información de mí para poder aterrizar eso,
porque ya gastamos mucho haciendo intentos y seguimos sin crear lo que busco».

Lectura del Motor (interpretación, no cita): hasta hoy el estudio tuvo método para medir, para ordenar y para producir,
pero no para **escribir**. La orden decía «se tiran al agua» y cada oficio de abajo rellenaba lo que faltaba con lo
más simple que tenía a mano. El agua de la prueba está bien; lo que falló es que nadie imaginó el lugar.

## 2. Qué es

Una carpeta del estudio (`video-studio/historias/`) con lo que el creativo necesita para escribir, y un orden de
trabajo que termina en algo que el dueño puede ver y corregir **antes** de que se anime nada.

## 3. Las seis partes

### 3.1 De dónde salen las ideas

| Fuente | Qué aporta | Dónde está hoy |
|---|---|---|
| Estadísticas del canal | Qué retuvo, qué no, edad y país reales | `estadisticas/datos/` (solo en local) |
| Demanda medida | Qué busca la gente y cómo lo pregunta | Barridos y radar de tendencias |
| El dueño | Ideas, imágenes que tiene en la cabeza, lo emocional | **No hay dónde anotarlas: se pierde en los chats** |
| Referencias que el dueño señala | La vara de calidad | Guía de estilos de Keter; referencias sueltas |
| Hechos comprobados | Lo que se puede afirmar | Hoja de hechos de cada pieza |

Regla: la estadística dice **de qué** hablar y a quién; la historia la pone el creativo. Ninguna de las dos reemplaza
a la otra.

### 3.2 Cómo se le saca la información al dueño (lo nuevo)

Antes de escribir una sola línea, una **entrevista corta de elección**: cinco o seis preguntas, cada una con dos a
cuatro opciones concretas y, cuando se pueda, con una imagen fija por opción. No se le pregunta «¿cómo lo imaginás?»
en abierto.

1. **El lugar:** ¿dónde pasa? (ej.: puerto de madera, acantilado, playa, foto real con el dibujo encima).
2. **A qué se parece:** ¿qué historia conocida tiene el tono que buscás?
3. **Qué siente el público al final:** una emoción, no tres.
4. **Quién cambia y en qué.**
5. **Qué no querés ver.**
6. **Qué tan real es el mundo:** dibujo entero, mezcla con foto real, u otro.

Las respuestas quedan escritas en `historias/el_dueno_dice.md`, con fecha, y se reutilizan: lo que dijo para una pieza
vale para la siguiente hasta que diga otra cosa.

### 3.3 Banco de recursos

Qué hay para contar una historia, en un solo lugar: personajes y sus maneras, lugares ya dibujados, objetos, efectos,
sonidos (el inventario de Producción), estilos con nombre (guía de Keter) y bancos gratuitos con licencia clara. Y una
lista aparte: **lugares y recursos que no existen todavía**.

### 3.4 Cómo se pide o se crea lo que falta

| Falta | A quién se pide | Qué necesita el sí del dueño |
|---|---|---|
| Una pose o un personaje | Creador de personajes | Solo si cuesta créditos |
| Un lugar, un efecto, una acción | Producción, con su costo estimado | Si pasa el tope de la pieza |
| Una foto o textura real | Banco gratuito con licencia guardada | Descargar: siempre |
| Algo que ninguna herramienta gratuita hace | Se le presenta al dueño con costo | Siempre |

### 3.5 Cómo escribe el creativo

Cada escena se escribe en cinco capas, en este orden, y ninguna se salta:

1. **El lugar, con nombre propio:** qué es, de qué está hecho, qué hora es, qué se oye, qué tiene de particular. «Una
   orilla» no vale; «un muelle de tablas viejas con un bote amarrado y gaviotas» sí.
2. **Los cuerpos:** cada acción con su ficha de seis tiempos (manual 18) y la manera propia de cada personaje.
3. **La conducta:** qué quiere cada uno en ese momento, qué hace para conseguirlo y qué esconde.
4. **Lo que siente y lo que dice:** la emoción se ve en el cuerpo antes de oírse en la voz.
5. **Cómo se produce:** con qué recurso del banco se hace cada cosa, o «no existe: pedir».

La estructura sigue siendo el círculo de ocho pasos. Lo que se investigó sobre cómo cuentan los grandes estudios se
reúne aquí como oficio del creativo; **el Motor tiene que ubicar esa investigación en el repositorio antes de citarla:
hoy no la tiene a mano**.

### 3.6 Ver antes de gastar

Entre el texto y la animación entra un paso nuevo: **guion ilustrado**. Producción pinta fotogramas fijos de los
lugares y de los momentos clave (uno por paso del círculo, como mínimo). El dueño aprueba o corrige ahí. Sin su visto
sobre el guion ilustrado no se anima.

**No es gratis** (rangos de Producción, de memoria, sin medir):

| Qué | Primer fotograma | Cada fotograma más en el mismo lugar | Diez fotogramas en dos lugares |
|---|---|---|---|
| Lugar nuevo dibujado en el motor | 25 a 45 mil tokens | 3 a 8 mil | 80 a 140 mil |
| Foto real de banco gratuito con el dibujo encima | 10 a 20 mil | 2 a 5 mil | 35 a 70 mil |

- Lo dibujado queda hecho para animar después: no se paga dos veces.
- En una foto real nada reacciona: el agua no salpica sola y la cámara casi no se mueve. Sirve para planos de situación
  o de asombro, no para donde hay contacto físico. Descargar la foto necesita el sí del dueño, lleva su licencia
  anotada y no va al repositorio.
- Regla propuesta: lugar dibujado donde hay acción física; foto real donde solo se mira. Tope por guion ilustrado: lo
  fija el Motor en cada orden.
- Para ahorrar: primero **un solo fotograma del lugar principal**; si el dueño lo aprueba, el resto.

## 4. El orden de trabajo, de punta a punta

1. Estadística y demanda → tema (Motor).
2. Entrevista corta al dueño (Motor) → `el_dueno_dice.md`.
3. Historia en cinco capas sobre el círculo (creativo del Generador, con animación y fotografía).
4. Lista de lo que falta → pedidos.
5. Guion ilustrado en fotogramas fijos (Producción) → **visto del dueño**.
6. Hoja de producción, voz, animación, sonido.

## 5. Quién hace qué

- **Motor:** tema, entrevista, mantener este sub-cerebro, cerrar el texto.
- **Generador (director creativo):** escribe la historia en cinco capas.
- **Animación y fotografía:** cuerpos, cámara, luz y entorno.
- **Producción:** inventario, guion ilustrado, producir.
- **Keter:** referencias y estilos con nombre.
- **Creador de personajes:** poses y personajes que falten.

## 6. Lo que el dueño tiene que decidir

1. Si esta estructura es lo que pidió, o qué le cambia.
2. Si la entrevista de seis preguntas es la forma en que quiere dar sus ideas, o prefiere otra (audio, imágenes de
   referencia, una charla).
3. Si el guion ilustrado en fotogramas fijos pasa a ser obligatorio antes de animar.

## 7. Costo y dudas del Motor

- Armar la carpeta y escribir los archivos: trabajo del Motor, sin ayudantes; no hay cifra todavía.
- No está probado que cinco capas den historias mejores: se mide en la primera pieza que pase por aquí.
- Riesgo: que el sub-cerebro se vuelva otro documento largo que nadie lee. Por eso cada parte tiene que caber en una
  pantalla y el paso que manda es el guion ilustrado, que se ve y no se lee.
