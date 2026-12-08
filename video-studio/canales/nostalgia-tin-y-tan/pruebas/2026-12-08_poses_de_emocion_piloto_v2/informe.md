# Poses de emoción, rival, moneda y caminante del piloto v2 (`TIN-EN-L-001`)

- **Pidió:** el Motor (orden v2, sección 6, fila 3) con la lista de la partitura de Producción. 2026-12-08.
- **Costo:** 0 créditos. Dibujo por código: 20 s las hojas de poses, 18 s los dibujos del cuaderno.
- **Estado:** todo es **visto en hoja** por el Creador. Nada visto en movimiento ni dentro del motor. Las hojas no las
  ha visto el dueño; las poses amplían un diseño que él aprobó y entran al elenco cuando las vea en movimiento.
- **Estadísticas:** ninguna del canal dice qué pose funciona. Salen de `manual/16`, sección D.4, que es hipótesis del equipo.

## Qué hay

| Qué pide la partitura | Entrada | Dónde | Hoja |
|---|---|---|---|
| Tramo 1 · pregunta con la mano abierta | `GES-tan-E09-3` (y `GES-tin-E09-3`) | `bancos/pose/emociones.json` | `hoja_e09_e02.jpg` |
| Tramos 2 y 9 · rebote y torso hacia el objeto | `POS-E02-carga`, `GES-tin-E02-4`, `GES-tin-E02-4b` | igual | `hoja_e09_e02.jpg` |
| Tramos 4 y 8 · puño arriba sostenido | `POS-E08-carga`, `GES-tan-E08-4`, `GES-tin-E08-4` | igual | `hoja_e08_e04.jpg` |
| Tramo 5 · salto atrás | `POS-E04-aire`, `GES-tin-E04-4` | igual | `hoja_e08_e04.jpg` |
| Tramo 7 · traza a puntos en vuelo | `GES-tin-E14-2`, `GES-tin-E14-2-levanta` | igual | `hoja_e14_vuelo.jpg` |
| Tramo 10 · la moneda en la mano | `GES-tan-E10-3`, `GES-tan-E10-3b` | igual | `hoja_remate_cuaderno.jpg` |
| Tramo 11 · asombro | `GES-tin-E05-5`, `GES-tan-E05-5` | igual | `hoja_remate_cuaderno.jpg` |
| Tramo 12 · hombro con hombro | `GES-tin-E31-3`, `GES-tan-E31-3` | igual | `hoja_remate_cuaderno.jpg` |
| Tramo 13 · lanzamiento del lápiz en plano abierto | `POS-lanza-abierto-carga`, `-suelta`, `POS-sigue-lapiz` | `bancos/pose/lanzamiento.json` | `hoja_remate_cuaderno.jpg` |
| Tramo 3 · el rival empuja a Tin en vuelo | `POS-rival-empuja-vuelo-carga`, `POS-rival-empuja-vuelo`, `POS-recibe-empuje-vuelo` | `bancos/pose/rival.json` | `hoja_rival.jpg`, `hoja_e14_vuelo.jpg` |
| Escalones del rival y cómo cambia | `ESC-rival-base` 1,25 · `-crecido` 1,4 · `-tope` 1,5 · `-pequeno` 0,35; `POS-rival-encogido` | `bancos/pose/rival_escalones.json`, `rival.json` | `hoja_rival_escalones.jpg` |
| La moneda dibujada | `moneda.png` | `entornos_dibujados/espacio/` | `hoja_moneda_y_caminante.jpg` |
| La figura que camina | `caminante_1.png` a `caminante_4.png` | `entornos_dibujados/espacio/` | `hoja_moneda_y_caminante.jpg` |

E10 del tramo 3 (vuelo) usa lo que ya había en `vuelo.json`; no hizo falta pose nueva.

## Lo que se corrigió al verlas

Tres poses tenían el brazo alzado cruzando la cara (entusiasmo, triunfo y la carga del lanzamiento). El brazo ahora
sube en diagonal hacia delante y más largo (`lar` 1,5), como en las poses de vuelo de la tanda anterior: en un muñeco
de cabeza grande, «arriba» se lee mejor como «arriba y adelante».

## Lo que no quedó bien o no se sabe

1. **En `GES-tin-E02-4` el lápiz de Tin roza la visera.** Para Tin conviene la variante `4b`, que deja el lápiz abajo.
2. **El triunfo de Tin** sube el brazo de atrás, que pasa por detrás de la cabeza: el puño asoma, pero se ve menos que el de Tan.
3. **Las poses de vuelo** salen en la hoja con la cabeza derecha; en el motor la cabeza gira con el torso.
4. **La cabeza del rival en las hojas es de referencia** (una madeja hecha aquí); la oficial es la del motor. Sus poses
   de vuelo no se han visto con su cabeza real, que es más grande y puede tapar las manos que empujan.
5. **Tres caras nuevas** (`sorpresa_suave`, `suspenso`, `calma`) que el motor no tiene; hasta entonces van sus
   sustitutas (ver `bancos/pose/FORMATO.md`). A 18 % del alto la cara no distingue asombro de sorpresa: lo dice el cuerpo.
6. **La moneda en la mano** mide ≈ 0,62 R: a 18 % del alto es una mancha clara de unos 10 px. Se lee como moneda en el
   plano de emoción (52 %), no en el abierto.
7. **El caminante** es simétrico: las claves 1 y 3 se ven iguales, así que en la práctica son dos claves. Su marcha no
   está probada en movimiento.
8. **El trazo de cuaderno de la hoja es una imitación** del del motor (línea al 82 % y una pasada clara corrida); sirve
   para ver que las poses no se empastan, no para juzgar la técnica.
9. Los tiempos de `secuencia` y los tamaños intermedios del rival son norma de partida.

## Hoja de las tres caras nuevas (para que la vea el dueño)

`hoja_caras_nuevas.jpg`: cada cara nueva al lado de la que ya existe y la sustituye mientras tanto, en Tin y en Tan,
grande y a tamaño de teléfono. Lo que se ve: a tamaño de teléfono `sorpresa_suave` sí se distingue de `sorpresa` (boca
cerrada en vez de «o»); `suspenso` y `calma` casi no se distinguen de sus sustitutas a ese tamaño, sí en primer plano.
No entran a `palitos.py` ni al motor hasta que el dueño las vea; se le muestran en Producción.

## Medida de Producción en el guion v2 y lo que cambió en el banco (2026-12-08)

Producción midió las poses dentro del guion (`motor_de_accion/guiones/tin_en_l_001_v2.js`), en seco y en 60 fotogramas
sueltos; **no en movimiento**. Lo que no alcanzó lo retocó en el guion y el Creador lo pasó al banco tal cual:

| Entrada | Qué cambió | Por qué |
|---|---|---|
| `GES-tin-E31-3`, `GES-tan-E31-3` | Brazos `aB [-50, -20]`, `aF [34, 30]` | Pegados al cuerpo no se leían las manos |
| `GES-tin-E05-5`, `GES-tan-E05-5` | Brazos `aB [-55, -25]`, `aF [30, 30]` | Los brazos flojos se perdían contra el cuerpo |
| `GES-tin-E14-2` y `-levanta` | Brazo del lápiz `aF [40, 58]` y `[26, 66]` | La mano del lápiz tapaba la cara |
| `POS-vuelo-1-lapiz` (nueva, solo Tin) | `POS-vuelo-1` con `aF [40, 62]` | El lápiz cruzaba la cara; `POS-vuelo-1` queda igual para Tan |
| `POS-rival-empuja-vuelo` | Largo de brazos 2,3 | La cabeza del rival tapaba a Tin; con 1,4 las manos no llegaban |
| `POS-lanza-abierto-suelta` | Mano libre `aB [40, 60]`; cara `calma` | En el latigazo se perdían las dos manos; el motor no tiene «feliz» |

Hojas redibujadas: `hoja_remate_cuaderno.jpg`, `hoja_e14_vuelo.jpg` (la última miniatura sale cortada en el borde) y
`hoja_rival.jpg`. Otras medidas de Producción: el rival crecido da 1,51 veces a Tin; `control_de_personajes.py` PASA.

**Límite medido de las caras:** `suspenso` y `sorpresa_suave` se distinguen con la cabeza a ≈ 90 px de radio y **no** a
≈ 35 px, que es el tamaño del tramo 7, donde se usa `suspenso`. A ese tamaño la emoción la lleva la pose, no la cara.
No se cambió el dibujo de las caras: son las que aprobó el dueño.

## Tramo 7 erguidos y triunfo retocado (2026-12-08, pedido de Producción)

El director creativo decidió cuerpos erguidos de f1300 a f1440: tendidos se lee «siguen viajando» y, con la cabeza a
≈ 35 px, lo que distingue el freno es pasar de horizontal a vertical. Hoja: `hoja_tramo7_erguidos.jpg`, dibujada **como
las dibuja hoy el motor** (largo de brazo 1, mano cerrada), con miniatura al tamaño del tramo.

| Entrada | Qué es | Límite |
|---|---|---|
| `GES-tin-E14-2-erguido` | Tin de pie en el aire, brazo del lápiz al frente a la altura del hombro, el otro pegado | Ninguno visto en hoja |
| `GES-tin-E14-2-erguido-levanta` | El lápiz en alto y se queda | **No llega a los 45° pedidos:** con largo 1 el brazo cruza la cara. Sube ≈ 20° y el lápiz queda de punta hacia arriba. En miniatura la diferencia con la anterior es pequeña |
| `GES-tan-E14-2-erguida` | Tan de pie mirando al rival, brazos abajo separados 15° | La bufanda a plomo la pone el guion, no la pose |
| `GES-tan-E08-4`, `GES-tin-E08-4` | Brazo del puño a `[128, 128]` | Antes, con largo 1, el puño quedaba pegado al borde de la cara |

Sin tocar: `GES-tin-E02-4` cruza la cara con el lápiz a largo 1 (el guion usa la `4b`, que no la cruza).
Nada de esto está visto en movimiento.
