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
  8. todo golpe de fuerza 2 o 3 conecta: en el fotograma de contacto el puño que pega y su estrella quedan sobre la silueta dibujada del que
     recibe (a menos de 0,35 radios de cabeza) el puño se ve fuera de la cabeza de quien pega (en el gancho, a 2 radios o más del centro) y las cabezas no se tocan, para que no se lea
     cabezazo (segundo «no» de continuidad: gancho al aire);
  9. la mano del lápiz de Tin no queda sobre su propia cara (más de 1,15 radios del centro de la cabeza), fuera de un golpe o de un relevo.
 11. nadie se ensaña (regla del Motor tras el «no» del bloque A): quien estorba (empuje) no lleva estrella y sus manos caen sobre el cuerpo, no sobre la
     cabeza; y nadie recibe un golpe de fuerza 2 o 3 fuera de guardia, salvo dentro de un combo (golpe anterior a 30 fotogramas o menos). En los toques de
     fuerza 1 también se exige aire entre las dos cabezas (comprobación 8).
 10. lo real y lo dibujado no se cambian sin gesto (regla del piloto, orden del Motor, sección 13): el primer fotograma en que se ve una lámina de
     un tipo (real o dibujado) que no estaba en el fotograma anterior cae dentro de un gesto declarado por el guion (`B.gesto(q, f0, f1)`), y
     ninguna lámina aparece ya grande: entra con menos de 0,15 del ancho del cuadro o desde fuera del cuadro (por movimiento, no por corte).
Sale con 0 si todo pasa y con 1 si algo falla. No reemplaza a los oficios: no ve lectura, intención ni gusto.
"""
import json, math, pathlib, sys

TOPE_RIVAL, MAX_CALCOS, MIN_CELDAS, TOPE_CONTACTO = 1.5, 4, 2, 0.35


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
    golpe = lambda f, a, b: any({a, b} == {j['pega'], j['recibe']} and j['k'] - 10 <= f <= (j.get('L', j['k']) + 8 if j.get('jugada') == 'agarre' else j['k'] + 16) for j in jug)          # el agarre sostiene hasta soltar (L): se tocan mientras dura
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
    cortes = {p['f0'] for p in med.get('planos', [])}          # un corte de cámara mueve a todos en pantalla: no es un salto
    libre = lambda f, q: f in cortes or any(q in (j['pega'], j['recibe']) and j['k'] - 6 <= f <= j['k'] + 3 for j in jug) or any(q == j['recibe'] and 'L' in j and j['L'] - 1 <= f <= j['L'] + 14 for j in jug)
    malos = {}
    for a, b in zip(pistas, pistas[1:]):
        if not dentro(b['f']) or not dentro(a['f']): continue
        for q in ('tin', 'tan', 'duda'):
            if not (a.get(q, {}).get('v') and b.get(q, {}).get('v')): continue
            d = math.hypot(b[q]['c'][0] - a[q]['c'][0], b[q]['c'][1] - a[q]['c'][1])
            if d > 1.2 * b[q]['r'] and not libre(b['f'], q): malos.setdefault(q, []).append(b['f'])
    linea(not malos, 'saltos de cabeza de un fotograma fuera de un golpe: ' + ('ninguno' if not malos else '; '.join(f'{q} en {tramos(v)}' for q, v in malos.items())))

    # 8. golpe conecta
    con = [c for c in oc.get('contactos', []) if dentro(c['f'])]; fuertes = [j for j in jug if j.get('fuerza', 0) >= 2 and dentro(j['k'])]
    malos = [f"{j['jugada']} de {j['pega']} en f{j['k']}: sin medir" for j in fuertes if not any(c['f'] == j['k'] and c['pega'] == j['pega'] for c in con)]
    for c in con:
        tope = TOPE_CONTACTO * c['radio']; fuerte = c['fuerza'] >= 2; toque = c['jugada'] in ('empuja', 'coloca', 'agarre')
        if c.get('entre_cabezas', 99) < 0.5 * c['radio'] and not fuerte: malos.append(f"{c['jugada']} de {c['pega']} en f{c['f']}: las cabezas se tocan (hueco de {c['entre_cabezas']} px)")
        if not (fuerte or toque): continue
        if c['dist'] > tope or (c.get('estrella', True) and c['dist_estrella'] > tope): malos.append(f"{c['jugada']} de {c['pega']} en f{c['f']}: puño a {c['dist']} px y estrella a {c['dist_estrella']} px de {c['recibe']} (tope {tope:.0f})")
        if fuerte and c['puno_a_cabeza'] < (2.0 if c['jugada'] == 'gancho_ascendente' else 1.15) * c['radio']: malos.append(f"{c['jugada']} de {c['pega']} en f{c['f']}: el puño queda sobre su propia cabeza o pegado a ella ({c['puno_a_cabeza']} px, radio {c['radio']})")
        if fuerte and c.get('entre_cabezas', 99) < 0.5 * c['radio']: malos.append(f"{c['jugada']} de {c['pega']} en f{c['f']}: las cabezas se tocan (hueco de {c['entre_cabezas']} px): se lee cabezazo")
    bien = ('todos (' + ', '.join(f"f{c['f']} {c['jugada']}: mano a {c['dist']} px" for c in con if c['fuerza'] >= 2 or c['jugada'] in ('empuja', 'coloca')) + ')') if con else 'no hay ninguno en el tramo'
    linea(not malos, 'golpes y toques que conectan, con aire entre las cabezas: ' + (bien if not malos else '; '.join(malos)))

    # 11. nadie se ensaña (regla del Motor, 2026-12-05): quien estorba lo hace con el cuerpo, y nadie recibe un golpe fuerte sin haber vuelto a guardia
    malos = []
    for c in con:
        if c.get('estorba'):
            if c.get('estrella', True): malos.append(f"empuje de {c['pega']} en f{c['f']}: lleva estrella de golpe")
            if c['mano_a_cabeza_recibe'] < 1.15 * c['radio_recibe']: malos.append(f"empuje de {c['pega']} en f{c['f']}: la mano cae sobre la cabeza de {c['recibe']} ({c['mano_a_cabeza_recibe']} px del centro, radio {c['radio_recibe']})")
        if c['fuerza'] >= 2 and c.get('estado_recibe') not in ('', 'guardia', None):
            antes = [j['k'] for j in jug if j['recibe'] == c['recibe'] and j['k'] < c['f']]
            if not antes or c['f'] - max(antes) > 30: malos.append(f"{c['jugada']} de {c['pega']} en f{c['f']}: {c['recibe']} lo recibe «{c['estado_recibe']}», sin haber vuelto a guardia (el golpe anterior fue hace {c['f'] - max(antes) if antes else '—'} fotogramas)")
    linea(not malos, 'nadie se ensaña (quien estorba no golpea; golpe fuerte solo a quien está en guardia o dentro de un combo): ' + ('se cumple' if not malos else '; '.join(malos)))

    # 9. la mano del lápiz fuera de la cara
    sobre = []
    for p in pistas:
        d = p.get('tin')
        if not dentro(p['f']) or not d or not d.get('v'): continue
        act = [l for l in lap if l['f0'] <= p['f'] <= l['f1']]
        if not act or any(a <= p['f'] <= b for a, b in rel) or any('tin' in (j['pega'], j['recibe']) and j['k'] - 6 <= p['f'] <= j['k'] + 3 for j in jug): continue
        h = d['m'] if act[-1]['mano'] == 'aF' else d['mb']
        if math.hypot(h[0] - d['c'][0], h[1] - d['c'][1]) <= 1.15 * d['r']: sobre.append(p['f'])
    linea(not sobre, 'mano del lápiz de Tin fuera de su cara: ' + ('siempre' if not sobre else 'encima en ' + tramos(sobre)))

    # 10. real <-> dibujado solo con gesto
    lams, gestos = med.get('laminas', []), med.get('gestos', [])
    if lams:
        tipos = lambda f: {l['tipo'] for l in lams if f in l['_v'] and l['tipo'] != 'objeto'}          # los objetos de paso (guiños) no son ni «donde estamos» ni «la comparación»
        for l in lams: l['_v'] = set(l['visto'])
        malos = []
        for f in range(max(f0, 1), f1 + 1):
            nuevos = tipos(f) - tipos(f - 1)
            for tp in nuevos:
                if not any(g['f0'] <= f <= g['f1'] for g in gestos): malos.append(f'aparece lo {tp} en f{f} sin gesto declarado')
        for l in lams:
            e = l.get('entra')
            if not e or e['f'] == 0 or not dentro(e['f']): continue
            if e['ancho'] > 0.15 * e['cuadro'] and e['centro_dentro']: malos.append(f"«{l['nombre']}» aparece de golpe en f{e['f']} con {e['ancho']} px de ancho")
        linea(not malos, 'lo real y lo dibujado cambian solo con gesto: ' + (f"sí ({len(lams)} láminas, {len(gestos)} gestos)" if not malos else '; '.join(malos)))

    # 13. nadie se da vuelta de golpe: fuera de un golpe, el cuerpo (de la cadera a la cabeza) no gira más de 60° de un fotograma al siguiente (giro del dibujo, `g` en pistas.json)
    #     (visto en el bloque C: al terminar una consecuencia el rival quedaba cabeza abajo y aparecía de pie en el fotograma siguiente)
    malos = {}
    for a, b in zip(pistas, pistas[1:]):
        if not dentro(b['f']) or not dentro(a['f']) or b['f'] in cortes: continue
        for q in ('tin', 'tan', 'duda'):
            da, db = a.get(q, {}), b.get(q, {})
            if not (da.get('v') and db.get('v')) or 'g' not in da or 'g' not in db: continue
            g = abs((math.degrees(db['g'] - da['g']) + 180) % 360 - 180)          # g: giro del dibujo que anota el motor en cada fotograma
            if g > 60 and not any(q in (j['pega'], j['recibe']) and j['k'] - 6 <= b['f'] <= j['k'] + 3 for j in jug): malos.setdefault(q, []).append(b['f'])
    linea(not malos, 'nadie se da vuelta de golpe: ' + ('se cumple' if not malos else '; '.join(f'{q} gira más de 60° en {tramos(v)}' for q, v in malos.items())))

    # 12. el lápiz cambia de mano a la vista: siempre está en una mano o en el aire dentro del cuadro; el salto de mano a mano mide 1,5 radios o menos
    sueltos = med.get('lapiz_suelto', [])
    if sueltos:
        manos = med.get('lapiz', []); cub = lambda f: any(l['f0'] <= f <= l['f1'] for l in manos) or any(t['f0'] <= f <= t['f1'] for t in sueltos)
        ini = min([l['f0'] for l in manos] + [t['f0'] for t in sueltos]); perdido = [t['f1'] for t in sueltos if t.get('sale')]; fin_l = min(perdido) if perdido else f1
        malos = []
        huecos = [f for f in range(max(f0, ini), min(f1, fin_l) + 1) if not cub(f)]
        if huecos: malos.append('no está en ninguna mano ni en el aire en ' + tramos(huecos))
        for t in sueltos:
            if t['salto'] and not t.get('sale') and t['radios'] > 1.5: malos.append(f"salto de f{t['f0']}: {t['radios']} radios (tope 1,5)")
            if not t.get('sale') and t['fuera']: malos.append('vuela fuera del cuadro en ' + tramos(t['fuera']))
            if t.get('rival'): malos.append('pasa sobre la cabeza del rival en ' + tramos(t['rival']))
        linea(not malos, 'el lápiz cambia de mano a la vista: ' + (f"sí ({sum(1 for t in sueltos if t['salto'] and not t.get('sale'))} saltos de mano a mano, el mayor de {max([t['radios'] for t in sueltos if t['salto'] and not t.get('sale')] or [0])} radios)" if not malos else '; '.join(malos)))

    # 14. quien tiene salida declarada hasta el final termina 100 % fuera del cuadro y no vuelve a entrar (piloto del universo, 2026-12-06:
    #     Tin quedó cortado 120 fotogramas porque la cámara, al alejarse, lo volvió a alcanzar, y la salida declarada lo eximía del punto 1)
    malos = []
    for s in sal:
        if s['f1'] < f1 or not dentro(min(max(s['f0'], f0), f1)): continue
        e = {x['f']: x for x in oc['fuera'] if x['quien'] == s['q'] and x['f'] >= s['f0']}
        tot = [f for f, x in e.items() if x['celdas'] >= x['de']]
        if not tot: malos.append(f"{s['q']} nunca termina de salir (salida declarada desde f{s['f0']})"); continue
        F = min(tot); mal = [f for f in range(F, f1 + 1) if f not in e or e[f]['celdas'] < e[f]['de']]
        if mal: malos.append(f"{s['q']} sale en f{F} y vuelve a verse en {tramos(mal)}")
    if sal: linea(not malos, 'quien sale termina fuera del cuadro y no vuelve: ' + ('se cumple' if not malos else '; '.join(malos)))

    # 15. los objetos de paso entran y salen por el borde (nunca nacen ni se apagan dentro del cuadro) y nada cruza a más de 30 px por fotograma
    #     (más rápido se lee como aparición: lo medía solo el control de imagen, después del render largo)
    if lams:
        malos = []; esc_px = (lams[0].get('entra') or {}).get('cuadro', 1920) / 1920
        for l in lams:
            e, s, v = l.get('entra'), l.get('sale'), l.get('vmax') or [0, 0]
            if l['tipo'] == 'objeto' and e and 'nace' in e:
                if e['f'] > 0 and dentro(e['f']) and e['nace']: malos.append(f"«{l['nombre']}» nace dentro del cuadro en f{e['f']}")
                if l.get('apaga') is not None and l['apaga'] < f1 and dentro(l['apaga']): malos.append(f"«{l['nombre']}» se apaga dentro del cuadro en f{l['apaga']}")
            # lo que avanza más de 31 px por fotograma deja luz nueva y aislada: se tolera hasta 0,15 % del cuadro (el control de imagen corta en 0,25 %)
            cortes = {p['f0'] for p in med.get('planos', [])}
            for vv, fv, an in l.get('rapidos', []):
                if fv in cortes or not dentro(fv): continue          # en un corte de cámara todo cambia de sitio: no es una aparición
                area = max(0, vv - 31 * esc_px) * an / (1920 * 1080 * esc_px * esc_px)
                if area > 0.0015: malos.append(f"«{l['nombre']}» cruza a {vv} px por fotograma en f{fv} ({area * 100:.2f} % del cuadro de luz nueva; tope 0,15 %)"); break
        linea(not malos, 'objetos de paso entran y salen por el borde, sin cruzar de golpe: ' + ('sí' if not malos else '; '.join(malos)))

        # 16. el rival no queda sobre una lámina de su mismo tono (contraste 3:1 entre su fucsia y el color medio de la lámina), más de 3 fotogramas
        lum = lambda c: sum(k * ((x / 255 / 12.92) if x / 255 <= 0.03928 else ((x / 255 + 0.055) / 1.055) ** 2.4) for k, x in zip((0.2126, 0.7152, 0.0722), c))
        FUCSIA = (236, 64, 200); malos = []
        for l in lams:
            c, sobre = l.get('color'), [f for f in l.get('sobre', []) if dentro(f)]
            if not c or len(sobre) <= 3: continue
            a_, b_ = sorted((lum(FUCSIA), lum(c)), reverse=True); cr = (a_ + 0.05) / (b_ + 0.05)
            if cr < 3: malos.append(f"sobre «{l['nombre']}» en {tramos(sobre)} (contraste {cr:.2f}:1)")
        linea(not malos, 'el rival no se pierde sobre una lámina de su tono: ' + ('se cumple' if not malos else '; '.join(malos)))

    # 17. el telón de papel a medio fundir deja al rival sin contraste (su fucsia contra un gris): con el rival en cuadro, a lo sumo 3
    #     fotogramas seguidos por debajo de 3:1, contando solo al rival que está delante del telón (piloto del universo, 2026-12-06: el fundido de apertura duraba 8 y lo vio recién el
    #     control de imagen, después de 81 minutos de render)
    if med.get('papel'):
        lum = lambda c: sum(k * ((x / 255 / 12.92) if x / 255 <= 0.03928 else ((x / 255 + 0.055) / 1.055) ** 2.4) for k, x in zip((0.2126, 0.7152, 0.0722), c))
        FUCSIA = (236, 64, 200); rec = [j['recibe'] for j in jug]; rivales = {max(set(rec), key=rec.count)} if rec else set(); malos = []          # el rival: quien más golpes recibe
        for tel in med['papel']:
            h = tel['color'].lstrip('#'); col = [int(h[i:i + 2], 16) for i in (0, 2, 4)]; bajos = []
            for f, o in tel['medios']:
                if not dentro(f): continue
                delante = [q for q in rivales if (pistas[f].get(q) or {}).get('v') and pistas[f][q]['pos'][2] > tel.get('z', -1e9)]      # el telón tapa a quien queda detrás: ese no pierde contraste, se cubre
                if not delante: continue
                a_, b_ = sorted((lum(FUCSIA), lum([c * o for c in col])), reverse=True)
                if (a_ + 0.05) / (b_ + 0.05) < 3: bajos.append(f)
            tramo, largos = [], []
            for f in bajos + [None]:
                if tramo and f == tramo[-1] + 1: tramo.append(f); continue
                if len(tramo) > 3: largos.append(f'f{tramo[0]}–f{tramo[-1]}')
                tramo = [f] if f is not None else []
            if largos: malos.append('telón a medio fundir con el rival en cuadro en ' + ', '.join(largos))
        linea(not malos, 'el fundido del papel no deja al rival sin contraste más de 3 fotogramas: ' + ('se cumple' if not malos else '; '.join(malos)))

    print('CONTROL DE PERSONAJES: ' + ('PASA' if ok else 'NO PASA'))
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
