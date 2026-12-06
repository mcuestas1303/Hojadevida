// PRUEBA del bloque A del piloto del universo (2026-12-05), no es un video: paradas 2 y 3 de la orden del Motor. El rival empuja a Tan, que
// cede y aguanta; Tan saca la Tierra dibujada y la coloca (gesto a la vista: de lo real a lo dibujado), entra Júpiter a su escala (11,2 Tierras
// de ancho, NASA NSSDCA) y Tan coloca al rival entre los dos con un toque; Tin entra volando y cierra con gancho de mano libre, y la comparación
// se transforma: Júpiter queda como un punto junto al Sol (109 Tierras de ancho, NASA Space Place). Al final el rival crece porque nadie le
// responde (1,25 → 1,375 → 1,5). Formato 16:9 (FORMATO=16x9). Discos del Creador (`entornos_dibujados/espacio/`); la Tierra real, de `_externos/`.
// v2 tras el «no» de continuidad: el rival estorba con el cuerpo (empuje sin estrella, al pecho) y nadie recibe un golpe fuerte fuera de guardia
// (el toque de Tan lo desliza y vuelve a guardia). Además: la Tierra va en la mano de Tan, Júpiter entra después, Tin entra de verdad y Tan flota con estela.
import { banco2, cargarImagen, MEDIDAS2 } from '../jugadas2.js';

export const FICHA = { id: 'prueba_bloque_a_lado_a_lado', entorno: 'patio_tienda_de_computadoras', paleta: 'b_noche_de_tinta', creado: '2026-12-05', estado: 'prueba' };

export async function guion(m) {
  const B = banco2(m), { G, Z2, lugar, ultimo } = B, Y = 60, RB = MEDIDAS2.rivalBase, NORMAL = 1.25 / RB;
  const [real, tierra, jupiter, sol] = await Promise.all(['_externos/tierra.jpg', '/entornos_dibujados/espacio/tierra.png', '/entornos_dibujados/espacio/jupiter.png', '/entornos_dibujados/espacio/sol.png'].map(cargarImagen));
  B.espacio();
  B.coloca('duda', { x: 0.9, y: Y, z: -1.0, mira: -1, escala: NORMAL, cara: 'duda' });
  B.coloca('tan', { x: -1.2, y: Y, z: -0.5, mira: 1 });
  const FUERA = [-10.6, Y - 1.7, -1.2];
  B.coloca('tin', { x: FUERA[0], y: FUERA[1], z: FUERA[2], mira: 1 });          // Tin no está en cuadro: entra volando cuando le toca
  B.lapiz('tin', 'aF'); G.tin.pose[0][1] = Z2.vuela;
  const cam = (x, D, dy = 0) => B.c([x, -1.0], D, { h: Y + 2.4 + dy, ty: Y + 2.3 + dy, yP: 960, az: 0 });
  B.plano(0, [0, cam(0.6, 11.6)], [60, cam(1.0, 12.0), 'io'], [400, cam(1.2, 12.0), 'io']);

  // 1. el rival estorba: empuja a Tan con las dos manos al pecho; Tan cede un poco y aguanta
  const e1 = B.toque({ pega: 'duda', recibe: 'tan', k: 24, modo: 'empuja', corre: 0.4 });
  G.duda.pos.push([e1.fin + 3, [...lugar.duda]], [e1.fin + 13, [0.3, Y, -1.0], 'io']); G.duda.pose.push([e1.fin + 3, Z2.empuja], [e1.fin + 11, Z2.guardia, 'io']);
  lugar.duda = [0.3, Y, -1.0]; ultimo.duda = e1.fin + 13; B.estados.duda = 'guardia';

  // 2. gesto: Tan saca la Tierra dibujada, la lleva en la mano y la suelta en su sitio; Júpiter entra después, a escala
  const g0 = e1.finRecibe + 4, LINEA = Y + 2.9, T0 = 0.5, J0 = T0 * 11.2, RAZON = 109 / 11.2;
  G.tan.pose.push([g0, Z2.guardia], [g0 + 6, Z2.saca, 'io'], [g0 + 10, Z2.saca], [g0 + 16, Z2.colocaLamina, 'out'], [g0 + 38, Z2.colocaLamina], [g0 + 46, Z2.guardia, 'io']);
  G.tan.pos.push([g0, [...lugar.tan]], [g0 + 46, [...lugar.tan]]); ultimo.tan = g0 + 46; B.estados.tan = 'guardia';
  B.gesto('tan', g0 + 6, g0 + 48);
  const sm = u => u * u * (3 - 2 * u), u01 = (f, a, b) => sm(Math.min(1, Math.max(0, (f - a) / (b - a)))), mez = (a, b, u) => a + (b - a) * u;
  const jEntra = g0 + 48;          // Júpiter no compite con el gesto: entra cuando la Tierra ya quedó puesta

  // 3. Tan coloca al rival entre los dos (toque de fuerza 1: lo desliza y el rival vuelve a guardia) y se aparta; queda flotando con estela
  const j1 = B.toque({ pega: 'tan', recibe: 'duda', k: jEntra + 42, modo: 'coloca', corre: 1.0 });
  const aT = j1.fin + 3, TAN = [-3.2, Y + 1.3, -0.5];
  G.tan.pos.push([aT, [...lugar.tan]], [aT + 8, [lugar.tan[0] - 1.2, Y + 0.1, -0.5], 'io'], [aT + 24, TAN, 'io']); G.tan.pose.push([aT, Z2.jabSosten], [aT + 12, Z2.planea, 'io']);
  lugar.tan = TAN; ultimo.tan = aT + 24; B.estela('tan', aT + 4, aT + 24, [0, 0]); B.estela('tan', aT + 25, 1e9, [0.5, 1.5]);
  // 4. Tin entra volando desde fuera del cuadro y cierra con la mano libre
  const a = j1.finRecibe + 6, TIN = [-1.3, Y - 1.1, -1.2];
  G.tin.pos.push([a, FUERA], [a + 44, TIN, 'io']); G.tin.pose.push([a, Z2.vuela], [a + 32, Z2.vuela], [a + 44, Z2.vuelaSube, 'io'], [a + 54, Z2.guardia, 'io']); lugar.tin = TIN; ultimo.tin = a + 54;
  B.estela('tin', a, a + 42, [0, 0]); B.salida('tin', 0, a + 20);
  const j2 = B.ganchoAscendente({ pega: 'tin', recibe: 'duda', k: a + 68, sinPlano: true });
  const q1 = B.consecuencia('quedaEnElAire', j2, { sube: [0.2, Y + 4.0], queda: [1.3, Y + 3.3], dura: 44 });
  // 5. transforma: todo lo dibujado se encoge hacia el mismo sitio; Júpiter queda como un punto junto al Sol, que entra por movimiento
  const t0 = j2.L + 4, t1 = t0 + 40, PX = [2.5, Y + 2.2], uT = f => u01(f, t0, t1), real0 = [-3.4, Y - 2.0];
  B.lamina({ nombre: 'tierra_real', tipo: 'real', imagen: real, pos: f => [real0[0] - 1.6 * u01(f, 4, g0 + 4), real0[1] - 5.8 * u01(f, 4, g0 + 4)], tam: f => 3.0, z: -4 });          // lo real («donde estamos») queda atrás por movimiento, sin nadie encima
  const mano = () => { const p = B.personajes.tan.manoMundo; return [p.x, p.y + 0.16]; }, TP = [-0.6, LINEA], s0 = g0 + 28, s1 = g0 + 38;          // la suelta con el brazo todavía arriba
  let suelta = null;
  B.lamina({ nombre: 'tierra', imagen: tierra,
    pos: f => { if (f <= s0) { suelta = mano(); return suelta; } if (f < t0) { const u = u01(f, s0, s1), h = suelta || TP; return [mez(h[0], TP[0], u), mez(h[1], TP[1], u)]; } return [mez(TP[0], PX[0] - 0.36, uT(f)), mez(TP[1], PX[1], uT(f))]; },
    tam: f => f < g0 + 8 ? 0 : f < t0 ? mez(0.14, T0, u01(f, g0 + 8, g0 + 20)) : mez(T0, T0 / RAZON, uT(f)) });
  const JP = [5.2, LINEA];
  B.lamina({ nombre: 'jupiter', imagen: jupiter, pos: f => f < t0 ? [mez(14.6, JP[0], u01(f, jEntra, jEntra + 32)), LINEA] : [mez(JP[0], PX[0], uT(f)), mez(JP[1], PX[1], uT(f))], tam: f => f < jEntra ? 0 : f < t0 ? J0 : mez(J0, J0 / RAZON, uT(f)) });
  B.lamina({ nombre: 'sol', imagen: sol, pos: f => [mez(15.2, 5.9, u01(f, t0 + 4, t1 + 6)), Y + 2.3], tam: f => f < t0 + 4 ? 0 : J0 });
  // 6. nadie le responde: el rival crece hasta su tope; la pieza termina con ese cambio
  const cr = B.crece('duda', q1.fin + 6, [1.375 / RB, 1.5 / RB]);
  G.tin.pose.push([j2.fin + 4, Z2.guardia, 'io']);
  for (let f = aT + 42, i = 1; f < cr.fin + 6; f += 18, i++) G.tan.pos.push([f, [TAN[0] + (i % 2 ? 0.1 : -0.06), TAN[1] + (i % 2 ? 0.22 : -0.04), TAN[2]], 'io']);          // Tan flota: sube y baja, no queda colgada
  return B.cerrar(cr.fin + 8, ['tan_concentrado', 'tan_eureka']);
}
