#!/usr/bin/env python3
"""Control de voz ANTES de mezclar y de renderizar: cada línea de voz contra su texto, con `revisar_voz.py` (Whisper local, gratis).

    python herramientas/control_de_voz.py <proyecto>

Nació el 2026-12-06 (piloto del universo): «Oort» sonaba «Oot» en la línea 11 y se supo recién en la firma de sonido, con el
video ya renderizado, compuesto y firmado por tres oficios. El paso A9 del método («voz contra guion») estaba escrito y nadie
lo corría. Ahora lo corre `control_previo.py`.

Lee `05_audio/linea_de_tiempo.json` (texto de cada línea) y `05_audio/voz_NN_<quien>.wav`. Una línea que el reconocedor oye
distinta es NO PASA, salvo que esté en `05_audio/voz_escuchada.json`:
    {"11": {"se_oye": "oot", "escucho": "dueño", "fecha": "2026-12-06", "nota": "suena bien al oído"}}
Solo una persona que la escuchó entra ahí (un agente no oye), y vale solo mientras el reconocedor siga oyendo lo mismo.
Límite: reconoce palabras; no juzga acento, entonación ni mezcla.

Desde el 2026-12-08 mide además la FORMA de la voz en la línea de tiempo (sin audio, al instante), contra
`herramientas/topes_de_arranque.json` o los topes de `02_prompt/partitura.json`:
  - ninguna línea dura menos de `linea_minima_s` (2 s): una línea más corta no se puede medir ni llega a tener entonación;
  - ningún silencio de voz pasa de `silencio_voz_s` (1,5 s), salvo los escritos en la partitura (`sonido.silencio_s`) y el cierre.
Origen: el piloto TIN-EN-L-001 v1 tenía 16 de 22 líneas de menos de 1,5 s de voz y un silencio de 13,2 s; pasó cinco firmas y
el dueño lo oyó «plano» y «con silencios». La forma es NO PASA en toda pieza con partitura (las de antes, solo AVISO).
    python herramientas/control_de_voz.py <carpeta con linea_de_tiempo.json>      solo la forma (así se prueba el caso fallido)
Si la voz es una sola toma (`"toma": "archivo.wav"` en la línea de tiempo, voz antes del render), el texto se compara de una vez
contra el guion entero.

EXCEPCIÓN CON NOMBRE a la línea mínima (Motor, 2026-12-08). El tope general no se toca. Una línea corta deja de contar solo si SU
entrada de voz en `02_prompt/partitura.json` trae los tres datos (si falta uno, no exime):
    "excepcion_linea_minima": {"motivo": "por qué esta línea no puede durar más", "decide": "quién lo decidió", "fecha": "2026-12-08"}
El control la imprime como «EXCEPCIÓN CON NOMBRE · línea N …» con su motivo. Vale para esa línea, no para las demás.

EXENCIÓN POR OÍDO EN MODO DE UNA SOLA TOMA (Motor, 2026-12-08). No es un pase general: exime diferencias concretas de UNA toma.
`05_audio/voz_escuchada.json` lleva la entrada "toma" (puede convivir con las entradas por línea de arriba):
    {"toma": {"sha256": "<sha256 del archivo de la toma, entero>",
              "escucho": "dueño",
              "fecha": "2026-12-08",
              "diferencias": ["SOBRA: «they're»", "CAMBIA: guion «laniakea» → se oye «lenny ikayah»"],
              "nota": "respuesta textual de quien la oyó"}}
`diferencias` son las frases tal como las imprime este control (lo que va entre «; » después de «toma <archivo>: »), copiadas letra
por letra: cada una nombra las palabras que la persona oyó bien. Una diferencia queda eximida solo si (1) el sha256 es el de la
toma que está en disco, (2) `escucho` y `fecha` están llenos y (3) la diferencia que oye hoy el reconocedor es exactamente una de
la lista. Otra toma (otro sha), otra palabra o una diferencia nueva NO se eximen. Solo entra quien la escuchó (un agente no oye).
Lo eximido se imprime como «EXIMIDA POR OÍDO · …» con quién y cuándo."""
import hashlib, json, pathlib, re, subprocess, sys

IGUALES = {'neighbour': 'neighbor', 'neighbours': 'neighbors', 'kilometres': 'kilometers', 'centre': 'center'}


def excepciones(par):
    """Líneas con excepción con nombre a la línea mínima: {id: datos}. Solo valen las que traen motivo, quién decide y fecha."""
    out = {}
    for t in par.get('tramos') or []:
        vz = t.get('voz'); vz = vz if isinstance(vz, list) else [vz] if isinstance(vz, dict) else []
        for v in vz:
            e = v.get('excepcion_linea_minima')
            if isinstance(e, dict) and all(str(e.get(k) or '').strip() for k in ('motivo', 'decide', 'fecha')): out[str(v.get('linea'))] = e
    return out


def exime_toma(difs, oido, sha):
    """Diferencias de una toma que NO quedan eximidas por oído, y las eximidas. `oido` es la entrada "toma" de voz_escuchada.json.
    Exime solo la diferencia que esté letra por letra en su lista, y solo si el sha256 es el de la toma en disco."""
    vale = isinstance(oido, dict) and bool(sha) and oido.get('sha256') == sha and all(str(oido.get(k) or '').strip() for k in ('escucho', 'fecha'))
    lista = set(oido.get('diferencias') or []) if vale else set()
    return [d for d in difs if d not in lista], [d for d in difs if d in lista]


def forma(tl, par, arr):
    """Líneas cortas y silencios de voz largos, de la línea de tiempo sola. Devuelve la lista de fallas."""
    fps, N = tl.get('fps', 30), tl['N']; topes = {**arr, **{k: v for k, v in (par.get('topes') or {}).items() if v is not None}}
    lineas = sorted(tl['lineas'], key=lambda l: l['f0']); malas = []
    exc = excepciones(par)
    cortas = [l for l in lineas if (l['f1'] - l['f0']) / fps < topes['linea_minima_s'] and str(l['id']) not in exc]
    for l in lineas:
        if (l['f1'] - l['f0']) / fps < topes['linea_minima_s'] and str(l['id']) in exc:
            e = exc[str(l['id'])]; print(f"EXCEPCIÓN CON NOMBRE · línea {l['id']} dura {(l['f1'] - l['f0']) / fps:.2f} s (tope {topes['linea_minima_s']} s): {e['motivo']} (decide: {e['decide']}, {e['fecha']})")
    if cortas: malas.append(f"{len(cortas)} de {len(lineas)} líneas duran menos de {topes['linea_minima_s']} s (líneas {', '.join(str(l['id']) for l in cortas)})")
    voz = [False] * N; exento = [False] * N
    for l in lineas: voz[l['f0']:l['f1']] = [True] * (min(N, l['f1']) - l['f0'])
    for t in par.get('tramos') or []:
        if t.get('paso') == 'cierre' or (t.get('sonido') or {}).get('silencio_s'): exento[t['fotogramas'][0]:t['fotogramas'][1]] = [True] * (t['fotogramas'][1] - t['fotogramas'][0])
    c = ini = 0
    for i in range(N + 1):
        if i < N and not voz[i] and not exento[i]:
            if c == 0: ini = i
            c += 1
        else:
            if c / fps > topes['silencio_voz_s']: malas.append(f"silencio de voz de {c / fps:.1f} s en f{ini}–f{ini + c} (tope {topes['silencio_voz_s']} s)")
            c = 0
    return malas


def main():
    aqui = pathlib.Path(__file__).resolve().parent; arr = json.loads((aqui / 'topes_de_arranque.json').read_text(encoding='utf-8'))
    lee = lambda p: json.loads(p.read_text(encoding='utf-8')) if p.exists() else {}
    suelta = pathlib.Path(sys.argv[1])
    if suelta.is_dir() and (suelta / 'linea_de_tiempo.json').exists():          # solo la forma, sobre una carpeta de medidas
        mf = forma(lee(suelta / 'linea_de_tiempo.json'), lee(suelta / 'partitura.json'), arr)
        for m in mf: print('NO PASA · ' + m)
        print(('PASA' if not mf else 'NO PASA') + ' · forma de la voz'); sys.exit(1 if mf else 0)
    pdir = aqui.parent / 'proyectos' / sys.argv[1]; au = pdir / '05_audio'
    tl = json.loads((au / 'linea_de_tiempo.json').read_text(encoding='utf-8'))
    con_partitura = (pdir / '02_prompt' / 'partitura.json').exists(); mf = forma(tl, lee(pdir / '02_prompt' / 'partitura.json'), arr)
    for m in mf: print(('NO PASA · ' if con_partitura else 'AVISO · ') + m)
    if not con_partitura: mf = []
    ok_h = json.loads((au / 'voz_escuchada.json').read_text(encoding='utf-8')) if (au / 'voz_escuchada.json').exists() else {}
    malas, faltan, n = [], [], 0
    if tl.get('toma'):          # una sola toma con el guion entero: se compara de una vez
        r = subprocess.run([sys.executable, str(aqui / 'revisar_voz.py'), str(au / tl['toma']), '--guion', ' '.join(l['texto'] for l in sorted(tl['lineas'], key=lambda l: l['f0']))], capture_output=True, text=True, encoding='utf-8', errors='replace')
        difs = re.findall(r'^- (.+)$', r.stdout, flags=re.M); n = len(tl['lineas'])
        if not (au / tl['toma']).exists(): faltan.append(tl['toma'])
        else:
            difs, eximidas = exime_toma(difs, ok_h.get('toma'), hashlib.sha256((au / tl['toma']).read_bytes()).hexdigest())
            for d in eximidas: print(f"EXIMIDA POR OÍDO · toma {tl['toma']}: {d} (la oyó {ok_h['toma']['escucho']}, {ok_h['toma']['fecha']})")
            if difs: malas.append(f"toma {tl['toma']}: " + '; '.join(difs))
    for l in ([] if tl.get('toma') else tl['lineas']):
        wav = au / f"voz_{int(l['id']):02d}_{l['quien'].lower()}.wav"
        if not wav.exists(): faltan.append(l['id']); continue
        n += 1
        r = subprocess.run([sys.executable, str(aqui / 'revisar_voz.py'), str(wav), '--guion', l['texto']], capture_output=True, text=True, encoding='utf-8', errors='replace')
        difs = []
        for d in re.findall(r'^- (.+)$', r.stdout, flags=re.M):
            m = re.match(r'CAMBIA: guion «(.+?)» → se oye «(.+?)»', d)
            if m and (IGUALES.get(m.group(2), m.group(2)) == m.group(1) or IGUALES.get(m.group(1), m.group(1)) == m.group(2)): continue
            difs.append(d)
        if not difs: continue
        h = ok_h.get(str(l['id']))
        if h and h.get('escucho') and all(h.get('se_oye', '\0') in d for d in difs): continue          # una persona la escuchó y el reconocedor sigue oyendo lo mismo
        malas.append(f"línea {l['id']} ({l['quien']}, f{l['f0']}): " + '; '.join(difs))
    pasa = not malas and not faltan and not mf
    print(('PASA' if pasa else 'NO PASA') + f' · voz contra guion: {n} líneas' + ('' if pasa else ' · ' + ' | '.join(mf + malas + ([f"faltan los archivos de las líneas {', '.join(faltan)}"] if faltan else []))))
    sys.exit(0 if pasa else 1)


if __name__ == '__main__':
    main()
