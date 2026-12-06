// TIN-EN-L-001 «Size Comparison of the Universe» (piloto del universo, 2026-12-05). Largo en 16:9 (FORMATO=16x9), 2517 fotogramas.
// Receta: proyectos/2026-12-05_tin_y_tan_size_comparison_of_the_universe/receta.json. Un solo escenario sin suelo; cada parada es una
// comparación de láminas: lo real («donde estamos») y lo dibujado («la comparación») cambian con un gesto a la vista. Ocho momentos de golpe:
// 1 toque de Tan + gancho de Tin · 2–3 un gancho · 4 agarre y suelta · 5 gancho · 7 combo (Tan, Tan, Tin) · 8–9 un gancho · 10 remate.
// Fronteras de corte de los recortes (sin relevo del lápiz por ahora, orden del Motor): f749|750, f1379|1380, f1979|1980, f2039|2040.
import { banco2, cargarImagen, MEDIDAS2 } from '../jugadas2.js';

export const FICHA = { id: 'tin_en_l_001', entorno: 'patio_tienda_de_computadoras', paleta: 'b_noche_de_tinta', creado: '2026-12-05', estado: 'piloto' };

export async function guion(m) {
  const B = banco2(m), { G, Z2, lugar, ultimo } = B, Y = 60, RB = MEDIDAS2.rivalBase, NORMAL = 1.25 / RB, CRECIDO = 1.5 / RB, SEP = 1.95;
  const carga = n => cargarImagen(n).catch(() => null);
  const [tierraR, sistemaR, galaxiaR, webbR, andromedaR, tierra, jupiter, sol, estrella, oort, grupo, laniakea, marte, telescopio, coche, camioneta, sonda] = await Promise.all(
    ['_externos/tierra.jpg', '_externos/sistema_solar.jpg', '_externos/vialactea.jpg', '_externos/webb.jpg', '_externos/andromeda.jpg',
      '/entornos_dibujados/espacio/tierra.png', '/entornos_dibujados/espacio/jupiter.png', '/entornos_dibujados/espacio/sol.png', '/entornos_dibujados/espacio/estrella_gigante.png',
      '/entornos_dibujados/espacio/nube_de_oort.png', '/entornos_dibujados/espacio/grupo_local.png', '/entornos_dibujados/espacio/laniakea.png', '/entornos_dibujados/espacio/marte.png',
      '_externos/telescopio_hexagonal.png', '_externos/descapotable_maniqui.png', '_externos/camioneta_angular.png', '_externos/sonda_disco.png'].map(carga));
  B.espacio();
  const atenua = (img, s) => { if (!img) return img; const c = document.createElement('canvas'); c.width = img.width; c.height = img.height; const g = c.getContext('2d'); g.filter = `saturate(${s})`; g.drawImage(img, 0, 0); return c; };
  const solSuave = atenua(sol, 0.5);          // un solo acento (fotografía, bloque A): el fucsia del rival es identidad; el amarillo del Sol se atenúa
  // ---------------------------------------------------------------- ayudas del guion
  const sm = u => u * u * (3 - 2 * u), u01 = (f, a, b) => sm(Math.min(1, Math.max(0, (f - a) / (b - a)))), mez = (a, b, u) => a + (b - a) * u;
  const kf = (cl, f) => { if (f < cl[0][0]) return null; let i = cl.length - 1; if (f >= cl[i][0]) return cl[i]; for (i = 0; cl[i + 1][0] <= f; i++); const a = cl[i], b = cl[i + 1], u = sm((f - a[0]) / (b[0] - a[0])); return [f, mez(a[1], b[1], u), mez(a[2], b[2], u), mez(a[3], b[3], u)]; };
  const LAM = [];          // láminas: se crean al final, de la que va más arriba a la que va más al fondo
  const L = (capa, nombre, imagen, claves, o = {}) => { if (imagen) LAM.push({ capa, nombre, imagen, claves, o }); return claves; };
  const RG = [0.3, Y, -1.0], RG3 = [0.6, Y, -1.0], RA = [1.3, Y + 3.3, -1.0], TINH = [-1.3, Y - 1.1, -1.2], TANH = [-3.2, Y + 1.3, -0.5];
  const baja = (f, a = RG, d = 30) => { G.duda.pos.push([f, [...lugar.duda]], [f + d, a, 'io']); G.duda.pose.push([f, Z2.flota], [f + d, Z2.guardia, 'io']); lugar.duda = [...a]; B.estados.duda = 'guardia'; ultimo.duda = f + d; };
  const ir = (q, f, a, d = 26, vuelo = null, fin = 'guardia', est = true) => { vuelo = vuelo || (d <= 20 ? 'planea' : 'vuelaB'); const ti = Math.min(10, Math.round(d * 0.4)), to = Math.min(12, Math.round(d * 0.45)); G[q].pos.push([f, [...lugar[q]]], [f + d, a, 'io']); G[q].pose.push([f, G[q].pose.at(-1)[1]], [f + ti, Z2[vuelo], 'io'], [f + d - to, Z2[vuelo]], [f + d, Z2[fin], 'io']); lugar[q] = [...a]; B.estados[q] = 'guardia'; ultimo[q] = f + d; if (est) B.estela(q, f, f + d - 3, [0, 0]); };
  const mece = (q, f0, f1, amp = 0.2) => { const b = lugar[q]; for (let f = f0 + 18, i = 1; f < f1 - 10; f += 18, i++) G[q].pos.push([f, [b[0] + (i % 2 ? 0.08 : -0.05), b[1] + (i % 2 ? amp : -amp * 0.2), b[2]], 'io']); G[q].pos.push([f1, [...b], 'io']); if (q !== 'duda') B.estela(q, f0, f1, [0.5, 1.5]); };
  const cam = (x, D, dy = 0) => B.c([x, -1.0], D, { h: Y + 2.4 + dy, ty: Y + 2.3 + dy, yP: 960, az: 0 });
  const golpeTin = (k, sube = [0.2, Y + 4.0], queda = RA, dura = 44) => { ultimo.tin = Math.max(ultimo.tin, k - 16); const j = B.ganchoAscendente({ pega: 'tin', recibe: 'duda', k, sinPlano: true }); const q = B.consecuencia('quedaEnElAire', j, { sube, queda: [queda[0], queda[1]], dura }); G.tin.pose.push([j.fin + 4, Z2.guardia, 'io']); return { j, q }; };

  // ================================================================ APERTURA (f0–f89): tono plano, el lápiz llega, Tan lo atrapa y se lo pasa a Tin
  const TAN0 = [-0.4, Y, -0.5], TIN0 = [TAN0[0] - SEP, Y, -1.2];
  B.coloca('duda', { x: 1.8, y: Y, z: -1.0, mira: -1, escala: NORMAL, cara: 'duda' });
  B.coloca('tan', { x: TAN0[0], y: TAN0[1], z: TAN0[2], mira: 1 });
  B.coloca('tin', { x: TIN0[0], y: TIN0[1], z: TIN0[2], mira: 1 });
  B.papel({ op: f => f < 6 ? 1 : 0 });
  B.papel({ z: -1.9, op: f => f >= 6 && f < 18 ? 1 : 0, mueve: f => [0, -444.6 - 9.4 * (f - 6) / 11] });          // apertura: la hoja se corre hacia abajo por detrás del sujeto (pasar la hoja). Un fundido dejaba al rival sin contraste o, si era corto, daba un salto de luz
  B.papel({ z: -1.9, op: f => f < C0 ? 0 : (f - C0) / (C1 - C0) });          // apertura: el fondo funde por detrás del sujeto; cierre: una sola rampa
  const S = { ancla: 'tan', r: [2.6, 5.4] };          // el lápiz llega y se va por encima del rival, sin tocarlo (firma 4.4)
  B.lapizSuelto({ f0: 6, f1: 16, de: S, bez: [{ ancla: 'tan', r: [2.0, 5.6] }, { ancla: 'tan', r: [0.5, 2.6] }], a: 'tan', tam: [1.7, 1.0], vueltas: -1 });
  G.tan.pose[0][1] = Z2.atrapaLapiz; G.tan.pose.push([15, Z2.atrapaLapiz], [18, Z2.guardia, 'out'], [21, Z2.recibeAtras, 'io'], [26, Z2.recibeAtras], [32, Z2.guardia, 'io']);
  G.tin.pose.push([17, Z2.guardia], [21, Z2.pasaLapiz, 'io'], [26, Z2.pasaLapiz], [32, Z2.guardia, 'io']);
  B.lapiz('tan', 'aF', 17, 21); B.lapizSuelto({ f0: 22, f1: 25, de: 'tan', a: 'tin', arco: 0.5, vueltas: 0.5 });
  ultimo.tan = 32; ultimo.tin = 32;
  L(9, 'tierra_real', tierraR, [[0, 1.0, Y - 3.0, 11], [228, 1.0, Y - 3.0, 11], [274, 0.2, Y - 11.0, 9], [278, 0.2, Y - 12, 0]], { tipo: 'real', z: -4 });

  // ================================================================ B1 · PARADA 1 (f90–f269): toque de Tan, gancho de Tin; la Tierra queda abajo
  const j1 = B.toque({ pega: 'tan', recibe: 'duda', k: 128, modo: 'coloca', corre: 1.0 });
  let aT = j1.fin + 3; const TAN1 = [-0.9, Y + 2.6, -0.5];
  G.tan.pos.push([aT, [...lugar.tan]], [aT + 8, [lugar.tan[0] - 1.0, Y + 0.4, -0.5], 'io'], [aT + 24, TAN1, 'io']); G.tan.pose.push([aT, Z2.jabSosten], [aT + 12, Z2.planea, 'io']); lugar.tan = [...TAN1]; ultimo.tan = aT + 24; B.estela('tan', aT + 4, aT + 24, [0, 0]);
  let a = j1.finRecibe + 2;
  a += 10; const TIN1 = [1.2, Y - 1.1, -1.2];          // Tin sale cuando Tan ya subió, y se echa a volar en 16 f (más corto, la cabeza salta)
  G.tin.pos.push([a, [...lugar.tin]], [a + 40, TIN1, 'io']); G.tin.pose.push([a, Z2.guardia], [a + 16, Z2.vuela, 'io'], [a + 28, Z2.vuela], [a + 40, Z2.vuelaSube, 'io'], [a + 50, Z2.guardia, 'io']); lugar.tin = [...TIN1]; ultimo.tin = a + 50; B.estados.tin = 'guardia'; B.estela('tin', a + 4, a + 38, [0, 0]);
  const p1 = golpeTin(224, [3.0, Y + 4.2], [3.6, Y + 2.6]);
  lugar.tin = [lugar.tin[0] - 0.9, lugar.tin[1], lugar.tin[2]];
  L(1, 'telescopio', telescopio, [[188, 5.4, Y + 9.4, 1.0], [262, 4.9, Y + 4.4, 1.0], [292, 4.6, Y - 4.9, 1.0], [293, 4.6, Y - 4.9, 0]], { tipo: 'objeto' });
  // ---------------------------------------------------------------- TRAMO 1 → 2 (f270–f497): vuelo; pasan el descapotable y, con Marte, la camioneta
  const FT = [-1.6, Y + 0.2, -1.2], FN = [-3.4, Y + 1.8, -0.5];
  ir('tin', 276, FT, 30, 'vuela', 'vuela'); ir('tan', 276, FN, 30, 'vuela', 'vuela');
  B.estela('tin', 306, 456, [3, 0]); B.estela('tan', 306, 482, [3, 0]);
  G.duda.pos.push([p1.q.fin + 2, [...lugar.duda]], [314, [3.9, Y + 1.8, -1.0], 'io']); lugar.duda = [3.9, Y + 1.8, -1.0]; mece('duda', 314, 464, 0.25);
  mece('tin', 306, 456, 0.14); mece('tan', 306, 482, 0.16);
  L(1, 'descapotable', coche, [[278, -11.2, Y - 1.0, 1.3], [356, 13.2, Y - 0.7, 1.3], [357, 13.2, Y - 0.7, 0]], { tipo: 'objeto' });
  if (marte) {
    const MK = [[352, 13.4, Y - 1.9, 2.4], [408, -3.2, Y - 2.1, 2.4], [438, -3.8, Y - 2.1, 2.4], [470, -11.8, Y - 2.2, 2.4], [471, -11.8, Y - 2.2, 0]];          // Marte pasa por debajo de la línea de vuelo y sale antes de que Tin baje: su óxido queda cerca del naranja de Tin (aviso del Creador)
    L(1, 'camioneta', camioneta, MK.map(c => [c[0], c[1], c[2] + 1.36, c[3] ? 0.75 : 0]), { tipo: 'objeto' }); L(2, 'marte', marte, MK, { tipo: 'objeto' });
  }
  baja(466, [0.9, Y, -1.0], 30); const TINW = [-4.4, Y - 1.0, -1.2]; ir('tin', 458, TINW, 30, 'vuela', 'planea', false); ir('tan', 484, [-1.2, Y, -0.5], 28, 'vuela');          // Tin frena hacia atrás sin estela (le pasaba por delante de la cara);          // Tin baja primero; Tan cruza después, por arriba
  // ================================================================ B1 · PARADAS 2 y 3 (f498–f749): el rival empuja; Tan coloca la Tierra dibujada, entra Júpiter; gancho y entra el Sol
  const e1 = B.toque({ pega: 'duda', recibe: 'tan', k: 522, modo: 'empuja', corre: 0.4 });
  G.duda.pos.push([e1.fin + 3, [...lugar.duda]], [e1.fin + 13, [...RG], 'io']); G.duda.pose.push([e1.fin + 3, Z2.empuja], [e1.fin + 11, Z2.guardia, 'io']); lugar.duda = [...RG]; ultimo.duda = e1.fin + 13; B.estados.duda = 'guardia';
  const g0 = e1.finRecibe + 4, LINEA = Y + 2.9, T0 = 0.5, J0 = T0 * 11.2, RAZON = 109 / 11.2, jEntra = g0 + 48;
  G.tan.pose.push([g0, Z2.guardia], [g0 + 6, Z2.saca, 'io'], [g0 + 10, Z2.saca], [g0 + 16, Z2.colocaLamina, 'out'], [g0 + 38, Z2.colocaLamina], [g0 + 46, Z2.guardia, 'io']);
  G.tan.pos.push([g0, [...lugar.tan]], [g0 + 46, [...lugar.tan]]); ultimo.tan = g0 + 46; B.estados.tan = 'guardia'; B.gesto('tan', g0 + 6, g0 + 48);
  const j2 = B.toque({ pega: 'tan', recibe: 'duda', k: jEntra + 30, modo: 'coloca', corre: 1.0 });
  aT = j2.fin + 3;
  G.tan.pos.push([aT, [...lugar.tan]], [aT + 10, [lugar.tan[0] - 0.7, Y + 1.5, -0.5], 'io'], [aT + 26, TANH, 'io']); G.tan.pose.push([aT, Z2.jabSosten], [aT + 12, Z2.planea, 'io']); lugar.tan = [...TANH]; ultimo.tan = aT + 24; B.estela('tan', aT + 4, aT + 24, [0, 0]);
  a = j2.finRecibe + 2; ir('tin', a + 8, TINH, 28, 'vuela');
  const p3 = golpeTin(a + 50);
  const t0 = p3.j.L + 4, t1 = t0 + 40, PX = [2.5, Y + 2.2], TP = [-0.6, LINEA], JP = [5.2, LINEA], s0 = g0 + 28, s1 = g0 + 38, e0 = 790, e1f = 830;          // e0–e1f: entra la estrella (parada 4)
  mece('tan', aT + 26, 838, 0.2); ir('tin', p3.j.fin + 8, TINH, 18);
  // ================================================================ B2 · PARADA 4 (f750–~f950): el Sol es un punto junto a la estrella; Tin agarra al rival y lo suelta a través de la lámina
  baja(756, RG, 30);
  const TINL = [-4.7, Y - 1.2, -1.2];
  ir('tin', 816, TINL, 20);          // Tin le deja el sitio a Tan
  ir('tan', 846, [-1.7, Y, -0.5], 18);
  const ag = B.agarra({ pega: 'tan', recibe: 'duda', k: 878, lanza: [0.6, Y + 3.8], queda: [2.9, Y + 3.6], dist: 1.22 });
  B.gesto('tan', 878, 962);
  ir('tan', ag.fin + 2, TANH, 20); mece('tan', ag.fin + 24, 1380, 0.2);
  ir('tin', ag.fin + 26, TINH, 18);
  // ================================================================ B2 · PARADA 5 (~f950–f1180): fondo real con la heliopausa; la sonda cruza; gancho
  baja(952, RG, 32);
  L(1, 'sonda', sonda, [[996, -10.6, Y + 4.8, 1.1], [1170, 12.6, Y + 5.1, 1.1], [1171, 12.6, Y + 5.1, 0]], { tipo: 'objeto' });
  const p5 = golpeTin(1160);
  ir('tin', p5.j.fin + 8, TINH, 16);
  // ================================================================ B2 · PARADA 6 (~f1180–f1379): Tin traza la Nube de Oort a puntos; el rival crece; no hay golpe
  G.tin.pose.push([1190, Z2.guardia], [1198, Z2.colocaLamina, 'io'], [1250, Z2.colocaLamina], [1260, Z2.guardia, 'io']); ultimo.tin = 1260; B.gesto('tin', 1190, 1264);
  B.crece('duda', 1300, [1.375 / RB, CRECIDO]);
  baja(1342, RG3, 32);
  // ================================================================ B3 · PARADA 7 (f1380–~f1670): Tan aparta lo dibujado y queda la Vía Láctea; combo Tan, Tan, Tin
  G.tan.pose.push([1380, Z2.planea], [1392, Z2.saca, 'io'], [1400, Z2.saca], [1408, Z2.colocaLamina, 'out'], [1436, Z2.colocaLamina], [1444, Z2.guardia, 'io']); B.gesto('tan', 1386, 1444);
  const TINP = [-4.4, Y - 1.0, -1.2]; ir('tin', 1400, TINP, 26, 'vuelaB', 'planea');
  ir('tan', 1444, [-1.4, Y, -0.5], 20, 'planea');
  const JAB0 = MEDIDAS2.jab; MEDIDAS2.jab = 0.87;          // rival crecido: un poco más de aire entre las cabezas (medido en seco)
  const c1 = B.jab({ pega: 'tan', recibe: 'duda', k: 1476, fuerza: 1, aguanta: true, sinPlano: true });
  const c2 = B.jab({ pega: 'tan', recibe: 'duda', fuerza: 1, tras: c1, aguanta: true, sinPlano: true });
  MEDIDAS2.jab = JAB0;
  a = c2.fin + 2; const TANH2 = [-2.9, Y + 2.6, -0.5], TIN7 = [-1.5, Y - 0.45, -1.2];
  G.tan.pos.push([a, [...lugar.tan]], [a + 16, TANH2, 'io']); G.tan.pose.push([a, Z2.jabSosten], [a + 12, Z2.planea, 'io']); lugar.tan = [...TANH2]; ultimo.tan = a + 16; B.estela('tan', a + 2, a + 16, [0, 0]);
  G.tin.pos.push([a + 6, [...TINP]], [a + 32, TIN7, 'io']); G.tin.pose.push([a + 6, Z2.planea], [a + 14, Z2.vuela, 'io'], [a + 16, Z2.vuela], [a + 32, Z2.vuelaSube, 'io'], [a + 44, Z2.guardia, 'io']); lugar.tin = [...TIN7]; B.estados.tin = 'guardia'; ultimo.tin = a + 44; B.estela('tin', a + 6, a + 30, [0, 0]);
  const p7 = golpeTin(a + 58, [1.0, Y + 3.4], [0.9, Y + 1.3]);          // queda bajo la tarjeta y fuera de la galaxia
  lugar.tin = [lugar.tin[0] - 0.9, lugar.tin[1], lugar.tin[2]];
  mece('tan', a + 18, 1668, 0.2); ir('tin', p7.j.fin + 8, TINH, 18); mece('duda', p7.q.fin + 2, 1794, 0.22);
  // ================================================================ B3 · PARADA 8 (~f1670–f1840): Tan sostiene la lámina del Grupo Local, Tin traza; Andrómeda real, dentro de la lámina
  ir('tan', 1670, [-2.4, Y + 1.5, -0.5], 20, 'planea');          // Tan no cruza: hace el gesto desde su lado y la lámina sale hacia el centro
  G.tan.pose.push([1692, Z2.guardia], [1698, Z2.saca, 'io'], [1704, Z2.saca], [1710, Z2.colocaLamina, 'out'], [1786, Z2.colocaLamina], [1794, Z2.guardia, 'io']); ultimo.tan = 1794; B.gesto('tan', 1692, 1794);
  G.tin.pose.push([1734, Z2.guardia], [1742, Z2.colocaLamina, 'io'], [1776, Z2.colocaLamina], [1786, Z2.guardia, 'io']); ultimo.tin = 1786;
  // ================================================================ B3 · PARADA 9 (~f1840–f1979): las dos galaxias son un trazo dentro de Laniakea; un solo gancho
  // la orden (momento 7): Tan frena al rival y lo coloca antes del gancho de Tin. Tin le deja el sitio, el rival baja y Tan lo toca
  ir('tin', 1790, [-4.4, Y - 1.0, -1.2], 20); baja(1796, RG3, 24);
  ir('tan', 1798, [-1.9, Y, -0.5], 20);
  const j8 = B.toque({ pega: 'tan', recibe: 'duda', k: 1842, modo: 'coloca', corre: 1.0, dist: 1.05 });
  aT = j8.fin + 3;
  G.tan.pos.push([aT, [...lugar.tan]], [aT + 10, [lugar.tan[0] - 0.7, Y + 1.5, -0.5], 'io'], [aT + 26, TANH, 'io']); G.tan.pose.push([aT, Z2.jabSosten], [aT + 12, Z2.planea, 'io']); lugar.tan = [...TANH]; ultimo.tan = aT + 24; B.estela('tan', aT + 4, aT + 24, [0, 0]);
  mece('tan', aT + 26, 2260, 0.2);
  ir('tin', 1900, TIN7, 20);
  const p9 = golpeTin(1940, [0.8, Y + 4.4], [1.9, Y + 3.5], 40);
  lugar.tin = [lugar.tin[0] - 0.9, lugar.tin[1], lugar.tin[2]];
  const cr2 = B.crece('duda', p9.q.fin + 4, [1.0, 0.86, 0.72]);          // el rival se desinfla: sale ya muy pequeño
  ir('tin', p9.j.fin + 8, TINH, 18);
  // ================================================================ LLAMADA (f1980–f2039) y B4 · PARADA 10 (f2040–f2517): el único remate, y el cierre
  G.tan.pose.push([2046, Z2.planea], [2058, Z2.saca, 'io'], [2066, Z2.saca], [2072, Z2.colocaLamina, 'out'], [2104, Z2.colocaLamina], [2112, Z2.planea, 'io']); B.gesto('tan', 2054, 2114);
  baja(Math.max(2066, cr2.fin + 4), RG3, 30); ir('tin', 2120, TIN7, 20);
  const k = 2200, jr = B.ganchoAscendente({ pega: 'tin', recibe: 'duda', k, sinPlano: true });
  const ATRAS = [5.4, Y + 4.6, -2.3], qa = B.consecuencia('quedaAtras', jr, { a: ATRAS, escala: 0.26, dura: 46 });
  G.tin.pose.push([jr.fin + 4, Z2.guardia, 'io']);
  const R = 2300, M0 = R - 36, C0 = 2310, C1 = 2485, N = 2517, V0 = R + 46;
  const TIN2 = [lugar.tin[0], Y + 0.2, -1.2], TAN2 = [TIN2[0] + SEP, Y + 0.2, -0.5];
  G.tan.pos.push([M0, [...lugar.tan]], [M0 + 20, [TAN2[0], Y + 2.7, -0.5], 'io'], [R - 2, TAN2, 'io']); lugar.tan = TAN2; G.tan.pose.push([R - 6, Z2.planea], [R, Z2.guardia, 'io']);
  G.tin.pos.push([M0, [...lugar.tin]], [R - 2, TIN2, 'io']); G.tin.pose.push([M0, Z2.guardia], [M0 + 5, Z2.vuelaB, 'io'], [R - 6, Z2.vuelaB], [R, Z2.guardia, 'io']); lugar.tin = TIN2;
  B.estela('tin', M0, R - 4, [0, 0]); B.estela('tan', M0, R - 4, [0, 0]);
  G.tin.pose.push([R + 3, Z2.pasaLapiz, 'io'], [R + 8, Z2.pasaLapiz], [R + 14, Z2.guardia, 'io']);
  G.tan.pose.push([R + 3, Z2.recibeAtras, 'io'], [R + 8, Z2.recibeAtras], [R + 12, Z2.lanzaCarga, 'io'], [R + 16, Z2.lanzaLapiz, 'out'], [R + 34, Z2.lanzaLapiz], [R + 42, Z2.guardia, 'io']);
  B.lapiz('tin', 'aF', 26, R + 3); B.lapizSuelto({ f0: R + 4, f1: R + 7, de: 'tin', a: 'tan', arco: 0.5, vueltas: 0.5 }); B.lapiz('tan', 'aF', R + 8, R + 16);
  B.lapizSuelto({ f0: R + 17, f1: R + 24, de: 'tan', bez: [{ ancla: 'tan', r: [0.16, 0.75] }, { ancla: 'tan', r: [2.41, 1.60] }], a: S, tam: [1.0, 1.7], vueltas: 1 });
  B.lapizSuelto({ f0: R + 25, f1: R + 40, de: S, a: { ancla: 'tan', r: [24, 12] }, tam: [1.7, 2.4], vueltas: 2, sale: true });
  B.relevo(0, 25); B.relevo(R + 4, 1e9);
  for (const [id, de, al, v] of [['tan', TAN2, [TAN2[0] + 21, Y + 3.4, -0.5], V0], ['tin', TIN2, [TIN2[0] + 22, Y + 0.9, -1.2], V0 + 6]]) {          // Tan sale primero y más alto; Tin detrás y más abajo
    G[id].pos.push([v, de], [v + 8, [de[0] + 0.5, de[1] + 0.1, de[2]], 'in'], [v + 100, al]); G[id].pose.push([v, Z2.guardia], [v + 8, id === 'tin' ? Z2.vuelaB : Z2.planea, 'io']); lugar[id] = al; ultimo[id] = v + 100;          // la cámara se aleja hasta el final: salen más lejos que el borde del último fotograma
    B.estela(id, v, Math.min(v + 100, C1 - 31), [0, 0]); B.salida(id, v + 20, 1e9);
  }
  // ================================================================ LÁMINAS (lo dibujado y lo real), de arriba hacia el fondo
  const mano = () => { const p = B.personajes.tan.manoMundo; return [p.x, p.y + 0.16]; }; let suelta = null;
  const tierraK = [[t0, TP[0], TP[1], T0], [t1, PX[0] - 0.36, PX[1], T0 / RAZON], [e0, PX[0] - 0.36, PX[1], T0 / RAZON], [e0 + 12, PX[0] - 0.36, PX[1], 0]];
  B.lamina({ nombre: 'tierra', imagen: tierra,
    pos: f => { if (f <= s0) { suelta = mano(); return suelta; } if (f < t0) { const u = u01(f, s0, s1), h = suelta || TP; return [mez(h[0], TP[0], u), mez(h[1], TP[1], u)]; } const c = kf(tierraK, f); return [c[1], c[2]]; },
    tam: f => f < g0 + 8 ? 0 : f < t0 ? mez(0.14, T0, u01(f, g0 + 8, g0 + 20)) : kf(tierraK, f)[3] });
  L(3, 'andromeda_real', andromedaR, [[1746, 5.7, Y + 3.3, 0.2], [1766, 5.7, Y + 3.3, 2.6], [1846, 5.7, Y + 3.3, 2.6], [1858, 5.7, Y + 3.3, 0]], { tipo: 'real', z: -2.3, mascara: 0.75 });
  L(4, 'jupiter', jupiter, [[jEntra - 8, 14.0, LINEA, J0], [jEntra + 32, JP[0], JP[1], J0], [t0, JP[0], JP[1], J0], [t1, PX[0], PX[1], J0 / RAZON], [e0, PX[0], PX[1], J0 / RAZON], [e0 + 12, PX[0], PX[1], 0]]);
  L(4, 'sol', solSuave, [[t0 + 4, 15.2, Y + 2.3, J0], [t1 + 6, 5.9, Y + 2.3, J0], [e0, 5.9, Y + 2.3, J0], [e1f, 2.3, Y + 2.4, J0 / 7], [898, 2.3, Y + 2.4, J0 / 7], [908, 2.3, Y + 2.4, 0]]);
  L(5, 'estrella', estrella, [[e0, 14.6, Y + 2.7, 6.6], [e1f, 5.7, Y + 2.7, 6.6], [900, 5.7, Y + 2.7, 6.6], [950, 16.6, Y + 3.2, 6.6], [951, 16.6, Y + 3.2, 0]]);
  L(5, 'nube_de_oort', oort, [[1196, 2.4, Y + 2.6, 0.3], [1250, 2.4, Y + 2.6, 9.5], [1396, 2.4, Y + 2.6, 9.5], [1432, 2.4, Y + 2.6, 0.4], [1440, 2.4, Y + 2.6, 0]]);
  L(5, 'grupo_local', grupo, [[1702, -1.6, Y + 2.9, 0.3], [1728, 4.4, Y + 2.8, 6.5], [1846, 4.4, Y + 2.8, 6.5], [1886, 2.8, Y + 2.8, 0.5], [1898, 2.8, Y + 2.8, 0]]);
  L(6, 'laniakea', laniakea, [[1834, 15.6, Y + 2.8, 8.6], [1890, 3.6, Y + 2.8, 8.6], [2058, 3.6, Y + 2.8, 8.6], [2106, ATRAS[0], ATRAS[1], 2.4]]);
  L(9, 'sistema_solar_real', sistemaR, [[902, 1.2, Y + 4.4, 0.3], [950, 5.0, Y + 2.4, 12], [1196, 5.0, Y + 2.4, 12], [1250, 2.4, Y + 2.6, 0.6], [1262, 2.4, Y + 2.6, 0]], { tipo: 'real', z: -4, mascara: 0.55 });
  L(9, 'via_lactea_real', galaxiaR, [[1400, 3.2, Y + 3.0, 0.3], [1442, 5.6, Y + 3.0, 7.5], [1702, 5.6, Y + 3.0, 7.5], [1738, 3.2, Y + 2.7, 0.3], [1746, 3.2, Y + 2.7, 0]], { tipo: 'real', z: -4, mascara: 0.7 });
  L(9, 'webb_real', webbR, [[2062, 3.6, Y + 2.8, 0.3], [2110, 5.2, Y + 3.2, 8.5]], { tipo: 'real', z: -4, mascara: 0.6 });
  for (const l of LAM.sort((x, y) => x.capa - y.capa)) B.lamina({ nombre: l.nombre, imagen: l.imagen, tipo: l.o.tipo || 'dibujado', z: l.o.z ?? -2.4, mascara: l.o.mascara ?? 0.6, pos: f => { const c = kf(l.claves, f) || l.claves[0]; return [c[1], c[2]]; }, tam: f => { const c = kf(l.claves, f); return c ? c[3] : 0; } });
  // ================================================================ CÁMARA: un plano abierto que respira; corte cerca solo en el remate, y alejamiento continuo hasta el final
  B.plano(0, [0, cam(0.2, 9.2, -1.0)], [27, cam(0.2, 9.2, -1.0)], [52, cam(2.0, 12.0), 'io'], [276, cam(2.0, 12.0)], [314, cam(1.0, 12.0), 'io'], [1396, cam(1.0, 12.0)], [1444, cam(3.0, 12.0), 'io'], [1610, cam(3.0, 12.0)], [1664, cam(1.0, 12.0), 'io'], [k - 1, cam(1.0, 12.0)]);          // parada 7: la cámara se centra en la galaxia (y el combo queda a la izquierda: aire entre las cabezas)
  B.plano(k, [k, cam(0.1, 8.6, 0.2)], [jr.L, cam(0.2, 8.4, 0.3)]);
  B.plano(jr.L + 1, [jr.L + 1, cam(1.6, 12.0)], [N, cam(1.6, 15.5)]);
  return B.cerrar(N, ['tan_concentrado', 'tan_eureka']);
}
