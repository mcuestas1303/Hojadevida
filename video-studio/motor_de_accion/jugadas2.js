// Banco de jugadas 2 (2026-12-05). EN PRUEBA: ninguna jugada de aquí ha pasado la puerta en un video real.
// Orden del Motor de contenido: jab, gancho ascendente y caída con rebote como funciones con parámetros y estados, y la
// «consecuencia» separada de la jugada (lo que el golpe provoca cambia con el tema; la jugada sale del banco).
// Diseño: banco/DISENO_DE_JUGADAS.md. Esqueleto: esqueleto2.js. Regla del banco: arquetipo sí, obra no (ningún nombre, grito,
// sonido, pose ni interfaz de un juego de pelea).
//
// Uso en un guion:
//   const B = banco2(m);
//   B.coloca('tin', { x: -3, z: -0.6, mira: 1 });  B.coloca('duda', { x: -1.6, z: -1, mira: -1, escala: 1.3, cara: 'duda' });
//   const j1 = B.jab({ pega: 'tin', recibe: 'duda', k: 34 });
//   const j2 = B.ganchoAscendente({ pega: 'tin', recibe: 'duda', tras: j1 });        // sale de la recuperación del jab
//   B.consecuencia('caeYRebota', j2);            // o 'despedidoPorEscalas', { escalas: [...] }
//   return B.cerrar(N);                           // lo que escena.html espera de un guion
// Coordenadas: x a lo ancho, z el carril, y la altura. Fotogramas a 30 f/s; los contactos caen en fotograma par (a doses).
import { pose2 } from './esqueleto2.js';

export const ESTADOS = ['guardia', 'agachado', 'extendido', 'en_el_aire', 'tambaleando', 'doblado', 'en_el_suelo', 'de_espaldas'];
// Tiempos por fuerza (banco/DISENO_DE_JUGADAS.md, sección 3): anticipación, pausa quieta, pausa de impacto, retroceso del que recibe
const FUERZA = { 1: { ant: 4, quieto: 2, pausa: 1, empuje: 0.25, estrella: 0.3 }, 2: { ant: 8, quieto: 6, pausa: 3, empuje: 0.6, estrella: 0.42 }, 3: { ant: 8, quieto: 6, pausa: 4, empuje: 0.8, estrella: 0.55 } };
export const MEDIDAS2 = { jab: 0.84, gancho: 0.34, retro: 0.2, carril: 0.4, rivalBase: 1.30, ganchoAire: { mano: [0.946, 1.913], menton: [-0.12, 1.355], temblor: 0.05 }, empuja: 1.3, coloca: 1.17, agarra: 1.3 };   // rivalBase: a escala 1 el rival de pie con rizo mide 1,30 veces a Tin de pie (guiones/calibra_tamano.js, 341 px contra 262). El «1,5» de la hoja del Creador es escala 1,15; el «1,25 de siempre», 0,96.   // distancias medidas en la prueba del 2026-12-05 (u)

// Carga una imagen para una parada real o un objeto de paso (el guion debe ser async y esperar esto antes de llamar a la consecuencia).
export const cargarImagen = url => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = () => no(new Error('no carga ' + url)); i.src = url; });

// Banco de poses como datos (video-studio/bancos/pose/<grupo>.json, formato en bancos/pose/FORMATO.md). El guion lo carga antes de usarlo:
//   const datos = await cargarBanco(); B.banco(datos);  →  Z2['POS-espera-1'] y B.ciclo('tin', 'CIC-espera-1', f0, f1)
export const cargarBanco = async (grupos = ['espera', 'vuelo', 'escucha', 'emociones', 'lanzamiento', 'rival', 'agua']) => (await Promise.all(grupos.map(async g => { const r = await fetch(`/bancos/pose/${g}.json`); if (!r.ok) throw new Error('no carga el banco de poses «' + g + '»'); return r.json(); }))).flat();

export function banco2(m, ids = ['tin', 'tan', 'duda']) {
  const { P, V, pista, marca, estrella, soltar, onda, mancha, grieta, personajes } = m;
  const G = {}, est = {}, lugar = {}, mira = {}, esc = {}, ultimo = {}, PREVIOS = [], RELEVOS = [], SALIDAS = [];
  for (const id of ids) { G[id] = { pos: [], pose: [], mira: [], cara: [], escala: [], visible: [] }; ultimo[id] = -1; }
  const HECHOS = [], PLANOS = [], EXTRAS = [], CADA = [], registro = [], avisos = [], PAPELES = [];
  let fin = 0;
  const c = (t, D, o = {}) => ({ ty: 0, h: 3.2, az: 0, yP: 1420, fov: 46, t, D, ...o });
  const plano = (f0, ...claves) => PLANOS.push([f0, claves]);
  const pos = (q, ...ks) => G[q].pos.push(...ks), pose = (q, ...ks) => G[q].pose.push(...ks);
  const exige = (jugada, q, validos) => { if (!validos.includes(est[q])) avisos.push(`${jugada}: ${q} está «${est[q]}» y la jugada pide ${validos.join(' o ')}`); };
  const par = f => f + (f % 2);

  // ------------------------------------------------------------ poses (esqueleto 2). Las del rival valen para cualquiera que reciba.
  const Z2 = {
    guardia: pose2(P.guardia, { cad: 12, hom: -12 }),
    jabCarga: pose2({ t: -14, aF: [30, 138], aB: [34, 146], lF: [34, 10], lB: [-36, -18], c: -8 }, { col: 14, hom: -56, cad: 16, est: 0.94 }),
    jabArrastre: pose2({ t: 14, aF: [92, 168], aB: [20, 138], lF: [40, 4], lB: [-42, -18], c: 2 }, { col: -2, hom: 26, cad: -8 }),      // el codo va delante; la mano llega después
    jab: pose2({ t: 20, aF: [88, 90], aB: [18, 138], lF: [42, 2], lB: [-44, -20], c: 4 }, { col: -8, hom: 46, cad: -16, lar: { aF: 1.28 } }),
    ganchoCarga: pose2({ t: 28, aF: [22, 98], aB: [-34, 58], lF: [50, -22], lB: [-30, -78], c: 10 }, { col: 26, hom: -52, cad: 32, est: 0.9 }),
    ganchoArrastre: pose2({ t: 16, aF: [28, 110], aB: [40, 150], lF: [34, -8], lB: [-24, -40], c: 2 }, { col: 6, hom: 0, cad: 4 }),
    gancho: pose2({ t: 6, aF: [34, 124], aB: [118, 142], lF: [14, 8], lB: [-18, -12], c: -16 }, { col: -24, hom: 56, cad: -30, est: 1.16, lar: { aB: 1.22 }, pie: { lF: 48, lB: 55 } }),
    aterriza: pose2(P.agachado, { col: 18, apl: 0.35 }),
    rVientre: pose2({ t: 22, aF: [52, 22], aB: [44, 12], lF: [22, -10], lB: [-26, -32], c: 22 }, { col: 56, est: 0.94, mano: { aF: 'abierta', aB: 'abierta' } }),
    rDoblado: pose2({ t: 36, aF: [24, 102], aB: [14, 96], lF: [30, -4], lB: [-16, -24], c: 14 }, { col: 52 }),
    rMenton: pose2({ t: 2, aF: [-42, -18], aB: [-72, -48], lF: [24, 40], lB: [4, 30], c: -36 }, { col: -22, est: 1.1, mano: { aF: 'abierta', aB: 'abierta' }, pie: { lF: 40, lB: 40 } }),
    rVuela: pose2(P.vuela, { col: -26, mano: { aF: 'abierta', aB: 'abierta' } }),
    rBola: pose2(P.recogido, { col: 46 }),
    rCaido: pose2(P.caido, { col: -8 }),
    rRebote: pose2(P.caido, { col: 30, lF: [60, 110], lB: [70, 40] }),
  };
  // vuelo y espacio (piloto del universo, hoja del Creador 2026-12-05): intención de la hoja, escritas para este esqueleto
  Z2.vuela = pose2({ t: 74, aF: [26, 60], aB: [50, 68], lF: [-84, -88], lB: [-74, -82], c: -44 }, { col: -10, mano: { aB: 'abierta' } });          // los brazos van por debajo de la cabeza, no sobre la cara (continuidad, 2026-12-05)
  Z2.vuelaB = pose2({ t: 70, aF: [20, 68], aB: [56, 58], lF: [-76, -98], lB: [-84, -70], c: -38 }, { col: -14, mano: { aB: 'abierta' } });         // segundo dibujo del vuelo: alterna con `vuela` para que el viaje no quede congelado
  Z2.vuelaSube = pose2({ t: 22, aF: [24, 62], aB: [150, 166], lF: [-8, -40], lB: [-26, -70], c: -14 }, { col: -8, est: 1.05 });
  Z2.planea = pose2({ t: 46, aF: [16, 58], aB: [-10, 36], lF: [-52, -66], lB: [-40, -58], c: -30 }, { col: -6 });          // brazos a la vista bajo el torso
  Z2.ganchoAire = pose2(Z2.gancho, { aB: [130, 134], c: -36, lar: { aB: 2.4 } }); Z2.ganchoAireSosten = pose2(Z2.ganchoAire, { est: 1.06, lar: { aB: 2.2 } });   // sin suelo y contra un rival más alto: el brazo sube más y la cabeza se queda atrás (se leía como cabezazo)
  Z2.flota = pose2({ t: 0, aF: [46, 78], aB: [-46, -78], lF: [16, 8], lB: [-16, -8], c: 0 }, { mano: { aF: 'abierta', aB: 'abierta' } });
  Z2.rAguanta = pose2({ t: -6, aF: [44, 152], aB: [38, 146], lF: [30, 12], lB: [-30, -12], c: -4 }, { col: -6, cad: 4, est: 0.97 });
  // el rival estorba (bloque A del piloto, hoja del Creador): empuja con las dos manos abiertas y crece plantado; nunca remata
  Z2.empujaCarga = pose2({ t: -10, aF: [58, 132], aB: [52, 126], lF: [26, 8], lB: [-30, -14], c: -4 }, { col: 8, cad: 10, est: 0.96 });
  Z2.empuja = pose2({ t: 18, aF: [72, 76], aB: [64, 70], lF: [36, 6], lB: [-40, -18], c: 6 }, { col: -6, cad: -10, lar: { aF: 1.18, aB: 1.18 }, mano: { aF: 'abierta', aB: 'abierta' } });
  Z2.crece = pose2({ t: 0, aF: [104, 156], aB: [-104, -156], lF: [24, 10], lB: [-24, -10], c: -6 }, { est: 1.04 });
  // gesto de pasar de lo real a lo dibujado: saca la lámina de atrás y la coloca a la vista
  Z2.saca = pose2({ t: -8, aF: [-38, 30], aB: [30, 120], lF: [22, 8], lB: [-26, -12], c: -10 }, { col: 10, hom: -30 });
  Z2.colocaLamina = pose2({ t: 10, aF: [128, 132], aB: [24, 110], lF: [30, 6], lB: [-34, -16], c: -18 }, { col: -8, hom: 34, lar: { aF: 1.3 }, mano: { aF: 'abierta' } });
  // relevo del lápiz en vuelo (FIRMA_LAPIZ_BUMERAN, medidas de partida del Creador): la mano del lápiz es `aF` (la que no golpea en el gancho; la escena la dibuja detrás); el brazo va largo y por fuera de la cabeza
  Z2.pasaLapiz = pose2(Z2.guardia, { aF: [92, 88], lar: { aF: 1.5 } }); Z2.recibeAtras = pose2(Z2.guardia, { aF: [-88, -92], lar: { aF: 1.5 } });
  Z2.atrapaLapiz = pose2(Z2.guardia, { aF: [120, 126], lar: { aF: 1.5 } }); Z2.lanzaCarga = pose2(Z2.guardia, { aF: [-52, -30], lar: { aF: 1.4 } }); Z2.lanzaLapiz = pose2(Z2.guardia, { aF: [128, 136], lar: { aF: 1.6 } });
  Z2.agarraUna = pose2(Z2.guardia, { aB: [88, 92], lar: { aB: 1.5 }, mano: { aB: 'abierta' } }); Z2.sueltaUna = pose2(Z2.guardia, { aB: [128, 134], lar: { aB: 1.5 }, mano: { aB: 'abierta' } });
  Z2.jabSosten = pose2(Z2.jab, { lar: { aF: 1.0 } }); Z2.ganchoSosten = pose2(Z2.gancho, { est: 1.06, lar: { aB: 1.0 } });

  // ------------------------------------------------------------ colocar a un personaje
  const coloca = (q, { x, z, y = 0, mira: mi = 1, escala = 1, cara = 'concentrado', estado = 'guardia', visible = true }) => {
    lugar[q] = [x, y, z]; mira[q] = mi; esc[q] = escala; est[q] = estado;
    pos(q, [0, [x, y, z]]); pose(q, [0, Z2.guardia]); G[q].mira.push([0, mi]); G[q].cara.push([0, cara]); G[q].escala.push([0, escala]); G[q].visible.push([0, visible]);
  };
  const fuera = q => { pos(q, [0, [0, -80, 0]]); pose(q, [0, pose2(P.quieto)]); G[q].mira.push([0, 1]); G[q].cara.push([0, 'curiosidad']); G[q].escala.push([0, 1]); G[q].visible.push([0, false]); est[q] = 'fuera'; };
  const quieto = (q, f) => { pos(q, [f, [...lugar[q]]]); };          // sostiene el lugar hasta f
  const medio = (a, b) => (lugar[a][0] + lugar[b][0]) / 2;
  // temblor del que recibe durante la pausa de impacto: alterna lados y baja la amplitud a la mitad cada dos fotogramas
  const temblor = (q, k, n, x, y, z, amp = 0.07) => { for (let i = 1; i <= n; i++) pos(q, [k + i, [x + (i % 2 ? amp : -amp) * Math.pow(0.5, Math.floor((i - 1) / 2)), y, z], 'salto']); };

  // ------------------------------------------------------------ JAB: golpe recto al cuerpo. Entra: guardia | extendido. Deja: quien pega «extendido», quien recibe «doblado».
  const jab = ({ pega, recibe, k, fuerza = 2, tras = null, aguanta = false, sinPlano = false }) => {      // aguanta: el que recibe está crecido y no se mueve; sinPlano: la cámara la pone el guion (espacio)
    const F = FUERZA[fuerza], s = Math.sign(lugar[recibe][0] - lugar[pega][0]) || 1;
    exige('jab', pega, ['guardia', 'extendido']); exige('jab', recibe, ['guardia', 'tambaleando', 'doblado']);
    k = par(k ?? ((tras ? tras.fin : ultimo[pega]) + F.ant + F.quieto + 2));
    const a = k - F.ant - F.quieto - 2, [xp, yp, zp] = lugar[pega], [xr, yr, zr] = lugar[recibe], xc = xr - s * MEDIDAS2.jab * (aguanta ? esc[recibe] / 1.3 : 1), estadoR = est[recibe];
    quieto(pega, a); pos(pega, [a + F.ant, [xp - s * MEDIDAS2.retro, yp, zp], 'out'], [k - 3, [xp - s * MEDIDAS2.retro, yp, zp]], [k - 2, [xp + s * 0.1, yp, zp], 'salto'], [k, [xc, yp, zp], 'salto'], [k + F.pausa, [xc, yp, zp]]);
    pose(pega, [a, G[pega].pose.at(-1)[1]], [a + F.ant, Z2.jabCarga, 'out'], [k - 4, Z2.jabCarga], [k - 2, Z2.jabArrastre, 'salto'], [k, Z2.jab, 'salto'], [k + 2, Z2.jabSosten, 'salto'], [k + F.pausa + 1, Z2.jabSosten]);
    const x1 = xr + s * (aguanta ? 0.03 : 0.22), x2 = xr + s * (aguanta ? 0.03 : F.empuje);
    quieto(recibe, k - 1); pos(recibe, [k, [x1, yr, zr], 'salto']); temblor(recibe, k, F.pausa, x1, yr, zr, aguanta ? 0.03 : 0.07); pos(recibe, [k + F.pausa + 1, [x1, yr, zr], 'salto'], [k + F.pausa + 8, [x2, yr, zr], 'out']);
    if (aguanta) pose(recibe, [k - 2, G[recibe].pose.at(-1)[1]], [k, pose2(Z2.rAguanta, { col: -12 }), 'salto'], [k + F.pausa + 3, Z2.rAguanta, 'out']); else pose(recibe, [k - 2, G[recibe].pose.at(-1)[1]], [k, Z2.rVientre, 'salto'], [k + F.pausa + 1, Z2.rVientre], [k + F.pausa + 9, Z2.rDoblado, 'out']);
    EXTRAS.push({ q: pega, f0: k, f1: k + 1, arco: ['aF'] });
    HECHOS.push([k - 1, () => marca('golpe')], [k, () => { const p = personajes[pega].manoMundo.clone(); p.x += s * 0.12; estrella(p, F.estrella); soltar('gota', p, V(s * 2.4, 1.8, 0), 1.6, 4); }]);
    const mx = (xc + x1) / 2;
    if (!sinPlano && !PLANOS.length) plano(0, [0, c([medio(pega, recibe) - s * 0.25, zr], 7.6, { az: -8 * s })], [k - 1, c([medio(pega, recibe) - s * 0.15, zr], 7.3, { az: -8 * s })]);
    if (!sinPlano && fuerza > 1) plano(k, [k, c([mx + s * 0.1, zr], 5.4, { az: 10 * s, h: 2.3, ty: 0.9, yP: 1200 })]);          // corte en el impacto: más cerca y más bajo
    if (!sinPlano) plano(k + F.pausa + 1, [k + F.pausa + 1, c([mx + s * 0.25, zr], 6.2, { az: 7 * s })], [k + F.pausa + 14, c([mx + s * 0.3, zr], 5.8, { az: 7 * s })]);
    lugar[pega] = [xc, yp, zp]; lugar[recibe] = [x2, yr, zr]; est[pega] = 'extendido'; est[recibe] = aguanta ? 'guardia' : 'doblado'; ultimo[pega] = k + F.pausa + 1; ultimo[recibe] = k + F.pausa + 9;
    const r = { jugada: 'jab', pega, recibe, k, s, fuerza, aguanta, estado_recibe: estadoR, fin: k + F.pausa + 1, finRecibe: k + F.pausa + 9 }; registro.push(r); fin = Math.max(fin, r.finRecibe); return r;
  };

  // ------------------------------------------------------------ TOQUE sin daño (bloque A del piloto; regla del Motor: el rival estorba con el cuerpo, nunca con golpe a la cara).
  //   modo 'empuja': dos manos abiertas al pecho, sin estrella ni gotas; quien recibe cede `corre` y aguanta.
  //   modo 'coloca': un toque de fuerza 1 con estrella chica en la punta de la mano; quien recibe se desliza `corre` y vuelve a guardia (no se dobla).
  const toque = ({ pega, recibe, k, modo = 'coloca', corre = 0.9, dist = null }) => {          // dist: distancia propia cuando el rival está crecido (la de MEDIDAS2 es para el rival normal)
    const emp = modo === 'empuja', F = FUERZA[1], s = Math.sign(lugar[recibe][0] - lugar[pega][0]) || 1, estadoR = est[recibe];
    exige('toque', pega, ['guardia', 'extendido']); exige('toque', recibe, ['guardia']);
    k = par(k ?? (ultimo[pega] + F.ant + F.quieto + 2));
    const a = k - F.ant - F.quieto - 2, [xp, yp, zp] = lugar[pega], [xr, yr, zr] = lugar[recibe], xc = xr - s * (dist ?? (emp ? MEDIDAS2.empuja : MEDIDAS2.coloca)), atras = [xp - s * MEDIDAS2.retro, yp, zp], x2 = xr + s * corre;
    quieto(pega, a); pos(pega, [a + F.ant, atras, 'out'], [k - 4, atras], [k, [xc, yp, zp], emp ? 'out' : 'salto'], [k + 6, [xc, yp, zp]]);
    if (emp) pose(pega, [a, G[pega].pose.at(-1)[1]], [a + F.ant, Z2.empujaCarga, 'out'], [k - 4, Z2.empujaCarga], [k, Z2.empuja, 'out'], [k + 6, Z2.empuja]);
    else pose(pega, [a, G[pega].pose.at(-1)[1]], [a + F.ant, Z2.jabCarga, 'out'], [k - 4, Z2.jabCarga], [k - 2, Z2.jabArrastre, 'salto'], [k, Z2.jab, 'salto'], [k + 2, Z2.jabSosten, 'salto'], [k + 6, Z2.jabSosten]);
    quieto(recibe, k); pos(recibe, [k + 12, [x2, yr, zr], 'out']);
    pose(recibe, [k - 1, G[recibe].pose.at(-1)[1]], [k + 2, pose2(Z2.rAguanta, { col: -12 }), 'out'], [k + 9, Z2.rAguanta, 'io'], [k + 17, Z2.guardia, 'io']);
    if (emp) HECHOS.push([k - 1, () => marca('empuje')]);
    else { EXTRAS.push({ q: pega, f0: k, f1: k + 1, arco: ['aF'] }); HECHOS.push([k - 1, () => marca('golpe')], [k, () => { const p = personajes[pega].manoMundo.clone(); p.x += s * 0.12; estrella(p, F.estrella); }]); }
    lugar[pega] = [xc, yp, zp]; lugar[recibe] = [x2, yr, zr]; est[pega] = 'extendido'; est[recibe] = 'guardia'; ultimo[pega] = k + 6; ultimo[recibe] = k + 17;
    const r = { jugada: emp ? 'empuja' : 'coloca', pega, recibe, k, s, fuerza: 1, estorba: emp, estrella: !emp, estado_recibe: estadoR, fin: k + 6, finRecibe: k + 17 }; registro.push(r); fin = Math.max(fin, r.finRecibe); return r;
  };

  // ------------------------------------------------------------ GANCHO ASCENDENTE: sube desde abajo y levanta. Entra: extendido | agachado | guardia (pega), doblado | guardia (recibe).
  // Si viene de «extendido», su carga ES la recuperación del golpe anterior. Deja a quien recibe «en_el_aire» en L: de ahí en adelante manda la consecuencia.
  // AGARRE Y SUELTA (orden del piloto, parada 4): quien agarra apoya la mano libre (aB, abierta) en el pecho del otro, lo sostiene y lo suelta hacia `lanza`;
  // el otro da una vuelta entera y queda flotando en `queda`. Sin estrella: no es un golpe. La mano del lápiz (aF) no toca a nadie.
  const agarra = ({ pega, recibe, k, lanza, queda, sosten = 18, dura = 44, dist = MEDIDAS2.agarra }) => {          // dist: a cuánto se para quien agarra (Tan tiene el brazo más corto que Tin)
    const s = Math.sign(lugar[recibe][0] - lugar[pega][0]) || 1, estadoR = est[recibe], [xp, yp, zp] = lugar[pega], [xr, yr, zr] = lugar[recibe], xc = xr - s * dist, a = k - 12, S0 = k + sosten, FIN = S0 + dura, ease = u => u * u * (3 - 2 * u);
    exige('agarra', recibe, ['guardia']);
    quieto(pega, a); pos(pega, [k, [xc, yp, zp], 'io'], [S0 + 6, [xc, yp, zp]]);
    pose(pega, [a, G[pega].pose.at(-1)[1]], [k, Z2.agarraUna, 'out'], [S0, Z2.agarraUna], [S0 + 5, Z2.sueltaUna, 'out'], [S0 + 12, Z2.sueltaUna], [S0 + 22, Z2.guardia, 'io']);
    quieto(recibe, S0); pos(recibe, [S0 + 12, [lanza[0], lanza[1], zr], 'out'], [FIN, [queda[0], queda[1], zr], 'io']);
    pose(recibe, [k - 1, G[recibe].pose.at(-1)[1]], [k + 3, Z2.rAguanta, 'out'], [S0, Z2.rAguanta], [S0 + 8, Z2.rVuela, 'io'], [FIN - 12, Z2.rVuela], [FIN - 2, Z2.flota, 'io']);
    EXTRAS.push({ q: recibe, f0: S0, f1: FIN, giro: f => -s * 2 * Math.PI * ease(Math.min(1, (f - S0) / (FIN - 6 - S0))) });
    HECHOS.push([k - 1, () => marca('empuje')], [S0, () => marca('despegue')]); SUELTOS[recibe] = S0;
    lugar[pega] = [xc, yp, zp]; lugar[recibe] = [queda[0], queda[1], zr]; est[pega] = 'guardia'; est[recibe] = 'en_el_aire'; ultimo[pega] = S0 + 22; ultimo[recibe] = FIN;
    const r = { jugada: 'agarre', pega, recibe, k, s, fuerza: 1, estorba: false, estrella: false, estado_recibe: estadoR, L: S0, fin: S0 + 22, finRecibe: FIN }; registro.push(r); fin = Math.max(fin, FIN); return r;
  };
  const ganchoAscendente = ({ pega, recibe, k, fuerza = 3, tras = null, sinPlano = false }) => {
    const F = FUERZA[fuerza], s = Math.sign(lugar[recibe][0] - lugar[pega][0]) || 1;
    const estadoR = est[recibe]; exige('gancho ascendente', pega, ['extendido', 'agachado', 'guardia']); exige('gancho ascendente', recibe, ['doblado', 'guardia', 'tambaleando']);
    const desde = Math.max(tras ? tras.fin : 0, ultimo[pega], G[pega].pos.length ? G[pega].pos.at(-1)[0] : 0);          // nunca antes de la última clave ya escrita (el guion pudo moverlo a mano)
    k = par(k ?? (desde + F.ant + F.quieto));
    const [xp0, yp0, zp] = lugar[pega], [xr, yr, zr] = lugar[recibe], GA = MEDIDAS2.ganchoAire, enAire = yp0 > 1;
    // en el aire el rival puede ser más alto: quien pega se coloca para que el puño de atrás llegue al mentón (medidas tomadas en seco; lo comprueba «golpe conecta» del control de personajes)
    const xp = enAire ? xr + GA.temblor + s * GA.menton[0] * esc[recibe] - s * GA.mano[0] - s * 0.5 : xp0, yp = enAire ? yr + GA.menton[1] * esc[recibe] - GA.mano[1] - 0.26 : yp0;
    const xa = xp + s * 0.2, xk = xa + s * 0.3, AT = k + 18, L = k + 2, aire = lugar[pega][1] > 1;      // aire: sin suelo, no aterriza ni levanta polvo
    quieto(pega, desde); pos(pega, [k - F.quieto, [xa, yp, zp], 'io'], [k - 3, [xa, yp, zp]], [k - 2, [xa + s * 0.1, yp + 0.05, zp], 'salto'], [k, [xk, yp + 0.26, zp], 'salto'], [k + 2, [xk, yp + 0.26, zp]], [k + 8, [xk + s * 0.08, yp + 0.6, zp], 'out'], [AT, [xk + s * 0.14, yp + (aire ? 0.3 : 0), zp], aire ? 'io' : 'in']);
    pose(pega, [desde, G[pega].pose.at(-1)[1]], [k - F.quieto, Z2.ganchoCarga, 'io'], [k - 4, Z2.ganchoCarga], [k - 2, Z2.ganchoArrastre, 'salto'], [k, aire ? Z2.ganchoAire : Z2.gancho, 'salto'], [k + 2, aire ? Z2.ganchoAireSosten : Z2.ganchoSosten, 'salto'], [k + 10, aire ? Z2.ganchoAireSosten : Z2.ganchoSosten], ...(aire ? [[AT + 6, Z2.vuelaSube, 'io']] : [[AT, Z2.aterriza, 'in'], [AT + 4, Z2.aterriza], [AT + 14, Z2.guardia, 'out']]));
    G[pega].cara.push([k + 2, 'eureka']);
    quieto(recibe, Math.max(ultimo[recibe], k - 1)); temblor(recibe, k - 1, 2, xr, yr, zr, 0.05);
    pose(recibe, [k - 2, G[recibe].pose.at(-1)[1]], [k, Z2.rMenton, 'salto'], [L + 2, Z2.rMenton]);
    EXTRAS.push({ q: pega, f0: k, f1: k + 1, arco: ['aB'] }, { q: pega, f0: k + 3, f1: aire ? k + 6 : k + 8, calcos: 2 });
    HECHOS.push([k - 1, () => marca('golpe_grave')], [k, () => { const p = personajes[pega].manoAtrasMundo.clone(); p.x += s * 0.2; p.y += 0.12; estrella(p, F.estrella); soltar('gota', p, V(s * 1.6, 4.2, 0), 2.2, 8); if (!aire) onda(personajes[pega].caderaMundo.x, zr, 0.2, 1.3, 0.3); }]);
    if (!sinPlano) plano(k, [k, c([(xk + xr) / 2 + s * 0.3, zr], 5.7, { az: -12 * s, h: 1.9, ty: 1.4, yP: 1160 })]);           // corte en el impacto, desde abajo
    lugar[pega] = [xk + s * 0.14, yp + (aire ? 0.3 : 0), zp]; est[pega] = 'guardia'; est[recibe] = 'en_el_aire'; ultimo[pega] = AT + 14; ultimo[recibe] = L + 2;
    const r = { jugada: 'gancho_ascendente', pega, recibe, k, s, fuerza, L, estado_recibe: estadoR, fin: AT + 14, desde: [xr + s * 0.06, yr + 0.1, zr], zr }; registro.push(r); fin = Math.max(fin, r.fin); return r;
  };

  // ------------------------------------------------------------ CONSECUENCIAS: lo que el golpe provoca. Reciben el resultado de la jugada (quién quedó en el aire, desde dónde, hacia qué lado).
  const SUELTOS = {};          // desde qué fotograma un despedido deja el sostén a doses
  const CONSECUENCIAS = {
    // Cae, rebota y derrapa; el suelo queda marcado. Deja a quien recibe «en_el_suelo».
    caeYRebota: (j, { alcance = 2.2, altura = 2.5 } = {}) => {
      const q = j.recibe, s = j.s, [x0, , z] = j.desde, L = j.L, AP = L + 14, CA = L + 36, RB = CA + 7, R2 = CA + 14, FD = R2 + 12, X = d => x0 + s * d * alcance / 2.2;
      pos(q, [L, j.desde], [L + 4, [X(0.6), altura * 0.6, z], 'out'], [AP, [X(1.15), altura, z], 'out'], [AP + 10, [X(1.5), altura * 0.97, z], 'lin'], [CA, [X(2.2), 0, z], 'in'], [RB, [X(2.55), 0.42, z], 'out'], [R2, [X(2.8), 0, z], 'in'], [FD, [X(3.0), 0, z], 'out']);
      pose(q, [L + 10, Z2.rVuela, 'out'], [AP + 2, Z2.rBola, 'io'], [AP + 12, Z2.rVuela, 'io'], [CA - 2, Z2.rVuela], [CA, pose2(Z2.rCaido, { apl: 0.7 }), 'salto'], [CA + 2, Z2.rRebote, 'salto'], [RB, Z2.rRebote], [R2, pose2(Z2.rCaido, { apl: 0.4 }), 'in'], [R2 + 4, Z2.rCaido, 'out']);
      EXTRAS.push({ q, f0: L, f1: CA - 1, giro: f => -s * 2 * Math.PI * m.EASE.io((f - L) / (CA - L)) }, { q, f0: L, f1: AP, calcos: 3 }, { q, f0: CA - 8, f1: CA - 1, calcos: 2 });
      HECHOS.push([CA - 1, () => marca('caida')], [CA, () => { const x = X(2.2) + s * 0.7; onda(x, z, 0.3, 1.9, 0.36); grieta(x, z, 0.75, 9); mancha(x, z, 0.5, 0.4); soltar('polvoC', V(x, 0.12, z + 0.3), V(0, 1.2, 0), 2.4, 6); }],
        [R2, () => { const x = X(2.8) + s * 0.7; mancha(x, z, 0.3, 0.3); soltar('polvoC', V(x, 0.1, z + 0.3), V(s * 0.9, 0.8, 0), 1.6, 3); }]);
      const xm = (lugar[j.pega][0] + x0) / 2;
      plano(L + 1, [L + 1, c([xm + s * 1.2, z], 9.6, { az: -6 * s, h: 2.8, ty: 1.3, yP: 1180 })], [AP + 6, c([xm + s * 2.2, z], 10.4, { az: -4 * s, h: 3.0, ty: 1.4, yP: 1180 }), 'out'], [CA - 1, c([xm + s * 2.9, z], 10.0, { az: -2 * s, h: 2.8, ty: 1.0, yP: 1220 }), 'io']);
      plano(CA, [CA, c([X(2.2) + s * 1.0, z], 8.4, { az: 8 * s, h: 1.6, ty: 0.6, yP: 1320 })], [FD, c([X(3.0) + s * 0.9, z], 8.0, { az: 6 * s, h: 1.6, ty: 0.6, yP: 1320 }), 'out']);
      lugar[q] = [X(3.0), 0, z]; est[q] = 'en_el_suelo'; ultimo[q] = FD;
      return { fin: FD + 8 };
    },

    // Queda en el aire: el golpe lo levanta y se queda flotando arriba, a la vista (no se va). `sube`: [x, y] del punto más alto; `queda`: [x, y] donde flota.
    // REMATE del largo (orden del piloto, parada 10): el rival no se borra; sale despedido, se achica y queda quieto y atrás, dentro de lo dibujado
    quedaAtras: (j, { a, escala = 0.26, dura = 46, vueltas = 2 } = {}) => {          // vueltas enteras: termina derecho, igual que el reposo (si no, salta al acabar el giro)
      const q = j.recibe, s = j.s, L = j.L, FIN = L + dura, ease = u => u * u * (3 - 2 * u);
      if (vueltas % 1) avisos.push(`quedaAtras: ${vueltas} vueltas no es entero; ${q} saltará al terminar el giro`);
      pos(q, [L, j.desde], [FIN, a, 'out']);
      pose(q, [L + 8, Z2.rVuela, 'io'], [L + 18, Z2.rBola, 'io'], [FIN - 10, Z2.rBola], [FIN, Z2.flota, 'io']);
      G[q].escala.push([L, esc[q]], [FIN, escala, 'out']);
      EXTRAS.push({ q, f0: L, f1: FIN, giro: f => -s * vueltas * 2 * Math.PI * ease(Math.min(1, (f - L) / (FIN - 4 - L))) }, { q, f0: L, f1: L + 3, calcos: 3 });
      HECHOS.push([L, () => marca('remate')]); SUELTOS[q] = L + 2;
      EXTRAS.push({ q, f0: L, f1: 1e9, grueso: f => 1 + 0.8 * Math.min(1, (f - L) / (FIN - L)) });          // pequeño y lejos, el trazo fino se pierde: engorda mientras se aleja (fotografía, bloque C)
      lugar[q] = a; est[q] = 'atras'; esc[q] = escala; ultimo[q] = FIN; registro.push({ accion: 'quedaAtras', q, f0: L, f1: FIN });
      return { fin: FIN };
    },
    quedaEnElAire: (j, { sube, queda, dura = 40, vueltas = 1 } = {}) => {
      const q = j.recibe, s = j.s, L = j.L, z = j.zr, FIN = L + dura, ease = u => u * u * (3 - 2 * u);
      pos(q, [L, j.desde], [L + 14, [sube[0], sube[1], z], 'out'], [FIN, [queda[0], queda[1], z], 'io']);
      pose(q, [L + 8, Z2.rVuela, 'io'], [L + 18, Z2.rBola, 'io'], [FIN - 12, Z2.rBola], [FIN - 2, Z2.flota, 'io']);
      EXTRAS.push({ q, f0: L, f1: FIN, giro: f => -s * vueltas * 2 * Math.PI * ease(Math.min(1, (f - L) / (FIN - 6 - L))) }, { q, f0: L, f1: L + 3, calcos: 3 });
      HECHOS.push([L, () => marca('despegue')]); SUELTOS[q] = L + 2;
      lugar[q] = [queda[0], queda[1], z]; est[q] = 'en_el_aire'; ultimo[q] = FIN;
      return { fin: FIN };
    },

    // Despedido por escalas: el golpe lo saca del lugar y cada escala se encoge hasta ser un punto de la siguiente.
    //   escalas: [{ nombre, pinta(g, lado), ancla: [ax, ay] }]  ancla = dónde vive la escala anterior dentro de esta (−0,5…0,5)
    //   razon: cuántas veces más grande es cada escala que la anterior en el dibujo; dura: fotogramas por escala.
    // La cámara sube con él; el lugar queda abajo. Deja a quien recibe «en_el_aire» (sigue alejándose): para volver hace falta otra jugada.
    //   Parada REAL (regla del dueño «producir o integrar», motor 9g): en vez de `pinta` trae `imagen` (ya cargada con cargarImagen), sobre fondo
    //   negro; se suma como luz (el negro no tapa), entra por movimiento y no por fundido. `tapar`: rectángulos [x, y, ancho, alto] en fracción de
    //   la imagen que se pintan de negro (rótulos). objetos: [{ imagen, parada, pos: [x, y] en fracción del lienzo de la parada, tam, delante, gira: grados por fotograma (da vueltas sobre sí, como todo lo que flota en el espacio; pedido del dueño 2026-12-05) }]
    //   = guiños de paso (motor 9h): van pegados a su parada, así que cruzan y se encogen con ella.
    despedidoPorEscalas: (j, { escalas, dura = 56, razon = 14, altura: alturaP = 60, base = 11, finalTam = 0.45, sube = 2.6, objetos = [], papel = false, ritmo = null, desdeEspacio = false, llega = false, siguen = [], centro = [0, 0], centroFin = null, vuelo = [[4.0, 1.2], [3.4, 0.3], [2.8, 0]] } = {}) => {          // vuelo: adelanto del despedido [dx, dy] al despegar, a mitad y al llegar (con `llega`)
      // desdeEspacio: la pelea ya ocurre arriba, junto a la primera parada (se ve desde el fotograma 0); llega: el despedido no se encoge ni se borra, llega a la última parada;
      // siguen: quiénes vuelan detrás; centro / centroFin: dónde queda la primera parada al empezar y la última al terminar, respecto al despedido (en el plano de las láminas)     // ritmo: [[fracción del tiempo, fracción del alejamiento], …] para detenerse en una parada y acelerar entre dos
      const { THREE, escena, lienzo } = m, q = j.recibe, s = j.s, [x0, , z] = j.desde, L = j.L, S0 = L + (desdeEspacio ? 6 : 16), FIN = S0 + dura * escalas.length, altura = desdeEspacio ? j.desde[1] : alturaP;
      const xe = x0 + s * 1.3, e0 = esc[q], real = escalas.some(e => e.imagen), ease = u => u * u * (3 - 2 * u);
      if (llega) {
        pos(q, [L, j.desde], [S0 + 10, [x0 + s * vuelo[0][0], altura + vuelo[0][1], z], 'out'], [FIN - 12, [x0 + s * vuelo[1][0], altura + vuelo[1][1], z], 'io'], [FIN, [x0 + s * vuelo[2][0], altura + vuelo[2][1], z], 'out']);
        pose(q, [L + 8, Z2.rVuela, 'io'], [S0 + 14, Z2.rBola, 'io'], [FIN - 30, Z2.rBola], [FIN - 8, Z2.flota, 'io']); SUELTOS[q] = L + 2;
        for (const a of siguen) {          // vuelan detrás y llegan con él
          const [xa, ya, za] = lugar[a], f0 = Math.max(L + 10, ultimo[a] + 1);
          const t0 = f0 + 16, t1 = FIN - 10, n = Math.max(1, Math.round((t1 - t0) / 20)), par0 = siguen.indexOf(a) % 2 ? -1 : 1;          // vuelan: suben y bajan y alternan dos dibujos, desfasados entre sí (no quedan congelados)
          pos(a, [f0, [xa, ya, za]], [t0, [xa + s * 0.7, ya + 0.5, za], 'io']); pose(a, [f0, G[a].pose.at(-1)[1]], [f0 + 10, Z2.vuela, 'io']);
          for (let i = 1; i <= n; i++) { const ff = t0 + Math.round((t1 - t0) * i / n), u = i / n, on = (i % 2 ? 1 : -1) * par0; pos(a, [ff, [xa + s * (0.7 - 0.3 * u) + on * 0.12, ya + 0.5 - 0.35 * u + on * 0.16, za], 'io']); if (ff <= FIN - 22) pose(a, [ff, on > 0 ? Z2.vuelaB : Z2.vuela, 'io']); }
          pos(a, [FIN, [xa + s * 0.3, ya, za], 'out']); pose(a, [FIN - 4, Z2.planea, 'io']); estela(a, f0 + 6, FIN - 14, [s * 3.2, 0.3]);          // quien sigue al despedido deja estela: se ve que vuela
          lugar[a] = [xa + s * 0.3, ya, za]; est[a] = 'en_el_aire'; ultimo[a] = FIN;
        }
      } else {
        pos(q, [L, j.desde], [L + 6, [x0 + s * 0.5, 3.2, z], 'out'], [S0, [xe, altura, z], real ? 'io' : 'in'], [FIN, [xe + s * 0.9, altura + 1.5, z], 'out']);
        pose(q, [L + 10, Z2.rVuela, 'out'], [S0 + 10, Z2.rBola, 'io'], [S0 + 34, Z2.rVuela, 'io'], [FIN - 20, Z2.rBola, 'io'], [FIN, Z2.rVuela, 'io']);
        G[q].escala.push([S0, e0], [FIN - 6, e0 * 0.1, 'io'], [FIN, 0.001, 'in']); G[q].visible.push([FIN, false]);
      }   // se aleja hasta ser un punto y se borra: ese es el remate
      EXTRAS.push({ q, f0: L, f1: FIN, giro: llega ? (f => -s * 4 * Math.PI * ease(Math.min(1, (f - L) / (FIN - 30 - L)))) : (f => -s * 2 * Math.PI * (m.EASE.out(Math.min(1, (f - L) / (S0 - L))) * 0.75 + Math.max(0, f - S0) / 56)) }, { q, f0: L, f1: desdeEspacio ? L + 3 : real ? L + 8 : S0, calcos: 3 });      // llega: dos vueltas y termina derecho
      // las láminas: planos detrás del despedido; todas comparten el punto donde quedó el lugar de partida
      const ZL = z - 7, T = 4096, CONTROL = { bordes: [], cruces: [], guinos: [] }, CABEZA = 0.72;      // controles automáticos previos a las firmas (motor, ciclo de abaratar); CABEZA = diámetro de la cabeza de Tin en el mundo
      const pintaReal = e => (g, L) => {          // la imagen entera dentro del lienzo cuadrado, rótulos tapados y bordes fundidos a negro (sumada como luz, el negro no se ve)
        const im = e.imagen, f = Math.min(L / im.width, L / im.height), w = im.width * f, h = im.height * f, x = (L - w) / 2, y = (L - h) / 2;
        g.fillStyle = '#000'; g.fillRect(0, 0, L, L); g.save(); if (e.gira) { g.translate(L / 2, L / 2); g.rotate(e.gira * Math.PI / 180); g.translate(-L / 2, -L / 2); } g.drawImage(im, x, y, w, h); g.restore();
        for (const [tx, ty, tw, th] of e.tapar || []) g.fillRect(x + tx * w, y + ty * h, tw * w, th * h);
        if (e.niveles) {                           // recorta el punto negro (ruido de fondo de la imagen) y sube la ganancia: sin esto el recuadro se ve como una losa más clara que el negro
          const [neg, gan] = e.niveles, d = g.getImageData(0, 0, L, L), px = d.data, n0 = neg * 255;
          for (let i = 0; i < px.length; i += 4) { const mx = Math.max(px[i], px[i + 1], px[i + 2]); if (mx <= n0) { px[i] = px[i + 1] = px[i + 2] = 0; } else { const f2 = (mx - n0) / mx * gan; px[i] = Math.min(255, px[i] * f2); px[i + 1] = Math.min(255, px[i + 1] * f2); px[i + 2] = Math.min(255, px[i + 2] * f2); } }
          g.putImageData(d, 0, 0);
        }
        g.save(); g.translate(L / 2, L / 2); g.scale(w / 2, h / 2);          // máscara radial a negro: la imagen no tiene borde
        const gr = g.createRadialGradient(0, 0, e.mascara || 0.6, 0, 0, 1); gr.addColorStop(0, 'rgba(0,0,0,0)'); gr.addColorStop(1, 'rgba(0,0,0,1)'); g.fillStyle = gr; g.fillRect(-3, -3, 6, 6); g.restore();
        let mxB = 0; for (const [bx, by, bw, bh] of [[x, y, w, 1], [x, y + h - 1, w, 1], [x, y, 1, h], [x + w - 1, y, 1, h]]) { const d = g.getImageData(Math.round(bx), Math.round(by), Math.max(1, Math.round(bw)), Math.max(1, Math.round(bh))).data; for (let i = 0; i < d.length; i += 4) mxB = Math.max(mxB, d[i], d[i + 1], d[i + 2]); }
        CONTROL.bordes.push({ parada: e.nombre, maximo_en_el_borde: mxB, pasa: mxB <= 4 });
      };
      const laminas = escalas.map((e, i) => {
        const tex = new THREE.CanvasTexture(e.imagen ? lienzo(T, T, pintaReal(e)) : lienzo(1024, 1024, g => e.pinta(g, 1024))); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
        const malla = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: tex, transparent: true, depthWrite: false, blending: e.imagen ? THREE.AdditiveBlending : THREE.NormalBlending })); malla.visible = false; malla.renderOrder = -5 - i; escena.add(malla);
        return { malla, e };
      });
      let negro = null;                           // el cielo del entorno no es negro: detrás de las paradas reales va un telón negro que entra durante la subida
      if (real) { negro = new THREE.Mesh(new THREE.PlaneGeometry(600, 600), new THREE.MeshBasicMaterial({ color: 0x000000, transparent: true, depthWrite: false })); negro.visible = false; negro.renderOrder = -20; negro.position.set(xe, altura, ZL - 2); escena.add(negro); }
      const pasos = objetos.map(o => {
        const tex = new THREE.Texture(o.imagen); tex.colorSpace = THREE.SRGBColorSpace; tex.needsUpdate = true;
        const malla = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: tex, transparent: true, depthWrite: false })); malla.visible = false; malla.renderOrder = -2; escena.add(malla);
        return { malla, o, visto: [] };
      });
      const conPapel = desdeEspacio ? ids : [q];          // en el espacio el borde de tijera lo llevan los tres (aviso del Creador: el cuerpo gris oscuro solo se separa del negro por ese borde)
      if (papel && TRAJE) for (const id of conPapel) EXTRAS.push({ q: id, f0: desdeEspacio ? 0 : L + 1, f1: desdeEspacio || llega ? 1e9 : FIN, papel: true });
      const LOG = Math.log(Math.pow(razon, escalas.length - 1) / finalTam);
      const avance = f => { const u = Math.min(1, Math.max(0, (f - S0) / (FIN - S0))); if (!ritmo) return u; const pts = [[0, 0], ...ritmo, [1, 1]]; for (let i = 1; i < pts.length; i++) if (u <= pts[i][0]) return pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * (u - pts[i - 1][0]) / (pts[i][0] - pts[i - 1][0] || 1); return 1; };   // la última escala termina a 0,8 del tamaño base: se queda en pantalla
      const recorta = () => {
        if (papel) for (const idP of conPapel) if (!personajes[idP]._papel && personajes[idP].despues) {          // recorte de papel: borde blanco de tijera alrededor de la figura (regla del Creador para fondos reales)
          const pj = personajes[idP], d0 = pj.despues, tmp = document.createElement('canvas'); tmp.width = pj.cv.width; tmp.height = pj.cv.height; pj._papel = true;
          pj.despues = function (extra) {
            if (extra && extra.papel && !window.SECO) {          // en seco no se pinta: el control ensancha la silueta al medir
              const t = tmp.getContext('2d'), g = this.cv.getContext('2d'), r = 5; t.globalCompositeOperation = 'source-over'; t.clearRect(0, 0, tmp.width, tmp.height); t.drawImage(this.cv, 0, 0);
              t.globalCompositeOperation = 'source-in'; t.fillStyle = '#ffffff'; t.fillRect(0, 0, tmp.width, tmp.height);
              g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'destination-over'; g.globalAlpha = 1;
              for (let a = 0; a < 12; a++) g.drawImage(tmp, Math.cos(a * Math.PI / 6) * r, Math.sin(a * Math.PI / 6) * r);
              g.restore(); this.tex.needsUpdate = true;
            }
            return d0.call(this, extra);
          };
        }
      };
      PREVIOS.push(recorta);          // antes de dibujar cada fotograma, también el 0 (esqueleto2 se instala después del guion)
      CADA.push(f => {
        if (negro) { negro.visible = desdeEspacio || f >= L + 4; negro.material.opacity = desdeEspacio ? 1 : Math.min(1, Math.max(0, (f - (L + 4)) / (S0 - L - 8))); }
        if (!desdeEspacio && f < L + 6) { for (const l of laminas) l.malla.visible = false; for (const o of pasos) o.malla.visible = false; return; }
        const entra = Math.min(1, Math.max(0, (f - (S0 - 3)) / 18)), zoom = Math.exp(-LOG * avance(f));   // fundido de 20 fotogramas: sin salto de luz a pantalla completa
        const u = Math.min(1, Math.max(0, (f - S0) / (FIN - S0))), llega = real ? ease(Math.min(1, Math.max(0, (f - (L + 6)) / (S0 - L - 6)))) : 1, piv = [xe - 1.1 + (1.1 + laminas.at(-1).e.ancla[0] * base * finalTam) * ease(u), (f < S0 && real ? pista(G[q].pos, f)[1] : altura) - 3.4 - 10 * (1 - llega) + sube * ease(u)];   // parada real: antes de llegar va siempre por debajo del despedido y entra en cuadro desde abajo      // el lugar de partida: abajo, y va subiendo al centro
        if (desdeEspacio) {          // la primera parada empieza en «centro» y la última termina en «centroFin», medidos desde el despedido
          let cx = 0, cy = 0, ld = base * zoom, c0 = null; laminas.forEach((l, i) => { if (i) ld *= razon; cx += l.e.ancla[0] * ld; cy += l.e.ancla[1] * ld; if (!i) c0 = [cx, cy]; });
          const e = ease(u), cf = centroFin || centro;
          piv[0] = x0 + centro[0] + (cf[0] - centro[0]) * e + c0[0]; piv[1] = altura + centro[1] + (cf[1] - centro[1]) * e - c0[1];          // la primera parada va de «centro» a «centroFin» encogiéndose; las demás cuelgan de ella por sus anclas
        }
        let ax = 0, ay = 0, lado = base * zoom;
        laminas.forEach((l, i) => {
          if (i) lado *= razon;
          ax += l.e.ancla[0] * lado; ay += l.e.ancla[1] * lado;
          const [eA, eB] = l.e.entra || [5, 3], baja = l.e.sube ? -l.e.sube * (1 - ease(Math.min(1, Math.max(0, (base * eA - lado) / (base * (eA - eB)))))) : 0;      // sube: la parada entra en cuadro desde abajo, por movimiento, en vez de aclararse
          l.malla.scale.set(lado, lado, 1); l.malla.position.set(piv[0] - ax, piv[1] + ay + baja, ZL - i * 0.05);
          l.malla.material.opacity = (l.e.imagen ? 1 : entra) * Math.min(1, lado / (l.e.adios || 0.5)) * (l.e.sube ? 1 : 1) * (i && !l.e.sube ? Math.min(1, Math.max(0, (base * (l.e.entra || [5, 3])[0] - lado) / (base * ((l.e.entra || [5, 3])[0] - (l.e.entra || [5, 3])[1])))) : (i && lado > base * (l.e.entra || [5, 3])[0] ? 0 : 1));   // la siguiente escala aparece cuando ya cabe en pantalla; entra: [empieza, completa] en veces la base
          l.malla.visible = lado > 0.04 && lado < 900 && l.malla.material.opacity > 0.01; l.lado = lado; l.cx = piv[0] - ax; l.cy = piv[1] + ay + baja;
          if (l.e.astro && l.malla.visible && l.malla.material.opacity > 0.3 && (desdeEspacio || f >= L + 6) && (llega || f < FIN)) {          // control (i): nadie cruza sobre el cuerpo iluminado (medido en pantalla: la lámina está más lejos que ellos)
            const ax0 = l.cx + l.e.astro[0] * lado, ay0 = l.cy - l.e.astro[1] * lado, zL = ZL - i * 0.05, pa = window.proyecta(ax0, ay0, zL), ra = Math.abs(window.proyecta(ax0 + l.e.astro[2] * lado, ay0, zL)[0] - pa[0]);
            for (const qq of (desdeEspacio ? ids : [q])) {
              if (est[qq] === 'fuera') continue;
              const pr = pista(G[qq].pos, f), er = pista(G[qq].escala, f), pc = window.proyecta(pr[0], pr[1] + 0.6 * er, pr[2]), rc = Math.abs(window.proyecta(pr[0] + 1.1 * er, pr[1] + 0.6 * er, pr[2])[0] - pc[0]);
              const libre = Math.hypot(pc[0] - pa[0], pc[1] - pa[1]) - ra - rc;
              if (libre < 0) CONTROL.cruces.push({ f, quien: qq, parada: l.e.nombre, falta_px: Math.round(-libre) });
            }
          }
        });
        for (const o of pasos) {
          const l = laminas[o.o.parada || 0], an = o.o.tam * l.lado, al = an * o.o.imagen.height / o.o.imagen.width;
          o.malla.scale.set(an, al, 1); o.malla.rotation.z = (o.o.gira || 0) * f * Math.PI / 180; const llegaO = ease(Math.min(1, Math.max(0, (4 - an) / 1.1))), fueraO = (1 - llegaO) * 7 * Math.sign(o.o.pos[0] - 0.5 || 1); o.malla.position.set(l.cx + (o.o.pos[0] - 0.5) * l.lado + fueraO, l.cy - (o.o.pos[1] - 0.5) * l.lado, o.o.delante ? z + 0.4 : ZL + 1);
          o.malla.material.opacity = Math.min(1, Math.max(0, (an - (o.o.minimo || 0.12)) / 0.25)); o.malla.visible = l.malla.visible && an < 4 && o.malla.material.opacity > 0.02; if (o.malla.visible) o.visto.push([f, +(al * (o.o.relleno || 0.6) / CABEZA).toFixed(2)]);
        }
        CONTROL.guinos = pasos.map(o => { const en = o.visto.filter(v => v[1] >= 0.6 && v[1] <= 1.2); return { nombre: o.o.nombre, fotogramas_visibles: o.visto.length, desde: o.visto[0], hasta: o.visto.at(-1), fotogramas_entre_0_6_y_1_2_cabezas: en.length, pasa: en.length >= 12 }; });
        window.MEDIDAS = window.MEDIDAS || {}; window.MEDIDAS.control_empalme = { ...CONTROL, cruces: CONTROL.cruces.slice(0, 40), n_cruces: CONTROL.cruces.length };
      });
      const xm = (lugar[j.pega][0] + x0) / 2;
      if (!desdeEspacio) plano(L + 1, [L + 1, c([xm + s * 0.8, z], 9.6, { az: -6 * s, h: 2.8, ty: 1.3, yP: 1180 })], [L + 6, c([xm + s * 0.9, z], 10.2, { az: -4 * s, h: 4.4, ty: 3.2, yP: 1100 }), 'out'], [S0, c([xe, z], 9.0, { az: 0, h: altura + 0.4, ty: altura, yP: 900 }), real ? 'io' : 'in'], [FIN, c([xe + s * 0.4, z], 9.0, { az: 0, h: altura + 1.2, ty: altura + 0.8, yP: 900 }), 'out']);
      const entraEscala = i => { if (!i) return S0 - 2; const obj = Math.log(Math.pow(razon, i) / (escalas[i].entra || [5, 3])[0]); for (let f = S0; f <= FIN; f++) if (LOG * avance(f) >= obj) return f; return FIN; };      // fotograma en que la escala i empieza a verse
      HECHOS.push([L, () => marca('despegue')], ...escalas.map((e, i) => [entraEscala(i), () => marca('escala_' + (e.nombre || i))]));
      lugar[q] = llega ? [x0 + s * 2.8, altura, z] : [xe + s * 0.9, altura + 1.5, z]; est[q] = 'en_el_aire'; ultimo[q] = FIN;
      return { fin: FIN, escalas: escalas.map((e, i) => ({ nombre: e.nombre, f0: entraEscala(i) })) };
    },
  };
  const consecuencia = (tipo, j, params) => { const r = CONSECUENCIAS[tipo](j, params); r.tipo = tipo; r.de = j.jugada; registro.push({ consecuencia: tipo, ...r }); fin = Math.max(fin, r.fin); return r; };

  // ------------------------------------------------------------ cierre: arma lo que escena.html espera de un guion
  const cerrar = (N = fin + 12, caras = []) => {
    for (const q of ids) { if (!G[q].pos.length) fuera(q); for (const kk of ['pos', 'pose', 'escala']) G[q][kk].sort((a, b) => a[0] - b[0]); pos(q, [N + 1, G[q].pos.at(-1)[1]]); pose(q, [N + 1, G[q].pose.at(-1)[1]]); }
    const cruces = []; for (const q of ids) for (const kk of ['pos', 'pose', 'escala']) { const t = G[q][kk]; for (let i = 1; i < t.length; i++) if (t[i][0] < t[i - 1][0]) cruces.push(`${q}.${kk}: f${t[i - 1][0]} y f${t[i][0]}`); }
    PLANOS.sort((a, b) => a[0] - b[0]); HECHOS.sort((a, b) => a[0] - b[0]);
    const extra = (id, f) => { for (const fn of PREVIOS) fn(); let o = null; for (const e of EXTRAS) if (e.q === id && f >= e.f0 && f <= e.f1) { o = o || {}; if (e.calcos) o.calcos = e.calcos; if (e.arco) o.arco = e.arco; if (e.giro) o.giro = e.giro(f); if (e.grueso) o.grueso = e.grueso(f); if (e.papel) { o.papel = true; o.tinta = PAPELES.reduce((mx, fn) => Math.max(mx, Math.min(1, Math.max(0, fn(f)))), 0); } if (e.lapiz) o.lapiz = e.lapiz; if (e.boceto) o.boceto = Math.floor(f / 3); } return o; };
    const peleaFin = Math.max(...registro.filter(r => r.k).map(r => r.k + 60), 0), k0 = Math.min(...registro.filter(r => r.k).map(r => r.k));
    const sosten = (id, f) => (f >= k0 - 16 && f <= peleaFin && !(SUELTOS[id] !== undefined && f >= SUELTOS[id])) ? Math.floor(f / 2) * 2 : f;
    const camara = (f, cam) => {
      let p = PLANOS[0]; for (const w of PLANOS) if (f >= w[0]) p = w;
      const v = pista(p[1], f), a = v.az * Math.PI / 180, foco = (m.H / 2) / Math.tan(v.fov * Math.PI / 360);
      if (Math.abs(cam.fov - v.fov) > 1e-6) { cam.fov = v.fov; cam.updateProjectionMatrix(); }
      const baja = Math.atan2(v.h - v.ty, v.D) - Math.atan((v.yP * m.H / 1920 - m.H / 2) / foco);   // yP se escribe sobre 1920 de alto; en 16:9 se reparte igual
      cam.position.set(v.t[0] + Math.sin(a) * v.D, v.h, v.t[1] + Math.cos(a) * v.D); cam.lookAt(v.t[0], v.h - v.D * Math.tan(baja), v.t[1]);
    };
    // CONTROL DE PERSONAJES (motor, ciclo de abaratar 2026-12-05): la silueta dibujada de cada uno (con su giro), llevada a pantalla en celdas de 20 px.
    // Mide quién se sale del cuadro, quién se monta sobre quién y cuánto mide cada uno; lo juzga herramientas/control_de_personajes.py antes de las firmas.
    const OC = { celda: 20, fuera: [], solape: [], alto: [], contactos: [] }, chico = document.createElement('canvas'); chico.width = chico.height = 64;
    const gch = chico.getContext('2d', { willReadFrequently: true }), vv = new m.THREE.Vector3();
    CADA.push(f => {
      const nx = Math.ceil(m.W / OC.celda), mapas = {}, altos = { f }, puntos = {}, mide = registro.some(r => r.k === f); m.camara.updateMatrixWorld();
      for (const q of ids) {
        const pj = personajes[q]; if (!pj.malla.visible || !pj.cv) continue;
        gch.clearRect(0, 0, 64, 64); gch.drawImage(pj.cv, 0, 0, 64, 64); if (window.SECO && pj._papel) for (let a = 0; a < 8; a++) gch.drawImage(pj.cv, Math.cos(a * Math.PI / 4) * 0.4, Math.sin(a * Math.PI / 4) * 0.4, 64, 64);          // en seco el borde de papel (5 px de 1024) no se pinta: se ensancha aquí
        const d = gch.getImageData(0, 0, 64, 64).data; pj.malla.updateMatrixWorld();
        const set = new Set(), pts = mide ? (puntos[q] = []) : null; let fu = 0, n = 0, y0 = 1e9, y1 = -1e9, x0 = 1e9, x1 = -1e9;
        for (let jj = 0; jj < 64; jj++) for (let ii = 0; ii < 64; ii++) if (d[(jj * 64 + ii) * 4 + 3] > 40) {
          n++; vv.set((ii + 0.5) / 64 - 0.5, 0.5 - (jj + 0.5) / 64, 0).applyMatrix4(pj.malla.matrixWorld).project(m.camara);
          const x = (vv.x + 1) / 2 * m.W, y = (1 - vv.y) / 2 * m.H; y0 = Math.min(y0, y); y1 = Math.max(y1, y); x0 = Math.min(x0, x); x1 = Math.max(x1, x); if (pts) pts.push([x, y]);
          if (x < 0 || y < 0 || x >= m.W || y >= m.H) fu++; else set.add(Math.floor(y / OC.celda) * nx + Math.floor(x / OC.celda));
        }
        mapas[q] = set; altos[q] = [Math.round(x1 - x0), Math.round(y1 - y0)]; if (fu) OC.fuera.push({ f, quien: q, celdas: fu, de: n });
      }
      const qs = Object.keys(mapas); for (let a = 0; a < qs.length; a++) for (let b = a + 1; b < qs.length; b++) { let n = 0; for (const v of mapas[qs[a]]) if (mapas[qs[b]].has(v)) n++; if (n) OC.solape.push({ f, a: qs[a], b: qs[b], celdas: n }); }
      OC.alto.push(altos);
      for (const r of registro) if (r.k === f && puntos[r.recibe]) {          // GOLPE CONECTA: del puño que pega (y de su estrella) a la silueta dibujada del que recibe, en el fotograma de contacto
        const pj = personajes[r.pega], rc = personajes[r.recibe], gancho = r.jugada === 'gancho_ascendente', mano = (gancho || r.jugada === 'agarre' ? pj.manoAtrasMundo : pj.manoMundo).clone();
        const pm = window.proyecta(mano.x, mano.y, mano.z), pe = window.proyecta(mano.x + r.s * (gancho ? 0.2 : 0.12), mano.y + (gancho ? 0.12 : 0), mano.z), cab = window.proyecta(pj.cabezaMundo.x, pj.cabezaMundo.y, pj.cabezaMundo.z), tope = window.proyecta(pj.cabezaMundo.x, pj.cabezaMundo.y + pj.radioCabeza, pj.cabezaMundo.z);
        let d = 1e9, de = 1e9; for (const [x, y] of puntos[r.recibe]) { d = Math.min(d, Math.hypot(x - pm[0], y - pm[1])); de = Math.min(de, Math.hypot(x - pe[0], y - pe[1])); }
        const R = n => +n.toFixed(3);
        const cr = window.proyecta(rc.cabezaMundo.x, rc.cabezaMundo.y, rc.cabezaMundo.z), tr = window.proyecta(rc.cabezaMundo.x, rc.cabezaMundo.y + rc.radioCabeza, rc.cabezaMundo.z), ma = window.proyecta(pj.manoAtrasMundo.x, pj.manoAtrasMundo.y, pj.manoAtrasMundo.z);
        OC.contactos.push({ f, jugada: r.jugada, pega: r.pega, recibe: r.recibe, fuerza: r.fuerza, estorba: !!r.estorba, estrella: r.estrella !== false, estado_recibe: r.estado_recibe || '', radio_recibe: Math.round(cr[1] - tr[1]), mano_a_cabeza_recibe: Math.round(Math.min(Math.hypot(pm[0] - cr[0], pm[1] - cr[1]), r.estorba ? Math.hypot(ma[0] - cr[0], ma[1] - cr[1]) : 1e9)), puno: pm.map(Math.round), dist: Math.round(d), dist_estrella: Math.round(de), radio: Math.round(cab[1] - tope[1]), puno_a_cabeza: Math.round(Math.hypot(pm[0] - cab[0], pm[1] - cab[1])), entre_cabezas: (() => { const c2 = window.proyecta(rc.cabezaMundo.x, rc.cabezaMundo.y, rc.cabezaMundo.z), t2 = window.proyecta(rc.cabezaMundo.x, rc.cabezaMundo.y + rc.radioCabeza, rc.cabezaMundo.z); return Math.round(Math.hypot(c2[0] - cab[0], c2[1] - cab[1]) - (c2[1] - t2[1]) - (cab[1] - tope[1])); })(),
          mundo: { puno: [R(mano.x), R(mano.y)], pega: G[r.pega] && [R(pj.caderaMundo.x), R(pj.caderaMundo.y)], cabeza_recibe: [R(rc.cabezaMundo.x), R(rc.cabezaMundo.y)], radio_recibe: R(rc.radioCabeza), cadera_recibe: [R(rc.caderaMundo.x), R(rc.caderaMundo.y)] } });
      }
    });
    window.MEDIDAS = window.MEDIDAS || {}; window.MEDIDAS.personajes = OC;
    Object.assign(window.MEDIDAS, { calcos: EXTRAS.filter(e => e.calcos).map(e => ({ q: e.q, f0: e.f0, f1: e.f1 })), lapiz: EXTRAS.filter(e => e.lapiz).map(e => ({ q: e.q, f0: e.f0, f1: Math.min(e.f1, N), mano: e.lapiz })), relevos: RELEVOS, salidas: SALIDAS, rival_base: MEDIDAS2.rivalBase, laminas: LAMINAS.map(l => ({ nombre: l.nombre, tipo: l.tipo, visto: l.visto, sobre: l.sobre, color: l.color, get entra() { return l.entra; }, get sale() { return l.sale; }, get vmax() { return l.vmax; }, rapidos: l.rapidos, get apaga() { return l.apaga ?? null; } })), gestos: GESTOS });
    window.MEDIDAS = window.MEDIDAS || {}; Object.assign(window.MEDIDAS, { papel: PAPELES.map(op => { const medios = []; for (let f = 0; f <= N; f++) { const o = Math.min(1, Math.max(0, op(f))); if (o > 0.001 && o < 0.999) medios.push([f, +o.toFixed(3)]); } return { color: op._color, z: op._z, medios }; }), planos: PLANOS.map((p, i) => ({ f0: p[0], nombre: 'P' + (i + 1) })), jugadas: registro.map(r => ({ ...r, giro: undefined })), avisos, claves_cruzadas: cruces });
    if (avisos.length) console.error('ENCADENADO: ' + avisos.join(' | '));
    if (cruces.length) console.error('CLAVES CRUZADAS: ' + cruces.join(' | '));
    const todas = ['duda_0', 'duda_1', 'duda_2', 'duda_3', 'tin_concentrado', 'tin_eureka', 'tan_curiosidad', 'tin_curiosidad', ...caras];
    return { claras: registro.some(r => r.accion === 'cruce'), porFotogramas: true, esqueleto2: true, FIN: N, velocidad: () => 1, reloj: () => 1, G, CAM: null, camara, HECHOS, caras: [...new Set(todas)], extra, sosten, cadaCuadro: (S, dS, f) => { for (const fn of CADA) fn(f); }, encara: true, pistas: true, respira: false };
  };

  // ------------------------------------------------------------ el rival crece (solo él): sube por escalones mientras nadie responde. `pasos` en escala del motor (tope 1,5 de Tin = 1,5 / rivalBase)
  const crece = (q, f0, pasos, cada = 12) => {
    let f = f0; G[q].escala.push([f0, esc[q]]);
    pasos.forEach((e, i) => { const tope = i < pasos.length - 1 ? e * 1.04 : e; G[q].escala.push([f + 3, tope, 'out'], [f + 6, e, 'io'], [f + cada, e]); f += cada; });      // el último escalón no se pasa: es el tope
    pose(q, [f0 - 4, G[q].pose.at(-1)[1]], [f0 + 2, Z2.crece, 'out'], [f, Z2.crece]);
    esc[q] = pasos.at(-1); ultimo[q] = f; fin = Math.max(fin, f); registro.push({ accion: 'crece', q, f0, f1: f }); return { fin: f };
  };

  // ------------------------------------------------------------ LÁMINAS sueltas: lo real («donde estamos») y lo dibujado («la comparación que se pone al lado»), orden del Motor, sección 13.
  //   pos(f) → [x, y] y tam(f) → ancho en el mundo; las pone el guion. El paso de un tipo a otro pide un gesto declarado: gesto(q, f0, f1). Lo juzga control_de_personajes.py.
  const LAMINAS = [], GESTOS = [];
  const lamina = ({ nombre, imagen: im0, tipo = 'dibujado', pos: pl, tam, z = -2.4, niveles = [0.16, 1.19], mascara = 0.6, orden = null }) => {          // orden: para un objeto que va por delante de la hoja del cuaderno (la moneda tras el cruce); sin él, la lámina queda detrás de la hoja
    // lo real se suma como luz sobre el negro: se le corta el punto negro y se funde el borde a negro, para que no se vea el recuadro de la imagen (motor 9g)
    const imagen = tipo !== 'real' ? im0 : m.lienzo(1024, Math.round(1024 * im0.height / im0.width), g => {
      const W = 1024, H = Math.round(1024 * im0.height / im0.width); g.drawImage(im0, 0, 0, W, H);
      const d = g.getImageData(0, 0, W, H), px = d.data, n0 = niveles[0] * 255;
      for (let i = 0; i < px.length; i += 4) { const mx = Math.max(px[i], px[i + 1], px[i + 2]); if (mx <= n0) px[i] = px[i + 1] = px[i + 2] = 0; else { const f2 = (mx - n0) / mx * niveles[1]; px[i] = Math.min(255, px[i] * f2); px[i + 1] = Math.min(255, px[i + 1] * f2); px[i + 2] = Math.min(255, px[i + 2] * f2); } }
      g.putImageData(d, 0, 0); g.save(); g.translate(W / 2, H / 2); g.scale(W / 2, H / 2);
      const gr = g.createRadialGradient(0, 0, mascara, 0, 0, 1); gr.addColorStop(0, 'rgba(0,0,0,0)'); gr.addColorStop(1, 'rgba(0,0,0,1)'); g.fillStyle = gr; g.fillRect(-3, -3, 6, 6); g.restore();
    });
    const { THREE, escena } = m, tex = new THREE.Texture(imagen); tex.colorSpace = THREE.SRGBColorSpace; tex.needsUpdate = true;
    const malla = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: tex, transparent: true, depthWrite: false, blending: tipo === 'real' ? THREE.AdditiveBlending : THREE.NormalBlending }));
    malla.visible = false; malla.renderOrder = orden ?? (-6 - LAMINAS.length); escena.add(malla);
    const l = { nombre, tipo, malla, visto: [], entra: null, sale: null, vmax: [0, 0], rapidos: [], sobre: [], color: null }; LAMINAS.push(l);
    try { const cc = document.createElement('canvas'); cc.width = cc.height = 32; const gc = cc.getContext('2d', { willReadFrequently: true }); gc.drawImage(imagen, 0, 0, 32, 32); const dd = gc.getImageData(8, 8, 16, 16).data; let s = [0, 0, 0], nn = 0; for (let i = 0; i < dd.length; i += 4) { const al = dd[i + 3] / 255; s[0] += dd[i] * al; s[1] += dd[i + 1] * al; s[2] += dd[i + 2] * al; nn++; } if (nn) l.color = s.map(v => Math.round(v / nn)); } catch (e) {}      // color medio del centro: el control cruza con él el fucsia del rival
    let _pa = null, _pa0 = false;          // _pa0: ya existía (encendida) antes de asomar al cuadro
    CADA.push(f => {
      const d = tam(f), p = pl(f); malla.visible = d > 0.03; if (!malla.visible) { if (_pa && _pa[2] === f - 1 && _pa[3]) l.apaga = f - 1; _pa = null; return; }          // se apagó estando a la vista
      malla.scale.set(d, d * imagen.height / imagen.width, 1); malla.position.set(p[0], p[1], z);
      const a = window.proyecta(p[0], p[1], z), b = window.proyecta(p[0] + d / 2, p[1], z), r = Math.abs(b[0] - a[0]);
      const margen = +(Math.max(-a[0], a[0] - m.W, -a[1], a[1] - m.H) / Math.max(r, 1)).toFixed(2);      // cuánto queda el centro fuera del cuadro, en radios (negativo: dentro)
      if (a[0] + r > 0 && a[0] - r < m.W && a[1] + r > 0 && a[1] - r < m.H) { if (!l.visto.length) l.entra = { f, ancho: Math.round(2 * r), centro_dentro: a[0] >= 0 && a[0] < m.W && a[1] >= 0 && a[1] < m.H, cuadro: m.W, margen, nace: !_pa0 }; l.visto.push(f); l.sale = { f, margen, ancho: Math.round(2 * r) };
        if (_pa && _pa[2] === f - 1) { const v = Math.hypot(a[0] - _pa[0], a[1] - _pa[1]); if (v > l.vmax[0]) l.vmax = [Math.round(v), f]; if (v > 31 * m.W / 1920) l.rapidos.push([Math.round(v), f, Math.round(2 * r)]); }
        const rv = personajes.duda; if (rv && rv.malla.visible && rv.cabezaMundo) { const c = window.proyecta(rv.cabezaMundo.x, rv.cabezaMundo.y, rv.cabezaMundo.z); if (Math.hypot(c[0] - a[0], c[1] - a[1]) < 0.85 * r && z > -3.5) l.sobre.push(f); } }
      _pa = [a[0], a[1], f, a[0] + r > 0 && a[0] - r < m.W && a[1] + r > 0 && a[1] - r < m.H]; _pa0 = true;
    });
    return l;
  };
  const gesto = (q, f0, f1) => GESTOS.push({ q, f0, f1 });
  // ESTELA de vuelo (pedido del dueño al ver el bloque B, 2026-12-05: «se ve que van volando pero no hay nada que haga alusión a eso, tipo como el aire que se ve
  // salir de los cohetes»): mientras q vuela, de f0 a f1, suelta bocanadas por los pies hacia atrás. `v`: hacia dónde vuela [x, y] en unidades por segundo
  // (en un viaje por escalas el personaje casi no se mueve en el mundo: lo que se aleja es el fondo); a eso se suma su movimiento real.
  const ESTELAS = [];
  const estela = (q, f0, f1, v = [3, 0]) => ESTELAS.push({ q, f0, f1, v });
  CADA.push(f => { for (const e of ESTELAS) if (f >= e.f0 && f <= e.f1 && f % 3 === 0 && personajes[e.q].malla.visible) {
    const a = pista(G[e.q].pos, f - 1), b = pista(G[e.q].pos, f), vx = e.v[0] + (b[0] - a[0]) * 30, vy = e.v[1] + (b[1] - a[1]) * 30, pj = personajes[e.q];
    const pie = pj.pieMundo.clone().add(pj.pieAtrasMundo).multiplyScalar(0.5);
    soltar('estela', pie, V(-vx * 0.8, -vy * 0.8, 0), 0.55, 1);          // sueltas y desparejas: bocanadas, no un collar
  } });
  // el espacio sin viaje: telón negro detrás de todo y borde de tijera en los tres desde el fotograma 0
  // borde = el contorno blanco («borde de tijera»). Regla del dueño (2026-12-11): Tin y Tan sin trajes especiales; el contorno va apagado
  // y solo se enciende si la pieza trae `traje_autorizado` (lo comprueba el compilador). Sin borde queda solo el telón negro.
  let TRAJE = false; const permitirTraje = v => { TRAJE = !!v; };          // el contorno del viaje al espacio corre bajo el mismo permiso (Motor, 2026-12-11)
  const espacio = (borde = false) => {
    const { THREE, escena } = m, negro = new THREE.Mesh(new THREE.PlaneGeometry(900, 900), new THREE.MeshBasicMaterial({ color: 0x000000, depthWrite: false })); negro.renderOrder = -30; negro.position.set(0, 60, -12); escena.add(negro);
    if (!borde) return;
    for (const id of ids) EXTRAS.push({ q: id, f0: 0, f1: 1e9, papel: true });
    PREVIOS.push(() => { for (const idP of ids) if (!personajes[idP]._papel && personajes[idP].despues) {
      const pj = personajes[idP], d0 = pj.despues, tmp = document.createElement('canvas'); tmp.width = pj.cv.width; tmp.height = pj.cv.height; pj._papel = true;
      pj.despues = function (extra) {
        if (extra && extra.papel && !window.SECO) {          // en seco no se pinta: el control ensancha la silueta al medir
          const t = tmp.getContext('2d'), g = this.cv.getContext('2d'), r = 5; t.globalCompositeOperation = 'source-over'; t.clearRect(0, 0, tmp.width, tmp.height); t.drawImage(this.cv, 0, 0);
          t.globalCompositeOperation = 'source-in'; t.fillStyle = '#ffffff'; t.fillRect(0, 0, tmp.width, tmp.height);
          g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'destination-over'; g.globalAlpha = 1;
          for (let a = 0; a < 12; a++) g.drawImage(tmp, Math.cos(a * Math.PI / 6) * r, Math.sin(a * Math.PI / 6) * r);
          if (extra.tinta > 0.02) {          // sobre el tono papel el borde de tijera no separa: línea de tinta por fuera, tan opaca como el papel de detrás (Motor, 2026-12-05)
            t.globalCompositeOperation = 'source-in'; t.fillStyle = '#141B33'; t.fillRect(0, 0, tmp.width, tmp.height); g.globalAlpha = extra.tinta;
            for (let a = 0; a < 16; a++) g.drawImage(tmp, Math.cos(a * Math.PI / 8) * (r + 3), Math.sin(a * Math.PI / 8) * (r + 3));
          }
          g.restore(); this.tex.needsUpdate = true;
        }
        return d0.call(this, extra);
      };
    } });
  };

  // el lápiz de Tin: en qué mano y desde cuándo (la que no golpea). relevo(f0, f1): tramo declarado en que no lo lleva. salida(q, f0, f1): tramo declarado en que q puede salir del cuadro.
  const lapiz = (q, mano = 'aF', f0 = 0, f1 = 1e9) => EXTRAS.push({ q, f0, f1, lapiz: mano });
  // LÁPIZ SUELTO: el mismo lápiz, en el aire, para que cambie de mano a la vista. Cada tramo: { f0, f1, de, a, arco, vueltas, tam: [a, b], sale }.
  // `de` y `a`: 'tin' o 'tan' (su mano del lápiz en ese fotograma) o { ancla, r: [dx, dy] } (punto medido desde esa mano, en radios de cabeza, hacia donde mira).
  // Con `bez: [p1, p2]` (dos puntos más, igual medidos) el tramo es una curva; si no, un salto corto con `arco` (en radios). `sale`: puede irse del cuadro.
  const LAPIZ = [], RC = 0.36; let lapizMalla = null;
  const lapizSuelto = tr => {
    const { THREE, escena, C } = m;
    if (!lapizMalla) {
      const U = 56, L = 0.95 * U, W = 96, H = 24, cv = m.lienzo(W, H, g => { g.translate(W * 0.4, H / 2); g.lineCap = 'butt';
        g.strokeStyle = C.linea; g.lineWidth = 0.26 * U; g.beginPath(); g.moveTo(-0.5 * L, 0); g.lineTo(0.62 * L, 0); g.stroke();
        g.strokeStyle = '#E8B33B'; g.lineWidth = 0.16 * U; g.beginPath(); g.moveTo(-0.42 * L, 0); g.lineTo(0.5 * L, 0); g.stroke();
        g.strokeStyle = '#D9583B'; g.beginPath(); g.moveTo(-0.5 * L + 3, 0); g.lineTo(-0.36 * L, 0); g.stroke();
        g.fillStyle = C.linea; g.beginPath(); g.moveTo(0.5 * L, -0.13 * U); g.lineTo(0.78 * L, 0); g.lineTo(0.5 * L, 0.13 * U); g.closePath(); g.fill(); });
      const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace;
      lapizMalla = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: tex, transparent: true, depthWrite: false, depthTest: false })); lapizMalla.renderOrder = 8; lapizMalla.visible = false; escena.add(lapizMalla);
      const ANCHO = W / U * RC;
      const punto = d => { if (typeof d === 'string') { const h = personajes[d].manoMundo; return [h.x, h.y]; } const h = personajes[d.ancla].manoMundo, s = mira[d.ancla] || 1; return [h.x + s * d.r[0] * RC, h.y + d.r[1] * RC]; };
      (window.MEDIDAS = window.MEDIDAS || {}).lapiz_suelto = [];
      CADA.push(f => { const t = LAPIZ.find(x => f >= x.f0 && f <= x.f1); lapizMalla.visible = !!t; if (!t) return;
        const u = (f - t.f0) / Math.max(1, t.f1 - t.f0), a = punto(t.de), b = punto(t.a), v = 1 - u; let x, y;
        if (t.bez) { const p1 = punto(t.bez[0]), p2 = punto(t.bez[1]); x = v * v * v * a[0] + 3 * v * v * u * p1[0] + 3 * v * u * u * p2[0] + u * u * u * b[0]; y = v * v * v * a[1] + 3 * v * v * u * p1[1] + 3 * v * u * u * p2[1] + u * u * u * b[1]; }
        else { x = a[0] + (b[0] - a[0]) * u; y = a[1] + (b[1] - a[1]) * u + (t.arco || 0) * RC * Math.sin(Math.PI * u); }
        const k = (t.tam ? t.tam[0] + (t.tam[1] - t.tam[0]) * u : 1) * ANCHO, z = t.z === undefined ? -0.3 : t.z;
        lapizMalla.position.set(x, y, z); lapizMalla.scale.set(k, k * H / W, 1); lapizMalla.rotation.z = (t.ang === undefined ? 0.9 : t.ang) + (t.vueltas || 0) * 2 * Math.PI * u;
        const px = window.proyecta(x, y, z), dentro = px[0] >= 0 && px[0] < m.W && px[1] >= 0 && px[1] < m.H;
        if (f === t.f0) t.med = { f0: t.f0, f1: t.f1, salto: !t.bez, sale: !!t.sale, radios: +(Math.hypot(b[0] - a[0], b[1] - a[1]) / RC).toFixed(2), fuera: [], rival: [] }, window.MEDIDAS.lapiz_suelto.push(t.med);
        { const rv = personajes.duda; if (rv && rv.malla.visible && rv.cabezaMundo && Math.hypot(x - rv.cabezaMundo.x, y - rv.cabezaMundo.y) < 1.25 * rv.radioCabeza + 0.45 * k) t.med.rival.push(f); }          // firma 4.4: el lápiz no atraviesa al rival ni lo toca
        if (t.med && !dentro) t.med.fuera.push(f);
      });
    }
    LAPIZ.push(tr); return tr;
  };
  // PAPEL: el tono plano del canal llenando el cuadro (apertura y cierre de un largo; orden del piloto, sección 4). op(f) de 0 a 1.
  // Sin `z` va pegado a la cámara y tapa todo (apertura). Con `z` es un telón en el mundo: tapa lo que queda detrás y deja delante a quien esté más cerca (cierre: Tin y Tan no se disuelven).
  const papel = ({ color = '#F3E9D2', op, z = null, mueve = null }) => {          // mueve(f) → [dx, dy]: la hoja se corre en vez de fundirse (pasar la hoja)
    const { THREE, escena, camara } = m, malla = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ color, transparent: true, depthWrite: false, depthTest: z !== null, toneMapped: false, fog: false }));
    if (z === null) { malla.scale.set(60, 60, 1); malla.position.set(0, 0, -2); malla.renderOrder = 50; camara.add(malla); if (!camara.parent) escena.add(camara); }
    else { malla.scale.set(900, 900, 1); malla.position.set(0, 60, z); escena.add(malla); }
    if (z !== null) { op._color = color; op._z = z; PAPELES.push(op); }          // telón del mundo: los personajes quedan delante y piden línea de tinta
    malla.visible = false; CADA.push(f => { const o = Math.min(1, Math.max(0, op(f))); malla.visible = o > 0.001; malla.material.opacity = o; if (mueve && z !== null) { const [dx, dy] = mueve(f); malla.position.set(dx, 60 + dy, z); } });
    return malla;
  };
  // cruce de portal (A17, dueño 2026-12-04; orden v1.2 del piloto): la hoja del cuaderno se dobla sobre el mundo de f0 a f1, de derecha a izquierda,
  // y cada personaje cambia de técnica en el fotograma en que el canto de la hoja pasa por él: antes, recorte con borde de tijera; después, trazo de
  // cuaderno (doble línea de lápiz). El diseño no cambia. Sin luz ni destello: es papel. `xs`: x del canto en f0 y en f1 (unidades del mundo).
  const cruce = (f0, f1, { xs, color = '#F3E9D2', z = -1.9, sombra = '#6B5A3E' } = {}) => {
    const { THREE, escena } = m, canto = f => xs[0] + (xs[1] - xs[0]) * Math.min(1, Math.max(0, (f - f0) / (f1 - f0)));
    papel({ color, z, op: f => f >= f0 ? 1 : 0, mueve: f => [f > f1 ? 0 : canto(f) + 450, 0] });          // pasado el cruce la hoja queda centrada y lo cubre todo, también en plano abierto
    const tira = new THREE.Mesh(new THREE.PlaneGeometry(0.45, 900), new THREE.MeshBasicMaterial({ color: sombra, transparent: true, opacity: 0.38, depthWrite: false, toneMapped: false, fog: false }));
    tira.visible = false; escena.add(tira); CADA.push(f => { tira.visible = f >= f0 && f <= f1 + 6; tira.position.set(canto(f) + 0.22, 60, z + 0.01); tira.material.opacity = 0.38 * (f <= f1 ? 1 : 1 - (f - f1) / 6); });
    const pasa = {};
    for (const q of ids) {
      const tp = [...G[q].pos].sort((a, b) => a[0] - b[0]); let fq = f1; for (let f = f0; f <= f1; f++) if (canto(f) <= pista(tp, f)[0]) { fq = f; break; }
      pasa[q] = fq; for (const e of EXTRAS) if (e.q === q && e.papel && e.f1 >= fq) e.f1 = fq - 1;
      EXTRAS.push({ q, f0: fq, f1: 1e9, boceto: true });
    }
    registro.push({ accion: 'cruce', f0, f1, pasa }); return { fin: f1, pasa };
  };
  const relevo = (f0, f1) => RELEVOS.push([f0, f1]), salida = (q, f0, f1) => SALIDAS.push({ q, f0, f1 });
  // ------------------------------------------------------------ banco de poses como datos y ciclos (espera con respiración, vuelo, escucha)
  const CICLOS = {};
  const mezclaPose = (a, b, u) => typeof a === 'number' ? a + (b - a) * u : Array.isArray(a) ? a.map((v, i) => mezclaPose(v, b[i], u)) : (a && typeof a === 'object') ? Object.fromEntries(Object.keys(a).map(k => [k, mezclaPose(a[k], b[k] === undefined ? a[k] : b[k], u)])) : (u < 0.5 ? a : b);
  const banco = datos => { for (const e of datos) { if (e.pose) Z2[e.id] = pose2(e.pose); if (e.ciclo) CICLOS[e.id] = { ...e.ciclo, para: e.para }; } return Object.keys(CICLOS); };
  // ciclo: alterna las dos claves del ciclo entre f0 y f1. periodo en fotogramas (ida y vuelta); si no se da, Tin toma el corto y los demás el largo
  // (cadencia como carácter, nota del Creador). amplitud: cuánto se acerca a la segunda clave (se recorta a los límites del ciclo).
  // desfase: fotogramas que se atrasa el arranque, para que dos personajes no respiren a la vez.
  const ciclo = (q, id, f0, f1, { periodo = null, amplitud = null, desfase = 0 } = {}) => {
    const c = CICLOS[id]; if (!c) { avisos.push(`ciclo: no existe «${id}» en el banco cargado`); return; }
    const [a, b] = c.claves.map(k => Z2[k]); if (!a || !b) { avisos.push(`ciclo ${id}: falta una clave (${c.claves.join(', ')})`); return; }
    const T = Math.min(c.periodo_f[1], Math.max(c.periodo_f[0], periodo ?? (q === 'tin' ? c.periodo_f[0] : c.periodo_f[1])));
    const amp = Math.min(c.amplitud[1], Math.max(c.amplitud[0], amplitud ?? c.amplitud[1])), alto = mezclaPose(a, b, amp);
    pose(q, [f0, a, 'io']); if (desfase > 0) pose(q, [f0 + desfase, a]);
    for (let f = f0 + desfase + T / 2, i = 1; f <= f1; f += T / 2, i++) pose(q, [Math.round(f), i % 2 ? alto : a, 'io']);
    ultimo[q] = Math.max(ultimo[q], f1); fin = Math.max(fin, f1); registro.push({ accion: 'ciclo', q, id, f0, f1, periodo: T, amplitud: amp });
  };
  return { G, Z2, coloca, fuera, jab, toque, agarra, ganchoAscendente, consecuencia, cerrar, plano, c, estados: est, lugar, ultimo, registro, avisos, MEDIDAS2, lapiz, relevo, salida, crece, lamina, gesto, espacio, permitirTraje, estela, lapizSuelto, papel, pista, personajes, banco, ciclo, cruce };
}
