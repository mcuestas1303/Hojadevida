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
  firma_entrada: { opc: ['atrapa', 'recibe', 'lapiz_hasta'], anclas: ['lapiz_hasta'], quienes: ['atrapa', 'recibe'],          // Tin & Tan: el lápiz bumerán vuelve, uno lo atrapa y se lo pasa al otro (canales/…/FIRMA_LAPIZ_BUMERAN.md). Fotogramas 0 a 32, fijos.
    hace: (c, a) => { const { B, G, Z2, ultimo } = c, t = a.atrapa || 'tan', r = a.recibe || 'tin';
      B.papel({ op: f => f < 6 ? 1 : 0 });
      B.papel({ z: -1.9, op: f => f >= 6 && f < 18 ? 1 : 0, mueve: f => [0, mez(3.8, -1.8, (f - 6) / 11) - 450] });
      B.lapizSuelto({ f0: 6, f1: 16, de: { ancla: t, r: [2.3, 2.8] }, bez: [{ ancla: t, r: [1.7, 3.0] }, { ancla: t, r: [0.5, 2.4] }], a: t, tam: [1.7, 1.0], vueltas: -1 });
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
  mirar: { pide: ['quien', 'en', 'hacia'], opc: ['pose'], anclas: ['en'], quienes: ['quien'], poses: ['pose'],          // hacia: 'arriba' | 'abajo' (inclina la cabeza 18°) | 'izquierda' | 'derecha' (gira)
    hace: (c, a) => { const f = c.F(a.en), z = c.Z(a.pose || 'POS-vuelo-mira'), h = a.hacia; if (h === 'izquierda' || h === 'derecha') { c.G[a.quien].mira.push([f, h === 'derecha' ? 1 : -1]); return; }
      const k = 'mira_' + h + '_' + (a.pose || ''); c.poses[k] = c.poses[k] || { ...z, c: (z.c || 0) + (h === 'arriba' ? -18 : 18) }; ps(c, a.quien, f, k, 10); } },
  tantear: { pide: ['quien', 'desde', 'hasta'], opc: ['pose'], anclas: ['desde', 'hasta'], quienes: ['quien'], poses: ['pose'],          // los brazos buscan a ciegas: la pose con el brazo de delante más alto y más bajo, alternando
    hace: (c, a) => { const z = c.Z(a.pose || 'POS-espera-1-aire'), A = { ...z, aF: [z.aF[0] + 30, z.aF[1] + 20] }, Bb = { ...z, aF: [z.aF[0] - 10, z.aF[1] - 15], aB: [z.aB[0] + 25, z.aB[1] + 15] }; c.modoEspera.set(A, 'no'); c.modoEspera.set(Bb, 'no');
      for (let f = c.F(a.desde), i = 0; f <= c.F(a.hasta); f += 14, i++) ps(c, a.quien, f, i % 2 ? Bb : A, 10); } },
  dibujar: { pide: ['quien', 'en'], opc: ['dura', 'pose'], anclas: ['en'], quienes: ['quien'], poses: ['pose'],          // traza con el lápiz: el gesto E14 erguido con la mano que sube y baja
    hace: (c, a) => { const f = c.F(a.en), d = a.dura ?? 36, z = c.Z(a.pose || { tin: 'GES-tin-E14-2-erguido', tan: 'GES-tan-E14-2-erguida' }[a.quien]), w = { ...z, aF: [z.aF[0] + 8, z.aF[1] + 12] }; c.modoEspera.set(z, 'no'); c.modoEspera.set(w, 'no');
      for (let g = f, i = 0; g <= f + d; g += 6, i++) ps(c, a.quien, g, i % 2 ? w : z, i ? 6 : 10); c.B.gesto(a.quien, f, f + d + 4); c.marcas.push({ nombre: 'dibuja_' + a.quien, f0: f, f1: f + d }); return { fin: f + d }; }, da: ['fin'] },
  encender_luz: { pide: ['quien', 'en'], opc: ['nombre', 'tam', 'color'], anclas: ['en'], quienes: ['quien'],          // un farol dibujado (disco claro) que aparece junto a la mano y la sigue. La luz de verdad la pone la composición con la medida `luz_propia`
    hace: (c, a) => { const f = c.F(a.en), q = a.quien, T = a.tam ?? 0.55; c.B.gesto(q, f - 4, f + 12); const L = c.luz = { quien: q, enciende: f, apaga: null, nombre: a.nombre || 'farol', sigue: 'mano de ' + q };
      const im = c.m.lienzo(256, 256, g => { g.fillStyle = a.color || '#F2C14E'; g.beginPath(); g.arc(128, 128, 84, 0, 7); g.fill(); g.strokeStyle = '#2B2420'; g.lineWidth = 9; g.stroke(); g.beginPath(); g.moveTo(92, 40); g.quadraticCurveTo(128, 2, 164, 40); g.stroke(); });
      c.B.lamina({ nombre: L.nombre, imagen: im, z: -1.5,          // tipo «dibujado»: nace en el cuadro porque lo dibujan (un «objeto» de paso tiene que entrar por el borde)
        orden: 5, pos: () => { const p = c.B.personajes[q].manoMundo; return [p.x + 0.3, p.y + 0.3]; }, tam: g => g < f || (L.apaga != null && g >= L.apaga + 8) ? 0 : L.apaga != null && g >= L.apaga ? T * (1 - (g - L.apaga) / 8) : T * Math.min(1, (g - f + 1) / 8) }); } },
  apagar_luz: { pide: ['en'], anclas: ['en'], hace: (c, a) => { if (!c.luz) throw new Error('GUION POR ACCIONES: «apagar_luz» sin «encender_luz» antes'); c.luz.apaga = c.F(a.en); } },
  achatarse: { pide: ['quien', 'desde', 'hasta'], opc: ['cuanto'], anclas: ['desde', 'hasta'], quienes: ['quien'],          // el peso se ve en el cuerpo: `apl` del esqueleto (0,25) sobre la pose que tenga, sin pose nueva
    hace: (c, a) => { c.achatados.push({ q: a.quien, f0: c.F(a.desde), f1: c.F(a.hasta), apl: a.cuanto ?? 0.25 }); } },
  temblar: { pide: ['quien', 'desde', 'hasta'], opc: ['amplitud'], anclas: ['desde', 'hasta'], quienes: ['quien'],          // vaivén pequeño del cuerpo entero (frío): 0,03 unidades a cada lado, un lado cada 2 fotogramas
    hace: (c, a) => { const q = a.quien, L = c.lugar[q], amp = a.amplitud ?? 0.03, f0 = c.F(a.desde), f1 = c.F(a.hasta); c.G[q].pos.push([f0, [...L]]); for (let f = f0 + 2, i = 0; f < f1; f += 2, i++) c.G[q].pos.push([f, [L[0] + (i % 2 ? amp : -amp), L[1], L[2]], 'salto']); c.G[q].pos.push([f1, [...L], 'salto']); } },
  posarse: { pide: ['quien', 'en'], opc: ['baja', 'pose'], anclas: ['en'], quienes: ['quien'], poses: ['pose'],          // toca fondo: baja `baja` (0,5) y se queda ahí, amortigua y se levanta una nubecita (`humoC`) en los pies
    hace: (c, a) => { const q = a.quien, f = c.F(a.en), L = c.lugar[q], d = [L[0], L[1] - (a.baja ?? 0.5), L[2]]; c.G[q].pos.push([f, [...L]], [f + 12, d, 'io']); c.lugar[q] = d;          // baja después de llegar: el viaje del descenso termina en `en`
      ps(c, q, f + 10, 'POS-E02-carga', 8); ps(c, q, f + 24, a.pose || 'guardia', 10);
      for (let i = 0; i < 3; i++) c.HOOK.push([f + 11 + 2 * i, () => { const p = c.B.personajes[q].pieMundo.clone(); p.x += (i - 1) * 0.25; c.m.soltar('humoC', p, c.m.V((i - 1) * 0.25, 0.25, 0), 0.3, 1); }]);
      c.marcas.push({ nombre: 'posarse_' + q, f0: f, f1: f + 24 }); return { fin: f + 24 }; }, da: ['fin'] },
  arrodillarse: { pide: ['quien', 'en'], anclas: ['en'], quienes: ['quien'],          // la pose agachada del motor (`aterriza`) sin aplastar, con una mano abierta al suelo
    hace: (c, a) => { c.poses.arrodillado = c.poses.arrodillado || { ...c.Z2.aterriza, apl: 0, mano: { aF: 'abierta', aB: 'punio' } }; ps(c, a.quien, c.F(a.en), 'arrodillado', 14); } },
  doblar_hoja: { pide: ['en'], opc: ['quien', 'dura', 'xs'], anclas: ['en'], quienes: ['quien'],          // el cruce al cuaderno del piloto (jugadas2.cruce): la hoja se dobla de derecha a izquierda y cada personaje pasa a trazo de cuaderno cuando el canto lo cruza
    hace: (c, a) => { const f = c.F(a.en), d = a.dura ?? 26; if (a.quien) { ps(c, a.quien, f - 6, 'POS-lanza-abierto-carga', 8); ps(c, a.quien, f + d, 'guardia', 12); }
      c.alCerrar.push(() => { for (const q in c.G) if (!c.G[q].pos.length) { c.B.fuera(q); c.fuera.add(q); }          // el cruce recorre a todo el elenco: quien no actúa queda fuera antes
        const r = c.B.cruce(f, f + d, { xs: a.xs || [5.0, -7.5] }); c.marcas.push({ nombre: 'doblez', f0: f, f1: f + d, pasa: r.pasa }); }); return { fin: f + d }; }, da: ['fin'] },
  marca: { pide: ['nombre', 'desde'], opc: ['hasta'], anclas: ['desde', 'hasta'],          // algo que el motor todavía no dibuja (paredes, mapa, cifra, silencio): queda en las medidas en seco con sus fotogramas, para la animática y la composición
    hace: (c, a) => { c.marcas.push({ nombre: a.nombre, f0: c.F(a.desde), f1: a.hasta != null ? c.F(a.hasta) : null, pendiente: true }); } },
  // ---- el lápiz suelto (océano v2, 2026-12-10): se le va de la mano a `quien` en `suelta`, toca el agua en `agua` y desde ahí anda por su cuenta.
  // claves: [[cuándo, metros, y], …]: su profundidad (para la regla) y su altura dibujada desde el suelo; y = null: no se dibuja hasta la clave siguiente.
  // `recoge`: `quien` lo vuelve a tener en la mano desde ahí (hasta la firma de salida). Deja `medidas.lapiz_cae` (metros por fotograma).
  lapiz_cae: { pide: ['quien', 'suelta', 'agua', 'claves'], opc: ['recoge', 'x', 'y_agua', 'largo'], anclas: ['suelta', 'agua', 'recoge'], claves: ['claves'], quienes: ['quien'],
    hace: (c, a) => { const { B } = c, q = a.quien, S = c.F(a.suelta), A = c.F(a.agua), R = a.recoge != null ? c.F(a.recoge) : null, X = a.x ?? 0.5, ya = a.y_agua ?? -0.3, LARGO = a.largo ?? 0.62, v = c.lapizEnMano;
      if (!v) throw new Error('GUION POR ACCIONES: «lapiz_cae» sin «firma_entrada» antes (nadie lleva el lápiz)');
      B.lapiz(v.q, 'aF', v.f0, S - 1); c.lapizEnMano = { q, f0: R ?? 1e9, f1: 1e9 };          // la mano lo lleva hasta el golpe; desde `recoge`, otra vez (la firma de salida le pone el final)
      const K = [[A, 0, ya], ...a.claves.map(k => [c.F(k[0]), k[1], k[2]])]; if (R != null) K.push([R, null, null]); K.sort((x, y) => x[0] - y[0]);
      K.forEach((k, i) => { if (k[1] == null) k[1] = K[i - 1][1]; });
      const tramo = f => { let i = -1; K.forEach((k, j) => { if (f >= k[0]) i = j; }); return i; }, mezcla = (i, f, n) => { const p = K[i], s = K[i + 1]; return !s || s[n] == null ? p[n] : p[n] + (s[n] - p[n]) * (f - p[0]) / Math.max(1, s[0] - p[0]); };
      const yDe = f => { const i = tramo(f); return i < 0 || K[i][2] == null ? null : mezcla(i, f, 2); }, mDe = f => f < S ? null : f < A ? 0 : Math.round(mezcla(tramo(f), f, 1));
      // de la mano al agua: el mismo lápiz suelto de la firma, que «sale» (se pierde): desde aquí el control no lo pide en ninguna mano
      const rel = (x, y) => ({ ancla: q, get r() { const h = B.personajes[q].manoMundo; return [(x - h.x) / 0.36, (y - h.y) / 0.36]; } });          // punto fijo del mundo, medido como lo pide lapizSuelto (radios desde la mano; `quien` mira a la derecha)
      B.lapizSuelto({ f0: S, f1: A, de: q, bez: [{ ancla: q, r: [0.8, 2.4] }, rel(X, c.Y + ya + 1.3)], a: rel(X, c.Y + ya), vueltas: 1.607, sale: true });
      const im = c.m.lienzo(24, 96, g => { const U = 56, L = 0.95 * U; g.translate(12, 38.4); g.rotate(Math.PI / 2); g.lineCap = 'butt';          // el lápiz de la firma, de punta hacia abajo
        g.strokeStyle = '#2B2420'; g.lineWidth = 0.26 * U; g.beginPath(); g.moveTo(-0.5 * L, 0); g.lineTo(0.62 * L, 0); g.stroke();
        g.strokeStyle = '#E8B33B'; g.lineWidth = 0.16 * U; g.beginPath(); g.moveTo(-0.42 * L, 0); g.lineTo(0.5 * L, 0); g.stroke();
        g.strokeStyle = '#D9583B'; g.beginPath(); g.moveTo(-0.5 * L + 3, 0); g.lineTo(-0.36 * L, 0); g.stroke();
        g.fillStyle = '#2B2420'; g.beginPath(); g.moveTo(0.5 * L, -0.13 * U); g.lineTo(0.78 * L, 0); g.lineTo(0.5 * L, 0.13 * U); g.closePath(); g.fill(); });
      B.lamina({ nombre: 'lapiz_suelto', imagen: im, z: -0.3, orden: 6, pos: f => [X, c.Y + (yDe(f) ?? 0)], tam: f => f > A && yDe(f) != null ? LARGO / 4 : 0 });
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
  for (const k of o) { const p = out.at(-1), n = d.get(k); if (n != null && p && k[0] - n > p[0]) out.push([k[0] - n, p[1]]); out.push(k); } t.length = 0; t.push(...out); } }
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
  const c = { m, B, G, Z2, lugar, ultimo, MEDIDAS2, Y: PIEZA.suelo_y ?? 0, escala: {}, alto: {}, img: {}, LAM: [], HOOK: [], res: {}, subePx: 0, poses: {}, modoEspera: new Map(), ausencias: [], conCamara: new Set(), escena: null, N: PIEZA.N, paradas: [], alCerrar: [], lapizEnMano: null, perezoso: PIEZA.omisiones !== false, trans: [], achatados: [], marcas: [], luz: null, fuera: new Set() };
  await Promise.all(Object.entries(PIEZA.imagenes || {}).map(async ([n, ruta]) => { c.img[n] = await cargarImagen(ruta).catch(() => { console.error('GUION: no carga la imagen ' + ruta); return null; }); }));
  if (PIEZA.espacio) B.espacio();
  c.Z = id => { if (id && typeof id === 'object') { const { base, ...cambios } = id; return base ? { ...c.Z(base), ...cambios } : id; } const z = c.poses[id] || Z2[id]; if (!z) throw new Error('GUION POR ACCIONES: no existe la pose «' + id + '»'); return z; };
  c.F = v => { if (typeof v === 'number') return v; const r = c.res[v.ref]; if (!r || r[v.campo] == null) throw new Error(`GUION POR ACCIONES: la acción «${v.ref}» no dio «${v.campo}»`); const f = r[v.campo] + (v.mas || 0); return v.par ? f + (f % 2) : f; };
  // punto: [x, y] o [x, y, z] con la y medida desde el suelo; o {de: 'quien', dx, dy} relativo a donde está ese personaje ahora. Sin z, conserva la de `q`.
  c.P = (q, p) => Array.isArray(p) ? [p[0], c.Y + p[1], p[2] ?? lugar[q][2]] : [lugar[p.de][0] + (p.dx || 0), lugar[p.de][1] + (p.dy || 0), p.z ?? lugar[q][2]];
  for (const [n, p] of Object.entries(PIEZA.poses || {})) c.poses[n] = c.Z(p);
  for (const e of PIEZA.escenas) { c.subePx = e.sube_px || 0; c.escena = e.id;
    for (const a of e.acciones) { const v = VERBOS[a.verbo]; if (!v) throw new Error(`GUION POR ACCIONES: verbo desconocido «${a.verbo}» (escena ${e.id})`); const r = v.hace(c, a); if (a.id) c.res[a.id] = r || {}; } }
  for (const fn of c.alCerrar) fn();
  if (c.perezoso) transiciones(c); achatar(c);
  if (c.marcas.length || c.luz) c.HOOK.push([PIEZA.N - 1, () => { const M = window.MEDIDAS = window.MEDIDAS || {}; M.marcas = c.marcas.sort((x, y) => x.f0 - y.f0); if (c.luz) M.luz_propia = c.luz; }]);
  if (PIEZA.omisiones !== false) { camaraPorOmision(c, PIEZA); esperaPorOmision(c, PIEZA); }
  for (const l of c.LAM.sort((x, y) => x.capa - y.capa)) B.lamina({ nombre: l.nombre, imagen: l.imagen, tipo: l.o.tipo || 'dibujado', z: l.o.z ?? -2.4, mascara: l.o.mascara ?? 0.6, pos: f => { const k = kf(l.claves, f, l.o.lin) || l.claves[0]; return [k[1], k[2]]; }, tam: f => { const k = kf(l.claves, f, l.o.lin); return k ? k[3] : 0; } });
  for (const q in G) { G[q].cara.sort((x, y) => x[0] - y[0]); G[q].mira.sort((x, y) => x[0] - y[0]); }
  for (const q in G) G[q].pose.sort((x, y) => x[0] - y[0]);          // estable: lo que agregan el descenso y las omisiones entra en su sitio
  const GU = B.cerrar(PIEZA.N, PIEZA.caras || []), cc = GU.cadaCuadro;
  if (c.HOOK.length) { c.HOOK.sort((x, y) => x[0] - y[0]); GU.cadaCuadro = (S_, dS, f) => { cc(S_, dS, f); for (const h of c.HOOK) if (h[0] === f) h[1](); }; }
  return GU;
}
