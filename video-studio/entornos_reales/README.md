# Fondos reales: bancos gratuitos y reglas de uso

> **Versión 0.1 · 2026-12-05.** Pedido del dueño: «busca bancos de fotos y videos que sean gratis de lugares turisticos,
> de fotos y videos panoramicas, fotos y videos del universo etc y mezcles nuestro cartoon».
> Licencias leídas el 2026-12-05 en resúmenes de buscador; **antes de publicar un video se abre la página de cada
> archivo y se confirma su licencia.** Esto no es asesoría legal.

## Bancos, de más seguro a menos

| Banco | Qué tiene | Licencia | Hay que dar crédito | Cuidado |
|---|---|---|---|---|
| [NASA Image and Video Library](https://images.nasa.gov) | Universo, Tierra desde el espacio, Luna, Marte; fotos y video | En general sin derechos de autor en EE. UU. | Se pide «NASA»; no obligatorio | Sin insignias ni logos de NASA; nada que sugiera que NASA avala el canal; personas reconocibles piden permiso; lo de terceros no es libre ([guía](https://www.nasa.gov/nasa-brand-center/images-and-media/)) |
| [Wikimedia Commons](https://commons.wikimedia.org) | Lugares turísticos, panorámicas, monumentos; fotos y algo de video | Cada archivo la suya. **Usar solo CC0 y dominio público** (búsqueda `haslicense:unrestricted`) | No en CC0 ni dominio público | CC BY pide crédito visible; **CC BY-SA obliga a licenciar igual lo derivado: no usar** ([guía](https://commons.wikimedia.org/wiki/Commons:Reusing_content_outside_Wikimedia)) |
| [ESA/Hubble](https://esahubble.org/copyright/) y [ESO](https://elt.eso.org/public/copyright/) | Galaxias, nebulosas, telescopios; fotos y video | CC BY 4.0 | **Sí, visible y con su texto exacto** | No sugerir aval; ESO pide avisar si se modificó con IA; la música de sus videos no es libre |
| [Pexels](https://www.pexels.com) | Lugares turísticos, panorámicas, video con dron | Licencia Pexels: uso comercial gratis | No | Marcas y personas reconocibles; no revender sin cambios. La API pide cuenta: **crear cuenta necesita el sí del dueño** |
| [Pixabay](https://pixabay.com/service/license-summary/) | Lo mismo, más ilustraciones | Licencia de contenido Pixabay: uso comercial gratis | No | Lo mismo; su música puede disparar reclamos de Content ID |
| Mixkit, Coverr | Video | Licencia propia, **por clip** | Según el clip | Revisar cada clip; algunos son restringidos o hechos con IA |
| Videezy | Video | Gratis con crédito obligatorio | Sí | — |

Lo que se usó hoy salió de los dos primeros, que se consultan sin cuenta.

## Reglas

1. **Sin fila en `fondos.json` no se usa.** Cada foto o clip lleva título, autor, licencia, enlace a su página y fecha de bajada.
   Al usarse en un video, esa fila se copia al `licencias.md` del proyecto.
2. **Solo CC0, dominio público o licencia que permita uso comercial sin compartir igual.** Nada «solo editorial».
3. **Sin personas reconocibles, marcas ni logos** en el cuadro.
4. **La foto es el lugar, no la prueba.** Si el video afirma un hecho sobre ese lugar, el hecho lleva su fuente aparte.
5. El fondo se recorta a 9:16 y se guarda a 1920 px de alto como máximo. Los videos de fondo no se suben al repositorio.
6. Política de YouTube: el fondo real va siempre con Tin y Tan encima, voz y guion propios. Un fondo de banco sin
   transformar es contenido reutilizado.

## Cómo se mezcla (0 créditos)

```
python herramientas/fabrica.py real <carpeta> entornos_reales/fondos.json personajes/universos/universos.json [id del fondo…]
```

Recorta la foto a 1080 × 1920, pone a Tin, Tan y el rival del universo de esa foto como recortes de collage, a la escala
de la fila (`alto`), pisando donde dice `suelo`, con la sombra tendida hacia donde dice `sol`. Es una imagen fija.

## Cómo deben verse Tin, Tan y el rival sobre un fondo real (regla 0.1, 2026-12-05)

Pedida por el Motor por la regla del dueño «producir o integrar» (`MOTOR_DE_CONTENIDO.md`, 9g). Sale de cuatro pruebas
de imagen fija (`canales/nostalgia-tin-y-tan/pruebas/2026-12-05_universos_y_fondos_reales/`): es norma de partida, no
está medida con estadísticas ni probada sobre video.

**La idea:** ellos son de papel y el mundo es real. No se intenta que parezcan reales; se intenta que parezcan
**recortes de papel puestos dentro de ese lugar**. Eso es lo que los mantiene siendo ellos.

| Qué | Regla | Por qué |
|---|---|---|
| Estilo | Recorte: collage o papel recortado. Nunca línea suelta de tinta ni neón sobre foto | La línea fina se pierde sobre una textura real |
| Borde | Borde blanco de tijera alrededor de toda la figura, de 0,06 a 0,08 radios de cabeza; en el rival, igual | Los separa de cualquier fondo sin tocar sus colores |
| Color | Los suyos, planos, sin teñir con la luz del lugar. Como mucho se oscurece o aclara **toda** la figura hasta un 12 % | Decisión del dueño (2026-11-26): conservan sus colores |
| Sombra | Dos: la de papel (corta, pegada a la figura, dentro del borde) y la del piso, tendida hacia donde cae la sombra en la foto, con el mismo borde duro o blando que las sombras reales del cuadro | Sin sombra de piso flotan; con sombra equivocada se ven pegados |
| Piso | Pisan una superficie que se vea plana en la foto. Sobre rocas, agua o escalones no se apoyan: vuelan, saltan o se pone delante un objeto real recortado | En la prueba de la cueva se ven pegados |
| Escala | Fija por fondo y dicha en su fila (`alto`). Tin y Tan miden lo mismo; el rival, 1,25 veces, y hasta 1,5 crecido | Si la escala baila de plano a plano, deja de parecer un lugar |
| Contraste | ≥ 3:1 entre cada cabeza y la zona de la foto donde actúa, medido por fondo. Si no llega, se mueve la figura o se elige otra foto; **no** se cambia su color | Regla de color del canal |
| Fondo | Se puede desenfocar un poco o bajar su saturación hasta un 20 % para que mande la figura. No se le pinta encima | El fondo es gancho y da sensación de real; el protagonista sigue siendo el cartón |
| Lo que nunca | Volumen, brillo, degradados o textura fotográfica sobre Tin, Tan o el rival; sombras de color; reflejos | Dejarían de ser de papel |
| El rival | Su línea va en su color de la hoja (tinta en las claras, fucsia `#FF2BD6` en las oscuras) con el mismo borde blanco. Nunca rojo | Ficha del rival |

**Integrar una imagen del espacio sin que se vea como una losa (permitido, 2026-12-05).** Salió de la primera prueba de
empalme; lo pide fotografía. Se toca el negro de la imagen, no el astro ni los personajes:

| Permitido | Límite |
|---|---|
| Sumar la imagen como luz sobre el negro del cuadro | La parte iluminada del astro queda como en el original: ni más oscura ni más clara |
| Recortarle el punto negro | Solo hasta que el fondo de la imagen iguale el negro del cuadro; no se comen las zonas tenues del astro (brazos, halo) |
| Difuminar el borde con máscara radial | La máscara cae sobre el negro, fuera del astro |
| Un grano bajo y único sobre el conjunto | Tan bajo que el color plano de Tin, Tan y el rival se siga viendo plano en el teléfono. Si se nota textura sobre ellos, el grano va debajo de los personajes |
| El personaje, opaco encima, con su borde de papel | Sin teñir ni mezclar con la luz de la imagen |

El contraste se vuelve a medir sobre el cuadro ya compuesto. Y sigue valiendo: **actúan sobre el negro**; tampoco cruzan
por encima del astro al volar o al salir despedidos. En recursos CC BY, el crédito dice que la imagen se modificó.

**Qué se integra y qué se dibuja** (propuesta del Creador para 9g): se integra de fuera lo que el dibujo de cajas no
puede dar bien (la Tierra, el espacio, paisajes, monumentos, multitudes, agua, fuego real); se dibuja lo que actúa o se
rompe (personajes, utilería que reciben golpes, el portal, los rótulos de dato).

## El banco de recursos externos

Vive aquí, en `entornos_reales/`, una sola lista para todos los canales:

- `fondos.json`: una fila por recurso, con `tema` (lista de temas), `tipo` (foto, video, panorámica), `universo` si
  aplica, y siempre título, autor, licencia, enlace a su página y fecha de bajada.
- `fotos/`: la **vista** de cada imagen, recortada y a 1920 px de alto como máximo. El original a tamaño de producción
  (lado corto ≥ 4096 px en foto; 4K con cámara quieta en video) va fuera del repositorio y la fila dice dónde (`original`).
- `naturaleza`: foto, ilustración o simulación. Del sistema solar, la Vía Láctea y el universo observable vistos desde
  fuera no existen fotos: si es ilustración o simulación, el video no lo presenta como foto.
- Acordado con el Motor (`MOTOR_DE_CONTENIDO.md`, 9g.1). Por conciliar con Producción en la primera prueba de empalme:
  ellos proponen grano y corrección de color comunes a las dos capas, sin fingir luz; aquí, borde de tijera y sombra de papel.
- **Los videos no se suben al repositorio:** van al Drive y la fila guarda dónde.
- Bajar un recurso nuevo necesita el sí del dueño, por lista.

## Fondos del espacio: revisión previa contra la regla 0.1 (2026-12-05)

Lista del Motor: `estudios/2026-12-05_recursos_reales_del_espacio.md`. **No se bajó nada** (espera el sí del dueño), así
que esto es cálculo con tonos típicos de cada imagen, no medición: al bajar cada una se mide de verdad, zona por zona.

Contraste calculado (hace falta ≥ 3:1): sobre el negro del espacio, Tin ≈ 6,7, Tan ≈ 4,3, el rival en fucsia ≈ 6,3 y el
borde blanco ≈ 20. Sobre un cuerpo iluminado falla siempre alguno: océano (Tan ≈ 2,4), nubes (Tin ≈ 2,5 y el borde
blanco desaparece), brazos y núcleo de una galaxia (los tres por debajo de 3).

**Norma que sale de ahí: en el espacio actúan sobre el negro, nunca encima del cuerpo iluminado.** El astro o la galaxia
ocupa como mucho la mitad del cuadro y ellos van en la otra mitad. No se cambia su color ni se oscurece el astro.

| Parada | Recurso | Veredicto | Condición |
|---|---|---|---|
| Tierra | SVS 4550 | Se queda | El globo no llena el cuadro; ellos en el negro. En 9:16, el globo abajo como horizonte y ellos arriba |
| Sistema solar | SVS 4790 sin etiquetas | Se queda; el más fácil | Que las líneas de órbita no pasen por las cabezas ni se confundan con la línea del rival |
| Vía Láctea | Ilustración de R. Hurt sin rótulos | Se queda; el de más riesgo | De frente llena el cuadro de azul claro y amarillo: se reduce a media pantalla sobre negro. Si no se consigue la versión sin rótulos, se cambia |
| Grupo Local | The Local Group Top View | Se queda | Comprobar al bajarla que no traiga nombres escritos; si los trae, tapan y compiten con los subtítulos |
| Grupo Local (apoyo) | Andrómeda, heic2501a | Se queda solo como inserto | El disco llena la panorámica: va sin personajes encima, o ellos en una esquina negra |
| Universo observable | Webb, weic2209a | Se queda | Fondo oscuro; evitar las estrellas con picos brillantes detrás de las cabezas |

### Medido sobre los archivos bajados (2026-12-05)

Bajados con el sí del dueño (en esta conversación: «Sí, bajalos»), de la ficha original, a
`Proyectos Claude/Banco de recursos externos/espacio/` (fuera del repositorio), con la página de cada ficha y de cada
licencia guardada en `licencias_2026-12-05/`. Filas y medidas en `fondos.json`; aquí, el resumen. «Zonas que pasan» =
zonas de la cuadrícula donde Tin, Tan y el rival dan ≥ 3:1 contra la media y contra los puntos más brillantes.

| Recurso | Tamaño | Zonas que pasan | Contraste medio (Tin / Tan / rival) | Resultado |
|---|---|---|---|---|
| Sistema solar, SVS 4790 oblicua sin etiquetas | 3840 × 2160, 30 c/s, 122 s, sin pista de audio | 100 % | 6,8 / 4,3 / 6,4 | Apto. Trae un rótulo de fecha abajo a la izquierda: se recorta o se tapa |
| Vía Láctea, eso1339g (sin rótulos) | 5600 × 5600 | 36 % (solo bordes y esquinas) | 2,7 / 1,7 / 2,5 | Apto solo reducida a medio cuadro sobre negro, con ellos fuera del disco |
| Grupo Local, Top View | 14335 × 6692 | 94 % | 6,7 / 4,2 / 6,3 | **No apta:** trae nombres en inglés, dos escalas y una marca de agua. Decisión del Motor: el Grupo Local se dibuja (galaxias como puntos sobre negro, estilo cuaderno) con Andrómeda real de inserto. La fila queda para no volver a bajarla |
| Andrómeda, heic2501a a 25 000 px | 25000 × 5846 | 12 % | 2,7 / 1,7 / 2,5 | Solo inserto, sin personajes encima |
| Campo profundo de Webb, weic2209a | 4537 × 4630 | 17 % | 4,6 / 2,9 / 4,3 | **Peor que lo calculado:** hay tantas galaxias y estrellas brillantes que Tan no llega. Ellos en las zonas oscuras (abajo a la derecha) o el campo reducido |
| Tierra, SVS 4550 | 3840 × 2160, 30 c/s, 121 s, sin pista de audio | 50 %: los dos cuartos laterales | 2,6 / 1,6 / 2,4 (sobre el globo fallan los tres) | Apta con ellos a los lados, en el negro. El globo ocupa la mitad central del cuadro: en 9:16 hay que recortar y ponerlo abajo |

Punto abierto para la prueba de empalme: la regla 0.1 no deja oscurecer el fondo. Con Webb y con la Vía Láctea eso
obliga a reducir la imagen. Si Producción ve que reducir mata el efecto, se discute permitir bajar la exposición del fondo.

## Límites de hoy

- **Imagen fija.** Sobre video de fondo la mezcla es de Producción (cámara que se mueve, que pasen detrás de un objeto).
- **`suelo`, `alto` y `sol` se ponen a ojo** mirando la foto. No hay detección automática del piso ni de la luz.
- **Ninguna figura pasa detrás de nada:** para eso hace falta recortar a mano el objeto de la foto.
- La figura no toma el color de la luz del lugar: de noche o en un atardecer se ve pegada.
- No hay estadística del canal que diga que esto retiene más: es hipótesis (solicitud `cambios/2026-12-05_tin_y_tan_en_escenarios_reales.md`).
