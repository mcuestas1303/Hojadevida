// PRUEBA (2026-12-05), no es un video: las jugadas del banco 2 como funciones (jab → gancho ascendente) y la consecuencia
// «despedido por escalas» con DOS escalas. Orden del Motor de contenido, fases (a) y (b).
// Las dos láminas son PROVISIONALES, dibujadas por código: las láminas reales, el entorno espacio y las poses de vuelo son la fase (c).
// Con VARIANTE = 'rebote' la misma pelea termina en «cae y rebota»: sirve para comprobar que la consecuencia se cambia sin tocar la jugada.
import { banco2 } from '../jugadas2.js';

export const FICHA = { id: 'prueba_jugadas_escalas', entorno: 'patio_tienda_de_computadoras', paleta: 'b_noche_de_tinta', creado: '2026-12-05', estado: 'prueba' };
const VARIANTE = (typeof location !== 'undefined' && new URLSearchParams(location.search).get('variante')) || 'escalas';

export function guion(m) {
  const { C } = m, B = banco2(m);
  const tinta = C.linea || '#141414', claro = C.papel || '#f4efe4', acento = C.acento || '#f2b233';
  B.coloca('tin', { x: -3.0, z: -0.6, mira: 1 });
  B.coloca('duda', { x: -1.6, z: -1.0, mira: -1, escala: 1.3, cara: 'duda' });
  B.fuera('tan');
  const j1 = B.jab({ pega: 'tin', recibe: 'duda', k: 26 });
  const j2 = B.ganchoAscendente({ pega: 'tin', recibe: 'duda', tras: j1 });
  if (VARIANTE === 'rebote') { B.consecuencia('caeYRebota', j2); return B.cerrar(); }
  const punto = (g, x, y, r, color) => { g.fillStyle = color; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); };
  const aro = (g, x, y, r, ancho) => { g.strokeStyle = tinta; g.lineWidth = ancho; g.beginPath(); g.arc(x, y, r, 0, 7); g.stroke(); };
  const escalas = [
    { nombre: 'planeta', ancla: [0, 0], pinta: (g, L) => {            // el lugar de partida visto desde lejos: un planeta
      punto(g, L / 2, L / 2, L * 0.42, claro); aro(g, L / 2, L / 2, L * 0.42, L * 0.022);
      g.save(); g.beginPath(); g.arc(L / 2, L / 2, L * 0.41, 0, 7); g.clip(); g.fillStyle = acento;
      for (const [x, y, rx, ry] of [[0.36, 0.38, 0.16, 0.1], [0.62, 0.6, 0.2, 0.13], [0.42, 0.74, 0.1, 0.06], [0.74, 0.34, 0.08, 0.06]]) { g.beginPath(); g.ellipse(L * x, L * y, L * rx, L * ry, 0.4, 0, 7); g.fill(); }
      g.restore();
    } },
    { nombre: 'sistema_solar', ancla: [0.22, 0.1], pinta: (g, L) => {  // el planeta es un punto en la tercera órbita
      const cx = L / 2, cy = L / 2, R = Math.hypot(0.22, 0.1) * L;
      for (const k of [0.38, 0.66, 1, 1.42, 1.86]) aro(g, cx, cy, R * k, L * 0.004);
      punto(g, cx, cy, L * 0.05, acento); aro(g, cx, cy, L * 0.05, L * 0.008);
      for (const [k, a, r] of [[0.38, 2.1, 0.008], [0.66, 4.0, 0.011], [1.42, 5.3, 0.016], [1.86, 1.2, 0.013]]) punto(g, cx + Math.cos(a) * R * k, cy + Math.sin(a) * R * k, L * r, tinta);
    } },
  ];
  B.consecuencia('despedidoPorEscalas', j2, { escalas });
  return B.cerrar();
}
