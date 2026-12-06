// PRUEBA del bloque C del piloto del universo (2026-12-05), no es un video: apertura, remate y cierre de la orden del Motor (sección 4 y parada 10).
// Apertura: seis fotogramas del tono plano del papel; el lápiz llega volando, Tan lo atrapa y se lo pasa a Tin a la vista. Remate: gancho de mano libre
// con cámara de impacto; el rival no se borra, queda chico, quieto y atrás. Cierre: Tin le pasa el lápiz a Tan, Tan lo lanza y se pierde; el cuadro se
// llena en una sola rampa del mismo tono plano y Tin y Tan no se disuelven: salen volando. Formato 16:9 (FORMATO=16x9). Sin voz ni datos.
import { banco2, cargarImagen, MEDIDAS2 } from '../jugadas2.js';

export const FICHA = { id: 'prueba_bloque_c_remate_y_cierre', entorno: 'patio_tienda_de_computadoras', paleta: 'b_noche_de_tinta', creado: '2026-12-05', estado: 'prueba' };

export async function guion(m) {
  const B = banco2(m), { G, Z2, lugar, ultimo } = B, Y = 60, RB = MEDIDAS2.rivalBase, NORMAL = 1.25 / RB, SEP = 1.95;
  const [sol] = await Promise.all(['/entornos_dibujados/espacio/sol.png'].map(cargarImagen));
  B.espacio();
  const TAN0 = [-0.4, Y, -0.5], TIN0 = [TAN0[0] - SEP, Y, -1.2];
  B.coloca('duda', { x: 2.8, y: Y, z: -1.0, mira: -1, escala: NORMAL, cara: 'duda' });
  B.coloca('tan', { x: TAN0[0], y: TAN0[1], z: TAN0[2], mira: 1 });
  B.coloca('tin', { x: TIN0[0], y: TIN0[1], z: TIN0[2], mira: 1 });
  const cam = (x, D, dy = 0) => B.c([x, -1.0], D, { h: Y + 2.4 + dy, ty: Y + 2.3 + dy, yP: 960, az: 0 });
  B.lamina({ nombre: 'sol', imagen: sol, pos: () => [6.4, Y + 4.6], tam: () => 5.2, z: -4 });          // lo dibujado: queda atrás al final

  // 1. apertura: tono plano (f0–f5); el lápiz vuelve, Tan lo atrapa (2 f) y se lo pasa a Tin (8 f: estira 3, salto 4, asienta 1)
  B.papel({ op: f => f < 6 ? 1 : 0 });          // seis fotogramas del tono plano, tapando todo
  B.papel({ z: -1.9, op: f => f < 6 ? 0 : 1 - (f - 6) / 8 });          // el sujeto entra opaco sobre el papel y es el fondo el que funde a negro por detrás (8 f): sin salto de pantalla completa
  const S = { ancla: 'tan', r: [2.58, 0.81] };
  B.lapizSuelto({ f0: 6, f1: 16, de: S, bez: [{ ancla: 'tan', r: [2.72, 0.18] }, { ancla: 'tan', r: [0.70, -0.75] }], a: 'tan', tam: [1.7, 1.0], vueltas: -1 });
  G.tan.pose[0][1] = Z2.atrapaLapiz; G.tan.pose.push([15, Z2.atrapaLapiz], [18, Z2.guardia, 'out'], [21, Z2.recibeAtras, 'io'], [26, Z2.recibeAtras], [32, Z2.guardia, 'io']);
  G.tin.pose.push([17, Z2.guardia], [21, Z2.pasaLapiz, 'io'], [26, Z2.pasaLapiz], [32, Z2.guardia, 'io']);
  B.lapiz('tan', 'aF', 17, 21); B.lapizSuelto({ f0: 22, f1: 25, de: 'tan', a: 'tin', arco: 0.5, vueltas: 0.5 });
  ultimo.tan = 32; ultimo.tin = 32;
  // 2. Tan sube y deja paso; Tin vuela hasta el rival y remata con la mano libre. Cámara de impacto: corte cerca en el golpe y vuelta al plano abierto
  const TAN1 = [TAN0[0], Y + 2.4, -0.5], TIN1 = [0.9, Y - 0.6, -1.2], k = 78;
  G.tan.pos.push([30, TAN0], [46, TAN1, 'io']); G.tan.pose.push([36, Z2.planea, 'io']); lugar.tan = TAN1; ultimo.tan = 46; B.estela('tan', 30, 46, [0, 0]);
  G.tin.pos.push([42, TIN0], [62, TIN1, 'io']); G.tin.pose.push([44, Z2.vuela, 'io'], [56, Z2.vuela], [64, Z2.guardia, 'io']); lugar.tin = TIN1; ultimo.tin = 64; B.estela('tin', 42, 60, [0, 0]);
  const j = B.ganchoAscendente({ pega: 'tin', recibe: 'duda', k, sinPlano: true });
  const ATRAS = [5.6, Y + 4.9, -3.2], q = B.consecuencia('quedaAtras', j, { a: ATRAS, escala: 0.26, dura: 46 });
  // 3. relevo de salida: Tin y Tan se juntan (Tan delante); Tin le pasa el lápiz, Tan toma impulso (4 f), lo lanza (4 f) y el lápiz se pierde
  G.tin.pose.push([j.fin + 4, Z2.guardia, 'io']);
  const M0 = q.fin + 14, R = M0 + 36, TIN2 = [lugar.tin[0], Y + 0.2, -1.2], TAN2 = [TIN2[0] + SEP, Y + 0.2, -0.5];          // Tan pasa por arriba y baja delante de Tin: no se cruzan
  G.tan.pos.push([M0, TAN1], [M0 + 20, [TAN2[0], Y + 2.7, -0.5], 'io'], [R - 2, TAN2, 'io']); lugar.tan = TAN2; G.tan.pose.push([R - 6, Z2.planea], [R, Z2.guardia, 'io']);
  G.tin.pos.push([M0, [...lugar.tin]], [R - 2, TIN2, 'io']); G.tin.pose.push([M0, Z2.guardia], [M0 + 5, Z2.vuelaB, 'io'], [R - 6, Z2.vuelaB], [R, Z2.guardia, 'io']); lugar.tin = TIN2;
  B.estela('tin', M0, R - 4, [0, 0]); B.estela('tan', 47, M0, [0.5, 1.5]);
  G.tin.pose.push([R + 3, Z2.pasaLapiz, 'io'], [R + 8, Z2.pasaLapiz], [R + 14, Z2.guardia, 'io']);
  G.tan.pose.push([R + 3, Z2.recibeAtras, 'io'], [R + 8, Z2.recibeAtras], [R + 12, Z2.lanzaCarga, 'io'], [R + 16, Z2.lanzaLapiz, 'out'], [R + 34, Z2.lanzaLapiz], [R + 42, Z2.guardia, 'io']);
  B.lapiz('tin', 'aF', 26, R + 3); B.lapizSuelto({ f0: R + 4, f1: R + 7, de: 'tin', a: 'tan', arco: 0.5, vueltas: 0.5 }); B.lapiz('tan', 'aF', R + 8, R + 16);
  B.lapizSuelto({ f0: R + 17, f1: R + 24, de: 'tan', bez: [{ ancla: 'tan', r: [0.16, 0.75] }, { ancla: 'tan', r: [2.41, 1.60] }], a: S, tam: [1.0, 1.7], vueltas: 1 });
  B.lapizSuelto({ f0: R + 25, f1: R + 40, de: S, a: { ancla: 'tan', r: [24, 12] }, tam: [1.7, 2.4], vueltas: 2, sale: true });
  B.relevo(0, 25); B.relevo(R + 4, 1e9);
  // 4. cierre: una sola rampa lenta al tono plano (telón en el mundo: tapa lo dibujado y al rival, no a Tin ni a Tan); Tin y Tan salen por su propio vuelo
  const C0 = R, C1 = R + 130, N = R + 160, V0 = R + 46;
  B.papel({ z: -1.9, op: f => (f - C0) / (C1 - C0) });
  for (const [id, de, a, v] of [['tan', TAN2, [TAN2[0] + 12.5, Y + 3.4, -0.5], V0], ['tin', TIN2, [TIN2[0] + 12.8, Y + 0.9, -1.2], V0 + 6]]) {          // Tan sale primero y más alto; Tin detrás y más abajo
    G[id].pos.push([v, de], [v + 8, [de[0] + 0.5, de[1] + 0.1, de[2]], 'in'], [v + 56, a]); G[id].pose.push([v, Z2.guardia], [v + 8, id === 'tin' ? Z2.vuelaB : Z2.planea, 'io']); lugar[id] = a; ultimo[id] = v + 56;
    B.estela(id, v, Math.min(v + 56, C1 - 31), [0, 0]); B.salida(id, v + 20, 1e9);          // la última bocanada se apaga antes de que el cuadro llegue al tono plano
  }
  B.plano(0, [0, cam(0.2, 9.2, -1.0)], [27, cam(0.2, 9.2, -1.0)], [52, cam(1.0, 12.0), 'io'], [k - 1, cam(1.0, 12.0)]);          // la apertura, más cerca: el relevo del lápiz se tiene que leer en teléfono
  B.plano(k, [k, cam(2.2, 8.6, 0.2)], [j.L, cam(2.3, 8.4, 0.3)]);          // cámara de impacto
  B.plano(j.L + 1, [j.L + 1, cam(1.6, 12.0)], [N, cam(1.6, 15.5)]);          // el alejamiento sigue al mismo ritmo hasta el final
  return B.cerrar(N, ['tan_concentrado', 'tan_eureka']);
}
