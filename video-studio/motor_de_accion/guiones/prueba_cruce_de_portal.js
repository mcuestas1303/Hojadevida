// PRUEBA (2026-12-08), no es un video ni una pieza para presentar: el cruce de portal por doblez de la hoja (A17) y la segunda técnica de
// personaje (trazo de cuaderno), para medir el tiempo por fotograma antes de la receta del piloto v2 (orden v1.2, 5b; pedido del Motor).
// 300 fotogramas en 16:9, sin voz ni golpes.
//   0–110   antes del cruce: los tres como en la v1 (trazo con borde de tijera sobre el negro del espacio), en espera
//   110–170 la hoja se dobla de derecha a izquierda; el rival, Tin y Tan cruzan a la vista, uno tras otro
//   170–230 después del cruce, a tamaño de acción: los tres en trazo de cuaderno sobre la hoja
//   230–300 plano abierto (sujeto ≈ 18 % del alto): ¿se lee la técnica nueva en pequeño?
import { banco2, cargarBanco } from '../jugadas2.js';

export const FICHA = { id: 'prueba_cruce_de_portal', entorno: 'patio_tienda_de_computadoras', paleta: 'b_noche_de_tinta', creado: '2026-12-08', estado: 'prueba' };

export async function guion(m) {
  const B = banco2(m), { G, Z2 } = B, Y = 60, N = 300;
  B.banco(await cargarBanco());
  B.espacio();
  const cam = (x, D) => B.c([x, -1.0], D, { h: Y + 2.4, ty: Y + 2.3, yP: 960, az: 0 });
  B.coloca('tin', { x: -0.6, y: Y - 0.6, z: -1.2, mira: 1 });
  B.coloca('tan', { x: -3.4, y: Y + 0.6, z: -0.5, mira: 1 });
  B.coloca('duda', { x: 2.8, y: Y, z: -1.0, mira: -1, escala: 1.25 / 1.3, cara: 'duda' });
  B.lapiz('tin', 'aF', 0, N);
  G.tin.pose.push([8, Z2['POS-espera-1'], 'io']); B.ciclo('tin', 'CIC-espera-1', 8, 150);
  G.tan.pose.push([10, Z2['POS-espera-2'], 'io']); B.ciclo('tan', 'CIC-espera-2', 10, 150, { desfase: 20 });
  B.cruce(110, 170, { xs: [9, -9] });
  G.tin.pose.push([176, Z2['POS-escucha-1'], 'io']); B.ciclo('tin', 'CIC-escucha', 176, 296);
  G.tan.pose.push([180, Z2['POS-espera-1'], 'io']); B.ciclo('tan', 'CIC-espera-1', 180, 296);
  B.plano(0, [0, cam(0.0, 12.0)], [225, cam(0.0, 12.0)], [250, cam(0.0, 30.0), 'io'], [N, cam(0.0, 30.0)]);
  return B.cerrar(N, ['tan_concentrado']);
}
