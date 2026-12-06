// PRUEBA del bloque B del piloto del universo (2026-12-05), no es un video: pelea SIN suelo junto a una parada real, combo en el aire
// (Tan, Tan, Tin) contra el rival crecido que aguanta dos toques, y viaje encadenado con Tin y Tan volando detrás. Formato 16:9
// (FORMATO=16x9). Orden del Motor, sección 12; poses según la hoja del Creador. Las imágenes vienen de `_externos/` (no van al repo).
// v2 tras el «no» de continuidad: rival al tope real (1,5 de Tin = escala 1,5 / rivalBase), lápiz de Tin en la mano que no golpea,
// relevo sin cruces (Tan sale por arriba, Tin entra por abajo), encuadre que alcanza al despedido y vuelo vivo.
// v3 tras el segundo «no»: el gancho de Tin conecta (el motor lo coloca bajo el mentón; lo mide «golpe conecta»), la mano del lápiz fuera de la cara.
import { banco2, cargarImagen, MEDIDAS2 } from '../jugadas2.js';

export const FICHA = { id: 'prueba_bloque_b_espacio', entorno: 'patio_tienda_de_computadoras', paleta: 'b_noche_de_tinta', creado: '2026-12-05', estado: 'prueba' };

export async function guion(m) {
  const B = banco2(m), { G, Z2, lugar } = B, Y = 60, CRECIDO = 1.5 / MEDIDAS2.rivalBase;
  const [tierra, sistema, galaxia] = await Promise.all(['tierra.jpg', 'sistema_solar.jpg', 'vialactea.jpg'].map(f => cargarImagen('_externos/' + f)));
  B.coloca('duda', { x: 0.6, y: Y, z: -1.0, mira: -1, escala: CRECIDO, cara: 'duda' });          // crecido al tope: aguanta
  B.coloca('tan', { x: -1.4, y: Y, z: -0.5, mira: 1 });
  B.coloca('tin', { x: -5.6, y: Y + 0.6, z: -1.2, mira: 1 });
  B.lapiz('tin', 'aF');                                                                         // el lápiz va en la mano de delante: el gancho lo da la de atrás (mano libre)
  G.duda.pose[0][1] = Z2.flota; G.tan.pose[0][1] = Z2.planea; G.tin.pose[0][1] = Z2.planea;
  G.tan.pose.push([6, Z2.planea], [20, Z2.guardia, 'io']);                                      // Tan se planta antes de pegar (sin salto de pose)
  const cam = (x, D, dy = 0) => B.c([x, -1.0], D, { h: Y + 1.0 + dy, ty: Y + 0.9 + dy, yP: 960, az: 0 });
  B.plano(0, [0, cam(-1.6, 9.6)], [70, cam(-1.4, 9.2)], [112, cam(0.9, 11.4, 0.5), 'io'], [330, cam(1.2, 11.4, 0.4), 'io']);
  // combo en el aire: Tan coloca dos toques (el rival crecido aguanta), sale por arriba, y Tin entra por abajo y cierra con la mano libre
  const j1 = B.jab({ pega: 'tan', recibe: 'duda', k: 30, fuerza: 1, aguanta: true, sinPlano: true });
  const j2 = B.jab({ pega: 'tan', recibe: 'duda', fuerza: 1, tras: j1, aguanta: true, sinPlano: true });
  const a = j2.fin + 2, TAN = [-2.7, Y + 2.7, -0.5], TIN = [-1.5, Y - 0.45, -1.2];
  G.tan.pos.push([a, [...lugar.tan]], [a + 16, TAN, 'io']); G.tan.pose.push([a, Z2.jabSosten], [a + 12, Z2.planea, 'io']); lugar.tan = TAN;
  G.tin.pos.push([a + 6, [-5.6, Y + 0.6, -1.2]], [a + 32, TIN, 'io']); G.tin.pose.push([a + 6, Z2.planea], [a + 14, Z2.vuela, 'io'], [a + 16, Z2.vuela], [a + 32, Z2.vuelaSube, 'io'], [a + 44, Z2.guardia, 'io']); lugar.tin = TIN;
  B.estados.tin = 'guardia';
  const j3 = B.ganchoAscendente({ pega: 'tin', recibe: 'duda', k: a + 58, sinPlano: true });
  lugar.tin = [lugar.tin[0] - 0.9, lugar.tin[1], lugar.tin[2]];          // tras el gancho Tin quedó bajo el rival: retrocede con el golpe y lo sigue desde atrás, sin montarse
  const escalas = [
    { nombre: 'tierra', imagen: tierra, ancla: [0, 0], astro: [0, 0, 0.235] },
    { nombre: 'sistema_solar', imagen: sistema, ancla: [0.003, -0.091], tapar: [[0.068, 0.882, 0.068, 0.036]], niveles: [0.16, 1.19], mascara: 0.55, adios: 4 },
    { nombre: 'via_lactea', imagen: galaxia, gira: 180, ancla: [0, -0.24], entra: [1.5, 0.5], sube: 16, mascara: 0.7, astro: [0, 0, 0.36] },
  ];
  B.consecuencia('despedidoPorEscalas', j3, { escalas, dura: 50, razon: 7, base: 10, finalTam: 0.33, papel: true, desdeEspacio: true, llega: true, siguen: ['tin', 'tan'], centro: [-9.4, -3.8], centroFin: [-2.4, -2.6], vuelo: [[2.6, 0.9], [3.0, 0.3], [2.8, 0]], ritmo: [[0.25, 0.24], [0.52, 0.38], [0.61, 0.70]] });
  return B.cerrar(undefined, ['tan_concentrado', 'tan_eureka']);
}
