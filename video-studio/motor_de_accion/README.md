# Motor de acción de Tin & Tan

> **Idea del dueño (2026-11-26), textual:** «El entorno idealmente se debe generar con base al prompt, es decir, el
> contexto y temática; aquí es donde lo pienso como un motor, o no sé cómo llamarlo, donde en la medida que vayamos
> generando videos todos los elementos los vayas almacenando, por si caben o se quieren reutilizar en algún otro video;
> pero el entorno debe cambiar dependiendo del contexto y temática del video». Sobre el color: «me gustan los A, B y C».

## Qué es

Una escena 3D por código (three.js, grabada con el Chromium de la sesión) donde Tin, Tan y el rival son dibujos 2D de
pie dentro del mundo. **Cada video elige, según su tema, una paleta y un entorno; lo que se crea para un video se queda
en la biblioteca** y se puede volver a usar. 0 créditos.

| Pieza | Dónde | Qué cambia por video |
|---|---|---|
| Paleta | `paletas/*.json` | Se elige por el tema (día, noche, competencia…). Las tres de partida salen del estudio de color |
| Entorno | `entornos/*.js` | **Uno por tema.** Se escribe a partir del prompt del video; si ya hay uno que sirve, se reutiliza |
| Personajes | `personajes/exportar_sprites.py` (cabezas oficiales) y el esqueleto de `escena.html` | No cambian; solo la línea de tinta se aclara en fondos oscuros |
| Poses, efectos, cámara | `escena.html` | Se reutilizan; lo nuevo se añade al catálogo |
| Sonidos | `sonidos/sonido.py` | Se reutilizan; lo nuevo se añade |
| Guion (quién hace qué y cuándo) | `guiones/*.js` (contrato: `guion(m)` devuelve `FIN`, `velocidad`, `G`, `CAM`, `HECHOS`, `caras`, `cadaCuadro`) | Uno por video |
| Catálogo | `catalogo.json` | Una entrada por cada elemento, con sus temas y los videos donde se usó |

## Naturaleza del motor: se ajusta

Regla del dueño (2026-11-26): el motor trabaja con estadísticas y «debe saber ajustarse». Paletas, entornos, mecanismos
de conexión y guiones son piezas que se cambian, se encogen o se retiran según lo que digan Studio, el tema, la
plataforma y las circunstancias; una limitante se resuelve con creatividad dentro del universo, no se anota como «no se
puede». Detalle: `canales/nostalgia-tin-y-tan/PARAMETROS.md`, sección 9.

## Cómo se usa

```bash
npm install                                           # three.js (autorizado por el dueño el 2026-11-26)
python3 personajes/exportar_sprites.py sprites        # cabezas de los tres, una carpeta por paleta
node render.js salida 230 b_noche_de_tinta ciudad_de_carton 1 prueba_2026-11-26   # carpeta, tope, paleta, entorno, 1 de cada N, guion
python3 sonidos/sonido.py salida/eventos.json salida/sonido.wav
```

## Cómo se añade un entorno

1. El prompt del video dice el tema y el lugar. Se busca en `catalogo.json` un entorno con ese tema.
2. Si no hay, se escribe `entornos/<id>.js` con el mismo contrato que `ciudad_de_carton.js` (`construir` devuelve lo
   que se puede romper) y se anota en el catálogo con sus temas.
3. Al terminar el video se anota en «usada_en» qué paleta, entorno, efectos y sonidos llevó.

## Estado y límites (2026-11-26)

- Comprobado: corre con las tres paletas y el entorno de relleno. **No es una prueba para el dueño**: falta el entorno
  hecho para un tema real, los tiempos de golpe medidos por Keter, los defectos anotados en
  `canales/nostalgia-tin-y-tan/pruebas/2026-11-26_accion_mundo_3d/informe.md` y la voz con los datos.
- El guion ya vive en `guiones/` (2026-11-26). Entorno `tienda_de_videojuegos` construido para el short 4; su guion de pelea todavía no existe.
- Las cámaras «laterales» de la dirección del short 4 (x = ±7) verían a los personajes de canto, porque son dibujos planos que pelean a lo largo de x: el perfil se filma de frente y bajo (≈ (±1,6; 1,3; 8,5)). Corrección de producción.
- En la paleta C el estudio propone cambiar los colores de Tin y de Tan. No se aplica: está pendiente de que el dueño
  diga si los personajes cambian con el entorno o se quedan fijos.
- El dueño tiene otra conversación llamada «Motor generador de contenido» y avisó de que explicará ese motor
  (`CLAUDE.md`). Este motor es solo el de la acción en pantalla; cuando explique el otro se ve cómo se unen.

## Primer video hecho con el motor: TIN-EN-S-004 (2026-11-26)

```bash
python3 ../proyectos/2026-11-26_tin_y_tan_what_is_gta_6/codigo/tiempos.py        # voz real → fotogramas (y guiones/tin_en_s_004.tiempos.json)
node render.js <carpeta> 1000 c_alto_voltaje tienda_de_videojuegos 1 tin_en_s_004   # ≈ 7 min; SOLO=0,82,... graba solo esos fotogramas (≈ 30 s)
python3 ../proyectos/2026-11-26_tin_y_tan_what_is_gta_6/codigo/audio.py <carpeta>/eventos.json
python ../herramientas/componer_canal.py <proyecto> <carpeta>/fotogramas --video   # capa fija del canal; lo propio del video va en <proyecto>/codigo/video.py
```

- **Reloj por fotogramas** (`porFotogramas`): el guion escribe en fotogramas; `reloj(f)` solo frena la física.
- **Cámara sin inclinación** (v1 y v2; sustituida en la v3, ver abajo): miraba recto desde (cx, h, z + D), con el
  horizonte en y = 960. Se corta, no tiembla.
- **Los planos de firma se graban sin personajes**: Tin, Tan y el lápiz bumerán los pone la composición con `palitos.py`
  y `efectos.py` (la firma del canal, sin cambios). Datos, subtítulos y cuadros de impacto también son 2D.
- **Versión 3 (2026-11-26/27), por la observación del dueño («intentan correr y casi no se mueven») y las revisiones de
  animación, fotografía y continuidad:**
  - **Locomoción por distancia** (`CICLOS`, `poseCiclo`, pista `modo`): la fase del ciclo de carrera sale de lo que el
    personaje recorre a lo ancho del cuadro; el guion usa `trayecto()` para moverlo a velocidad pareja. Ya no existe
    «correr en el sitio».
  - **Los dibujos miran a la cámara** (`encara`): la cámara puede subir y ponerse en diagonal sin verlos de canto.
  - **Cámara por planos en el guion** (`PLANOS`): alta, mirando hacia abajo, con diagonal; acompaña carreras y vuelos.
    Las cámaras ya no están en `codigo/tiempos.py`.
  - **Los hechos van después de colocar a los personajes**: `contacto()` pone la estrella en el punto real del golpe.
  - **Pistas** (`pistas.json`, lo escribe `render.js`): dónde cae cada personaje en el cuadro y en el mundo, fotograma a
    fotograma. `SECO=1 node render.js …` las saca en ≈ 5 s sin grabar ninguna imagen; con ellas trabaja
    `herramientas/control_encuadre.py` (común; se corre con `herramientas/cadena_animatica.py`).
  - Todo el video se hace con `bash codigo/hacer.sh <carpeta de trabajo>` desde el proyecto.
- Límites vistos: los personajes son planos de perfil (no hay espaldas ni vistas laterales reales); los vuelos no llevan
  borrón de movimiento; las poses son de esqueleto simple. Detalle en `07_revision/controles.md` del proyecto.
