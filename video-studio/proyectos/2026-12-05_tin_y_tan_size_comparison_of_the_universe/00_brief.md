# Brief — Tin & Tan, piloto largo: «Size Comparison of the Universe»

> Código previsto: `TIN-EN-L-001` (primer largo del canal) y recortes `TIN-EN-S-007` a `TIN-EN-S-010`. Orden del Motor:
> `comercial/2026-12-05_orden_piloto_universo.md` v1.0 (costo aprobado por el dueño; arranque por bloques, sección 12).
> Plantilla: `plantillas/paquete_largo_por_bloques.md` 0.1. **Estado:** paquete entregado por el Generador el
> 2026-12-05. El Generador entrega el paquete y ahí termina; produce el Equipo de producción audiovisual y publica el
> Manager de redes, con el sí del dueño.

## Estadísticas en que se basa

Lectura por la API oficial de YouTube del 2026-12-05, 10:43 y 10:48 (-06:00), con `herramientas/leer_studio_api.py`
(datos hasta el 2026-12-02), y lectura pública del mismo día. Las cifras están en `video-studio/estadisticas/datos/`
(`2026-12-05_1043_api_en.md`, `2026-12-05_1048_api_en.md`), que no se sube: aquí van en palabras. Desde hoy la lectura
corre sola cada día a las 7:00 (`herramientas/lectura_diaria.bat`).

| Qué dicen | Qué se hace en este video |
|---|---|
| En 28 días casi todo el tráfico llega del feed de Shorts (cerca de nueve de cada diez vistas); la búsqueda es el resto | El largo no depende del feed: se alimenta de cuatro recortes verticales que salen de él y lo enlazan como «video relacionado» |
| Las horas vistas en el feed de Shorts no cuentan para el umbral de horas; las vistas de Shorts sí cuentan para el suyo | Una sola pieza trabaja los dos umbrales: el largo suma horas y sus recortes suman vistas (`plan_programa_de_socios.md`, sección 11) |
| **No hay ningún video largo medido en el canal** | Es un piloto: no lleva meta propia. Lo que mida (retención, porcentaje visto, de dónde llega) es la primera línea de base del formato largo |
| El freno del plan son los suscriptores: el canal ganó muy pocos en el periodo y todos llegaron con el short de acción (el 4) | La llamada a suscribirse va hablada, corta y en vuelo, pegada a un pico (después de la parada 9), nunca sobre el final |
| El short 4 (acción) retuvo peor que el short 2 (cuenta): cerca de seis de cada diez segundos vistos frente a algo más de siete | La pelea deja de ser adorno: cada golpe es un salto de escala (motor 9f). Diez paradas dan una razón nueva para seguir cada 6 a 8 s |
| El feed reparte cada Short un día y después casi nada | Cada recorte se sostiene solo: abre con su propia pregunta y cierra en impacto o en pregunta abierta |
| Ningún comentario ni compartido en el canal | Tres guiños de fondo que no se nombran: dan de qué hablar sin pedirlo con voz |

**Demanda medida** (Motor, `comercial/2026-12-05_contraste_trends_youtube_tanda_02.md` y hechos en
`comercial/2026-12-05_hechos_tanda_02.md`, 3.5 y 3.5 bis): la comparación de tamaños del universo es la forma que
YouTube ya está mostrando para este tema; el título usa la consulta tal como se escribe. Volumen absoluto: sin dato.

## Ficha

- **Título:** Size Comparison of the Universe (`revisar_titulo.py`: 0 errores)
- **Modo:** C, desde cero, por código, sobre imágenes reales integradas. 0 créditos.
- **Objetivo comercial (lo fijó el dueño el 2026-11-23):** entrar al Programa de socios de YouTube lo antes posible.
- **Público objetivo:** el que mide la API: mayoría hombres de 25 a 44 años, con una parte de 13 a 17; EE. UU. primero.
- **Para qué es el video:** que quien busca la comparación la vea de una vez, de la Tierra a lo más lejano que se alcanza a ver, y reconozca a Tin y a Tan.
- **Emoción principal:** asombro creciente por escala y silencio al final (`02_prompt/perfil_emocional.md`).
- **Plataforma y formato:** YouTube, 16:9, 1920×1080, 30 f/s, 80 a 88 s; cuatro recortes 9:16 de menos de 3 min.
- **Personajes que salen:** `@tin`, `@tan` y `@duda` (el rival; sin nombre en pantalla).
- **Qué NO se muestra:** personas reales, marcas, logotipos, banderas, música ajena.
- **Generador de video:** ninguno. Voz local con Kokoro: Tin `am_fenrir` a 1,0 y Tan `af_sarah` a 0,9.
- **Presupuesto máximo:** 0 créditos; ≈ 6 «pruebas» de tokens entre todos los oficios (orden, sección 12).
- **Idioma:** voz en inglés; subtítulos en español quemados. No se sube ninguna pista `.srt`.

## Tema y pregunta validada

| Renglón | Valor | Fuente y fecha |
|---|---|---|
| Tema y por qué ahora | Tamaños del universo en forma de comparación; segundo peldaño del motor 9e (largo del que salen Shorts) | Orden del Motor, secciones 1 y 2, 2026-12-05 |
| La pregunta, tal como se escribe | «size comparison of the universe» | Contraste Trends y YouTube del Motor, 2026-12-05 |
| Preguntas secundarias (una por recorte) | Sol frente a la Tierra; qué tan lejos está la Voyager 1; qué tan ancha es la Vía Láctea; la luz más antigua | Títulos revisados con `revisar_titulo.py`, 2026-12-05 |
| Hechos | Diez paradas, cada una con su fuente releída por el Motor; tres cifras dichas (Sol, heliopausa, Vía Láctea) y el resto en tarjeta | Orden, sección 3 |
| Qué no se afirma | Universo infinito, borde, «afuera», «la estrella más grande», Nube de Oort vista, Vía Láctea como foto | `receta.json`, `no_se_afirma` |
| Fecha límite | Ninguna de calendario; antes del 2027-02-01 conviene tener medido el formato largo | `plan_programa_de_socios.md`, sección 11 |
| Riesgos | Sin línea de base de largos; el final se parece al del short 6 (todavía sin producir); la cifra de WOH G64 cambia y por eso va con fecha; los guiños E2 y E3 seguidos evocan a una misma persona real (el dueño lo sabe y decidió «Los dos») | Orden, secciones 5 y 9 |

## Estrategia

- **A qué umbral acerca:** horas de reproducción (el largo) y vistas de Shorts y suscriptores (los recortes).
- **El único cambio grande que se prueba:** el formato: un largo 16:9 por bloques del que se cortan Shorts. Se compara contra los Shorts sueltos del canal.
- **Qué lo confirma y qué lo descarta:** lo confirma que los recortes retengan igual o mejor que el short 4 y que el largo reciba vistas desde ellos; lo descarta que el largo no reciba tráfico de sus recortes en la primera semana.
- **Lugar en la tanda:** fuera de tanda; es el piloto que mide costos para sistematizar (`costos/sistematizacion.md`).

## Universo

- **Entorno:** espacio real integrado y piezas producidas a escala; apertura y cierre en el tono plano `#F3E9D2`.
- **Qué entra y qué queda:** `receta.json`, bloque `universo`. No se narra. Las pistas van en el registro privado.
- **Control «se entiende solo»:** cada recorte se prueba sin el resto; lo firma continuidad.

## Decisiones del equipo (se informan, no se preguntan)

| Decisión | Por qué |
|---|---|
| 80 a 88 s y cuatro bloques, no 60 s ni 10 bloques | Diez paradas a menos de 6 s no dejan leer la tarjeta; cuatro bloques dan cuatro recortes que se sostienen solos |
| Tres cifras dichas, una por bloque y ninguna en el último | El oído retiene una cifra por tramo; el final es de silencio, no de dato |
| El rival no se borra | La duda no desaparece al responderla: queda pequeña. Además deja al personaje vivo para los siguientes videos |
| Se integran cinco imágenes reales y lo demás se produce | Al dueño no le gustaron la Tierra y el universo dibujados; lo que es dato de escala (discos) y lo que nadie ha visto (Oort, Laniakea) se dibuja |
| Voces locales, no de pago | 0 créditos y repetibles en masa; elegidas por la revisión técnica de Producción |
| E9 en el despegue; E2 y E3 escalonados en el tramo 1 → 2 | Tres seguidos se leían como desfile (aviso de Producción); E3 entra por decisión del dueño |
| Título del recorte 4 con «Oldest Light» al inicio | La frase buscada va primero; pasó el filtro con un aviso menor de mayúsculas |

## Decisiones del dueño

| Fecha | Decisión |
|---|---|
| 2026-12-05 | Aprobó el costo del piloto (orden v1.0) |
| 2026-12-05 | Firma del lápiz en los recortes: «Como recomendas» (dentro de la acción; en la conversación del Motor) |
| 2026-12-05 | Guiños E2 y E3: «Los dos» (en la conversación del Motor; orden, sección 5) |

## Requisitos del formato

Los de `PARAMETROS.md` v2.6 que aplican a un largo (firma del lápiz al abrir y al cerrar, subtítulos en español
quemados, ningún `.srt`, rival con contraste medido, una idea visual por tramo) más los de la plantilla
`paquete_largo_por_bloques.md`, sección 7. Los marca Producción uno por uno antes de presentar la pieza. **Firma en los
recortes:** resuelta el 2026-12-05 (dueño: «Como recomendas»): va «dentro de la acción», `FIRMA_LAPIZ_BUMERAN.md` 4.4 y
`PARAMETROS.md` v2.6; el largo conserva la firma completa.
