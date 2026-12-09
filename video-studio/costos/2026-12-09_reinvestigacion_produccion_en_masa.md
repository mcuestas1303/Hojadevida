# Reinvestigación: cómo producir en masa (Motor, 2026-12-09)

Pedido del dueño (2026-12-09): «Necesito que reinvestigues ahora con lo que ya sabes y las nuevas herramientas y tipos de
animación y con la logica de producción en masa mucho te tardaste este vez para producir un video de 1.28 minutos».

Estado: **propuesta del Motor, sin aprobar.** Falta sumar la lectura de Keter sobre el sistema de producción acelerada que
el dueño le pasó (pedida el 2026-12-09; todavía no llegó). Nada de lo que sigue se construye sin el sí del dueño.

## 1. Lo medido: dónde se fue el tiempo del piloto de 88 s

Fuente: `costos/registro.csv` (filas 30 a 100) y `COORDINACION.md`, contados por un ayudante el 2026-12-09. Las horas
exactas no constan; los minutos son los anotados.

- **Cinco días calendario** (2026-12-05 a 2026-12-09) para 88 s. La pieza se hizo **dos veces**: la versión 1 pasó la
  puerta el 12-06 y el dueño la rechazó ese día (voz plana, silencios, ritmo lento).
- **Versión 2, 1.392 minutos anotados:**

| Trabajo | Minutos | Tokens |
|---|---|---|
| Guion de coordenadas a mano (7 pasadas) | ≈ 596 (43 %) | ≈ 0,95 M |
| Renders | ≈ 210 (15 %) | 0 |
| Sonido, composición y `video.py` | ≈ 193 | ≈ 0,48 M |
| Herramientas escritas o corregidas con la pieza en marcha | ≈ 139 | ≈ 0,55 M |
| Controles y medidas en seco | ≈ 98 | sin dato |
| Firmas de los cinco oficios (3 rondas) | ≈ 65 | ≈ 3,25 M (55 % de los tokens) |
| Partitura (re-temporizada 3 veces) | ≈ 48 | ≈ 0,60 M |
| Pruebas cortas | ≈ 36 | sin dato |

- **Créditos de pago: 0.** Tokens anotados de la versión 2: ≈ 5,96 M, con algo de doble cuenta y sin las conversaciones
  principales. Versión 1: ≈ 1,98 M.
- **Sin medir:** la coordinación entre cuatro conversaciones (113 entradas de bitácora desde la orden de la versión 2),
  las esperas por el sí (al menos 8 síes separados) y cuatro pausas.

### Las cinco causas

1. La pieza entera se hizo dos veces: las firmas miraban cada toma y no el ritmo ni la voz.
2. El guion de coordenadas se escribe a mano: 400 líneas y 7 pasadas. Es el paso más caro y se repite en cada video.
3. La unidad de trabajo era la pieza entera: cada defecto local obligaba a repintar 2.652 fotogramas y se veía al final.
4. Los controles no veían lo que después frenó la pieza; las herramientas se escribieron con la pieza en marcha.
5. Cinco oficios leyendo todo en cada ronda, más relevos en serie y síes duplicados.

**De una sola vez** (no se repite): la versión 1 rechazada, las herramientas y controles nuevos, la elección de voz, los
bancos de poses, las reglas nuevas. **Se repetiría igual en cada video con el método de hoy:** el guion a mano, la
partitura y sus re-temporizaciones, `video.py`, las cinco firmas sobre la pieza entera (≈ 1,0 a 1,2 M de tokens por
ronda), el render a ≈ 1,77 s por fotograma y los relevos.

## 2. Lo investigado fuera: herramientas y tipos de animación

Informe del experto en automatización de canales, consultas del 2026-12-09. Fuentes en el anexo.

- **No hay cifras confiables** de tiempo por minuto terminado para recorte, pizarra o gráficos por plantilla. No se estiman.
- **Kurzgesagt** declara ≈ 1.200 horas por video y que su cuello es el guion (dato suyo, de 2020). No es un modelo de masa.
- **Canales de palitos sin rostro:** animan pose a pose con programas de ratón o con generadores por IA; las propias
  guías de los vendedores dicen que lo de IA «se ve más genérico».
- **Video generativo (imagen a video):** cobra por segundo (Veo 3.1 de 0,05 a 0,40 USD/s; Kling ≈ 0,09 a 0,14 USD/s, datos
  secundarios), no garantiza el mismo personaje ni escalas exactas. No sirve como base de un canal de comparaciones.
- **Herramientas manejables por código** (lo que puede operar un agente): el motor propio (ya existe, 0 USD), Remotion
  (gratis hasta 3 personas), Motion Canvas y Revideo (mantenimiento incierto), Manim (pensado para matemáticas), Blender
  por línea de comandos. **De ratón, con pago:** Spine (69 USD una vez), Rive (desde 9 USD al mes), Moho (≈ 400 USD),
  After Effects con plantillas. Ninguna trae de fábrica «el personaje camina hasta acá y señala esto»: esa capa hay que
  construirla en cualquiera.
- **Sin investigar hoy:** Lottie, Theatre.js, GSAP con captura, DragonBones, Hedra.

### Riesgo de plataforma

Política de monetización de YouTube (texto del 2025-07-15, consultado el 2026-12-09): no monetiza lo que «looks like
it's made with a template», con «minimal variation across videos», ni contenido de IA con plantillas genéricas que den
«the impression of mass production». Sí permite una serie con los mismos personajes. Producir en masa exige que cada
video tenga dato, arco y planos propios, y medirlo.

## 3. Recomendación del Motor

**No cambiar de motor. Cambiar la unidad de trabajo y quitar el guion a mano.** Seis cambios, en este orden:

1. **Guion por acciones, no por coordenadas.** Una capa sobre el motor actual: el guion dice «Tin camina hasta acá,
   señala el planeta, aparece la regla» y un programa lo convierte en fotogramas con el banco de poses. Ataca el 43 % de
   los minutos. Se conserva motor, poses, láminas y controles; se tira el guion de coordenadas.
2. **Biblioteca de acciones y de tomas.** Acciones (caminar, señalar, asombrarse, frenar) y tipos de toma (lado a lado,
   escala que se aleja, dato en pantalla) firmados una vez por los cinco oficios. La puerta ya acepta piezas armadas con
   partes firmadas (regla del 2026-12-05).
3. **Los tiempos salen de la voz.** La toma de voz con sus marcas fija cuándo ocurre cada acción. Se acaban las
   re-temporizaciones de la partitura.
4. **Se pinta por escena, con memoria.** Solo se repinta la escena que cambió (regla «por partes» del 2026-12-09). Exige
   arreglar antes el modo de pintar por partes del motor.
5. **Revisión en dos tiempos.** Primero una animática barata (voz, ritmo y tomas en borrador) que el dueño ve antes de
   pintar: lo que tumbó la versión 1 se habría visto ahí. Después, controles automáticos al 100 % y firmas solo sobre lo
   nuevo de cada video, por muestreo. Ataca el 55 % de los tokens.
6. **Variación medida.** Un control cuenta tipos de toma, datos y planos propios por video, para no caer en la regla de
   contenido repetitivo.

**Lo que no recomiendo:** video generado por IA como base; migrar a otro programa antes de probar el punto 1; comprar
Spine o Rive ahora (solo si el movimiento por código se ve rígido, y eso necesitaría el sí del dueño para pagar).

**Lo que no sé:** cuánto ahorra. El ahorro de la capa de acciones es una hipótesis. Se mide con el segundo video: mismos
88 a 120 s, hecho con la capa, comparando minutos y tokens contra la tabla de la sección 1.

## 4. Qué cambia de las órdenes del dueño (regla «la técnica primero»)

- **Cinco firmas sobre cada pieza terminada** (regla del 2026-11-26): pasaría a cinco firmas sobre cada acción y toma
  nueva, más muestreo de la pieza. Ya está permitido por la regla de firmas por molde; se amplía su uso.
- **El dueño ve la pieza al final:** pasaría a ver antes una animática. Es un minuto de su tiempo que evita rehacer días.
- **Nada cambia** en lo que necesita su sí: pagar, instalar, rehacer, publicar.

## 5. Pendiente

- Lectura de Keter del sistema de producción acelerada que el dueño le pasó; se evalúa contra esta propuesta.
- El sí del dueño a construir la capa de acciones (0 USD; tiempo de Producción) y a usar el segundo video como medida.

## Anexo: fuentes (consultadas el 2026-12-09)

- https://kottke.org/20/02/how-to-make-a-kurzgesagt-video-in-just-1200-hours · https://kurzgesagt.org/youtube/
- https://support.google.com/youtube/answer/1311392 · https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/
- https://www.remotion.dev/docs/license/pricing · https://github.com/redotvideo/revideo
- https://docs.blender.org/manual/en/dev/advanced/command_line/arguments.html
- https://rive.app/docs/account-admin/pricing · https://esotericsoftware.com/spine-purchase · https://moho.lostmarble.com/upgrade
- https://invideo.io/blog/ai-video-model-pricing (precios de video generativo, fuente secundaria)
- https://saturaai.com/blog/free-stickman-youtube-automation-workflow-what-actually-scales-4ee2we (material de vendedor)
