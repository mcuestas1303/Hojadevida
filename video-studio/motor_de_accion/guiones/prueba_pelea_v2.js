// PRUEBA (2026-12-05), no es un video: dos jugadas encadenadas con el esqueleto 2. Orden del Motor de contenido.
// Jab al cuerpo → gancho ascendente que sale de la recuperación del jab (Tin no vuelve a la guardia entre los dos).
// El rival se dobla por donde le pegan, sale despedido, gira en el aire, rebota y derrapa. Tiempos: tabla del estudio de
// referencias (estudios/2026-11-26_referencias_de_pelea_estudio_de_keter.md, sección 3), a 30 f/s y dibujos sostenidos 2 f.
// Sin voz, sin firma, sin datos. El mismo momento con el golpe actual: guiones/prueba_pelea_v1.js.
import { pose2 } from '../esqueleto2.js';

export const FICHA = { id: 'prueba_pelea_v2', entorno: 'patio_tienda_de_computadoras', paleta: 'b_noche_de_tinta', creado: '2026-12-05', estado: 'prueba' };
export const K1 = 34, K2 = 52, N = 128, X_TIN = -3.0, X_RIVAL = -1.6, Z = -1.0, ESC_RIVAL = 1.3;

export function camaras(m, PLANOS) {                       // misma fórmula de cámara que los shorts (c: punto del suelo, distancia, altura, diagonal)
  return (f, cam) => {
    let p = PLANOS[0]; for (const q of PLANOS) if (f >= q[0]) p = q;
    const v = m.pista(p[1], f), a = v.az * Math.PI / 180, foco = (m.H / 2) / Math.tan(v.fov * Math.PI / 360);
    if (Math.abs(cam.fov - v.fov) > 1e-6) { cam.fov = v.fov; cam.updateProjectionMatrix(); }
    const baja = Math.atan2(v.h - v.ty, v.D) - Math.atan((v.yP - m.H / 2) / foco);
    cam.position.set(v.t[0] + Math.sin(a) * v.D, v.h, v.t[1] + Math.cos(a) * v.D); cam.lookAt(v.t[0], v.h - v.D * Math.tan(baja), v.t[1]);
  };
}
export const c = (t, D, o = {}) => ({ ty: 0, h: 3.2, az: 0, yP: 1330, fov: 46, t, D, ...o });

export function guion(m) {
  const { P, V, marca, estrella, soltar, onda, mancha, grieta, personajes } = m, { tin, duda } = personajes;
  // ------------------------------------------------------------ poses (esqueleto 2)
  const guardia = pose2(P.guardia, { cad: 12, hom: -12 });
  const jabCarga = pose2({ t: -6, aF: [38, 132], aB: [28, 142], lF: [30, 8], lB: [-32, -14], c: -4 }, { col: 10, hom: -38, cad: 12, est: 0.97 });
  const jab = pose2({ t: 20, aF: [88, 90], aB: [18, 138], lF: [42, 2], lB: [-44, -20], c: 4 }, { col: -8, hom: 46, cad: -16, lar: { aF: 1.28 } });
  const jabSosten = pose2(jab, { lar: { aF: 1.0 } });
  const ganchoCarga = pose2({ t: 28, aF: [22, 98], aB: [-34, 58], lF: [50, -22], lB: [-30, -78], c: 10 }, { col: 26, hom: -52, cad: 32, est: 0.9 });
  const gancho = pose2({ t: 6, aF: [34, 124], aB: [118, 142], lF: [14, 8], lB: [-18, -12], c: -16 }, { col: -24, hom: 56, cad: -30, est: 1.16, lar: { aB: 1.22 }, pie: { lF: 48, lB: 55 } });
  const ganchoSosten = pose2(gancho, { est: 1.06, lar: { aB: 1.0 } });
  const aterriza = pose2(P.agachado, { col: 18, apl: 0.35 });
  // el rival
  const rGuardia = pose2(P.guardia, { cad: 10, hom: -10 });
  const rVientre = pose2({ t: 22, aF: [52, 22], aB: [44, 12], lF: [22, -10], lB: [-26, -32], c: 22 }, { col: 56, est: 0.94, mano: { aF: 'abierta', aB: 'abierta' } });
  const rDoblado = pose2({ t: 36, aF: [24, 102], aB: [14, 96], lF: [30, -4], lB: [-16, -24], c: 14 }, { col: 52 });
  const rMenton = pose2({ t: 2, aF: [-42, -18], aB: [-72, -48], lF: [24, 40], lB: [4, 30], c: -36 }, { col: -22, est: 1.1, mano: { aF: 'abierta', aB: 'abierta' }, pie: { lF: 40, lB: 40 } });
  const rVuela = pose2(P.vuela, { col: -26, mano: { aF: 'abierta', aB: 'abierta' } });
  const rBola = pose2(P.recogido, { col: 46 });
  const rCaido = pose2(P.caido, { col: -8 });
  const rRebote = pose2(P.caido, { col: 30, lF: [60, 110], lB: [70, 40] });

  // ------------------------------------------------------------ Tin
  const avanza = 0.2, AT = K2 + 18, XJ = X_RIVAL - 0.84, ZT = Z + 0.4;      // XJ: dónde queda Tin en el contacto del jab; ZT: Tin, un paso delante del rival                              // AT: Tin vuelve a tocar el suelo
  const G = {
    tin: {
      pos: [[0, [X_TIN, 0, ZT]], [K1 - 14, [X_TIN, 0, ZT]], [K1 - 8, [X_TIN - 0.09, 0, ZT], 'out'], [K1 - 1, [X_TIN - 0.09, 0, ZT]], [K1, [XJ, 0, ZT], 'salto'],
        [K1 + 4, [XJ, 0, ZT]], [K2 - 6, [XJ + avanza, 0, ZT], 'io'], [K2 - 1, [XJ + avanza, 0, ZT]],
        [K2, [XJ + avanza + 0.3, 0.26, ZT], 'salto'], [K2 + 2, [XJ + avanza + 0.3, 0.26, ZT]], [K2 + 8, [XJ + avanza + 0.38, 0.6, ZT], 'out'], [AT, [XJ + avanza + 0.44, 0, ZT], 'in'], [N, [XJ + avanza + 0.44, 0, ZT]]],
      pose: [[0, guardia], [K1 - 14, guardia], [K1 - 8, jabCarga, 'out'], [K1 - 2, jabCarga], [K1, jab, 'salto'], [K1 + 2, jabSosten, 'salto'], [K1 + 4, jabSosten],
        [K2 - 6, ganchoCarga, 'io'], [K2 - 2, ganchoCarga], [K2, gancho, 'salto'], [K2 + 2, ganchoSosten, 'salto'], [K2 + 10, ganchoSosten], [AT, aterriza, 'in'], [AT + 4, aterriza], [AT + 14, guardia, 'out'], [N, guardia]],
      mira: [[0, 1]], cara: [[0, 'concentrado'], [K2 + 2, 'eureka']], escala: [[0, 1]], visible: [[0, true]],
    },
    tan: { pos: [[0, [0, -80, 0]]], pose: [[0, P.quieto]], mira: [[0, 1]], cara: [[0, 'curiosidad']], escala: [[0, 1]], visible: [[0, false]] },
    // ---------------------------------------------------------- el rival: se dobla, sale despedido, gira, rebota y derrapa
    duda: (() => {
      const x0 = X_RIVAL, xa = x0 + 0.6, L = K2 + 2, AP = K2 + 16, CA = K2 + 38, RB = CA + 7, R2 = CA + 14, FIN_D = R2 + 12;   // lanzamiento, ápice, caída, rebote, segundo toque, fin del derrape
      return {
        pos: [[0, [x0, 0, Z]], [K1 - 2, [x0, 0, Z]], [K1 - 1, [x0, 0, Z]], [K1, [x0 + 0.22, 0, Z], 'salto'], [K1 + 2, [x0 + 0.22, 0, Z]], [K1 + 9, [xa, 0, Z], 'out'], [K2, [xa, 0, Z]], [L, [xa + 0.06, 0.1, Z]],
          [L + 4, [xa + 0.6, 1.5, Z], 'out'], [AP, [xa + 1.15, 2.5, Z], 'out'], [AP + 10, [xa + 1.5, 2.42, Z], 'lin'], [CA, [xa + 2.2, 0, Z], 'in'],
          [RB, [xa + 2.55, 0.42, Z], 'out'], [R2, [xa + 2.8, 0, Z], 'in'], [FIN_D, [xa + 3.0, 0, Z], 'out'], [N, [xa + 3.0, 0, Z]]],
        pose: [[0, rGuardia], [K1 - 2, rGuardia], [K1, rVientre, 'salto'], [K1 + 4, rVientre], [K1 + 12, rDoblado, 'out'], [K2 - 2, rDoblado], [K2, rMenton, 'salto'], [L + 2, rMenton],
          [L + 10, rVuela, 'out'], [AP + 2, rBola, 'io'], [AP + 12, rVuela, 'io'], [CA - 2, rVuela], [CA, pose2(rCaido, { apl: 0.7 }), 'salto'], [CA + 2, rRebote, 'salto'], [RB, rRebote],
          [R2, pose2(rCaido, { apl: 0.4 }), 'in'], [R2 + 4, rCaido, 'out'], [N, rCaido]],
        mira: [[0, -1]], cara: [[0, 'duda']], escala: [[0, ESC_RIVAL]], visible: [[0, true]],
        L, AP, CA, RB, R2, FIN_D, xa,
      };
    })(),
  };
  const D = G.duda, giro = f => f < D.L ? 0 : f >= D.CA ? 0 : -2 * Math.PI * m.EASE.io((f - D.L) / (D.CA - D.L));
  const extra = (id, f) => id === 'duda' ? { giro: giro(f), calcos: f >= D.L && f <= D.AP ? 3 : f >= D.CA - 8 && f < D.CA ? 2 : 0 }
    : id === 'tin' ? { calcos: f >= K2 + 3 && f <= K2 + 8 ? 2 : 0, arco: f >= K1 && f <= K1 + 1 ? ['aF'] : f >= K2 && f <= K2 + 1 ? ['aB'] : null } : null;
  // a doses: cada dibujo se sostiene 2 fotogramas durante la pelea (los contactos caen en fotograma par)
  const sosten = (id, f) => (f >= K1 - 14 && f <= D.R2 + 4) ? Math.floor(f / 2) * 2 : f;

  // ------------------------------------------------------------ hechos: impacto, polvo, daño que se queda
  const HECHOS = [
    [K1 - 1, () => marca('golpe')],
    [K1, () => { const p = tin.manoMundo.clone(); p.x += 0.12; estrella(p, 0.42); soltar('gota', p, V(2.4, 1.8, 0), 1.6, 4); }],
    [K2 - 1, () => marca('golpe_grave')],
    [K2, () => { const p = tin.manoAtrasMundo.clone(); p.x += 0.2; p.y += 0.12; estrella(p, 0.5); soltar('gota', p, V(1.6, 4.2, 0), 2.2, 8); onda(tin.caderaMundo.x, Z, 0.2, 1.3, 0.3); }],
    [D.CA - 1, () => marca('caida')],
    [D.CA, () => { const x = D.xa + 2.9; onda(x, Z, 0.3, 1.9, 0.36); grieta(x, Z, 0.75, 9); mancha(x, Z, 0.5, 0.4); soltar('polvoC', V(x, 0.12, Z + 0.3), V(0, 1.2, 0), 2.4, 6); }],
    [D.R2, () => { const x = D.xa + 3.5; mancha(x, Z, 0.3, 0.3); soltar('polvoC', V(x, 0.1, Z + 0.3), V(0.9, 0.8, 0), 1.6, 3); }],
  ];

  // ------------------------------------------------------------ cámara de las jugadas: corte en cada impacto, sigue al despedido, baja al suelo en la caída
  const mx = (X_TIN + X_RIVAL) / 2;
  const PLANOS = [
    [0, [[0, c([mx + 0.1, Z], 6.6, { az: -8, yP: 1420 })], [K1 - 1, c([mx + 0.15, Z], 6.3, { az: -8, yP: 1420 })]]],
    [K1, [[K1, c([mx + 0.45, Z], 5.4, { az: 10, h: 2.3, ty: 0.9, yP: 1200 })]]],                      // corte en el impacto del jab: más cerca y más bajo
    [K1 + 4, [[K1 + 4, c([mx + 0.4, Z], 6.2, { az: 7, yP: 1420 })], [K2 - 1, c([mx + 0.45, Z], 5.8, { az: 7, yP: 1420 })]]],
    [K2, [[K2, c([mx + 1.0, Z], 6.6, { az: -12, h: 1.9, ty: 1.3, yP: 1160 })]]],                     // corte en el gancho: más cerca y desde abajo, 3 f
    [K2 + 3, [[K2 + 3, c([mx + 1.3, Z], 9.6, { az: -6, h: 2.8, ty: 1.3, yP: 1180 })], [D.AP + 6, c([mx + 2.3, Z], 10.4, { az: -4, h: 3.0, ty: 1.4, yP: 1180 }), 'out'], [D.CA - 1, c([mx + 3.0, Z], 10.0, { az: -2, h: 2.8, ty: 1.0, yP: 1220 }), 'io']]],
    [D.CA, [[D.CA, c([D.xa + 3.2, Z], 8.4, { az: 8, h: 1.6, ty: 0.6, yP: 1320 })], [D.FIN_D, c([D.xa + 3.9, Z], 8.0, { az: 6, h: 1.6, ty: 0.6, yP: 1320 }), 'out']]],   // corte en la caída: a ras de suelo
  ];
  window.MEDIDAS = window.MEDIDAS || {}; window.MEDIDAS.planos = PLANOS.map((p, i) => ({ f0: p[0], nombre: 'P' + (i + 1) }));
  const caras = ['duda_0', 'duda_1', 'duda_2', 'duda_3', 'tin_concentrado', 'tin_eureka', 'tan_curiosidad'];
  return { porFotogramas: true, esqueleto2: true, FIN: N, velocidad: () => 1, reloj: () => 1, G, CAM: null, camara: camaras(m, PLANOS), HECHOS, caras, extra, sosten, encara: true, pistas: true, respira: false };
}
