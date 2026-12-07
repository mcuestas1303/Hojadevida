#!/usr/bin/env python3
"""Partitura medida: lo que la pieza hizo de verdad, tramo por tramo, al lado de lo que pedía la partitura (0 créditos).

Uso: python herramientas/partitura_medida.py <carpeta del render> [--proyecto <nombre>] [--md salida.md] [--pieza final.mp4]

Origen: el dueño vio el piloto TIN-EN-L-001 «cortado», lento, con silencios y con la voz plana, y cinco firmas lo habían
aprobado porque ningún programa medía nada de eso (`metodo/registro_de_fallos.md`; diagnóstico en el proyecto del piloto).
Sirve a las cinco firmas, a la comprobación del director creativo y a la sección 4 de `plantillas/partitura_emocional.md`.

Lee de la carpeta (o del proyecto, si se da `--proyecto`):
  eventos.json           del motor: golpes (`medidas.jugadas[].k`) y número de fotogramas
  linea_de_tiempo.json   líneas de voz con sus fotogramas (carpeta, o <proyecto>/05_audio/)
  partitura.json         tramos y topes (carpeta, o <proyecto>/02_prompt/). Sin ella mide en ventanas de 10 s y solo informa
  movimiento.json        parte del cuadro que cambia de un fotograma al siguiente; si falta y hay fotogramas, se calcula y se guarda
Con `--proyecto` añade las medidas de voz de cada línea (`medir_voz.py`) y el cambio respecto al tramo anterior.
Con `--pieza` mide además el mp4 terminado con `medir_referencia.py`, la misma vara con que el Motor midió las referencias
(`estudios/2026-12-07_medida_de_las_referencias.md`): golpes de imagen, cortes, racha quieta, silencio del sonido. Solo informa;
queda en `<carpeta>/como_referencia.json` y dentro de `partitura_medida.json` (`como_referencia`).

Qué mide por tramo: golpes y golpes por 10 s; tiempo con menos del 2 % del cuadro en movimiento y el tramo quieto más largo;
tiempo con TODOS los personajes con la pose congelada (de `pistas.json`: se mide en seco; tope `personajes_congelados_s`);
porcentaje con voz y el silencio de voz más largo; luz y saturación medias (si hay fotogramas); voz frente al tramo anterior.
Da NO PASA solo contra los topes que traiga `partitura.json` (`topes`: `silencio_voz_s`, `imagen_quieta_s`,
`golpes_10s_respiro` como mínimo de cualquier tramo; por tramo, `golpes_10s`). Un silencio escrito a propósito
(`sonido.silencio_s`) y el tramo de cierre (`paso: "cierre"`) no cuentan para el tope de voz ni de imagen quieta.
Todos los topes son hipótesis hasta medirlos en las referencias; este programa filtra errores, no dice que la pieza emocione.
"""
import json, pathlib, subprocess, sys
import numpy as np

QUIETO = 0.02          # menos del 2 % del cuadro cambiando = imagen quieta (definición del diagnóstico del piloto)
FALTA_GOLPES = 0.75    # hipótesis: medidos por debajo del 75 % de los pedidos = NO PASA


def movimiento(carpeta):
    """Parte del cuadro (a 320×180, umbral 12/255) que cambia de cada fotograma al siguiente. Se guarda: tarda ≈ 0,1 s por fotograma."""
    f = carpeta / 'movimiento.json'
    if f.exists(): return json.load(open(f, encoding='utf-8'))
    fs = sorted((carpeta / 'fotogramas').glob('f_*.jpg'))
    if len(fs) < 2: return None
    from PIL import Image
    prev, frac, luz, sat = None, [], [], []
    for i, p in enumerate(fs):
        im = Image.open(p).convert('RGB').resize((320, 180), Image.BILINEAR)
        a = np.asarray(im.convert('L'), dtype=np.int16)
        if prev is not None: frac.append(round(float((np.abs(a - prev) > 12).mean()), 4))
        prev = a
        if i % 5 == 0:
            h = np.asarray(im.convert('HSV'), dtype=np.float64); luz.append(round(float(a.mean() / 255), 3)); sat.append(round(float(h[..., 1].mean() / 255), 3))
    r = {'frac': frac, 'cada': 5, 'luz': luz, 'sat': sat}
    json.dump(r, open(f, 'w', encoding='utf-8', newline='\n')); return r


def poses_fijas(carpeta, N):
    """Por fotograma, si TODOS los personajes a la vista tienen la pose congelada: ninguno de sus puntos (cabeza, manos, pies) se
    movió más de 2 px respecto a su cadera en el último medio segundo (15 fotogramas; las pistas vienen en píxeles enteros, así que
    de un fotograma al siguiente el redondeo tapa una respiración lenta). Sale de `pistas.json`: se mide en seco, sin render.
    Devuelve (todos_fijos[f], alguno_a_la_vista[f]) o None."""
    f = carpeta / 'pistas.json'
    if not f.exists(): return None
    P = json.load(open(f, encoding='utf-8')); todos, hay = np.zeros(N, bool), np.zeros(N, bool); antes = {}; VENTANA, PX = 15, 2
    for fila in P:
        n = fila.get('f');
        if n is None or n >= N: continue
        fijos, vistos = 0, 0
        for q, d in fila.items():
            if not isinstance(d, dict) or not d.get('v') or not d.get('k'): antes.pop(q, None); continue
            k = d['k']; rel = [(d[c][0] - k[0], d[c][1] - k[1]) for c in ('c', 'm', 'mb', 'pa', 'pie') if isinstance(d.get(c), list)]
            vistos += 1
            h = antes.setdefault(q, []); h.append(rel); del h[:-VENTANA - 1]
            if len(h) > VENTANA and len(h[0]) == len(rel) and max(max(abs(a[0] - b[0]), abs(a[1] - b[1])) for a, b in zip(rel, h[0])) <= PX: fijos += 1
        hay[n] = vistos > 0; todos[n] = vistos > 0 and fijos == vistos
    return todos, hay


def racha(marcas):
    """Largo de la racha más larga de True y dónde empieza."""
    mejor, ini, c, a = 0, 0, 0, 0
    for i, m in enumerate(list(marcas) + [False]):
        if m:
            if c == 0: a = i
            c += 1
        else:
            if c > mejor: mejor, ini = c, a
            c = 0
    return mejor, ini


def main():
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    aqui = pathlib.Path(__file__).resolve().parent; carpeta = pathlib.Path(a[0])
    pdir = aqui.parent / 'proyectos' / a[a.index('--proyecto') + 1] if '--proyecto' in a else None
    busca = lambda nombre, sub: next((p for p in [carpeta / nombre] + ([pdir / sub / nombre] if pdir else []) if p.exists()), None)
    ev = json.load(open(carpeta / 'eventos.json', encoding='utf-8')); N, fps = ev['cuadros'], ev.get('fps', 30)
    golpes = sorted(j['k'] for j in ev['medidas'].get('jugadas', []) if 'k' in j)
    lt = busca('linea_de_tiempo.json', '05_audio'); lineas = sorted(json.load(open(lt, encoding='utf-8'))['lineas'], key=lambda l: l['f0']) if lt else []
    pf = busca('partitura.json', '02_prompt'); par = json.load(open(pf, encoding='utf-8')) if pf else {}
    topes = {k: v for k, v in (par.get('topes') or {}).items() if v is not None}
    if pf:          # con partitura, lo que ella no fije lo ponen los topes de arranque del estudio (herramientas/topes_de_arranque.json)
        arr = json.load(open(aqui / 'topes_de_arranque.json', encoding='utf-8'))
        for k in ('silencio_voz_s', 'imagen_quieta_s'): topes.setdefault(k, arr[k])
    tramos = par.get('tramos') or [{'n': i + 1, 'fotogramas': [f, min(N, f + 10 * fps)]} for i, f in enumerate(range(0, N, 10 * fps))]
    mov = movimiento(carpeta); frac = np.array(mov['frac']) if mov else None
    pf = poses_fijas(carpeta, N); fijos = pf[0] if pf else None
    con_voz = np.zeros(N, bool)
    for l in lineas: con_voz[l['f0']:l['f1']] = True
    voz = {}
    if pdir and lineas:          # medidas de cada línea, para el contraste con el tramo anterior
        sys.path.insert(0, str(aqui)); import medir_voz as mv
        for l in lineas:
            w = pdir / '05_audio' / f"voz_{int(l['id']):02d}_{l['quien'].lower()}.wav"
            if w.exists(): x, sr, g = mv.leer(w); voz[l['id']] = mv.medir(x, sr, l['texto'], g)

    filas, malas, previa = [], [], None
    exento = np.zeros(N, bool)          # cierre y silencios escritos a propósito
    for t in tramos:
        f0, f1 = t['fotogramas']; s = (f1 - f0) / fps; fila = {'n': t['n'], 'fotogramas': [f0, f1], 'segundos': round(s, 1)}
        if t.get('paso') == 'cierre' or (t.get('sonido') or {}).get('silencio_s'): exento[f0:f1] = True
        g = [k for k in golpes if f0 <= k < f1]; fila['golpes'] = len(g); fila['golpes_10s'] = round(len(g) / s * 10, 1) if s else 0
        if frac is not None:
            q = frac[f0:min(f1, len(frac))] < QUIETO; r, ri = racha(q)
            fila['quieto_pct'] = round(100 * float(q.mean())) if len(q) else 0; fila['quieto_max_s'] = round(r / fps, 1); fila['quieto_desde'] = f0 + ri
            i0, i1 = f0 // mov['cada'], max(f0 // mov['cada'] + 1, f1 // mov['cada'])
            fila['luz'] = round(float(np.mean(mov['luz'][i0:i1])), 2); fila['saturacion'] = round(float(np.mean(mov['sat'][i0:i1])), 2)
        if fijos is not None:
            q = fijos[f0:f1]; r, ri = racha(q); fila['congelados_pct'] = round(100 * float(q.mean())) if len(q) else 0; fila['congelados_max_s'] = round(r / fps, 1); fila['congelados_desde'] = f0 + ri
        if lineas:
            v = con_voz[f0:f1]; r, ri = racha(~v); fila['voz_pct'] = round(100 * float(v.mean())); fila['silencio_max_s'] = round(r / fps, 1)
            ms = [voz[l['id']] for l in lineas if f0 <= l['f0'] < f1 and voz.get(l['id'], {}).get('medible')]
            if ms:
                act = {k: float(np.median([m[k] for m in ms if k in m])) for k in ('rango_f0_st', 'intensidad_p95_p10_db', 'f0_mediana_hz', 'silabas_por_s', 'nivel_db')}
                if previa: fila['voz_cambia'] = {'rango_st': round(act['rango_f0_st'] - previa['rango_f0_st'], 1), 'intensidad_db': round(act['intensidad_p95_p10_db'] - previa['intensidad_p95_p10_db'], 1),
                                                 'registro_st': round(12 * float(np.log2(act['f0_mediana_hz'] / previa['f0_mediana_hz'])), 1), 'silabas_s': round(act['silabas_por_s'] - previa['silabas_por_s'], 2),
                                                 'nivel_db': round(act['nivel_db'] - previa['nivel_db'], 1)}
                previa = act
            elif any(f0 <= l['f0'] < f1 for l in lineas) and voz: fila['voz_cambia'] = 'no medible (líneas de menos de 1,5 s de voz)'
        pedido = t.get('golpes_10s') if t.get('golpes_10s') is not None else topes.get('golpes_10s_respiro')
        if pedido and fila['golpes_10s'] < FALTA_GOLPES * pedido and t.get('paso') != 'cierre':
            malas.append(f"NO PASA · tramo {t['n']} (f{f0}–f{f1}): {fila['golpes_10s']} golpes por 10 s; la partitura pide {pedido}")
        fila['pedido'] = {k: t[k] for k in ('emocion', 'intensidad', 'ritmo', 'golpes_10s') if k in t}; filas.append(fila)

    # topes globales: un silencio o una imagen quieta pueden cruzar de un tramo a otro
    def rachas(marcas, tope_s, texto):
        c, ini = 0, 0
        for i, m in enumerate(list(marcas) + [False]):
            if m and not (i < N and exento[i]):
                if c == 0: ini = i
                c += 1
            else:
                if c / fps > tope_s: malas.append(f'NO PASA · {texto} de {c / fps:.1f} s en f{ini}–f{ini + c} (tope {tope_s} s)')
                c = 0
    if 'silencio_voz_s' in topes and lineas: rachas(~con_voz, topes['silencio_voz_s'], 'silencio de voz')
    if 'personajes_congelados_s' in topes and fijos is not None: rachas(fijos, topes['personajes_congelados_s'], 'todos los personajes con la pose congelada')
    if 'imagen_quieta_s' in topes and frac is not None: rachas(frac < QUIETO, topes['imagen_quieta_s'], 'imagen quieta (menos del 2 % del cuadro en movimiento)')

    cab = '| # | Fotogramas | s | Pedido (emoción · int. · ritmo · golpes/10 s) | Golpes/10 s | Quieto % · máx. s | Poses congeladas % · máx. s | Voz % · silencio máx. s | Voz frente al tramo anterior | Luz · sat. |'
    lin = [cab, '|' + '---|' * 10]
    for f in filas:
        p = f['pedido']; vc = f.get('voz_cambia', '—')
        if isinstance(vc, dict): vc = ' · '.join(f'{k} {v:+}' for k, v in vc.items())
        lin.append(f"| {f['n']} | {f['fotogramas'][0]}–{f['fotogramas'][1]} | {f['segundos']} | {' · '.join(str(p.get(k, '—')) for k in ('emocion', 'intensidad', 'ritmo', 'golpes_10s'))} | {f['golpes_10s']} | "
                   f"{f.get('quieto_pct', '—')} · {f.get('quieto_max_s', '—')} | {f.get('congelados_pct', '—')} · {f.get('congelados_max_s', '—')} | {f.get('voz_pct', '—')} · {f.get('silencio_max_s', '—')} | {vc} | {f.get('luz', '—')} · {f.get('saturacion', '—')} |")
    print('\n'.join(lin))
    res = {'cuadros': N, 'golpes': len(golpes), 'golpes_10s': round(len(golpes) / N * fps * 10, 2), 'topes': topes, 'tramos': filas, 'fallas': malas}
    if frac is not None: res['quieto_pct'] = round(100 * float((frac < QUIETO).mean()))
    if fijos is not None: res['congelados_pct'] = round(100 * float(fijos.mean())); res['congelados_max_s'] = round(racha(fijos)[0] / fps, 1)
    if lineas: res['voz_pct'] = round(100 * float(con_voz.mean()))
    print(f"TOTAL: {res['golpes']} golpes ({res['golpes_10s']} por 10 s)" + (f" · imagen quieta {res['quieto_pct']} %" if 'quieto_pct' in res else ' · sin fotogramas: no se midió la imagen') + (f" · todos con la pose congelada {res['congelados_pct']} % (racha más larga {res['congelados_max_s']} s)" if 'congelados_pct' in res else '') + (f" · voz {res['voz_pct']} %" if 'voz_pct' in res else ''))
    if '--pieza' in a:          # la pieza terminada, con la vara de las referencias (solo informa)
        sal = carpeta / 'como_referencia.json'
        pr = subprocess.run([sys.executable, str(aqui / 'medir_referencia.py'), a[a.index('--pieza') + 1], '--json', str(sal)], capture_output=True, text=True, encoding='utf-8')
        if pr.returncode or not sal.exists(): print('AVISO: no se pudo medir la pieza como referencia: ' + (pr.stderr or '').strip()[-200:])
        else:
            c = res['como_referencia'] = json.load(open(sal, encoding='utf-8')); so = c.get('sonido') or {}
            print(f"COMO REFERENCIA ({c['video']}): golpes de imagen por 10 s: mediana {c['golpes_imagen_10s'].get('mediana')}, máximo {c['golpes_imagen_10s'].get('maximo')} · cortes por minuto {c['cortes_por_min']} · racha quieta más larga {c['imagen_quieta_mas_larga_s']} s · "
                  f"zona en movimiento {c['zona_en_movimiento_alto_pct']} % del alto · sonido callado {so.get('silencio_pct', '—')} % (más largo {so.get('silencio_mas_largo_s', '—')} s)")
    for m in malas: print(m)
    json.dump(res, open(carpeta / 'partitura_medida.json', 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=1)
    if '--md' in a: pathlib.Path(a[a.index('--md') + 1]).write_text('\n'.join(lin) + '\n', encoding='utf-8', newline='\n')
    if not topes and not par.get('tramos'): print('PARTITURA MEDIDA: solo informa (no hay partitura.json con topes)')
    else: print('PARTITURA MEDIDA: ' + ('NO PASA' if malas else 'PASA') + ' contra los topes de la partitura (hipótesis hasta medir las referencias)')
    sys.exit(1 if malas else 0)


if __name__ == '__main__':
    main()
