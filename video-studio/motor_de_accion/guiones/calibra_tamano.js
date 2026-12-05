// CALIBRACIÓN (2026-12-05), no es un video: Tin, Tan y el rival de pie, quietos, a la misma distancia y a escala 1, sobre negro.
// Sirve para medir cuánto mide el rival frente a Tin (con rizo) y fijar el tope 1,5 de la hoja del Creador como escala del motor.
// Uso: FORMATO=16x9 node render.js <carpeta> 3 b_noche_de_tinta patio_tienda_de_computadoras 1 calibra_tamano  → eventos.json, medidas.personajes.alto
import { banco2 } from '../jugadas2.js';
import { pose2 } from '../esqueleto2.js';

export const FICHA = { id: 'calibra_tamano', entorno: 'patio_tienda_de_computadoras', paleta: 'b_noche_de_tinta', creado: '2026-12-05', estado: 'prueba' };

export function guion(m) {
  const B = banco2(m), { G } = B, Y = 60, de_pie = pose2(m.P.quieto);
  B.coloca('tin', { x: -3, y: Y, z: -1, mira: 1 }); B.coloca('tan', { x: 0, y: Y, z: -1, mira: 1 }); B.coloca('duda', { x: 3.5, y: Y, z: -1, mira: -1, escala: 1, cara: 'duda' });
  for (const q of ['tin', 'tan', 'duda']) G[q].pose[0][1] = de_pie;
  B.lapiz('tin', 'aF');
  B.plano(0, [0, B.c([0, -1], 10, { h: Y + 1.6, ty: Y + 1.6, yP: 960, az: 0 })]);
  return B.cerrar(4, ['tan_concentrado']);
}
