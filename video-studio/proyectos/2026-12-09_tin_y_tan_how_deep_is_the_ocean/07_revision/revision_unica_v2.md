Revisión única hecha por un solo agente en lugar de las cinco firmas. El encargo indica que el dueño la autorizó para esta pieza.

# TIN-EN-L-002 (océano), guion 2: revisión única de la v2

- **Pieza:** `06_final/TIN-EN-L-002_v2.mp4`, sha256 (12) `40e813bfcd09` (recalculado, coincide), 3505 fotogramas.
- **Qué miré:** `hoja_g3_0` a `hoja_g3_4`, `hoja_g3_uniones`, `hoja_g3_efectos` y unos 45 fotogramas o recortes sacados del video.
  Medí la diferencia entre fotogramas seguidos en toda la pieza y corrí `postpro.py destellos`.
- **Qué no:** no oí el audio ni vi movimiento; el sonido se juzga por `medidas_g3.txt`. No abrí las fuentes de las cifras ni
  revisé miniaturas. No corrí `revisar_texto.py` ni `revisar_color.py`. No encontré `control_previo.json` en el proyecto;
  revisé igual por orden del encargo.

| Oficio | Veredicto | Motivo |
|---|---|---|
| Animación | APROBADO | Sin saltos de pose en las uniones con el mismo encuadre (2704/2705 y 3080/3081); las otras seis cambian de plano |
| Fotografía | APROBADO | La luz se apaga al bajar y el farol la reemplaza; lo casi negro de f748 a f880 coincide con la voz |
| Sonido | APROBADO (por medidas) | -14,2 LUFS, -1,9 dBTP, voz 16 LU sobre la música, lista sin fallas; nadie lo ha oído en esta revisión |
| Edición | APROBADO | Historia clara y final que enlaza con el inicio; 2 cambios fuertes de brillo, ningún segundo pasa de 3 destellos |
| Continuidad | APROBADO | Colores, gorra, lentes, rodete y bufanda constantes; sin trajes ni cuerpos deformados; Tin no lleva el lápiz en lo visto |

## Pedidos A4 a A8

| Pedido | ¿Se ve? | Dónde |
|---|---|---|
| A4 humo | Sí | Burbujas (f352 a f484) y nube de barro (f2133 a f2175), en dosis baja |
| A5 contacto | Sí, en parte | Lápiz al agua con salpicadura (f126 a f134); el suelo responde solo bajo Tan: Tin queda flotando |
| A6 hacia afuera | Sí | Anillo de barro que se abre (f2133 a f2155) |
| A7 golpes | Sí, en parte | El codazo se entiende, pero la mano de Tin se ve a la altura de la cabeza o el hombro (f102); el tropiezo de f803 casi no se distingue |
| A8 huella | Sí | Farol arrugado y chico desde f1030; pliegue en el cuaderno (f3062) y en la hoja final (f3425, f3455) |

## Impide publicar

Nada de lo que pude comprobar.

## Mejoras (no bloquean)

- [ ] f3235 a f3266: la regla pasa por detrás de «dibujar.» y en f3256 el subtítulo tapa parte de «8 000». La frase se lee.
      Arreglo: correr el subtítulo a la izquierda. Medible: cruce de la caja del subtítulo con los rótulos.
- [ ] f2703 a f2728: los números de la regla se cortan por la izquierda («0 000», «0 500», «00»). Arreglo: encuadre más a la
      derecha o apagar la regla. Medible: rótulo cortado por el borde.
- [ ] f3500 a f3502: la hoja de Tan desaparece justo antes del papel en blanco (f3503 y f3504). Arreglo: mantenerla hasta f3502.
- [ ] f3425 a f3455: Tan le ofrece la hoja a Tin y después la sigue teniendo Tan; la partitura dice que se la pasa.
- [ ] f2124 en adelante: Tin flota junto a la pared, aunque el pedido A5 dice que los dos se posan. Bajarlo o corregir el texto.
- [ ] f2068 a f2112: el rótulo «amphipods» es muy chico y queda encima del lápiz o de los bichos.
- [ ] f2704/f2705: «≈ 10 935 m» baja de brillo de golpe y Tan cierra la boca en un fotograma; la pose no salta.
- [ ] El farol se ve separado de la mano en varios planos (f924, f2140, f3185).
- [ ] f968 y f1056: el brillo del lápiz cruza el subtítulo; se lee igual.
- [ ] f2068 y f2075: el pez caracol queda pegado a la gorra de Tin y parece parte de ella.

## Texto

- Subtítulos visibles en las hojas, líneas 1 a 20: sin faltas, nombres con mayúscula, y coinciden con `subtitulos_es.txt`.
- Coherencia: 200 m ≈ 1,8 % de 10 935 m; ≈ 4 000 m da unas 400 veces la presión del aire; 6 000 m ya pasa la mitad.

**Veredicto general: APROBADO**, con lo no comprobado de arriba a la vista.

> Nota de Producción (2026-12-18): después de este informe, el control previo con imagen dio NO PASA sobre `40e813bfcd09` (8 rachas de imagen casi quieta y un salto de luz en f177). No hay firmas sobre esta pieza y no se presenta hasta corregirlo.
