# Partitura emocional — plantilla

> **Qué es:** la curva de emoción y de ritmo del video, tramo por tramo, escrita **antes** de producir. Dice qué se
> comunica en cada tramo, qué emoción se busca, con qué intensidad, si el ritmo acelera o frena, y con qué medida se
> comprueba después. Nace del pedido del dueño (2026-12-06): el ritmo «se acelera y se desacelera» según lo que se
> está contando, y provocar la emoción «debería ser tarea del director».
>
> **Quién hace qué:**
> - **El Motor** entrega en la orden la *curva pedida* (sección 1) con el dato que la respalda.
> - **El director creativo** escribe la partitura (sección 2). En infantil decide la psicóloga.
> - **Animación, edición, sonido y fotografía** firman cada uno su columna antes de producir.
> - **El analista** llena la sección 4 con lo que se midió en la pieza terminada.
>
> **Dónde vive:** `02_prompt/partitura_emocional.md` y su copia para programas `02_prompt/partitura.json`.
> **Reemplaza a `perfil_emocional.md`** (decisión del dueño, 2026-12-07; la regla anterior era del 2026-11-23). El
> perfil decía qué emoción por *elemento*; la partitura dice qué emoción por *tramo de tiempo*, que es lo que el
> espectador vive, y lleva en sus columnas lo que el perfil pedía (color, efectos, velocidad, voz, música, texto,
> cierre). El título se justifica en la ficha de publicación. Mientras `validar_prompt.py` no se cambie (es del
> Generador de prompts) seguirá avisando del perfil: ese aviso ya no bloquea.
>
> **De dónde salen sus reglas:** `manual/15_manual_de_emociones.md` (ficha por emoción), `manual/16_bancos_de_emocion.md`
> (entradas de voz, música, efectos y gesto que se citan aquí), `manual/17_capacitacion_por_oficio.md` y los estudios
> del 2026-12-06. **Todo umbral de esta plantilla es hipótesis del equipo hasta que se mida en un video.**

## 0. Datos del video

| Campo | Valor |
|---|---|
| Código y título de trabajo | |
| Formato y duración | (largo 16:9, Short 9:16, infantil, anuncio) |
| Público y países | |
| Objetivo comercial y su métrica | |
| Estadísticas y estudio en que se basa la curva | (cifra, fecha, fuente; sin esto no se llena) |

## 1. La curva pedida (viene de la orden del Motor)

| Qué | Valor de la orden | De dónde sale |
|---|---|---|
| Pregunta abierta del video (una sola; se contesta al final) | | |
| Qué está en juego entre los personajes | | |
| Emoción del remate y su equivalencia más personal | | |
| Número de caídas y subidas («loops»): | | hipótesis de arranque: dos en 60–90 s |
| Golpes de imagen por 10 s: mediana, ráfaga y ventanas sin golpe | | arranque: mediana ≥ 3, ráfaga ≥ 12, la mitad o menos de las ventanas sin golpe (`estudios/2026-12-07_medida_de_las_referencias.md`) |
| Segundos por tramo: mínimo y máximo | | medida de las referencias |
| Topes: racha de imagen quieta, sonido callado, silencio de voz y personajes congelados | | arranque: racha quieta ≤ 4 s; sonido callado ≤ 5 % y ≤ 1,5 s seguidos; voz y personajes congelados, sin número todavía |
| Tamaño del sujeto por tipo de tramo (alto del personaje ÷ alto del cuadro) | | arranque: acción 35–45 %, emoción ≥ 50 %, abierto solo para escala, tres tamaños o más por video; en el piloto fue 14 % siempre |
| Emociones que NO se usan en este video | | formato, público, línea editorial |

## 2. La partitura

Una fila por tramo. Un tramo termina cuando cambia lo que se comunica, quién va ganando o la emoción.

| # | Tramo (s o fotogramas) | Qué se comunica | Paso de la historia | Emoción (id E..) | Int. 1–5 | Ritmo | Golpes/10 s | Voz: qué dice · entrada del banco | Música · efectos · silencio (entradas del banco) | Gesto y pose (entrada del banco) | Imagen: plano, color, cámara | Medida que lo comprueba |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | | | Gancho | | | | | | | | | |
| 2 | | | | | | | | | | | | |
| … | | | | | | | | | | | | |
| n | | | Cierre | | | | | | | | | |

**Cómo se llena cada columna**

- **Qué se comunica:** una frase. Si no se puede decir en una frase, son dos tramos.
- **Paso de la historia:** gancho · qué está en juego · por eso… · giro · pago · cierre. La cadena es causal («por
  eso»), no una lista («y después»).
- **Emoción:** una sola por tramo, con su identificador del manual 15. Si hay dos, manda la que debe sentir el
  espectador, no el personaje.
- **Intensidad:** 1 calma · 2 atención · 3 interés activo · 4 excitación · 5 pico.
- **Ritmo:** acelera · sostiene · frena · frena casi a cero · instantáneo. Regla resumen: **se acelera cuando el
  espectador ya entendió y solo falta sentir; se frena cuando tiene que entender, anticipar o asimilar.**
- **Voz:** el texto exacto o su idea, quién lo dice y la entrada del banco de voz (`VOZ-…`). Ningún tramo queda sin
  línea de voz salvo un silencio escrito a propósito, con su duración. Cada línea lleva además su **estilo de voz en
  inglés, de dos a cuatro palabras** (por ejemplo «curious, leaning in»): es lo que lee el servicio de voz, que
  recibe el guion entero en un solo pedido (decisión del dueño, 2026-12-08). En `partitura.json` va en
  `voz.estilo`. Cada línea dura 2 s o más de voz, para que se pueda medir.
- **Imagen:** incluye el **tamaño del sujeto** (alto del personaje ÷ alto del cuadro). Un tramo cuya emoción se
  actúa con el cuerpo no va en plano abierto: a 14 % del alto, como en el piloto, el gesto no se ve en un teléfono.
- **Dato palpable:** si el tramo trae una cifra, la voz dice la equivalencia (segunda persona, referente que todos
  llevan encima). **En pantalla se escribe como mucho una cifra por video** (la protagonista; `PARAMETROS.md` del
  canal, A15, donde rija); las demás cifras exactas, con su supuesto, van en la descripción. La cuenta y la fuente
  están en la hoja de hechos.
- **Medida que lo comprueba:** una de producción (se mide en la pieza: golpes por 10 s, silencio, contraste de voz
  entre líneas, porcentaje del cuadro en movimiento) y una de público (retención del tramo, se quedó a mirar,
  compartidos). Las medidas de producción son las M1–M14 del estudio de palancas y las de `medir_voz.py`.

## 3. Reglas de la curva (se revisan antes de firmar)

Todas son **hipótesis del equipo** (origen: estudio del oficio, sección 10; psicología del nicho, sección 7).

| # | Regla | Cumple |
|---|---|---|
| 1 | La pregunta abierta aparece en los primeros 5 s y es la misma que promete el título | |
| 2 | Una sola emoción por tramo | |
| 3 | La intensidad no repite el mismo valor más de dos tramos seguidos | |
| 4 | Todo 5 va precedido de un tramo que frena y seguido de uno de intensidad 3 o menos | |
| 5 | Como máximo dos tramos en 5 | |
| 6 | El último tramo no baja de 3 y deja una pregunta nueva | |
| 7 | Ninguna cifra sin su equivalencia en la misma frase | |
| 8 | Quien va ganando cambia al menos una vez por «loop» | |
| 9 | Entre un tramo y el siguiente cambia al menos una cosa de la voz (rango, intensidad, registro o velocidad) según el banco | |
| 10 | Ningún silencio de voz ni imagen quieta pasa del tope de la orden, salvo los escritos a propósito | |
| 11 | En infantil: solo emociones permitidas por `infantil/guia_1_a_3.md`; firma la psicóloga | |

**Lectura de la curva** (una línea): intensidades en orden, número de loops, total de golpes.

## 4. Lo que salió (lo llena el analista con la pieza terminada)

| # | Tramo | Int. pedida | Golpes/10 s pedidos → medidos | Silencio de voz más largo | Contraste de voz con el tramo anterior | % del cuadro en movimiento | Cumple | Retención del tramo (a 48 h y a 7 días; solo en local) |
|---|---|---|---|---|---|---|---|---|
| 1 | | | | | | | | |

Las cifras de Studio se quedan en `estadisticas/datos/` (local); aquí va solo «sube / plana / cae».

## 5. Firmas contra la partitura

| Oficio | Firma su columna | Fecha | Reserva |
|---|---|---|---|
| Director creativo (autor) | toda | | |
| Animación | gesto, golpes, ritmo | | |
| Edición | tramos, ritmo, cortes | | |
| Sonido | voz, música, efectos, silencio | | |
| Fotografía | imagen | | |
| Psicóloga (solo infantil) | emociones permitidas | | |

## 6. Copia para programas: `partitura.json`

Misma información, forma fija, para que un programa la cruce con la receta y con las medidas.

```json
{
  "codigo": "TIN-EN-L-000",
  "version": 1,
  "fps": 30,
  "pregunta_abierta": "…",
  "topes": {"silencio_voz_s": null, "imagen_quieta_s": null, "personajes_congelados_s": null, "golpes_10s_rafaga": null, "golpes_10s_respiro": null},
  "tramos": [
    {
      "n": 1,
      "fotogramas": [0, 120],
      "comunica": "…",
      "paso": "gancho",
      "emocion": "E00",
      "intensidad": 3,
      "ritmo": "acelera",
      "golpes_10s": 3,
      "voz": {"quien": "tin", "texto": "…", "estilo": "curious, leaning in", "banco": "VOZ-E00-3"},
      "sonido": {"musica": "MUS-E00-3", "efectos": ["SFX-…"], "silencio_s": 0},
      "gesto": ["GES-tin-E00-3"],
      "sujeto_alto_pct": null,
      "dato": {"cifra": null, "equivalencia": null},
      "medida": {"produccion": "M4", "publico": "retencion_tramo"}
    }
  ]
}
```

**`voz` por tramo:** un objeto cuando el tramo trae una sola línea, o una **lista de objetos** (en el orden en que se
dicen) cuando trae varias; cada uno con `quien`, `texto` y `estilo`. `herramientas/voz_gemini.py` acepta las dos formas.

**Programas que la leen:** `herramientas/validar_prompt.py` exige la partitura llena y, desde el 2026-12-08, revisa
`voz.estilo` por línea, líneas demasiado cortas, tramo sin voz ni silencio escrito y cifra sin equivalencia (no las
reglas de la curva);
`herramientas/partitura_medida.py` llena la sección 4 con la pieza terminada y, con `--pieza`, la mide como a una
referencia (`medir_referencia.py`). **Pendiente:** ningún programa revisa todavía las reglas de la sección 3; se
revisan a mano y eso se dice en la firma.

## 7. Ejemplo llenado

Hay uno de 60 s en `estudios/2026-12-06_oficio_de_la_emocion_animacion_y_accion.md`, sección 10, y la curva de 80 s
con dos loops en `estudios/2026-12-06_psicologia_del_nicho.md`, sección 4.1.
