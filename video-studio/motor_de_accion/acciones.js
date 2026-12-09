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
const ps = (c, q, f, id, d = 8, e = 'io') => { const G = c.G, u = G[q].pose.at(-1); if (f <= u[0]) console.error(`GUION: pose de ${q} en f${f} detrás de f${u[0]}`); if (f - d > u[0]) G[q].pose.push([f - d, u[1]]); G[q].pose.push([f, c.Z(id), e]); };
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
      G[t].pose[0][1] = Z2.atrapaLapiz; G[t].pose.push([15, Z2.atrapaLapiz], [18, Z2.guardia, 'out'], [21, Z2.recibeAtras, 'io'], [26, Z2.recibeAtras], [32, Z2.guardia, 'io']);
      G[r].pose.push([17, Z2.guardia], [21, Z2.pasaLapiz, 'io'], [26, Z2.pasaLapiz], [32, Z2.guardia, 'io']);
      B.lapiz(t, 'aF', 17, 21); B.lapizSuelto({ f0: 22, f1: 25, de: t, a: r, arco: 0.5, vueltas: 0.5 });
      c.lapizEnMano = { q: r, f0: 26, f1: a.lapiz_hasta != null ? c.F(a.lapiz_hasta) : 1e9 }; c.alCerrar.unshift(() => B.lapiz(c.lapizEnMano.q, 'aF', c.lapizEnMano.f0, c.lapizEnMano.f1)); B.relevo(0, 25);          // quien recibe lleva el lápiz hasta la firma de salida (cuando exista ese verbo, pondrá `lapiz_hasta`)
      ultimo[t] = 32; ultimo[r] = 32; return { fin: 32 }; }, da: ['fin'] },
  firma_salida: { pide: ['pasa', 'lanza'], opc: ['de', 'lanzador'], anclas: ['pasa', 'lanza'], quienes: ['de', 'lanzador'],          // cierre: quien lleva el lápiz se lo pasa al otro en `pasa` y este lo tira en `lanza` (sale del cuadro girando); los dos lo siguen con la mirada
    hace: (c, a) => { const { B, G, Z2 } = c, t = a.de || 'tin', n = a.lanzador || 'tan', R = c.F(a.pasa), LZ = c.F(a.lanza);
      if (c.lapizEnMano) c.lapizEnMano.f1 = R - 1; else B.lapiz(t, 'aF', 0, R - 1);
      ps(c, t, R - 3, 'pasaLapiz', 8); ps(c, t, R + 14, 'guardia', 8); ps(c, n, R - 2, 'recibeAtras', 8); ps(c, n, R + 14, 'guardia', 8);
      B.lapizSuelto({ f0: R, f1: R + 8, de: t, a: n, arco: 0.5, vueltas: 0.5 }); B.lapiz(n, 'aF', R + 9, LZ - 1); B.relevo(R, 1e9);
      ps(c, n, LZ - 4, 'POS-lanza-abierto-carga', 8); ps(c, n, LZ, 'POS-lanza-abierto-suelta', 4, 'out'); G[n].cara.push([LZ - 8, 'concentrado'], [LZ + 2, 'calma']);
      B.lapizSuelto({ f0: LZ, f1: LZ + 36, de: n, a: { ancla: n, r: [46, 21] }, tam: [1.0, 2.2], vueltas: 3, sale: true }); c.HOOK.push([LZ, () => c.m.marca('firma_lanza')]);
      ps(c, t, LZ + 10, 'POS-sigue-lapiz', 8); ps(c, n, LZ + 14, 'POS-sigue-lapiz', 10); return { fin: LZ + 36 }; }, da: ['fin'] },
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
    qs.forEach((q, i) => { const L = lugar[q], md = Math.round((v[0] + v[1]) / 2) + 6 * i; G[q].pos.push([v[0], [...L]], [md, [L[0], L[1] - hunde, L[2]], 'io'], [v[1], [...L], 'io']); });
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
// Espera viva: donde alguien sostiene la misma pose 36 fotogramas o más (1,2 s) y está en escena, alterna con la pose de al lado cada `espera_cada` (22).
function esperaPorOmision(c, PIEZA) { const per = PIEZA.espera_cada ?? 22;
  for (const q in c.G) { const t = c.G[q].pose.map((k, i) => [k, i]).sort((x, y) => x[0][0] - y[0][0] || x[1] - y[1]).map(x => x[0]), nuevas = [];
    for (let i = 0; i < t.length; i++) { const a = t[i], f1 = i + 1 < t.length ? t[i + 1][0] : PIEZA.N, z = a[1], modo = c.modoEspera.get(z);
      if ((i + 1 < t.length && t[i + 1][1] !== z) || f1 - a[0] < 36 || modo === 'no' || !z.aB || c.ausencias.some(s => s[0] === q && s[1] <= a[0] && s[2] >= f1)) continue;
      const b = variante(z, modo); for (let f = a[0] + per, n = 1; f <= f1 - 8; f += per, n++) nuevas.push([f, n % 2 ? b : z, 'io']); }
    c.G[q].pose.push(...nuevas); } }
// Cámara: la escena sin `camara` lleva un plano fijo que contiene a los presentes (los que no están ausentes toda la escena), por donde pasan en ella:
// centro en el medio de la caja, sujeto al mayor % que deja 1,6 unidades de aire a cada lado y 1,2 arriba y abajo, con tope de 50 %. No mira las láminas.
function camaraPorOmision(c, PIEZA) {
  for (const e of PIEZA.escenas) { if (c.conCamara.has(e.id)) continue; let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9;
    for (const q in c.G) { if (!c.G[q].pos.length || c.ausencias.some(s => s[0] === q && s[1] <= e.f0 && s[2] >= e.f1)) continue; const t = [...c.G[q].pos].sort((x, y) => x[0] - y[0]);
      const antes = t.filter(k => k[0] <= e.f0).at(-1), ks = [...(antes ? [antes] : []), ...t.filter(k => k[0] > e.f0 && k[0] < e.f1)];
      for (const k of ks) { x0 = Math.min(x0, k[1][0]); x1 = Math.max(x1, k[1][0]); y0 = Math.min(y0, k[1][1] - c.Y); y1 = Math.max(y1, k[1][1] - c.Y + (c.alto[q] || 2.3)); } }
    if (x0 > x1) continue; const pct = Math.min(50, Math.floor(171.4 / ((x1 - x0) / 2 + 1.6)), Math.floor(230 / (y1 - y0 + 1.2))), cam = camC(c, +((x0 + x1) / 2).toFixed(2), +((y0 + y1) / 2).toFixed(2), pct, e.sube_px || 0);
    c.B.plano(e.f0, [e.f0, cam], [e.f1, cam]); } }

// ---------------------------------------------------------------- el intérprete: de la pieza resuelta al guion que escena.html espera
// PIEZA (la escribe el compilador): { id, N, suelo_y, espacio, elenco, imagenes: {nombre: ruta}, poses: {nombre: {base, …cambios}}, caras,
//   escenas: [{ id, f0, f1, sube_px, acciones: [{ verbo, id?, …campos con los fotogramas ya en número o {ref, campo, mas, par} }] }] }
export async function interpretar(m, PIEZA, { banco2, cargarBanco, cargarImagen, MEDIDAS2 }) {
  const B = PIEZA.elenco ? banco2(m, PIEZA.elenco) : banco2(m), { G, Z2, lugar, ultimo } = B;
  B.banco(await cargarBanco());
  const c = { m, B, G, Z2, lugar, ultimo, MEDIDAS2, Y: PIEZA.suelo_y ?? 0, escala: {}, alto: {}, img: {}, LAM: [], HOOK: [], res: {}, subePx: 0, poses: {}, modoEspera: new Map(), ausencias: [], conCamara: new Set(), escena: null, N: PIEZA.N, paradas: [], alCerrar: [], lapizEnMano: null };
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
  if (PIEZA.omisiones !== false) { camaraPorOmision(c, PIEZA); esperaPorOmision(c, PIEZA); }
  for (const l of c.LAM.sort((x, y) => x.capa - y.capa)) B.lamina({ nombre: l.nombre, imagen: l.imagen, tipo: l.o.tipo || 'dibujado', z: l.o.z ?? -2.4, mascara: l.o.mascara ?? 0.6, pos: f => { const k = kf(l.claves, f, l.o.lin) || l.claves[0]; return [k[1], k[2]]; }, tam: f => { const k = kf(l.claves, f, l.o.lin); return k ? k[3] : 0; } });
  for (const q in G) { G[q].cara.sort((x, y) => x[0] - y[0]); G[q].mira.sort((x, y) => x[0] - y[0]); }
  for (const q in G) G[q].pose.sort((x, y) => x[0] - y[0]);          // estable: lo que agregan el descenso y las omisiones entra en su sitio
  const GU = B.cerrar(PIEZA.N, PIEZA.caras || []), cc = GU.cadaCuadro;
  if (c.HOOK.length) { c.HOOK.sort((x, y) => x[0] - y[0]); GU.cadaCuadro = (S_, dS, f) => { cc(S_, dS, f); for (const h of c.HOOK) if (h[0] === f) h[1](); }; }
  return GU;
}
