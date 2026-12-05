// PRUEBA (2026-12-05), no es un video: el MISMO momento que prueba_pelea_v2.js con el muñeco y el golpe ACTUALES
// (banco de jugadas: J.golpeDeFrente dos veces, poses del esqueleto 1, vuelo como en el short 5). Sirve de comparación.
// Con el banco actual el segundo golpe no puede salir de la recuperación del primero: cada golpe vuelve a la guardia y
// necesita 13 f de anticipación propios, así que el segundo contacto cae más tarde (K2 = K1 + 26).
import { banco } from '../jugadas.js';
import { camaras, c, K1, N, X_TIN, X_RIVAL, Z, ESC_RIVAL } from './prueba_pelea_v2.js';

export const FICHA = { id: 'prueba_pelea_v1', entorno: 'patio_tienda_de_computadoras', paleta: 'b_noche_de_tinta', creado: '2026-12-05', estado: 'prueba' };

export function guion(m) {
  const { P, V, marca, estrella, soltar, personajes } = m, { tin } = personajes;
  const B = banco(m), { G, pos, pose, J } = B, K2 = K1 + 26;
  pos('tin', [0, [X_TIN, 0, Z]]); pose('tin', [0, P.guardia]);
  pos('duda', [0, [X_RIVAL, 0, Z]]); pose('duda', [0, P.guardia]);
  const g1 = J.golpeDeFrente({ pega: 'tin', recibe: 'duda', k: K1, desde: [X_TIN, Z], rival: [X_RIVAL, Z] });
  pose('duda', [K1 + 5, P.recibe], [K1 + 11, P.guardia]);
  J.golpeDeFrente({ pega: 'tin', recibe: 'duda', k: K2, desde: g1.queda, rival: [X_RIVAL, Z] });
  // vuelo como en el short 5: sale del contacto en K + 2, pose «vuela» y cae
  const CA = K2 + 30;
  pos('duda', [K2 + 2, [X_RIVAL + 0.1, 0.1, Z]], [K2 + 14, [X_RIVAL + 2.0, 1.6, Z], 'out'], [CA, [X_RIVAL + 3.6, 0, Z], 'in'], [N, [X_RIVAL + 3.6, 0, Z]]);
  pose('duda', [K2 + 3, P.vuela], [CA - 7, P.vuela], [CA, P.caido], [N, P.caido]);
  pos('tin', [N, B.posEn('tin', K2 + 11)]); pose('tin', [N, P.guardia]);
  for (const [q, mira, cara, esc] of [['tin', 1, 'concentrado', 1], ['duda', -1, 'duda', ESC_RIVAL]]) { G[q].mira.push([0, mira]); G[q].cara.push([0, cara]); G[q].escala.push([0, esc]); G[q].visible.push([0, true]); }
  pos('tan', [0, [0, -80, 0]]); pose('tan', [0, P.quieto]); G.tan.mira.push([0, 1]); G.tan.cara.push([0, 'curiosidad']); G.tan.visible.push([0, false]);
  B.cerrar();
  const golpe = (tam, n) => () => { const p = tin.manoMundo.clone(); p.x += 0.12; estrella(p, tam); soltar('gota', p, V(2.6, 2.2, 0), 2.0, n); };
  const HECHOS = [[K1 - 1, () => marca('golpe')], [K1, golpe(0.5, 4)], [K2 - 1, () => marca('golpe_grave')], [K2, golpe(0.6, 6)],
    [CA, () => { m.onda(X_RIVAL + 3.6, Z, 0.3, 1.6, 0.36); soltar('polvoC', V(X_RIVAL + 3.6, 0.15, Z), V(0, 1.5, 0), 2.6, 8); }]];
  // cámara como en los shorts: un plano fijo por golpe que contiene a los dos, y un general para el vuelo
  const mx = (X_TIN + X_RIVAL) / 2;
  const PLANOS = [
    [0, [[0, c([mx + 0.1, Z], 7.4, { az: -8 })]]],
    [K2 - 14, [[K2 - 14, c([mx + 0.3, Z], 7.4, { az: 8 })]]],
    [K2 + 3, [[K2 + 3, c([mx + 2.2, Z], 10.4, { az: -4, h: 3.4 })]]],
  ];
  window.MEDIDAS = window.MEDIDAS || {}; window.MEDIDAS.planos = PLANOS.map((p, i) => ({ f0: p[0], nombre: 'P' + (i + 1) }));
  const caras = ['duda_0', 'duda_1', 'duda_2', 'duda_3', 'tin_concentrado', 'tan_curiosidad'];
  return { porFotogramas: true, FIN: N, velocidad: () => 1, reloj: () => 1, G, CAM: null, camara: camaras(m, PLANOS), HECHOS, caras, encara: true, pistas: true, borron: 6.5, respira: true, vivo: B.reposoVivo([K1, K2]) };
}
