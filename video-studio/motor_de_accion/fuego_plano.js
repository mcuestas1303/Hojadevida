// Fuego plano del canal: llamas y bola de fuego de dos tonos con escalón duro (núcleo y borde de la paleta), 3 dibujos de 2 f.
// Sale del short 4 (donde vivía dentro del guion). Uso en un guion:
//   import { fuegoPlano } from '../fuego_plano.js';
//   const FU = fuegoPlano(m, 5005);
//   FU.llama(x, y, z, f => alto en u (0 = apagada));
//   FU.bola(x, y, z, f0, { crece: 10, enfria: 4, de: 1.2, a: 2.6, anillo: true });
//   y en cadaCuadro(f):  FU.cuadro(f);
export function fuegoPlano(m, semilla = 4004) {
  const { THREE, C, EASE, escena, lienzo } = m, rastro = m.rastro || (() => {});          // rastro: deja en medidas.efectos en qué fotogramas hay llama o bola a la vista (no cambia lo que se pinta)
  const lerp = (a, b, u) => a + (b - a) * u, entre = (f, a, b) => Math.max(0, Math.min(1, (f - a) / (b - a)));
  let sem = semilla; const az = () => { sem = (sem * 1664525 + 1013904223) >>> 0; return sem / 4294967296; };
  const texDibujo = (w, h, pinta) => { const t = new THREE.CanvasTexture(lienzo(w, h, pinta)); t.colorSpace = THREE.SRGBColorSpace; return t; };
  const texLlama = [0, 1, 2].map(() => texDibujo(256, 320, (g) => {
    const lenguas = 5, pts = []; for (let i = 0; i <= lenguas * 2; i++) { const u = i / (lenguas * 2), x = 20 + 216 * u, y = i % 2 ? 300 - (120 + 170 * az()) * Math.sin(Math.PI * (0.15 + 0.7 * u)) : 300 - 50 * Math.sin(Math.PI * u) - 20 * az(); pts.push([x, y]); }
    const forma = (k, col) => { g.fillStyle = col; g.beginPath(); g.moveTo(128 - 108 * k, 306); for (const [x, y] of pts) g.lineTo(128 + (x - 128) * k, 306 + (y - 306) * k); g.lineTo(128 + 108 * k, 306); g.quadraticCurveTo(128, 320, 128 - 108 * k, 306); g.fill(); };
    forma(1, C.fuego_borde); forma(0.6, C.fuego_nucleo);
  }));
  const texEstallido = [0, 1, 2].map(() => texDibujo(512, 512, (g) => {
    const n = 18, r = []; for (let i = 0; i < n; i++) r.push(i % 2 ? 150 + 50 * az() : 215 + 35 * az());
    const forma = (k, col) => { g.fillStyle = col; g.beginPath(); for (let i = 0; i < n; i++) { const a = i / n * 6.2832; g.lineTo(256 + Math.cos(a) * r[i] * k, 256 + Math.sin(a) * r[i] * k); } g.closePath(); g.fill(); };
    forma(1, C.fuego_borde); forma(0.7, C.fuego_nucleo);
  }));
  const texAnillo = texDibujo(512, 512, (g) => { g.strokeStyle = C.fuego_nucleo; g.lineWidth = 30; g.beginPath(); g.arc(256, 256, 226, 0, 7); g.stroke(); });
  const deCara = [];
  const plano = (tex, w, h) => { const o = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: tex, transparent: true, alphaTest: 0.5, side: THREE.DoubleSide })); o.visible = false; escena.add(o); deCara.push(o); return o; };
  const llamas = [], bolas = [];
  const llama = (x, y, z, tam) => { const o = plano(texLlama[0], 1, 1.25); llamas.push({ o, x, y, z, tam }); return o; };
  const bola = (x, y, z, f0, op = {}) => {
    const b = Object.assign({ crece: 10, enfria: 4, de: 1.2, a: 2.6, anillo: true }, op, { x, y, z, f0, o: plano(texEstallido[0], 1, 1), an: plano(texAnillo, 1, 1) });
    b.o.renderOrder = 1; b.an.renderOrder = 1; bolas.push(b); return b;
  };
  const cuadro = (f) => {
    for (const l of llamas) { const t = l.tam(f); l.o.visible = t > 0.02; if (!l.o.visible) continue; rastro('llama', f); l.o.material.map = texLlama[Math.floor(f / 2) % 3]; l.o.scale.set(t, t, 1); l.o.position.set(l.x, l.y + t * 0.58, l.z); }
    for (const b of bolas) {
      const fin = b.f0 + b.crece + b.enfria;
      b.o.visible = f >= b.f0 && f < fin; if (b.o.visible) rastro('bola', f);
      if (b.o.visible) { const t = lerp(b.de, b.a, EASE.out(entre(f, b.f0, b.f0 + b.crece))) * (1 - 0.6 * EASE.in(entre(f, b.f0 + b.crece, fin))); b.o.material.map = texEstallido[Math.floor(f / 2) % 3]; b.o.scale.set(t, t, 1); b.o.position.set(b.x, b.y, b.z); }
      b.an.visible = b.anillo && f >= b.f0 && f < b.f0 + 8;
      if (b.an.visible) { const t = lerp(b.de, b.a * 1.5, EASE.out(entre(f, b.f0, b.f0 + 8))); b.an.scale.set(t, t, 1); b.an.position.set(b.x, b.y, b.z - 0.05); }
    }
    for (const o of deCara) if (o.visible) o.rotation.y = Math.atan2(m.camara.position.x - o.position.x, m.camara.position.z - o.position.z);
  };
  return { llama, bola, cuadro };
}
