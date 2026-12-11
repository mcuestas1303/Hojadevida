# Orden al Generador de prompts — el paquete que recibe Producción · v0.1 · 2026-12-10

> **Estado: BORRADOR. Espera el visto del dueño.** No se le ha enviado al Generador ni a Producción. Nada de lo que
> dice aquí rige hasta que el dueño lo apruebe.

## 1. De dónde sale

Dueño, textual (2026-12-10): «Esos dos cambios y además que el generador de prompts le envíe a audiovisual solo lo que
le sirve para producir. Hacé ese cambio y me pasás el documento, quiero revisarlo antes».

El Motor le preguntó a Producción qué usa de verdad del paquete de TIN-EN-L-002. Respuesta de Producción (informe suyo,
de memoria): de doce archivos abre siempre dos, consulta cuatro y no abre seis. Y hay cuatro cosas que necesita y hoy
tiene que deducir.

| Archivo | Uso real de Producción |
|---|---|
| `receta.json` | Siempre: de ahí sale casi todo |
| `voz_en.txt` | Siempre, al pedir y revisar la voz |
| `prompt.md` | A veces, para la acción y la cámara de una toma |
| `partitura.json` | A veces, solo el paso del círculo de cada tramo |
| `direccion.md` | A veces, para el color y al firmar |
| `licencias.md` | Una vez, al cerrar |
| `ficha_tecnica.md` | Solo al final, para puntuar |
| `subtitulos_es.txt`, `partitura_emocional.md`, `00_brief.md`, `publicacion.md`, `costos.md` | No los abre |

## 2. Qué cambia (tres cambios)

### Cambio 1 — La receta trae lo que hoy Producción deduce

`receta.json` suma cuatro datos:

1. **Pausas:** cuánto silencio hay antes y después de cada línea de voz y dentro de cada tramo, en fotogramas. Hoy
   Producción lo saca restando.
2. **Poses:** para cada gesto pedido, qué pose o verbo del banco lo hace; si no existe, dice «no existe: pedir». Para
   eso el Generador lee la hoja corta de Producción (`motor_de_accion/metodo/guion_por_acciones_hoja_corta.md`); no
   inventa nombres de poses.
3. **Cambios de versión:** en cada versión nueva, la lista de tramos y líneas que cambiaron respecto de la anterior.
   Hoy va en un mensaje.
4. **Posiciones:** dónde está cada personaje y cada objeto que importa (en el océano, el lápiz) al empezar y al
   terminar cada tramo: izquierda o derecha, de pie o sentado, más arriba o más abajo que quién. Hoy se deduce de la
   prosa.

Además pasan a la receta dos cosas que hoy obligan a abrir otros archivos: **la etapa del círculo de cada tramo** (con
su nombre original) y **la cámara de cada tramo**.

### Cambio 2 — La prosa se genera sola

`prompt.md`, `partitura_emocional.md` y `subtitulos_es.txt` dejan de escribirse aparte: un programa del Generador los
arma a partir de `receta.json` y `partitura.json`. Así no pueden decir cosas distintas y cada corrección se hace en un
solo lugar. `validar_prompt.py` comprueba que coincidan; si alguien toca la prosa a mano, falla.

Lo único que se sigue escribiendo a mano es lo que no es dato: la idea en una línea, el estilo global y el «qué
representa aquí» de cada etapa del círculo.

### Cambio 3 — A Producción se le entrega solo lo que sirve para producir

El paquete queda partido en dos. Todo sigue en la carpeta del proyecto; lo que cambia es qué se le entrega a quién.

| Parte | Archivos | Para quién |
|---|---|---|
| **Entrega a Producción** | `receta.json` (ampliada), `voz_en.txt`, `direccion.md` (color con su porqué) | Producción. Es lo único que el Generador le anuncia y lo único que Producción tiene que leer |
| **Lectura del dueño y del Motor** | `prompt.md`, `partitura_emocional.md` (generados) | El dueño revisa; el Motor cierra el texto |
| **Control y cierre** | `partitura.json`, `subtitulos_es.txt`, `ficha_tecnica.md`, `licencias.md`, `costos.md` | Los controles automáticos y la puntuación final |
| **Otros oficios** | `publicacion.md`, `00_brief.md` | Manager de redes; registro del porqué |

El aviso del Generador a Producción nombra solo los tres archivos de la entrega, el commit y los tramos que cambiaron.
Si Producción necesita abrir algo fuera de la entrega para poder producir, lo dice: eso significa que a la receta le
falta un dato, y se le suma.

## 3. Qué no cambia

- Ningún archivo se elimina. La partitura emocional, la ficha técnica, el brief y el reporte de publicación siguen
  siendo obligatorios como hasta hoy.
- El ciclo del texto: «en revisión» → el Motor cierra → «texto final» → recién entonces se pide la voz.
- Las etapas del círculo con su nombre original y la regla del paso 8.
- Quién hace qué: el Generador no produce ni presenta piezas; Producción no escribe texto.

## 4. Desde cuándo y cuánto cuesta

- **Desde la próxima pieza.** TIN-EN-L-002 no se rehace: ya tiene texto final y acciones.
- **Costo:** trabajo del Generador sobre su programa, una sola vez, sin ayudantes y a 0 USD. No hay cifra medida
  todavía; el Generador la estima antes de empezar y la informa.
- **Medida de que sirvió:** en la pieza siguiente, Producción anota cuántas veces abrió un archivo fuera de la entrega
  y cuántas cosas tuvo que deducir. Meta: cero y cero. Se compara además el costo en tokens de escribir las acciones
  contra el de TIN-EN-L-002 (≈ 196 mil).

## 5. Lo que el dueño tiene que decidir

1. **Si aprueba esta orden**, tal cual o con cambios.
2. **Dónde vive el programa del Generador.** Hoy está en una carpeta temporal de su conversación, fuera del
   repositorio; si se pierde, se pierde este cambio. El Motor recomienda guardarlo en `video-studio/herramientas/`.
   Es un sí aparte.

## 6. Dudas del Motor

- Producción dijo que consulta `prompt.md` «cuando la receta no alcanza». Con posiciones y cámara en la receta no
  debería hacer falta, pero no está probado: se sabrá en la pieza siguiente.
- La lista de uso es lo que Producción recuerda, no una medición de qué archivos abrió.
