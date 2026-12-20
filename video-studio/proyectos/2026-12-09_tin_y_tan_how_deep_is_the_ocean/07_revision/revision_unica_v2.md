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

## Confirmación sobre ebb6d57d0c69

Solo lo que cambió: cámara de edición y encadenado f172 a f181. Sha recalculado, coincide. Miré `hoja_g4_camara.jpg` y seis
fotogramas del mp4 (f585, f650, f1120, f2185, f2370, f2874). **No oí audio ni vi movimiento**: la suavidad de la cámara no está juzgada.

| Oficio | Veredicto | Motivo |
|---|---|---|
| Animación | APROBADO | Mismo dibujo; ninguna pose rota en lo visto |
| Fotografía | CORREGIR | f606 en adelante: el acercamiento a la marca de 200 m deja a Tan fuera de cuadro (f622 a medias; f640 y f650, ausente) |
| Sonido | APROBADO (por medidas) | Misma voz y efectos según el encargo; silencio 0,2 %, el más largo 0,08 s |
| Edición | CORREGIR | Por ese mismo movimiento: la línea 4 es de Tan y en pantalla queda solo Tin; parece que la dice él. El encadenado se entiende |
| Continuidad | APROBADO | Personajes, colores y objetos iguales; en los cortes 1345 y 1890 se pasa de cerca a abierto, cambio claro de plano |

**Bloquea**

- [ ] bloquea: movimiento f606 a f624 (tramo 13). Arreglo en edición, sin créditos: un marco que conserve a los dos y la regla
      (ancho cercano a 1700, centro x cercano a 960; estimado sobre f585) o acercarse a Tan, que habla. Repetir después el
      control de imagen quieta. También arregla el corte 680, donde Tan reaparece de golpe.
      Medible: quien habla, dentro del cuadro durante su línea.

**No bloquea**

- [ ] Cifras de la regla cortadas por la izquierda mientras la cámara se mueve o está cerca (f1080, f1155, f1448, f1508, f2156).
- [ ] f2874: la gorra de Tin queda pegada al borde superior; bajar un poco el marco.

Los subtítulos no tapan caras ni cifras en lo visto. Los otros movimientos se entienden por su encuadre.

**Veredicto general: CAMBIOS** (un solo movimiento).

## Confirmación sobre 4a02e13806ee

Solo el movimiento corregido (f606 a f618). Sha recalculado, coincide. Miré únicamente `hoja_g4_f606.jpg` (f600, f612, f618, f650,
f679, f680). **No oí audio ni vi movimiento.** Que no cambió nada más lo dice el encargo; no lo comprobé.

| Oficio | Veredicto | Motivo |
|---|---|---|
| Animación | APROBADO | Se mantiene; sin motivo en contra |
| Fotografía | APROBADO | Tan, Tin y la marca de 200 m quedan enteros en cuadro en f618, f650 y f679 |
| Sonido | APROBADO (por medidas) | Se mantiene de la versión anterior; no volví a medir |
| Edición | APROBADO | Quien habla (Tan) se ve durante su línea; en el corte 680 ya no reaparece de golpe |
| Continuidad | APROBADO | Se mantiene; mismos personajes y colores a los dos lados del corte |

**Bloquea:** nada. **No bloquea:** Tan queda cerca del borde derecho (f650, f679); siguen abiertas las mejoras anteriores.

**Veredicto general: APROBADO**
