# Dónde quedamos (actualizado 2026-11-09)

Punto de entrada para retomar el proyecto de personajes, influencers y avatares con IA.

## Herramientas

- **Higgsfield MCP** (conector personalizado `https://mcp.higgsfield.ai/mcp`): genera imagen, video y audio con los
  créditos del plan Plus. El conector «Higgsfield AI» del directorio solo lee: no sirve para generar.
- **Red del entorno Default:** se permitieron `upload.higgsfield.ai`, `d8j0ntlcm91z4.cloudfront.net` y
  `d2ol7oe51mr4n9.cloudfront.net` para subir fotos y revisar resultados.
- **Vista previa sin costo:** `creador-personajes/index.html` dibuja un boceto del personaje y arma el prompt para Higgsfield.
  `herramientas/boceto.js` dibuja el boceto desde una ficha `fichas/<personaje>.json` para mostrarlo en el chat.
- **Método gratis fuera de Higgsfield (principal para definir):** `colab/bocetos_flux_schnell.ipynb`, FLUX.1 schnell
  en la GPU gratis de Google Colab. Sin probar todavía en una sesión real.
- **Agente que decide herramientas:** `experto-influencers` del repo `motor-de-marketing`.
- **Afinador de prompts:** agente `afinador-de-personajes` (`.claude/agents/`) y comando `/afinar-personaje <nombre>`.
  Lleva una bitácora por personaje en `afinado/` con lo que gusta (fijado), lo que no va y cada versión del prompt.
- **Revisor de atención:** agente `revisor-de-atencion`. Dice para qué público y nicho está diseñado el personaje,
  si coincide con el buscado y qué capta la atención en el feed. Se apoya en los expertos de `motor-de-marketing`.
- **Casos de estudio:** `casos/` con análisis de personajes ajenos como referencia (sin copiarlos). Primer caso:
  `casos/jean-philanthrope.md`, preliminar, a completar con capturas de su perfil.
- **Red:** también se permitió Instagram, pero sin iniciar sesión no muestra perfiles; las referencias van por capturas.

## Procedimiento de créditos

- `PROCEDIMIENTO.md`: precios verificados y la escalera para gastar lo mínimo (gratis → Z Image 0,15 → imagen
  oficial 1,5–2 → prueba de video 2,5 → video final 12–54). Saldo al 2026-11-07: 915,23 créditos.

## Producción híbrida

- Imágenes en la **web** de Higgsfield con modelos «Unlimited» del plan Plus (gratis); Claude recoge y revisa desde el
  historial. **La conexión de Claude es solo de lectura** (saldo, historial, catálogo); generar desde aquí solo en
  emergencia con aprobación. Reforzado en `.claude/settings.json`. Ver `PROCEDIMIENTO.md`.
- Pendiente: que el dueño confirme qué modelos aparecen como «Unlimited» en su cuenta.

## Personajes

- `personajes/reserva.md`: **Spike** (en uso), **el científico** y **el afro verde** (en reserva), con IDs y prompts.
- `personajes/marvin.md`: el creador, con los IDs de sus dos fotos subidas a Higgsfield.
- `personajes/lumi-bravo.md`: Lumi Bravo (cómic 2D, todavía sin generar).

## Universo

- `universo/README.md`: idea de un universo de personajes (el científico como papá de Spike, su esposa e hijos para
  contenido infantil). Ideas sin decidir; el dueño no quiere profundizar todavía.

## Contenido infantil

- **Tiky** (pollito) y **Lumi** (vaca, nombre provisional): versiones 3D (principal) y 2D (libros para colorear)
  aprobadas el 2026-11-08. IDs en `personajes/reserva.md`.

## Videos hechos

- `shorts/01-spike-y-marvin.md`: Short 01, 12 s, Seedance 2.0 (54 créditos). Al creador no le convenció.
- `shorts/02-cientifico-y-spike.md`: Short 02, 24 s, Seedance 2.0 Mini (24 créditos). Hay que corregir el fondo de la parte 2.
- Los videos están en el historial de Higgsfield (IDs en cada archivo). No se guardan en el repo porque es público.

## Decisiones

- No se usan videos de terceros como fuente para calcarlos (reel o «making of»). Para replicar un trend, el creador
  graba su propia versión y se le transfiere el movimiento con Genjutsu (unos 84 créditos por 12 s en 720p).
- Los personajes son originales: Spike no copia rasgos de personajes existentes.
- La música la pone el creador; los videos se generan sin audio.

## Última sesión (2026-11-09)

- **Tiky y Lumi** (contenido infantil): aprobados en 3D (principal) y 2D (libros para colorear). Lumi: la 3D con
  crayón y la 2D sin crayón. Nombre «Lumi» provisional (choca con Lumi Bravo).
- **«M»** (Marvin como héroe de acción, solo adultos): estilo cinematográfico realista, dos looks aprobados
  (`dac065d4-…` con bandana, `3c745e78-…` calvo). Arsenal en su perfil, escena propia cuando convenga. Faceta de papá
  pendiente. Detalle en `afinado/marvin-figura.md`.
- **Rostro oficial de Marvin (desde el 2026-12-20, dueño: «Sí, aprobada»):** hoja de cara `828e050f-f58c-47ac-9f0e-444bb7129bda` (frente, tres cuartos y perfil; degradado alto a piel en los laterales, copete corto al frente; aparenta unos 31; «real pero producido para cámara»; emoción base: poker face). Rostros anteriores, solo para lo ya generado: `a8631151-…` (2026-12-18) y retrato B `deb79874-05f4-48f1-af29-91871b4e58da`.
  Look calvo: barba de 5-6 cm recién arreglada; retrato por elegir entre `b5f6dc8c-…` (A) y `bc973d9b-…` (B).
  Ver `personajes/marvin.md`.
- **Generación:** el dueño pidió que Claude genere por la conexión (MCP) cuando se lo pide; se cotiza y se avisa el
  costo. Modelo habitual: Nano Banana 2 (1,5 créditos por imagen; el básico falló). Saldo ≈ 888 créditos.

## Sesión 2026-11-20

- **Hojas de personaje de Tiky y Lumi** hechas (vueltas, emociones básicas y complejas): 6 hojas, GPT Image 2 en
  calidad baja (0,5 crédito c/u, la opción más barata que mantuvo la calidad). IDs en `hojas/tiky-y-lumi.md`.
  Aprobadas por el dueño.
- **Carpeta ordenada de personajes:** el dueño pidió, textual: *«Todo que crees de los personajes comenzalo a guardar
  en una carpeta ordenada en mi computadora»*. La computadora no está conectada a la sesión, así que se entrega como
  `Personajes.zip`. Orden: una carpeta por personaje con `01 Diseño aprobado`, `02 Hojas de personaje`,
  `03 Pruebas descartadas` y su bitácora, más `_Documentos` y `LEEME.md`. Lo nuevo se suma con el mismo orden.
  Las fotos reales de Marvin no van en la carpeta ni en el repo.
- **Copia en Google Drive** (dueño, 2026-11-20: *«si guarda en el drive y aqui en mi compu»*): carpeta
  «Personajes» en Mi unidad, con el mismo orden. Hojas de Tiky y Lumi aprobadas (*«si me gustan»*).
  La conexión con Drive no deja subir archivos de más de ~3 MB: Spike (6 imágenes), el científico y el afro verde
  (6-7 MB cada una) quedaron solo en el zip. En la computadora, pendiente de conectarla con Remote Control.

## Pendiente

**2026-12-16 · «M», traje nuevo y versión sin bandana:** definido y cotizado (3 imágenes, 4,5 créditos). Con el sí del
dueño se generó la pieza 1 (`ab17b0d6-…`, 1,5 créditos): **no cumple** (botas de goma, parece ropa de ciclismo) y se paró.
Rehecha con su sí y completada la base (6 créditos en total): **aprobada por el dueño** («Sí, aprobada»). Posturas generadas (12 créditos): 5 sirven y 1 no (vueltas con bandana, rehacerla cuesta 2); El 2026-12-17 el dueño dijo que el traje «se ve bien barato»: **versión en revisión, no usar**; solicitud en `video-studio/cambios/2026-12-17_m_traje_tecnico_se_ve_barato.md`; prueba de 2 créditos espera su sí. Ficha: `personajes/m-traje-tecnico.md`. Detalle: `afinado/marvin-figura.md`, v5. **2026-12-29: traje nuevo aprobado por el dueño** («Sí, aprobada»), réplica del vestuario de sus fotos, grafito con botas del mismo color; cuerpo `46212950-…`. Faltan espalda y posturas (6 créditos, esperan su sí). Ficha rehecha: `personajes/m-traje-tecnico.md`.

**2026-12-11 · «M», look 1:** el dueño pidió completar la hoja porque en un baile se le perdió la cara. Definidas dos
imágenes (hoja de cara con tres vistas y cuerpo entero limpio), Nano Banana 2, 3 créditos en total; **generadas el 2026-12-11 con su sí** (`ef255e0b-…` cara, `1f502e72-…` cuerpo); **aprobadas por el dueño («Sí, pasalas») y pasadas a Producción**: son la hoja oficial del look 1.
Detalle: `afinado/marvin-figura.md`, v4.

**Próximo paso con «M»:**
1. El dueño elige el retrato del look calvo (A o B).
2. Regenerar el look 2 de cuerpo entero con esa cara, tatuaje del antebrazo y **sin** tatuaje en el cuello (≈1,5).
3. Crear tres **Elementos** de Higgsfield (personajes guardados): rostro de Marvin, «M» look 1 y «M» look 2, y
   usarlos con `<<<id>>>` en los prompts para mantener la cara y los distintivos en cualquier escena.
4. Prueba de consistencia en 2-3 escenas (≈4-5 créditos). Si no alcanza: Soul ID con 5-20 fotos reales.
5. Más adelante: tatuajes definitivos, vestimentas y las facetas (deportes, emprendedor, arsenal, papá).

**Otros:**

1. Que el creador grabe su clip si quiere una réplica del trend con transferencia de movimiento.
2. Corregir el fondo de la parte 2 del Short 02, si se regenera.
3. Publicar la vista previa como página con enlace, si el creador quiere usarla desde el celular.
4. Ponerle nombre al científico y al afro verde.

- **«M» · esmoquin (2026-12-22):** aspecto aprobado por el dueño («Sí, aprobado»). Ficha: `personajes/m-esmoquin.md`. Base sin lentes y tres láminas de posturas generadas (8 créditos) y aprobadas por el dueño el 2026-12-23 («Sí, aprobadas»): **versión lista para video**.
- **«J» · John Elastic (2026-12-29):** personaje nuevo del dueño. Aspecto aprobado: base, vueltas, cara y emociones en fondo gris. Ficha: `personajes/j-john-elastic.md`. Concepto, uso del avatar y voz sin cerrar: todavía no entra en prompts de video.
