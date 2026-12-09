// Esqueleto 2 del motor de acción (2026-12-05). EN PRUEBA: no ha pasado la puerta ni lo ha visto el dueño.
// Orden del Motor de contenido (2026-12-05), por el pedido del dueño de robustecer las peleas. Vive aparte: solo se activa
// si el guion devuelve `esqueleto2: true`. Sin eso, escena.html dibuja como siempre y los shorts 4 y 5 salen iguales.
// NO cambia la identidad de Tin ni de Tan: mismas proporciones (PROP), mismo trazo, misma cabeza (sprite). Añade a la pose:
//   col   curva de la columna, en grados (+ se encoge hacia delante, − se arquea hacia atrás). El torso se dibuja en curva.
//   cad   giro de la cadera (−90…90): separa a la vista la cadera de delante y la de atrás.
//   hom   giro de los hombros (−90…90): ídem con los hombros. cad y hom opuestos = torsión del golpe.
//   est   estirar (> 1) o aplastar (< 1) el cuerpo a lo largo de su eje, conservando el área.
//   apl   aplastarse contra el suelo (0…1): más ancho y más bajo, con el punto más bajo fijo (caídas y aterrizajes).
//   lar   { aF, aB, lF, lB }: largo del miembro (1 = normal); el brazo que golpea se estira 1 o 2 fotogramas.
//   mano  { aF, aB }: 'punio' | 'abierta'.   pie { lF, lB }: ángulo del pie en grados (0 = plano; + punta abajo).
// Y al dibujo: arco de borrón del miembro que golpea (`extra.arco`: ['aF'], del color de quien golpea) y calcos del cuerpo en el vuelo
// (`extra.calcos`: cuántos, 0 a 3). «A doses» (sostener cada dibujo 2 fotogramas) lo decide el guion con `sosten(id, f)`.

export const NEUTRO = { col: 0, cad: 0, hom: 0, est: 1, apl: 0, lar: { aF: 1, aB: 1, lF: 1, lB: 1 }, mano: { aF: 'punio', aB: 'punio' }, pie: { lF: 0, lB: 0 } };
// completa una pose del esqueleto 1 para que se pueda mezclar con una del 2 (mezcla() solo recorre las claves de la primera)
export const pose2 = (p, mas = {}) => ({ ...NEUTRO, ...p, ...mas, lar: { ...NEUTRO.lar, ...(p.lar || {}), ...(mas.lar || {}) }, mano: { ...NEUTRO.mano, ...(p.mano || {}), ...(mas.mano || {}) }, pie: { ...NEUTRO.pie, ...(p.pie || {}), ...(mas.pie || {}) } });   // 2026-12-09: lar, mano y pie de la pose (banco) ya no se pisan con los neutros

const ANCHO_CADERA = 0.2, ANCHO_HOMBRO = 0.26, UMBRAL_ARCO = 0.85;      // en R; el arco aparece si la punta se mueve más que esto en un fotograma

export function esqueleto2(pr, pose, mira) {
  const rad = Math.PI / 180, pt = (o, ang, l) => [o[0] + mira * Math.sin(ang * rad) * l, o[1] + Math.cos(ang * rad) * l];
  const col = pose.col || 0, lar = pose.lar || NEUTRO.lar;
  const cadera = [0, 0];
  const medio = pt(cadera, 180 - (pose.t - col / 2), pr.torso / 2), arriba = 180 - (pose.t + col / 2);
  const cuello = pt(medio, arriba, pr.torso / 2), hombro = pt(medio, arriba, pr.torso / 2 - 0.22);
  const cabeza = pt(cuello, arriba, pr.cuello + pr.cabeza * pr.sube);
  const dc = mira * Math.sin((pose.cad || 0) * rad) * ANCHO_CADERA, dh = mira * Math.sin((pose.hom || 0) * rad) * ANCHO_HOMBRO;
  const bases = { aF: [hombro[0] + dh, hombro[1]], aB: [hombro[0] - dh, hombro[1]], lF: [dc, 0], lB: [-dc, 0] };
  const lado = k => { const br = k[0] === 'a', L = lar[k] || 1, a = pt(bases[k], pose[k][0], (br ? pr.brazo : pr.muslo) * L); return [a, pt(a, pose[k][1], (br ? pr.ante : pr.pierna) * L)]; };
  const e = { cadera, medio, cuello, hombro, cabeza, bases, aF: lado('aF'), aB: lado('aB'), lF: lado('lF'), lB: lado('lB'), giroCabeza: (pose.t + col / 2) * 0.6 + (pose.c || 0) };
  e.bajo = Math.max(e.lF[1][1] + pr.pie[1], e.lB[1][1] + pr.pie[1], e.aF[1][1] + pr.mano, e.aB[1][1] + pr.mano, cabeza[1] + pr.cabeza * 0.75);
  return e;
}

export function instalar({ THREE, escena, personajes, U, LIENZO, CAD, C, IMG }) {
  for (const p of personajes) {
    p.previa2 = null; p.historia = [];
    p.calcos = [0, 1, 2].map(() => {
      const cv = document.createElement('canvas'); cv.width = cv.height = LIENZO / 2;
      const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace;
      const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: tex, transparent: true, opacity: 0.3, depthWrite: false, side: THREE.DoubleSide }));
      m.visible = false; m.renderOrder = -1; escena.add(m); return { cv, tex, m };
    });

    p.dibujar2 = function (pose, mira, cabeza, borron, opaco = 1, extra = null) {
      const g = this.cx, pr = this.pr, e = esqueleto2(pr, pose, mira);
      const lapizOscuro = extra && extra.boceto !== undefined && extra.boceto !== null;          // sobre la hoja clara la línea clara de la paleta de noche no se ve (prueba del 2026-12-08): el lápiz es oscuro
      const tinta = lapizOscuro ? '#2B2420' : (this.id === 'duda' ? (C.rival || C.linea) : C.linea);          // tras el cruce también el rival va en tinta: su ficha dice fucsia solo en la hoja de noche
      g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, LIENZO, LIENZO);
      const est = pose.est || 1;
      if (est !== 1) {                                             // estirar o aplastar a lo largo del eje cadera → cuello, con el pie más bajo fijo
        const ax = Math.atan2(e.cuello[0], -e.cuello[1]), cx0 = CAD[0], cy0 = CAD[1] + e.bajo * U;
        g.translate(cx0, cy0); g.rotate(ax); g.scale(1 / Math.sqrt(est), est); g.rotate(-ax); g.translate(-cx0, -cy0);
      }
      if (pose.apl) { const cy0 = CAD[1] + e.bajo * U; g.translate(CAD[0], cy0); g.scale(1 + 0.45 * pose.apl, 1 - 0.55 * pose.apl); g.translate(-CAD[0], -cy0); }
      const boceto = extra && extra.boceto !== undefined && extra.boceto !== null;          // segunda técnica (A17): trazo de cuaderno, a lápiz, con doble línea que tiembla cada 3 fotogramas
      let ox = 0, oy = 0, pasada = 1;
      const px = q => [CAD[0] + q[0] * U + ox, CAD[1] + q[1] * U + oy];
      const pluma = (alfa, grosor = pr.g) => { g.globalAlpha = alfa; g.strokeStyle = tinta; g.fillStyle = tinta; g.lineWidth = grosor * U * ((extra && extra.grueso) || 1) * (boceto ? 0.82 : 1); g.globalAlpha = alfa * pasada; g.lineCap = 'round'; g.lineJoin = 'round'; };
      const traza = (pts, alfa) => { pluma(alfa); g.beginPath(); pts.forEach((q, i) => { const w = px(q); i ? g.lineTo(w[0], w[1]) : g.moveTo(w[0], w[1]); }); g.stroke(); };
      const columna = (es, alfa) => {                              // el torso, en curva: pasa por el punto medio
        pluma(alfa); const a = px(es.cadera), m = px(es.medio), b = px(es.cuello), k = [2 * m[0] - (a[0] + b[0]) / 2, 2 * m[1] - (a[1] + b[1]) / 2];
        g.beginPath(); g.moveTo(a[0], a[1]); g.quadraticCurveTo(k[0], k[1], b[0], b[1]); g.stroke();
        if (es.bases.lF[0] !== es.bases.lB[0]) traza([es.bases.lB, es.bases.lF], alfa);      // la cadera girada se ve como un trazo corto
        if (es.bases.aF[0] !== es.bases.aB[0]) traza([es.bases.aB, es.bases.aF], alfa);
      };
      const miembro = (es, k, alfa) => {
        traza([es.bases[k], es[k][0], es[k][1]], alfa);
        const q = px(es[k][1]); pluma(alfa); g.beginPath();
        if (k[0] === 'a') {
          const tipo = (pose.mano || NEUTRO.mano)[k];
          if (tipo === 'abierta') {                                // palma: tres trazos cortos en la dirección del antebrazo
            const c = es[k][0], d = [es[k][1][0] - c[0], es[k][1][1] - c[1]], n = Math.hypot(d[0], d[1]) || 1, u = [d[0] / n, d[1] / n], v = [-u[1], u[0]];
            g.arc(q[0], q[1], pr.mano * 0.9 * U, 0, 7); g.fill(); pluma(alfa, pr.g * 0.6);
            for (const s of [-1, 0, 1]) { g.beginPath(); g.moveTo(q[0], q[1]); g.lineTo(q[0] + (u[0] * 0.3 + v[0] * 0.13 * s) * U, q[1] + (u[1] * 0.3 + v[1] * 0.13 * s) * U); g.stroke(); }
          } else { g.arc(q[0], q[1], pr.mano * 1.35 * U, 0, 7); g.fill(); }
        } else {
          const a = ((pose.pie || NEUTRO.pie)[k] || 0) * Math.PI / 180;
          g.save(); g.translate(q[0], q[1]); g.rotate(mira * a); g.beginPath(); g.ellipse(mira * pr.pie[0] * 0.6 * U, 0, pr.pie[0] * U, pr.pie[1] * U, 0, 0, 7); g.fill(); g.restore();
        }
      };
      const arco = (k) => {                                        // arco de borrón: el barrido del miembro entre el fotograma anterior y este
        const a = this.previa2; if (!a || a.mira !== mira || !(extra && extra.arco && extra.arco.includes(k))) return;
        const p0 = a.e[k][1], p1 = e[k][1]; if (Math.hypot(p1[0] - p0[0], p1[1] - p0[1]) < UMBRAL_ARCO) return;
        const c0 = px(a.e[k][0]), c1 = px(e[k][0]), q0 = px(p0), q1 = px(p1);
        pluma(0.34); g.beginPath(); g.moveTo(c0[0], c0[1]); g.lineTo(q0[0], q0[1]);
        const m = [(q0[0] + q1[0]) / 2 + (q1[1] - q0[1]) * 0.18 * -mira, (q0[1] + q1[1]) / 2 + (q1[0] - q0[0]) * 0.18 * mira];
        g.quadraticCurveTo(m[0], m[1], q1[0], q1[1]); g.lineTo(c1[0], c1[1]); g.closePath(); g.fill();
        for (const u of [0.4, 0.72]) { g.globalAlpha = 0.2 + 0.2 * u; g.lineWidth = pr.g * U; g.beginPath(); g.moveTo(c0[0] + (c1[0] - c0[0]) * u, c0[1] + (c1[1] - c0[1]) * u); g.lineTo(q0[0] + (q1[0] - q0[0]) * u, q0[1] + (q1[1] - q0[1]) * u); g.stroke(); }
      };
      if (boceto) {          // pasada de abajo: la misma figura, corrida 2–3 px y más clara (la línea repasada del lápiz)
        const s = extra.boceto * 1.0; const sp = 3.4 * (extra.separa || 1); ox = Math.sin(s * 12.9898) * sp; oy = Math.cos(s * 78.233) * sp; pasada = 0.5;          // `extra.separa` (opcional, por defecto 1): separa más la segunda línea cuando la figura es pequeña
        for (const k of ['lB', 'aB', 'lF', 'aF']) miembro(e, k, opaco); columna(e, opaco); ox = oy = 0; pasada = 0.92;
      }
      for (const k of ['lB', 'aB']) { arco(k); miembro(e, k, opaco); }
      columna(e, opaco);
      const im = (lapizOscuro && IMG['clara:' + cabeza]) || IMG[cabeza], q = px(e.cabeza), s = pr.sprite;
      g.save(); g.globalAlpha = opaco; g.translate(q[0], q[1]); g.scale(mira, 1); g.rotate(e.giroCabeza * Math.PI / 180);
      if (extra && extra.papel) { g.fillStyle = C.fondo; g.beginPath(); g.arc(0, s * 0.05, s * 0.255, 0, 7); g.fill(); }
      g.drawImage(im, -s / 2, -s / 2, s, s); g.restore();
      for (const k of ['lF', 'aF']) { arco(k); miembro(e, k, opaco); }
      if (extra && extra.arma) this.arma(e, pose, px, mira, extra.arma);
      if (extra && extra.lapiz) {                                  // el lápiz mostaza de Tin (rasgo fijo de su ficha), en la mano que NO golpea: sigue al antebrazo
        const k = extra.lapiz, q = px(e[k][1]), c0 = px(e[k][0]), L = 0.95 * U, a = Math.atan2(q[1] - c0[1], q[0] - c0[0]) - mira * 1.15;
        g.save(); g.globalAlpha = opaco; g.translate(q[0], q[1]); g.rotate(a); g.lineCap = 'butt';
        g.strokeStyle = C.linea; g.lineWidth = 0.26 * U; g.beginPath(); g.moveTo(-0.5 * L, 0); g.lineTo(0.62 * L, 0); g.stroke();
        g.strokeStyle = '#E8B33B'; g.lineWidth = 0.16 * U; g.beginPath(); g.moveTo(-0.42 * L, 0); g.lineTo(0.5 * L, 0); g.stroke();
        g.strokeStyle = '#D9583B'; g.beginPath(); g.moveTo(-0.5 * L + 3, 0); g.lineTo(-0.36 * L, 0); g.stroke();
        g.fillStyle = C.linea; g.beginPath(); g.moveTo(0.5 * L, -0.13 * U); g.lineTo(0.78 * L, 0); g.lineTo(0.5 * L, 0.13 * U); g.closePath(); g.fill();
        g.restore();
      }
      g.globalAlpha = 1; g.setTransform(1, 0, 0, 1, 0, 0);
      this.tex.needsUpdate = true; this.previa = e; this.previa2 = { e, mira };
      return e;
    };

    // después de colocar: calcos del cuerpo entero en el mundo (los 3 fotogramas pares anteriores), solo si el guion los pide
    p.despues = function (extra) {
      const n = extra && extra.calcos ? Math.min(3, extra.calcos) : 0, m = this.malla;
      const copia = document.createElement('canvas'); copia.width = copia.height = LIENZO / 2; copia.getContext('2d').drawImage(this.cv, 0, 0, LIENZO / 2, LIENZO / 2);
      this.historia.push({ cv: copia, pos: m.position.clone(), esc: m.scale.clone(), rot: m.rotation.clone(), visible: m.visible });
      if (this.historia.length > 7) this.historia.shift();
      this.calcos.forEach((c, i) => {
        const h = this.historia[this.historia.length - 1 - 2 * (i + 1)];
        c.m.visible = i < n && !!h && h.visible; if (!c.m.visible) return;
        const g = c.cv.getContext('2d'); g.clearRect(0, 0, c.cv.width, c.cv.height); g.drawImage(h.cv, 0, 0); c.tex.needsUpdate = true;
        c.m.position.copy(h.pos); c.m.position.z -= 0.01 * (i + 1); c.m.scale.copy(h.esc); c.m.rotation.copy(h.rot); c.m.material.opacity = [0.42, 0.26, 0.14][i];
      });
    };
  }
}
