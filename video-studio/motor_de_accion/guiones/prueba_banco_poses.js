// PRUEBA (2026-12-06), no es un video ni una pieza para presentar: primera tanda del banco de poses del Creador (espera, vuelo y
// escucha; `video-studio/bancos/pose/`, estado «visto en hoja») vista en movimiento. Sin golpes, sin voz, sin láminas. 300 fotogramas en 16:9.
// Pregunta que contesta (orden del Motor): ¿la espera con respiración y el vuelo en ciclo quitan la imagen congelada que el dueño vio en el piloto?
//   0–100   espera: Tin en CIC-espera-1, Tan en CIC-espera-2; el rival en guardia fija, como en el piloto (testigo)
//   100–200 vuelo: Tin y Tan cruzan con CIC-vuelo; Tin mete una brazada y Tan levanta la cara («vuelo-mira»)
//   200–300 Tin frena y escucha asintiendo (CIC-escucha); Tan vuelve a la espera 1 y al final reacciona
import { banco2, cargarBanco } from '../jugadas2.js';

export const FICHA = { id: 'prueba_banco_poses', entorno: 'patio_tienda_de_computadoras', paleta: 'b_noche_de_tinta', creado: '2026-12-06', estado: 'prueba' };

export async function guion(m) {
  const B = banco2(m), { G, Z2, lugar } = B, Y = 60, N = 300;
  B.banco(await cargarBanco());
  B.espacio();
  const cam = (x, D) => B.c([x, -1.0], D, { h: Y + 2.4, ty: Y + 2.3, yP: 960, az: 0 });
  B.coloca('tin', { x: -2.4, y: Y - 1.0, z: -1.2, mira: 1 });
  B.coloca('tan', { x: -4.2, y: Y + 1.0, z: -0.5, mira: 1 });
  B.coloca('duda', { x: 2.6, y: Y, z: -1.0, mira: -1, escala: 1.25 / 1.3, cara: 'duda' });
  B.lapiz('tin', 'aF', 0, N);
  // 0–100: espera con respiración (Tan arranca 20 fotogramas después: no respiran a la vez)
  G.tin.pose.push([8, Z2['POS-espera-1'], 'io']); B.ciclo('tin', 'CIC-espera-1', 8, 100);
  G.tan.pose.push([10, Z2['POS-espera-2'], 'io']); B.ciclo('tan', 'CIC-espera-2', 10, 100, { desfase: 20 });
  // 100–200: vuelo en ciclo; cruzan 3 unidades hacia la derecha
  for (const [q, dx] of [['tin', 3.0], ['tan', 3.2]]) { const a = lugar[q]; G[q].pos.push([100, [...a]], [200, [a[0] + dx, a[1] + 0.3, a[2]], 'io']); lugar[q] = [a[0] + dx, a[1] + 0.3, a[2]]; }
  G.tin.pose.push([112, Z2['POS-vuelo-1'], 'io']); B.ciclo('tin', 'CIC-vuelo', 112, 150); G.tin.pose.push([158, Z2['POS-vuelo-brazada'], 'io'], [166, Z2['POS-vuelo-1'], 'io']); B.ciclo('tin', 'CIC-vuelo', 166, 190);
  G.tan.pose.push([114, Z2['POS-vuelo-1'], 'io']); B.ciclo('tan', 'CIC-vuelo', 114, 150); G.tan.pose.push([162, Z2['POS-vuelo-mira'], 'io'], [180, Z2['POS-vuelo-mira']], [192, Z2['POS-vuelo-2'], 'io']);
  // 200–300: frenan; Tin escucha y asiente, Tan espera y reacciona
  G.tin.pose.push([204, Z2['POS-vuelo-frena'], 'io'], [214, Z2['POS-vuelo-frena']], [226, Z2['POS-escucha-1'], 'io']); B.ciclo('tin', 'CIC-escucha', 226, 296);
  G.tan.pose.push([206, Z2['POS-vuelo-frena'], 'io'], [216, Z2['POS-vuelo-frena']], [230, Z2['POS-espera-1'], 'io']); B.ciclo('tan', 'CIC-espera-1', 230, 268); G.tan.pose.push([278, Z2['POS-escucha-reacciona'], 'out'], [296, Z2['POS-escucha-reacciona']]);
  B.plano(0, [0, cam(0.0, 12.0)], [100, cam(0.0, 12.0)], [200, cam(1.6, 12.0), 'io'], [N, cam(1.6, 12.0)]);
  return B.cerrar(N, ['tan_concentrado']);
}
