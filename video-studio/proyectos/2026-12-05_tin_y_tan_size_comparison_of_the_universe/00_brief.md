# Brief — Tin & Tan, piloto largo, versión 2: «Size Comparison of the Universe»

> Código: `TIN-EN-L-001`, versión 2 (no se conserva ningún fotograma de la versión 1) y recortes `TIN-EN-S-007` a
> `TIN-EN-S-010`. Orden del Motor: `comercial/2026-12-08_orden_piloto_universo_v2.md` (v1.2). Partitura del director
> creativo: `02_prompt/partitura_emocional.md` y `partitura.json`. Plantilla: `plantillas/paquete_largo_por_bloques.md`
> 0.2; método 1, versión 0.2. El brief de la versión 1 está en `v1/00_brief.md`.
> **Estado:** paquete entregado por el Generador el 2026-12-07 (las entradas de la orden van fechadas 2026-12-08). El
> Generador entrega y ahí termina: produce el Equipo de producción audiovisual, con el sí del dueño para la toma de voz y
> el render; publica el Manager de redes, con otro sí.

## Estadísticas en que se basa

Lectura por la API oficial de YouTube del 2026-12-07 a las 07:00 (-06:00), `herramientas/leer_studio_api.py`, periodo
2026-11-09 a 2026-12-07; archivo `estadisticas/datos/2026-12-07_0700_api_en.md`, que no se sube: aquí va en palabras.
Decisión del Motor (2026-12-07): el brief abre con esta lectura, que es la más nueva que existe.

| Lectura (video, plazo, fecha y fuente) | Qué dice | Qué se hace en este video | ¿Contradice la orden? |
|---|---|---|---|
| Short 4, a 10 días de publicado (API, 2026-12-07) | Vistas: **plana** desde el tercer día; casi todas llegaron en los dos primeros | El largo no depende del reparto de un día: lo alimentan cuatro recortes que salen uno por día y lo enlazan | No |
| Short 4, retención (misma lectura) | **Cae** frente al short 2: se ve cerca de seis de cada diez segundos, contra algo más de siete | La pelea ya no es adorno: cada golpe es un salto de escala y hay una pregunta abierta desde el primer segundo hasta el remate | No: es el supuesto de la orden |
| Short 4, suscriptores (misma lectura) | **Sube** poco: es el único video que trajo suscriptores, y fueron muy pocos | La llamada a suscribirse es una palabra dentro de la línea del tramo 10, antes del remate, no sobre el final | No |
| Canal, 28 días (misma lectura) | Ningún compartido ni comentario; ningún video largo medido; cuatro videos | El cierre deja una sola pregunta para comentar; el piloto crea la línea base del formato largo | No |
| Short 5, a 48 h | **Sin publicar, sin lectura.** No existe todavía en el canal | Si se publica antes de la toma de voz, se suma su lectura; no se espera por ella (decisión del Motor) | — |

**Medida de la versión 1** (orden, sección 1): imagen casi quieta dos tercios del tiempo, un silencio de voz de más
de trece segundos, voz en frases sueltas y cortas, personaje siempre pequeño, sonido callado una cuarta parte del
tiempo. La versión 2 nace para corregir eso con topes medibles (`partitura.json`, `topes`).

**Demanda medida** (Motor, `comercial/2026-12-05_contraste_trends_youtube_tanda_02.md` y `hechos_tanda_02.md`, 3.5 y
3.5 bis): el tema con más demanda de los cinco comprobados; el título usa la consulta tal como se escribe. Volumen
absoluto: sin dato.

## Ficha

- **Título:** Size Comparison of the Universe (`revisar_titulo.py`: PASA, sin avisos)
- **Modo:** C, desde cero, por código, sobre imágenes reales integradas. 0 créditos.
- **Objetivo comercial (lo fijó el dueño el 2026-11-23):** entrar al Programa de socios de YouTube lo antes posible.
- **Público objetivo:** el que mide la API: mayoría hombres de 25 a 44 años, con una parte de 13 a 17; EE. UU. primero.
- **Para qué es el video:** que quien busca la comparación se quede hasta la respuesta y la sienta en su propia mano.
- **Forma de contar (A16): suspenso.** La respuesta se retiene desde el fotograma 0 y cada parada la acerca. El video
  anterior (short 5) usó «pregunta con la respuesta delante».
- **Emoción:** la curva de `02_prompt/partitura_emocional.md`: dos caídas y dos subidas, asombro en el remate
  (intensidad 5) y calidez en el cierre.
- **Plataforma y formato:** YouTube, 16:9, 1920×1080, 30 f/s, 80 a 88 s (objetivo 86,4 s); cuatro recortes 9:16.
- **Personajes que salen:** `@tin`, `@tan` y `@duda` (el rival; sin nombre en pantalla ni en voz).
- **Qué NO se muestra:** personas reales, marcas, logotipos, banderas, música ajena.
- **Generador de video:** ninguno. Voz: Gemini, nivel gratuito, Tin = Puck y Tan = Kore; la genera Producción.
- **Presupuesto máximo:** 0 créditos; 4 pedidos de voz gratuitos; topes de tokens y de máquina en la orden, sección 7.
- **Idioma:** voz en inglés; subtítulos en español quemados. No se sube ninguna pista `.srt`.

## Tema y pregunta validada

| Renglón | Valor | Fuente y fecha |
|---|---|---|
| Tema y por qué ahora | La misma comparación de tamaños, rehecha: es el video más barato que prueba a la vez la partitura, los topes y la voz nueva | Orden v1.2, sección 1 |
| La pregunta, tal como se escribe | «size comparison of the universe» | Contraste del Motor, 2026-12-05 |
| Pregunta abierta del video | «If our galaxy fit in your hand, how big is everything we can see?» | Partitura; orden, sección 3 |
| Hechos | Diez paradas con su fuente; diez equivalencias con su cuenta | `hechos_tanda_02.md`, 3.5 y 3.5 bis; orden, anexo A |
| Qué no se afirma | Universo infinito, borde, «afuera», «la estrella más grande», Nube de Oort vista, Vía Láctea como foto, kilómetros de la heliopausa, «tu ciudad» | `receta.json`, `no_se_afirma` |
| Fecha límite | Ninguna de calendario; antes del 2027-02-01 conviene tener medido el formato largo | `plan_programa_de_socios.md`, sección 11 |
| Riesgos | Cambian varias cosas a la vez respecto a la versión 1: si mejora, no se sabrá cuál lo hizo. La técnica después del cruce es hipótesis. El guion entero nunca se probó en un solo pedido de voz | Orden, secciones 1 y 5b |

## Dato palpable (método 1, sección 2d; manda A15)

| Parada | Cifra exacta (va en la descripción) | Equivalencia que dice la voz (línea) | ¿Lleva número? | Supuesto (va en la descripción) | ¿Cifra en pantalla? |
|---|---|---|---|---|---|
| 1 Tierra | 40 075 km de contorno | «almost two days to fly around» (3) | sí | avión a 900 km/h | no |
| 2 Júpiter | 142 984 km de ancho; 11 veces la Tierra | «Weeks, not days» (5) | no | el mismo avión | no |
| 3 Sol | unas 109 veces el ancho de la Tierra | «More than six months without ever landing» (6) | sí | el mismo avión | no |
| 4 Estrella gigante | unas 2 000 veces el Sol (ESO, 2024) | «You would not live long enough to finish one lap» (8) | no | el mismo avión | no |
| 5 Heliopausa | unas 122 veces la distancia Sol–Tierra | «Almost thirty-five when it crossed here» (10) | sí | haber nacido el día del despegue | no |
| 6 Nube de Oort | nunca observada; unos 300 años más para la sonda | «No one alive today will watch that probe arrive» (11) | no | — | no |
| 7 Vía Láctea | más de 100 000 años luz | «over a thousand lifetimes» (14) | sí | velocidad de la luz; vidas de 100 años | no |
| 8 Grupo Local | casi 10 millones de años luz | sin número; solo el nombre (15) | no | — | no |
| 9 Laniakea | unos 500 millones de años luz, mapa de 2014 | sin número ni año; solo el nombre (15) | no | — | no |
| 10 Universo observable | unos 92 mil millones de años luz | «about twenty kilometers. Almost four hours on foot» (17) | sí | moneda de 2 cm, galaxia de 100 000 años luz, paso de 5 km/h | **sí: «≈ 20 km», la única** |

Las cuentas son del Motor (orden, anexo A); el Generador no calculó ninguna.

## Estrategia

- **A qué umbral acerca:** horas de reproducción (el largo) y vistas de Shorts y suscriptores (los recortes).
- **Qué se prueba (hipótesis del equipo):** si la misma comparación, con pregunta abierta, equivalencias que se
  sienten, dos caídas y subidas y la voz nueva, sostiene 80 a 88 s.
- **Qué lo confirma y qué lo descarta:** antes de publicar, la pieza cumple los topes medidos; publicada, retención
  media, quién sigue a los 30 s y suscriptores por mil vistas, a 48 h y a 7 días. No hay línea base de largo.
- **Lugar en la tanda:** fuera de tanda; la tanda 02 espera su lectura.

## Universo

- **Entorno:** espacio real integrado y láminas producidas; desde el cruce del tramo 10, cuaderno dibujado. Apertura y
  cierre en el tono plano `#F3E9D2`.
- **Qué entra y qué queda:** `receta.json`, bloque `universo`. No se narra. Las pistas van en el registro privado.
- **Control «se entiende solo»:** cada recorte se prueba sin el resto; lo firma continuidad.

## Lista de piezas

| Pieza | Estado | Quién |
|---|---|---|
| Tin, Tan y el rival, trazo con borde de tijera (tramos 1 a 9) | Existe (versión 1) | Banco |
| Cinco imágenes reales (Tierra, sistema solar, Vía Láctea, Andrómeda, campo profundo) y láminas | Existen; licencias en `licencias.md` | Banco |
| Fuego, humo, marcas que se quedan, implosión | Existen en el motor | Producción |
| Cruce por doblez de la hoja (dentro del mismo cuaderno) y trazo de cuaderno de los tres; el rival pasa a tinta oscura | En prueba; el cuerpo tiene el visto bueno del Creador | Producción |
| Poses de emoción, moneda en la mano, figura que camina, lanzamiento del lápiz en plano abierto | No existen | Creador de personajes |
| Fondo sostenido de música; sonidos de doblez, choque contra la hoja, moneda y pasos | No existen | Producción (sonido) |
| Toma de voz | No existe; pide el sí del dueño | Producción |

## Decisiones del equipo (se informan, no se preguntan)

| Decisión | Por qué |
|---|---|
| El título se queda en la consulta medida, sola | Pasa el filtro sin avisos; la variante con la pregunta pasa de la longitud recomendada y no tiene demanda medida |
| La miniatura muestra la mano de Tan con la galaxia en la palma y ninguna cifra | Es la imagen que abre el video y deja la respuesta fuera: sostiene el suspenso (A16) |
| Cuatro rótulos de nombre, solo palabras (`Heliopause`, `Oort Cloud`, `illustration`, `Observable universe`) | La voz no dice esos nombres y un canal de hechos no deja sin nombre lo que muestra; A15 limita las cifras, no los nombres. Se quitan si el director creativo los ve de más |
| El título del recorte 010 cambia a «How Big Is the Universe If the Galaxy Is a Coin?» | El de la versión 1 prometía «la luz más antigua», que este bloque ya no da |
| Las acciones que no golpean (crecer, trazo con lápiz) van aparte de los golpes en la receta | Así el cruce con la orden compara solo golpes |
| Los archivos de la versión 1 pasan a `v1/` y `02_prompt/v1/` | La receta y el prompt vigentes tienen que ser los de la versión 2, sin perder los anteriores |

## Decisiones del dueño

| Fecha | Decisión |
|---|---|
| 2026-12-05 | Firma del lápiz en los recortes «dentro de la acción»; guiños E2 y E3: «Los dos» |
| 2026-12-08 (fecha de `REGLAS_CEREBRO.md`) | Voces aprobadas: Tin = Puck, Tan = Kore; estilo por línea: «Sí, así» |
| 2026-12-08 | «Sí, rehacelo»: una toma de voz gratuita y un render de la versión 2, a 0 créditos |
| 2026-12-08 | «que primero cambien los métodos y después se haga el piloto» (cumplido: puerta de métodos abierta) |

## Sin resolver (con de quién depende)

| Qué | De quién |
|---|---|
| Recortes 008 y 009: manda el largo y su voz no se toca; sueltos empiezan una línea antes (líneas 6 y 12) o no se cortan (orden v1.2, 5b). Con una sola línea antes, «Same jet» y «the probe» siguen sin referente claro (`receta.json`, `suelto_aviso`) | Motor decide antes de cortar; Producción mide el inicio con la voz |
| Guiños E2 y E3: se quedan los dos en el tramo 3, de fondo y de paso, 1,5 s o más cada uno y en planos distintos (orden v1.2, 5b); falta que la partitura lo escriba y, si hace falta, alargue el tramo | Director creativo; después el Generador ajusta receta y prompt |
| Resuelto (orden v1.2, 5b): «de_su_tamano» ≈ 1,25; «crecido» ≈ 1,4 (1,5 solo en Oort); «pequeno» ≈ 0,35, solo después del remate | — |
| Tamaño del rival al arrancar (el tramo 2 dice que pierde un escalón) | Director creativo y Creador |
| Que la doble línea del trazo de cuaderno se lea en movimiento y al 15 % de alto (el cuerpo ya tiene el visto bueno del Creador) | Producción (prueba corta) |
| Demanda del título nuevo del recorte 010 | Motor |

## Requisitos del formato

Los de `PARAMETROS.md` que aplican a un largo (firma del lápiz al abrir y al cerrar, subtítulos en español quemados,
ningún `.srt`, rival con contraste medido, una idea visual por tramo, una sola cifra en pantalla) y los pedidos del
canal A4 a A8 y A16 a A18, declarados por tramo en la partitura (`pedidos_canal`). Los marca Producción uno por uno
antes de presentar la pieza. Firma en los recortes: «dentro de la acción» (`FIRMA_LAPIZ_BUMERAN.md` 4.4).
