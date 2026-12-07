# Orden de tanda — [canal] · tanda [NN] · [AAAA-MM-DD]

> La emite el Motor de contenido (`MOTOR_DE_CONTENIDO.md`, sección 9b). Es **un solo pedido** para el Creador de
> personajes, el Generador de prompts y el Equipo de producción audiovisual: de 3 a 5 videos que comparten forma,
> entorno y elenco. Lo que aquí no esté, se le pregunta al Motor **una vez y junto**, no video por video.
> El Motor no escribe prompts, no dibuja, no produce ni publica: pide, mide y decide el orden.

## 1. En qué se basa

- **Estadísticas del canal** (en palabras; las cifras están en `estadisticas/datos/`, que no se sube): […] · lectura del […]
- **Demanda medida:** barrido y contraste de donde salen los temas: […]
- **Estrategia del canal que aplica a la tanda:** […] (objetivo: Programa de socios; qué umbral empuja esta tanda)
- **Métrica, meta, plazo y línea base** (en número; contra qué videos se compara): […]

## 2. Los videos

| # | Código | Pregunta / tema | Formato | Puntuación | Título a evaluar (0 errores) | Fecha de entrega | Fecha de publicación propuesta |
|---|---|---|---|---|---|---|---|
| 1 | […] | […] | Short | […] | «[…]» | […] | […] |

Por cada video, su **hoja de hechos** (anexo A): cada afirmación con su valor, fuente, URL, fecha y confianza; lo que
**no** se puede decir; la frase segura. Sin hoja de hechos completa el video no entra en la orden.

## 3. Lo común de la tanda (se define una vez)

| Qué | Decisión | Por qué (dato) |
|---|---|---|
| Forma (cómo se cuenta) | […] | […] |
| Entorno | […] (uno para toda la tanda) | […] |
| Hoja y paleta | […] | […] |
| Técnica nueva de la tanda (como mucho una) | […] | […] |
| Escenas nuevas (como mucho dos por tanda, con parámetros) | […] ¿las formas elegidas están en el banco? | […] |
| Duración, voces y tope de palabras por línea | […] | […] |
| Producir o integrar (motor 9g): por cada entorno y objeto, «se produce / se integra / del banco», con su licencia | […] | […] |
| Guiños vivos (motor 9h): por video, 2–4 del radar, con clase (real / broma), dónde van y vigencia | […] | […] |
| Claves de estructura y de número (motor 9i): instrucciones exactas, **sin su porqué** | […] | […] |
| La única variable que prueba la tanda | […] | […] |
| Lugar en el universo: qué cobra y qué siembra la tanda | […] (lo secreto no va aquí) | […] |
| Filtro de políticas (motor 5b) | pasado el […]; avisos: […] | […] |

## 3b. Pedidos del canal que la tanda lleva (obligatoria desde el 2026-12-08)

Se copian de `PARAMETROS.md` del canal (secciones 7 y 8) **todos** los pedidos del dueño que estén vigentes, uno por
fila; no se elige cuáles. Para cada uno, el Motor dice dónde cabe por el tema; el cómo es del director creativo.
Un pedido que no quepa no se borra: se dice por qué y se lleva al dueño antes de emitir la orden. Nació del piloto
TIN-EN-L-001 v2: la orden no los nombraba, la partitura no los trajo y se vio al leerla. En Tin & Tan son hoy A1 a A18;
`control_previo.py` exige que `partitura.json` declare en `pedidos_canal` dónde va cada uno de A4 a A8 y A16 a A18.

| Pedido (código y nombre) | Dónde cabe en esta tanda | Cómo se comprueba |
|---|---|---|
| […] | […] | […] |

## 4. Elenco y objetos (pedido al Creador de personajes, todo junto)

| Pieza | ¿Existe? | Qué hace en pantalla | En qué videos | Ruta (código / generado) | Para cuándo |
|---|---|---|---|---|---|
| […] | existe / se adapta / nueva | […] | 1, 3 | […] | […] |

Las piezas nuevas llevan su `pedido_de_personaje.md`; las que se adaptan, una línea aquí basta.

## 5. Qué entrega cada oficio y cuándo

| Oficio | Entrega | Fecha | Depende de |
|---|---|---|---|
| Creador de personajes | Elenco y objetos de la tanda (hojas, recortes, medidas) | […] | Sección 4 |
| Generador de prompts | Paquete de tanda: lo común una vez + una hoja por video | […] | Hechos, elenco |
| Producción audiovisual | Las piezas firmadas, por lote (método 4) | […] | Paquete de tanda |
| Manager de redes | Publicación y lectura de Studio a las 48 h y a los 7 días | […] | Piezas firmadas, sí del dueño |

## 6. Topes y medida

| Qué | Tope de la tanda | Por video | Quién lo anota |
|---|---|---|---|
| Créditos | […] | […] | Producción, en `consumo.md` |
| Tokens | […] | […] | Cada oficio, en `consumo.md` |
| Tiempo de trabajo | […] | […] | Cada oficio |

Si un oficio ve que va a pasar un tope, **para y avisa al Motor** antes de seguir. Gastar créditos, instalar, rehacer
una pieza y publicar siguen necesitando el sí del dueño.

## 7. Cómo se mide y qué se decide después

- Lectura de Studio de cada video a las 48 h y a los 7 días (Manager de redes → `estadisticas/datos/`).
- Regla de freno (motor 7b): dos videos seguidos de un nicho nuevo bajo la mediana del canal → no hay tercero sin
  lectura nueva.
- Al cerrar la tanda: costo por video (créditos, tokens, horas) y rendimiento; el Motor ajusta la siguiente orden.

## Anexo A. Hojas de hechos

### Video 1 — […]

| Afirmación | Valor | Fuente | URL | Fecha | Confianza |
|---|---|---|---|---|---|
| […] | […] | […] | […] | […] | […] |

- **No se puede decir:** […]
- **Frases seguras:** «[…]»

## Anexo B. La pelea explica: tabla dato → jugada → consecuencia (motor 9f)

Una tabla por video, una fila por dato. Ningún dato sin jugada, ninguna jugada de fuerza 3 sin dato (las de fuerza 1
y 2 pueden ser construcción), como mucho una jugada nueva por video, y dos filas seguidas no
repiten jugada + consecuencia. Las jugadas se nombran por su arquetipo del banco de Producción; nunca con el nombre, el
grito, el sonido, la pose ni la interfaz de un juego.

### Video 1 — […]

| n | Dato (tarjeta, fuente, URL, fecha y condición) | No se puede decir · frase segura | ¿Cifra única? | ¿Jugada en banco o nueva? | Voz (línea · quién · texto · subtítulo) | Jugada | Pega | Recibe | Altura | Fuerza 1–3 | Con (objeto) | Consecuencia | Parámetros de la consecuencia | Objetos del tema | Ancla (línea que dispara el contacto) | Estado final (Tin · Tan · rival) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | […] | […] | sí / no | banco / nueva | […] | […] | […] | […] | […] | […] | […] | despedido_por_escalas / lado_a_lado / contador / rompe_y_revela / transforma | […] | […] | […] | […] |


## Anexo C. La parte cruzable de la orden (obligatoria desde el 2026-12-06)

Por cada video, junto a la orden va un archivo `[orden].cruce.json` con lo que un programa puede comprobar: los
**momentos de golpe** (jugada por su arquetipo, quién pega, quién recibe, fuerza, con qué) y la **forma** separada en
**puertas** (si no se cumplen, la pieza no pasa: tono plano de apertura y de cierre, nadie cortado al final) y
**objetivos** (se persiguen y no bloquean). Modelo: `comercial/2026-12-05_orden_piloto_universo.cruce.json`.

- **El Motor no emite la orden** sin `herramientas/cruzar_orden.py [orden].cruce.json` en PASA (orden ↔ reparto de
  jugadas, `comercial/reparto_de_jugadas.json`).
- **El Generador no entrega la receta** sin el mismo programa con `--receta` en PASA. Cada golpe de la receta lleva el
  campo `pega`.
- **Producción no lanza el render** sin el mismo programa con `--forma` en PASA: cada puerta de la orden tiene su
  cuenta en `forma.json`.
- Una frase de la orden que no esté en este archivo como puerta o como objetivo no la comprueba nadie: o se escribe
  aquí, o se dice a qué control o a qué revisor le toca.

**Añadido al Anexo C (2026-12-06):** cuando el rival cambia de tamaño, cada momento de la parte cruzable lleva
`"rival_al_salir"`: `crecido`, `de_su_tamano` o `pequeno`, y el último golpe de ese momento en `receta.json` lleva el
mismo campo. `cruzar_orden.py` da NO PASA si difieren y aviso si la receta no lo trae. Nació del piloto: la orden
devolvía al rival a su tamaño en la parada 7 y la receta en la 9, y se vio en la firma de edición, con el video armado.
