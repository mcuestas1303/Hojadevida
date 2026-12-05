# Peleas robustas y video largo con Shorts recortados (estudio del Motor)

> **Fecha:** 2026-12-05 · **Pedido del dueño:** «necesito que robustezcamos la animación de tin y tan mas en las peleas
> si para eso es necesario ahcer mas largo el video pues hagamoslo y del video comenzamos a sacar shorts fuera de
> contexto para atraer la atención al canal porque las peleas se siguen viendo sumamente basicas con respecto a los
> videos que les he pasado de referencia».
> **Qué es:** lectura en la web (animadores del género y páginas oficiales de YouTube) más el diagnóstico de Producción
> sobre el motor. «Leído» = se abrió la fuente; «de segunda mano» = resumen de terceros. No se vio ningún video: de los
> tutoriales se leyeron los subtítulos. Las conversiones de cuadros a segundos son cálculo nuestro.

## 1. Lo que cambia la estrategia

1. **Las horas vistas en el feed de Shorts no cuentan para el umbral de horas** del Programa de socios. Un video
   vertical de hasta 3 minutos **es un Short**. Para sumar horas, el video tiene que ser 16:9 (o durar más de 3 min).
   Fuentes: https://support.google.com/youtube/answer/72851 y https://support.google.com/youtube/answer/15424877 (leídas).
2. **El umbral se duplica el 2027-02-01** para quien entre después: 1 000 suscriptores y 8 000 horas en 365 días o 20
   millones de vistas de Shorts en 90 días (hoy: 4 000 horas o 10 millones). Anuncio oficial del 2026-08-10:
   https://blog.youtube/news-and-events/new-opportunities-to-earn-and-changes-to-the-youtube-partner-program/ (leído).
   Con las cifras actuales del canal (`estadisticas/datos/`) **no es realista llegar antes de esa fecha**; hay que
   planear contra el umbral nuevo y contra el nivel intermedio (500 suscriptores y 3 millones de vistas de Shorts o
   3 000 horas; no da reparto de anuncios; El Salvador figura como elegible según `plan_programa_de_socios.md`, sección
   1.2). La cuenta con la lectura de hoy está en la sección 11 de ese plan (Generador, 2026-12-05): el freno más cercano
   son los suscriptores, y publicar más de lo mismo no alcanza ningún camino.
3. **Recortar Shorts del video propio está respaldado:** «You won't be penalized for using your content in a video clip
   or Short» (https://support.google.com/youtube/answer/15824265, leído). El Short puede llevar un enlace al video
   relacionado, visible bajo el nombre del canal (https://support.google.com/youtube/answer/14075157, leído); los
   enlaces en la descripción de un Short no se pueden pulsar (de segunda mano).
4. **«Fuera de contexto» tiene un límite:** la guía oficial pide que el Short recortado tenga valor por sí solo y
   prometa lo que el largo entrega (https://blog.youtube/creator-and-artist-stories/youtube-related-videos-traffic-guide/,
   2026-07-14, leído). Lectura del Motor: «fuera de contexto» = un momento de pelea completo que no necesita la
   historia, no un fragmento sin remate.
5. **El canal más grande del género hace el camino inverso:** Alan Becker publica Shorts originales verticales de 13 a
   52 s y después los compila en un video largo (observado en su canal el 2026-12-05). Con un motor por código las dos
   cosas son lo mismo: **bloques de pelea** que salen como Short y que, unidos, forman el largo.
6. **El riesgo de política sigue siendo la plantilla,** ahora con una frase más precisa: personajes puestos en la misma
   situación una y otra vez con el mismo resultado (https://support.google.com/youtube/answer/1311392, leído). Una
   biblioteca de jugadas variada baja ese riesgo; un solo golpe repetido lo sube.

## 2. Por qué las peleas se ven básicas (diagnóstico de Producción, 2026-12-05)

| Qué falta | Estado en el motor |
|---|---|
| Vocabulario | Un solo golpe como jugada (usado seis veces en el short 5). No hay patada, combinación, esquive con contraataque, agarre, lanzamiento, barrido, caída con rebote ni levantarse |
| Encadenado | Cada golpe empieza y termina en guardia: es lo que más se lee como básico |
| Reacción del que recibe | Una pose y un desplazamiento; falta doblarse, girar en el aire, rebotar, derrapar, quedar aturdido |
| Peso | El muñeco es rígido: 11 números por pose, sin columna que se curve, sin giro de cadera u hombros, sin manos ni pies, sin estirar y aplastar. **Es la primera limitante** |
| Borrón y calcos | No existen |
| Impacto | Estrella y un cuadro; falta el corte de cámara en el contacto como parte de la jugada |
| Cámara | Por planos; no hay cámara de pelea |
| Entorno | Daños que se quedan; no hay golpear con el entorno ni contra él |
| Ritmo | Todo a 30 cuadros por segundo interpolado suave; falta el golpe seco de sostener cada dibujo dos cuadros |

## 3. Técnicas del género, con fuente (para la biblioteca de jugadas)

| Técnica | Regla práctica | Fuente |
|---|---|---|
| Anticipación | Sin toma de impulso el golpe se ve débil | Alan Becker, «12 Principles of Animation» (transcripción, leída) |
| Fuerza por número de intermedios | Entre dos poses: 0 intermedios = golpe violento; 3 = esquive; 5 = gesto suave | Misma fuente |
| Contraste de velocidad | El impacto va más rápido que la preparación y que el reposo | Hyun's Dojo, «Add impact… Part 2», https://www.youtube.com/watch?v=U6PI52-0hZM (2025-11-05, subtítulos) |
| Construcción | Bloqueos, esquives y golpes débiles antes del golpe fuerte | Misma fuente |
| Reacción | «a weak reaction would imply a weak hit» | Misma fuente |
| Pausa de impacto | Los dos se congelan en el golpe; más pausa a más fuerza. En juegos de pelea: ≈ 0,13 a 0,25 s para un golpe medio (≈ 3 a 6 cuadros a 24 por segundo); el que recibe tiembla | https://www.ssbwiki.com/Hitlag y https://critpoints.net/2017/05/17/hitstophitfreezehitlaghitpausehitshit/ (leídas) |
| Sacudida de cámara | 6 a 8 cuadros; alterna lados y baja la amplitud a la mitad cada dos cuadros | Alan Becker, «Camera Movement», https://www.youtube.com/watch?v=Np2LXXk-uHw (subtítulos) |
| Cámara lenta puntual | Justo antes o después del impacto; estelas: 3 copias al 25 % de opacidad, un cuadro desfasadas | Alan Becker, «Slow Motion», https://www.youtube.com/watch?v=_cVPVdbW8XE (subtítulos) |
| Borrón | El intermedio alargado dura 1 o 2 cuadros; en arco para lo muy rápido | https://en.wikipedia.org/wiki/Smear_frame; Becker |
| Cuadros de impacto | No abusar: hay mejores recursos | Hyun's Dojo, Part 2 |
| Entorno | Polvo, viento, escombros, muebles que se mueven o se rompen | Hyun's Dojo, Part 3, https://www.youtube.com/watch?v=PpJr1Aiw69g (2025-11-06, subtítulos) |
| Arrastre | Codo, luego antebrazo, luego mano; al frenar, pasarse y asentarse | Becker, 12 principios |
| Estirar y aplastar | Máximo estiramiento justo antes del impacto | Misma fuente |
| En doses | 24 cuadros por segundo; ataques y retrocesos sostenidos dos cuadros | https://jommish.tumblr.com/post/97767661888/animation-faq (2014, leído) |
| Coreografía | Acción y reacción en el mismo encuadre; empezar en desventaja; «two good hits = one great hit»; ganarse el final | https://nofilmschool.com/2014/12/jackie-chans-9-principles-action-comedy (leído) |
| Sonido | Que corresponda a la fuerza; no saturar | Hyun's Dojo, Part 3 |

No se hallaron cifras fiables de cuántos cuadros dura una anticipación o un cuadro de impacto; las del estudio de
referencias de Keter (medidas cuadro a cuadro) siguen siendo la tabla de tiempos del canal.

## 4. Duración y formato en el género (observado el 2026-12-05)

| Canal | Videos largos | Shorts | ¿Recorta del largo? |
|---|---|---|---|
| Alan Becker | Episodios de 9 a 20 min; piezas «Animation vs. X» de 2:24 a 11:28 | 13 a 52 s, verticales, originales | No: compila los Shorts en un largo |
| Terkoiz | Peleas de 3 a 6 min | No tiene | No |
| Gildedguy | 4 a 32 min | Promoción del estreno | Como promoción (por los títulos) |
| Hyun's Dojo | Peleas de 2 a 6 min | Tutoriales y promociones | Mezcla |

Las peleas de autor duran de 3 a 8 minutos. Ninguno de estos canales vive de recortes literales del largo.

## 5. Herramientas y reglas de YouTube para el recorte (oficiales, leídas)

- Short: hasta 3 minutos, cuadrado o vertical. Un Short de más de 1 minuto con reclamo de derechos queda bloqueado.
- Studio tiene «Clips and Shorts» para crear un Short desde un video propio; el largo queda enlazado solo
  (https://support.google.com/youtube/answer/15824265). Con un motor por código conviene más **volver a renderizar el
  bloque en vertical** que recortar el centro.
- Guía oficial: recortar los momentos de más energía, que se disfruten solos, con texto en pantalla, llamada a la
  acción en los últimos 5 segundos, y que el largo abra con lo prometido en los primeros 5 a 10 segundos
  (https://blog.youtube/creator-and-artist-stories/transitioning-your-long-form-content-to-youtube-shorts/, 2025-04-16).
- «Shorts performance doesn't negatively impact long form Video recommendations»
  (https://support.google.com/youtube/answer/11914225).
- Desde 2027, para seguir activo en el programa basta subir 2 largos o 5 Shorts cada 90 días, o cumplir un mínimo de
  horas o vistas.

## 6. Decisión del Motor: formato por bloques

1. **La unidad es el bloque de pelea** de 15 a 30 s: empieza y termina en pose limpia y contiene construcción, golpe
   fuerte y reacción. Se escribe como lista de jugadas de la biblioteca.
2. **Cada bloque sale como Short vertical**, se entiende solo y enlaza al largo con «video relacionado».
3. **El largo es la suma de bloques con historia** (propuesta del Generador: la historia base de Tin y Tan contada
   peleando, un acto por pregunta). Se renderiza en **16:9** para que sus horas cuenten; la acción se coreografía en la
   columna central para servir a los dos encuadres.
4. **Orden de publicación:** primero el largo (el enlace lo necesita), después los Shorts, uno por día (el feed
   repartió cada Short del canal en un solo día).
5. **Antes de todo eso, la prueba de 3 a 5 s** con el esqueleto nuevo y dos jugadas encadenadas, comparada con lo
   actual. Después un piloto de 60 a 90 s (dos a cuatro bloques). El largo de historia llega cuando la biblioteca tenga
   una docena de jugadas.
6. **Qué se mide:** vistas del largo que llegan desde Shorts, duración media vista del largo, suscriptores por Short,
   y costo por bloque (debe bajar con cada bloque, porque las jugadas se reutilizan).

## 7. Lo que no se pudo comprobar

- Qué pasa con un canal que alcanza el umbral actual antes del 2027-02-01 y se revisa después.
- Si este público mira minutos: no hay ningún video largo medido en el canal.
- Entrevistas de Alan Becker o Terkoiz sobre coreografía; cifras de cuadros de anticipación en fuente seria.
- Cuánto cuesta el esqueleto nuevo y la biblioteca: Producción lo mide desde el primer día.
