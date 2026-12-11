#!/usr/bin/env node
// Compilador del guion por acciones (E2 y E4, 2026-12-09; 0 créditos, sin dependencias). Formato: metodo/guion_por_acciones.md.
//
// Uso: node herramientas/compilar_guion.mjs <pieza.json> [--tiempos <json>] [--salida <guion.js>] [--json] [--seco]
//   <pieza.json>   la pieza: qué escenas la forman (archivos de acciones, en orden) y de dónde salen los tiempos de la voz.
//   --tiempos      otra fuente de tiempos (otra toma de voz) sin tocar la pieza ni las escenas. Acepta tres formas:
//                  partitura.json (tramos[].voz con f_voz y dura_f), linea_de_tiempo.json o tiempos_de_toma.json (lineas[] con f0 y f1 o dura_f).
//   --salida       dónde dejar el guion (por omisión motor_de_accion/guiones/<id>.js). Es un archivo GENERADO: no se edita a mano.
//   --json         escribe la pieza resuelta en la salida estándar (para comparar dos compilaciones) y no deja guion.
//   --seco         valida y resume, sin escribir nada.
// Qué hace: lee las escenas, comprueba cada acción contra la tabla de verbos de motor_de_accion/acciones.js (verbo, campos,
// personajes, poses del banco), resuelve cada ancla («voz:3+72», «escena+6», «marca:K|par», «voz:2@off.fin») a su fotograma con
// los tiempos de la voz y escribe un guion corto que llama a `interpretar`. Las anclas «accion:id.campo» (cuándo terminó otra
// acción) las resuelve el motor al cargar, porque dependen de la jugada.
// NO COMPILA (sale con 1 y dice dónde) ante un verbo desconocido, un campo que el verbo no conoce o que le falta, un personaje
// fuera del elenco, una pose POS-/GES-/CIC- que no está en el banco, un ancla mal escrita o que apunta a una línea, palabra,
// marca, escena o acción que no existe, o una acción que usa el resultado de otra que viene después.
import fs from 'node:fs'; import path from 'node:path'; import crypto from 'node:crypto'; import { fileURLToPath } from 'node:url';

const AQUI = path.dirname(fileURLToPath(import.meta.url)), ESTUDIO = path.dirname(AQUI);
const lee = f => JSON.parse(fs.readFileSync(f, 'utf8').replace(/^﻿/, ''));

// ---------------------------------------------------------------- tiempos de la voz → { lineas: {n: {f0, dura, texto}}, guinos: {id: [f0, f1]} }
export function leerTiempos(archivo, desfase = 0) {
  const d = lee(archivo), lineas = {}, guinos = {};
  if (Array.isArray(d.tramos) && d.tramos.some(t => t.voz)) {          // partitura.json
    for (const t of d.tramos) for (const v of [].concat(t.voz || [])) if (v && v.linea != null) lineas[v.linea] = { f0: v.f_voz + desfase, dura: v.dura_f, texto: v.texto || '' };
    for (const g of d.guinos || []) if (g.fotogramas_objetivo) guinos[g.id] = g.fotogramas_objetivo.map(f => f + desfase);
  } else if (Array.isArray(d.lineas)) {          // linea_de_tiempo.json o tiempos_de_toma.json
    d.lineas.forEach((l, i) => { const n = l.n ?? (/^\d+$/.test(String(l.id)) ? Number(l.id) : i + 1); lineas[n] = { f0: l.f0 + desfase, dura: l.dura_f ?? (l.f1 - l.f0), texto: l.texto || '' }; });
  } else throw new Error(`no reconozco la forma de los tiempos en ${archivo} (espero partitura.json, linea_de_tiempo.json o tiempos_de_toma.json)`);
  if (!Object.keys(lineas).length) throw new Error(`${archivo} no trae ninguna línea de voz con fotogramas`);
  return { lineas, guinos, sha: crypto.createHash('sha256').update(fs.readFileSync(archivo)).digest('hex').slice(0, 12) };
}

// ---------------------------------------------------------------- anclas
// forma: BASE[.fin][@palabra[.fin]][+n|-n][|par]   BASE: escena · pieza · tramo:<id de escena> · voz:<línea> · guino:<id> · marca:<nombre> · accion:<id>.<campo> · <número>
const RE = /^(escena|pieza|tramo:\w+|voz:\d+|guino:\w+|marca:\w+|accion:\w+\.\w+|\d+)(\.fin)?(?:@([^.+|\s-]+)(\.fin)?)?([+-]\d+)?(\|par)?$/;
function resolver(v, cx) {          // → número, o {ref, campo, mas, par} si depende de otra acción
  if (typeof v === 'number') { if (!Number.isInteger(v)) throw new Error(`el fotograma ${v} no es entero`); cx.absolutos++; return v; }
  if (typeof v !== 'string') throw new Error(`ancla mal escrita: ${JSON.stringify(v)}`);
  const m = RE.exec(v.replace(/\s+/g, '')); if (!m) throw new Error(`ancla mal escrita «${v}» (forma: voz:3+72, voz:2@palabra, escena.fin-6, tramo:t02, marca:K|par, guino:E9, accion:j1.fin+1)`);
  const [, base, fin, palabra, pfin, mas, par] = m, d = mas ? parseInt(mas, 10) : 0, redondea = f => par ? f + (f % 2) : f;
  if (palabra && !base.startsWith('voz:')) throw new Error(`«@${palabra}» solo vale en un ancla de voz («${v}»)`);
  if (/^\d+$/.test(base)) { cx.absolutos++; return redondea(parseInt(base, 10) + d); }
  const [tipo, id] = base.split(':');
  if (tipo === 'escena' || tipo === 'tramo' || tipo === 'pieza') { const e = tipo === 'escena' ? cx.escena : tipo === 'pieza' ? cx.pieza : cx.rangos[id]; if (!e) throw new Error(`«${v}»: no existe la escena «${id}» (hay: ${Object.keys(cx.rangos).join(', ')})`); return redondea((fin ? e.f1 : e.f0) + d); }
  if (tipo === 'voz') { const l = cx.t.lineas[id]; if (!l) throw new Error(`«${v}»: la toma de voz no tiene la línea ${id} (tiene: ${Object.keys(cx.t.lineas).join(', ')})`);
    if (!palabra) return redondea(l.f0 + (fin ? l.dura : 0) + d);
    const i = l.texto.toLowerCase().search(new RegExp('(^|[^a-z0-9\'’])' + palabra.toLowerCase().replace(/[^a-z0-9'’]/g, '') + '(?![a-z0-9])')); if (i < 0) throw new Error(`«${v}»: la palabra «${palabra}» no está en la línea ${id} («${l.texto}»)`);
    const ini = l.texto.toLowerCase().indexOf(palabra.toLowerCase(), i);          // estimación: la palabra cae en la línea en proporción a su lugar en el texto (la toma mide líneas, no palabras)
    return redondea(l.f0 + Math.round(l.dura * (ini + (pfin ? palabra.length : 0)) / l.texto.length) + d); }
  if (tipo === 'guino') { const g = cx.t.guinos[id]; if (!g) throw new Error(`«${v}»: los tiempos no traen el guiño «${id}»`); return redondea(g[fin ? 1 : 0] + d); }
  if (tipo === 'marca') { if (!(id in cx.marcas)) throw new Error(`«${v}»: no existe la marca «${id}» (hay: ${Object.keys(cx.marcas).join(', ') || 'ninguna'})`); const b = cx.marcas[id]; if (typeof b === 'object') return { ...b, mas: (b.mas || 0) + d, par: !!par || b.par }; return redondea(b + d); }
  const [acc, campo] = id.split('.'), verbo = cx.hechas[acc];          // accion:id.campo
  if (!verbo) throw new Error(`«${v}»: ninguna acción anterior se llama «${acc}» (una acción solo puede usar el resultado de otra que va antes)`);
  if (!(cx.V[verbo].da || []).includes(campo)) throw new Error(`«${v}»: el verbo «${verbo}» no da «${campo}» (da: ${(cx.V[verbo].da || []).join(', ') || 'nada'})`);
  cx.diferidas++; return { ref: acc, campo, mas: d, par: !!par };
}

export async function compilar(archivoPieza, { tiempos = null } = {}) {
  const { VERBOS: V, TOMAS } = await import('data:text/javascript;base64,' + fs.readFileSync(path.join(ESTUDIO, 'motor_de_accion', 'acciones.js')).toString('base64'));          // la tabla de verbos es la misma que usa el motor (el archivo no importa nada)
  const pieza = lee(archivoPieza), dir = path.dirname(archivoPieza), errores = [];
  for (const k of ['id', 'escenas']) if (!pieza[k]) throw new Error(`a la pieza le falta «${k}»`);
  const ft = tiempos || (pieza.tiempos && path.resolve(ESTUDIO, pieza.tiempos)); if (!ft) throw new Error('la pieza no dice de dónde salen los tiempos de la voz («tiempos») y no se pasó --tiempos');
  const t = leerTiempos(ft, pieza.desfase_f || 0), elenco = pieza.elenco || ['tin', 'tan', 'duda'], respiro = pieza.respiro_f ?? 2, cola = pieza.cola_f ?? 6;
  const banco = new Map(); for (const f of fs.readdirSync(path.join(ESTUDIO, 'bancos', 'pose'))) if (f.endsWith('.json')) { const j = lee(path.join(ESTUDIO, 'bancos', 'pose', f)); if (Array.isArray(j)) for (const e of j) if (e.id) banco.set(e.id, e); }
  // 1. las escenas y su lugar en el tiempo: cada una empieza `respiro_f` antes de su primera línea de voz y termina donde empieza la siguiente
  const escenas = pieza.escenas.map(n => { const f = path.resolve(dir, n), e = lee(f); e._archivo = n; e.id = e.id || path.basename(n, '.json'); return e; }), rangos = {};
  escenas.forEach((e, i) => { const ls = [].concat(e.voz || []); for (const l of ls) if (!t.lineas[l]) errores.push(`escena ${e.id}: la toma de voz no tiene la línea ${l}`);
    e._f0 = i === 0 ? 0 : ls.length && t.lineas[ls[0]] ? t.lineas[ls[0]].f0 - (e.antes_f ?? respiro) : null; });
  escenas.forEach((e, i) => { if (e._f0 == null) { const p = escenas[i - 1]; if (e.dura_f == null && !(e.voz || []).length) errores.push(`escena ${e.id}: sin voz hace falta «dura_f»`); e._f0 = p._f1 ?? (p._f0 + (p.dura_f || 0)); }
    const s = escenas[i + 1], ls = [].concat(e.voz || []), ul = t.lineas[ls.at(-1)];
    e._f1 = s && s._f0 != null ? s._f0 : e.dura_f != null ? e._f0 + e.dura_f : ul ? ul.f0 + ul.dura + (e.cola_f ?? cola) : e._f0;
    if (e._f1 <= e._f0) errores.push(`escena ${e.id}: termina (f${e._f1}) antes de empezar (f${e._f0}); ¿las líneas de voz están en orden?`);
    if (rangos[e.id]) errores.push(`dos escenas se llaman «${e.id}»`); rangos[e.id] = { f0: e._f0, f1: e._f1 }; });
  if (errores.length) return { errores };
  // 2. cada acción contra la tabla de verbos, y sus anclas a fotogramas
  const cx = { t, rangos, marcas: {}, hechas: {}, V, absolutos: 0, diferidas: 0, escena: null }, poses = { ...(pieza.poses || {}) }, imagenes = { ...(pieza.imagenes || {}) }, salida = [], usados = {}, tomas = {};
  const pose = (p, donde, q = null) => { const id = p && typeof p === 'object' ? p.base : p; if (typeof id !== 'string') return errores.push(`${donde}: pose mal escrita ${JSON.stringify(p)}`); if (id in poses) return; if (/^(POS|GES|CIC)-/.test(id) && !banco.has(id)) return errores.push(`${donde}: la pose «${id}» no está en el banco (bancos/pose/)`);
    const para = banco.get(id)?.para; if (q && Array.isArray(para) && !para.includes(q)) errores.push(`${donde}: la pose «${id}» es de ${para.join(' o ')}, no de ${q}`); };
  const intenta = (donde, fn) => { try { return fn(); } catch (e) { errores.push(`${donde}: ${e.message}`); return 0; } };
  const marcas = (obj, donde) => { for (const [n, v] of Object.entries(obj || {})) { if (n in cx.marcas) errores.push(`${donde}: la marca «${n}» ya existe`); cx.marcas[n] = intenta(`${donde}, marca «${n}»`, () => resolver(v, cx)); } };
  cx.pieza = cx.escena = { f0: 0, f1: escenas.at(-1)._f1 }; marcas(pieza.marcas, 'pieza');
  for (const e of escenas) { cx.escena = rangos[e.id]; Object.assign(imagenes, e.imagenes || {});
    for (const [n, p] of Object.entries(e.poses || {})) { pose(p, `escena ${e.id}, pose «${n}»`); poses[n] = p; }
    marcas(e.marcas, `escena ${e.id}`);
    const acciones = [];
    const lista = [], abre = (a, i, de) => { if (!a.toma) return lista.push([a, `escena ${e.id}, acción ${i + 1}${de} (${a.verbo}${a.id ? ' «' + a.id + '»' : ''})`]);
      const T = TOMAS[a.toma], donde = `escena ${e.id}, acción ${i + 1}${de} (toma ${a.toma})`; if (!T) return errores.push(`${donde}: toma desconocida «${a.toma}». Tomas que hay: ${Object.keys(TOMAS).join(', ')}. Para agregar una: una entrada en TOMAS (motor_de_accion/acciones.js)`);
      const sabe = new Set(['toma', 'id', 'nota', ...(T.pide || []), ...(T.opc || [])]); let mal = false;
      for (const k of T.pide || []) if (a[k] == null) { errores.push(`${donde}: falta «${k}»`); mal = true; }
      for (const k of Object.keys(a)) if (!sabe.has(k)) { errores.push(`${donde}: la toma «${a.toma}» no conoce el campo «${k}» (conoce: ${[...sabe].slice(3).join(', ')})`); mal = true; }
      if (mal) return; tomas[a.toma] = (tomas[a.toma] || 0) + 1; intenta(donde, () => T.expande(a, { cara: id => banco.get(id)?.cara }).forEach(x => abre(x, i, `${de}, toma ${a.toma}`))); };
    (e.acciones || []).forEach((a, i) => abre(a, i, ''));
    lista.forEach(([a, donde]) => { const v = V[a.verbo];
      if (!v) return errores.push(`${donde}: verbo desconocido «${a.verbo}». Verbos que hay: ${Object.keys(V).join(', ')}. Para agregar uno: una entrada en VERBOS (motor_de_accion/acciones.js)`);
      const sabe = new Set(['verbo', 'id', 'nota', ...(v.pide || []), ...(v.opc || [])]), r = { verbo: a.verbo };
      for (const k of v.pide || []) if (a[k] == null) errores.push(`${donde}: falta «${k}»`);
      for (const k of Object.keys(a)) if (!sabe.has(k)) errores.push(`${donde}: «${a.verbo}» no conoce el campo «${k}» (conoce: ${[...sabe].slice(3).join(', ')})`);
      for (const k of Object.keys(a)) if (k !== 'nota') r[k] = a[k];
      for (const k of v.quienes || []) if (a[k] != null && !elenco.includes(a[k])) errores.push(`${donde}: «${a[k]}» no está en el elenco (${elenco.join(', ')})`);
      for (const k of v.poses || []) if (a[k] != null) pose(a[k], donde, typeof a.quien === 'string' ? a.quien : null);
      for (const k of v.anclas || []) if (a[k] != null) r[k] = intenta(`${donde}, «${k}»`, () => resolver(a[k], cx));
      for (const k of v.claves || []) if (a[k] != null) { if (!Array.isArray(a[k]) || !a[k].every(Array.isArray)) { errores.push(`${donde}: «${k}» debe ser una lista de claves [cuándo, …]`); continue; }
        r[k] = a[k].map((c, j) => [intenta(`${donde}, «${k}» clave ${j + 1}`, () => resolver(c[0], cx)), ...c.slice(1)]); if (a.verbo === 'poses') a[k].forEach(c => pose(c[1], donde));
        const fs_ = r[k].map(c => c[0]); if (fs_.every(f => typeof f === 'number') && fs_.some((f, j) => j && f < fs_[j - 1])) errores.push(`${donde}: las claves de «${k}» no van en orden de tiempo (${fs_.join(', ')})`); }
      if (a.imagen != null && !(a.imagen in imagenes)) errores.push(`${donde}: la imagen «${a.imagen}» no está declarada en «imagenes»`);
      if (a.id) { if (cx.hechas[a.id]) errores.push(`${donde}: dos acciones se llaman «${a.id}»`); cx.hechas[a.id] = a.verbo; }
      usados[a.verbo] = (usados[a.verbo] || 0) + 1; acciones.push(r); });
    salida.push({ id: e.id, f0: e._f0, f1: e._f1, sube_px: e.sube_px || 0, ...(e.sujeto_pct ? { sujeto_pct: e.sujeto_pct } : {}), acciones }); }
  { const ta = pieza.traje_autorizado; if (pieza.espacio && !(ta && ta.quien && ta.fecha)) errores.push('pieza: «espacio: true» pone el contorno blanco (traje) a Tin y Tan y está prohibido (dueño, 2026-12-11: sin trajes especiales). Para el telón negro solo, escribir «fondo_negro: true». Una excepción pide «traje_autorizado»: { quien, fecha }'); }
  if (errores.length) return { errores };
  const caras = pieza.caras || ['concentrado', 'curiosidad', 'eureka', 'sorpresa', 'sorpresa_suave', 'suspenso', 'calma'].flatMap(c => ['tin_' + c, 'tan_' + c]);
  const P = { id: pieza.id, omisiones: pieza.omisiones !== false, ...(pieza.espera_cada ? { espera_cada: pieza.espera_cada } : {}), N: escenas.at(-1)._f1, suelo_y: pieza.suelo_y ?? 0, espacio: !!pieza.espacio, fondo_negro: !!pieza.fondo_negro, ...(pieza.traje_autorizado ? { traje_autorizado: pieza.traje_autorizado } : {}), elenco: pieza.elenco || null, imagenes, poses, caras, escenas: salida };
  const lineasFuente = 1 + escenas.reduce((s, e) => s + fs.readFileSync(path.resolve(dir, e._archivo), 'utf8').trimEnd().split('\n').length, 0);
  return { errores, P, ficha: pieza.ficha || {}, marcas: cx.marcas, resumen: { escenas: salida.map(e => `${e.id} f${e.f0}–f${e.f1}`), acciones: salida.reduce((s, e) => s + e.acciones.length, 0), verbos: usados, tomas, escritas: escenas.reduce((n, e) => n + (e.acciones || []).length, 0), anclas_que_resuelve_el_motor: cx.diferidas, fotogramas_escritos_a_mano: cx.absolutos, tiempos: path.relative(ESTUDIO, ft).replace(/\\/g, '/'), tiempos_sha: t.sha } };
}

export function escribir({ P, ficha, resumen }, archivoPieza) {
  const rel = path.relative(ESTUDIO, archivoPieza).replace(/\\/g, '/');
  return `// GENERADO por herramientas/compilar_guion.mjs. NO SE EDITA A MANO: se cambia ${rel} (o sus escenas) y se vuelve a compilar.
// Tiempos de la voz: ${resumen.tiempos} (sha256 ${resumen.tiempos_sha}). Escenas: ${resumen.escenas.join(' · ')}. ${resumen.acciones} acciones.
import { banco2, cargarBanco, cargarImagen, MEDIDAS2 } from '../jugadas2.js';
import { interpretar } from '../acciones.js';

export const FICHA = ${JSON.stringify({ id: P.id, ...ficha, generado_de: rel })};
export const PIEZA = ${JSON.stringify(P)};

export const guion = m => interpretar(m, PIEZA, { banco2, cargarBanco, cargarImagen, MEDIDAS2 });
`;
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const a = process.argv.slice(2), op = n => a.includes(n) ? a[a.indexOf(n) + 1] : null;
  if (!a.length || a[0].startsWith('--')) { console.log(fs.readFileSync(fileURLToPath(import.meta.url), 'utf8').split('\n').slice(1, 16).map(l => l.replace(/^\/\/ ?/, '')).join('\n')); process.exit(2); }
  const archivo = path.resolve(a[0]);
  let r; try { r = await compilar(archivo, { tiempos: op('--tiempos') && path.resolve(op('--tiempos')) }); } catch (e) { console.log('NO COMPILA · ' + e.message); process.exit(1); }
  if (r.errores.length) { for (const e of r.errores) console.log('NO COMPILA · ' + e); process.exit(1); }
  if (a.includes('--json')) { console.log(JSON.stringify({ PIEZA: r.P, marcas: r.marcas }, null, 1)); process.exit(0); }
  const salida = op('--salida') ? path.resolve(op('--salida')) : path.join(ESTUDIO, 'motor_de_accion', 'guiones', r.P.id + '.js');
  if (!a.includes('--seco')) fs.writeFileSync(salida, escribir(r, archivo));
  const s = r.resumen;
  console.log(`COMPILA · ${r.P.id}: ${s.escenas.join(' · ')}; ${s.escritas} acciones escritas${Object.keys(s.tomas).length ? ' (tomas: ' + Object.entries(s.tomas).map(([k, n]) => k + ' ' + n).join(', ') + ')' : ''} → ${s.acciones} para el motor (${Object.entries(s.verbos).map(([k, n]) => k + ' ' + n).join(', ')}); N = ${r.P.N}`);
  console.log(`   tiempos: ${s.tiempos} (${s.tiempos_sha}); anclas que resuelve el motor al cargar: ${s.anclas_que_resuelve_el_motor}; fotogramas escritos a mano: ${s.fotogramas_escritos_a_mano}`);
  console.log(`   marcas: ${Object.entries(r.marcas).map(([k, v]) => k + '=' + (typeof v === 'number' ? 'f' + v : 'accion:' + v.ref + '.' + v.campo)).join(', ') || 'ninguna'}`);
  if (!a.includes('--seco')) console.log('   guion: ' + path.relative(ESTUDIO, salida).replace(/\\/g, '/'));
}
