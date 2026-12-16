# TIN-EN-L-002 (océano): estado al pausar, 2026-12-16 11:43

**INCOMPLETO. Sin APROBADO, sin `firmas.md`, sin puerta, sin visto del dueño. No publicar.** Pausa pedida por el dueño.

- **Video vigente:** `06_final/TIN-EN-L-002_v1.mp4`, sha256 (12) `5c16618acb18`, solo en la PC. **Todavía tiene dos saltos de
  pose** de un fotograma (f2187 y f2573). El video corregido NO existe: el armado se cortó y hay que repetirlo.
- **Miniatura:** `06_final/miniatura_C.png`, elegida por el dueño («Sí, esa»). Programa: `codigo/miniatura.py`.
- **Hecho:** arranque sin hoja en blanco; portada de adentro; efectos más altos; línea 7 completa (estaba recortada).
- **Control previo, pasado sobre `5c16618acb18`:** unión sin fallas; −14,2 LUFS, −1,9 dBTP; 16 líneas completas; texto y trajes en
  PASA; un solo cambio brusco de luz (f177, es un corte). Avisos de personajes: los juzgó la revisión.
- **Revisión única, terminada (`revision_unica_v1.md`):** fotografía, edición, continuidad y sonido (solo por medidas) sin nada que
  impida publicar; **animación: CORREGIR** por los dos saltos. Vale para ese sha; al cambiar el archivo hay que confirmarla.

## Por dónde seguir

1. Desde `video-studio/`: `python herramientas/unir_tramos.py metodo/pruebas/salida/oceano_trabajo/oce/union/lista_final.json
   proyectos/2026-12-09_tin_y_tan_how_deep_is_the_ocean/06_final/TIN-EN-L-002_v1.mp4` (unos 4 minutos). El arreglo ya está en la
   lista (`salta: 1` en los tramos 8 y 9). No tocar los `.wav` de `06_final/` mientras corre.
2. Comprobar f2186–2189 y f2572–2575 (`oceano_trabajo/salta.py`, sobre los fotogramas extraídos) y que la mezcla y la voz sigan igual.
3. Que el mismo revisor, u otro que no haya hecho la pieza, confirme solo esos dos puntos sobre el sha nuevo.
4. `firmas.md` (cinco filas al mismo informe, dicho como revisión única autorizada por el dueño), puerta y visto del dueño.

**Gasto hasta ahora:** 0 créditos; unos 116 mil tokens de 120 mil: 60 mil de Producción (estimado) y 55 871 del revisor (medido).
**Material de trabajo, solo en la PC:** `metodo/pruebas/salida/oceano_trabajo/`.

## Retomado y cerrado el 2026-12-16

- Pieza nueva: sha256 `784d6ff11f20`. Los dos saltos ya no están; el audio es idéntico al de la pieza anterior.
- El revisor confirmó los dos puntos y la puerta de presentación dio PASA.
- Video y miniatura C presentados al dueño. **Falta su visto**, viéndolo y oyéndolo. Publicar no está autorizado.
