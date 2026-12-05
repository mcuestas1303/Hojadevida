# Solicitud de cambio: Tin y Tan sobre escenarios reales (2026-12-05)

- **Pidió:** el dueño, por Instagram a Keter, al reenviar el reel de sam.john.creates `Df2LedmCsjm`. Textual: «Mas
  opciones de edición y estilos de video combina el cartón de tin tan con escenarios reales».
- **Estado:** abierta. Las figuras sin fondo ya salen (ver abajo); falta la toma real y la prueba de mezcla. Revisión de la referencia:
  `canales/nostalgia-tin-y-tan/pruebas/2026-12-05_revision_reels_de_estilos/informe.md`.
- **Costo:** 0 créditos si se compone por código sobre una foto o un clip real. Con un generador de video, se cotiza antes.

## Qué cambia

Hasta hoy Tin y Tan viven en fondos dibujados. Aquí la figura dibujada va encima de una imagen real, a escala y con su
sombra en el piso (modelo: clips 16 y 17 del reel).

## Qué no cambia

El diseño oficial (`herramientas/palitos.py` 1.4), los rasgos y los colores de Tin y Tan, la firma del lápiz bumerán y
los subtítulos quemados.

## Qué toca de lo ya definido

| Qué | Efecto | Quién |
|---|---|---|
| `herramientas/palitos_variantes.py` | Exportar cada pose con fondo transparente, por capas (cabeza, cuerpo, accesorios) y con la sombra del piso aparte | Creador de personajes, 0 créditos |
| Toma real | No hay ninguna. Clip del dueño o material con licencia libre, anotado en `licencias.md` | Dueño o Producción |
| Mezcla (escala, sombra según el sol, que pasen detrás de un objeto) | Prueba de 5 a 10 s | Producción |
| `metodo/1_generador_de_prompts.md` y `ESTILOS_DE_DIBUJO.md` | «Sobre escenario real» pasa a ser una opción más del catálogo; cuándo se usa lo decide el Generador con las estadísticas | Generador de prompts |
| `manual/14_efectos_y_emocion.md` | No dice nada de mezclar dibujo con imagen real; hay que fundamentarlo antes de usarlo en un video | Director creativo |
| Formato | El reel es 16:9; los shorts del canal son 9:16 | Producción |

## Dudas

1. «Cartón»: se leyó como la caricatura de Tin y Tan. Si el dueño quiso decir figuras de cartón recortado, la figura
   lleva borde de recorte (ya existe: collage y papel recortado).
2. No hay estadística del canal que diga que esto retiene más. Entra como hipótesis, con su métrica y revisión cada 5 videos.

## Figuras sin fondo, por capas y con sombra aparte (2026-12-05)

El dueño, textual: «Sí, prepáralas». Hecho en `herramientas/palitos_variantes.py --recortes` (papel y collage, 21 poses por
estilo, 0 créditos). Qué escribe, cómo se usa y sus límites:
`canales/nostalgia-tin-y-tan/pruebas/2026-12-05_recortes_para_escenarios_reales/informe.md`. Revisado solo sobre fondos
lisos; sobre una toma real no se ha probado.
