# Orden de prueba · copiar el movimiento de una referencia a Spike

> **Estado: BORRADOR. Espera la confirmación del dueño.** El pedido llegó relatado por Keter; nada se descarga, se sube
> ni se genera hasta que el dueño lo confirme en la conversación del Motor.

## 1. Origen

Dueño, relatado por Keter (2026-12-11): «con esas herramientas quiero que crees el video del perrito pero con spike y
la misma musica le das las indicaciones al motor generador de contenido» y «Si validamos le queda ese recurso al sub
cerebro para creación de recursos o replicar recursos».

**Qué se prueba:** un método, no una pieza. Si sirve, queda en `historias/fuentes_y_recursos.md` como recurso del
sub-cerebro: «tomar el movimiento de una referencia y ponérselo a un personaje nuestro».

## 2. Materia prima

- **Referencia de movimiento:** un reel de Instagram, etiquetado por su autor como contenido de IA (enlace en poder de
  Keter y de Producción; no se copia aquí). Un perro que baila de pie en una pasarela. 14 s, vertical, 4 tomas.
- **Personaje:** Spike, del registro (`personajes/spike/ficha.md`, imagen aprobada `referencias/principal.jpg`). No
  cambia: púas naranja neón enteras, chándal morado, boa amarilla, plataformas blancas.
- **Herramienta:** control de movimiento de Higgsfield (recibe la imagen del personaje y el video de movimiento).
  Gasta créditos.

## 3. Decisiones del Motor

> Los puntos 2 y 3 **no están decididos**: el dueño pidió «el video del perrito pero con spike y la misma musica». Son
> recomendación del Motor y van a él como pregunta. Opciones para la música (planteadas por Keter): a) el video sale
> sin música y al publicar en Instagram o TikTok se le pone el audio desde la propia aplicación; b) el audio va dentro
> del archivo, con riesgo de reclamos en YouTube. Opciones para el escenario: el de la referencia o uno nuestro.

> **Música: decidida por el dueño (relatado por Keter, 2026-12-11): «PBV2 b y manejarlo como audio original».** El
> audio de la referencia va dentro del archivo. El riesgo de reclamos de derechos, sobre todo en YouTube, se le avisó y
> lo decidió igual. Qué significa «manejarlo como audio original» al publicar lo confirma él con el Manager de redes.
> El punto 3 de abajo queda sin efecto. La toma de prueba sigue sin audio: mide el cuerpo.

1. **Primero una sola toma, no las cuatro.** La toma 2 (de frente, balanceo de brazos, ≈ 2,5 s), a 720p. Spike es alto
   y flaco y el perro es bajo y ancho: si el cuerpo se deforma, se sabe gastando lo mínimo.
2. **Del video ajeno se toma el movimiento, no el escenario.** La pasarela, el público y la luz del reel son obra de
   otro autor. Para la prueba privada puede usarse el fondo de la referencia y comparar; **para cualquier cosa que se
   publique, el lugar lo escribe el sub-cerebro** (lugar con nombre propio) y es nuestro.
3. **La música del reel no se usa en nada que se publique.** No es nuestra y no se sabe qué canción lleva. Para la
   prueba no hace falta audio: lo que se mide es el cuerpo. Si la pieza sigue, la música se elige de un banco con
   licencia o se compone.
4. **La referencia no entra al repositorio** ni a ninguna carpeta pública. Se usa y queda solo en local.
5. **Una sola generación por toma.** Si sale mal, se informa qué falló y cuánto costaría rehacerla.

## 4. Qué entrega Producción

Antes de generar: la cotización en créditos de la toma 2 (y, aparte, de las cuatro tomas).
Después: el clip, tres fotogramas revisados contra la ficha de Spike (¿púas enteras?, ¿proporciones?, ¿manos y pies?),
créditos reales, y un juicio: sirve como método, sirve con condiciones o no sirve.

## 5. Lo que necesita el sí del dueño

| Qué | Por qué |
|---|---|
| Descargar el reel a la PC y subirlo a Higgsfield como referencia de movimiento | Es una descarga y es enviar material a un servicio externo |
| Gastar los créditos de la toma 2, con el número a la vista | Regla de créditos |
| Qué hacer con la música | Él pidió «la misma música»; el Motor recomienda no usarla en nada publicado |
| Si esto es solo prueba de método o va a ser una pieza para publicar | Cambia el lugar, la música y el formato |

## 6. Segunda prueba: el mismo video, combinando lo gratuito con Higgsfield (dueño, 2026-12-11)

Dueño, textual: «La variante gratuita la veo tambien para combinar trabajo fuera de las herramientas para abaratar y
luego usar higgsfield por ejemplo» y «aplicalo para lo que estamos haciendo de spike y vemos si funciona».

La primera prueba (toma de 3 s, 28 créditos) quedó aprobada por el dueño: «Aprobado me gusta como se vé».

**Qué se prueba ahora:** si partiendo el trabajo se paga menos y se resuelven las dos reservas (zapatillas en vez de
plataformas; escenario copiado de la referencia).

| Paso | Dónde | Costo |
|---|---|---|
| 1. Recortar las tres tomas del reel y dejarlas en la duración que el modelo acepta | Local (ffmpeg) | 0 |
| 2. Elegir o preparar una imagen de Spike de cuerpo entero donde se vean las plataformas, de las ya aprobadas | Local | 0 |
| 3. Transferir el movimiento **con el fondo de la imagen de Spike** (estudio liso), no con el del reel | Higgsfield | Créditos: los cotiza Producción |
| 4. Separar a Spike del fondo liso y ponerle un escenario | Local o por código | 0, si se puede; se comprueba |
| 5. Unir las tomas y poner el audio que decidió el dueño | Local (ffmpeg) | 0 |

**Orden de la prueba:** primero una sola toma por los pasos 2 a 4, para saber si el recorte del fondo sale limpio en
la PC (púas, boa de plumas y plataformas blancas sobre fondo claro son lo difícil). Si sale, se cotiza el resto.

**Qué se compara al final:** créditos y resultado de este camino contra hacer todo dentro de Higgsfield.

**Necesita el sí del dueño:** los créditos del paso 3, con el número a la vista. El escenario propio (paso 4) lo
escribe el sub-cerebro si la prueba pasa.

## 7. Decisión del dueño sobre el escenario (2026-12-11)

Dicho a Producción, al preguntar para qué servía la segunda pasada: «Es lo que quiero que salga en el escenario que ya
está el mismo del perro». El video completo ya generado (98 créditos, 14,04 s) es lo que pidió, con su escenario. La
segunda pasada de 23 créditos no se hace y la sección 6 (plan combinado) queda sin objeto para este video; la regla de
costo sigue valiendo para otros recursos.

Queda abierto: el audio (el clip está mudo; la música del reel es de otra cuenta y el dueño decidió «manejarlo como
audio original»); el riesgo de reclamo por imitar escenario y público, que mira el Manager de redes antes de publicar;
las zapatillas en vez de plataformas, que el dueño no pidió corregir. Es una prueba: para publicarla hacen falta
proyecto, ficha, reporte y firmas.
