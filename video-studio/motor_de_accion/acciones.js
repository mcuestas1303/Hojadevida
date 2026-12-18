// Guion por acciones (E2, 2026-12-09): la TABLA DE VERBOS y el intérprete. Formato y uso: metodo/guion_por_acciones.md.
// Un guion ya no se escribe a mano con coordenadas y fotogramas: se escribe un archivo de acciones por escena (datos),
// `herramientas/compilar_guion.mjs` resuelve sus anclas con los tiempos de la voz y deja en guiones/ un .js corto que
// llama a `interpretar` con la pieza ya resuelta. Este archivo no importa nada (el compilador lo lee desde node para
// validar verbos y campos; el guion generado le pasa el banco de jugadas).
//
// AGREGAR UN VERBO = agregar una entrada a VERBOS:
//   nombre: { pide: [campos obligatorios], opc: [campos opcionales], anclas: [campos que son fotogramas],
//             claves: [campos que son listas cuyo primer elemento es un fotograma], quienes: [campos que nombran a un personaje],
//             poses: [campos que nombran una pose], da: [resultados que otra acción puede usar como «accion:id.campo»],
//             hace: (c, a) => { ... } }
// `hace` recibe el contexto `c` (c.B banco de jugadas, c.G pistas, c.Z2 poses, c.lugar, c.ultimo, c.Y suelo, y las ayudas
// c.F fotograma, c.P punto, c.Z pose) y la acción `a` con sus anclas ya resueltas. Los verbos son generales: no saben de qué trata el video.

const sm = u => u * u * (3 - 2 * u), mez = (a, b, u) => a + (b - a) * u;
const kf = (cl, f, lin) => { if (f < cl[0][0]) return null; let i = cl.length - 1; if (f >= cl[i][0]) return cl[i]; for (i = 0; cl[i + 1][0] <= f; i++); const a = cl[i], b = cl[i + 1], t = (f - a[0]) / (b[0] - a[0]), u = lin ? t : sm(t); return [f, mez(a[1], b[1], u), mez(a[2], b[2], u), mez(a[3], b[3], u)]; };
const HW = (pct, z = -1) => 171.4 / pct * (1 + (-1 - z) * pct / 227);          // medio ancho del cuadro, en unidades, a la profundidad z con el sujeto a `pct` % (medido en seco, piloto v2)
const KP = 251;          // a distancia D, Tin y Tan de pie miden ≈ 251 / D por ciento del alto del cuadro (medido en seco, piloto v2)

// ---------------------------------------------------------------- ayudas comunes (antes vivían copiadas dentro de cada guion)
const ps = (c, q, f, id, d = 8, e = 'io') => { if (c.perezoso) { const k = [f, c.Z(id), e]; c.G[q].pose.push(k); c.trans.push([q, k, d]); return; }          // con omisiones, el sostén previo a la transición se resuelve al cerrar: el orden en que se escriben las acciones no importa
  const G = c.G, u = G[q].pose.at(-1); if (f <= u[0]) console.error(`GUION: pose de ${q} en f${f} detrás de f${u[0]}`); if (f - d > u[0]) G[q].pose.push([f - d, u[1]]); G[q].pose.push([f, c.Z(id), e]); };
const mv = (c, q, f, a, d, e = 'io') => { const { G, lugar, ultimo } = c, u = G[q].pos.at(-1); if (f < u[0]) console.error(`GUION: posición de ${q} en f${f} detrás de f${u[0]}`); G[q].pos.push([f, [...lugar[q]]], [f + d, a, e]); lugar[q] = [...a]; ultimo[q] = Math.max(ultimo[q], f + d); };
const vuelo = (c, q, f0, f1, a, { pose = 'vuela', fin = 'guardia', ti = 16, to = 16, via = null, est = true } = {}) => {
  const { G, lugar, ultimo, B } = c, up = G[q].pos.at(-1), u = G[q].pose.at(-1); if (f0 < up[0] || f0 < u[0]) console.error(`GUION: vuelo de ${q} en f${f0} detrás de f${Math.max(up[0], u[0])}`);
  G[q].pos.push([f0, [...lugar[q]]]); if (via) G[q].pos.push([via[0], via[1], 'io']); G[q].pos.push([f1, a, 'io']);
  let cur = u[1]; G[q].pose.push([f0, cur]); if (ti) { cur = c.Z(pose); G[q].pose.push([f0 + ti, cur, 'io']); } if (to) G[q].pose.push([f1 - to, cur], [f1, c.Z(fin), 'io']);
  lugar[q] = [...a]; ultimo[q] = f1; B.estados[q] = 'guardia'; if (est) B.estela(q, f0 + 4, f1 - 4, [0, 0]);
};
const variante = (z, solo, k = 1) => solo === 'piernas' ? { ...z, lB: [z.lB[0] - 5, z.lB[1] - 6], lF: [z.lF[0] + 3, z.lF[1]] } : { ...z, t: z.t + 3 * k, c: (z.c || 0) - 6 * k, col: (z.col || 0) + 4 * k, aB: [z.aB[0] + 7 * k, z.aB[1] + 9 * k], lB: [z.lB[0] - 4 * k, z.lB[1] - 5 * k] };          // la pose de al lado para la espera viva
const prep = (c, ...qs) => { for (const q of qs) c.B.estados[q] = 'guardia'; };
const camC = (c, x, cy, pct, px = c.subePx) => c.B.c([x, -1.0], KP / pct, { h: c.Y + 2.4 + (cy - 2.3 - px / (5.6 * pct)), ty: c.Y + 2.3 + (cy - 2.3 - px / (5.6 * pct)), yP: 960, az: 0 });          // centro del cuadro en (x, suelo + cy), sujeto a `pct` % del alto; `px`: lo que sube la imagen por la franja de subtítulos

export const VERBOS = {
  // ---- puesta en escena
  colocar: { pide: ['quien', 'x', 'z'], opc: ['y', 'mira', 'cara', 'escala', 'veces'], quienes: ['quien'],          // `veces`: alto en veces el de Tin de pie (rival); `escala`: la del motor
    hace: (c, a) => { const escala = a.veces != null ? a.veces / c.MEDIDAS2.rivalBase : (a.escala ?? 1); c.B.coloca(a.quien, { x: a.x, y: c.Y + (a.y || 0), z: a.z, mira: a.mira ?? 1, escala, cara: a.cara || 'concentrado' }); c.escala[a.quien] = escala; c.alto[a.quien] = 2.3 * (a.veces ?? escala); } },
  ausente: { pide: ['quien', 'desde', 'hasta'], anclas: ['desde', 'hasta'], quienes: ['quien'],          // no se dibuja en ese intervalo (todavía no entró, o ya salió)
    hace: (c, a) => { c.B.salida(a.quien, c.F(a.desde), c.F(a.hasta)); c.ausencias.push([a.quien, c.F(a.desde), c.F(a.hasta)]); } },
  // ---- cuerpo
  mover: { pide: ['quien', 'en', 'a'], opc: ['dura', 'suave', 'pose_al_salir', 'pose_al_llegar'],          // sin `dura`: par(10 + 4 × distancia), entre 12 y 40 fotogramas
    anclas: ['en'], quienes: ['quien'], poses: ['pose_al_salir', 'pose_al_llegar'],
    hace: (c, a) => { const f = c.F(a.en), q = a.quien, p = c.P(q, a.a), l = c.lugar[q], d0 = Math.round(10 + 4 * Math.hypot(p[0] - l[0], p[1] - l[1])), dura = a.dura ?? Math.max(12, Math.min(40, d0 + (d0 % 2)));
      mv(c, q, f, p, dura, a.suave || 'io'); if (a.pose_al_salir) c.G[q].pose.push([f, c.Z(a.pose_al_salir)]); if (a.pose_al_llegar) c.G[q].pose.push([f + dura, c.Z(a.pose_al_llegar), 'io']); return { fin: f + dura }; }, da: ['fin'] },
  pose: { pide: ['quien', 'en', 'pose'], opc: ['transicion', 'suave', 'espera'], anclas: ['en'], quienes: ['quien'], poses: ['pose'],          // llega a la pose en `en`; la transición empieza `transicion` fotogramas antes
    hace: (c, a) => { ps(c, a.quien, c.F(a.en), a.pose, a.transicion ?? 8, a.suave || 'io'); if (a.espera) c.modoEspera.set(c.Z(a.pose), a.espera); } },          // espera: 'piernas' (los brazos se quedan donde se ven) o 'no' (quieto a propósito); va con la pose
  poses: { pide: ['quien', 'claves'], claves: ['claves'], quienes: ['quien'],          // secuencia a mano: [[cuándo, pose, suavizado?], …]. Para lo que todavía no es un verbo.
    hace: (c, a) => { c.G[a.quien].pose.push(...a.claves.map(k => k[2] ? [c.F(k[0]), c.Z(k[1]), k[2]] : [c.F(k[0]), c.Z(k[1])])); } },
  esperar: { pide: ['quien', 'pose', 'desde', 'hasta'], opc: ['cada', 'fuerza', 'solo'], anclas: ['desde', 'hasta'], quienes: ['quien'], poses: ['pose'],          // espera viva: alterna la pose con una variante cercana para que nadie quede congelado; solo: 'piernas' deja los brazos donde se ven
    hace: (c, a) => { const z = c.Z(a.pose), k = a.fuerza ?? 1, per = a.cada ?? 22, f0 = c.F(a.desde), f1 = c.F(a.hasta);
      const b = variante(z, a.solo, k);
      for (let f = f0 + per, i = 1; f < f1; f += per, i++) c.G[a.quien].pose.push([f, i % 2 ? b : z, 'io']); } },
  asentir: { pide: ['quien', 'en'], opc: ['pose', 'pose_baja'], anclas: ['en'], quienes: ['quien'], poses: ['pose', 'pose_baja'],
    hace: (c, a) => { const f = c.F(a.en), p = c.Z(a.pose || 'POS-escucha-1'); c.G[a.quien].pose.push([f, p, 'io'], [f + 6, c.Z(a.pose_baja || 'POS-escucha-asiente'), 'io'], [f + 12, p, 'io']); } },
  cara: { pide: ['quien', 'en', 'cara'], anclas: ['en'], quienes: ['quien'],
    hace: (c, a) => { c.G[a.quien].cara.push([c.F(a.en), a.cara]); } },
  ciclo: { pide: ['quien', 'ciclo', 'desde', 'hasta'], anclas: ['desde', 'hasta'], quienes: ['quien'], poses: ['ciclo'],          // un ciclo del banco (CIC-…) repetido en el intervalo
    hace: (c, a) => { c.B.ciclo(a.quien, a.ciclo, c.F(a.desde), c.F(a.hasta)); } },
  volar: { pide: ['quien', 'desde', 'a'], opc: ['hasta', 'pose', 'pose_final', 'tiende', 'endereza', 'estela'], anclas: ['desde', 'hasta'], quienes: ['quien'], poses: ['pose', 'pose_final'],          // tiende/endereza: fotogramas del giro (0 = ya venía tendido o se queda tendido)
    hace: (c, a) => { const f1 = a.hasta != null ? c.F(a.hasta) : c.F(a.desde) + 24; vuelo(c, a.quien, c.F(a.desde), f1, c.P(a.quien, a.a), { pose: a.pose || 'vuela', fin: a.pose_final || 'guardia', ti: a.tiende ?? 16, to: a.endereza ?? 16, est: a.estela ?? true }); return { fin: f1 }; }, da: ['fin'] },
  festejar: { pide: ['quien', 'en', 'pose'], opc: ['carga', 'veces', 'cada'], anclas: ['en'], quienes: ['quien'], poses: ['pose', 'carga'],          // un rebote corto en el sitio: carga, salta 0,13 y cae
    hace: (c, a) => { const q = a.quien, b = c.lugar[q]; let f = c.F(a.en); for (let i = 0; i < (a.veces ?? 1); i++, f += a.cada ?? 20) { ps(c, q, f + 4, a.carga || 'POS-E02-carga', 4); ps(c, q, f + 9, a.pose, 5, 'out'); c.G[q].pos.push([f + 4, [...b]], [f + 9, [b[0], b[1] + 0.13, b[2]], 'out'], [f + 16, [...b], 'in']); } return { fin: f - (a.cada ?? 20) + 16 }; }, da: ['fin'] },
  // ---- entre dos
  tocar: { pide: ['quien', 'a', 'en'], opc: ['modo', 'corre', 'dist'], anclas: ['en'], quienes: ['quien', 'a'],          // contacto sin daño: modo 'coloca' o 'empuja' (jugadas2.toque)
    hace: (c, a) => { prep(c, a.quien, a.a); const j = c.B.toque({ pega: a.quien, recibe: a.a, k: c.F(a.en), modo: a.modo || 'coloca', corre: a.corre ?? 0.9, dist: a.dist ?? null }); return { k: j.k, fin: j.fin, finRecibe: j.finRecibe }; }, da: ['k', 'fin', 'finRecibe'] },
  // contacto (océano g2, 2026-12-18; pedidos A5 y A7): un toque que no es pelea (codazo, tropiezo, el lápiz contra el agua). No mueve ni deforma
  // a nadie: deja la jugada medida en su fotograma, la marca «golpe» pegada al contacto y, con `sonido`, la marca que suena (sonidos_de_accion.py).
  // choque: true añade la marca «choque» (A5); la reacción del mundo la dibuja otro verbo (salpicar, posarse…). `a` puede ser 'agua' o 'suelo'.
  contacto: { pide: ['quien', 'a', 'en'], opc: ['sonido', 'choque'], anclas: ['en'], quienes: ['quien'],
    hace: (c, a) => { const k = c.F(a.en); c.HOOK.push([k, () => { c.m.marca('golpe'); if (a.choque) c.m.marca('choque'); }]);
      c.HOOK.push([c.N - 1, () => { const M = window.MEDIDAS = window.MEDIDAS || {}; (M.jugadas = M.jugadas || []).push({ jugada: 'contacto', pega: a.quien, recibe: a.a, k }); }]);
      if (a.sonido) c.marcas.push({ nombre: a.sonido, f0: k, f1: k + 6 }); return { k }; }, da: ['k'] },
  golpear: { pide: ['quien', 'a', 'en'], opc: ['sube', 'queda', 'acercarse', 'dura', 'pose_despedido', 'pose_queda'],          // sin más: quien pega llega volando ([50, 14]) y el otro sale 1,2 atrás y 0,5 arriba y queda 1,5 atrás; acercarse: false = ya está en su sitio
    anclas: ['en'], quienes: ['quien', 'a'], poses: ['pose_despedido', 'pose_queda'],
    // gancho ascendente en el aire; quien recibe sale despedido de espaldas y queda flotando. `acercarse: [n, m]`: quien pega vuela desde n fotogramas antes
    // y llega m antes al punto donde el gancho da en el mentón. `sube` y `queda`: puntos (casi siempre relativos a quien recibe).
    hace: (c, a) => { const { B, G, Z2, ultimo, lugar } = c, p = a.quien, r = a.a, k = c.F(a.en), e = c.escala[r] ?? 1;
      const sube = c.P(r, a.sube || { de: r, dx: 1.2, dy: 0.5 }).slice(0, 2), queda = c.P(r, a.queda || { de: r, dx: 1.5 }).slice(0, 2), ac = a.acercarse === false ? null : (a.acercarse || [50, 14]);          // se calculan antes de que nadie se mueva
      if (ac) vuelo(c, p, k - ac[0], k - ac[1], [lugar[r][0] - 1.196 - 0.12 * e, lugar[r][1] + 1.355 * e - 2.173, lugar[p][2]]);          // las medidas del motor (MEDIDAS2.ganchoAire)
      ultimo[p] = Math.max(ultimo[p], k - 16); prep(c, p, r); const j = B.ganchoAscendente({ pega: p, recibe: r, k, sinPlano: true }); const np = G[r].pose.length, q = B.consecuencia('quedaEnElAire', j, { sube, queda, dura: a.dura ?? 56, vueltas: 0 });
      const vu = c.Z(a.pose_despedido || 'rVuela'); G[r].pose.splice(np); G[r].pose.push([j.L + 8, vu, 'io'], [q.fin - 14, vu], [q.fin - 2, c.Z(a.pose_queda || 'flota'), 'io']); G[p].pose.push([j.fin + 4, Z2.guardia, 'io']);
      return { k, fin: j.fin, cae: q.fin }; }, da: ['k', 'fin', 'cae'] },
  // ---- lo que se ve además de los personajes
  lamina: { pide: ['nombre', 'imagen', 'claves'], opc: ['capa', 'tipo', 'z', 'mascara', 'lineal'], claves: ['claves'],          // claves: [[cuándo, x, y, tamaño], …]; x puede ser {fuera:'derecha'|'izquierda', cam_x, pct, margen}
    hace: (c, a) => { const im = c.img[a.imagen]; if (!im) { console.error('GUION: la lámina «' + a.nombre + '» no tiene imagen (' + a.imagen + ')'); return; } const z = a.z ?? -2.4;
      const X = x => typeof x === 'number' ? x : x.cam_x + (x.fuera === 'izquierda' ? -1 : 1) * (HW(x.pct, z) + (x.margen || 0));
      c.LAM.push({ capa: a.capa ?? 5, nombre: a.nombre, imagen: im, claves: a.claves.map(k => [c.F(k[0]), X(k[1]), c.Y + k[2], k[3]]), o: { tipo: a.tipo, z: a.z, mascara: a.mascara, lin: a.lineal } }); } },
  camara: { pide: ['desde', 'claves'], anclas: ['desde'], claves: ['claves'],          // claves: [[cuándo, x, y, pct, suavizado?], …]: centro del cuadro y tamaño del sujeto en % del alto
    hace: (c, a) => { c.conCamara.add(c.escena); c.B.plano(c.F(a.desde), ...a.claves.map(k => k[4] ? [c.F(k[0]), camC(c, k[1], k[2], k[3]), k[4]] : [c.F(k[0]), camC(c, k[1], k[2], k[3])])); } },
  // ---- piezas fijas del canal
  firma_entrada: { opc: ['atrapa', 'recibe', 'lapiz_hasta', 'sin_hoja'], anclas: ['lapiz_hasta'], quienes: ['atrapa', 'recibe'],          // Tin & Tan: el lápiz bumerán vuelve, uno lo atrapa y se lo pasa al otro (canales/…/FIRMA_LAPIZ_BUMERAN.md). Fotogramas 0 a 32, fijos.
    hace: (c, a) => { const { B, G, Z2, ultimo } = c, t = a.atrapa || 'tan', r = a.recibe || 'tin';
      const F0 = a.sin_hoja ? 0 : 6;          // sin_hoja: el video abre con la escena a la vista y el lápiz ya en el aire (océano, 2026-12-16)
      if (!a.sin_hoja) {
      B.papel({ op: f => f < 6 ? 1 : 0 });
      B.papel({ z: -1.9, op: f => f >= 6 && f < 18 ? 1 : 0, mueve: f => [0, mez(3.8, -1.8, (f - 6) / 11) - 450] }); }
      B.lapizSuelto({ f0: F0, f1: 16, de: { ancla: t, r: [2.3, 2.8] }, bez: [{ ancla: t, r: [1.7, 3.0] }, { ancla: t, r: [0.5, 2.4] }], a: t, tam: [1.7, 1.0], vueltas: -1 });
      if (t === r) { G[t].pose[0][1] = Z2.atrapaLapiz; G[t].pose.push([15, Z2.atrapaLapiz], [18, Z2.guardia, 'out'], [32, Z2.guardia]); }          // quien atrapa se lo queda: no hay pase
      else { G[t].pose[0][1] = Z2.atrapaLapiz; G[t].pose.push([15, Z2.atrapaLapiz], [18, Z2.guardia, 'out'], [21, Z2.recibeAtras, 'io'], [26, Z2.recibeAtras], [32, Z2.guardia, 'io']);
      G[r].pose.push([17, Z2.guardia], [21, Z2.pasaLapiz, 'io'], [26, Z2.pasaLapiz], [32, Z2.guardia, 'io']);
      B.lapiz(t, 'aF', 17, 21); B.lapizSuelto({ f0: 22, f1: 25, de: t, a: r, arco: 0.5, vueltas: 0.5 }); }
      c.lapizEnMano = { q: r, f0: t === r ? 17 : 26, f1: a.lapiz_hasta != null ? c.F(a.lapiz_hasta) : 1e9 }; c.alCerrar.unshift(() => B.lapiz(c.lapizEnMano.q, 'aF', c.lapizEnMano.f0, c.lapizEnMano.f1)); B.relevo(0, r === 'tin' ? 25 : 1e9);          // relevo: mientras el lápiz no lo lleva Tin (si se lo queda otro, todo el video)          // quien recibe lleva el lápiz hasta la firma de salida (cuando exista ese verbo, pondrá `lapiz_hasta`)
      ultimo[t] = 32; if (G[r].pose.length) ultimo[r] = 32; return { fin: 32 }; }, da: ['fin'] },
  firma_salida: { pide: ['lanza'], opc: ['pasa', 'de', 'lanzador', 'hacia', 'tono_final'], anclas: ['pasa', 'lanza'], quienes: ['de', 'lanzador'],          // cierre: quien lleva el lápiz (`de`) se lo pasa al `lanzador` en `pasa` (si son el mismo, no hay pase) y este lo tira en `lanza`; `hacia`: [dx, dy] en radios de cabeza
    hace: (c, a) => { const { B, G } = c, n = a.lanzador || 'tan', t = a.de || (c.lapizEnMano ? c.lapizEnMano.q : 'tin'), LZ = c.F(a.lanza);
      if (t !== n) { const R = c.F(a.pasa); if (c.lapizEnMano) c.lapizEnMano.f1 = R - 1; else B.lapiz(t, 'aF', 0, R - 1);
        ps(c, t, R - 3, 'pasaLapiz', 8); ps(c, t, R + 14, 'guardia', 8); ps(c, n, R - 2, 'recibeAtras', 8); ps(c, n, R + 14, 'guardia', 8);
        B.lapizSuelto({ f0: R, f1: R + 8, de: t, a: n, arco: 0.5, vueltas: 0.5 }); B.lapiz(n, 'aF', R + 9, LZ - 1); B.relevo(R, 1e9); }
      else { if (c.lapizEnMano) c.lapizEnMano.f1 = LZ - 1; else B.lapiz(n, 'aF', 0, LZ - 1); }
      ps(c, n, LZ - 4, 'POS-lanza-abierto-carga', 8); ps(c, n, LZ, 'POS-lanza-abierto-suelta', 4, 'out'); G[n].cara.push([LZ - 8, 'concentrado'], [LZ + 2, 'calma']);
      B.lapizSuelto({ f0: LZ, f1: LZ + 36, de: n, a: { ancla: n, r: a.hacia || [46, 21] }, tam: [1.0, 2.2], vueltas: 3, sale: true }); c.HOOK.push([LZ, () => c.m.marca('firma_lanza')]); c.marcas.push({ nombre: 'lanzamiento', f0: LZ, f1: LZ + 36 });
      for (const q in G) if (G[q].pose.length) ps(c, q, LZ + (q === n ? 14 : 10), 'POS-sigue-lapiz', q === n ? 10 : 8);
      if (a.tono_final) B.papel({ op: f => f >= c.N - 2 ? 1 : 0 }); return { fin: LZ + 36 }; }, da: ['fin'] },
  // ---- verbos del cuerpo que pidió el océano (2026-12-09). Cada uno usa la pose del banco más cercana o un parámetro del esqueleto: ver la tabla de metodo/guion_por_acciones.md
  hundirse: { pide: ['quien', 'desde'], opc: ['dura', 'baja', 'pose'], anclas: ['desde'], quienes: ['quien'], poses: ['pose'],          // se encoge, baja `baja` (0,6) y queda en la pose de bajar
    hace: (c, a) => { const q = a.quien, f = c.F(a.desde), d = a.dura ?? 30, L = c.lugar[q]; ps(c, q, f + 6, 'POS-E02-carga', 6); ps(c, q, f + d, a.pose || BAJANDO[q] || 'POS-espera-1-aire', 12);
      c.G[q].pos.push([f + 4, [...L]], [f + Math.round(d * 0.6), [L[0], L[1] - (a.baja ?? 0.6), L[2]], 'io'], [f + d + 10, [...L], 'io']); c.marcas.push({ nombre: 'zambullida_' + q, f0: f, f1: f + d }); return { fin: f + d }; }, da: ['fin'] },
  nadar: { pide: ['quien', 'desde', 'hasta'], opc: ['cada'], anclas: ['desde', 'hasta'], quienes: ['quien'],          // brazada del banco de vuelo, alternada
    hace: (c, a) => { const f0 = c.F(a.desde), f1 = c.F(a.hasta), per = a.cada ?? 12; for (let f = f0, i = 0; f <= f1; f += per, i++) ps(c, a.quien, f, i % 2 ? 'POS-vuelo-1' : 'POS-vuelo-brazada', Math.min(per, 10)); } },
  senalar: { pide: ['quien', 'en'], opc: ['pose', 'dura'], anclas: ['en'], quienes: ['quien'], poses: ['pose'],
    hace: (c, a) => { const f = c.F(a.en), z = a.pose || { tin: 'GES-tin-E09-3', tan: 'GES-tan-E10-3' }[a.quien]; ps(c, a.quien, f, z, 8); return { fin: f + (a.dura ?? 30) }; }, da: ['fin'] },
  // relevo_lapiz: Tin no lleva el lápiz en ese intervalo (lo tiene Tan o va suelto). Lo declara la receta (accion.relevos); sin hasta, hasta el final del tramo.
  // Océano g2 (decisión del Motor, 2026-12-18): el guion aprobado nunca le da el lápiz a Tin, relevo de 0 al final de la pieza.
  relevo_lapiz: { pide: ['desde'], opc: ['hasta'], anclas: ['desde', 'hasta'], hace: (c, a) => { c.B.relevo(c.F(a.desde), a.hasta != null ? c.F(a.hasta) : 1e9); } },
  mirar: { pide: ['quien', 'en', 'hacia'], opc: ['pose'], anclas: ['en'], quienes: ['quien'], poses: ['pose'],          // hacia: 'arriba' | 'abajo' (inclina la cabeza 18°) | 'izquierda' | 'derecha' (gira)
    hace: (c, a) => { const f = c.F(a.en), z = c.Z(a.pose || 'POS-vuelo-mira'), h = a.hacia; if (h === 'izquierda' || h === 'derecha') { c.G[a.quien].mira.push([f, h === 'derecha' ? 1 : -1, 'giro']); return; }
      const k = 'mira_' + h + '_' + (a.pose || ''); c.poses[k] = c.poses[k] || { ...z, c: (z.c || 0) + (h === 'arriba' ? -18 : 18) }; ps(c, a.quien, f, k, 10); } },
  tantear: { pide: ['quien', 'desde', 'hasta'], opc: ['pose'], anclas: ['desde', 'hasta'], quienes: ['quien'], poses: ['pose'],          // los brazos buscan a ciegas: la pose con el brazo de delante más alto y más bajo, alternando
    hace: (c, a) => { const z = c.Z(a.pose || 'POS-espera-1-aire'), A = { ...z, aF: [z.aF[0] + 30, z.aF[1] + 20] }, Bb = { ...z, aF: [z.aF[0] - 10, z.aF[1] - 15], aB: [z.aB[0] + 25, z.aB[1] + 15] }; c.modoEspera.set(A, 'no'); c.modoEspera.set(Bb, 'no');
      for (let f = c.F(a.desde), i = 0; f <= c.F(a.hasta); f += 14, i++) ps(c, a.quien, f, i % 2 ? Bb : A, 10); } },
  dibujar: { pide: ['quien', 'en'], opc: ['dura', 'pose'], anclas: ['en'], quienes: ['quien'], poses: ['pose'],          // traza con el lápiz: el gesto E14 erguido con la mano que sube y baja
    hace: (c, a) => { const f = c.F(a.en), d = a.dura ?? 36, z = c.Z(a.pose || { tin: 'GES-tin-E14-2-erguido', tan: 'GES-tan-E14-2-erguida' }[a.quien]), w = { ...z, aF: [z.aF[0] + 8, z.aF[1] + 12] }; c.modoEspera.set(z, 'no'); c.modoEspera.set(w, 'no');
      for (let g = f, i = 0; g <= f + d; g += 6, i++) ps(c, a.quien, g, i % 2 ? w : z, i ? 6 : 10); c.B.gesto(a.quien, f, f + d + 4); c.marcas.push({ nombre: 'dibuja_' + a.quien, f0: f, f1: f + d }); return { fin: f + d }; }, da: ['fin'] },
  encender_luz: { pide: ['quien', 'en'], opc: ['nombre', 'tam', 'color', 'pasa', 'aprieta', 'arruga', 'cuelga', 'roba', 'roba_desde', 'roba_hasta', 'roba_quien'], anclas: ['en', 'roba_desde', 'roba_hasta'], quienes: ['quien'],          // un farol dibujado (disco claro) que aparece junto a la mano y la sigue. La luz de verdad la pone la composición con la medida `luz_propia`
    hace: (c, a) => { const f = c.F(a.en), q = a.quien, T = a.tam ?? 0.55; c.B.gesto(q, f - 4, f + 12); const L = c.luz = { quien: q, enciende: f, apaga: null, nombre: a.nombre || 'farol', sigue: 'mano de ' + q };          // pasa: [cuándo, quién] → el farol cambia de mano en 10 fotogramas
      const PA = a.pasa ? [c.F(a.pasa[0]), a.pasa[1]] : null, mano = n => { const p = c.B.personajes[n].manoMundo; return a.cuelga ? [p.x, p.y - 0.4 * T] : [p.x + 0.3, p.y + 0.3]; };          // cuelga: el asa queda en la mano
      const base = g => { if (!PA || g < PA[0]) return mano(q); const u = Math.min(1, (g - PA[0]) / 10), A1 = mano(q), B1 = mano(PA[1]); return [A1[0] + (B1[0] - A1[0]) * u, A1[1] + (B1[1] - A1[1]) * u]; };
      // roba: la criatura que se lleva el farol · roba_desde, roba_hasta: cuándo se lo lleva y cuándo se lo quitan · roba_quien: quién lo recupera → una criatura se lleva el farol (lo sigue a ella) y después vuelve a la mano de quien lo recupera (océano g2)
      const RB = a.roba ? [c.F(a.roba_desde), c.F(a.roba_hasta), a.roba, a.roba_quien || q] : null, ent = (A1, B1, u) => { u = u * u * (3 - 2 * u); return [A1[0] + (B1[0] - A1[0]) * u, A1[1] + (B1[1] - A1[1]) * u]; };
      if (RB) { c.marcas.push({ nombre: 'roba_farol', f0: RB[0], f1: RB[0] + 10 }, { nombre: 'quita_farol', f0: RB[1], f1: RB[1] + 8 }); c.B.gesto(RB[3], RB[1] - 6, RB[1] + 12); }
      L.pos = g => { if (!RB || g < RB[0]) return base(g); const cp = h => { const p = c.criaturas[RB[2]].pos(h); return [p[0], p[1] - 0.35]; };
        if (g < RB[1]) return ent(base(RB[0]), cp(g), Math.min(1, (g - RB[0]) / 18)); return ent(cp(RB[1]), mano(RB[3]), Math.min(1, (g - RB[1]) / 18)); };          // 18 fotogramas: a 8 cruzaba el cuadro de golpe (control 15)
      c.CADA.push(g => { L.f = g; }); if (f > 0) c.marcas.push({ nombre: 'luz_enciende', f0: f, f1: f + 8 });          // si el tramo empieza con el farol ya prendido, no suena otra vez
      const im = c.m.lienzo(256, 256, g => { g.fillStyle = a.color || '#F2C14E'; g.beginPath(); g.arc(128, 128, 84, 0, 7); g.fill(); g.strokeStyle = '#2B2420'; g.lineWidth = 9; g.stroke(); g.beginPath(); g.moveTo(92, 40); g.quadraticCurveTo(128, 2, 164, 40); g.stroke(); });
      const tamF = g => g < f || (L.apaga != null && g >= L.apaga + 8) ? 0 : L.apaga != null && g >= L.apaga ? T * (1 - (g - L.apaga) / 8) : T * (f === 0 ? 1 : Math.min(1, (g - f + 1) / 8)) * (a.aprieta ? 1 - (1 - a.aprieta[2]) * Math.max(0, Math.min(1, (g - a.aprieta[0]) / Math.max(1, a.aprieta[1] - a.aprieta[0]))) : 1);          // aprieta: [desde, hasta, factor] la presión achica el farol (a Tin y Tan no: sus cuerpos no obedecen la física)
      c.B.lamina({ nombre: L.nombre, imagen: im, z: -1.5, orden: 5, pos: () => L.pos(L.f ?? f), tam: tamF });          // tipo «dibujado»: nace en el cuadro porque lo dibujan (un «objeto» de paso tiene que entrar por el borde)
      // arruga (A8, océano g2): el agua lo aprieta y le quedan pliegues que ya no se van. Con «aprieta» aparecen a un tercio del apretón; arruga: true = ya viene arrugado (tramos siguientes)
      const W = a.aprieta ? a.aprieta[0] + Math.round((a.aprieta[1] - a.aprieta[0]) / 3) : a.arruga ? f : null;
      if (W != null) { const ar = c.m.lienzo(256, 256, g => { g.strokeStyle = 'rgba(43,36,32,0.85)'; g.lineWidth = 7; g.lineJoin = 'round'; g.lineCap = 'round';
          for (const l of [[[70, 96], [104, 120], [92, 150], [128, 176]], [[150, 70], [140, 112], [176, 134], [168, 178]], [[110, 60], [122, 92]], [[66, 160], [96, 188]]]) { g.beginPath(); g.moveTo(...l[0]); for (const q2 of l.slice(1)) g.lineTo(...q2); g.stroke(); } });
        c.B.lamina({ nombre: L.nombre + '_arrugado', imagen: ar, z: -1.49, orden: 6, pos: () => L.pos(L.f ?? f), tam: g => g >= W ? tamF(g) : 0 }); } } },
  // criatura (océano g2, 2026-12-17): un animal dibujado por código que nada por claves. Es fondo: no habla ni sale en otros videos.
  // tipo: 'dumbo' (pulpo dumbo, de frente, con aletas como orejas que aletean) · 'caracol' (pez caracol, de perfil, mira hacia donde va) · 'anfipodos' (unos 6 bichitos chicos)
  // claves: [[cuándo, x, y], …] por dónde va · tam: alto en unidades · dispersa: cuándo se van los anfípodos · rotulo: nombre corto en pantalla, de rotulo_desde a rotulo_hasta
  // Reglas: sin halo ni brillo propio (se ven solo donde llega la luz del farol); la forma no cambia, solo se mueve; el agua no les toca el cuerpo a Tin y Tan.
  criatura: { pide: ['tipo', 'desde', 'claves'], opc: ['hasta', 'tam', 'nombre', 'z', 'dispersa', 'rotulo', 'rotulo_desde', 'rotulo_hasta', 'aletea'], anclas: ['desde', 'hasta', 'dispersa', 'rotulo_desde', 'rotulo_hasta'], claves: ['claves'],
    hace: (c, a) => { const { THREE, escena, lienzo } = c.m, f0 = c.F(a.desde), f1 = a.hasta != null ? c.F(a.hasta) : 1e9, T = a.tam ?? 0.7, Z = a.z ?? -0.6, N = a.nombre || a.tipo, K = a.claves.map(k => [c.F(k[0]), k[1], k[2], 0]);
      const mk = (cv, an, al, o = 6) => { const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; const me = new THREE.Mesh(new THREE.PlaneGeometry(an, al), new THREE.MeshBasicMaterial({ map: t, transparent: true, depthWrite: false, toneMapped: false, fog: false })); me.renderOrder = o; return me; };
      const G = new THREE.Group(); G.visible = false; escena.add(G); const partes = [], D = a.dispersa != null ? c.F(a.dispersa) : null;
      c.HOOK.push([c.N - 1, () => { const M = window.MEDIDAS = window.MEDIDAS || {}; (M.laminas = M.laminas || []).push({ nombre: N, tipo: 'dibujado', criatura: true, visto: Array.from({ length: Math.max(0, Math.min(f1, c.N) - f0) }, (_, i) => f0 + i) }); }]);          // la criatura entra y sale: cuenta como cambio de imagen en la partitura (océano g2, 2026-12-18)
      if (a.tipo === 'dumbo') { const cu = mk(lienzo(512, 512, (g, w) => dibujaDumbo(g, w)), T, T), al = lienzo(256, 256, (g, w) => dibujaAleta(g, w));
        const A1 = mk(al, T * 0.5, T * 0.5, 5), A2 = mk(al, T * 0.5, T * 0.5, 5); A2.scale.x = -1; A1.geometry.translate(-T * 0.2, 0, 0); A2.geometry.translate(-T * 0.2, 0, 0);
        A1.position.set(-T * 0.33, T * 0.2, -0.01); A2.position.set(T * 0.33, T * 0.2, -0.01); G.add(cu, A1, A2); partes.push(f => { const s = 0.45 * Math.sin(f * 0.22); A1.rotation.z = -0.35 - s; A2.rotation.z = 0.35 + s; }); }
      else if (a.tipo === 'caracol') { const cu = mk(lienzo(512, 256, (g, w, h) => dibujaCaracol(g, w, h)), T * 2, T); G.add(cu); partes.push((f, dx) => { cu.rotation.z = 0.05 * Math.sin(f * 0.3); if (Math.abs(dx) > 0.002) cu.scale.x = dx > 0 ? 1 : -1; }); }
      else if (a.tipo === 'anfipodos') { const im = lienzo(256, 160, (g, w, h) => dibujaAnfipodo(g, w, h)), r = (i, k) => ((i * 9301 + k * 49297 + 233) % 1000) / 1000;
        for (let i = 0; i < 6; i++) { const m = mk(im, T * 1.6, T, 6), ox = (r(i, 1) - 0.5) * T * 3.2, oy = (r(i, 2) - 0.5) * T * 1.6, sg = r(i, 3) > 0.5 ? 1 : -1, an = Math.atan2(oy || 0.1, ox || 0.1); m.scale.x = sg; G.add(m);
          partes.push(f => { const u = D == null || f < D ? 0 : Math.min(1, (f - D) / 22), e = u * u * (3 - 2 * u); m.position.set(ox + Math.cos(an) * 2.6 * e + 0.03 * Math.sin(f * 0.5 + i), oy + Math.sin(an) * 1.6 * e, 0); m.material.opacity = 1 - e; }); } }
      else throw new Error('criatura: tipo desconocido ' + a.tipo);
      let rot = null; if (a.rotulo) { const [tx, r0, r1] = [a.rotulo, c.F(a.rotulo_desde), c.F(a.rotulo_hasta)];
        rot = mk(lienzo(1024, 192, (g, w, h) => { g.font = 'bold 104px Arial, Helvetica, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round'; g.strokeStyle = '#2B2420'; g.lineWidth = 22; g.strokeText(tx, w / 2, h / 2); g.fillStyle = '#F3E9D2'; g.fillText(tx, w / 2, h / 2); }), 1.7, 0.32, 33);
        rot.material.depthTest = false; rot.visible = false; escena.add(rot); rot.r = [r0, r1]; }
      const pos = g => { const k = kf(K, Math.max(K[0][0], g)); return [k[1] + (a.tipo === 'caracol' ? 0 : 0.05 * Math.sin(g * 0.12)), c.Y + k[2] + 0.06 * Math.sin(g * 0.09)]; };          // las claves van en las coordenadas del guion; el mundo está corrido c.Y (el suelo)
      (c.criaturas ||= {})[N] = { pos, desde: f0, hasta: f1 };
      if (a.tipo === 'dumbo' && (a.aletea ?? true)) for (let g = f0; g < Math.min(f1, f0 + 600); g += 60) c.marcas.push({ nombre: 'aletea_' + N, f0: g, f1: g + 24 });
      if (a.tipo === 'caracol') c.marcas.push({ nombre: 'roce_' + N, f0, f1: Math.min(f1, f0 + 60) });
      if (D != null) c.marcas.push({ nombre: 'dispersa_' + N, f0: D, f1: D + 18 });
      c.CADA.push(f => { const vis = f >= f0 && f < f1; G.visible = vis; if (rot) rot.visible = f >= rot.r[0] && f < rot.r[1]; if (!vis) return; const p = pos(f), q = pos(f - 2), e = Math.min(1, (f - f0 + 1) / 10, (f1 - f) / 10);
        G.position.set(p[0], p[1], Z); G.scale.set(1, 1, 1); for (const o of G.children) o.material.opacity = a.tipo === 'anfipodos' ? o.material.opacity : e; for (const h of partes) h(f, p[0] - q[0]);
        if (a.tipo === 'anfipodos') for (const o of G.children) o.material.opacity *= e;
        if (rot) rot.position.set(p[0], p[1] + T + 0.35, 0.9); } );
      return { fin: f1 }; }, da: ['fin'] },
  // oscuridad: lo hondo sin sol. Un velo negro por delante de todo, con un hueco de borde blando donde está la luz encendida (`encender_luz`).
  // alfa: cuánto tapa (0,9 deja ver apenas las siluetas) · radio: del círculo de luz · entra: fotogramas en que llega · brillo: [[cuándo, x, y, r], …] un punto de luz lejano que se mueve (el lápiz)
  oscuridad: { pide: ['desde'], opc: ['alfa', 'radio', 'entra', 'brillo', 'alfa_desde'], anclas: ['desde'],
    hace: (c, a) => { const { THREE, escena, lienzo } = c.m, f0 = c.F(a.desde), AL = a.alfa ?? 0.9, A0 = a.alfa_desde ?? 0, R = a.radio ?? 1.7, EN = a.entra ?? 30, T = 30, PX = 2048, Z = 0.7;
      const mat = cv => new THREE.MeshBasicMaterial({ map: (() => { const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t; })(), transparent: true, depthTest: false, depthWrite: false, toneMapped: false, fog: false });
      const cvH = lienzo(PX, PX, (g, w, h) => { g.fillStyle = '#01040A'; g.fillRect(0, 0, w, h); g.globalCompositeOperation = 'destination-out'; const r = R / T * w, gr = g.createRadialGradient(w / 2, h / 2, r * 0.35, w / 2, h / 2, r); gr.addColorStop(0, 'rgba(0,0,0,1)'); gr.addColorStop(0.6, 'rgba(0,0,0,0.8)'); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.beginPath(); g.arc(w / 2, h / 2, r, 0, 7); g.fill(); });
      const hueco = new THREE.Mesh(new THREE.PlaneGeometry(T, T), mat(cvH)), liso = new THREE.Mesh(new THREE.PlaneGeometry(300, 300), new THREE.MeshBasicMaterial({ color: '#01040A', transparent: true, depthTest: false, depthWrite: false, toneMapped: false, fog: false }));
      const orla = new THREE.Mesh(new THREE.PlaneGeometry(300, 300), liso.material.clone());          // lo que queda fuera del cuadrado del hueco
      for (const [o, k] of [[liso, 30], [hueco, 30], [orla, 29]]) { o.renderOrder = k; o.frustumCulled = false; o.position.z = Z; escena.add(o); }
      const BR = (a.brillo || []).map(k => [c.F(k[0]), k[1], k[2], k[3] ?? 0.12]), cvB = lienzo(128, 128, g => { const gr = g.createRadialGradient(64, 64, 2, 64, 64, 62); gr.addColorStop(0, 'rgba(255,236,170,1)'); gr.addColorStop(0.35, 'rgba(242,193,78,0.7)'); gr.addColorStop(1, 'rgba(242,193,78,0)'); g.fillStyle = gr; g.fillRect(0, 0, 128, 128); });
      const punto = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), mat(cvB)); punto.renderOrder = 31; punto.frustumCulled = false; punto.visible = false; escena.add(punto);
      c.CADA.push(f => { const k = f < f0 ? 0 : Math.min(1, (f - f0 + 1) / EN), al = f < f0 ? A0 : A0 + (AL - A0) * k, L = c.luz, on = L && f >= L.enciende && (L.apaga == null || f < L.apaga + 8), u = !on ? 0 : L.apaga != null && f >= L.apaga ? 1 - (f - L.apaga) / 8 : L.enciende === 0 ? 1 : Math.min(1, (f - L.enciende + 1) / 8);          // ya prendido al empezar el tramo: sin fundido
        liso.material.opacity = al * (1 - u); hueco.material.opacity = al * u; orla.visible = false; hueco.visible = u > 0;
        if (on) { const p = L.pos(f); hueco.position.set(p[0], p[1], Z); }
        if (BR.length) { let i = 0; while (i < BR.length - 1 && f >= BR[i + 1][0]) i++; const A1 = BR[i], B1 = BR[Math.min(BR.length - 1, i + 1)], v = B1[0] > A1[0] ? Math.max(0, Math.min(1, (f - A1[0]) / (B1[0] - A1[0]))) : 0; punto.visible = f >= BR[0][0] && f <= BR[BR.length - 1][0];
          punto.position.set(A1[1] + (B1[1] - A1[1]) * v, c.Y + A1[2] + (B1[2] - A1[2]) * v, Z + 0.01); const r = (A1[3] + (B1[3] - A1[3]) * v) * (1 + 0.15 * Math.sin(f * 0.9)); punto.scale.set(r * 2, r * 2, 1); } });
      c.marcas.push({ nombre: 'oscuridad', f0, f1: c.N - 1 }); } },
  // fondo: el suelo de barro de lo más hondo, con el lápiz clavado de punta y la cifra pintada que se enciende en `cifra_en`
  fondo: { pide: ['y'], opc: ['lapiz_x', 'cifra', 'cifra_en', 'cifra_x', 'largo', 'cifra_hasta', 'lapiz_hasta'], anclas: ['cifra_en', 'cifra_hasta', 'lapiz_hasta'],
    hace: (c, a) => { const { THREE, escena, lienzo } = c.m, yF = c.Y + a.y, LX = a.lapiz_x ?? 2.9, bas = o => new THREE.MeshBasicMaterial({ toneMapped: false, fog: false, ...o }), tx = cv => { const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t; };
      const cv = lienzo(2048, 512, (g, w, h) => { g.fillStyle = '#8A7558'; g.fillRect(0, 0, w, h); for (let i = 0; i < 90; i++) { g.fillStyle = i % 2 ? 'rgba(60,46,30,0.28)' : 'rgba(225,205,170,0.16)'; g.beginPath(); g.ellipse((i * 389) % w, 30 + (i * 173) % h, 20 + (i * 31) % 60, 5 + (i * 7) % 9, 0, 0, 7); g.fill(); } g.strokeStyle = '#F3E9D2'; g.lineWidth = 9; g.beginPath(); g.moveTo(0, 8); for (let x = 0; x <= w; x += 64) g.lineTo(x, 8 + ((x * 13) % 17) * 0.5); g.stroke(); });
      const cara = new THREE.Mesh(new THREE.PlaneGeometry(24, 6), bas({ map: tx(cv) })); cara.position.set(3, yF - 3, 0.69); cara.renderOrder = 2; escena.add(cara);
      const piso = new THREE.Mesh(new THREE.PlaneGeometry(24, 8.7), bas({ color: '#A08A69' })); piso.rotation.x = -Math.PI / 2; piso.position.set(3, yF + 0.005, -3.66); escena.add(piso);
      const LG = a.largo ?? 0.85, cvL = lienzo(64, 256, (g, w, h) => { g.strokeStyle = '#F3E9D2'; g.lineWidth = 4; g.lineJoin = 'round'; const b = (y0, y1, col) => { g.fillStyle = col; g.fillRect(18, y0, 28, y1 - y0); g.strokeRect(18, y0, 28, y1 - y0); }; b(6, 34, '#D9583B'); b(34, 200, '#E8B33B'); g.fillStyle = '#2B2420'; g.beginPath(); g.moveTo(18, 200); g.lineTo(46, 200); g.lineTo(32, 250); g.closePath(); g.fill(); g.stroke(); });
      const lap = new THREE.Mesh(new THREE.PlaneGeometry(LG / 4, LG), bas({ map: tx(cvL), transparent: true })); lap.position.set(LX, yF + LG / 2 - 0.16, -0.5); lap.renderOrder = 6; escena.add(lap); const LH = a.lapiz_hasta != null ? c.F(a.lapiz_hasta) : null; if (LH != null) { c.CADA.push(f => { lap.visible = f < LH; }); c.marcas.push({ nombre: 'recoge_lapiz', f0: LH, f1: LH + 6 }); }          // alguien lo saca del barro
      const mon = new THREE.Mesh(new THREE.CircleGeometry(0.2, 24), bas({ color: '#A08A69' })); mon.scale.set(1, 0.4, 1); mon.position.set(LX, yF, -0.48); mon.renderOrder = 7; escena.add(mon);          // el barro que levantó al clavarse
      if (a.cifra) { const CH = a.cifra_hasta != null ? c.F(a.cifra_hasta) : null, f0 = a.cifra_en != null ? c.F(a.cifra_en) : -99, cvC = lienzo(1024, 192, (g, w, h) => { g.font = 'bold 150px Arial, Helvetica, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = '#F2D98A'; g.fillText(a.cifra, w / 2, h / 2); });
        const cf = new THREE.Mesh(new THREE.PlaneGeometry(3.2, 0.6), bas({ map: tx(cvC), transparent: true, depthTest: false, depthWrite: false, opacity: 0 })); cf.position.set(a.cifra_x ?? LX, yF - 0.5, 0.72); cf.renderOrder = 33; escena.add(cf); c.CADA.push(f => { cf.material.opacity = Math.max(0, Math.min(1, (f - f0) / 14, CH != null ? (CH + 14 - f) / 14 : 1)); }); }
      c.marcas.push({ nombre: 'fondo', f0: 0, f1: c.N - 1 }); } },
  apagar_luz: { pide: ['en'], anclas: ['en'], hace: (c, a) => { if (!c.luz) throw new Error('GUION POR ACCIONES: «apagar_luz» sin «encender_luz» antes'); c.luz.apaga = c.F(a.en); c.marcas.push({ nombre: 'luz_apaga', f0: c.luz.apaga, f1: c.luz.apaga + 6 }); } },
  achatarse: { pide: ['quien', 'desde', 'hasta'], opc: ['cuanto'], anclas: ['desde', 'hasta'], quienes: ['quien'],          // el peso se ve en el cuerpo: `apl` del esqueleto (0,25) sobre la pose que tenga, sin pose nueva
    hace: (c, a) => { c.achatados.push({ q: a.quien, f0: c.F(a.desde), f1: c.F(a.hasta), apl: a.cuanto ?? 0.25 }); } },
  temblar: { pide: ['quien', 'desde', 'hasta'], opc: ['amplitud'], anclas: ['desde', 'hasta'], quienes: ['quien'],          // vaivén pequeño del cuerpo entero (frío): 0,03 unidades a cada lado, un lado cada 2 fotogramas
    hace: (c, a) => { const q = a.quien, L = c.lugar[q], amp = a.amplitud ?? 0.03, f0 = c.F(a.desde), f1 = c.F(a.hasta); c.G[q].pos.push([f0, [...L]]); for (let f = f0 + 2, i = 0; f < f1; f += 2, i++) c.G[q].pos.push([f, [L[0] + (i % 2 ? amp : -amp), L[1], L[2]], 'salto']); c.G[q].pos.push([f1, [...L], 'salto']); } },
  posarse: { pide: ['quien', 'en'], opc: ['baja', 'pose', 'nube'], anclas: ['en'], quienes: ['quien'], poses: ['pose'],          // toca fondo: baja `baja` (0,5) y se queda ahí, amortigua y se levanta una nubecita (`humoC`) en los pies
    hace: (c, a) => { const q = a.quien, f = c.F(a.en), L = c.lugar[q], d = [L[0], L[1] - (a.baja ?? 0.5), L[2]]; c.G[q].pos.push([f, [...L]], [f + 12, d, 'io']); c.lugar[q] = d;          // baja después de llegar: el viaje del descenso termina en `en`
      ps(c, q, f + 10, 'POS-E02-carga', 8); ps(c, q, f + 24, a.pose || 'guardia', 10);
      if (a.nube === 'blanda') { const { THREE, escena } = c.m, D = [0, 1, 2, 3, 4, 5].map(() => { const n = new THREE.Mesh(new THREE.CircleGeometry(1, 28), new THREE.MeshBasicMaterial({ color: '#D9C7A3', transparent: true, opacity: 0, depthWrite: false, toneMapped: false, fog: false })); n.renderOrder = 8; escena.add(n); return n; }); let o = null;          // barro fino que se levanta, se abre y se asienta: sin contorno y sin tapar a nadie
        c.CADA.push(g => { const t = g - (f + 11); if (t === 0) { const p = c.B.personajes[q].pieMundo; o = [p.x, p.y]; } D.forEach((n, i) => { const u = t / 60, lado = (i - 2.5) / 2.5; n.material.opacity = o && t >= 0 && u < 1 ? 0.6 * (1 - u) : 0; if (o && t >= 0) { const k = 1 - Math.exp(-4 * u); n.position.set(o[0] + lado * (0.15 + 0.6 * k), o[1] + 0.06 + 0.2 * k * (1 - 0.5 * Math.abs(lado)), -0.4); const e = 0.12 + 0.3 * k; n.scale.set(e * 1.5, e, 1); } }); }); }
      else for (let i = 0; i < 3; i++) c.HOOK.push([f + 11 + 2 * i, () => { const p = c.B.personajes[q].pieMundo.clone(); p.x += (i - 1) * 0.25; c.m.soltar('humoC', p, c.m.V((i - 1) * 0.25, 0.25, 0), a.nube ?? 0.3, 1); }]);
      const K = f + 10; c.HOOK.push([K, () => { c.m.marca('golpe'); c.m.marca('caida'); }]);          // los pies tocan el barro en f+10 (pose de carga): el sonido va ahí, nunca adelantado (A7)
      c.HOOK.push([c.N - 1, () => { const M = window.MEDIDAS = window.MEDIDAS || {}; (M.jugadas = M.jugadas || []).push({ jugada: 'posarse', pega: q, recibe: 'suelo', k: K }); }]);
      if (a.nube === 'blanda') { for (let g = f + 11; g < f + 71; g++) { c.m.rastro('humo', g); c.m.rastro('polvo', g); }          // la nube de barro es el «humo» de A4 bajo el agua (partitura)
        const { THREE, escena } = c.m, R = new THREE.Mesh(new THREE.RingGeometry(0.86, 1, 64), new THREE.MeshBasicMaterial({ color: '#F3E9D2', transparent: true, opacity: 0, depthWrite: false, toneMapped: false, fog: false })); R.renderOrder = 8; escena.add(R); let o = null;          // A6: anillo de barro que se abre desde los pies, solo hacia afuera
        for (let g = f + 11; g < f + 47; g++) c.m.rastro('onda', g);
        c.CADA.push(g => { const t = g - (f + 11); if (t === 0) { const p = c.B.personajes[q].pieMundo; o = [p.x, p.y]; } const u = t / 36; R.visible = !!o && t >= 0 && u < 1; if (!R.visible) return; const r = 0.2 + 1.3 * (1 - Math.pow(1 - u, 2)); R.scale.set(r, r * 0.22, 1); R.position.set(o[0], o[1] + 0.03, -0.38); R.material.opacity = 0.9 * (1 - u); }); }
      c.marcas.push({ nombre: 'posarse_' + q, f0: K, f1: K + 14 }); return { fin: f + 24 }; }, da: ['fin'] },
  arrodillarse: { pide: ['quien', 'en'], opc: ['transicion'], anclas: ['en'], quienes: ['quien'],          // la pose agachada del motor (`aterriza`) sin aplastar, con una mano abierta al suelo
    hace: (c, a) => { c.poses.arrodillado = c.poses.arrodillado || { ...c.Z2.aterriza, apl: 0, mano: { aF: 'abierta', aB: 'punio' } }; ps(c, a.quien, c.F(a.en), 'arrodillado', a.transicion ?? 14); } },
  // hoja: la hoja de papel en la mano de atrás de `quien`. traza: [desde, hasta] la mancha que se dibuja (chica: menos de un tercio) · gira: [desde, hasta] le da una vuelta buscando qué más poner
  // claves: [[cuándo, dx, dy], …] dónde queda el centro de la hoja respecto de la mano (la levanta, la baja)
  hoja: { pide: ['quien', 'desde'], opc: ['hasta', 'traza', 'gira', 'ancho', 'claves', 'mano', 'dibujo', 'punto', 'pliegue'], anclas: ['desde', 'hasta', 'pliegue'], claves: ['claves'], quienes: ['quien'],
    hace: (c, a) => { const { THREE, escena, lienzo } = c.m, f0 = c.F(a.desde), f1 = a.hasta != null ? c.F(a.hasta) : 1e9, AN = a.ancho ?? 1.1, AL = AN * 0.72, TR = a.traza ? a.traza.map(k => c.F(k)) : null, GI = a.gira ? a.gira.map(k => c.F(k)) : null, K = (a.claves || [['escena', 0, 0.3]]).map(k => [c.F(k[0]), k[1], k[2]]);
      const mk = (cv, al, an, o) => { const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; const me = new THREE.Mesh(new THREE.PlaneGeometry(an, al), new THREE.MeshBasicMaterial({ map: t, transparent: true, depthWrite: false, toneMapped: false, fog: false })); me.renderOrder = o; return me; };
      const PAC = a.dibujo === 'pacifico', papel = mk(lienzo(1024, 737, (g, w, h) => { if (PAC) return dibujaPacifico(g, w, h, a.punto); g.fillStyle = '#F3E9D2'; g.strokeStyle = '#2B2420'; g.lineWidth = 12; g.fillRect(6, 6, w - 12, h - 12); g.strokeRect(6, 6, w - 12, h - 12); g.strokeStyle = 'rgba(43,36,32,0.14)'; g.lineWidth = 4; for (let i = 1; i < 6; i++) { g.beginPath(); g.moveTo(i * w / 6, 14); g.lineTo(i * w / 6, h - 14); g.stroke(); } for (let i = 1; i < 4; i++) { g.beginPath(); g.moveTo(14, i * h / 4); g.lineTo(w - 14, i * h / 4); g.stroke(); } }), AL, AN, 4);
      const mancha = mk(lienzo(512, 512, (g, w) => dibujaMancha(g, w)), AL * 0.44, AL * 0.44, 5), G = new THREE.Group(); mancha.position.set(-AN * 0.14, -AL * 0.06, 0.01); G.add(papel, mancha); G.visible = false; escena.add(G);
      const PL = a.pliegue != null ? c.F(a.pliegue) : null; let pl = null;          // pliegue (A8, océano g2): el doblez deja su marca en la hoja y se queda hasta el final
      if (PL != null) { pl = mk(lienzo(1024, 737, (g, w, h) => { dibujaPliegue(g, w, h, 0.62); }), AL, AN, 6);
        pl.position.set(0, 0, 0.02); G.add(pl); c.HOOK.push([c.N - 1, () => { const M = window.MEDIDAS = window.MEDIDAS || {}; (M.laminas = M.laminas || []).push({ nombre: 'pliegue_de_la_hoja', tipo: 'objeto', visto: Array.from({ length: Math.max(0, Math.min(f1, c.N) - Math.max(f0, PL)) }, (_, i) => Math.max(f0, PL) + i) }); }]); }
      c.CADA.push(f => { G.visible = f >= f0 && f < f1; if (pl) pl.visible = f >= PL; if (!G.visible) return; const p = c.B.personajes[a.quien][a.mano === 'adelante' ? 'manoMundo' : 'manoAtrasMundo']; let i = 0; while (i < K.length - 1 && f >= K[i + 1][0]) i++; const A1 = K[i], B1 = K[Math.min(K.length - 1, i + 1)], sv = u => u * u * (3 - 2 * u), v = B1[0] > A1[0] ? sv(Math.max(0, Math.min(1, (f - A1[0]) / (B1[0] - A1[0])))) : 0;
        G.position.set(p.x + A1[1] + (B1[1] - A1[1]) * v, p.y + A1[2] + (B1[2] - A1[2]) * v, -0.75); const e = f0 <= 0 ? 1 : Math.min(1, (f - f0 + 1) / 8);          // detrás del cuerpo: la mano y el lápiz se ven encima del papel
        G.scale.set(e, e, 1);
        G.rotation.z = 0.05 * Math.sin(f * 0.07) + (GI ? -2 * Math.PI * sv(Math.max(0, Math.min(1, (f - GI[0]) / (GI[1] - GI[0])))) : 0);
        const u = TR ? Math.max(0, Math.min(1, (f - TR[0]) / (TR[1] - TR[0]))) : 1; mancha.visible = u > 0 && !PAC; mancha.material.opacity = Math.min(1, u * 1.6); mancha.scale.set(0.35 + 0.65 * u, 0.35 + 0.65 * u, 1); });
      c.hojaMano = G; if (f0 > 0) c.marcas.push({ nombre: 'saca_hoja', f0, f1: f0 + 10 }); } },
  // cuaderno: la escena ya empieza dentro de la hoja (después de `doblar_hoja`). mapa: [x, y, ancho], igual que en el doblez · regla: { x, y0, y1, m0, m1, cada } dibujada de lo hondo (y0 = m0 metros) a la superficie (y1 = m1)
  cuaderno: { opc: ['mapa', 'regla', 'muelle'],
    hace: (c, a) => { const { THREE, escena, lienzo } = c.m, ZP = -1.9, pon = (cv, an, al, x, y, o) => { const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; const me = new THREE.Mesh(new THREE.PlaneGeometry(an, al), new THREE.MeshBasicMaterial({ map: t, transparent: true, depthWrite: false, toneMapped: false, fog: false })); me.position.set(x, c.Y + y, ZP + 0.02); me.renderOrder = o; escena.add(me); return me; };
      c.alCerrar.push(() => { for (const q in c.G) if (!c.G[q].pos.length) { c.B.fuera(q); c.fuera.add(q); } c.B.cruce(-60, -20, { xs: [90, -90] }); });
      if (a.mapa) mideLamina(c, 'pliegue_de_la_pagina', 0);
      if (a.mapa) pon(lienzo(2048, 1152, (g, w, h) => dibujaMapa(g, w, h)), a.mapa[2], a.mapa[2] * 9 / 16, a.mapa[0], a.mapa[1], 3);
      if (a.muelle) { const M = a.muelle, AN = 20, AL = 11.25, u = 4096 / AN, x0 = M.orilla - 12, yT = 5.2, X = v => (v - x0) * u, Yy = v => (yT - v) * u, me = pon(lienzo(4096, 2304, (g, w, h) => dibujaMuelle(g, w, h, u, X, Yy, M)), AN, AL, x0 + AN / 2, yT - AL / 2, 2);
        const ola = [0, 1].map(k => { const an = 14, o = pon(lienzo(2048, 96, (g, w) => { g.lineCap = g.lineJoin = 'round'; g.strokeStyle = k ? 'rgba(43,110,140,0.4)' : '#2B6E8C'; g.lineWidth = k ? 6 : 10; g.beginPath(); for (let x = 8; x <= w - 8; x += 8) { const y = 48 + 11 * Math.sin(x / 2048 * 2 * Math.PI * 9 + k * 2); x > 8 ? g.lineTo(x, y) : g.moveTo(x, y); } g.stroke(); }), an, an * 96 / 2048, M.orilla + an / 2 + 0.25, M.nivel - k * 0.28, 3); const X0 = o.position.x; c.CADA.push(f => { o.position.x = X0 + 0.2 * Math.sin(f * 0.06 + k * 1.7); o.position.y = c.Y + M.nivel - k * 0.28 + 0.03 * Math.sin(f * 0.09 + k); }); return o; }); }
      if (a.regla) { const r = a.regla, AL = r.y1 - r.y0 + 1.6, AN = 4, u = 4096 / AL, yy = v => (r.y1 + 0.8 - v) * u; pon(lienzo(Math.round(AN * u), 4096, (g, w) => { const ex = w / 2; g.strokeStyle = g.fillStyle = '#2B2420'; g.lineCap = 'round'; g.lineWidth = 0.045 * u; g.beginPath(); g.moveTo(ex, yy(r.y0)); g.lineTo(ex, yy(r.y1)); g.stroke();
          g.font = `bold ${Math.round(0.36 * u)}px Arial, Helvetica, sans-serif`; g.textAlign = 'left'; g.textBaseline = 'middle'; for (let M = r.m1, i = 0; M <= r.m0; M += r.cada / 2, i++) { const y = yy(r.y1 + (r.y0 - r.y1) * (M - r.m1) / (r.m0 - r.m1)), L = i % 2 ? 0.2 : 0.4; g.beginPath(); g.moveTo(ex, y); g.lineTo(ex + L * u, y); g.stroke(); if (!(i % 2)) g.fillText(String(M).replace(/(\d)(?=(\d{3})+$)/g, '$1 '), ex + 0.52 * u, y); } }), AN, AL, r.x, (r.y0 + r.y1) / 2, 4);
        pon(lienzo(2048, 128, (g, w, h) => { g.lineCap = g.lineJoin = 'round'; for (const [y0, al, gr] of [[52, 1, 11], [84, 0.45, 7]]) { g.strokeStyle = `rgba(43,110,140,${al})`; g.lineWidth = gr; g.beginPath(); for (let x = 10; x <= w - 10; x += 8) { const y = y0 + 12 * Math.sin(x / 2048 * 2 * Math.PI * 12); x > 10 ? g.lineTo(x, y) : g.moveTo(x, y); } g.stroke(); } }), 22, 1.375, r.x - 5, r.y1, 4); } } },
  // lanzar_lapiz: `quien` lo tira en `en`; el lápiz va en curva hasta la regla (x) y la recorre hasta `arriba`, dejando una raya amarilla. Fotogramas: curva, sube
  lanzar_lapiz: { pide: ['quien', 'en', 'x', 'arriba'], opc: ['curva', 'sube'], anclas: ['en'], quienes: ['quien'],
    hace: (c, a) => { const { THREE, escena, lienzo } = c.m, q = a.quien, f0 = c.F(a.en), A = a.curva ?? 16, S = a.sube ?? 50, Y1 = c.Y + a.arriba; ps(c, q, f0 - 4, 'POS-lanza-abierto-carga', 10); ps(c, q, f0, 'POS-lanza-abierto-suelta', 4, 'out'); c.G[q].cara.push([f0 - 10, 'concentrado'], [f0 + 4, 'calma']); c.B.gesto(q, f0 - 14, f0 + 12);
      const t = texLapiz(c.m); t.colorSpace = THREE.SRGBColorSpace;
      const lap = new THREE.Mesh(new THREE.PlaneGeometry(0.92, 0.23), new THREE.MeshBasicMaterial({ map: t, transparent: true, depthWrite: false, depthTest: false, toneMapped: false, fog: false })); lap.renderOrder = 9; lap.visible = false; escena.add(lap);
      const N = 90, mat = new THREE.MeshBasicMaterial({ color: '#F0B429', transparent: true, depthWrite: false, toneMapped: false, fog: false }), tr = Array.from({ length: N }, () => { const me = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), mat); me.renderOrder = 5; me.visible = false; escena.add(me); return me; }); let P0 = null;
      const en = g => { const k = g - f0; if (k <= A) { const u = Math.max(0, k / A), v = 1 - u, yR = P0[1] + 1.6, c1 = [P0[0] + (a.x - P0[0]) * 0.75, P0[1] - 0.2]; return [v * v * P0[0] + 2 * v * u * c1[0] + u * u * a.x, v * v * P0[1] + 2 * v * u * c1[1] + u * u * yR]; } const w = Math.min(1, (k - A) / S), y0 = P0[1] + 1.6; return [a.x, y0 + (Y1 - y0) * w]; };
      c.CADA.push(g => { if (g < f0) return; if (!P0) { const h = c.B.personajes[q].manoMundo; P0 = [h.x, h.y]; } const k = Math.min(g, f0 + A + S), p = en(k), p2 = en(k + 0.5), p1 = en(k - 0.5); lap.visible = g <= f0 + A + S; lap.position.set(p[0], p[1], -1.6); if (k < f0 + A + S) lap.rotation.z = Math.atan2(p2[1] - p1[1], p2[0] - p1[0]);
        for (let i = 0; i < N; i++) { const g0 = f0 + i * (A + S) / N, g1 = f0 + (i + 1) * (A + S) / N, me = tr[i]; me.visible = g0 < k; if (!me.visible) continue; const a0 = en(g0), a1 = en(Math.min(g1, k)), d = Math.hypot(a1[0] - a0[0], a1[1] - a0[1]); me.scale.set(d + 0.05, 0.11, 1); me.position.set((a0[0] + a1[0]) / 2, (a0[1] + a1[1]) / 2, -1.6); me.rotation.z = Math.atan2(a1[1] - a0[1], a1[0] - a0[0]); } });
      c.marcas.push({ nombre: 'lanza_lapiz', f0, f1: f0 + A }, { nombre: 'dibuja_regla', f0: f0 + A, f1: f0 + A + S }); return { fin: f0 + A + S }; }, da: ['fin'] },
  // lapiz_sale: el lápiz sale del agua en `en` por `x`, con unas gotas, y sube sin parar hasta pasar `arriba` en `fin`; deja la raya amarilla. Es lo último que se mueve
  lapiz_sale: { pide: ['en', 'fin', 'x', 'nivel', 'arriba'], anclas: ['en', 'fin'],
    hace: (c, a) => { const { THREE, escena } = c.m, f0 = c.F(a.en), f1 = c.F(a.fin), Y0 = c.Y + a.nivel, Y1 = c.Y + a.arriba, t = texLapiz(c.m); t.colorSpace = THREE.SRGBColorSpace; const mk = (an, al, m, o) => { const me = new THREE.Mesh(new THREE.PlaneGeometry(an, al), m); me.renderOrder = o; me.visible = false; escena.add(me); return me; }, B = { transparent: true, depthWrite: false, toneMapped: false, fog: false };
      const lap = mk(0.92, 0.23, new THREE.MeshBasicMaterial({ map: t, depthTest: false, ...B }), 9), raya = mk(1, 1, new THREE.MeshBasicMaterial({ color: '#F0B429', ...B }), 5), got = Array.from({ length: 10 }, () => { const me = new THREE.Mesh(new THREE.CircleGeometry(0.06, 16), new THREE.MeshBasicMaterial({ color: '#2B6E8C', ...B })); me.renderOrder = 6; me.visible = false; escena.add(me); return me; }); lap.rotation.z = Math.PI / 2;
      c.CADA.push(g => { const k = g - f0, u = Math.max(0, Math.min(1, k / (f1 - f0))), y = Y0 - 0.2 + (Y1 - Y0 + 0.2) * (0.55 * u + 0.45 * u * u); lap.visible = raya.visible = k >= 0; lap.position.set(a.x, y, -1.6); raya.scale.set(0.11, Math.max(0.01, y - 0.3 - Y0), 1); raya.position.set(a.x, (y - 0.3 + Y0) / 2, -1.62); raya.visible = k > 4;
        got.forEach((o, i) => { const vx = (i - 4.5) * 0.009, vy = 0.11 + 0.035 * ((i * 7) % 4), yy = vy * k - 0.0085 * k * k; o.visible = k >= 0 && yy > -0.02; o.position.set(a.x + vx * k + (i % 2 ? 0.15 : -0.15), Y0 + yy, -1.58); }); });
      c.marcas.push({ nombre: 'salpicadura', f0, f1: f0 + 12, k: 0.35 }, { nombre: 'lapiz_sube', f0: f0 + 2, f1 }); return { fin: f1 }; }, da: ['fin'] },
  // papel_final: los últimos `cuantos` fotogramas quedan en el tono de papel del canal, liso: empalma con el primero del video
  papel_final: { opc: ['cuantos'], hace: (c, a) => { c.alCerrar.push(() => c.B.papel({ op: f => f >= c.N - (a.cuantos ?? 2) ? 1 : 0 })); } },
  // subir_nadando: sube a `a` [x, y] con patada y brazada, sin parar
  subir_nadando: { pide: ['quien', 'desde', 'hasta', 'a'], opc: ['cada', 'curva'], anclas: ['desde', 'hasta'], quienes: ['quien'],
    hace: (c, a) => { const q = a.quien, f0 = c.F(a.desde), f1 = c.F(a.hasta), L = c.lugar[q], d = [a.a[0], c.Y + a.a[1], L[2]], z = c.Z('POS-agua-sube'), w = { ...z, aF: [z.aF[0] - 72, z.aF[1] - 96], aB: [z.aB[0] + 72, z.aB[1] + 96], lF: [z.lF[0] - 36, z.lF[1] - 30], lB: [z.lB[0] + 34, z.lB[1] + 44] }, per = a.cada ?? 11; c.modoEspera.set(z, 'no'); c.modoEspera.set(w, 'no');
      c.G[q].pos.push([f0, [...L]], [f1, d, a.curva || 'in']); c.lugar[q] = d; c.B.gesto(q, f0 - 4, f1 + 2); for (let f = f0, i = 0; f <= f1; f += per, i++) ps(c, q, f, i % 2 ? w : z, per - 1); c.marcas.push({ nombre: 'sube_nadando', f0, f1 }); return { fin: f1 }; }, da: ['fin'] },
  doblar_hoja: { pide: ['en'], opc: ['quien', 'dura', 'xs', 'mapa'], anclas: ['en'], quienes: ['quien'],          // el cruce al cuaderno del piloto (jugadas2.cruce): la hoja se dobla de derecha a izquierda y cada personaje pasa a trazo de cuaderno cuando el canto lo cruza
    hace: (c, a) => { const f = c.F(a.en), d = a.dura ?? 26; if (a.quien) { ps(c, a.quien, f - 6, 'POS-lanza-abierto-carga', 8); ps(c, a.quien, f + d, 'guardia', 12); }
      if (c.mundo) {          // el mundo va por delante de la hoja (paredes, agua, oscuridad): se recorta contra el canto, en el plano que pasa por la cámara, y deja ver el cuaderno detrás
        const { THREE, escena, camara } = c.m, X = a.xs || [5.0, -7.5], ZP = -1.9, pl = new THREE.Plane(), pl2 = new THREE.Plane(), canto = g => X[0] + (X[1] - X[0]) * Math.min(1, Math.max(0, (g - f) / d)), lejos = new THREE.Vector3(), P1 = new THREE.Vector3(), P2 = new THREE.Vector3();
        const mats = new Set(); for (const o of c.mundo) o.traverse(n => { if (n.material) mats.add(n.material); }); for (const mt of mats) { mt.clippingPlanes = [pl]; mt.needsUpdate = true; }
        let mapa = null; if (a.mapa) { const [mx, my, mw] = a.mapa, t = new THREE.CanvasTexture(c.m.lienzo(2048, 1152, (g, w, h) => dibujaMapa(g, w, h))); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; mapa = new THREE.Mesh(new THREE.PlaneGeometry(mw, mw * 9 / 16), new THREE.MeshBasicMaterial({ map: t, transparent: true, depthWrite: false, toneMapped: false, fog: false, clippingPlanes: [pl2] })); mapa.position.set(mx, c.Y + my, ZP + 0.02); mapa.renderOrder = 3; mapa.visible = false; escena.add(mapa); }
        c.CADA.push(g => { if (g < f) { pl.normal.set(0, 1, 0); pl.constant = 1e6; return; } const x = canto(g), k = camara.position; camara.updateMatrixWorld(); P1.set(x, k.y, ZP); P2.set(x, k.y + 10, ZP); pl.setFromCoplanarPoints(k, P1, P2); lejos.set(x - 50, k.y, ZP); if (pl.distanceToPoint(lejos) < 0) pl.negate(); if (g > f + d) { pl.normal.set(0, 1, 0); pl.constant = -1e6; }
          if (mapa) { mapa.visible = true; pl2.normal.set(1, 0, 0); pl2.constant = g > f + d ? 1e6 : -x; } if (c.hojaMano && c.hojaMano.position.x > x - 0.2) c.hojaMano.visible = false; });
        if (a.mapa) mideLamina(c, 'pliegue_de_la_pagina', f + d);
        for (const mk of c.marcas) if (mk.nombre === 'bajo_el_agua') mk.f1 = f + d; }
      c.alCerrar.push(() => { for (const q in c.G) if (!c.G[q].pos.length) { c.B.fuera(q); c.fuera.add(q); }          // el cruce recorre a todo el elenco: quien no actúa queda fuera antes
        const r = c.B.cruce(f, f + d, { xs: a.xs || [5.0, -7.5] }); c.marcas.push({ nombre: 'doblez', f0: f, f1: f + d, pasa: r.pasa }); }); return { fin: f + d }; }, da: ['fin'] },
  marca: { pide: ['nombre', 'desde'], opc: ['hasta'], anclas: ['desde', 'hasta'],          // algo que el motor todavía no dibuja (paredes, mapa, cifra, silencio): queda en las medidas en seco con sus fotogramas, para la animática y la composición
    hace: (c, a) => { c.marcas.push({ nombre: a.nombre, f0: c.F(a.desde), f1: a.hasta != null ? c.F(a.hasta) : null, pendiente: true }); } },
  // ---- el lápiz suelto (océano v2, 2026-12-10): se le va de la mano a `quien` en `suelta`, toca el agua en `agua` y desde ahí anda por su cuenta.
  // claves: [[cuándo, metros, y], …]: su profundidad (para la regla) y su altura dibujada desde el suelo; y = null: no se dibuja hasta la clave siguiente.
  // `recoge`: `quien` lo vuelve a tener en la mano desde ahí (hasta la firma de salida). Deja `medidas.lapiz_cae` (metros por fotograma).
  // ---- agua con orilla (agua.js; física en manual/18). Va ANTES de lo que cae o se tira. `nivel`: superficie medida desde el suelo; `orilla_x`: canto de la orilla
  lleva_lapiz: { pide: ['quien', 'desde', 'hasta'], quienes: ['quien'],          // el lápiz en la mano sin firma (escena suelta): fotogramas de la pieza
    hace: (c, a) => { c.B.lapiz(a.quien, 'aF', a.desde, a.hasta); } },
  // cable del espigón: sale de la caja, cruza la piedra y baja por el muro junto a la escala. Fotogramas de la pieza (números).
  // toques: [f, …] en toque_x (la piedra cede un dedo y una onda corre al borde en 12 f) · luz: [[f, tramo 0..3], …] punto de luz que viaja (0 hondo → 1 superficie → 2 canto → 3 caja) · destello: f (6 f) · cielo: [[f0, f1], …] punto que cruza el cielo
  cable: { opc: ['toques', 'toque_x', 'luz', 'destello', 'cielo', 'hondo'],
    hace: (c, a) => { cableEspigon(c, a); } },
  agua: { opc: ['nivel', 'orilla_x', 'cielo', 'agua_arriba', 'agua_medio', 'agua_fondo', 'tierra', 'lugar', 'metro', 'hora', 'farol_x', 'farol_z', 'farol_alto', 'argolla_x', 'caja_x', 'tinte', 'metros_por_raya', 'escala_desde', 'fosa_x', 'escala_brilla', 'escala_hasta', 'alto_muro', 'flejes'],          // tinte: [[unidades bajo la superficie, 'rgba(…)'], …] para el agua de delante (lo hondo); metros_por_raya y escala_desde: qué número lleva cada raya de la escala del muro
   
    hace: (c, a) => { if (c.agua) throw new Error('GUION POR ACCIONES: «agua» va una sola vez por pieza'); c.agua = crearAgua(c, a); if ((a.nivel ?? -0.9) > 0.5) c.marcas.push({ nombre: 'bajo_el_agua', f0: 0, f1: c.N - 1 }); } },          // la cámara está sumergida toda la pieza: lleva su ambiente
  burbujas: { pide: ['quien', 'desde', 'hasta'], opc: ['cada', 'r', 'humo'], anclas: ['desde', 'hasta'], quienes: ['quien'],          // hilo de burbujas que sale de la cabeza de `quien` mientras está bajo el agua
    hace: (c, a) => { if (!c.agua) throw new Error('GUION POR ACCIONES: «burbujas» sin «agua» antes'); if (a.humo) for (let g = c.F(a.desde); g < c.F(a.hasta); g++) c.m.rastro('humo', g);          // humo: true → son el «humo» de A4 bajo el agua (partitura del océano)
      c.agua.burbujas(c.F(a.desde), c.F(a.hasta), () => { const h = c.B.personajes[a.quien].cabezaMundo; return h ? [h.x, h.y + 0.3] : null; }, a.cada ?? 9, a.r ?? 0.06); } },
  salpicar: { pide: ['en', 'x'], opc: ['fuerza', 'ancho'], anclas: ['en'],          // fuerza: 0,35 un objeto chico · 1 clavado limpio · 1,5 de pie · 2 bomba (manual/18, 5.1)
    hace: (c, a) => { if (!c.agua) throw new Error('GUION POR ACCIONES: «salpicar» sin «agua» antes'); c.agua.salpica(c.F(a.en), a.x, a.fuerza ?? 1, a.ancho ?? 0.1); } },
  lapiz_cae: { pide: ['quien', 'suelta', 'agua', 'claves'], opc: ['recoge', 'x', 'y_agua', 'largo', 'de_arriba', 'achica'], anclas: ['suelta', 'agua', 'recoge'], claves: ['claves'], quienes: ['quien'],
    hace: (c, a) => { const { B } = c, q = a.quien, S = c.F(a.suelta), A = c.F(a.agua), R = a.recoge != null ? c.F(a.recoge) : null, X = a.x ?? 0.5, ya = a.y_agua ?? (c.agua ? c.agua.nivelRel : -0.3), LARGO = a.largo ?? 0.62, v = c.lapizEnMano, AC = a.achica ? [A + a.achica[0], A + a.achica[1]] : null;          // achica: fotogramas contados desde que toca el agua
      if (!v) throw new Error('GUION POR ACCIONES: «lapiz_cae» sin «firma_entrada» antes (nadie lleva el lápiz)');
      B.lapiz(v.q, 'aF', v.f0, S - 1); c.lapizEnMano = { q, f0: R ?? 1e9, f1: 1e9 };          // la mano lo lleva hasta el golpe; desde `recoge`, otra vez (la firma de salida le pone el final)
      const K = [[A, 0, ya], ...a.claves.map(k => [c.F(k[0]), k[1], k[2]])]; if (R != null) K.push([R, null, null]); K.sort((x, y) => x[0] - y[0]);
      K.forEach((k, i) => { if (k[1] == null) k[1] = K[i - 1][1]; });
      const tramo = f => { let i = -1; K.forEach((k, j) => { if (f >= k[0]) i = j; }); return i; }, mezcla = (i, f, n) => { const p = K[i], s = K[i + 1]; return !s || s[n] == null ? p[n] : p[n] + (s[n] - p[n]) * (f - p[0]) / Math.max(1, s[0] - p[0]); };
      const yDe = f => { const i = tramo(f); return i < 0 || K[i][2] == null ? null : mezcla(i, f, 2); }, mDe = f => f < S ? null : f < A ? 0 : Math.round(mezcla(tramo(f), f, 1));
      // de la mano al agua: el mismo lápiz suelto de la firma, que «sale» (se pierde): desde aquí el control no lo pide en ninguna mano
      const rel = (x, y) => ({ ancla: q, get r() { const h = B.personajes[q].manoMundo; return [(x - h.x) / 0.36, (y - h.y) / 0.36]; } });          // punto fijo del mundo, medido como lo pide lapizSuelto (radios desde la mano; `quien` mira a la derecha)
      if (a.de_arriba) c.HOOK.push([c.N - 1, () => { const M = window.MEDIDAS = window.MEDIDAS || {}; (M.lapiz_suelto = M.lapiz_suelto || []).push({ f0: S, f1: A, salto: false, sale: true, radios: 0, fuera: [], rival: [] }); }]);          // cae de arriba (lámina): también «sale», para que el control no lo pida en una mano después (océano g2, 2026-12-18)
      if (!a.de_arriba) B.lapizSuelto({ f0: S, f1: A, de: q, bez: [{ ancla: q, r: [0.8, 2.4] }, rel(X, c.Y + ya + 1.3)], a: rel(X, c.Y + ya), vueltas: 1.607, sale: true });
      const im = c.m.lienzo(24, 96, g => { const U = 56, L = 0.95 * U; g.translate(12, 38.4); g.rotate(Math.PI / 2); g.lineCap = 'butt';          // el lápiz de la firma, de punta hacia abajo
        g.strokeStyle = '#2B2420'; g.lineWidth = 0.26 * U; g.beginPath(); g.moveTo(-0.5 * L, 0); g.lineTo(0.62 * L, 0); g.stroke();
        g.strokeStyle = '#E8B33B'; g.lineWidth = 0.16 * U; g.beginPath(); g.moveTo(-0.42 * L, 0); g.lineTo(0.5 * L, 0); g.stroke();
        g.strokeStyle = '#D9583B'; g.beginPath(); g.moveTo(-0.5 * L + 3, 0); g.lineTo(-0.36 * L, 0); g.stroke();
        g.fillStyle = '#2B2420'; g.beginPath(); g.moveTo(0.5 * L, -0.13 * U); g.lineTo(0.78 * L, 0); g.lineTo(0.5 * L, 0.13 * U); g.closePath(); g.fill(); });
      B.lamina({ nombre: 'lapiz_suelto', imagen: im, z: -0.3, orden: 6, pos: f => [X, c.Y + (a.de_arriba && f >= S && f <= A ? ya + a.de_arriba * (1 - ((f - S) / Math.max(1, A - S)) ** 2) : yDe(f) ?? 0)],          // de_arriba: cae en caída libre desde esa altura sobre el agua (ya venía cayendo; no se ve la mano)
        tam: f => (a.de_arriba ? f >= S : f > A) && (f <= A || yDe(f) != null) ? LARGO / 4 * (a.achica ? 1 - 0.93 * Math.min(1, Math.max(0, (f - AC[0]) / Math.max(1, AC[1] - AC[0]))) : 1) : 0 });          // achica: [desde, hasta]: se aleja hasta ser un punto
      if (c.agua) { c.agua.salpica(A, X, 0.35, 0.04); c.agua.burbujas(A + 3, A + 96, f => { const y = yDe(f); return y == null ? null : [X, c.Y + y]; }, 7, 0.06); }          // el «plop»: corona chica, chorrito, anillos y un hilo de burbujas mientras se frena
      B.gesto(q, S - 4, A + 12); K.forEach((k, i) => { if (i && k[2] != null && K[i - 1][2] == null) B.gesto(q, k[0] - 4, (K[i + 1] || k)[0] + 4); });          // el golpe es el gesto; cada vez que vuelve a verse, lo siguen con la cabeza
      c.marcas.push({ nombre: 'lapiz_suelta', f0: S, f1: A }, { nombre: 'lapiz_toca_agua', f0: A, f1: A }); if (R != null) c.marcas.push({ nombre: 'lapiz_recoge', f0: R, f1: R });
      c.alCerrar.push(() => c.HOOK.push([c.N - 1, () => { const metros = []; for (let f = 0; f < c.N; f++) metros.push(mDe(f)); (window.MEDIDAS = window.MEDIDAS || {}).lapiz_cae = { unidad: 'm', quien: q, suelta: S, agua: A, recoge: R, claves: K, metros }; }]));
      return { agua: A }; }, da: ['agua'] },
  // ---- descenso (forma «el viaje»): la profundidad por fotograma sale de las paradas; el motor no dibuja la regla, deja la medida
  profundidad: { pide: ['en', 'metros'], opc: ['quieto', 'hasta'], anclas: ['en', 'hasta'],          // una parada del descenso: se llega en `en` y no se baja durante `quieto` fotogramas (60) o hasta `hasta`
    hace: (c, a) => { const f = c.F(a.en); c.paradas.push({ f0: f, f1: a.hasta != null ? c.F(a.hasta) : f + (a.quieto ?? 60), metros: a.metros, escena: c.escena }); } },
  descender: { opc: ['quienes', 'burbujas', 'color_claro', 'color_hondo', 'hunde'],          // una vez por pieza. Entre paradas: los cuerpos se hunden un poco y vuelven, sueltan burbujas y el agua se apaga con la profundidad
    hace: (c, a) => { c.alCerrar.push(() => descenso(c, a)); } },
};

// el descenso, cuando ya se conocen todas las paradas. Luz: 1 en la superficie, 0,25 a 200 m (se acaba la luz útil), 0 desde 1.000 m (oscuridad total).
// El agua son dos telones del mundo detrás de todo (el claro se apaga de 0 a 200 m; el hondo, de 200 a 1.000 m) sobre el negro de `espacio`.
function descenso(c, a) { const { B, G, lugar, m } = c, N = c.N, ps_ = [...c.paradas].sort((x, y) => x.f0 - y.f0), cl = (u) => Math.min(1, Math.max(0, u)), sm_ = u => u * u * (3 - 2 * u);
  if (!ps_.length) throw new Error('GUION POR ACCIONES: «descender» sin ninguna parada («profundidad»)');
  const viajes = []; for (let i = 0; i + 1 < ps_.length; i++) if (ps_[i + 1].f0 > ps_[i].f1) viajes.push([ps_[i].f1, ps_[i + 1].f0, ps_[i].metros, ps_[i + 1].metros]);
  const M = f => { if (f <= ps_[0].f0) return ps_[0].metros; for (const v of viajes) if (f > v[0] && f < v[1]) return v[2] + (v[3] - v[2]) * sm_((f - v[0]) / (v[1] - v[0])); let r = ps_[0].metros; for (const p of ps_) if (f >= p.f0) r = p.metros; return r; };
  const luz = mt => mt <= 200 ? 1 - 0.75 * mt / 200 : mt <= 1000 ? 0.25 * (1 - (mt - 200) / 800) : 0;
  B.papel({ color: a.color_hondo || '#0B2A4A', z: -9, op: f => cl(1 - (M(f) - 200) / 800) }); B.papel({ color: a.color_claro || '#2E86C1', z: -8, op: f => cl(1 - M(f) / 200) });
  const qs = a.quienes || ['tin', 'tan'], hunde = a.hunde ?? 0.35;
  for (const v of viajes) { if (v[1] - v[0] < 40 || v[2] === v[3]) continue;          // sin cambio de profundidad no hay viaje que mostrar
    qs.forEach((q, i) => { const L = [...G[q].pos].sort((x, y) => x[0] - y[0]).filter(k => k[0] <= v[0]).at(-1)[1], md = Math.round((v[0] + v[1]) / 2) + 6 * i; G[q].pos.push([v[0], [...L]], [md, [L[0], L[1] - hunde, L[2]], 'io'], [v[1], [...L], 'io']); });
    if (a.burbujas !== false) for (let f = v[0] + 8, i = 0; f < v[1] - 8; f += 9, i++) c.HOOK.push([f, () => { const p = B.personajes[qs[i % qs.length]].cabezaMundo.clone(); p.y += 0.3; m.soltar('humoC', p, m.V(0.05, 0.9, 0), 0.25, 1); }]); }
  const metros = [], luces = []; for (let f = 0; f < N; f++) { const mt = M(f); metros.push(Math.round(mt)); luces.push(+luz(mt).toFixed(3)); }
  c.HOOK.push([N - 1, () => { (window.MEDIDAS = window.MEDIDAS || {}).descenso = { unidad: 'm', fondo_m: Math.max(...ps_.map(p => p.metros)), paradas: ps_.map(p => ({ escena: p.escena, metros: p.metros, f0: p.f0, f1: p.f1 })), viajes: viajes.map(v => ({ f0: v[0], f1: v[1], de_m: v[2], a_m: v[3] })), metros, luz: luces }; }]);
}

function cableEspigon(c, a) { const A = c.agua, E = A && A.esp; if (!E || E.cajaX == null) throw new Error('GUION POR ACCIONES: «cable» pide antes «agua» con lugar espigon y caja_x');
  const { THREE, escena, lienzo } = c.m, Y = c.Y, OX = A.orilla_x, Z = A.ZF + 0.16, CX = OX - 0.2, CY = Y + 0.035, G = 0.026, N = 90, X0 = E.cajaX, HONDO = a.hondo ?? 7;
  const mat = new THREE.MeshBasicMaterial({ color: '#08090B', toneMapped: false, fog: false, depthTest: false, side: THREE.DoubleSide });
  const gh = new THREE.BufferGeometry(), ph = new Float32Array((N + 1) * 6), ix = []; for (let i = 0; i < N; i++) { const k = i * 2; ix.push(k, k + 1, k + 2, k + 1, k + 3, k + 2); } gh.setAttribute('position', new THREE.BufferAttribute(ph, 3)); gh.setIndex(ix);
  const hor = new THREE.Mesh(gh, mat); hor.renderOrder = 8; hor.frustumCulled = false; escena.add(hor);
  const filo = new THREE.MeshBasicMaterial({ color: '#9A9CA6', toneMapped: false, fog: false, depthTest: false, side: THREE.DoubleSide }), hor2 = new THREE.Mesh(gh, filo); hor2.position.y = 0.013; hor2.renderOrder = 7; hor2.frustumCulled = false; escena.add(hor2);          // filo claro: de noche el cable negro no se vería
  const ver = new THREE.Mesh(new THREE.PlaneGeometry(G, 12 + 0.035), mat); ver.position.set(CX, CY - (12 + 0.035) / 2, Z); ver.renderOrder = 8; escena.add(ver); const ver2 = new THREE.Mesh(ver.geometry, filo); ver2.position.copy(ver.position); ver2.position.x -= 0.013; ver2.renderOrder = 7; escena.add(ver2);
  const TQ = a.toques || [], TX = OX + (a.toque_x ?? -2), cede = (x, f) => { let y = 0; for (const t of TQ) { const d = f - t; if (d < 0 || d > 14) continue; if (d <= 4) y -= 0.03 * Math.sin(Math.PI * d / 4) * Math.exp(-(((x - TX) / 0.13) ** 2)); y += 0.04 * Math.sin(Math.PI * Math.min(1, d / 12)) * Math.exp(-(((x - (TX + (CX - TX) * d / 12)) / 0.14) ** 2)); } return y; };
  const ad = (o) => new THREE.SpriteMaterial({ map: new THREE.CanvasTexture(E.haloTex || lienzo(64, 64, g => { const r = g.createRadialGradient(32, 32, 1, 32, 32, 31); r.addColorStop(0, 'rgba(255,224,130,1)'); r.addColorStop(1, 'rgba(250,200,90,0)'); g.fillStyle = r; g.fillRect(0, 0, 64, 64); })), transparent: true, depthTest: false, depthWrite: false, blending: THREE.AdditiveBlending, toneMapped: false, fog: false, ...o });
  const pts = [0, 1, 2, 3, 4].map(i => { const s = new THREE.Sprite(ad({ opacity: 1 - i * 0.2 })); const k = 0.2 - i * 0.03; s.scale.set(k, k, 1); s.renderOrder = 30; s.visible = false; escena.add(s); return s; });
  const L = (a.luz || []).slice().sort((x, y) => x[0] - y[0]), tramo = f => { if (!L.length || f < L[0][0] || f > L.at(-1)[0]) return null; for (let i = 0; i + 1 < L.length; i++) if (f <= L[i + 1][0]) return L[i][1] + (L[i + 1][1] - L[i][1]) * (f - L[i][0]) / Math.max(1e-6, L[i + 1][0] - L[i][0]); return L.at(-1)[1]; };
  const donde = u => u <= 1 ? [CX, A.nivel - HONDO * (1 - u)] : u <= 2 ? [CX, A.nivel + (CY - A.nivel) * (u - 1)] : [CX + (X0 - CX) * (u - 2), CY + 0.03];
  const cielo = (a.cielo || []).map(v => { const s = new THREE.Sprite(ad({ opacity: 0.9 })); s.scale.set(0.11, 0.11, 1); s.renderOrder = -20; s.visible = false; escena.add(s); return [v, s]; });
  c.CADA.push(f => { for (let i = 0; i <= N; i++) { const x = X0 + (CX - X0) * i / N, y = CY + cede(x, f); ph.set([x, y + G / 2, Z, x, y - G / 2, Z], i * 6); } gh.attributes.position.needsUpdate = true;
    pts.forEach((s, i) => { const u = tramo(f - i * 0.6); s.visible = u != null; if (u != null) { const p = donde(u); s.position.set(p[0], p[1], Z + 0.01); } });
    if (E.glow) { const d = a.destello != null ? f - a.destello : -1, k = d >= 0 && d <= 6 ? 1 + 1.9 * Math.sin(Math.PI * d / 6) : 1; E.glow.scale.set(1.7 * k, 1.7 * k, 1); E.cono.material.opacity = Math.min(1, 0.85 * k); }
    for (const [v, s] of cielo) { s.visible = f >= v[0] && f <= v[1]; if (s.visible) { const t = (f - v[0]) / (v[1] - v[0]); s.position.set(OX - 4.6 + 7.6 * t, Y + 2.28 + 0.12 * t, 0); } } });
  c.marcas.push(...TQ.map(t => ({ nombre: 'toque_cable', f0: t, f1: t + 12 }))); if (a.destello != null) c.marcas.push({ nombre: 'destello_farol', f0: a.destello, f1: a.destello + 6 }); }

// ---------------------------------------------------------------- ESPIGÓN (lugar de `agua`): muro de bloques con escala de profundidad, farol y argolla con cabo
// Cara del muro vista en corte. u = píxeles por unidad; ya = unidades del borde al agua; MT = unidades por metro. El canto que da al agua es el borde derecho.
// el muelle del primer plano, en trazo de cuaderno: losa, bloques, farol, soga, argolla, escala corta, horizonte con el pueblo
function dibujaMuelle(g, w, h, u, X, Y, M) { const T = '#2B2420', O = M.orilla, L = (pts, lw = 0.045, c = T) => { g.strokeStyle = c; g.lineWidth = lw * u; g.beginPath(); pts.forEach(([x, y], i) => i ? g.lineTo(X(x), Y(y)) : g.moveTo(X(x), Y(y))); g.stroke(); }, r = i => ((i * 9301 + 233) % 1000) / 1000; g.lineCap = g.lineJoin = 'round';
  const gris = 'rgba(43,36,32,0.34)', yH = 1.35; L([[O - 12, yH], [O + 8, yH]], 0.025, gris);          // horizonte y pueblo, apenas insinuados
  for (let i = 0; i < 17; i++) { const x = O - 11.6 + i * 1.18, al = 0.5 + 0.5 * r(i + 3), an = 0.42 + 0.3 * r(i + 9); L([[x, yH], [x, yH + al], [x + an / 2, yH + al + 0.28], [x + an, yH + al], [x + an, yH]], 0.022, gris); L([[x, yH + al], [x + an, yH + al]], 0.018, gris); }
  g.fillStyle = 'rgba(43,110,140,0.12)'; g.fillRect(X(O), Y(M.nivel), w, h);          // agua
  g.fillStyle = '#E7DCC3'; g.beginPath(); [[O - 12, 0.5], [O - 1.2, 0.5], [O, -0.3], [O, -9], [O - 12, -9]].forEach(([x, y], i) => i ? g.lineTo(X(x), Y(y)) : g.moveTo(X(x), Y(y))); g.fill(); g.fillStyle = '#D9CCB0'; g.fillRect(0, Y(-0.3), X(O), h);
  L([[O - 12, 0.5], [O - 1.2, 0.5], [O, -0.3], [O - 12, -0.3]]); L([[O, -0.3], [O, -9]]);
  for (let j = 0; j < 9; j++) { const y = -0.3 - 0.62 * (j + 1); L([[O - 12, y], [O, y]], 0.025, 'rgba(43,36,32,0.55)'); for (let i = 0; i < 10; i++) { const x = O - 0.65 - (j % 2) * 0.65 - i * 1.3; L([[x, y], [x, y + 0.62]], 0.025, 'rgba(43,36,32,0.55)'); } }
  const ex = O - 0.45; L([[ex, M.nivel + 0.5], [ex, -9]], 0.04); g.fillStyle = T; g.font = `bold ${Math.round(0.36 * u)}px Arial, Helvetica, sans-serif`; g.textAlign = 'right'; g.textBaseline = 'middle'; for (let i = 0; i < 12; i++) { const y = M.nivel - i * 0.475, c2 = i % 2 ? 0.2 : 0.35; L([[ex - c2, y], [ex, y]], 0.04); if (!(i % 2)) g.fillText(String(i / 2), X(ex - 0.45), Y(y)); }
  const fx = M.farol ?? O - 3.6; L([[fx - 0.16, 0.24], [fx + 0.16, 0.24]], 0.1); L([[fx, 0.24], [fx + 0.04, 1], [fx - 0.02, 1.75], [fx + 0.03, 2.35]], 0.075); g.fillStyle = '#F3E9D2'; g.beginPath(); [[fx - 0.13, 2.38], [fx + 0.17, 2.38], [fx + 0.22, 2.8], [fx - 0.18, 2.8]].forEach(([x, y], i) => i ? g.lineTo(X(x), Y(y)) : g.moveTo(X(x), Y(y))); g.fill(); L([[fx - 0.13, 2.38], [fx + 0.17, 2.38], [fx + 0.22, 2.8], [fx - 0.18, 2.8], [fx - 0.13, 2.38]]); L([[fx - 0.24, 2.8], [fx + 0.02, 3.05], [fx + 0.28, 2.8]]);
  const sx = M.soga ?? O - 5.2; for (let k = 0; k < 4; k++) { const an = 0.95 - 0.13 * k, y = 0.02 + 0.19 * k; g.fillStyle = '#EAD9AE'; g.strokeStyle = T; g.lineWidth = 0.035 * u; g.beginPath(); g.ellipse(X(sx), Y(y), an * u, 0.16 * u, 0, 0, 7); g.fill(); g.stroke(); } g.fillStyle = '#F3E9D2'; g.beginPath(); g.ellipse(X(sx), Y(0.62), 0.34 * u, 0.07 * u, 0, 0, 7); g.fill(); g.stroke(); }
// lo único que alcanzaron a ver: un pedacito de fondo (curvas de nivel a lápiz y el punto donde estaba el lápiz)
// criaturas del océano g2 (2026-12-17): línea de tinta como Tin y Tan, colores pálidos de lo hondo, sin halo
const TINTA = '#2B2420';
function dibujaDumbo(g, w) { const u = w / 512; g.save(); g.scale(u, u); g.lineJoin = g.lineCap = 'round'; g.strokeStyle = TINTA; g.lineWidth = 12; g.fillStyle = '#E9C3AE';
  g.beginPath(); g.moveTo(110, 300); for (let i = 0; i <= 8; i++) { const x = 110 + i * 36.5, y = 300 + (i % 2 ? 120 : 92); g.quadraticCurveTo(x - 18, y + 26, x, y); } g.lineTo(402, 300); g.closePath(); g.fill(); g.stroke();          // la falda de brazos con membrana
  g.beginPath(); g.ellipse(256, 210, 150, 150, 0, Math.PI * 0.98, Math.PI * 2.02); g.bezierCurveTo(410, 300, 380, 330, 256, 330); g.bezierCurveTo(132, 330, 102, 300, 106, 214); g.closePath(); g.fill(); g.stroke();          // el manto
  g.fillStyle = 'rgba(160,96,80,0.35)'; for (const [x, y, r] of [[200, 120, 9], [300, 100, 7], [330, 170, 8], [170, 190, 6], [250, 150, 6]]) { g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); }          // pecas
  for (const x of [205, 307]) { g.fillStyle = TINTA; g.beginPath(); g.arc(x, 262, 24, 0, 7); g.fill(); g.fillStyle = '#F3E9D2'; g.beginPath(); g.arc(x - 7, 254, 7, 0, 7); g.fill(); }          // ojos
  g.restore(); }
function dibujaAleta(g, w) { const u = w / 256; g.save(); g.scale(u, u); g.lineJoin = 'round'; g.strokeStyle = TINTA; g.lineWidth = 10; g.fillStyle = '#E2B8A2';
  g.beginPath(); g.ellipse(150, 128, 88, 56, -0.25, 0, 7); g.fill(); g.stroke(); g.strokeStyle = 'rgba(43,36,32,0.35)'; g.lineWidth = 5; g.beginPath(); g.moveTo(80, 140); g.quadraticCurveTo(150, 120, 220, 100); g.stroke(); g.restore(); }
function dibujaCaracol(g, w, h) { const u = w / 512; g.save(); g.scale(u, u); g.lineJoin = g.lineCap = 'round'; g.strokeStyle = TINTA; g.lineWidth = 10;
  g.fillStyle = '#E9A9A6'; g.beginPath(); g.moveTo(30, 128); g.bezierCurveTo(120, 60, 230, 40, 330, 52); g.bezierCurveTo(400, 60, 470, 90, 470, 128); g.bezierCurveTo(470, 168, 410, 200, 330, 204); g.bezierCurveTo(230, 214, 120, 196, 30, 128); g.closePath(); g.fill();          // la aleta que lo rodea, un poco más oscura
  g.stroke(); g.fillStyle = '#F6CFC8'; g.beginPath(); g.moveTo(60, 128); g.bezierCurveTo(150, 92, 250, 78, 340, 74); g.bezierCurveTo(420, 76, 448, 104, 448, 128); g.bezierCurveTo(448, 156, 420, 180, 340, 182); g.bezierCurveTo(250, 178, 150, 164, 60, 128); g.closePath(); g.fill(); g.lineWidth = 8; g.stroke();          // el cuerpo de renacuajo, cabeza grande
  g.strokeStyle = 'rgba(43,36,32,0.3)'; g.lineWidth = 4; for (let x = 120; x < 330; x += 30) { g.beginPath(); g.moveTo(x, 104 - (x - 120) / 12); g.lineTo(x - 10, 152 + (x - 120) / 12); g.stroke(); }          // rayas de la aleta
  g.fillStyle = '#FFFFFF'; g.beginPath(); g.arc(398, 110, 22, 0, 7); g.fill(); g.stroke(); g.fillStyle = TINTA; g.beginPath(); g.arc(402, 112, 12, 0, 7); g.fill(); g.strokeStyle = TINTA; g.lineWidth = 6; g.beginPath(); g.moveTo(442, 140); g.quadraticCurveTo(430, 148, 416, 146); g.stroke(); g.restore(); }
function dibujaAnfipodo(g, w, h) { const u = w / 256; g.save(); g.scale(u, u); g.lineJoin = g.lineCap = 'round'; g.strokeStyle = TINTA; g.lineWidth = 7; g.fillStyle = '#E6D8C2';
  for (let i = 0; i < 7; i++) { const t = 0.25 + i * 0.36, x = 128 - 90 * Math.cos(t), y = 112 - 70 * Math.sin(t); g.beginPath(); g.ellipse(x, y, 22, 16, t - Math.PI / 2, 0, 7); g.fill(); g.stroke(); g.beginPath(); g.moveTo(x, y + 12); g.lineTo(x + 4, y + 34); g.stroke(); }          // segmentos curvos con patitas
  g.beginPath(); g.moveTo(214, 70); g.quadraticCurveTo(236, 40, 246, 24); g.moveTo(208, 64); g.quadraticCurveTo(220, 30, 218, 10); g.stroke(); g.fillStyle = TINTA; g.beginPath(); g.arc(206, 80, 6, 0, 7); g.fill(); g.restore(); }
// mapa del Pacífico con sus fosas (océano g2): Asia y Australia a la izquierda, América a la derecha; las fosas son rayas de tinta en el borde
function dibujaPacifico(g, w, h, punto) { g.fillStyle = '#F3E9D2'; g.fillRect(0, 0, w, h); g.fillStyle = '#D9E2DD'; g.fillRect(40, 40, w - 80, h - 80); g.lineJoin = g.lineCap = 'round';
  const tierra = pts => { g.fillStyle = '#E3D3B4'; g.strokeStyle = TINTA; g.lineWidth = 8; g.beginPath(); pts.forEach(([x, y], i) => i ? g.lineTo(x, y) : g.moveTo(x, y)); g.closePath(); g.fill(); g.stroke(); };
  tierra([[40, 40], [330, 40], [300, 80], [262, 110], [282, 150], [246, 200], [262, 236], [228, 290], [196, 340], [214, 380], [180, 420], [150, 450], [40, 450]]);          // Asia
  tierra([[40, 500], [150, 486], [230, 520], [262, 600], [226, 660], [140, 697], [40, 697]]);          // Australia
  tierra([[w - 40, 40], [700, 40], [736, 96], [790, 150], [810, 230], [850, 300], [880, 360], [846, 420], [870, 500], [890, 600], [900, 697], [w - 40, 697]]);          // América
  g.strokeStyle = TINTA; g.lineWidth = 11; const raya = (a, b, cc) => { g.beginPath(); g.moveTo(...a); g.quadraticCurveTo(...b, ...cc); g.stroke(); };
  raya([350, 70], [600, 40], [690, 70]); raya([330, 110], [350, 170], [320, 240]); raya([360, 260], [420, 330], [372, 410]); raya([270, 300], [300, 360], [262, 430]); raya([540, 470], [570, 560], [560, 660]); raya([838, 440], [860, 560], [880, 670]);          // Aleutianas, Japón-Kuriles, Marianas, Filipinas, Tonga-Kermadec, Perú-Chile
  g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = TINTA; g.font = 'bold 54px Arial, Helvetica, sans-serif'; g.fillText('PACIFIC OCEAN', 600, 300);
  g.font = 'bold 40px Arial, Helvetica, sans-serif'; g.textAlign = 'left'; g.fillText('MARIANA', 412, 400); g.fillText('TRENCH', 412, 444);
  g.strokeStyle = 'rgba(43,36,32,0.8)'; g.lineWidth = 8; g.strokeRect(40, 40, w - 80, h - 80); g.lineWidth = 3; g.strokeRect(56, 56, w - 112, h - 112);
  if (punto !== false) { const [px, py] = punto || [380, 402]; g.fillStyle = '#F2C14E'; g.strokeStyle = TINTA; g.lineWidth = 7; g.beginPath(); g.arc(px, py, 20, 0, 7); g.fill(); g.stroke(); } }
function dibujaMancha(g, w) { const u = w / 512; g.save(); g.lineJoin = g.lineCap = 'round'; const aro = (k, rell) => { g.beginPath(); for (let i = 0; i <= 40; i++) { const t = i / 40 * 2 * Math.PI, r = 225 * k * u * (1 + 0.09 * Math.sin(3 * t + k * 4) + 0.05 * Math.sin(5 * t)), x = 256 * u + r * Math.cos(t), y = 256 * u + r * 0.86 * Math.sin(t); i ? g.lineTo(x, y) : g.moveTo(x, y); } g.closePath(); if (rell) { g.fillStyle = rell; g.fill(); } g.stroke(); };
  g.strokeStyle = '#2B2420'; g.lineWidth = 9 * u; aro(1, 'rgba(43,110,140,0.34)'); g.lineWidth = 6 * u; aro(0.72, 'rgba(43,110,140,0.3)'); aro(0.44, 'rgba(20,60,90,0.45)'); g.fillStyle = '#D9583B'; g.beginPath(); g.arc(256 * u, 256 * u, 20 * u, 0, 7); g.fill(); g.stroke(); g.restore(); }
// el lápiz de la firma, acostado con la punta a la derecha
function texLapiz({ THREE, lienzo }) { return new THREE.CanvasTexture(lienzo(192, 48, g => { g.translate(70, 24); const L = 106; g.strokeStyle = '#2B2420'; g.lineWidth = 29; g.beginPath(); g.moveTo(-0.5 * L, 0); g.lineTo(0.62 * L, 0); g.stroke(); g.strokeStyle = '#E8B33B'; g.lineWidth = 18; g.beginPath(); g.moveTo(-0.42 * L, 0); g.lineTo(0.5 * L, 0); g.stroke(); g.strokeStyle = '#D9583B'; g.beginPath(); g.moveTo(-0.5 * L + 6, 0); g.lineTo(-0.36 * L, 0); g.stroke(); g.fillStyle = '#2B2420'; g.beginPath(); g.moveTo(0.5 * L, -14); g.lineTo(0.78 * L, 0); g.lineTo(0.5 * L, 14); g.closePath(); g.fill(); })); }
// el mapa del cuaderno: marco, cuadrícula tenue y casi todo en blanco; la mancha es el único pedazo dibujado
// pliegue (A8): sombra ancha a un lado del doblez, raya y filo de luz al otro; más grueso que la cuadrícula para que no se confunda con ella
function dibujaPliegue(g, w, h, x = 0.6, m = 10) { const X = w * x, a = w * 0.045, gr = g.createLinearGradient(X - a, 0, X, 0); gr.addColorStop(0, 'rgba(107,90,62,0)'); gr.addColorStop(1, 'rgba(107,90,62,0.5)'); g.save(); g.fillStyle = gr; g.fillRect(X - a, m, a, h - 2 * m);
  g.strokeStyle = 'rgba(80,64,42,0.85)'; g.lineWidth = w * 0.005; g.beginPath(); g.moveTo(X, m); g.lineTo(X, h - m); g.stroke(); g.strokeStyle = 'rgba(255,252,242,0.95)'; g.lineWidth = w * 0.007; g.beginPath(); g.moveTo(X + w * 0.006, m); g.lineTo(X + w * 0.006, h - m); g.stroke(); g.restore(); }
const mideLamina = (c, nombre, f0) => c.HOOK.push([c.N - 1, () => { const M = window.MEDIDAS = window.MEDIDAS || {}; (M.laminas = M.laminas || []).push({ nombre, tipo: 'objeto', visto: Array.from({ length: Math.max(0, c.N - f0) }, (_, i) => f0 + i) }); }]);
function dibujaMapa(g, w, h) { g.strokeStyle = 'rgba(43,36,32,0.16)'; g.lineWidth = 3; for (let i = 1; i < 12; i++) { g.beginPath(); g.moveTo(i * w / 12, 40); g.lineTo(i * w / 12, h - 40); g.stroke(); } for (let i = 1; i < 7; i++) { g.beginPath(); g.moveTo(40, i * h / 7); g.lineTo(w - 40, i * h / 7); g.stroke(); }
  g.strokeStyle = 'rgba(43,36,32,0.8)'; g.lineWidth = 8; g.strokeRect(40, 40, w - 80, h - 80); g.lineWidth = 3; g.strokeRect(56, 56, w - 112, h - 112); g.save(); g.translate(w * 0.5 - 270, h * 0.58 - 270); dibujaMancha(g, 540); g.restore(); dibujaPliegue(g, w, h, 0.28, 44); }
// flejes: cinchos de hierro con remaches y óxido que abrazan el muro, uno cada `cada` unidades (para que una pared honda no se confunda con otra)
function pintaFlejes(g, w, h, u, cada, tinta) { const A = 0.42 * u; for (let y = cada * u / 2, j = 0; y < h; y += cada * u, j++) { g.fillStyle = '#59616A'; g.fillRect(0, y, w, A); g.fillStyle = 'rgba(243,233,210,0.35)'; g.fillRect(0, y + 5, w, 5);
  g.fillStyle = 'rgba(150,84,48,0.55)'; for (let x = w - 60 - (j % 3) * 30; x > 0; x -= 190) g.fillRect(x, y + A, 16, 0.5 * u);          // óxido que chorrea
  g.strokeStyle = tinta; g.lineWidth = 8; g.strokeRect(-9, y, w + 4, A); for (let x = w - 34; x > 0; x -= 0.55 * u) { g.fillStyle = '#8A949E'; g.beginPath(); g.arc(x, y + A / 2, 12, 0, 7); g.fill(); g.lineWidth = 4; g.stroke(); } } }
function pintaEspigon(g, w, h, u, ya, MT, col, esc = { mpr: 1, desde: 0 }) { const T = col.tinta, r = (i, k) => ((i * 9301 + k * 49297 + 233) % 1000) / 1000;
  g.fillStyle = col.tierra; g.fillRect(0, 0, w, h);
  const AH = 0.62 * u, AW = 1.3 * u;          // bloques a soga, cada hilada corrida media pieza
  for (let j = 0; j * AH < h; j++) for (let i = -1; i * AW < w + AW; i++) { const x = i * AW + (j % 2) * AW / 2, y = j * AH, t = r(i, j);
    g.fillStyle = `rgba(${t > 0.5 ? '255,255,255' : '20,24,28'},${0.03 + 0.09 * Math.abs(t - 0.5)})`; g.fillRect(x + 3, y + 3, AW - 6, AH - 6);
    g.strokeStyle = 'rgba(38,42,46,0.75)'; g.lineWidth = 6; g.strokeRect(x, y, AW, AH);
    g.strokeStyle = 'rgba(243,233,210,0.20)'; g.lineWidth = 2.5; g.beginPath(); g.moveTo(x + 8, y + 7); g.lineTo(x + AW - 10, y + 7); g.stroke();          // filo de luz arriba de cada bloque
    if (r(i + 7, j) > 0.72) { g.strokeStyle = 'rgba(38,42,46,0.5)'; g.lineWidth = 3; g.beginPath(); const cx = x + AW * (0.25 + 0.5 * r(i, j + 3)); g.moveTo(cx, y + 6); g.lineTo(cx + 12, y + AH * 0.45); g.lineTo(cx - 6, y + AH - 8); g.stroke(); } }          // grieta
  const yA = ya * u;
  for (let i = 0; i < 70; i++) { const x = w - r(i, 1) * w * 0.9, y = yA - 0.55 * u + r(i, 2) * 1.5 * u, rr = 10 + 26 * r(i, 3); g.fillStyle = `rgba(${60 + 30 * r(i, 4) | 0},${118 + 30 * r(i, 5) | 0},70,${0.35 + 0.4 * r(i, 6)})`; g.beginPath(); g.ellipse(x, Math.round(y / AH) * AH + (r(i, 7) - 0.5) * 10, rr * 1.8, rr * 0.5, 0, 0, 7); g.fill(); }          // musgo en las juntas, cerca de la línea de marea
  for (let i = 0; i < 26; i++) { const x = w - r(i, 8) * w * 0.8, y0 = r(i, 9) * yA * 0.5, l = (0.25 + 0.5 * r(i, 10)) * yA; const gr = g.createLinearGradient(0, y0, 0, y0 + l); gr.addColorStop(0, 'rgba(243,240,230,0.34)'); gr.addColorStop(1, 'rgba(243,240,230,0)'); g.fillStyle = gr; g.fillRect(x, y0, 10 + 22 * r(i, 11), l); }          // chorreras de sal
  g.fillStyle = 'rgba(18,40,40,0.22)'; g.fillRect(0, yA - 0.12 * u, w, h);          // piedra mojada de la marea para abajo
  // la escala: banda vertical cerca del canto, una raya por metro con su número, media raya entre metro y metro; el 0 es la superficie
  const ex = w - 0.42 * u; if (!esc.oculta) { g.strokeStyle = 'rgba(243,233,210,0.93)'; g.fillStyle = 'rgba(243,233,210,0.93)'; g.lineCap = 'butt'; g.lineWidth = 9; g.beginPath(); g.moveTo(ex, yA - 1.0 * MT * u); g.lineTo(ex, h); g.stroke();
  g.font = `bold ${Math.round(0.36 * u)}px Arial, Helvetica, sans-serif`; g.textAlign = 'right'; g.textBaseline = 'middle';
  for (let k = -2; yA + k * MT * u / 2 < h; k++) { const y = yA + k * MT * u / 2, entero = k % 2 === 0; g.lineWidth = entero ? 11 : 6; g.beginPath(); g.moveTo(ex, y); g.lineTo(ex - (entero ? 0.34 : 0.18) * u, y); g.stroke(); if (entero && k >= 0) g.fillText(String(esc.desde + (k / 2) * esc.mpr), ex - 0.44 * u, y + 2); }
  for (let i = 0; i < 40; i++) { g.fillStyle = col.tierra; g.globalAlpha = 0.55; g.fillRect(ex - 0.95 * u + r(i, 12) * 1.0 * u, yA - MT * u + r(i, 13) * (h - yA), 5 + 9 * r(i, 14), 3 + 5 * r(i, 15)); } g.globalAlpha = 1; }          // pintura saltada
  g.strokeStyle = T; g.lineWidth = 9; g.lineJoin = 'round'; g.beginPath(); g.moveTo(0, 5); g.lineTo(w - 26, 5); g.quadraticCurveTo(w - 5, 6, w - 5, 30); g.lineTo(w - 5, h); g.stroke(); }          // canto gastado, redondeado
function objetosEspigon(c, { OX, Y, NIV, ZB, ZF, basico, tex, col, a, NOCHE }) { const FA = a.farol_alto ?? 3.3, FX = OX + (a.farol_x ?? -3.7), FZ = a.farol_z ?? -2.4, R = {}; const { THREE, escena, lienzo } = c.m, T = col.tinta, F = '#2F383F';
  const plano = (cv, an, al, x, z, ord) => { const p = new THREE.Mesh(new THREE.PlaneGeometry(an, al), basico({ map: tex(cv), transparent: true, depthWrite: false })); p.position.set(x, Y + al / 2, z); p.renderOrder = ord; escena.add(p); return p; };
  // farol de puerto, de hierro, en un poste torcido, apagado
  plano(lienzo(384, 1024, (g, w, h) => { g.lineCap = 'round'; g.lineJoin = 'round'; const tr = (ancho, color) => { g.strokeStyle = color; g.lineWidth = ancho; g.beginPath(); g.moveTo(170, h - 14); g.bezierCurveTo(150, h * 0.7, 215, h * 0.5, 196, 262); g.stroke(); };
    tr(40, T); tr(26, F); g.fillStyle = F; g.strokeStyle = T; g.lineWidth = 7; g.beginPath(); g.roundRect(118, h - 40, 104, 30, 8); g.fill(); g.stroke();          // poste y base
    for (const y of [h * 0.62, h * 0.4]) { g.strokeStyle = T; g.lineWidth = 6; g.beginPath(); g.moveTo(172, y); g.lineTo(212, y - 6); g.stroke(); }          // abrazaderas
    g.save(); g.translate(196, 150); g.rotate(-0.07); g.fillStyle = F; g.strokeStyle = T; g.lineWidth = 7;
    g.beginPath(); g.moveTo(-70, 112); g.lineTo(70, 112); g.lineTo(54, 128); g.lineTo(-54, 128); g.closePath(); g.fill(); g.stroke();          // plato de abajo
    g.fillStyle = NOCHE ? '#F6D36B' : '#18242B'; g.beginPath(); g.moveTo(-62, -10); g.lineTo(62, -10); g.lineTo(46, 112); g.lineTo(-46, 112); g.closePath(); g.fill(); g.stroke();          // vidrio oscuro: apagado
    for (const x of [-22, 22]) { g.beginPath(); g.moveTo(x * 1.35, -10); g.lineTo(x, 112); g.stroke(); }
    g.fillStyle = 'rgba(243,233,210,0.16)'; g.beginPath(); g.moveTo(-52, 0); g.lineTo(-34, 0); g.lineTo(-30, 96); g.lineTo(-40, 96); g.closePath(); g.fill();          // reflejo
    g.fillStyle = F; g.beginPath(); g.moveTo(-84, -10); g.lineTo(84, -10); g.lineTo(34, -74); g.lineTo(-34, -74); g.closePath(); g.fill(); g.stroke();          // sombrero
    g.beginPath(); g.arc(0, -92, 17, 0, 7); g.fill(); g.stroke(); g.restore(); }), FA * 0.376, FA, FX, FZ, 3);
  // argolla de amarre oxidada con un cabo viejo enrollado
  plano(lienzo(512, 320, (g, w, h) => { g.lineCap = 'round'; g.lineJoin = 'round';
    for (let i = 0; i < 4; i++) { const y = h - 34 - i * 30, rx = 150 - i * 16; g.strokeStyle = T; g.lineWidth = 38; g.beginPath(); g.ellipse(190, y, rx, 22, 0, 0, 7); g.stroke(); g.strokeStyle = i % 2 ? '#A98A58' : '#BCA06C'; g.lineWidth = 26; g.stroke();
      g.strokeStyle = 'rgba(60,44,24,0.55)'; g.lineWidth = 4; for (let k = 0; k < 16; k++) { const an = k / 16 * 6.283, x = 190 + Math.cos(an) * rx, yy = y + Math.sin(an) * 22; g.beginPath(); g.moveTo(x - 5, yy - 9); g.lineTo(x + 5, yy + 9); g.stroke(); } }          // vueltas del cabo, con su torcido
    g.strokeStyle = T; g.lineWidth = 38; g.beginPath(); g.moveTo(320, h - 40); g.quadraticCurveTo(400, h - 90, 372, h - 22); g.stroke(); g.strokeStyle = '#BCA06C'; g.lineWidth = 26; g.stroke();          // chicote suelto
    g.fillStyle = '#6E3A22'; g.strokeStyle = T; g.lineWidth = 7; g.beginPath(); g.roundRect(404, h - 30, 96, 22, 5); g.fill(); g.stroke();          // chapa
    g.strokeStyle = T; g.lineWidth = 30; g.beginPath(); g.arc(452, h - 74, 44, 0, 7); g.stroke(); g.strokeStyle = '#A5532A'; g.lineWidth = 17; g.stroke();          // argolla
    g.strokeStyle = 'rgba(60,24,10,0.6)'; g.lineWidth = 5; for (const an of [0.6, 2.2, 3.9, 5.2]) { g.beginPath(); g.arc(452, h - 74, 44, an, an + 0.5); g.stroke(); } }), 1.5, 0.94, OX + (a.argolla_x ?? -1.75), 0.3, 4);
  // el puerto chico, lejos y desenfocado: solo se mira
  const hz = NIV + 2.9; R.puerto = plano(lienzo(2048, 256, (g, w, h) => { g.filter = 'blur(7px)'; const R = (i, k) => ((i * 9301 + k * 49297 + 233) % 1000) / 1000;
    g.fillStyle = '#5E7F8C'; g.beginPath(); g.moveTo(0, h); for (let x = 0; x <= w; x += 40) g.lineTo(x, h - 46 - 30 * Math.sin(x * 0.0021 + 1) - 16 * Math.sin(x * 0.007)); g.lineTo(w, h); g.fill();          // loma
    for (let i = 0; i < 26; i++) { const x = 60 + i * 76 + 30 * R(i, 1), al = 34 + 50 * R(i, 2), an = 40 + 36 * R(i, 3); g.fillStyle = ['#D9CDB4', '#C9B8A0', '#B8C4C4', '#E3D9C6'][i % 4]; g.fillRect(x, h - 20 - al, an, al); g.fillStyle = ['#A8563C', '#8C6A58', '#6F8791'][i % 3]; g.beginPath(); g.moveTo(x - 6, h - 20 - al); g.lineTo(x + an / 2, h - 40 - al); g.lineTo(x + an + 6, h - 20 - al); g.fill(); }          // casas
    g.strokeStyle = '#E9E2D2'; g.lineWidth = 4; for (let i = 0; i < 9; i++) { const x = 180 + i * 210 + 60 * R(i, 4), al = 90 + 60 * R(i, 5); g.beginPath(); g.moveTo(x, h - 8); g.lineTo(x, h - 8 - al); g.stroke(); g.fillStyle = '#F1ECE0'; g.fillRect(x - 34, h - 22, 68, 14); }          // mástiles y cascos
    }), 36, 4.5, OX + 6, ZB - 0.6, -28); R.puerto.position.y = hz + 2.25 - 0.15; if (NOCHE) R.puerto.material.color.set('#2A3858');
  if (NOCHE) { const ad = (cv, o) => new THREE.SpriteMaterial({ map: tex(cv), transparent: true, depthTest: false, depthWrite: false, blending: THREE.AdditiveBlending, toneMapped: false, fog: false, ...o });          // farol encendido: halo, cono de luz y el canto de la piedra iluminado
    const halo = lienzo(256, 256, g => { const r = g.createRadialGradient(128, 128, 4, 128, 128, 126); r.addColorStop(0, 'rgba(255,224,130,0.95)'); r.addColorStop(0.25, 'rgba(250,200,90,0.45)'); r.addColorStop(1, 'rgba(250,200,90,0)'); g.fillStyle = r; g.fillRect(0, 0, 256, 256); });
    R.haloTex = halo; R.glow = new THREE.Sprite(ad(halo)); R.glow.position.set(FX, Y + FA * 0.82, FZ + 0.05); R.glow.scale.set(1.7, 1.7, 1); R.glow.renderOrder = 5; escena.add(R.glow);
    const cono = new THREE.Mesh(new THREE.PlaneGeometry(5.2, FA * 0.8), basico({ map: tex(lienzo(512, 512, (g, w, h) => { const r = g.createLinearGradient(0, 0, 0, h); r.addColorStop(0, 'rgba(250,205,100,0.30)'); r.addColorStop(1, 'rgba(250,205,100,0.07)'); g.fillStyle = r; g.beginPath(); g.moveTo(w * 0.47, 0); g.lineTo(w * 0.53, 0); g.lineTo(w, h); g.lineTo(0, h); g.closePath(); g.fill(); })), transparent: true, depthWrite: false, depthTest: false, blending: THREE.AdditiveBlending })); cono.position.set(FX, Y + FA * 0.4, FZ); cono.renderOrder = 2; escena.add(cono); R.cono = cono;
    const canto = new THREE.Mesh(new THREE.PlaneGeometry(5.2, 0.07), basico({ map: tex(lienzo(512, 8, (g, w, h) => { const r = g.createLinearGradient(0, 0, w, 0); r.addColorStop(0, 'rgba(250,205,100,0)'); r.addColorStop(0.5, 'rgba(255,220,130,0.9)'); r.addColorStop(1, 'rgba(250,205,100,0)'); g.fillStyle = r; g.fillRect(0, 0, w, h); })), transparent: true, depthWrite: false, depthTest: false, blending: THREE.AdditiveBlending })); canto.position.set(FX, Y + 0.0, ZF + 0.15); canto.renderOrder = 6; escena.add(canto); R.canto = canto; }
  if (a.caja_x != null) { R.cajaX = OX + a.caja_x; plano(lienzo(256, 192, (g, w, h) => { g.lineJoin = 'round'; g.fillStyle = '#39414A'; g.strokeStyle = T; g.lineWidth = 9; g.beginPath(); g.roundRect(22, 60, 212, 124, 8); g.fill(); g.stroke(); g.fillStyle = '#7A4A2C'; g.beginPath(); g.roundRect(10, 30, 236, 40, 8); g.fill(); g.stroke();          // caja de hierro con la tapa oxidada, atornillada
      g.fillStyle = 'rgba(40,20,8,0.5)'; for (const [x, y, r] of [[60, 48, 10], [150, 44, 14], [205, 55, 8]]) { g.beginPath(); g.ellipse(x, y, r * 1.6, r * 0.6, 0, 0, 7); g.fill(); } g.fillStyle = T; for (const [x, y] of [[44, 82], [212, 82], [44, 164], [212, 164]]) { g.beginPath(); g.arc(x, y, 7, 0, 7); g.fill(); } }), 0.5, 0.375, R.cajaX - 0.22, ZF + 0.14, 7); }
  R.FX = FX; R.FA = FA; return R; }

// ---------------------------------------------------------------- AGUA CON ORILLA
// Agua con orilla para el guion por acciones (prueba del 2026-12-11; dueño: «si alguien se tira al agua […] el agua salpica;
// si alguien se tira lo hace desde una superficie, no de la nada»). Física y ficha de cada acción: manual/18.
// Qué dibuja, todo dentro del mundo (no es postproducción):
//   - cielo y agua de fondo (se oscurece hacia abajo), una tapa de agua vista desde arriba y una orilla con canto (caja con borde de tinta)
//   - el agua de DELANTE: una lámina translúcida por delante de los cuerpos; lo que queda bajo la línea se ve a través del agua
//   - la línea de la superficie, que ondula sola y con cada golpe (hundimiento, chorro central y anillos que se abren)
//   - gotas (partícula `gota` del motor) en corona y en chorro; burbujas propias que suben meciéndose y revientan arriba
// Uso desde un verbo: const A = crearAgua(c, { nivel, orilla_x }); A.salpica(f, x, fuerza); A.burbujas(f, () => [x, y], n, cada).
// `nivel`: altura de la superficie medida desde el suelo de la pieza (negativa: el agua queda por debajo de la orilla).
function crearAgua(c, a = {}) {
  const m = c.m, { THREE, escena, lienzo } = m, Y = c.Y, NIV = Y + (a.nivel ?? -0.9), OX = a.orilla_x ?? 0.6, X1 = OX + 60, ZF = 0.55, ZB = -8, NX = 240, FPS = 30, ESP = a.lugar === 'espigon', NOCHE = a.hora === 'anochecer', MT = a.metro ?? 0.95, X0 = ESP ? OX - 17 : OX;          // espigón: muro de piedra visto en corte; el agua de delante también cubre la cara del muro (se mira desde dentro del agua)
  const col = { cielo: a.cielo || (NOCHE ? '#0B1226' : ESP ? '#3F9AD6' : '#2E86C1'), arriba: a.agua_arriba || (NOCHE ? '#103A40' : ESP ? '#2A8A80' : '#1F6FA8'), medio: a.agua_medio || (NOCHE ? '#061E1D' : ESP ? '#0C3836' : '#0B2A4A'), fondo: a.agua_fondo || (ESP ? '#010706' : '#06121F'), tierra: a.tierra || (ESP ? '#7E8587' : '#7A5A3C'), tinta: m.C.linea };
  const basico = (o) => new THREE.MeshBasicMaterial({ toneMapped: false, fog: false, ...o });
  const tex = cv => { const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t; };
  // cielo
  const cielo0 = new THREE.Mesh(new THREE.PlaneGeometry(900, 900), basico({ color: col.cielo, depthWrite: false })); cielo0.position.set(0, Y, ZB - 2); cielo0.renderOrder = -30; escena.add(cielo0);
  const cvC = lienzo(2048, 1024, (g, w, h) => { if (NOCHE) { const gn = g.createLinearGradient(0, 0, 0, h); gn.addColorStop(0, '#050816'); gn.addColorStop(0.6, '#0B1226'); gn.addColorStop(1, '#1B2C52'); g.fillStyle = gn; g.fillRect(0, 0, w, h); for (let i = 0; i < 90; i++) { const x = (i * 7919) % w, y = (i * 3571) % (h * 0.86), r = 1.2 + (i % 4) * 0.7; g.fillStyle = `rgba(243,233,210,${0.35 + (i % 5) * 0.13})`; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); } return; }          // anochecer: azul muy oscuro con las primeras estrellas
    const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#1C5F9A'); gr.addColorStop(0.55, col.cielo); gr.addColorStop(1, '#7FC0E6'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
    g.fillStyle = 'rgba(243,233,210,0.92)'; g.beginPath(); g.arc(w * 0.61, h * 0.66, 44, 0, 7); if (!ESP) g.fill();          // sol plano
    const nube = (x, y, k) => { g.fillStyle = 'rgba(243,233,210,0.86)'; g.beginPath(); for (const [dx, dy, r] of [[0, 0, 40], [48, -18, 52], [104, -4, 44], [150, 8, 30], [60, 16, 46]]) { g.moveTo(x + dx * k + r * k, y + dy * k); g.arc(x + dx * k, y + dy * k, r * k, 0, 7); } g.fill(); g.fillRect(x - 30 * k, y + 20 * k, 200 * k, 26 * k); g.clearRect(x - 60 * k, y + 44 * k, 280 * k, 40 * k); };
    g.save(); if (!ESP) { nube(w * 0.50, h * 0.80, 0.8); nube(w * 0.585, h * 0.70, 0.5); nube(w * 0.40, h * 0.72, 0.6); } g.restore();
    const gr2 = g.createLinearGradient(0, 0, 0, h); gr2.addColorStop(0, '#1C5F9A'); gr2.addColorStop(0.55, col.cielo); gr2.addColorStop(1, '#7FC0E6'); g.globalCompositeOperation = 'destination-over'; g.fillStyle = gr2; g.fillRect(0, 0, w, h); });
  const cielo = new THREE.Mesh(new THREE.PlaneGeometry(56, 14), basico({ map: tex(cvC), depthWrite: false })); cielo.position.set(OX + 2, NIV + 7 + 2.6, ZB - 1); cielo.renderOrder = -29; escena.add(cielo);
  // orilla lejana: una franja de tierra en el horizonte, para que el agua tenga dónde acabar
  const lejos = new THREE.Mesh(new THREE.PlaneGeometry(160, 0.7), basico({ color: NOCHE ? '#0C2630' : ESP ? '#1E6E74' : '#184E7C', depthWrite: false })); lejos.position.set(OX + 40, NIV + 2.6 + 0.3, ZB - 0.5); lejos.renderOrder = -28; escena.add(lejos);
  // agua de fondo: degradado por profundidad con haces de luz que entran desde la superficie
  const HONDO = 60, cvB = lienzo(256, 1024, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, col.arriba); gr.addColorStop(0.1, col.medio); gr.addColorStop(0.3, col.fondo); gr.addColorStop(1, col.fondo); g.fillStyle = gr; g.fillRect(0, 0, w, h);
    for (const [x0, an] of [[20, 26], [92, 14], [150, 34], [222, 18]]) { const l = g.createLinearGradient(0, 0, 0, h * 0.16); l.addColorStop(0, 'rgba(160,215,245,0.20)'); l.addColorStop(1, 'rgba(160,215,245,0)'); g.fillStyle = l; g.beginPath(); g.moveTo(x0, 0); g.lineTo(x0 + an, 0); g.lineTo(x0 + an - 60, h * 0.16); g.lineTo(x0 - 60, h * 0.16); g.closePath(); g.fill(); } });
  const tB = tex(cvB); tB.wrapS = THREE.RepeatWrapping; tB.repeat.set(6, 1);
  const fondo = new THREE.Mesh(new THREE.PlaneGeometry(160, HONDO), basico({ map: tB, depthWrite: false })); fondo.position.set(OX + 40, NIV - HONDO / 2, ZB); fondo.renderOrder = -28; escena.add(fondo);
  // tapa del agua (la superficie vista desde arriba, de la línea de delante a la del fondo)
  const tapa = new THREE.Mesh(new THREE.PlaneGeometry(160, ZF - ZB), basico({ color: col.arriba, transparent: true, opacity: 0.92, side: THREE.DoubleSide, depthWrite: false })); tapa.rotation.x = -Math.PI / 2; tapa.position.set(OX + 40, NIV - 0.02, (ZF + ZB) / 2); tapa.renderOrder = -27; escena.add(tapa);
  // orilla: bloque con canto, de la izquierda hasta OX; la cara de arriba es el suelo donde pisan
  const orilla = m.caja(40, 30, ZF - ZB + 0.1, col.tierra, 0.07); orilla.position.set(OX - 20, Y - 15, (ZF + ZB) / 2 + 0.05); escena.add(orilla);
  orilla.traverse(o => { if (o.isMesh) { o.castShadow = false; if (o.material.isMeshLambertMaterial) o.material = basico({ color: col.tierra }); } });
  if (a.flejes) for (let y = a.flejes / 2; y < (a.alto_muro ?? 12); y += a.flejes) for (const [al, gr, co, dy] of [[0.5, 0.05, col.tinta, -0.04], [0.42, 0.08, '#7A4A33', 0], [0.1, 0.1, '#B9855F', 0.04]]) {          // el cincho dobla por el canto, que es lo que alumbra el farol
    const b = new THREE.Mesh(new THREE.BoxGeometry(gr, al, ZF - ZB + 0.12), basico({ color: co })); b.position.set(OX + gr / 2, Y - y + dy - al / 2, (ZF + ZB) / 2 + 0.05); escena.add(b); }
  // cara de delante de la orilla, dibujada: pasto arriba, capas de tierra, piedras y raíces en tinta; el canto que da al agua queda marcado
  const AN = 16, AL = a.alto_muro ?? 12, cvO = lienzo(2048, Math.round(128 * AL), (g, w, h) => { const u = w / AN; if (ESP) { pintaEspigon(g, w, h, u, -(a.nivel ?? -0.9), MT, col, { mpr: a.metros_por_raya ?? 1, desde: a.escala_desde ?? 0, oculta: !!a.escala_brilla }); if (a.flejes) pintaFlejes(g, w, h, u, a.flejes, col.tinta); return; } g.fillStyle = col.tierra; g.fillRect(0, 0, w, h);
    for (const [y0, c2] of [[0.9, '#6B4E33'], [2.4, '#5C422B'], [4.6, '#4C3724'], [7.5, '#3B2B1D']]) { g.fillStyle = c2; g.beginPath(); g.moveTo(0, y0 * u); for (let x = 0; x <= w; x += 64) g.lineTo(x, y0 * u + Math.sin(x * 0.011 + y0 * 3) * 14 + Math.sin(x * 0.031 + y0) * 6); g.lineTo(w, h); g.lineTo(0, h); g.closePath(); g.fill(); }
    g.strokeStyle = 'rgba(243,233,210,0.5)'; g.lineWidth = 5; g.lineCap = 'round';
    for (let i = 0; i < 46; i++) { const x = (i * 397 % 2048), y = (0.5 + (i * 211 % 1000) / 1000 * 9) * u, r = 10 + (i * 73 % 30); g.beginPath(); g.ellipse(x, y, r * 1.4, r, (i % 5) * 0.3, 0, 7); g.stroke(); }          // piedras
    g.strokeStyle = 'rgba(243,233,210,0.38)'; g.lineWidth = 4; for (let i = 0; i < 14; i++) { let x = (i * 151 + 60) % 2048, y = 0.38 * u; g.beginPath(); g.moveTo(x, y); for (let k = 0; k < 5; k++) { x += ((i * 7 + k * 13) % 40) - 20; y += 22 + (k * 9 + i) % 16; g.lineTo(x, y); } g.stroke(); }          // raíces
    g.fillStyle = '#2F6B4F'; g.beginPath(); g.moveTo(0, 0); g.lineTo(w, 0); g.lineTo(w, 0.3 * u); for (let x = w; x >= 0; x -= 26) g.lineTo(x, (0.3 + ((x * 37) % 23) / 110) * u); g.closePath(); g.fill();          // pasto que cuelga
    g.strokeStyle = col.tinta; g.lineWidth = 9; g.beginPath(); g.moveTo(0, 5); g.lineTo(w - 5, 5); g.lineTo(w - 5, h); g.stroke(); });
  const cara = new THREE.Mesh(new THREE.PlaneGeometry(AN, AL), basico({ map: tex(cvO) })); cara.position.set(OX - AN / 2, Y - AL / 2, ZF + 0.12); cara.renderOrder = 1; escena.add(cara);
  if (a.escala_brilla) {          // la regla con brillo propio: por encima de la oscuridad, para que la profundidad se lea aunque el farol no la alcance (valor: opacidad)
    const cvE = lienzo(512, Math.round(128 * AL), (g, w, h) => { const u = h / AL, yA = -(a.nivel ?? -0.9) * u, FIN = Math.min(h, (a.escala_hasta ?? AL) * u), ex = w - 0.42 * u, mp = a.metros_por_raya ?? 1, d0 = a.escala_desde ?? 0; g.strokeStyle = g.fillStyle = '#F2D98A'; g.font = `bold ${Math.round(0.38 * u)}px Arial, Helvetica, sans-serif`; g.textAlign = 'right'; g.textBaseline = 'middle'; g.lineWidth = 7; g.beginPath(); g.moveTo(ex, 0); g.lineTo(ex, FIN); g.stroke();
      for (let k = 0; yA + k * MT * u / 2 < FIN; k++) { const y = yA + k * MT * u / 2, en = k % 2 === 0; if (y < 0) continue; g.lineWidth = en ? 10 : 5; g.beginPath(); g.moveTo(ex, y); g.lineTo(ex - (en ? 0.34 : 0.18) * u, y); g.stroke(); if (en) g.fillText(String(d0 + (k / 2) * mp).replace(/(\d)(?=(\d{3})+$)/g, '$1 '), ex - 0.44 * u, y + 2); } });
    const pE = new THREE.Mesh(new THREE.PlaneGeometry(4, AL), basico({ map: tex(cvE), transparent: true, depthTest: false, depthWrite: false, opacity: a.escala_brilla })); pE.position.set(OX - 2, Y - AL / 2, ZF + 0.13); pE.renderOrder = 32; escena.add(pE); }
  if (a.fosa_x != null) {          // fosa: una segunda pared enfrente, sin escala (la regla va en una sola), para que el agua quede entre dos muros
    const cv2 = lienzo(1024, Math.round(128 * AL), (g, w, h) => { g.fillStyle = col.tierra; g.fillRect(0, 0, w, h); g.strokeStyle = col.tinta; g.globalAlpha = 0.35; g.lineWidth = 4; for (let y = 0, i = 0; y < h; y += 96, i++) { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); for (let x = (i % 2) * 110 + 60; x < w; x += 220) { g.beginPath(); g.moveTo(x, y); g.lineTo(x, y + 96); g.stroke(); } }
      g.globalAlpha = 1; g.lineWidth = 9; g.beginPath(); g.moveTo(5, 0); for (let y = 0; y <= h; y += 64) g.lineTo(5 + ((y * 37) % 29) * 0.9, y); g.stroke(); });
    const p2 = new THREE.Mesh(new THREE.PlaneGeometry(8, AL), basico({ map: tex(cv2) })); p2.position.set(a.fosa_x + 4, Y - AL / 2, ZF + 0.12); p2.renderOrder = 1; escena.add(p2); } if (NOCHE) { cara.material.color.set('#7C86A0'); orilla.traverse(o => { if (o.isMesh && o.material.color) o.material.color.set('#4A505C'); }); }
  // la cara de arriba: pasto, con matas en tinta que se asoman sobre el canto
  const arriba = new THREE.Mesh(new THREE.PlaneGeometry(40, ZF - ZB), basico({ color: NOCHE ? '#5A606C' : ESP ? '#A3A9A8' : '#3A7D5C' })); arriba.rotation.x = -Math.PI / 2; arriba.position.set(OX - 20, Y + 0.012, (ZF + ZB) / 2 + 0.1); escena.add(arriba);
  const cvM = lienzo(1024, 64, (g, w, h) => { g.strokeStyle = col.tinta; g.lineWidth = 4; g.lineCap = 'round'; for (let i = 0; i < 40; i++) { const x = 12 + i * 25 + (i * 17 % 9), al = 14 + (i * 29 % 30); for (const d of [-7, 0, 8]) { g.beginPath(); g.moveTo(x, h); g.quadraticCurveTo(x + d * 0.4, h - al * 0.6, x + d, h - al); g.stroke(); } } });
  const matas = new THREE.Mesh(new THREE.PlaneGeometry(8, 0.5), basico({ map: tex(cvM), transparent: true, depthWrite: false })); matas.position.set(OX - 4, Y + 0.25, ZF + 0.13); matas.renderOrder = 2; if (!ESP) escena.add(matas);
  // agua de delante: tira cuyo borde de arriba sigue la ola; alfa que crece con la profundidad
  const cvF = lienzo(8, 2048, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); if (a.tinte) { for (const [d, c2] of a.tinte) gr.addColorStop(Math.min(1, d / 40), c2); g.fillStyle = gr; g.fillRect(0, 0, w, h); return; } if (ESP) { const t = d => Math.min(1, d * MT / 40);          // verde que se vuelve negro: a 3 m todavía se lee, a 4 m ya no
      for (const [d, c2] of [[0, 'rgba(47,143,134,0.26)'], [1, 'rgba(22,92,86,0.44)'], [2, 'rgba(9,50,48,0.64)'], [3, 'rgba(4,28,27,0.72)'], [3.7, 'rgba(1,8,8,0.965)'], [4.5, 'rgba(0,5,5,0.985)'], [40, 'rgba(0,4,4,0.99)']]) gr.addColorStop(t(d), c2); g.fillStyle = gr; g.fillRect(0, 0, w, h); return; } gr.addColorStop(0, 'rgba(46,134,193,0.34)'); gr.addColorStop(0.12, 'rgba(20,74,122,0.52)'); gr.addColorStop(0.45, 'rgba(8,26,46,0.80)'); gr.addColorStop(1, 'rgba(6,18,31,0.93)'); g.fillStyle = gr; g.fillRect(0, 0, w, h); });
  const PROF = 40, gF = new THREE.BufferGeometry(), pos = new Float32Array((NX + 1) * 2 * 3), uv = new Float32Array((NX + 1) * 2 * 2), idx = [];
  for (let i = 0; i <= NX; i++) { const x = X0 + (X1 - X0) * i / NX; pos.set([x, NIV, ZF, x, NIV - PROF, ZF], i * 6); uv.set([i / NX, 1, i / NX, 0], i * 4); if (i < NX) { const k = i * 2; idx.push(k, k + 1, k + 2, k + 1, k + 3, k + 2); } }
  gF.setAttribute('position', new THREE.BufferAttribute(pos, 3)); gF.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); gF.setIndex(idx);
  const frente = new THREE.Mesh(gF, basico({ map: tex(cvF), transparent: true, depthWrite: false, depthTest: false, side: THREE.DoubleSide })); frente.renderOrder = 20; frente.frustumCulled = false; escena.add(frente);
  // línea de la superficie (tinta clara), misma ola
  const gL = new THREE.BufferGeometry(), posL = new Float32Array((NX + 1) * 2 * 3); gL.setAttribute('position', new THREE.BufferAttribute(posL, 3)); gL.setIndex(idx);
  const linea = new THREE.Mesh(gL, basico({ color: col.tinta, transparent: true, opacity: 0.95, depthTest: false, side: THREE.DoubleSide })); linea.renderOrder = 21; linea.frustumCulled = false; escena.add(linea);
  // la ola: fondo suave + lo que dejó cada golpe (hundimiento ≈ 4 f, chorro central ≈ 9 f después, anillos que viajan a 2,2 u/s y se apagan)
  const esp = ESP ? objetosEspigon(c, { OX, Y, NIV, ZB, ZF, basico, tex, col, a, NOCHE }) : null;
  const golpes = [];
  const ola = (x, f) => { const t = f / FPS; let y = 0.03 * Math.sin(1.7 * x - 2.1 * t) + 0.018 * Math.sin(3.3 * x + 1.5 * t + 1);
    for (const G of golpes) { const s = (f - G.f) / FPS; if (s < 0 || s > 4) continue; const d = Math.abs(x - G.x), an = 0.2 + 0.12 * G.k;
      y += G.k * 0.16 * Math.exp(-(((d - 2.2 * s) / 0.5) ** 2)) * Math.exp(-s / 1.1) * Math.cos(8 * (d - 2.2 * s));
      y -= G.k * 0.26 * Math.exp(-((d / an) ** 2)) * Math.exp(-s / 0.1);
      if (s > 0.1 && s < 0.55) y += G.k * 0.3 * Math.exp(-((d / (an * 0.6)) ** 2)) * Math.sin(Math.PI * (s - 0.1) / 0.45); }
    return !ESP && x < OX + 0.25 ? y * Math.max(0, (x - OX) / 0.25) : y; };          // contra la orilla la ola se queda quieta
  const nivelEn = (x, f) => NIV + ola(x, f);
  // burbujas propias: aro claro que sube meciéndose y revienta al llegar arriba
  const tBur = tex(lienzo(64, 64, g => { g.fillStyle = 'rgba(190,225,245,0.16)'; g.beginPath(); g.arc(32, 32, 25, 0, 7); g.fill(); g.strokeStyle = col.tinta; g.lineWidth = 5; g.stroke(); g.lineWidth = 4; g.beginPath(); g.arc(32, 32, 16, 3.5, 4.6); g.stroke(); }));
  const burb = [], cola = [];          // cola: [fotograma, fn] de lo que nace más tarde
  const nace = (x, y, r) => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: tBur, transparent: true, depthTest: false, toneMapped: false, fog: false })); s.renderOrder = 22; s.scale.set(r, r, 1); s.position.set(x, y, ZF + 0.05); escena.add(s); burb.push({ s, vy: 1.1 + 2.4 * r + m.ra(0, 0.5), ph: m.ra(0, 6.28), r }); };
  const A = { nivel: NIV, nivelRel: a.nivel ?? -0.9, orilla_x: OX, golpes, nivelEn, esp, ZF, MT,
    // salpicadura en (x) al fotograma f; k = fuerza (0,35 un lápiz; 1 un clavado limpio; 2 una bomba). ancho: medio ancho de lo que entra
    salpica(f, x, k = 1, ancho = 0.1) { golpes.push({ f, x, k }); for (let g = f + 2; g < f + 30; g++) m.rastro('onda', g);          // los anillos que se abren en la superficie (A5: reacción del mundo)
      const n = Math.round(5 + 9 * k), V = m.V;
      cola.push([f, () => { for (let i = 0; i < n; i++) { const u = n === 1 ? 0 : i / (n - 1) * 2 - 1, lado = u < 0 ? -1 : 1, ab = 0.35 + 0.65 * Math.abs(u);          // corona: las de fuera salen más tendidas
        m.soltar('gota', V(x + u * (ancho + 0.08), NIV + 0.05, ZF + 0.1), V(lado * (0.5 + 1.7 * ab) * (0.6 + 0.5 * k), (3.6 - 1.5 * ab) * (0.75 + 0.35 * k), 0), 0.12, 1); } }]);
      cola.push([f + 5, () => { for (let i = 0; i < Math.round(1 + 2 * k); i++) m.soltar('gota', V(x, NIV + 0.1, ZF + 0.1), V(m.ra(-0.15, 0.15), (4.2 + 1.3 * i) * (0.7 + 0.3 * k), 0), 0.05, 1); }]);          // chorro central, un momento después
      const nb = Math.round(4 + 8 * k); for (let i = 0; i < nb; i++) cola.push([f + 1 + Math.round(i * 22 / nb), () => nace(x + m.ra(-1, 1) * (ancho + 0.12), NIV - m.ra(0.25, 0.5 + 0.9 * k), m.ra(0.07, 0.11 + 0.07 * k))]);
      c.marcas.push({ nombre: 'salpicadura', f0: f, f1: f + 30, k }); },          // la marca trae la fuerza: de ahí sale el tamaño del chapuzón (herramientas/sonidos_de_accion.py)
    // hilo de burbujas que sale de un punto que se mueve bajo el agua (un cuerpo, un lápiz)
    burbujas(f0, f1, donde, cada = 5, r = 0.07) { for (let f = f0; f <= f1; f += cada) cola.push([f, () => { const p = donde(f); if (p && p[1] < NIV - 0.15) nace(p[0] + m.ra(-0.05, 0.05), p[1] + 0.1, r * m.ra(0.7, 1.3)); }]); },
    paso(f) {
      for (const q of cola) if (q[0] === f) q[1]();
      for (let i = 0; i <= NX; i++) { const x = X0 + (X1 - X0) * i / NX, y = nivelEn(x, f); pos[i * 6 + 1] = y; posL[i * 6] = x; posL[i * 6 + 1] = y + 0.03; posL[i * 6 + 2] = ZF + 0.01; posL[i * 6 + 3] = x; posL[i * 6 + 4] = y - 0.03; posL[i * 6 + 5] = ZF + 0.01; }
      gF.attributes.position.needsUpdate = true; gL.attributes.position.needsUpdate = true;
      for (let i = burb.length - 1; i >= 0; i--) { const b = burb[i], p = b.s.position; p.y += b.vy / FPS; p.x += Math.sin(f * 0.35 + b.ph) * 0.012;
        if (p.y >= nivelEn(p.x, f) - b.r * 0.4) { escena.remove(b.s); b.s.material.dispose(); burb.splice(i, 1); golpes.push({ f, x: p.x, k: 0.05 }); } } } };
  c.CADA.push(f => A.paso(f));
  c.marcas.push({ nombre: 'orilla_y_agua', f0: 0, f1: c.N });
  return A;
}

// ---------------------------------------------------------------- TOMAS: una toma = función que devuelve acciones (las expande el compilador, antes de validar)
// AGREGAR UNA TOMA = una entrada aquí: { pide, opc, expande: a => [acciones con sus anclas en texto] }. Puede devolver otras tomas. `mas(ancla, n)` corre un ancla.
const mas = (an, n) => { const [b, par] = String(an).split('|'), m = /^(.*?)([+-]\d+)?$/.exec(b), t = (m[2] ? parseInt(m[2], 10) : 0) + n; return m[1] + (t ? (t > 0 ? '+' : '') + t : '') + (par ? '|par' : ''); };
const BAJANDO = { tin: 'POS-espera-1-aire', tan: 'POS-espera-2-aire' }, CARAS = ['concentrado', 'curiosidad', 'eureka', 'sorpresa', 'sorpresa_suave', 'suspenso', 'calma'];
export const TOMAS = {
  // «descenso»: coloca a los que bajan y enciende el descenso de la pieza (una vez). Las paradas las pone la toma `parada`.
  descenso: { opc: ['quienes', 'lugares', 'burbujas', 'color_claro', 'color_hondo', 'hunde'],
    expande: a => { const qs = a.quienes || ['tan', 'tin'], L = a.lugares || { tan: [-0.4, -0.5], tin: [-2.35, -1.2] }, { toma, quienes, lugares, id, nota, ...resto } = a;
      return [...qs.map(q => ({ verbo: 'colocar', quien: q, x: L[q][0], z: L[q][1], cara: 'curiosidad' })), { verbo: 'descender', quienes: qs, ...resto }]; } },
  // «parada»: se frena a `metros`, cada uno reacciona con su pose del banco (la cara sale de la ficha de la pose) y, salvo `sigue: false`, vuelve a la pose de bajar.
  parada: { pide: ['en', 'metros', 'reaccion'], opc: ['quieto', 'hasta', 'sigue', 'bajando'],
    expande: (a, x) => { const quieto = a.quieto ?? 60, fin = a.hasta || mas(a.en, quieto);
      return [{ verbo: 'profundidad', en: a.en, metros: a.metros, ...(a.hasta ? { hasta: a.hasta } : { quieto }) },
        ...Object.entries(a.reaccion).flatMap(([q, pose], i) => { const cara = x && x.cara(pose); return [
          { verbo: 'pose', quien: q, en: mas(a.en, 4 + 6 * i), pose, transicion: 10 }, ...(CARAS.includes(cara) ? [{ verbo: 'cara', quien: q, en: mas(a.en, 6 * i), cara }] : []),
          ...(a.sigue === false ? [] : [{ verbo: 'pose', quien: q, en: mas(fin, 14 + 6 * i), pose: (a.bajando || BAJANDO)[q] || 'POS-espera-1-aire', transicion: 12 }])]; })]; } },
  // «entra X y lo reciben»: X no se ve hasta que entra flotando desde donde se lo colocó; cada uno de `reciben` ([quien, lugar, pose]) se acomoda escalonado.
  entra: { pide: ['quien', 'a'], opc: ['en', 'dura', 'pose_al_salir', 'pose_al_llegar', 'reciben'],
    expande: a => { const en = a.en || 'escena-6', dura = a.dura ?? 32;
      return [{ verbo: 'ausente', quien: a.quien, desde: 'pieza', hasta: mas(en, dura + 4) },
        { verbo: 'mover', ...(a.id ? { id: a.id } : {}), quien: a.quien, en, a: a.a, dura, pose_al_salir: a.pose_al_salir || 'flota', pose_al_llegar: a.pose_al_llegar || 'guardia' },
        ...(a.reciben || []).flatMap(([q, lugar, pose], i) => [{ verbo: 'mover', quien: q, en: mas(en, 12 + 2 * i), a: lugar }, { verbo: 'pose', quien: q, en: mas(en, 20 + 2 * i), pose: typeof pose === 'object' && !pose.base ? pose.pose : pose, ...(pose && pose.espera ? { espera: pose.espera } : {}) }])]; } },
};

// ---------------------------------------------------------------- lo que nadie escribió (PIEZA.omisiones: false lo apaga)
// Transiciones: cada pose escrita con `ps` llega en su fotograma; antes se sostiene la pose anterior EN EL TIEMPO hasta que empieza la transición.
function transiciones(c) { for (const q in c.G) { const t = c.G[q].pose, d = new Map(c.trans.filter(x => x[0] === q).map(x => [x[1], x[2]])), o = t.map((k, i) => [k, i]).sort((x, y) => x[0][0] - y[0][0] || x[1] - y[1]).map(x => x[0]), out = [];
  for (const k of o) { const p = out.at(-1), n = d.get(k); if (n != null && p && k[0] - n > p[0]) out.push([k[0] - n, p[1]]); out.push(k); } t.length = 0; t.push(...out.filter((k, i) => !(out[i + 1] && out[i + 1][0] === k[0]))); } }          // dos poses en el mismo fotograma: queda la última (la de colocar y la del guion en f0 daban un salto en f1)
// Achatarse: las poses que caen en el intervalo pasan a su versión aplastada (`apl`), con 10 fotogramas de entrada y de salida.
function achatar(c) { for (const a of c.achatados) { const t = c.G[a.q].pose; t.sort((x, y) => x[0] - y[0]); const memo = new Map(), ap = z => { if (!memo.has(z)) { const n = { ...z, apl: a.apl }; memo.set(z, n); if (c.modoEspera.has(z)) c.modoEspera.set(n, c.modoEspera.get(z)); } return memo.get(z); }, en = f => t.filter(k => k[0] <= f).at(-1)[1];
  const p0 = en(a.f0), p1 = en(a.f1 - 10); for (const k of t) if (k[0] > a.f0 && k[0] < a.f1) k[1] = ap(k[1]);
  t.push([a.f0, p0], [a.f0 + 10, ap(p0), 'io'], [a.f1 - 10, ap(p1)], [a.f1, p1, 'io']); t.sort((x, y) => x[0] - y[0]); } }
// Espera viva: donde alguien sostiene la misma pose 36 fotogramas o más (1,2 s) y está en escena, alterna con la pose de al lado cada `espera_cada` (22).
function esperaPorOmision(c, PIEZA) { const per = PIEZA.espera_cada ?? 22;
  for (const q in c.G) { if (c.fuera.has(q)) continue; const t = c.G[q].pose.map((k, i) => [k, i]).sort((x, y) => x[0][0] - y[0][0] || x[1] - y[1]).map(x => x[0]), nuevas = [];
    for (let i = 0; i < t.length; i++) { const a = t[i], f1 = i + 1 < t.length ? t[i + 1][0] : PIEZA.N, z = a[1], modo = c.modoEspera.get(z);
      if ((i + 1 < t.length && t[i + 1][1] !== z) || f1 - a[0] < 36 || modo === 'no' || !z.aB || c.ausencias.some(s => s[0] === q && s[1] <= a[0] && s[2] >= f1)) continue;
      const b = variante(z, modo); for (let f = a[0] + per, n = 1; f <= f1 - 8; f += per, n++) nuevas.push([f, n % 2 ? b : z, 'io']); }
    c.G[q].pose.push(...nuevas); } }
// Cámara: la escena sin `camara` lleva un plano fijo que contiene a los presentes (los que no están ausentes toda la escena), por donde pasan en ella:
// centro en el medio de la caja, sujeto al mayor % que deja 1,6 unidades de aire a cada lado y 1,2 arriba y abajo, con tope de 50 %. No mira las láminas.
function camaraPorOmision(c, PIEZA) {
  for (const e of PIEZA.escenas) { if (c.conCamara.has(e.id)) continue; let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9;
    for (const q in c.G) { if (!c.G[q].pos.length || c.fuera.has(q) || c.ausencias.some(s => s[0] === q && s[1] <= e.f0 && s[2] >= e.f1)) continue; const t = [...c.G[q].pos].sort((x, y) => x[0] - y[0]);
      const antes = t.filter(k => k[0] <= e.f0).at(-1), ks = [...(antes ? [antes] : []), ...t.filter(k => k[0] > e.f0 && k[0] < e.f1)];
      for (const k of ks) { x0 = Math.min(x0, k[1][0]); x1 = Math.max(x1, k[1][0]); y0 = Math.min(y0, k[1][1] - c.Y); y1 = Math.max(y1, k[1][1] - c.Y + (c.alto[q] || 2.3)); } }
    if (x0 > x1) continue; const pct = e.sujeto_pct || Math.min(50, Math.floor(171.4 / ((x1 - x0) / 2 + 1.6)), Math.floor(230 / (y1 - y0 + 1.2))), cam = camC(c, +((x0 + x1) / 2).toFixed(2), +((y0 + y1) / 2).toFixed(2), pct, e.sube_px || 0);
    c.B.plano(e.f0, [e.f0, cam], [e.f1, cam]); } }

// ---------------------------------------------------------------- el intérprete: de la pieza resuelta al guion que escena.html espera
// PIEZA (la escribe el compilador): { id, N, suelo_y, espacio, elenco, imagenes: {nombre: ruta}, poses: {nombre: {base, …cambios}}, caras,
//   escenas: [{ id, f0, f1, sube_px, acciones: [{ verbo, id?, …campos con los fotogramas ya en número o {ref, campo, mas, par} }] }] }
export async function interpretar(m, PIEZA, { banco2, cargarBanco, cargarImagen, MEDIDAS2 }) {
  const B = PIEZA.elenco ? banco2(m, PIEZA.elenco) : banco2(m), { G, Z2, lugar, ultimo } = B;
  B.banco(await cargarBanco());
  const c = { m, B, G, Z2, lugar, ultimo, MEDIDAS2, Y: PIEZA.suelo_y ?? 0, escala: {}, alto: {}, img: {}, LAM: [], HOOK: [], res: {}, subePx: 0, poses: {}, modoEspera: new Map(), ausencias: [], conCamara: new Set(), escena: null, N: PIEZA.N, paradas: [], alCerrar: [], lapizEnMano: null, perezoso: PIEZA.omisiones !== false, trans: [], achatados: [], marcas: [], luz: null, fuera: new Set(), CADA: [], agua: null };
  await Promise.all(Object.entries(PIEZA.imagenes || {}).map(async ([n, ruta]) => { c.img[n] = await cargarImagen(ruta).catch(() => { console.error('GUION: no carga la imagen ' + ruta); return null; }); }));
  B.permitirTraje(PIEZA.traje_autorizado);
  if (PIEZA.espacio || PIEZA.fondo_negro) B.espacio(!!(PIEZA.espacio && PIEZA.traje_autorizado));          // fondo_negro: solo el telón; espacio (telón + contorno) pide traje_autorizado
  c.Z = id => { if (id && typeof id === 'object') { const { base, ...cambios } = id; return base ? { ...c.Z(base), ...cambios } : id; } const z = c.poses[id] || Z2[id]; if (!z) throw new Error('GUION POR ACCIONES: no existe la pose «' + id + '»'); return z; };
  c.F = v => { if (typeof v === 'number') return v; const r = c.res[v.ref]; if (!r || r[v.campo] == null) throw new Error(`GUION POR ACCIONES: la acción «${v.ref}» no dio «${v.campo}»`); const f = r[v.campo] + (v.mas || 0); return v.par ? f + (f % 2) : f; };
  // punto: [x, y] o [x, y, z] con la y medida desde el suelo; o {de: 'quien', dx, dy} relativo a donde está ese personaje ahora. Sin z, conserva la de `q`.
  c.P = (q, p) => Array.isArray(p) ? [p[0], c.Y + p[1], p[2] ?? lugar[q][2]] : [lugar[p.de][0] + (p.dx || 0), lugar[p.de][1] + (p.dy || 0), p.z ?? lugar[q][2]];
  for (const [n, p] of Object.entries(PIEZA.poses || {})) c.poses[n] = c.Z(p);
  for (const e of PIEZA.escenas) { c.subePx = e.sube_px || 0; c.escena = e.id;
    for (const a of e.acciones) { const v = VERBOS[a.verbo]; if (!v) throw new Error(`GUION POR ACCIONES: verbo desconocido «${a.verbo}» (escena ${e.id})`); const antes = ['agua', 'fondo', 'oscuridad'].includes(a.verbo) ? new Set(c.m.escena.children) : null, r = v.hace(c, a); if (antes) (c.mundo = c.mundo || []).push(...c.m.escena.children.filter(o => !antes.has(o)));          // lo que la hoja del cuaderno se lleva al doblarse
      if (a.id) c.res[a.id] = r || {}; } }
  for (const fn of c.alCerrar) fn();
  if (c.perezoso) transiciones(c); achatar(c);
  if (c.marcas.length || c.luz) c.HOOK.push([PIEZA.N - 1, () => { const M = window.MEDIDAS = window.MEDIDAS || {}; M.marcas = c.marcas.sort((x, y) => x.f0 - y.f0); if (c.luz) M.luz_propia = c.luz; }]);
  if (PIEZA.omisiones !== false) { camaraPorOmision(c, PIEZA); esperaPorOmision(c, PIEZA); }
  for (const l of c.LAM.sort((x, y) => x.capa - y.capa)) B.lamina({ nombre: l.nombre, imagen: l.imagen, tipo: l.o.tipo || 'dibujado', z: l.o.z ?? -2.4, mascara: l.o.mascara ?? 0.6, pos: f => { const k = kf(l.claves, f, l.o.lin) || l.claves[0]; return [k[1], k[2]]; }, tam: f => { const k = kf(l.claves, f, l.o.lin); return k ? k[3] : 0; } });
  for (const q in G) { G[q].cara.sort((x, y) => x[0] - y[0]); G[q].mira.sort((x, y) => x[0] - y[0]); }
  for (const q in G) G[q].pose.sort((x, y) => x[0] - y[0]);          // estable: lo que agregan el descenso y las omisiones entra en su sitio
  for (const q in G) for (const t of Object.values(G[q])) if (Array.isArray(t) && t.length > 1 && Array.isArray(t[0])) { const n = t.filter((k, i) => !(t[i + 1] && t[i + 1][0] === k[0] && i + 1 < t.length)); if (n.length < t.length) { t.length = 0; t.push(...n); } }          // dos claves en el mismo fotograma: queda la última (la de colocar y la del guion en f0 daban un salto en f1)
  const GU = B.cerrar(PIEZA.N, PIEZA.caras || []), cc = GU.cadaCuadro;
  if (c.HOOK.length || c.CADA.length) { c.HOOK.sort((x, y) => x[0] - y[0]); GU.cadaCuadro = (S_, dS, f) => { cc(S_, dS, f); for (const h of c.HOOK) if (h[0] === f) h[1](); for (const fn of c.CADA) fn(f); }; }
  return GU;
}
