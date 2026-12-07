# La Duda (personaje sin nombre en pantalla)

> **Ficha cerrada el 2026-12-04 por el Creador de personajes** (método `metodo/3_creador_de_personajes.md`, paso C7).
> Vale la **versión 2**, con su enmienda de color del 2026-11-27. Este archivo ya no mezcla versiones: lo vigente está
> arriba y la versión 1 queda al final, como historia.
>
> - **Idea del dueño (2026-11-26), textual:** «crear un tercero y bajo concepto sería la duda; considero que no hay
>   necesidad de mencionar nombre en el video; solo es un personaje que aparece y desaparece y tanto Tin y Tan pelean
>   con él». Solicitud: `video-studio/cambios/2026-11-26_tercer_personaje_la_duda.md`.
> - **Corrección del dueño a la versión 1 (2026-11-26), textual:** «No. Debe tener manos, pies y cuerpo; esa forma
>   podría ser la cabeza; hacele un sheet de personaje».
> - **Hoja v2 aprobada por el dueño el 2026-11-26:** «sí apruebo la hoja». Desde ese día está en el elenco
>   (`personajes/REGISTRO.md`).
> - **Color (2026-11-27), textual:** «con el rival ocupa un color fucsia neon». Solicitud:
>   `video-studio/cambios/2026-11-27_rival_fucsia_neon.md`.

- **ID:** `@duda`
- **Nombre:** «la Duda» es el nombre de trabajo del equipo. **En el video no se dice ni se escribe**: ni en la voz, ni en
  los subtítulos, ni en el título, ni en la portada. Se entiende por el dibujo.
- **Rol / arquetipo:** el rival. Es la pregunta sin responder hecha cuerpo: aparece cuando Tan hace la pregunta, crece
  mientras nadie responde y cede con cada dato comprobado. Tin y Tan pelean contra ella, juntos.
- **Edad aparente:** ninguna. No es una persona ni un animal.
- **Personalidad en una línea:** terca y juguetona; estorba, empuja y se agranda, pero nunca es cruel ni da miedo.
- **Público / canal:** solo el canal «Tin & Tan». **Nunca** en contenido infantil ni con Tiky y Lumi.
- **Voz:** ninguna. No habla. Sus sonidos (rasgueo de lápiz al aparecer, goma al borrarse, golpes) los define el
  diseñador de sonido en cada proyecto.

## Bloque de identidad

Para cualquier generador de imágenes, si alguna vez hace falta. El dibujo oficial es el de código.

```text
An original faceless stick-figure rival drawn in flat 2D: a thin stick body made of one thick line, with a torso that leans, two stick arms ending in small round dot hands and two stick legs ending in small oval feet. Its head is a large tangled scribble, one continuous thick line looping over itself into a rough round ball, with two blank oval holes where eyes would be (no pupils, no mouth, no nose, no face) and one curl of the same line rising from the top like the hook of a question mark, without the dot. Slightly taller than a regular stick figure, the scribble head wider than a normal head. Single line color, no clothes, no accessories, no text.
```

## Definición para generar

**Cómo se dibuja:** no se genera con IA. Se dibuja con código, igual que Tin y Tan. Costo en créditos: 0.

- **Diseño oficial:** `canales/nostalgia-tin-y-tan/pruebas/2026-11-26_pelea_con_la_duda/duda_v2.py`, función
  `duda(img, x, suelo, R, pose, vista, mira, dibujado, hervor)`. La hoja sale de ese mismo archivo:
  `python3 duda_v2.py <hoja.png>`.
- **En el motor de acción** (`motor_de_accion/`, entrada `duda` de `catalogo.json`): la madeja se exporta como cabeza
  con `personajes/exportar_sprites.py` (un dibujo por paso de hervor y por paleta) y el cuerpo se mueve con el
  esqueleto de `escena.html`.
- **No está en `herramientas/palitos.py`.** El plan del borrador era pasarla ahí; quedó en `duda_v2.py` porque su
  torso se inclina y el de `palitos.py` no. El motor ya la toma de `duda_v2.py`, así que no bloquea.

**Medidas** (R = radio de cabeza de Tin y Tan; ellos miden ≈ 5,5 R):

| Parte | Medida |
|---|---|
| Cabeza (madeja) | 1,35 R de radio |
| Cuello | 0,15 R |
| Torso | 1,9 R (se inclina) |
| Brazo + antebrazo | 0,95 R + 0,9 R, con manos de punto |
| Muslo + pierna | 1,05 R + 1,0 R, con pies ovalados |
| Grosor de línea | 0,19 R |
| Altura | ≈ 1,25 veces la de Tin y Tan; crecida, hasta ≈ 1,5 veces |

**Cabeza:** una sola línea que se enreda en una masa redonda. Dos óvalos huecos donde irían los ojos, sin pupilas.
Encima, un rizo con la curva de un signo de pregunta, **sin el punto**.

**Poses de la hoja** (las que el universo necesita, `POSES` de `duda_v2.py`): parado, guardia, golpe, patada, recibe y
caído; más los estados crecida y borrándose. Vistas: frente, perfil y espalda. Las jugadas de pelea de cada video salen
del banco del motor (`motor_de_accion/jugadas.js`), no de esta ficha.

**Cómo se mueve:** el trazo de la cabeza «hierve» (cambia un poco cada pocos fotogramas). Aparece dibujándose y **se
borra empezando por la cabeza**. Pelea con el cuerpo: guardia, golpe y patada; al recibir un dato comprobado, recibe el
golpe y cede.

**Color, por hoja del motor** (`motor_de_accion/paletas/`, clave `rival`):

| Hoja | Color de su línea | Nota |
|---|---|---|
| A · Papel con fondo frío | tinta oscura `#2B2420` | |
| B · Noche de tinta | **fucsia neón `#FF2BD6`**; hollín `#0B0F1F` cuando queda chamuscado | Pedido del dueño del 2026-11-27. Tono 312°, del lado del magenta |
| C · Alto voltaje | tinta oscura `#1B1B22` | |

En las hojas claras sigue en tinta oscura hasta que el dueño diga otra cosa. **Nunca rojo**, en ninguna hoja.

**Lista de comprobación de cada imagen:** cuerpo de palitos de una sola línea · torso, dos brazos con manos de punto y
dos piernas con pies ovalados · la madeja es la cabeza y es más ancha que la cabeza de Tin y Tan · dos huecos sin pupilas
ni boca · rizo de pregunta sin punto · más alta que Tin y Tan · un solo color de línea, el de la hoja · nada de rojo ·
sin rótulo ni nombre.

**Fallos conocidos** (del short 4, `07_revision/` de `proyectos/2026-11-26_tin_y_tan_what_is_gta_6/`): por su tamaño
tapa a Tin y Tan con facilidad (cuerpo o madeja sobre la cara, la gorra o la visera). El control de encuadre de
producción mide ese solape; la puesta en escena la separa por carriles.

## Lo que nunca cambia

- Cuerpo de palitos y cabeza de madeja, de una sola línea; sin cara humana, sin boca, sin voz.
- El rizo de pregunta sin punto y los dos huecos, en todas las formas y tamaños.
- No representa a ninguna persona, marca, grupo ni creencia. Es la pregunta del video, nada más.
- No sangra y no muere. Se borra, empezando por la cabeza, y por eso puede volver.
- Tin y Tan la enfrentan juntos; nunca pelean entre sí.
- Los golpes son de dibujo: estrella de impacto, gotas de tinta breves y pausa de impacto. Sin sangre.
- El lápiz bumerán no la golpea: el lápiz es herramienta y firma, no arma.

## Variaciones permitidas

- **Armas dibujadas con tinta** (dueño, 2026-11-26): puede pelear con bastón o espada dibujados, igual que Tin y Tan.
- **Color según la hoja** del motor, con la tabla de arriba.
- **Forma según el tema:** la madeja puede tomar la silueta de lo que se pregunta (dos rivales cuando el tema es una
  comparación entre dos cosas). Siempre con el rizo y los dos huecos.
- **Desenlace:** no pierde siempre igual. Puede ganar un asalto, puede quedar un resto de trazo cuando un dato no está
  confirmado y puede partirse en dos. El desenlace lo decide el dato del video (política de YouTube sobre contenido
  repetitivo: https://support.google.com/youtube/answer/1311392?hl=en).
- **Tamaño:** entre ≈ 1,25 y ≈ 1,5 veces la altura de Tin y Tan. Pequeño solo después del remate. Cuándo crece y cuándo
  cede: `personajes/JUGADAS.md`, «Qué está en juego» (2026-12-08).
- **Chamuscado:** hollín `#0B0F1F` sobre su línea cuando la escena lo quema.

## Prohibido

- Decir o escribir su nombre en el video, el título, la portada o los subtítulos.
- Darle cara humana, boca, dientes, garras, cuernos u ojos con pupila; hacerla de miedo.
- Rojo sobre el rival; sangre o heridas.
- Armas de fuego. Solo armas dibujadas con tinta.
- Ropa, accesorios o rótulos.
- Usarla para representar a una persona real, una marca o un grupo de personas.
- Que Tin y Tan se ensañen: la pelea termina cuando se borra.
- Aparecer en el canal infantil.

## Referencias (carpeta `referencias/`)

| Archivo | Qué es | Cuándo usarla |
|---|---|---|
| `hoja_v2_2026-11-26.png` | **Hoja aprobada:** frente, perfil, espalda, guardia, crecida, golpe, patada, recibe, caído y borrándose, con Tin a la misma escala. En tinta oscura | Referencia maestra |
| `hoja_borrador_2026-11-26.png` | Hoja de la versión 1 (solo la madeja). Descartada | No se usa; queda como historia |

Prompts donde actúa: `prompts/INDICE.md`.

## Estado y pendientes

Pasos del método cumplidos: pedido y concepto (C1, C2), primer dibujo y hoja (C4, C5), sí del dueño (C6), ficha
cerrada (C7), fila en el registro (C8), dibujo en el motor (C9).

| Pendiente | De quién depende | ¿Bloquea? |
|---|---|---|
| Revisión del `revisor-de-atencion` (C3): nunca se hizo; el personaje nació dentro del Generador antes de existir el método | Creador de personajes | No: el dueño ya aprobó la hoja. Se hace para dejar medido a qué público le habla |
| Hoja en fucsia neón sobre fondo de noche: la hoja aprobada está en tinta oscura | Creador de personajes, por código, 0 créditos | No |
| Volver a exportar los dibujos del rival de la hoja B, que aún llevan el lila anterior | Producción (lo tiene anotado en `COORDINACION.md`, 2026-11-27) | Sí para el render del short 5 |
| Fucsia también en las hojas claras, o solo en la hoja Noche | **Resuelto para el collage sobre papel claro (dueño, 2026-12-05):** fucsia `#FF2BD6` con contorno de tinta de 4 px; fundamento en `cambios/2026-12-04_tin_y_tan_en_otros_estilos.md`. Las hojas A y C siguen sin decidir | No |

## Historia: versión 1 (sin efecto)

Borrador del 2026-11-26, antes de la corrección del dueño. Era **solo la madeja**, sin cuerpo: una bola de tinta de
≈ 5 R de diámetro (hasta ≈ 7 R crecida), que bajaba ≈ 1 R con cada dato y dejaba un resto de ≈ 1,5 R. No tenía brazos
ni piernas, atacaba con un mechón que se estiraba, no llevaba armas y no tenía color propio (tinta `#2B2420`). Vivía en
`prueba_pelea.py` (función `duda`), en la misma carpeta de la prueba. El dueño no aprobó esa versión ni la prueba de
pelea. De ella se conservan el concepto, el rizo, los huecos y lo que no representa.

- **Versión de universo (variación permitida, 2026-12-05):** al cruzar un portal sale su versión de ese universo, según `personajes/universos/UNIVERSOS.md`: conserva lo que esa regla lista como «no cambia nunca». El dueño vio los cuatro ejemplos: «Sí, van bien».
- **En pelea y en vuelo (variación permitida, 2026-12-05):** jugadas que puede hacer, poses de vuelo y tres permisos de animación (cabeza que se estira y aplasta, inclinación hasta ±60°, puño marcado) según `personajes/JUGADAS.md`. En reposo no cambia nada.
