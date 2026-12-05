// Vista de comprobación de cualquier entorno: no es un video. La usa herramientas/fabrica.py para armar la lámina.
// Fotograma 0: general con Tin y Tan en su marca y el rival al fondo · 1: desde arriba y en diagonal · 2: general, vacío.
export const FICHA = { id: 'vista_entorno', entorno: '(cualquiera)', creado: '2026-12-05' };
export function guion({ P }) {
  const CAMS = [[[0, 2.4, 13.5], [0, 2.1, 0]], [[4.2, 6.6, 12], [0, 1.2, -3]], [[0, 2.4, 13.5], [0, 2.1, 0]]];
  const CAM = { pos: CAMS.map((k, i) => i ? [i / 15, k[0], 'salto'] : [0, k[0]]), mira: CAMS.map((k, i) => i ? [i / 15, k[1], 'salto'] : [0, k[1]]) };
  const fuera = (x, z) => [[0, [x, 0, z]], [2 / 15, [x, -80, z], 'salto']];
  const G = {
    tin: { pos: fuera(1.28, 0), pose: [[0, P.quieto]], mira: [[0, -1]], cara: [[0, 'curiosidad']], escala: [[0, 1]] },
    tan: { pos: fuera(-1.28, 0), pose: [[0, P.quieto]], mira: [[0, 1]], cara: [[0, 'curiosidad']], escala: [[0, 1]] },
    duda: { pos: fuera(0, -2.7), pose: [[0, P.guardia]], mira: [[0, 1]], cara: [[0, 'duda']], escala: [[0, 1.5]] },
  };
  return { FIN: 99, velocidad: () => 2, G, CAM, HECHOS: [], caras: ['duda_0', 'duda_1', 'duda_2', 'duda_3', 'tin_curiosidad', 'tan_curiosidad'] };
}
