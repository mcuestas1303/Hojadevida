# Tin

> Creado el 2026-11-20 para el canal de videos de palitos (hoy «Tin & Tan»; su definición vigente está en
> `video-studio/canales/nostalgia-tin-y-tan/PARAMETROS.md`, 2026-11-24). Pedido del dueño, textual: *«crea los nuevos
> personajes seria tin & tan es para los videos que parecen palitos»*. **Versión 1 aprobada por el dueño el 2026-11-21** («si me gustan»).
> El diseño vive en código: `video-studio/herramientas/palitos.py` (`PERSONAJES["tin"]`). Las hojas de `referencias/`
> salen de ese archivo con `python3 video-studio/herramientas/palitos.py hojas <carpeta>`.

- **ID:** `@tin`
- **Nombre:** Tin
- **Rol / arquetipo:** el que responde con datos. Toma la pregunta de Tan y la contesta con hechos
  comprobados, cada uno con su fuente; hace la cuenta cuando la cuenta es lo que mejor responde.
- **Edad aparente:** adulto (sin edad marcada)
- **Personalidad en una línea:** preciso y entusiasta con los datos; se emociona cuando la respuesta cierra («eureka»).
- **Público / canal:** adultos, sin edad fija (el que tenga la demanda del tema); canal «Tin & Tan» (inglés, EE. UU.).
  **Nunca** en contenido infantil.
- **Voz:** **Puck**, del modelo `gemini-3.8-flash-tts` de Gemini, nivel gratuito (0 créditos, 0 dólares). Aprobada por el dueño el 2026-12-08 al oír el diálogo de prueba («aprobadas las dos»; cita en `REGLAS_CEREBRO.md`). **Vale para la línea en inglés del universo de origen.** Se genera por programa, junto con Tan en la misma toma, con un estilo por línea en inglés (dos a cuatro palabras) tomado de la partitura; nunca se enlaza una clave de pago y en el texto no va ningún secreto del universo ni dato personal. **Sin decidir:** su voz en otros universos (`personajes/universos/UNIVERSOS.md`), la del narrador y la de la línea infantil, que no usa este servicio. Detalle y forma de pedirla: `manual/16_bancos_de_emocion.md`, sección B.0; historia de la elección: `canales/nostalgia-tin-y-tan/voces.md`.
  - *Voces anteriores, sin efecto desde el 2026-12-08:* Kevin de Higgsfield (`seed_audio`, `f1373f24-3b96-433f-9a68-e595810ef608`), elegida por el dueño el 2026-11-21 («tiene una energía más encendida al hablar»), con su aceleración del 10 % en edición (`atempo=1.10`); y `am_fenrir` de Kokoro, usada en la versión 1 del piloto. Los videos ya publicados no se tocan. La aceleración del 10 % era de aquella voz: a la nueva no se le aplica: va sin acelerar (`ritmo_voz` 1.0) y el ritmo se pide en el estilo de cada línea, de 150 a 190 palabras por minuto (decisión del Motor, 2026-12-08; `canales/nostalgia-tin-y-tan/voces.md`).

## Bloque de identidad

Para cualquier generador de imágenes, si alguna vez hace falta. El dibujo oficial es el de código.

```text
Tin, an original simple stick-figure character drawn in clean flat 2D vector style: a big perfectly round warm orange head with a thick dark brown-black outline, a rounded brown cap with two light seams, a small button on top and a wide light-brown brim, small round dark-rimmed glasses with tiny white glints, dot eyes, short straight eyebrows, a small curved smile with soft pink cheeks, a thin straight dark stick body with rounded line ends, stick arms with small round dot hands, stick legs with small oval dark shoes, holding a short yellow pencil with a red eraser and an orange tip. Cream paper background.
```

## Definición para generar

**Cómo se dibuja:** no se genera con IA. Se dibuja con `video-studio/herramientas/palitos.py` (versión `1.1`), con
`dibujar(lz, "tin", x, suelo, alto, pose, expresion, vista, mira, viento, objeto, espejo)` o, para primeros planos,
`cabeza(...)`. Los colores, medidas, poses y expresiones son los de ese archivo; si se cambian, cambia el personaje y
se registra en la bitácora (`creador-personajes/afinado/tin-y-tan.md`). Costo en créditos: 0.

**Proporciones medibles** (en radios de cabeza, R): cabeza 2 R de diámetro · cuello 0,18 R · torso 1,45 R · brazo
0,78 R + antebrazo 0,72 R · muslo 0,85 R + pierna 0,80 R · altura total ≈ 5,5 R (la cabeza es más de un tercio de la
altura) · grosor de línea del cuerpo 0,15 R · contorno de cabeza y accesorios 0,075 R. Tin y Tan miden lo mismo:
en un plano de los dos se dibujan con el mismo `alto`.

**Con qué hace cada gesto:** por defecto el brazo que gesticula (saluda, señala, pregunta, piensa) queda a la **derecha del cuadro**, y en esa mano lleva el lápiz. En los planos de los dos, Tin va a la derecha del cuadro y **sin** espejo, así gesticula del lado contrario a Tan.

**Lista de comprobación de cada imagen:** cabeza redonda naranja `#E07A2E` con contorno tinta `#2B2420` · gorra marrón con visera clara, botón y dos costuras · lentes redondos con brillo · cejas visibles bajo la visera · ojos de punto · mejillas rosadas cuando la expresión las lleva · cuerpo de palitos de un solo grosor · manos de punto · dos zapatos ovalados · lápiz amarillo con goma roja y punta naranja (salvo `objeto=False`) · fondo papel `#F3E9D2` · ningún texto encima del personaje.

**Fallos conocidos del dibujo** (corregidos en el código; revisar que no vuelvan):

- La visera tapaba las cejas (v1.0, corregido subiendo la gorra).
- En «saluda» y «celebra» la mano quedaba escondida detrás de la cabeza (corregido en los ángulos de la pose).
- En «piensa» la mano no llegaba al mentón (corregido); el lápiz cruza la cara en esa pose: si molesta, `objeto=False`.
- En perfil, la visera se ve como una barra fina: revisar que se lea como gorra.

## Lo que nunca cambia

- Cabeza redonda **naranja** (`#E07A2E`) con contorno tinta (`#2B2420`).
- **Gorra marrón** (`#7A4B2A`) con visera clara (`#9C6A44`), botón y dos costuras.
- **Lentes redondos** con brillo blanco.
- **Lápiz amarillo** en la mano (motivo del canal: el lápiz de rebobinar casetes).
- Cuerpo de palitos de tinta, manos de punto, zapatos ovalados.

## Variaciones permitidas

- Sin lápiz cuando la acción necesita las dos manos (`objeto=False`).
- Expresiones: `feliz`, `nostalgia`, `curiosidad`, `pensando`, `concentrado`, `sorpresa`, `risa`, `eureka`; y desde el
  2026-12-08, `sorpresa_suave` (asombro), `suspenso` y `calma` (el dueño vio la hoja: «Si entran»). Las tres nuevas se ven en
  `canales/nostalgia-tin-y-tan/pruebas/2026-12-08_poses_de_emocion_piloto_v2/hoja_caras_nuevas.jpg`; `referencias/expresiones.png`
  muestra solo las ocho primeras.
  (`nostalgia` es el nombre técnico de una cara en `palitos.py`: ojos cerrados suaves y boca suave. No es un rasgo
  del personaje ni un criterio del canal; se usa como cara de calma o ternura.)
- Poses: `parado`, `saluda`, `senala`, `piensa`, `pregunta`, `explica`, `encoge`, `celebra`, `camina`.
- **Objetos de mano por video (añadido el 2026-11-21, pedido del dueño: «agrega variaciones al sheet si es necesario»):**
  cada prompt puede darle al personaje un objeto de utilería en la mano que gesticula, dibujado con el mismo trazo
  tinta y solo con colores de `PALETA`. El objeto se define en el prompt con medidas en R. Aprobados hasta hoy:
  `lapiz` (el de Tin), `control` (mando de videojuego genérico: cuerpo de 1,1 R × 0,6 R con dos empuñaduras
  redondeadas, relleno mostaza, dos palancas **a la misma altura** y cuatro botones de punto tinta; **sin logotipos ni la forma exacta de
  ningún mando comercial**) y `calendario` (hoja de 0,9 R × 1,0 R, cabecera tomate, número en tinta).
  **Dibujados en `palitos.py` 1.2** (2026-11-21; `objeto="control"`, `objeto="calendario"`). El calendario se dibujó con cabecera **marrón**, como pide el prompt del short 2 (aquí arriba dice tomate: falta que el dueño o el director creativo digan cuál vale).
- **Medidas fijas del lápiz (2026-12-11; el dueño pidió que el lápiz y los cuerpos no pierdan su forma).** Son las de
  `herramientas/palitos.py`, función `lapiz`, en radios de cabeza (R); aquí quedan dichas como fijas:
  cuerpo mostaza **0,95 R de largo × 0,16 R de ancho** · punta naranja claro **+0,21 R** · goma tomate **+0,11 R** ·
  de la goma a la punta ≈ **1,27 R** · contorno de tinta **0,04 R**. El largo es ≈ 8 veces el ancho.
  - No cambia de largo ni de grosor, y **no se dobla**: es un objeto rígido.
  - En pantalla solo cambia de tamaño por **escala pareja** (largo y ancho a la vez, con el mismo factor) o por
    **perspectiva declarada en la toma** (el escorzo lo acorta, nunca lo engorda ni lo curva).
  - **Tope de estiramiento en vuelo: ninguno.** `FIRMA_LAPIZ_BUMERAN.md` ya lo dice (§2.3 y §5.2: «no se deforma»); la
    velocidad se comunica con el giro, la escala pareja y la estela que pinta el motor, no alargando el lápiz.
    (Propuesta del Creador, sin medir: si algún día se pide un estirón, que no pase de +10 % de largo durante 2 fotogramas
    y con el ancho intacto. Hoy no está permitido.)
  - Cómo se comprueba: en cualquier fotograma sin escorzo, largo del cuerpo ÷ ancho ≈ 5,9 (0,95 ÷ 0,16) y goma a punta ÷
    ancho ≈ 7,9; si el cociente cambia, el lápiz perdió su forma.
- **Sin halo ni borde añadido (2026-12-11; el dueño pidió que el brillo alrededor de los cuerpos no sea tan ancho; orden del
  Motor: el ancho máximo es cero).** Alrededor del cuerpo y del lápiz no va ningún halo, brillo ni borde extra.
  - El único contorno es el de esta ficha: línea del cuerpo 0,15 R, contorno de cabeza y accesorios 0,075 R, contorno del
    lápiz 0,04 R. Nada más engorda la silueta.
  - El contraste con un fondo oscuro se resuelve **en el fondo o con la luz de la escena**, nunca engordando la silueta.
  - Cualquier borde extra (el contorno blanco que el motor llamaba «traje», el borde de tijera) necesita `traje_autorizado`
    del dueño, con quién y fecha; lo comprueban `herramientas/compilar_guion.mjs` y `herramientas/control_de_traje.py`.
  - De dónde vino: el «brillo» era el contorno del traje del espacio (12 copias blancas de la silueta corridas 5 px en
    `motor_de_accion/jugadas2.js`), que además engordaba el lápiz y los miembros. Lo halló Producción.
- **El ambiente no le cambia el cuerpo (regla del dueño, 2026-12-14):** «los cuerpos de tin y tan no se ven afectados por leyes fisicas todo lo demas si». La presión, el frío, el calor, el peso o el vacío no lo deforman, no lo aplastan ni lo hacen temblar; la física se muestra en objetos, entorno y actuación. `achatarse` y la escala del cuerpo no se usan por causas del ambiente. Va junto con «sin trajes especiales». Detalle en `personajes/JUGADAS.md`.
- **Variaciones permitidas: inclinación de cabeza para mirar arriba o abajo, hasta ±25°** (añadido el 2026-11-23,
  `palitos.py` 1.3: `cabeza_giro` en `dibujar`). La cabeza gira como un bloque (cara, gorra y lentes) alrededor de la
  base del cuello; el cuerpo no. No cambia ningún rasgo; con 0 se dibuja igual que siempre. Primer uso: la portada
  del short 2 (los dos miran el mando, 25°).
- **Firma del canal (añadido el 2026-11-24, borrador):** Tan puede lanzar el lápiz de Tin en la firma del canal
  (lo lanza al final del video y lo atrapa al principio); en esos planos Tin va con `objeto=False`. Detalle en
  `video-studio/canales/nostalgia-tin-y-tan/FIRMA_LAPIZ_BUMERAN.md`.
- **Lo que no es variación:** el vestuario no cambia por la temática del video. La única excepción es la versión de universo al cruzar un portal (`personajes/universos/UNIVERSOS.md`, 2026-12-05). Nada de disfraces de personajes de
  terceros ni ropa que imite la de un juego, película o marca.

## Prohibido

- Cambiar los colores o quitar la gorra o los lentes.
- Parecerse a los muñecos de otros canales de palitos (en particular «Doodle Digest»).
- Aparecer en el canal infantil o con Tiky y Lumi.

## Referencias

| Archivo | Qué es |
|---|---|
| `referencias/principal_tin_y_tan.png` | Imagen principal de los dos |
| `referencias/vueltas.png` | Frente, perfil derecho e izquierdo, espalda |
| `referencias/expresiones.png` | Las 8 expresiones |
| `referencias/poses.png` | Las 9 poses |

## Prompts

Los prompts de video donde sale están en `prompts/`, por tipo. La lista completa está en `prompts/INDICE.md`.

- **Versión de universo (variación permitida, 2026-12-05):** al cruzar un portal sale su versión de ese universo, según `personajes/universos/UNIVERSOS.md`: conserva lo que esa regla lista como «no cambia nunca». El dueño vio los cuatro ejemplos: «Sí, van bien».
- **En pelea y en vuelo (variación permitida, 2026-12-05):** jugadas que puede hacer, poses de vuelo y tres permisos de animación (cabeza que se estira y aplasta, inclinación hasta ±60°, puño marcado) según `personajes/JUGADAS.md`. En reposo no cambia nada.
