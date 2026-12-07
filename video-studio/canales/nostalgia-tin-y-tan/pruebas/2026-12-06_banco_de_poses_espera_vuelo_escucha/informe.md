# Banco de poses: primera tanda de Tin y Tan (espera, vuelo y escucha)

- **Pidió:** el Motor (2026-12-06), tras el diagnóstico del piloto: 56,4 s de 83,9 quedaron casi quietos porque había una
  sola pose de espera por personaje y el vuelo era una pose fija.
- **Qué es:** 12 poses y 4 ciclos escritos como datos en `bancos/pose/` (`espera.json`, `vuelo.json`, `escucha.json`),
  con las claves del esqueleto 2 del motor. Las hojas de esta carpeta se dibujan desde esos mismos datos con
  `herramientas/hoja_de_poses.py`. **0 créditos.**
- **Estado:** «visto en hoja» por el Creador. **No están vistas en movimiento ni dentro del motor, y el dueño no las ha
  aprobado.** No son parte del elenco.
- **Estadísticas:** ninguna del canal dice que estas poses retengan más. La única medida es la del piloto (imagen quieta).

## Qué hay

| Grupo | Poses | Para qué |
|---|---|---|
| Espera | `POS-espera-1` (peso atrás, mano a la cadera) y `POS-espera-2` (peso adelante, mano tras la espalda), cada una con su clave de aire | Dos esperas asimétricas y distintas entre sí; la respiración es el ciclo `CIC-espera-1` y `-2` |
| Vuelo | `POS-vuelo-1` y `-2` (crucero), `-brazada` (acento), `-mira` (levanta la cara a lo que pasa) y `-frena` (llega a una parada) | Que el viaje no sea un dibujo congelado; ciclo `CIC-vuelo` |
| Escucha | `POS-escucha-1`, `-asiente` y `-reacciona` | El que oye también actúa; ciclo `CIC-escucha` |
| Cara | `parpadeo` (ojos cerrados suaves), definida en la herramienta, todavía no en `palitos.py` | Señal de vida en primer plano |

## Lo que se ve en las hojas (cada celda trae la figura a 90 px de alto, el tamaño de teléfono)

- A 90 px las tres familias se distinguen por la silueta. Las dos esperas se distinguen entre sí, pero poco.
- **El parpadeo no se ve a tamaño de teléfono en ninguno de los dos;** en Tin menos, porque el aro del lente manda.
  Sirve solo en primer plano. Con cuerpo entero la vida la da la respiración.
- En vuelo los brazos van largos (`lar` 1,3 a 1,75) para asomar por delante de la cabeza sin cruzar la cara, igual que
  hizo Producción en el relevo del lápiz.

## Límites y defectos

1. La hoja no es el motor: trae su geometría a Python, pero no dibuja `apl`, alarga con `est` sin conservar el área, y
   la bufanda de Tan cuelga hacia abajo en vuelo (en el motor va con muelle).
2. Los ciclos (periodo y amplitud) son números de partida sin ver en movimiento. La respiración sale de 17 a 24 por
   minuto a 30 fotogramas por segundo.
3. `POS-vuelo-1` y `-2` se parecen mucho a las `vuela` y `vuelaB` que Producción ya tenía: lo nuevo son la brazada, la
   mirada y el frenado.
4. Las caras son las ocho que ya existen; calma, suspenso, sorpresa suave y alivio vienen con la tanda de emociones.
5. Tin y Tan comparten las mismas poses. La diferencia de carácter va en la cadencia del ciclo, no en el dibujo.
6. Tokens del paso: sin medir.
