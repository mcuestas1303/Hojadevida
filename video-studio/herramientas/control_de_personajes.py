#!/usr/bin/env python3
"""Control automático de los personajes de una pieza del motor de acción, ANTES de pedir firmas (0 créditos).

Uso: python herramientas/control_de_personajes.py <carpeta del render> [fotograma inicial] [fotograma final]

Nace del «no» de continuidad al bloque B del piloto del universo (2026-12-05): lo que un programa puede ver no vuelve a
gastar una firma (motor, ciclo de abaratar). Lee `eventos.json` y `pistas.json`, que escribe el render (sirve SECO=1), con
lo que mide `motor_de_accion/jugadas2.js` sobre la silueta dibujada de cada personaje, y comprueba:
  1. nadie queda cortado por el borde del cuadro, salvo en una salida declarada por el guion (`B.salida(q, f0, f1)`);
  2. nadie se monta sobre otro fuera de un contacto de golpe (de k-10 a k+16 entre quien pega y quien recibe);
  3. los calcos duran 4 fotogramas o menos (DISENO_DE_JUGADAS: 3 o 4);
  4. el rival no pasa del tope: 1,5 veces a Tin de pie, con rizo (hoja del Creador). La escala del motor NO es ese número:
     a escala 1 el rival ya mide 1,30 (guiones/calibra_tamano.js), así que el tope es escala 1,15;
  5. Tin lleva el lápiz en todo fotograma en que se le ve, salvo en un relevo declarado (`B.relevo(f0, f1)`);
  6. a Tin y a Tan se les ve al menos una mano: fuera de su propia cabeza y separada de sus piernas;
  7. ninguna cabeza salta más de 1,2 radios de un fotograma al siguiente fuera de un golpe (de k-6, la anticipación, a k+3) o de un despegue.
Sale con 0 si todo pasa y con 1 si algo falla. No reemplaza a los oficios: no ve lectura, intención ni gusto.
"""
import json, math, pathlib, sys

TOPE_RIVAL, MAX_CALCOS, MIN_CELDAS = 1.5, 4, 2


def tramos(fs):
    fs = sorted(set(fs)); out = []
    for f in fs:
        if out and f - out[-1][1] <= 1: out[-1][1] = f
        else: out.append([f, f])
    return ', '.join(f'f{a}' if a == b else f'f{a}–f{b}' for a, b in out[:8]) + (' …' if len(out) > 8 else '')


def dseg(p, a, b):
    ax, ay, bx, by = a[0], a[1], b[0], b[1]; dx, dy = bx - ax, by - ay; L = dx * dx + dy * dy
    u = 0 if not L else max(0, min(1, ((p[0] - ax) * dx + (p[1] - ay) * dy) / L))
    return math.hypot(p[0] - ax - u * dx, p[1] - ay - u * dy)


def main():
    carpeta = pathlib.Path(sys.argv[1]); ev = json.loads((carpeta / 'eventos.json').read_text(encoding='utf-8')); med = ev['medidas']
    pistas = json.loads((carpeta / 'pistas.json').read_text(encoding='utf-8'))
    f0 = int(sys.argv[2]) if len(sys.argv) > 2 else 0; f1 = int(sys.argv[3]) if len(sys.argv) > 3 else len(pistas) - 1
    dentro = lambda f: f0 <= f <= f1
    oc, jug = med['personajes'], [j for j in med.get('jugadas', []) if 'k' in j]
    cons = [j for j in med.get('jugadas', []) if 'consecuencia' in j]
    ok = True

    def linea(pasa, texto):
        nonlocal ok; ok = ok and pasa; print(('PASA · ' if pasa else 'NO PASA · ') + texto)

    # 1. cortados por el borde
    sal = med.get('salidas', [])
    malos = {}
    for e in oc['fuera']:
        if dentro(e['f']) and e['celdas'] >= MIN_CELDAS and not any(s['q'] == e['quien'] and s['f0'] <= e['f'] <= s['f1'] for s in sal):
            malos.setdefault(e['quien'], []).append(e['f'])
    linea(not malos, 'cortados por el borde del cuadro: ' + ('ninguno' if not malos else '; '.join(f'{q} en {tramos(v)}' for q, v in malos.items())))

    # 2. montados uno sobre otro fuera de un golpe
    golpe = lambda f, a, b: any({a, b} == {j['pega'], j['recibe']} and j['k'] - 10 <= f <= j['k'] + 16 for j in jug)
    malos = {}
    for e in oc['solape']:
        if dentro(e['f']) and e['celdas'] >= MIN_CELDAS and not golpe(e['f'], e['a'], e['b']):
            malos.setdefault(e['a'] + ' y ' + e['b'], []).append(e['f'])
    linea(not malos, 'personajes montados fuera de un golpe: ' + ('ninguno' if not malos else '; '.join(f'{q} en {tramos(v)}' for q, v in malos.items())))

    # 3. calcos
    largos = [c for c in med.get('calcos', []) if c['f1'] - c['f0'] + 1 > MAX_CALCOS and c['f1'] >= f0 and c['f0'] <= f1]
    linea(not largos, f'calcos de {MAX_CALCOS} fotogramas o menos: ' + ('todos' if not largos else '; '.join(f"{c['q']} f{c['f0']}–f{c['f1']} ({c['f1'] - c['f0'] + 1})" for c in largos)))

    # 4. tamaño del rival
    base = med.get('rival_base', 1.30); esc = max((p['duda']['esc'] for p in pistas if dentro(p['f']) and p.get('duda', {}).get('v')), default=0)
    linea(esc * base <= TOPE_RIVAL * 1.02, f'tamaño del rival: {esc * base:.2f} veces a Tin de pie (escala {esc} × base {base}); tope {TOPE_RIVAL}')

    # 5. lápiz de Tin
    lap, rel = [l for l in med.get('lapiz', []) if l['q'] == 'tin'], med.get('relevos', [])
    sin = [p['f'] for p in pistas if dentro(p['f']) and p.get('tin', {}).get('v') and not any(l['f0'] <= p['f'] <= l['f1'] for l in lap) and not any(a <= p['f'] <= b for a, b in rel)]
    linea(not sin, 'lápiz de Tin: ' + ('en todos los fotogramas en que se le ve' if not sin else 'falta en ' + tramos(sin)))

    # 6. brazos a la vista
    malos = {}
    for p in pistas:
        if not dentro(p['f']): continue
        for q in ('tin', 'tan'):
            d = p.get(q)
            if not d or not d.get('v') or 'mb' not in d: continue
            r = d['r']; a_la_vista = False
            for h in (d['m'], d['mb']):
                if math.hypot(h[0] - d['c'][0], h[1] - d['c'][1]) > 1.15 * r and dseg(h, d['k'], d['pie']) > 0.35 * r and dseg(h, d['k'], d['pa']) > 0.35 * r: a_la_vista = True
            if not a_la_vista: malos.setdefault(q, []).append(p['f'])
    linea(not malos, 'manos a la vista (Tin y Tan): ' + ('siempre' if not malos else '; '.join(f'{q} sin mano visible en {tramos(v)}' for q, v in malos.items())))

    # 7. saltos de un fotograma
    libre = lambda f, q: any(q in (j['pega'], j['recibe']) and j['k'] - 6 <= f <= j['k'] + 3 for j in jug) or any(q == j['recibe'] and 'L' in j and j['L'] - 1 <= f <= j['L'] + 14 for j in jug)
    malos = {}
    for a, b in zip(pistas, pistas[1:]):
        if not dentro(b['f']) or not dentro(a['f']): continue
        for q in ('tin', 'tan', 'duda'):
            if not (a.get(q, {}).get('v') and b.get(q, {}).get('v')): continue
            d = math.hypot(b[q]['c'][0] - a[q]['c'][0], b[q]['c'][1] - a[q]['c'][1])
            if d > 1.2 * b[q]['r'] and not libre(b['f'], q): malos.setdefault(q, []).append(b['f'])
    linea(not malos, 'saltos de cabeza de un fotograma fuera de un golpe: ' + ('ninguno' if not malos else '; '.join(f'{q} en {tramos(v)}' for q, v in malos.items())))

    print('CONTROL DE PERSONAJES: ' + ('PASA' if ok else 'NO PASA'))
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
