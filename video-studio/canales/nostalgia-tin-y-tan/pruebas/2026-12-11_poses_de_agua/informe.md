# Poses de agua de Tin y Tan · 2026-12-11

Pedido del Motor para el video del océano: bajo el agua «flotan de pie». Autorizado por el dueño (textual, al Motor: «si», a
«¿Autorizás las 6 poses mínimas de nado, por 70 a 90 mil tokens?»). 0 créditos. Las 3 extra no están autorizadas y no se hicieron.

Banco: `bancos/pose/agua.json`. Lámina: `hoja_agua.jpg` (figura grande ≈ tamaño de pantalla; chica = 90 px de alto de pie).
Dibujadas como las pinta el motor: largo 1, mano cerrada, sin lápiz (ya cayó al agua), sin traje ni halo, proporciones de ficha.

| Id | Cara | Qué es |
|---|---|---|
| `POS-agua-baja-A` | concentrado | Baja de cabeza, cuerpo a ≈ 50° bajo la horizontal, brazos abiertos en cruz |
| `POS-agua-baja-B` | concentrado | Baja de cabeza, brazos barridos atrás, patada. Ciclo con la A |
| `POS-agua-flota` | curiosidad | Flota echado atrás, brazos abiertos, piernas sueltas al frente. Para hablar |
| `POS-agua-flota-senala` | sorpresa_suave | La de flotar con el brazo de delante que señala |
| `POS-agua-sube` | calma | Vertical, cabeza arriba, brazos en V, patada |
| `POS-agua-muro` | suspenso | Una mano en el muro, piernas colgando hacia atrás |

## Límites, dichos de frente

- **Los brazos no van «adelante» de la cabeza en la bajada.** El brazo mide 1,5 R y la cabeza tiene 1 R de radio: con el largo 1
  que usa el motor, un brazo estirado hacia donde bajan queda tapado por la cabeza o le cruza la cara. Por eso la brazada A abre
  en cruz. Cuando el motor lea `lar`, puede hacerse la versión con los brazos por delante.
- **Subir:** por lo mismo los brazos van en V y no rectos hacia arriba.
- **Muro:** la pose agarra con la mano de delante. Con el muro a la izquierda del cuadro, quien se agarra va espejado (mira = -1).
- **Cabeza en la bajada:** queda mirando hacia abajo y adelante (c = -34 y -30). Si Producción la quiere alineada con el cuerpo,
  sube `c`; no hace falta otra pose.
- **Estado: «visto en hoja».** Nadie las vio en movimiento ni pintadas por el motor con t > 90; Producción avisó que la primera
  muestra la mira de cerca.
