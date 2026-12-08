// PRUEBA (2026-12-08), no es un video ni una pieza para presentar: el tramo 10 de TIN-EN-L-001 v2 sobre su fondo real, con sus láminas
// (bloqueante de 07_revision/pendientes.md antes del render largo). 165 fotogramas en 16:9, sin voz ni sonido. Tiempos de la partitura,
// en fotogramas del tramo: el cruce va en el 45 (f1755 de la pieza).
//   0–45    real con cartón encima: imagen real del campo profundo y la lámina de Laniakea; los tres como en la v1; el plano se cierra (sujeto ≈ 55 %)
//   45–71   la hoja (26 fotogramas: a 40 el rival quedaba 4 fotogramas en fucsia sobre el canto, contraste 2,8:1) se dobla de derecha a izquierda; rival, Tin y Tan cruzan a la vista
//   71–165  cuaderno dibujado: los tres en trazo de cuaderno; Tan tiende la mano con la moneda
import { banco2, cargarBanco, cargarImagen } from '../jugadas2.js';

export const FICHA = { id: 'prueba_tramo_10_fondo_real', entorno: 'patio_tienda_de_computadoras', paleta: 'b_noche_de_tinta', creado: '2026-12-08', estado: 'prueba' };

export async function guion(m) {
  const B = banco2(m), { G, Z2 } = B, Y = 60, N = 165, X0 = 45, X1 = 71;
  B.banco(await cargarBanco());
  const carga = n => cargarImagen(n).catch(() => null);
  const [webb, laniakea, moneda] = await Promise.all(['_externos/webb.jpg', '/entornos_dibujados/espacio/laniakea.png', '/entornos_dibujados/espacio/moneda.png'].map(carga));
  B.espacio();
  const cam = (x, D) => B.c([x, -1.0], D, { h: Y + 2.4, ty: Y + 2.3, yP: 960, az: 0 });
  B.coloca('tan', { x: -0.9, y: Y, z: -0.5, mira: 1 });
  B.coloca('tin', { x: -2.5, y: Y - 0.3, z: -1.2, mira: 1 });
  B.coloca('duda', { x: 1.9, y: Y, z: -1.0, mira: -1, escala: 1.25 / 1.3, cara: 'duda' });
  B.lapiz('tin', 'aF', 0, N);
  G.tin.pose.push([6, Z2['POS-escucha-1'], 'io']); B.ciclo('tin', 'CIC-escucha', 6, N - 4);
  G.tan.pose.push([4, Z2['POS-espera-2'], 'io'], [20, Z2['POS-espera-2']], [32, Z2['GES-tan-E09-3'], 'io']);
  if (webb) B.lamina({ nombre: 'webb_real', imagen: webb, tipo: 'real', z: -4, mascara: 0.6, pos: () => [1.0, Y + 2.8], tam: () => 8.5 });
  if (laniakea) B.lamina({ nombre: 'laniakea', imagen: laniakea, z: -2.4, pos: () => [3.4, Y + 3.6], tam: () => 2.4 });
  if (moneda) B.lamina({ nombre: 'moneda', imagen: moneda, z: -0.3, orden: 6, pos: () => { const p = B.personajes.tan.manoMundo; return [p.x, p.y + 0.14]; }, tam: f => f < 30 ? 0 : 0.5 });
  B.cruce(X0, X1, { xs: [4.5, -5.5] });
  B.plano(0, [0, cam(0.0, 12.0)], [36, cam(-0.4, 4.6), 'io'], [N, cam(-0.4, 4.4)]);
  return B.cerrar(N, ['tan_concentrado']);
}
