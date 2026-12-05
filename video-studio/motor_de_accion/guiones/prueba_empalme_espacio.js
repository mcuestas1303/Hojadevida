// PRUEBA (2026-12-05), no es un video: EMPALME de las jugadas del banco 2 sobre recursos reales (regla del dueño «producir o integrar»,
// motor 9g). Jab → gancho ascendente → el rival sale despedido por TRES paradas reales: Tierra → sistema solar → Vía Láctea, con un guiño
// de paso de ensayo (motor 9h). Las imágenes NO están en el repositorio: se preparan en motor_de_accion/_externos/ desde
// «Banco de recursos externos/espacio/» (filas, licencia y crédito en entornos_reales/fondos.json).
import { banco2, cargarImagen } from '../jugadas2.js';

export const FICHA = { id: 'prueba_empalme_espacio', entorno: 'patio_tienda_de_computadoras', paleta: 'b_noche_de_tinta', creado: '2026-12-05', estado: 'prueba' };

export async function guion(m) {
  const B = banco2(m);
  const [tierra, sistema, galaxia, camioneta] = await Promise.all(['tierra.jpg', 'sistema_solar.jpg', 'vialactea.jpg', 'camioneta_angular.png'].map(f => cargarImagen('_externos/' + f)));
  B.coloca('tin', { x: -3.0, z: -0.6, mira: 1 });
  B.coloca('duda', { x: -1.6, z: -1.0, mira: -1, escala: 1.3, cara: 'duda' });
  B.fuera('tan');
  const j1 = B.jab({ pega: 'tin', recibe: 'duda', k: 26 });
  const j2 = B.ganchoAscendente({ pega: 'tin', recibe: 'duda', tras: j1 });
  const escalas = [
    { nombre: 'tierra', imagen: tierra, ancla: [0, 0], astro: [0, 0, 0.235] },                                             // NASA SVS 4550 (visualización con imagen real)
    { nombre: 'sistema_solar', imagen: sistema, ancla: [0.003, -0.091], tapar: [[0.068, 0.882, 0.068, 0.036]], niveles: [0.16, 1.19], mascara: 0.55, adios: 4 },   // NASA SVS 4790; la Tierra está en la cabeza del trazo azul; se tapa el rótulo de fecha
    { nombre: 'via_lactea', imagen: galaxia, gira: 180, ancla: [0, -0.24], entra: [1.5, 0.5], sube: 16, mascara: 0.7, astro: [0, 0, 0.36] },   // ilustración (NASA/JPL-Caltech/ESO/R. Hurt), girada 180°: el Sol queda arriba del centro y la galaxia entra desde abajo, con el rival sobre el negro
  ];
  const objetos = [{ nombre: 'camioneta_angular', imagen: camioneta, parada: 1, pos: [0.62, 0.40], tam: 0.12, minimo: 0.6, gira: 2.4 }];   // 0,6 a 1,2 cabezas de alto mientras cruza (GUINOS.md); se va antes de quedar como mancha   // guiño de broma, estilo cuaderno
  B.consecuencia('despedidoPorEscalas', j2, { escalas, objetos, dura: 50, razon: 7, base: 10, finalTam: 0.33, sube: 2.6, papel: true, ritmo: [[0.25, 0.24], [0.52, 0.38], [0.61, 0.70]] });   // se detiene en la Tierra, lee el sistema solar y acelera hasta la galaxia
  return B.cerrar();
}
