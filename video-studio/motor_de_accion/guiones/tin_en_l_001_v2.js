// TIN-EN-L-001 «Size Comparison of the Universe», VERSIÓN 2 (piloto del universo). Largo en 16:9 (FORMATO=16x9), 2652 fotogramas.
// Manda proyectos/2026-12-05_tin_y_tan_size_comparison_of_the_universe/02_prompt/partitura.json; los golpes salen de receta.json (accion.golpes).
// La v1 (tin_en_l_001.js) queda como está. Aquí la voz ya está grabada y la imagen se ajusta a ella: toda la acción se escribe
// relativa a T[n] (tramo) y V[n] (línea de voz). Un cambio de tiempos es cambiar esas dos tablas, el cruce y los guiños.
import { banco2, cargarBanco, cargarImagen, MEDIDAS2 } from '../jugadas2.js';
import { fuegoPlano } from '../fuego_plano.js';

export const FICHA = { id: 'tin_en_l_001_v2', entorno: 'patio_tienda_de_computadoras', paleta: 'b_noche_de_tinta', creado: '2026-12-07', estado: 'piloto v2, en medida' };

// ---------------------------------------------------------------- TIEMPOS (copiados; no se escriben a mano en otra parte del guion)
// T: [inicio, fin) de cada tramo. De partitura.json, `tramos[n].fotogramas` (commit 90faed8: 2652 fotogramas).
const T = { 1: [0, 159], 2: [159, 416], 3: [416, 542], 4: [542, 772], 5: [772, 1007], 6: [1007, 1251], 7: [1251, 1440], 8: [1440, 1660], 9: [1660, 1826], 10: [1826, 2000], 11: [2000, 2217], 12: [2217, 2445], 13: [2445, 2652] };
// V: [f_voz, duración en fotogramas] de cada línea. De partitura.json, `tramos[n].voz` (`f_voz`, `dura_f`), que sale de
// 05_audio/tiempos_de_toma.json (duración real de la toma). La línea 18 dura 43 fotogramas en la toma y se monta a 0,85 de velocidad: 51.
const V = { 1: [8, 138], 2: [161, 101], 3: [270, 140], 4: [418, 116], 5: [544, 109], 6: [661, 105], 7: [774, 120], 8: [912, 89], 9: [1009, 111], 10: [1128, 117],
  11: [1253, 78], 12: [1339, 95], 13: [1442, 104], 14: [1554, 100], 15: [1662, 158], 16: [1828, 171], 17: [2043, 144], 18: [2219, 51], 19: [2278, 83], 20: [2369, 70] };
const CRUCE = [1884, 1910];          // partitura.json: `cruce_de_portal_f` y `cruce_de_portal.termina_f` (doblez de 26 fotogramas)
const GUI = { E9: [350, 410], E2: [420, 467], E3: [487, 535] };          // partitura.json: `guinos[].fotogramas_objetivo`
// la franja de subtítulos es fija del canal: cuántos píxeles (de 1080) sube la imagen de cada tramo para que manos y pies queden sobre ella (medido con control_de_textos.py)
const SUBE = { 2: 88, 3: 75, 4: 110, 5: 110, 6: 140, 8: 118, 9: 104, 10: 116 };
const SUBE_GANCHO = { 6: 55, 8: 35 };          // en el gancho nadie queda abajo y el rival sube: la imagen baja un poco para no cortarle el rizo
const t0 = n => T[n][0], t1 = n => T[n][1], v0 = n => V[n][0], v1 = n => V[n][0] + V[n][1], par = f => f + (f % 2);

export async function guion(m) {
  const B = banco2(m), { G, Z2, lugar, ultimo } = B, Y = 60, N = t1(13), RB = MEDIDAS2.rivalBase;
  // tamaños del rival: bancos/pose/rival_escalones.json («veces» el alto de Tin de pie) llevados a la escala del motor
  const NORMAL = 1.25 / RB, CRECIDO = 1.4 / RB, TOPE = 1.5 / RB, PEQUENO = 0.35 / RB;
  const BANCO = await cargarBanco(); B.banco(BANCO);
  const carga = n => cargarImagen(n).catch(() => { console.error('GUION: no carga la imagen ' + n); return null; });
  const [tierraR, sistemaR, galaxiaR, webbR, andromedaR, tierra, jupiter, sol, estrella, oort, grupo, laniakea, marte, telescopio, coche, camioneta, sonda, moneda, camina1, camina2] = await Promise.all(
    ['_externos/tierra.jpg', '_externos/sistema_solar.jpg', '_externos/vialactea.jpg', '_externos/webb.jpg', '_externos/andromeda.jpg',
      '/entornos_dibujados/espacio/tierra.png', '/entornos_dibujados/espacio/jupiter.png', '/entornos_dibujados/espacio/sol.png', '/entornos_dibujados/espacio/estrella_gigante.png',
      '/entornos_dibujados/espacio/nube_de_oort.png', '/entornos_dibujados/espacio/grupo_local.png', '/entornos_dibujados/espacio/laniakea.png', '/entornos_dibujados/espacio/marte.png',
      '_externos/telescopio_hexagonal.png', '_externos/descapotable_maniqui.png', '_externos/camioneta_angular.png', '_externos/sonda_disco.png',
      '/entornos_dibujados/espacio/moneda.png', '/entornos_dibujados/espacio/caminante_1.png', '/entornos_dibujados/espacio/caminante_2.png'].map(carga));
  B.espacio();
  const atenua = (img, s) => { if (!img) return img; const c = document.createElement('canvas'); c.width = img.width; c.height = img.height; const g = c.getContext('2d'); g.filter = `saturate(${s})`; g.drawImage(img, 0, 0); return c; };
  const solSuave = atenua(sol, 0.5);

  // ---------------------------------------------------------------- ayudas del guion
  const sm = u => u * u * (3 - 2 * u), u01 = (f, a, b) => sm(Math.min(1, Math.max(0, (f - a) / (b - a)))), mez = (a, b, u) => a + (b - a) * u;
  const kf = (cl, f, lin) => { if (f < cl[0][0]) return null; let i = cl.length - 1; if (f >= cl[i][0]) return cl[i]; for (i = 0; cl[i + 1][0] <= f; i++); const a = cl[i], b = cl[i + 1], t = (f - a[0]) / (b[0] - a[0]), u = lin ? t : sm(t); return [f, mez(a[1], b[1], u), mez(a[2], b[2], u), mez(a[3], b[3], u)]; };
  const LAM = [];
  const L = (capa, nombre, imagen, claves, o = {}) => { if (imagen) LAM.push({ capa, nombre, imagen, claves, o }); return claves; };          // claves: [f, x, y, tamaño]
  const z2 = id => { const z = typeof id === 'string' ? Z2[id] : id; if (!z) throw new Error('no existe la pose «' + id + '»'); return z; };
  const p3 = (q, a) => [a[0], a[1], a[2] ?? lugar[q][2]];
  const ps = (q, f, id, d = 8, e = 'io') => { const u = G[q].pose.at(-1); if (f <= u[0]) console.error(`GUION: pose de ${q} en f${f} detrás de f${u[0]}`); if (f - d > u[0]) G[q].pose.push([f - d, u[1]]); G[q].pose.push([f, z2(id), e]); };
  const mete = (q, ...claves) => { G[q].pose.push(...claves); G[q].pose.sort((x, y) => x[0] - y[0]); };          // claves de pose dentro de una jugada ya escrita
  const mv = (q, f, a, d, e = 'io') => { const u = G[q].pos.at(-1); if (f < u[0]) console.error(`GUION: posición de ${q} en f${f} detrás de f${u[0]}`); a = p3(q, a); G[q].pos.push([f, [...lugar[q]]], [f + d, a, e]); lugar[q] = [...a]; ultimo[q] = Math.max(ultimo[q], f + d); };
  // vuelo: de donde está a `a` entre f0 y f1. El cuerpo se tiende en `ti` fotogramas y se endereza en los últimos `to` (0 = ya venía tendido o se queda tendido):
  // el giro de pie a tendido lleva 14 fotogramas o más para que la cabeza no salte.
  const vuelo = (q, f0, f1, a, { pose = 'vuela', fin = 'guardia', ti = 16, to = 16, via = null, est = true } = {}) => {
    const up = G[q].pos.at(-1), u = G[q].pose.at(-1); if (f0 < up[0] || f0 < u[0]) console.error(`GUION: vuelo de ${q} en f${f0} detrás de f${Math.max(up[0], u[0])}`);
    a = p3(q, a); G[q].pos.push([f0, [...lugar[q]]]); if (via) G[q].pos.push([via[0], p3(q, via[1]), 'io']); G[q].pos.push([f1, a, 'io']);
    let cur = u[1]; G[q].pose.push([f0, cur]); if (ti) { cur = z2(pose); G[q].pose.push([f0 + ti, cur, 'io']); } if (to) G[q].pose.push([f1 - to, cur], [f1, z2(fin), 'io']);
    lugar[q] = [...a]; ultimo[q] = f1; B.estados[q] = 'guardia'; if (est) B.estela(q, f0 + 4, f1 - 4, [0, 0]);
  };
  const baja = (f, a, d = 24) => { G.duda.pos.push([f, [...lugar.duda]], [f + d, p3('duda', a), 'io']); G.duda.pose.push([f, G.duda.pose.at(-1)[1]], [f + d, Z2.guardia, 'io']); lugar.duda = p3('duda', a); B.estados.duda = 'guardia'; ultimo.duda = f + d; };
  const cam = (x, D, dy = 0) => B.c([x, -1.0], D, { h: Y + 2.4 + dy, ty: Y + 2.3 + dy, yP: 960, az: 0 });
  const HW = (pct, z = -1) => 171.4 / pct * (1 + (-1 - z) * pct / 227);          // medido en seco: medio ancho del cuadro, en unidades, a la profundidad z con el sujeto a `pct` %
  const KP = 251;          // medido en seco: a distancia D, Tin y Tan de pie miden ≈ 251 / D por ciento del alto del cuadro (media de los dos)
  let subePx = 0; const tramoCam = n => { subePx = SUBE[n] || 0; };
  const camC = (x, cy, pct, px = subePx) => cam(x, KP / pct, cy - 2.3 - px / (5.6 * pct));          // centro del cuadro en (x, Y + cy) y sujeto a `pct` % del alto
  const car = (q, f, c) => G[q].cara.push([f, c]);
  const prep = (...qs) => { for (const q of qs) B.estados[q] = 'guardia'; };
  // dónde se para Tin para que el gancho en el aire llegue al mentón (las mismas medidas del motor, MEDIDAS2.ganchoAire)
  const sitio = (xr, yr, e) => [xr - 1.196 - 0.12 * e, yr + 1.355 * e - 2.173];
  // el rival sale despedido de espaldas, la cabeza por delante y lejos de Tin, sin hacerse bola ni girar: así no vuelve a pasar por encima de quien le pegó
  const golpeTin = (k, sube, queda, dura = 56) => { ultimo.tin = Math.max(ultimo.tin, k - 16); prep('tin', 'duda'); const j = B.ganchoAscendente({ pega: 'tin', recibe: 'duda', k, sinPlano: true }); const np = G.duda.pose.length, q = B.consecuencia('quedaEnElAire', j, { sube, queda, dura, vueltas: 0 });
    G.duda.pose.splice(np); G.duda.pose.push([j.L + 8, Z2.rVuela, 'io'], [q.fin - 14, Z2.rVuela], [q.fin - 2, Z2.flota, 'io']); G.tin.pose.push([j.fin + 4, Z2.guardia, 'io']); return { j, q }; };
  // espera viva: alterna la pose con una variante cercana (peso, cabeza y un brazo), para que nadie quede congelado más de 1,5 s
  const vive = (q, id, f0, f1, per = 22, k = 1) => { const a = z2(id), b = { ...a, t: a.t + 3 * k, c: (a.c || 0) - 6 * k, col: (a.col || 0) + 4 * k, aB: [a.aB[0] + 7 * k, a.aB[1] + 9 * k], lB: [a.lB[0] - 4 * k, a.lB[1] - 5 * k] }; for (let f = f0 + per, i = 1; f < f1; f += per, i++) G[q].pose.push([f, i % 2 ? b : a, 'io']); };
  const viveP = (q, id, f0, f1, per = 22) => { const a = z2(id), b = { ...a, lB: [a.lB[0] - 5, a.lB[1] - 6], lF: [a.lF[0] + 3, a.lF[1]] }; for (let f = f0 + per, i = 1; f < f1; f += per, i++) G[q].pose.push([f, i % 2 ? b : a, 'io']); };          // lo mismo, solo con las piernas: los brazos se quedan donde se ven
  const asiente = (q, f) => { const a = Z2['POS-escucha-1']; G[q].pose.push([f, a, 'io'], [f + 6, Z2['POS-escucha-asiente'], 'io'], [f + 12, a, 'io']); };
  const con = (cambios, fn) => { const antes = {}; for (const k in cambios) { antes[k] = Z2[k]; Z2[k] = z2(cambios[k]); } const r = fn(); Object.assign(Z2, antes); return r; };          // la jugada del motor con las poses del Creador
  const tamano = (f0, pasos, cada = 12, conPose = false) => { const np = G.duda.pose.length, ne = G.duda.escala.length, r = B.crece('duda', f0, pasos, cada); if (!conPose) G.duda.pose.splice(np); if (pasos.length === 1 && !conPose) { G.duda.escala.splice(ne + 1); G.duda.escala.push([f0 + cada, pasos[0], 'io']); } return r; };          // un solo paso sin pose: cede sin rebote
  const HOOK = [];          // lo que el guion hace en un fotograma dado (humo, marcas de sonido): se cuelga de cadaCuadro al cerrar
  const en = (f, fn) => HOOK.push([f, fn]);
  const humo = (f0, f1, cada) => { for (let f = f0; f < f1; f += cada) en(f, () => { const p = B.personajes.duda.cabezaMundo.clone(); p.y += 0.3; m.soltar('humoC', p, m.V(0.12, 0.7, 0), 0.35, 1); }); };
  const ppu = (x, y, z) => Math.abs(window.proyecta(x + 1, y, z)[0] - window.proyecta(x, y, z)[0]);          // píxeles por unidad del mundo en ese punto, con la cámara de este fotograma
  const tinta = '#2B2420', crema = '#F3E9D2';
  const dePantalla = (px, py, z, x = 3, y = Y + 3) => { const k = m.W / 1920; for (let i = 0; i < 4; i++) { const p = window.proyecta(x, y, z), a = window.proyecta(x + 1, y, z), b = window.proyecta(x, y + 1, z), j = [a[0] - p[0], b[0] - p[0], a[1] - p[1], b[1] - p[1]], det = j[0] * j[3] - j[1] * j[2], ex = px * k - p[0], ey = py * k - p[1]; x += (ex * j[3] - ey * j[1]) / det; y += (ey * j[0] - ex * j[2]) / det; } return [x, y]; };          // de píxeles de pantalla (a 1920×1080) a unidades del mundo a la profundidad z, con la cámara de este fotograma (la cámara cabecea: se resuelve por aproximaciones)
  // Poses del banco con un brazo apartado del cuerpo, para que el control vea al menos una mano (las del banco la dejan sobre la pierna o la cadera)
  const ESP1 = { ...Z2['POS-espera-1'], aF: [24, 40] };          // ajuste de plano del guion (no está en el banco)
  const E31N = z2('GES-tin-E31-3'), E31A = z2('GES-tan-E31-3');          // del banco, tal cual
  const E05N = z2('GES-tin-E05-5'), E05A = z2('GES-tan-E05-5');
  // Tin tendido con el lápiz: la mano del lápiz va por debajo de la cara, no delante (medido: a 1,4 radios o más del centro de la cabeza)
  const TRAZA = z2('GES-tin-E14-2'), LEVANTA = z2('GES-tin-E14-2-levanta'), V1N = z2('POS-vuelo-1-lapiz');
  const EMPV = (() => { const e = BANCO.find(x => x.id === 'POS-rival-empuja-vuelo'); if (!e) throw new Error('no carga POS-rival-empuja-vuelo'); return { ...z2(e.id), lar: { ...z2(e.id).lar, ...e.pose.lar }, mano: { ...z2(e.id).mano, ...e.pose.mano } }; })();          // del banco, tal cual; `B.banco` no pasa `lar` ni `mano` de la entrada y esta pose los necesita (brazos a 2,3)          // el rival empuja en vuelo con los brazos bien estirados: las manos llegan y la cabeza queda lejos de Tin
  const TQ = { dy: -0.45, dist: 1.1 };          // toque de Tan al rival en su tamaño: medio cuerpo más abajo, el puño da en la cadera y las cabezas quedan lejos (medido)

  // ================================================================ TRAMO 1 · apertura: tono plano, el lápiz llega, Tan lo atrapa y se lo pasa a Tin; Tan pregunta con la mano abierta
  tramoCam(1);
  const A = Y + 1.5, BJ = Y + 0.2;          // dos carriles: arriba el rival y Tan cuando lo coloca; abajo Tin, que llega por debajo para el gancho
  const RF = [7.6, A, -1.0];
  B.coloca('duda', { x: RF[0], y: RF[1], z: RF[2], mira: -1, escala: NORMAL, cara: 'duda' });
  B.coloca('tan', { x: -0.4, y: Y, z: -0.5, mira: 1, cara: 'curiosidad' });
  B.coloca('tin', { x: -2.35, y: Y, z: -1.2, mira: 1, cara: 'curiosidad' });
  B.salida('duda', 0, t0(2) + 30);          // el rival entra en el tramo 2
  B.papel({ op: f => f < 6 ? 1 : 0 });
  B.papel({ z: -1.9, op: f => f >= 6 && f < 18 ? 1 : 0, mueve: f => [0, mez(3.8, -1.8, (f - 6) / 11) - 450] });          // la hoja se corre hacia abajo por detrás del sujeto (pasar la hoja), como en la v1
  B.lapizSuelto({ f0: 6, f1: 16, de: { ancla: 'tan', r: [2.3, 2.8] }, bez: [{ ancla: 'tan', r: [1.7, 3.0] }, { ancla: 'tan', r: [0.5, 2.4] }], a: 'tan', tam: [1.7, 1.0], vueltas: -1 });
  G.tan.pose[0][1] = Z2.atrapaLapiz; G.tan.pose.push([15, Z2.atrapaLapiz], [18, Z2.guardia, 'out'], [21, Z2.recibeAtras, 'io'], [26, Z2.recibeAtras], [32, Z2.guardia, 'io']);
  G.tin.pose.push([17, Z2.guardia], [21, Z2.pasaLapiz, 'io'], [26, Z2.pasaLapiz], [32, Z2.guardia, 'io']);
  B.lapiz('tan', 'aF', 17, 21); B.lapizSuelto({ f0: 22, f1: 25, de: 'tan', a: 'tin', arco: 0.5, vueltas: 0.5 });
  ultimo.tan = 32; ultimo.tin = 32;
  ps('tan', 44, 'POS-espera-2', 10); ps('tan', v0(1) + 50, 'GES-tan-E09-3', 8); vive('tan', 'GES-tan-E09-3', v0(1) + 50, t1(1) - 6, 24);
  ps('tin', 44, 'POS-escucha-1', 10); vive('tin', 'POS-escucha-1', 44, v0(1) + 80, 20); asiente('tin', v0(1) + 84); vive('tin', 'POS-escucha-1', v0(1) + 96, v1(1) - 12, 20); asiente('tin', v1(1) - 10);
  B.plano(0, [0, camC(-1.9, 1.0, 50)], [t1(1), camC(-1.9, 1.0, 52)]);          // 0,45 a la izquierda: Tin queda a la derecha de la portada

  // ================================================================ TRAMO 2 · parada 1: entra el rival; toque de Tan («backs off»), gancho de Tin; la Tierra queda abajo; despegue con el telescopio (E9)
  tramoCam(2);
  const a2 = t0(2), K2a = par(v0(2) + 44), K2b = par(v0(3) - 4), DG = GUI.E9[0] - 8;          // el toque cae sobre «backs off»; el gancho, justo antes de la línea 3, que se dice sobre la consecuencia; DG: despegue
  G.duda.pos.push([a2 - 6, [...RF]], [a2 + 26, [1.3, A, -1.0], 'io']); G.duda.pose.push([a2 - 6, Z2.flota], [a2 + 26, Z2.guardia, 'io']); lugar.duda = [1.3, A, -1.0]; ultimo.duda = a2 + 26;
  mv('tan', a2 + 6, [-0.44, A + TQ.dy], 24); ps('tan', a2 + 14, 'guardia', 10);
  mv('tin', a2 + 8, [-2.1, BJ], 14); ps('tin', a2 + 8, ESP1, 8); viveP('tin', ESP1, a2 + 8, K2b - 54, 20);
  prep('tan', 'duda'); const j1 = B.toque({ pega: 'tan', recibe: 'duda', k: K2a, modo: 'coloca', corre: 0.6, dist: TQ.dist });
  let aT = j1.fin + 1;
  mv('tan', aT, [-0.9, A + 0.8], 14); G.tan.pose.push([aT, Z2.jabSosten], [aT + 12, Z2['POS-escucha-1'], 'io']); vive('tan', 'POS-escucha-1', aT + 12, DG - 4);
  vive('duda', 'guardia', j1.finRecibe + 2, K2b - 8, 20);
  vuelo('tin', K2b - 50, K2b - 14, sitio(lugar.duda[0], A, NORMAL));
  const g1 = golpeTin(K2b, [lugar.duda[0] + 1.2, A + 0.5], [lugar.duda[0] + 1.5, A]);          // el rival retrocede despedido, sin cambiar de tamaño
  const rebote = (q, f, id) => { ps(q, f + 4, 'POS-E02-carga', 4); ps(q, f + 9, id, 5, 'out'); const b = lugar[q]; G[q].pos.push([f + 4, [...b]], [f + 9, [b[0], b[1] + 0.13, b[2]], 'out'], [f + 16, [...b], 'in']); };
  rebote('tin', g1.j.fin + 6, 'GES-tin-E02-4b'); rebote('tin', g1.j.fin + 26, 'GES-tin-E02-4b');
  vive('duda', 'flota', g1.q.fin, t0(3) - 12);
  vuelo('tan', DG + 2, DG + 26, [-0.6, Y + 3.0], { pose: 'POS-vuelo-brazada', to: 0 }); ps('tan', DG + 40, 'POS-vuelo-1', 10); B.ciclo('tan', 'CIC-vuelo', DG + 44, t0(3) - 4);
  vuelo('tin', DG + 8, DG + 28, [1.4, Y + 1.2], { pose: 'POS-vuelo-brazada', to: 0 }); ps('tin', DG + 44, V1N, 10); viveP('tin', V1N, DG + 44, t0(3) - 12, 14);
  L(9, 'tierra_real', tierraR, [[0, 1.0, Y - 3.15, 11], [K2b + 4, 1.0, Y - 3.15, 11], [K2b + 62, 0.4, Y - 9.8, 9], [K2b + 66, 0.4, Y - 10, 0]], { tipo: 'real', z: -4 });
  L(1, 'telescopio', telescopio, [[GUI.E9[0] - 16, 0.9 + HW(38, -2.4) + 0.9, Y + 4.9, 0.8], [GUI.E9[0], 5.6, Y + 4.8, 0.8], [GUI.E9[1], 5.3, Y + 4.7, 0.8], [GUI.E9[1] + 14, 5.1, Y + 6.9, 0.8], [GUI.E9[1] + 15, 5.1, Y + 6.9, 0]], { tipo: 'objeto' });
  B.plano(a2, [a2, camC(0.9, 2.25, 38)], [GUI.E9[0] - 8, camC(0.9, 2.25, 38)], [GUI.E9[0] + 30, camC(0.7, 2.75, 38), 'io'], [t1(2), camC(0.7, 2.75, 38)]);

  // ================================================================ TRAMO 3 · paso de Marte, dos planos: el rival se cruza y empuja a Tin en vuelo (pasa E2); Tan recoloca al rival y lanza la apuesta (pasa E3)
  tramoCam(3);
  const a3 = t0(3), K3 = par(a3 + 22), P2 = GUI.E3[0] - 10;          // P2: corte al segundo plano
  { const xT = lugar.tin[0], yT = lugar.tin[1];          // Tin frena de pie, las piernas por delante; el rival llega tendido desde abajo y sus manos dan en las piernas: las cabezas no se acercan
    G.duda.pos.push([a3 - 10, [...lugar.duda]], [K3 - 10, [xT + 2.7, yT - 0.3, -1.0], 'io']); lugar.duda = [xT + 2.7, yT - 0.3, -1.0]; ps('duda', K3 - 10, 'POS-rival-empuja-vuelo-carga', 16); ultimo.duda = K3 - 10; }
  ps('tin', a3 + 2, 'POS-vuelo-mira', 12); ps('tin', K3 - 4, 'POS-vuelo-frena', 14);
  prep('duda', 'tin');
  const e3 = con({ empujaCarga: 'POS-rival-empuja-vuelo-carga', empuja: EMPV, rAguanta: 'POS-recibe-empuje-vuelo' }, () => B.toque({ pega: 'duda', recibe: 'tin', k: K3, modo: 'empuja', corre: 1.0, dist: 1.6 }));          // medido: con el rival 0,3 más abajo y a 1,6, sus manos dan en las piernas de Tin
  car('tin', e3.k, 'sorpresa'); mv('tin', e3.k + 12, [-0.9, Y - 0.1], 24); ps('tin', e3.k + 25, 'POS-vuelo-frena', 8); vive('tin', 'POS-vuelo-frena', e3.k + 25, P2 + 8, 14);
  G.duda.pos.push([e3.fin + 1, [...lugar.duda]], [e3.fin + 19, [3.0, A, -1.0], 'io']); lugar.duda = [3.0, A, -1.0]; G.duda.pose.push([e3.fin + 1, EMPV], [e3.fin + 19, Z2.guardia, 'io']); ultimo.duda = e3.fin + 19;
  vive('duda', 'guardia', e3.fin + 19, P2 + 12, 18);
  ps('tan', a3 + 10, 'POS-vuelo-mira', 10); vive('tan', 'POS-vuelo-mira', a3 + 10, K3 + 18, 14);          // mira lo que pasa arriba
  vuelo('tan', K3 + 22, P2 + 13, [lugar.duda[0] - 1.7, A + TQ.dy], { ti: 0, to: 16 });
  prep('tan', 'duda'); const j3 = B.toque({ pega: 'tan', recibe: 'duda', k: par(P2 + 24), modo: 'coloca', corre: 0.9, dist: TQ.dist });
  mv('tan', j3.fin + 2, [lugar.tan[0], A - 0.2], 12); ps('tan', j3.fin + 12, 'GES-tan-E09-3', 8); vive('tan', 'GES-tan-E09-3', j3.fin + 12, t0(4) + 4, 12);          // la apuesta, con la mano abierta
  ps('tin', P2 + 20, 'POS-vuelo-mira', 8); car('tin', P2 + 14, 'curiosidad'); vive('tin', 'POS-vuelo-mira', P2 + 20, t0(4), 16);
  vive('duda', 'guardia', j3.finRecibe + 2, t0(4) - 2, 18);
  const C3a = [1.3, 2.5], C3b = [1.9, 2.5], LEJOS = 40;
  // los dos guiños ya están en el plano cuando se corta a él y siguen ahí cuando se corta al siguiente: pasan despacio, arriba y por detrás; no nacen ni se apagan a la vista
  L(1, 'descapotable', coche, [[a3 - 3, LEJOS, Y + 4.75, 1.3], [a3 - 1, LEJOS, Y + 4.75, 1.3], [a3, 0.6, Y + 4.75, 1.3], [P2 - 1, 8.9, Y + 4.85, 1.3], [P2, LEJOS, Y + 4.85, 1.3], [P2 + 3, LEJOS, Y + 4.85, 1.3], [P2 + 4, LEJOS, Y + 4.85, 0]], { tipo: 'objeto', lin: true });
  if (marte) { const MK = [[P2 - 3, LEJOS, Y + 4.6, 1.1], [P2 - 1, LEJOS, Y + 4.6, 1.1], [P2, 6.9, Y + 4.6, 1.1], [t1(3) - 1, 5.1, Y + 4.55, 1.1], [t1(3), LEJOS, Y + 4.55, 1.1], [t1(3) + 3, LEJOS, Y + 4.55, 1.1], [t1(3) + 4, LEJOS, Y + 4.55, 0]];
    L(1, 'camioneta', camioneta, MK.map(c => [c[0], c[1], c[2] + 0.65, c[3] ? 0.47 : 0]), { tipo: 'objeto', lin: true }); L(2, 'marte', marte, MK, { tipo: 'objeto', lin: true }); }
  B.plano(a3, [a3, camC(C3a[0], C3a[1], 35)], [P2 - 1, camC(C3a[0] + 0.1, C3a[1], 35)]);
  B.plano(P2, [P2, camC(C3b[0], C3b[1], 35)], [t1(3), camC(C3b[0] + 0.1, C3b[1], 35)]);

  // ================================================================ TRAMO 4 · paradas 2 y 3: el rival empuja a Tan; Tan saca la Tierra dibujada, entra Júpiter y lo coloca; gancho de Tin y entra el Sol
  tramoCam(4);
  const a4 = t0(4), K4 = par(v0(6) + 3);          // el gancho abre la línea del Sol: la equivalencia se dice sobre el Sol que entra
  prep('duda', 'tan'); const e4 = B.toque({ pega: 'duda', recibe: 'tan', k: par(a4 + 12), modo: 'empuja', corre: 0.4, dist: 1.36 });
  G.duda.pos.push([e4.fin + 3, [...lugar.duda]], [e4.fin + 17, [3.3, A, -1.0], 'io']); G.duda.pose.push([e4.fin + 3, Z2.empuja], [e4.fin + 11, Z2.guardia, 'io']); lugar.duda = [3.3, A, -1.0];          // contraste: el rival siempre sobre negro, a más de un radio de cabeza de Júpiter y del Sol
  ultimo.duda = e4.fin + 17;
  const g0 = e4.finRecibe + 4, T0 = 0.27, J0 = T0 * 11.2, RAZON = 109 / 11.2, jEntra = g0 + 26, s0 = g0 + 24, s1 = g0 + 34;
  G.tan.pose.push([g0, Z2.guardia], [g0 + 6, Z2.saca, 'io'], [g0 + 10, Z2.saca], [g0 + 18, Z2.colocaLamina, 'io'], [g0 + 32, Z2.colocaLamina], [g0 + 38, Z2.guardia, 'io']); ultimo.tan = g0 + 38; B.gesto('tan', g0 + 6, g0 + 48); mv('tan', g0 + 28, [lugar.tan[0], A + TQ.dy], 12);
  vive('duda', 'guardia', e4.fin + 17, g0 + 40, 18);
  prep('tan', 'duda'); const j4 = B.toque({ pega: 'tan', recibe: 'duda', k: par(g0 + 50), modo: 'coloca', corre: 0.1, dist: TQ.dist });
  aT = j4.fin + 1; mv('tan', aT, [1.1, A + 0.6], 12); G.tan.pose.push([aT, Z2.jabSosten], [aT + 12, Z2['POS-escucha-1'], 'io']);
  ps('tin', a4 + 16, 'POS-espera-1-aire', 10); car('tin', a4 + 4, 'concentrado'); vive('tin', 'POS-espera-1-aire', a4 + 16, K4 - 58, 20);
  { const s = sitio(lugar.duda[0], A, NORMAL); vuelo('tin', K4 - 46, K4 - 8, s, { via: [K4 - 24, [s[0] - 1.0, Y - 0.45]], to: 14 }); }          // pasa por debajo de donde estuvo Tan, que ya se apartó, y sube al llegar
  const g3 = golpeTin(K4, [lugar.duda[0] + 0.5, A - 0.3], [lugar.duda[0] + 0.6, A - 0.5], 36);          // sale bajo y corto: Júpiter queda arriba y el Sol llega cuando el rival ya está derecho, a su izquierda
  vuelo('tin', g3.j.fin + 6, g3.j.fin + 42, [-0.3, Y + 0.3], { pose: 'vuelaB', fin: 'POS-escucha-1', ti: 14, to: 14 }); car('tin', g3.j.fin + 6, 'curiosidad'); asiente('tin', g3.j.fin + 48);
  const fE8 = K4 + 52; ps('tan', fE8, 'POS-E08-carga', 4); ps('tan', fE8 + 5, 'GES-tan-E08-4', 5, 'out'); car('tan', fE8 + 2, 'eureka'); viveP('tan', 'GES-tan-E08-4', fE8 + 5, t0(5) + 30, 18);
  vive('duda', 'flota', g3.q.fin, t0(5) - 18); humo(g3.q.fin + 6, t0(5) - 16, 7);          // junto al Sol al rival le sale un hilo de humo
  const tL0 = g3.j.L, tL1 = tL0 + 30, TP = [2.0, Y + 3.9], JP = [6.85, Y + 4.0], SOL = [7.2, Y + 2.9], PX = [5.6, Y + 4.7];          // PX: donde quedan la Tierra y Júpiter, hechos puntos junto al Sol
  B.plano(a4, [a4, camC(1.9, 2.4, 35)], [t1(4), camC(2.0, 2.4, 35)]);

  // ================================================================ TRAMO 5 · parada 4: el Sol es un punto junto a la estrella; Tan agarra al rival, que aguanta y crece; Tin salta atrás; Tan lo aparta
  tramoCam(5);
  const a5 = t0(5), e0 = a5 + 18, e1f = a5 + 58, K5 = par(a5 + 96), SOS = 122, S0 = K5 + SOS, fEst = 990, fR = v1(7) + 2;          // fR: la ruptura, entre las dos líneas
  baja(a5 - 16, [3.0, A], 28); vive('duda', 'guardia', a5 + 12, K5 - 6, 20);
  ps('tan', a5 + 40, 'POS-escucha-1', 10); car('tan', a5 + 36, 'curiosidad'); mv('tan', K5 - 40, [1.3, A - 0.3], 20);
  ps('tin', a5 + 10, 'POS-espera-2', 8); car('tin', a5 + 6, 'eureka'); mv('tin', a5 + 26, [-0.4, Y + 1.2], 20); vive('tin', 'POS-espera-2', a5 + 10, v1(7) - 30, 18); ps('tin', v1(7) - 14, 'POS-espera-2-aire', 10);
  prep('duda'); const ag = B.agarra({ pega: 'tan', recibe: 'duda', k: K5, lanza: [3.9, A + 0.5], queda: [4.0, A - 0.3], sosten: SOS, dura: 40, dist: 1.22 });
  B.gesto('tan', K5, S0 + 60);
  tamano(fR, [1.32 / RB, CRECIDO], 8); en(fR, () => m.marca('onda')); humo(fR + 4, S0 - 6, 6);
  mete('tan', [fR + 4, { ...Z2.agarraUna, c: -18, t: -7 }, 'out'], [fR + 34, { ...Z2.agarraUna, c: -6 }, 'io'], [S0 - 12, Z2.agarraUna, 'io']); car('tan', fR + 4, 'sorpresa');
  { const f = fR + 2, b = lugar.tin; ps('tin', f + 2, 'POS-E04-aire', 2, 'out'); ps('tin', f + 6, 'GES-tin-E04-4', 4); G.tin.pos.push([f, [...b]], [f + 3, [b[0] - 0.16, b[1] + 0.12, b[2]], 'out'], [f + 6, [b[0] - 0.29, b[1], b[2]], 'in']); lugar.tin = [b[0] - 0.29, b[1], b[2]];
    car('tin', f, 'sorpresa'); vive('tin', 'GES-tin-E04-4', f + 6, S0 - 4, 16, 0.6); ps('tin', S0 + 12, 'POS-escucha-reacciona', 10); mv('tin', S0, [lugar.tin[0] + 0.45, lugar.tin[1]], 12); }          // se arrima un paso para seguir en cuadro cuando el plano acompaña al rival
  ps('tan', S0 + 34, ESP1, 8); car('tan', S0 + 24, 'concentrado'); mv('tan', S0 + 7, [lugar.tan[0] - 0.7, lugar.tan[1]], 6);
  B.plano(a5, [a5, camC(2.4, 2.4, 38)], [e1f + 1, camC(2.3, 2.4, 38)]);          // dos segundos abiertos para ver entrar la estrella y al Sol hacerse punto
  B.plano(e1f + 2, [e1f + 2, camC(1.5, 2.9, 50)], [S0 - 2, camC(1.5, 2.9, 50)], [S0 + 14, camC(2.9, 2.9, 49), 'io'], [t1(5), camC(2.9, 2.9, 49)]);          // plano de emoción sobre la reacción; al soltarlo acompaña al rival sin abrirse

  // ================================================================ TRAMO 6 · parada 5: fondo real con la heliopausa; toque de Tan, la sonda cruza y gancho de Tin; el rival sigue crecido
  tramoCam(6);
  const a6 = t0(6), K6a = par(v1(9) - 20), K6b = par(v0(10) + 62);
  baja(ag.finRecibe + 2, [3.6, A], 24); vive('duda', 'guardia', ag.finRecibe + 26, K6a - 6, 20);
  vuelo('tin', a6 + 6, a6 + 40, [-0.9, Y + 0.1], { pose: V1N, to: 0 }); car('tin', a6 + 2, 'concentrado'); viveP('tin', V1N, a6 + 40, K6b - 50, 14);          // Tin baja y espera tendido, a la izquierda de Tan
  mv('tan', a6 + 2, [1.95, A - 0.35], 14); ps('tan', a6 + 46, 'guardia', 10);
  prep('tan', 'duda'); const j6 = B.toque({ pega: 'tan', recibe: 'duda', k: K6a, modo: 'coloca', corre: 0.6, dist: 1.15 });
  aT = j6.fin + 1; mv('tan', aT, [1.5, A + 0.7], 12); G.tan.pose.push([aT, Z2.jabSosten], [aT + 14, Z2['POS-escucha-1'], 'io']); car('tan', aT + 14, 'curiosidad'); vive('tan', 'POS-escucha-1', aT + 14, K6b - 4, 18);
  vive('duda', 'guardia', j6.finRecibe + 2, K6b - 6, 20);
  vuelo('tin', K6b - 48, K6b - 8, sitio(lugar.duda[0], A, CRECIDO), { ti: 0, to: 16 });
  const g5 = golpeTin(K6b, [lugar.duda[0] + 0.9, A + 0.4], [lugar.duda[0] + 1.1, A]);          // el golpe entra y el rival no se achica
  ps('tan', K6b + 18, 'POS-vuelo-mira', 14);
  L(1, 'sonda', sonda, [[v0(10) - 2, 0, 0, 1.1], [v1(10) + 2, 0, 0, 1.1], [v1(10) + 3, 0, 0, 0]], { tipo: 'objeto', lin: true, pos: f => { const t = u01(f, v0(10) - 2, v1(10) + 2); return dePantalla(mez(1480, 2040, t), mez(-110, 240, t), -2.4); } });          // entra por arriba, a la derecha del rival (no le pisa el rizo) y lejos del rótulo de la composición (x 60–800, y 40–340 a 1920), y sale por la derecha: nunca pasa bajo el rótulo
  B.plano(a6, [a6, camC(2.6, 2.5, 40, 50)], [a6 + 10, camC(2.6, 2.5, 40, 50)], [a6 + 28, camC(2.61, 2.5, 40), 'io'], [K6b - 30,          // el rival llega volando alto: la imagen sube del todo cuando Tin ya bajó
    camC(2.63, 2.5, 40)], [K6b - 4, camC(2.67, 2.5, 40, SUBE_GANCHO[6]), 'io'], [K6b + 22, camC(3.4, 2.5, 40, SUBE_GANCHO[6]), 'io'], [t1(6), camC(3.4, 2.5, 40, SUBE_GANCHO[6])]);          // sigue al rival cuando sale despedido

  // ================================================================ TRAMO 7 · parada 6: Tin traza la Nube de Oort a puntos; nadie responde y el rival sube a su tope; sin golpe
  tramoCam(7);
  const a7 = t0(7), OORT = [8.4, Y + 2.8];
  ps('tin', a7 + 10, TRAZA, 16); car('tin', a7 + 2, 'suspenso'); B.gesto('tin', a7, v1(11));
  const ERG = z2('GES-tin-E14-2-erguido'), ERGL = z2('GES-tin-E14-2-erguido-levanta'), ERGA = z2('GES-tan-E14-2-erguida'), fE = 1300;          // del banco, tal cual; fE: de tendido a erguido (partitura, tramo 7, `cuerpos`)
  for (let f = v0(11) + 12; f < fE - 18; f += 7) G.tin.pose.push([f, LEVANTA, 'io'], [f + 4, TRAZA, 'io']);          // un punto por golpe de lápiz, tendido
  ps('tin', fE + 4, ERG, 16);          // se endereza
  for (let f = fE + 8; f < v1(11) - 2; f += 7) G.tin.pose.push([f, ERGL, 'io'], [f + 4, ERG, 'io']);          // sigue punteando, ya erguido
  ps('tin', v1(11) + 12, ERGL, 8); viveP('tin', ERGL, v1(11) + 12, t1(7) - 6, 20);          // se contiene con el lápiz en alto y se queda
  baja(g5.q.fin + 4, [5.9, Y + 1.3], 24); vive('duda', 'guardia', g5.q.fin + 28, v0(12) + 2, 22);
  const fT = v0(12) + 8; tamano(fT, [1.45 / RB, TOPE], 12, true); G.duda.pose.push([fT + 40, Z2.guardia, 'io']); vive('duda', 'guardia', fT + 40, t1(7) + 6, 24); humo(fT, t1(7) - 4, 9);          // humo lento, sin onda
  car('tan', a7 + 4, 'suspenso'); vive('tan', 'POS-vuelo-mira', K6b + 18, a7 + 2, 20); ps('tan', a7 + 22, 'POS-vuelo-frena', 14);          // Tan frena
  ps('tan', fE, ERGA, 14); vive('tan', ERGA, fE, t1(7), 22, 0.5);          // y queda erguida mirando al rival; la bufanda es parte de su dibujo y cuelga con el torso vertical; aquí no hay `B.estela`
  B.plano(a7, [a7, camC(5.5, 2.6, 19)], [t1(7), camC(5.6, 2.6, 20.5)]);

  // ================================================================ TRAMO 8 · parada 7: Tan aparta lo dibujado y queda la Vía Láctea; combo Tan, Tan, Tin; el rival cede un escalón al acabar la frase
  tramoCam(8);
  const a8 = t0(8), A8 = lugar.duda[1], C8 = a8 + 64, g8 = a8 + 4, K8a = par(v0(14) + 16), GAL = [0.9, Y + 2.9];          // contraste: lámina en el tercio izquierdo, Tin y Tan al centro, el rival a la derecha sobre negro
  vuelo('tin', a8 + 2, a8 + 24, [2.3, Y - 0.1], { pose: 'POS-vuelo-brazada', ti: 12, to: 0 }); car('tin', a8, 'eureka'); ps('tin', v0(13) + 56, 'POS-vuelo-2', 12); vive('tin', 'POS-vuelo-2', v0(13) + 56, K8a + 4, 14);
  G.tan.pose.push([g8, G.tan.pose.at(-1)[1]], [g8 + 5, { ...ERGA, aF: [60, 75], aB: [-45, -30] }, 'io'], [g8 + 16, Z2.saca, 'io'],          // viene erguida con los brazos abajo: los abre antes de sacar, para que las manos no se pierdan tras el cuerpo
    [g8 + 20, Z2.saca], [g8 + 28, Z2.colocaLamina, 'io'], [g8 + 40, Z2.colocaLamina], [g8 + 48, Z2.guardia, 'io']); B.gesto('tan', g8, g8 + 60); car('tan', g8, 'concentrado');
  mv('tan', g8 + 50, [lugar.duda[0] - 1.6, A8 - 0.25], 28); vive('tan', 'guardia', g8 + 78, K8a - 12, 16);
  vive('duda', 'guardia', a8 + 6, K8a - 6, 22);
  const JAB0 = MEDIDAS2.jab; MEDIDAS2.jab = 1.0 * 1.3 / TOPE; prep('tan', 'duda');          // rival en su tope: Tan pega desde una unidad, un poco más abajo, y las cabezas no se tocan
  const c1 = B.jab({ pega: 'tan', recibe: 'duda', k: K8a, fuerza: 1, aguanta: true, sinPlano: true });
  const c2 = B.jab({ pega: 'tan', recibe: 'duda', fuerza: 1, tras: c1, aguanta: true, sinPlano: true });
  MEDIDAS2.jab = JAB0;
  aT = c2.fin + 2; mv('tan', aT, [3.4, A8 + 1.0], 14); G.tan.pose.push([aT, Z2.jabSosten], [aT + 12, Z2['POS-escucha-1'], 'io']); vive('tan', 'POS-escucha-1', aT + 12, t0(9), 16);
  const K8b = par(aT + 30);
  vuelo('tin', K8b - 34, K8b - 8, sitio(lugar.duda[0], A8, TOPE), { ti: 0, to: 16 });
  const g7 = golpeTin(K8b, [lugar.duda[0] + 0.9, A8 + 0.25], [lugar.duda[0] + 1.2, A8 + 0.2], 36);          // despedido en horizontal
  tamano(v1(14) - 14, [CRECIDO], 14);          // cede un escalón, de 1,5 a 1,4, y termina con la frase
  { const f = g7.j.fin + 6; ps('tin', f + 2, 'POS-E08-carga', 4); ps('tin', f + 7, 'GES-tin-E08-4', 5, 'out'); }
  B.plano(a8, [a8, camC(5.4, 2.6, 26)], [C8 - 1, camC(5.5, 2.6, 27)]);          // la galaxia a medio cuadro y los tres pequeños delante
  B.plano(C8, [C8, camC(4.9, 2.4, 42)], [K8b - 30, camC(4.94, 2.4, 42)], [K8b - 8, camC(5.0, 2.4, 42, SUBE_GANCHO[8]), 'io'], [K8a + 62, camC(5.5, 2.4, 42, SUBE_GANCHO[8]), 'io'], [t1(8), camC(5.5, 2.4, 42, SUBE_GANCHO[8])]);

  // ================================================================ TRAMO 9 · paradas 8 y 9, en ráfaga: Tan coloca (Grupo Local, con Andrómeda real dentro); gancho de Tin y entra Laniakea; el rival vuelve a su tamaño
  tramoCam(9);
  const a9 = t0(9), g9 = a9 + 2, K9a = par(v0(15) + 40), K9b = par(v0(15) + 90), W0 = K9b + 46, GRU = [8.6, Y + 2.9];
  vuelo('tin', a9 + 4, a9 + 28, [3.6, Y - 0.2], { pose: V1N, to: 0 }); viveP('tin', V1N, a9 + 28, K9b - 42, 14);
  baja(a9 + 10, [lugar.duda[0], A8], 16); vive('duda', 'guardia', a9 + 26, K9a - 6, 16);
  G.tan.pose.push([g9, Z2['POS-escucha-1']], [g9 + 6, Z2.saca, 'io'], [g9 + 10, Z2.saca], [g9 + 18, Z2.colocaLamina, 'io'], [g9 + 26, Z2.colocaLamina], [g9 + 32, Z2.guardia, 'io']); B.gesto('tan', g9, K9b + 12);
  mv('tan', g9 + 8, [lugar.duda[0] - 1.65, A8 - 0.35], 22);
  prep('tan', 'duda'); const j9 = B.toque({ pega: 'tan', recibe: 'duda', k: K9a, modo: 'coloca', corre: 0.4, dist: 1.15 });
  aT = j9.fin + 1; mv('tan', aT, [4.7, A8 + 0.9], 14); G.tan.pose.push([aT, Z2.jabSosten], [aT + 12, Z2['POS-escucha-1'], 'io']); vive('tan', 'POS-escucha-1', aT + 12, W0 - 14, 14);
  vive('duda', 'guardia', j9.finRecibe + 2, K9b - 6, 16);
  vuelo('tin', K9b - 40, K9b - 8, sitio(lugar.duda[0], A8, CRECIDO), { ti: 0, to: 16 });
  const g9b = golpeTin(K9b, [lugar.duda[0] + 0.8, A8 + 0.2], [lugar.duda[0] + 1.0, A8], 34);
  tamano(g9b.q.fin + 2, [NORMAL], 12);          // de crecido a su tamaño, nunca menos
  // se acomodan para el tramo 10: Tan a la izquierda con la moneda, Tin en medio vuelto hacia él, el rival atrás a la derecha
  const PIE = Y + 1.0, XTAN = 4.4, XTIN = 5.9, XRIV = 7.9;
  mv('tin', g9b.j.fin + 4, [XTIN, PIE], 20); G.tin.mira.push([g9b.j.fin + 8, -1]); ps('tin', g9b.j.fin + 22, 'POS-escucha-1', 12); car('tin', g9b.j.fin + 8, 'curiosidad');
  mv('tan', g9b.j.fin + 2, [XTAN, PIE], 24); G.tan.pose.push([W0 - 8, Z2['POS-escucha-1']], [W0 - 2, Z2.saca, 'io'], [W0 + 6, Z2.saca], [W0 + 16, Z2['POS-escucha-1'], 'io']); B.gesto('tan', W0 - 6, t0(10) + 4);
  baja(g9b.q.fin + 16, [XRIV, PIE], 20);
  B.plano(a9, [a9, camC(5.8, 2.3, 35)], [t1(9), camC(6.1, 2.3, 35)]);

  // ================================================================ TRAMO 10 · la moneda y el único cruce: Tan saca la moneda y dobla la hoja; los tres pasan a trazo de cuaderno
  tramoCam(10);
  const a10 = t0(10), fM = v0(16) + 22, XS = [10.2, 1.5];          // fM: «Last jump.» y saca la moneda; XS: de dónde a dónde viaja el canto de la hoja
  ps('tan', fM + 8, 'GES-tan-E10-3', 10); car('tan', fM, 'curiosidad');
  const DOBLA = { ...Z2['GES-tan-E10-3'], aB: [128, 134], t: Z2['GES-tan-E10-3'].t + 6, lar: { ...Z2['GES-tan-E10-3'].lar, aB: 1.5 }, mano: { ...Z2['GES-tan-E10-3'].mano, aB: 'abierta' } };          // ajuste de plano del guion (no está en el banco): la mano libre lleva la hoja
  G.tan.pose.push([CRUCE[0] - 8, Z2['GES-tan-E10-3']], [CRUCE[0] + 2, DOBLA, 'io'], [CRUCE[1] - 4, { ...DOBLA, aB: [70, 60] }, 'io'], [CRUCE[1] + 12, Z2['GES-tan-E10-3b'], 'io']);          // «this coin is our galaxy»: tiende la palma
  vive('tan', 'GES-tan-E10-3b', CRUCE[1] + 12, t1(10) + 26, 22, 0.5);
  vive('tin', 'POS-escucha-1', a10 - 6, v1(16) - 60, 22, 0.8); asiente('tin', v1(16) - 52); vive('tin', 'POS-escucha-1', v1(16) - 40, t1(10) - 6, 20, 0.8);
  vive('duda', 'guardia', a10 + 2, t1(10) + 4, 24);
  for (const q of ['tin', 'tan', 'duda']) G[q].pos.push([CRUCE[1] + 30, [...lugar[q]]]);          // el cruce lee dónde está cada uno mientras pasa el canto
  B.cruce(CRUCE[0], CRUCE[1], { xs: XS });
  B.plano(a10, [a10, camC(6.0, 2.3, 55)], [CRUCE[0] - 32, camC(6.0, 2.3, 57), 'io'], [t1(10), camC(6.0, 2.3, 58)]);          // sin cortes ni fundidos en el segundo anterior y posterior al cruce

  // ================================================================ TRAMO 11 · el único remate: silencio, gancho de Tin, el rival choca contra la hoja e implosiona; Tan apoya la moneda; plano abierto, cifra y caminata; reacción
  tramoCam(11);
  const a11 = t0(11), K11 = par(a11 + 12), AP0 = K11 + 18, AP1 = v0(17), RX = v1(17);          // silencio total a11–K11; remate, choque e implosión; la moneda se apoya de AP0 a AP1; reacción desde RX
  G.tin.mira.push([a11, 1]); car('tin', a11, 'concentrado'); mv('tin', a11, sitio(XRIV, lugar.duda[1], NORMAL), 5);
  prep('tin', 'duda'); const jr = B.ganchoAscendente({ pega: 'tin', recibe: 'duda', k: K11, sinPlano: true });
  const REPOSO = [8.4, Y + 2.3, -1.6], fC = jr.L + 8, npR = G.duda.pose.length; B.consecuencia('quedaAtras', jr, { a: REPOSO, escala: PEQUENO, dura: 30, vueltas: 0 });
  G.duda.pose.splice(npR); G.duda.pose.push([jr.L + 8, Z2.rVuela, 'io'], [jr.L + 22, Z2.rVuela]);
  G.duda.pos.splice(-2); G.duda.pos.push([jr.L, jr.desde], [fC, REPOSO, 'out'], [jr.L + 30, REPOSO]);          // sale despedido y en 8 fotogramas choca contra la hoja
  G.duda.escala.splice(-2); G.duda.escala.push([fC, NORMAL], [fC + 6, PEQUENO, 'in']);          // llega con su tamaño e implosiona en 6 fotogramas: no se aleja encogiéndose
  G.duda.pose.push([jr.L + 56, Z2['POS-rival-encogido'], 'io']);
  en(fC, () => m.marca('choque')); en(fC + 1, () => m.marca('implosion'));
  G.tin.pose.push([jr.fin + 4, Z2['POS-espera-1-aire'], 'io']); mv('tin', jr.fin + 2, [XTIN - 0.14, PIE], 24);          // vuelve a su sitio y cede medio paso más
  ps('tin', AP1 + 24, E05N, 22); car('tin', AP1 + 4, 'sorpresa_suave'); viveP('tin', E05N, AP1 + 24, t1(11) + 2, 24);
  const AGACHA = { ...Z2['GES-tan-E10-3'], t: 40, col: 20, c: 14, aF: [52, 40], lar: { ...Z2['GES-tan-E10-3'].lar, aF: 1.3 } };          // ajuste de plano del guion (no está en el banco): se agacha a apoyar la moneda
  G.tan.pose.push([AP0, Z2['GES-tan-E10-3b']], [AP0 + 6, AGACHA, 'io'], [AP1, AGACHA], [AP1 + 26, E05A, 'io']); car('tan', AP1 + 8, 'sorpresa_suave'); viveP('tan', E05A, AP1 + 26, t1(11) + 2, 26);
  { const bt = lugar.tin, bn = lugar.tan;          // reacción: suben la mirada y dan medio paso atrás, Tan dos o tres fotogramas después
    G.tan.pos.push([AP1 + 8, [...bn]], [AP1 + 29, [bn[0] - 0.14, bn[1], bn[2]], 'io']); lugar.tan = [bn[0] - 0.14, bn[1], bn[2]]; }
  const ABRE = [8.6, 1.9];
  B.plano(a11, [a11, camC(6.6, 2.1, 40)], [fC, camC(6.6, 2.1, 40)], [AP1 - 1, camC(6.6, 2.1, 40, 110), 'io'],          // tras el choque el encuadre sube 110 px: la moneda apoyada queda por encima del subtítulo
    [2130, camC(ABRE[0], ABRE[1], 18), 'io'], [RX - 1, camC(ABRE[0], ABRE[1], 18)]);          // con la moneda en la hoja el plano se abre

  // ================================================================ TRAMO 12 · cierre con voz: los dos juntos, el relevo del lápiz de Tin a Tan a la vista y la pregunta nueva. El rival, pequeño, sigue ahí y solo al final sale flotando del cuadro
  tramoCam(12);
  const a12 = t0(12), R = 2318, LZ = t0(13) + 46;          // R: el lápiz pasa de mano; LZ: Tan lo suelta
  // línea 18: Tan habla hacia la hoja; Tin escucha y al final asiente
  ps('tan', a12 + 12, 'POS-espera-2', 10); car('tan', a12 + 6, 'calma'); vive('tan', 'POS-espera-2', a12 + 12, 2296, 22, 0.7);
  ps('tin', a12 + 14, 'POS-escucha-1', 12); car('tin', a12 + 6, 'calma'); ps('tin', 2262, 'POS-escucha-asiente', 7); ps('tin', 2272, 'POS-escucha-1', 8);
  // línea 19: Tin entra en E31 y pasa el lápiz, despacio y completo
  ps('tin', 2298, E31N, 18);
  const DA = { ...E31N, aF: [-88, -92], lar: { ...E31N.lar, aF: 1.2 } }, TOMA = { ...E31A, aF: [92, 88], lar: { ...E31A.lar, aF: 1.2 } };          // ajuste de plano del guion: Tin lo pasa hacia atrás y Tan lo recibe adelante
  G.tin.pose.push([2304, E31N], [R - 3, DA, 'io'], [R + 12, DA], [2344, E31N, 'io']); G.tan.pose.push([2306, Z2['POS-espera-2']], [R - 2, TOMA, 'io'], [R + 12, TOMA], [2344, Z2['POS-espera-2'], 'io']);
  B.lapiz('tin', 'aF', 26, R - 1); B.lapizSuelto({ f0: R, f1: R + 8, de: 'tin', a: 'tan', arco: 0.5, vueltas: 0.5 }); B.lapiz('tan', 'aF', R + 9, LZ - 1);
  B.relevo(0, 25); B.relevo(R, 1e9);
  viveP('tin', E31N, 2344, 2394, 24);
  // línea 20: Tan entra en E31 con la pregunta nueva; Tin reacciona
  car('tan', v0(20) + 2, 'curiosidad'); ps('tan', 2396, E31A, 12); viveP('tan', E31A, 2396, LZ - 30, 26); ps('tan', LZ - 14, 'POS-escucha-1', 10);
  ps('tin', 2402, 'POS-escucha-reacciona', 10); vive('tin', 'POS-escucha-reacciona', 2402, LZ, 20, 0.7);          // la reacción de Tin se monta sobre el final del gesto de Tan: los dos cuerpos a la vez mueven más del 2 % del cuadro y cortan la racha quieta del tramo
  // el rival no sale (orden del Motor, sexta pasada): queda atrás y pequeño, en la marca del choque, y se va con la hoja en el plano final

  // ================================================================ TRAMO 13 · plano final, sin voz: Tan lanza el lápiz y los dos lo siguen con el cuerpo; una sola rampa de alejamiento
  tramoCam(13);
  ps('tan', LZ - 4, 'POS-lanza-abierto-carga', 8); ps('tan', LZ, 'POS-lanza-abierto-suelta', 4, 'out'); car('tan', LZ - 8, 'concentrado'); car('tan', LZ + 2, 'calma');          // la mano libre se queda delante: en el latigazo no se pierden las dos manos a la vez
  B.lapizSuelto({ f0: LZ, f1: LZ + 36, de: 'tan', a: { ancla: 'tan', r: [46, 21] }, tam: [1.0, 2.2], vueltas: 3, sale: true });
  en(LZ, () => m.marca('firma_lanza'));
  ps('tin', LZ + 10, 'POS-sigue-lapiz', 8); ps('tan', LZ + 14, 'POS-sigue-lapiz', 10); vive('tin', 'POS-sigue-lapiz', LZ + 10, LZ + 74, 20, 0.7); vive('tan', 'POS-sigue-lapiz', LZ + 14, LZ + 70, 24, 0.7);
  ps('tin', LZ + 90, 'POS-espera-2', 12); B.ciclo('tin', 'CIC-espera-2', LZ + 90, N); ps('tan', LZ + 86, 'POS-espera-2', 12); B.ciclo('tan', 'CIC-espera-2', LZ + 86, N, { desfase: 14 });
  B.plano(RX, [RX, camC(6.1, 1.75, 52)], [a12 - 1, camC(6.1, 1.75, 52)]);          // reacción
  B.plano(a12, [a12, camC(5.75, 1.45, 49)], [2425, camC(5.85, 1.5, 52)], [2490, camC(6.15, 1.8, 40)], [2530, camC(6.4, 2.0, 34)], [2585, camC(9.6, 6.8, 15)], [N, camC(11.54, 15.9, 15), 'lin']);          // salida a velocidad constante (≈ 10,5 px por fotograma): la cabeza del rival mide 10 px y el control no admite más de 1,2 radios por fotograma          // medido con imagen: a 15 % el dibujo mueve menos del 2 % del cuadro y el control lo cuenta como imagen quieta; por eso el alejamiento grande va al final (f2530–f2585), con los cuerpos todavía grandes
           // empuje lento; después una sola rampa que se aleja y sube a la derecha, por donde se va el lápiz: lo dibujado sale por abajo a la izquierda y queda la hoja sola
  B.salida('tin', 2566, N); B.salida('tan', 2566, N); B.salida('duda', 2566, N);          // el rival, pequeño, sale con la hoja

  // ================================================================ LÁMINAS (lo real y lo dibujado). Antes del cruce, como en la v1: trazo de siempre sobre el negro del espacio
  const mano = () => { const p = B.personajes.tan.manoMundo; return [p.x, p.y + 0.16]; }; let suelta = null;
  const tierraK = [[tL0, TP[0], TP[1], T0], [tL1, PX[0] - 0.3, PX[1], T0 / RAZON], [e0, PX[0] - 0.3, PX[1], T0 / RAZON], [e0 + 12, PX[0] - 0.3, PX[1], 0]];
  B.lamina({ nombre: 'tierra', imagen: tierra,
    pos: f => { if (f <= s0) { suelta = mano(); return suelta; } if (f < tL0) { const u = u01(f, s0, s1), h = suelta || TP; return [mez(h[0], TP[0], u), mez(h[1], TP[1], u)]; } const c = kf(tierraK, f); return [c[1], c[2]]; },
    tam: f => f < g0 + 8 ? 0 : f < tL0 ? mez(0.13, T0, u01(f, s0, s1)) : kf(tierraK, f)[3] });
  L(3, 'andromeda_real', andromedaR, [[K9a + 6, 9.9, Y + 4.0, 0.2], [K9a + 22, 9.9, Y + 4.0, 2.0], [K9b - 2, 9.9, Y + 4.0, 2.0], [K9b + 8, 9.9, Y + 4.0, 0]], { tipo: 'real', z: -2.3, mascara: 0.75 });
  L(4, 'jupiter', jupiter, [[jEntra - 8, 10.0, JP[1], J0], [jEntra + 34, JP[0], JP[1], J0], [tL0, JP[0], JP[1], J0], [tL1, PX[0], PX[1], J0 / RAZON], [e0, PX[0], PX[1], J0 / RAZON], [e0 + 12, PX[0], PX[1], 0]]);
  const solK = L(4, 'sol', solSuave, [[tL0 + 20, 10.1, SOL[1], J0], [tL1 + 36, SOL[0], SOL[1], J0], [e0, SOL[0], SOL[1], J0], [e1f, 3.75, Y + 4.4, J0 / 7], [S0 - 4, 3.75, Y + 4.4, J0 / 7], [S0 + 6, 3.75, Y + 4.4, 0]]);
  const estK = L(5, 'estrella', estrella, [[e0, 11.9, Y + 3.0, 6.6], [e1f, 8.8, Y + 3.0, 6.6], [fEst, 8.8, Y + 3.0, 6.6], [fEst + 8, 8.8, Y + 3.0, 0.5], [fEst + 12, 8.8, Y + 3.0, 0]]);          // la estrella queda a más de un radio de cabeza del rival; al terminar la ventana quieta (f990) se hace punto en su sitio, como antes Júpiter y el Sol, mientras Tan suelta al rival: no vuela contra el disco
  L(5, 'nube_de_oort', oort, [[v0(11) + 6, 4.3, Y + 2.2, 0.3], [v1(11) - 6, OORT[0], OORT[1], 9.0], [g8 + 16, OORT[0], OORT[1], 9.0], [g8 + 44, OORT[0], OORT[1], 0.4], [g8 + 50, OORT[0], OORT[1], 0]]);
  L(5, 'grupo_local', grupo, [[g9 + 10, 5.6, Y + 3.2, 0.3], [g9 + 44, GRU[0], GRU[1], 5.6], [K9b + 4, GRU[0], GRU[1], 5.6], [K9b + 40, GRU[0], GRU[1], 0.5], [K9b + 50, GRU[0], GRU[1], 0]]);
  L(6, 'laniakea', laniakea, [[K9b + 4, GRU[0], GRU[1], 0.5], [K9b + 44, GRU[0], GRU[1], 9.0], [a10 - 1, GRU[0], GRU[1], 9.0], [a10, 6.0, Y + 2.6, 2.4]]);          // en el corte al plano de la moneda queda pequeña, al fondo
  L(9, 'sistema_solar_real', sistemaR, [[S0, 2.5, Y + 3.2, 0.3], [S0 + 48, 4.4, Y + 2.6, 12], [a7 + 6, 4.4, Y + 2.6, 12], [a7 + 56, OORT[0], OORT[1], 0.6], [a7 + 66, OORT[0], OORT[1], 0]], { tipo: 'real', z: -4, mascara: 0.55 });
  L(9, 'via_lactea_real', galaxiaR, [[g8 + 16, 2.2, Y + 3.3, 0.3], [g8 + 50, GAL[0], GAL[1], 7.0], [g9 + 10, GAL[0], GAL[1], 7.0], [g9 + 26, GAL[0], GAL[1], 1.2], [g9 + 54, GRU[0], GRU[1], 0.3], [g9 + 60, GRU[0], GRU[1], 0]], { tipo: 'real', z: -4, mascara: 0.7 });
  L(9, 'webb_real', webbR, [[W0, 4.9, Y + 2.9, 0.3], [a10, 6.0, Y + 2.4, 8.5]], { tipo: 'real', z: -4, mascara: 0.6 });
  for (const l of LAM.sort((x, y) => x.capa - y.capa)) B.lamina({ nombre: l.nombre, imagen: l.imagen, tipo: l.o.tipo || 'dibujado', z: l.o.z ?? -2.4, mascara: l.o.mascara ?? 0.6, pos: l.o.pos || (f => { const c = kf(l.claves, f, l.o.lin) || l.claves[0]; return [c[1], c[2]]; }), tam: f => { const c = kf(l.claves, f, l.o.lin); return c ? c[3] : 0; } });
  // la onda del rival al crecer (tramo 5): un aro de tinta clara que se abre y se apaga; sin destello
  { const aro = m.lienzo(256, 256, g => { g.strokeStyle = crema; g.lineWidth = 5; g.beginPath(); g.arc(128, 128, 112, 0, 7); g.stroke(); });          // aro fino y a 3/4 de opacidad: al pasar por la caja del rival bajaba su contraste a 3,07:1 (f900)
    const l = B.lamina({ nombre: 'onda_del_rival', imagen: aro, z: -1.4, pos: () => [3.0, A + 1.3], tam: f => { if (f < fR || f > fR + 16) return 0; const u = (f - fR) / 16; l.malla.material.opacity = 0.75 * (1 - u * u); return mez(0.5, 4.4, Math.sqrt(u)); } }); }

  // ---------------------------------------------------------------- después del cruce: todo lo que se ve va por delante de la hoja (`orden`)
  const canto = f => XS[0] + (XS[1] - XS[0]) * Math.min(1, Math.max(0, (f - CRUCE[0]) / (CRUCE[1] - CRUCE[0])));
  const XPL = 2.95;          // el pliegue que deja el doblez
  { const raya = m.lienzo(8, 2048, g => { g.strokeStyle = '#6B5A3E'; g.globalAlpha = 0.55; g.lineWidth = 3; g.setLineDash([46, 9]); g.beginPath(); g.moveTo(4, 0); g.lineTo(4, 2048); g.stroke(); });
    B.lamina({ nombre: 'pliegue_del_doblez', imagen: raya, z: -1.86, orden: 2, pos: f => { let top = f >= RX ? Y + 4.6 : Y + 6.5; if (f > AP0 + 2 && f < RX) { const p0 = window.proyecta(XPL, Y, -1.86), p1 = window.proyecta(XPL, Y + 1, -1.86); top = Math.min(top, Y + (380 * m.H / 1080 - p0[1]) / (p1[1] - p0[1])); } return [XPL, top - 0.09 * 128]; },          // no toca la tarjeta de la cifra (arriba a la izquierda, hasta y = 145 de 1080)
      tam: f => f >= CRUCE[0] && canto(f) <= XPL ? 0.09 : 0 }); }
  { const arr = m.lienzo(256, 256, g => { g.translate(128, 128); g.strokeStyle = tinta; g.lineCap = 'round'; for (let i = 0; i < 13; i++) { const a = i * 0.483 + (i % 3) * 0.11, r0 = 62 + (i % 4) * 7, r1 = 96 + ((i * 7) % 5) * 6; g.lineWidth = 3 + (i % 2) * 2; g.beginPath(); g.moveTo(Math.cos(a) * r0, Math.sin(a) * r0); g.lineTo(Math.cos(a + 0.09) * (r0 + r1) / 2, Math.sin(a + 0.09) * (r0 + r1) / 2); g.lineTo(Math.cos(a - 0.05) * r1, Math.sin(a - 0.05) * r1); g.stroke(); } });
    B.lamina({ nombre: 'marca_del_choque', imagen: arr, z: -1.86, orden: 3, pos: f => [REPOSO[0] + (f < fC + 8 ? Math.sin(f * 2.4) * 0.03 : 0), REPOSO[1] + 0.3], tam: f => f < fC ? 0 : mez(0.3, 1.4, u01(f, fC, fC + 4)) }); }          // la hoja se arruga donde choca y la marca se queda
  // la moneda: en la mano de Tan solo en el plano cerrado del tramo 10; tras el remate Tan la apoya en la hoja y desde ahí es un objeto propio
  // que conserva su tamaño EN PANTALLA (≈ 13 % del alto) aunque el plano se abra: todo se achica menos la unidad de medida. No vuelve a la mano.
  const XM = XTAN + 0.65, YM = PIE - 0.25, PXM = 140;          // dónde se apoya: delante de Tan, con el borde de arriba un poco por debajo de los pies
  let mFija = null; const enHoja = f => { if (f >= t0(13)) { if (mFija == null) mFija = Math.max(0.3, PXM * m.H / 1080 / ppu(XM, YM, -0.3)); return mFija; } return Math.max(0.3, PXM * m.H / 1080 / ppu(XM, YM, -0.3)); };          // desde el plano final conserva su tamaño EN LA HOJA y se aleja con todo lo demás
  const tamM = f => f < fM ? 0 : f < fM + 8 ? mez(0.08, 0.5, u01(f, fM, fM + 8)) : f <= AP0 ? 0.5 : mez(0.5, enHoja(f), u01(f, AP0, AP1));
  if (moneda) { let m0 = null;
    B.lamina({ nombre: 'moneda', imagen: moneda, z: -0.3, orden: 6, tam: tamM,
      pos: f => { const p = B.personajes.tan.manoMundo, h = [p.x, p.y + 0.14]; if (f <= AP0) { m0 = h; return h; } const d = [XM, YM - tamM(f) / 2], u = u01(f, AP0, AP1), o = m0 || h; return [mez(o[0], d[0], u), mez(o[1], d[1], u)]; } }); }
  // la caminata: el recorrido se dibuja a lápiz desde la moneda y una figura lo recorre paso a paso (dos claves alternadas)
  const RX1 = 18.0, RY = PIE - 0.55, fW = 2070;
  { const ruta = m.lienzo(2048, 24, g => { g.strokeStyle = tinta; g.globalAlpha = 0.8; g.lineWidth = 5; g.setLineDash([26, 20]); g.beginPath(); g.moveTo(0, 12); g.lineTo(2048, 12); g.stroke(); });
    const x0 = f => XM + tamM(f) / 2 + 0.12, x1 = f => mez(x0(f) + 0.1, RX1, u01(f, fW, fW + 30));
    B.lamina({ nombre: 'recorrido', imagen: ruta, z: -1.85, orden: 3, pos: f => [(x0(f) + x1(f)) / 2, RY], tam: f => f < fW ? 0 : x1(f) - x0(f) }); }
  const xW = f => mez(6.5, 8.6, (f - fW - 14) / (t1(12) - fW - 14));          // despacio: sigue a la vista en el plano cerrado del tramo 12
  [camina1, camina2].forEach((im, i) => { if (im) B.lamina({ nombre: 'caminante_' + (i + 1), imagen: im, z: -1.84, orden: 4, pos: f => [xW(f), RY + 0.3], tam: f => f >= fW + 14 && Math.floor(f / 7) % 2 === i ? 0.58 : 0 }); });

  for (const q of ['tin', 'tan']) { G[q].cara.sort((x, y) => x[0] - y[0]); G[q].mira.sort((x, y) => x[0] - y[0]); }
  const caras = ['concentrado', 'curiosidad', 'eureka', 'sorpresa', 'sorpresa_suave', 'suspenso', 'calma'].flatMap(c => ['tin_' + c, 'tan_' + c]);
  // ---------------------------------------------------------------- fuego (pedido A4): llamas del canal en el borde del Sol y de la estrella gigante. Entran con el astro desde fuera del cuadro,
  // van por detrás del disco (solo asoman las lenguas) y se achican con él; del lado del rival son más cortas. El humo sigue como estaba.
  const FU = fuegoPlano(m, 7001), CORONAS = [];
  const altoLlama = (c, f) => { const k = kf(c.claves, f); if (!k || k[3] <= 0.05 || f >= c.f1) return 0; return k[3] / 2 * c.alto * (1 + 0.1 * Math.sin(f * 0.55 + c.fase)) * (1 - u01(f, c.f1 - 30, c.f1)); };          // alto de cada lengua, en unidades: proporcional al radio del astro (0 = apagada; así el motor deja rastro solo cuando hay llama)
  const corona = (claves, { n, a0, a1, alto, corto = null, f1 }) => { for (let i = 0; i < n; i++) { const ang = mez(a0, a1, i / n), c = { claves, ang, f1, fase: i * 1.7 }; c.o = FU.llama(0, 0, -2.41, f => altoLlama(c, f)); c.o.renderOrder = -200; CORONAS.push(Object.assign(c, { alto: alto * (0.78 + 0.44 * ((i * 7) % 5) / 4) * (corto && Math.cos(ang - corto[0]) > 0.5 ? corto[1] : 1) })); } };
  if (sol) corona(solK, { n: 12, a0: 0.26, a1: 0.26 + 2 * Math.PI, alto: 0.5, corto: [Math.PI, 0.5], f1: e1f });
  if (estrella) corona(estK, { n: 13, a0: Math.PI - 1.15, a1: Math.PI + 1.15 + 2.3 / 13, alto: 0.2, f1: 1e9 });
  const coronas = f => { for (const c of CORONAS) { if (!c.o.visible) continue; const k = kf(c.claves, f), h = altoLlama(c, f), d = k[3] / 2 * 0.9 + 0.6 * h;          // `FU.cuadro` ya decidió si se ve y qué dibujo toca; aquí solo se coloca alrededor del disco
    c.o.scale.set(h, h, 1); c.o.position.set(k[1] + Math.cos(c.ang) * d, k[2] + Math.sin(c.ang) * d, -2.41); c.o.rotation.set(0, 0, c.ang - Math.PI / 2); } };
  // medida para el control: qué lámina pisa el rótulo de la composición (arriba a la izquierda, x 60–800, y 40–340 a 1920, con 40 px de margen) mientras hay rótulo
  const ROTULOS = [[1128, 1244], [1339, 1433], [1440, 1720], [2043, 2186]], BAJO = {}, VIA = { entra: null, sale: null, ancho40: [null, null] };
  const rotulos = f => { const k = m.W / 1920, R = [20 * k, 0, 840 * k, 380 * k], hay = ROTULOS.some(r => f >= r[0] && f <= r[1]);
    for (const l of LAM) { const c = kf(l.claves, f, l.o.lin); if (!c || c[3] <= 0.03) continue; const p = l.o.pos ? l.o.pos(f) : [c[1], c[2]], z = l.o.z ?? -2.4, a = window.proyecta(p[0], p[1], z), rr = Math.abs(window.proyecta(p[0] + c[3] / 2, p[1], z)[0] - a[0]);
      if (l.nombre === 'via_lactea_real' && a[0] + rr > 0 && a[0] - rr < m.W && a[1] + rr > 0 && a[1] - rr < m.H) { if (VIA.entra == null) VIA.entra = f; VIA.sale = f; if (2 * rr >= 40 * k) { if (VIA.ancho40[0] == null) VIA.ancho40[0] = f; VIA.ancho40[1] = f; } }
      if (!hay) continue; const qx = Math.max(R[0], Math.min(a[0], R[2])), qy = Math.max(R[1], Math.min(a[1], R[3]));
      if (Math.hypot(a[0] - qx, a[1] - qy) < rr) { const b = BAJO[l.nombre] = BAJO[l.nombre] || [f, f]; b[1] = f; } }
    if (f === N - 1 && window.MEDIDAS) Object.assign(window.MEDIDAS, { bajo_rotulo: BAJO, via_lactea_en_cuadro: VIA }); };
  // tramo 13: al alejarse, el trazo de cuaderno engorda y la segunda línea se separa para que la doble línea se siga leyendo (animación, v3)
  const gruesoFinal = f => f < 2490 ? 1 : f < 2530 ? mez(1, 1.25, u01(f, 2490, 2530)) : mez(1.25, 2.3, u01(f, 2530, 2585));
  const GU = B.cerrar(N, caras), cc = GU.cadaCuadro, ex = GU.extra;
  GU.extra = (id, f) => { const o = ex(id, f); if (o && f >= 2490 && o.boceto !== undefined && o.boceto !== null) { const gf = gruesoFinal(f); o.grueso = (o.grueso || 1) * gf; o.separa = gf * 1.25; } return o; };
  HOOK.sort((x, y) => x[0] - y[0]);
  GU.cadaCuadro = (S_, dS, f) => { cc(S_, dS, f); FU.cuadro(f); coronas(f); rotulos(f); for (const h of HOOK) if (h[0] === f) h[1](); };
  return GU;
}
