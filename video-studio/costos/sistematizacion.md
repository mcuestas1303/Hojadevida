# Inventario de sistematización — qué se hace a mano, qué ya es sistema y qué sigue

> Lo lleva el Motor de contenido (`MOTOR_DE_CONTENIDO.md`, sección 9d). Se revisa en cada cierre de tanda.
> **Versión 0.2 (2026-12-05; sección 4 y filas de objetos y entornos corregidas por Producción).** Las filas de cada oficio salen de sus respuestas de hoy y de sus métodos; cada oficio
> corrige su tabla. «Sin medir» quiere decir que nadie anotó el costo, no que sea barato.

**Niveles.** 0 = a mano y distinto cada vez · 1 = con plantilla o lista · 2 = con programa que alguien lanza ·
3 = automático, con control que avisa solo. La meta no es llegar a 3 en todo: es subir de nivel **el paso más caro**.

## 1. Motor de contenido (investigación y dirección)

| Paso | Nivel hoy | Costo hoy | Siguiente escalón | Estado |
|---|---|---|---|---|
| Barrido de autocompletado y tendencias | 0–2: programas sueltos fuera del repositorio | Sin medir | Subir los programas a `herramientas/` como un solo `barrido.py` con salida fija | Pendiente del Motor |
| Lectura de Trends (página, a mano) | 0 | Sin medir | Guion de lectura fijo; conector o clave de API cuando el dueño los tenga | Depende del dueño |
| Contraste con YouTube | 2: programa suelto | Sin medir | Dentro de `barrido.py` | Pendiente del Motor |
| Puntuación (7b) | 1: tabla a mano | Sin medir | `puntuar_tema.py`: entra D, M, H, P, E y sale el número (hoy hubo un error de cuenta: 70 por 68) | Pendiente del Motor |
| Comprobación de hechos | 1: tres investigaciones en paralelo con formato fijo | ≈ 0,34 M de tokens los cinco temas (medido hoy) | Reutilizar hojas de hechos entre videos del mismo tema | Hecho una vez |
| Orden de tanda | 1: plantilla | Sin medir | Que los títulos pasen `revisar_titulo.py` en lote | Hecho una vez |
| Cierre de tanda | 2: `costo_tanda.py` + plantilla | — | Añadir vistas y suscriptores para sacar costo por resultado | Sin usar todavía |

## 2. Creador de personajes y entornos

| Paso | Nivel hoy | Costo hoy | Siguiente escalón | Estado |
|---|---|---|---|---|
| Personaje de palitos y variantes | 2: `palitos.py`, `palitos_variantes.py` (recortes por capas) | Sin medir | Pedido de lote: una fila por pieza en la orden de tanda | Espera su respuesta |
| Personaje nuevo con concepto (rival) | 1: método 3, vueltas con el dueño | Sin medir (dos vueltas el rival) | Colores cerrados y medidos antes de la animática | Regla ya en la orden |
| Objetos de cartón | 0: Producción los dibuja en el motor, a medida para cada video (telescopio, torre de PC, caja registradora) | Sin medir | **Biblioteca de objetos** con parámetros (forma, proporción, color medido); el Creador da forma, proporciones y colores, Producción dibuja | Por hacer (Producción) |
| Entornos | 0–2: se escriben a mano, uno por video; una vez escritos se reutilizan (los de `motor_de_accion/entornos/`) | Sin medir | Un entorno por tanda; catálogo con paleta y contraste ya medidos contra Tin, Tan, el rival y los objetos | Por hacer (Producción) |
| Contraste de color | 2: `revisar_color.py` | — | Que corra solo al registrar una pieza nueva | Por hacer |

## 3. Generador de prompts

| Paso | Nivel hoy | Costo hoy | Siguiente escalón | Estado |
|---|---|---|---|---|
| Paquete de prompt completo por video | 1: método 1, seis oficios | Sin medir; 3 463 y 3 963 líneas (shorts 5 y 6); 60–70 % repetido (estimación suya) | **Común de tanda + hoja de video** | Plantillas para el mié 2026-12-09 |
| Armar el prompt | 0 | — | `armar_prompt.py` (común + hoja → prompt) | Mié 2026-12-09 |
| Validar | 2: `validar_prompt.py`, `revisar_texto.py`, `revisar_titulo.py` | — | Que el armado los lance solo | Con `armar_prompt.py` |
| Estadísticas del brief | 2: `leer_studio_api.py` | — | Bloque de estadísticas generado para lo común | Por hacer |
| Hoja de video → receta de Producción | 0 | — | Mismo formato en los dos lados: la hoja **es** la receta | Depende del formato del lun 2026-12-07 |

## 4. Equipo de producción audiovisual

| Paso | Nivel hoy | Costo hoy | Siguiente escalón | Estado |
|---|---|---|---|---|
| Guion de coordenadas (acción, cámara, planos) | 0: a mano (short 5: 304 líneas, ≈ 25 planos) | 11 pasadas de animática (short 5); tokens y minutos sin medir. **Es el paso más caro** | **S3: molde por receta** (≈ 40 líneas → guion) y banco de escenas con parámetros y cámara ya medida | Por hacer; se construye con el short 6 |
| Escena nueva (las que el banco no tiene) | 0 | Sin medir | Escribirla con parámetros desde el inicio; entra al banco cuando pasa en un video real. Tanda 02: «comparar A contra B» y «un objeto se transforma» | Por hacer |
| Vuelta de animática y control | 2: `cadena_animatica.py` (la lanza alguien) con `control_encuadre.py` | ≈ 1 min por vuelta sin hojas; ≈ 1,5 s por fotograma con hojas | Control de color sobre el fotograma (contraste de cada personaje y objeto contra el fondo). Si una acción «se entiende» no se puede medir: queda una vuelta de hojas | Hecho; el control no ve color |
| Voz: cotizar y generar | 1: una cotización y un sí por video | ≈ 3 créditos por video (short 5: 2,9) | **S4:** voces de la tanda cotizadas y generadas juntas, un solo sí | Por hacer |
| Voz: colocarla en la animática | 2: `linea_de_tiempo.py` | 0 créditos; short 5: entró sin mover un fotograma clave | Aviso automático cuando una línea no cabe, con el orden de recorte de la hoja | Hecho; aviso por hacer |
| Capa fija del canal (firma, portada, subtítulos, tarjeta, impactos) | 2: `componer_canal.py` | 0 créditos; render ≈ 25 min por pieza (estimado, sin medir) | — | Hecho; el short 4 sale igual byte a byte |
| Sonido y mezcla | 2: `sonido_canal.py` (banco de 48 efectos, −14 LUFS) | 0 créditos | Elegir efectos desde la receta, no a mano en `video.py` | Hecho; elección a mano |
| Controles de la pieza (destellos, sonoridad, texto) | 2: programas sueltos, lanzados uno por uno | Sin medir | Una sola «cadena de pieza» como la de la animática: render, sonido, unión, controles y puerta en un comando | Por hacer |
| Cambio tardío de forma o color | 0 | Short 5: el rival pasó a fucsia con la animática cerrada → falló el control de destellos y hubo que recomponer | Colores y elenco cerrados en la orden de tanda antes de la animática | Regla ya en la orden |
| Firmas | 1: cinco oficios leen cada pieza completa | ≈ 1,3 M de tokens en dos rondas (short 5); una v1 rechazada duplica el gasto | **Firmas por molde y por escena nueva**; lo ya firmado lo vigila el control. Límite: el control no ve color ni si se entiende | La puerta **no se ha tocado**: Producción espera que el dueño lo confirme en su conversación |
| Entrega y publicación | 1: reporte por plantilla y entrega escrita en `COORDINACION.md`; publica solo el Manager de redes (regla del 2026-12-05) | Sin medir | Reporte de publicación generado desde `video.py` y la hoja de video | Por hacer |
| Medida de costo | 1: `consumo.md` en prosa | — | Fila por fase en `costos/registro.csv` (S5) | Desde el short 6 |

## 5. Tablero: costo contra objetivo

El objetivo es entrar al Programa de socios lo antes posible; abaratar solo sirve si acerca a ese umbral. Umbrales y
cuentas: `canales/nostalgia-tin-y-tan/plan_programa_de_socios.md` (ojo: según ese plan, los umbrales de entrada suben
el 2027-02-01). En cada cierre de tanda se llena:

| Medida | Línea base (tanda 01) | Tanda 02 | Meta |
|---|---|---|---|
| Videos por semana | 1 a 2 | […] | 3 a 5 |
| Tokens por video | ≥ 1,3 M (solo firmas; resto sin medir) | […] | ≤ 0,5 M de producción + ≈ 0,22 M de paquete |
| Créditos por video | ≈ 3 | […] | ≈ 3 |
| Pasadas de animática | 11 | […] | ≤ 2 con escenas del banco |
| % del video que sale del banco | 0 | […] | Sube en cada tanda |
| Costo por mil vistas calificadas a 7 días | Sin medir | […] | Baja en cada tanda |
| Costo por suscriptor ganado | Sin medir | […] | Baja en cada tanda |
| Avance hacia el umbral (suscriptores y vistas calificadas de Shorts) | En `estadisticas/datos/` (no se sube) | […] | Sube más rápido que el costo |

## 6. Candidatos a sistematizar, en orden (el Motor elige uno por tanda)

1. Molde por receta y banco de escenas (Producción) — **es la mejora de la tanda 02**, junto con las firmas por molde.
2. Común de tanda + hoja de video + `armar_prompt.py` (Generador) — entra en la tanda 02 porque es condición del lote.
3. Biblioteca de objetos y catálogo de entornos con contraste medido (Creador y Producción).
4. `barrido.py` y `puntuar_tema.py` del Motor.
5. Voces por lote con un solo sí.
6. Costo por resultado en `costo_tanda.py` (vistas y suscriptores desde `leer_studio_api.py`).
7. «Cadena de pieza» (Producción, 2026-12-05): render, sonido, unión, controles y puerta en un solo comando.
8. **Voz en ciclo** (pedido del dueño, 2026-12-05: «hay que buscar alternativas para loopear la voz y bajar el costo por
   video sin perder la calidad»): la voz es el único gasto en dinero (≈ 3 créditos por Short). Tres caminos, del más
   barato de probar al más caro: (a) **banco de líneas** — las frases que se repiten en todos los videos se generan una
   vez y se reutilizan; (b) **voces de la tanda en un solo lote** con una cotización y un sí; (c) **otra fuente de voz**
   más barata o local. El Motor investiga (c) y lo entrega como estudio; probarla o instalarla necesita el sí del dueño,
   y ninguna sustituye a la actual sin una comparación a ciegas con el mismo texto.
