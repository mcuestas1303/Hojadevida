#!/usr/bin/env python3
"""Tiempos de cada línea sacados de la toma de voz (0 créditos): la imagen se ajusta a la voz, no al revés.

Uso: python herramientas/tiempos_de_toma.py <carpeta con toma_voz.wav y toma_voz.json> [--sufijo _b1] [--fps 30]
     python herramientas/tiempos_de_toma.py <proyecto>          (usa proyectos/<proyecto>/05_audio)

Lee `toma_voz<sufijo>.json` (los turnos que escribió `voz_gemini.py`: quién, texto, estilo) y oye la toma con
`revisar_voz.py --tramos` (Whisper local): cada tramo entre silencios, con su inicio, su fin y lo que se reconoce.
Alinea las palabras reconocidas con las del guion, en orden, y da a cada línea el inicio de su primer tramo y el fin
del último. No recorta, no reordena y no toca el audio: solo mide.

Escribe `tiempos_de_toma<sufijo>.json`: por línea, `t0`, `t1`, `dura_s`, `f0`, `f1` (a los fotogramas por segundo dados),
la pausa hasta la siguiente y las palabras por minuto; y de la toma, duración, palabras por minuto y pausa más larga.
NO PASA si una línea no se encuentra en la toma, si dos líneas caen en un mismo tramo (no hay silencio entre ellas: el
límite se reparte por palabras y hay que mirarlo), o si las palabras reconocidas no cubren el 85 % del guion.
AVISO si una línea dura menos de 2 s o una pausa pasa de 1,5 s (topes de `topes_de_arranque.json`): lo decide el control
de voz con la partitura, que sabe qué silencios están escritos.
Límite: Whisper reconoce palabras; no dice si la entonación es la pedida. Los tiempos tienen la precisión del corte por
silencios (≈ 0,05 s). La toma la oye una persona antes de usarla.
"""
import difflib, json, pathlib, re, subprocess, sys


def palabras(t):
    return re.findall(r"[a-z0-9']+", t.lower().replace('’', "'"))


def main():
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    try: sys.stdout.reconfigure(encoding='utf-8')
    except Exception: pass
    aqui = pathlib.Path(__file__).resolve().parent; d = pathlib.Path(a[0])
    if not d.is_dir(): d = aqui.parent / 'proyectos' / a[0] / '05_audio'
    suf = a[a.index('--sufijo') + 1] if '--sufijo' in a else ''; fps = int(a[a.index('--fps') + 1]) if '--fps' in a else 30
    info = json.loads((d / f'toma_voz{suf}.json').read_text(encoding='utf-8')); wav = d / info['archivo']
    arr = json.loads((aqui / 'topes_de_arranque.json').read_text(encoding='utf-8'))
    r = subprocess.run([sys.executable, str(aqui / 'revisar_voz.py'), str(wav), '--tramos'], capture_output=True, text=True, encoding='utf-8', errors='replace')
    tramos = [(float(m[0]), float(m[1]), m[2].strip()) for m in re.findall(r'^\|\s*([\d.]+)\s*\|\s*([\d.]+)\s*\|\s*[\d.]+\s*\|(.*)\|\s*$', r.stdout, flags=re.M)]
    if not tramos: sys.exit('NO PASA · no se pudo oír la toma por tramos: ' + (r.stderr or r.stdout).strip()[-300:])
    guion = [(i, w) for i, t in enumerate(info['turnos']) for w in palabras(t['texto'])]          # (línea, palabra)
    oido = [(j, w) for j, (_, _, tx) in enumerate(tramos) for w in palabras(tx)]                    # (tramo, palabra)
    sm = difflib.SequenceMatcher(None, [w for _, w in guion], [w for _, w in oido], autojunk=False)
    de_tramo = {}          # tramo → cuántas palabras suyas casan con cada línea
    casan = 0
    for b in sm.get_matching_blocks():
        for k in range(b.size):
            li, tj = guion[b.a + k][0], oido[b.b + k][0]; de_tramo.setdefault(tj, {}).setdefault(li, 0); de_tramo[tj][li] += 1; casan += 1
    malas, avisos = [], []
    if casan / max(1, len(guion)) < 0.85: malas.append(f'solo se reconoce el {100 * casan / len(guion):.0f} % de las palabras del guion en la toma')
    lim = {}          # línea → [t0, t1]
    previa = 0
    for j, (t0, t1, tx) in enumerate(tramos):
        ls = sorted(de_tramo.get(j, {previa: 0}))          # un tramo sin palabras reconocidas se queda con la línea en curso
        if len(ls) > 1:
            malas.append(f'las líneas {", ".join(str(l + 1) for l in ls)} caen en un mismo tramo sin silencio ({t0:.2f}–{t1:.2f} s): el límite se repartió por palabras')
            n = sum(de_tramo[j].values()); c = t0
            for l in ls:
                fin = c + (t1 - t0) * de_tramo[j][l] / n; lim.setdefault(l, [c, fin]); lim[l][1] = fin; c = fin
        else:
            l = ls[0]; lim.setdefault(l, [t0, t1]); lim[l][1] = t1
        previa = ls[-1]
    lineas = []
    for i, t in enumerate(info['turnos']):
        if i not in lim: malas.append(f"la línea {i + 1} ({t['quien']}: «{t['texto'][:40]}») no se encontró en la toma"); continue
        t0, t1 = lim[i]; n = len(palabras(t['texto']))
        lineas.append({'n': i + 1, 'tramo': t.get('tramo'), 'quien': t['quien'], 'texto': t['texto'], 'estilo': t.get('estilo'), 't0': round(t0, 2), 't1': round(t1, 2),
                       'dura_s': round(t1 - t0, 2), 'f0': round(t0 * fps), 'f1': round(t1 * fps), 'palabras_por_minuto': round(n / max(0.1, t1 - t0) * 60)})
    for x, y in zip(lineas, lineas[1:]): x['pausa_s'] = round(y['t0'] - x['t1'], 2)
    for x in lineas:
        if x['dura_s'] < arr['linea_minima_s']: avisos.append(f"la línea {x['n']} dura {x['dura_s']} s (mínimo {arr['linea_minima_s']})")
        if x.get('pausa_s', 0) > arr['silencio_voz_s']: avisos.append(f"pausa de {x['pausa_s']} s después de la línea {x['n']} (tope {arr['silencio_voz_s']} s salvo silencio escrito)")
    total = len(guion); dur = info['duracion_s']
    res = {'toma': info['archivo'], 'sha256': info['sha256'], 'fps': fps, 'duracion_s': dur, 'palabras': total, 'palabras_por_minuto': round(total / dur * 60),
           'pausa_mas_larga_s': max([x.get('pausa_s', 0) for x in lineas] or [0]), 'palabras_reconocidas_pct': round(100 * casan / max(1, total)), 'lineas': lineas, 'fallas': malas, 'avisos': avisos}
    (d / f'tiempos_de_toma{suf}.json').write_text(json.dumps(res, ensure_ascii=False, indent=1) + '\n', encoding='utf-8', newline='\n')
    for x in lineas: print(f"{x['n']:>3} {x['quien']:4} {x['t0']:6.2f}–{x['t1']:6.2f} s  {x['dura_s']:5.2f} s  pausa {x.get('pausa_s', '—')}  {x['texto'][:50]}")
    for m in avisos: print('AVISO · ' + m)
    for m in malas: print('NO PASA · ' + m)
    print(('PASA' if not malas else 'NO PASA') + f" · tiempos de la toma: {len(lineas)} de {len(info['turnos'])} líneas, {dur} s, {res['palabras_por_minuto']} palabras por minuto, pausa más larga {res['pausa_mas_larga_s']} s")
    sys.exit(1 if malas else 0)


if __name__ == '__main__':
    main()
