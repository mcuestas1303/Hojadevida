# Ficha técnica — Size Comparison of the Universe

Resumen y rúbrica del piloto. Detalle en `../receta.json`, `prompt.md`, `direccion.md` y `perfil_emocional.md`.
Escrita el 2026-12-05 por el Generador. **Los puntajes quedan vacíos: se llenan con el video hecho.**

- **Estado:** SIN EVALUAR (falta construir, renderizar y firmar)

## 1. Objetivos comerciales

**Fijado por el dueño el 2026-11-23, para todos los canales.** Textual: «Entonces el objetivo inicial es entrar al programa de
socios; todo debe girar en torno a lograr el objetivo a la mayor brevedad posible».

| Qué | Valor (`canales/nostalgia-tin-y-tan/plan_programa_de_socios.md`, sección 11) |
|---|---|
| Objetivo | Entrar al Programa de socios de YouTube lo antes posible |
| Plazo | «A la mayor brevedad»; el umbral se duplica el 2027-02-01 |
| Qué aporta este video | El largo: horas de reproducción. Los cuatro recortes: vistas de Shorts y suscriptores, y tráfico hacia el largo |
| Meta | **Sin meta propia:** no hay ningún largo medido en el canal. Este video fija la línea de base del formato |
| Lo que prueba | Que un largo por bloques se pueda cortar en Shorts que se sostienen solos, y cuánto cuesta producirlo |

## 2. Identificación y formato

| Campo | Valor |
|---|---|
| Código | `TIN-EN-L-001`; recortes `TIN-EN-S-007` a `TIN-EN-S-010` (previstos) |
| Canal | Tin & Tan, inglés; subtítulos en español quemados; **ningún `.srt` se sube** |
| Título | Size Comparison of the Universe (`revisar_titulo.py`, 0 errores, 2026-12-05) |
| Formato | 16:9, 1920×1080, 30 f/s, 80 a 88 s (objetivo 2 517 fotogramas); recortes 9:16 |
| Elenco | `@tin`, `@tan`, `@duda` |
| Voz | Kokoro local: Tin `am_fenrir` a 1,0; Tan `af_sarah` a 0,9; 22 líneas, 129 palabras |
| Cifras dichas | Tres: líneas 6, 10 y 15 |
| Forma | 10 paradas, 8 momentos de golpe, 1 remate, plano final ≈ 207 fotogramas (objetivos, no puertas) |
| Créditos | 0 |

## 3. Rúbrica (0 a 5 por criterio; la puntúa su responsable con el video hecho)

| n | Criterio | Responsable | Crítico | Puntaje |
|---|---|---|---|---|
| 1 | Cada dato en voz y en tarjeta coincide letra por letra con la receta y con su fuente | Generador | sí | |
| 2 | Nada de la lista «no se afirma» aparece en voz, tarjeta, título ni descripción | Generador | sí | |
| 3 | La pregunta de Tan suena dentro del primer segundo, en el largo y en cada recorte | Edición | sí | |
| 4 | Cada golpe produce un salto de escala que se ve (dato → jugada → consecuencia) | Animación | sí | |
| 5 | El lápiz nunca golpea y solo cambia de mano a la vista | Continuidad | sí | |
| 6 | Un solo remate; el rival no se borra y termina pequeño, quieto y atrás | Continuidad | sí | |
| 7 | Personajes legibles sobre cada fondo integrado; contraste del rival medido | Fotografía | sí | |
| 8 | Primer y último cuadro en el tono plano medido; nunca blanco puro; 3 destellos por segundo como máximo | Fotografía | sí | |
| 9 | Guiños: uno por plano, 45 fotogramas o más, lejos de tarjetas, sin marca ni nombre, nunca nombrados | Continuidad | sí | |
| 10 | Ninguna cifra dicha queda tapada por música o efecto; silencio de voz tras la línea 22 | Sonido | sí | |
| 11 | Subtítulos en español correctos y legibles en 16:9 y en cada recorte 9:16 | Edición | sí | |
| 12 | Cada recorte se entiende sin haber visto el resto | Continuidad | no | |
| 13 | Créditos de las imágenes integradas en la descripción, con «modified» o «illustration» donde toca | Generador | sí | |
| 14 | Costo del piloto anotado por bloque y por oficio, con lo que queda reutilizable | Producción | no | |

## 4. Cómo se mide después de publicar

Retención y porcentaje visto del largo; fuente del tráfico del largo (cuánto llega desde sus recortes); suscriptores
por pieza; retención de cada recorte contra el short 4. Lectura a las 48 h y a los 7 días con `leer_studio_api.py`.
