#!/usr/bin/env python3
"""Mide cuánto se mueve una voz: tono, intensidad, pausas, velocidad y brillo (0 créditos; solo numpy).

Uso: python herramientas/medir_voz.py <voz.wav> [más .wav …] [--texto "lo que dice"] [--json salida.json]
     python herramientas/medir_voz.py --proyecto <nombre del proyecto>     (cada línea de 05_audio/linea_de_tiempo.json)

Son las medidas de `estudios/2026-12-06_voz_medidas_de_la_emocion.md`, sección 3.3. SOLO INFORMA: no hay cortes
validados. Una medida se lee contra el neutro del mismo personaje en el mismo motor, nunca como número absoluto, y
medir no es oír: la última palabra es de una persona. Regla del dueño (2026-12-06): la voz se diseña desde la
investigación; no se prueba una voz «a ver si gusta».
El estimador de tono es el del estudio del 2026-12-05 (autocorrelación, ventanas de 40 ms cada 10 ms).
"""
import json, pathlib, re, sys, wave
import numpy as np


def leer(ruta):
    with wave.open(str(ruta), 'rb') as w:
        sr, n, ch, an = w.getframerate(), w.getnframes(), w.getnchannels(), w.getsampwidth()
        if an != 2: sys.exit(f'{ruta}: se espera WAV de 16 bits (tiene {8 * an})')
        x = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float64) / 32768
    if ch > 1: x = x.reshape(-1, ch).mean(axis=1)
    p = np.abs(x).max()
    return (x / p * 0.9 if p > 0 else x), sr, (p / 0.9 if p > 0 else 1.0)          # mismo pico en todos (el umbral de voz no depende del volumen) y la ganancia para volver al nivel del archivo


def silabas(texto):
    """Sílabas por regla de vocales (inglés): grupos de vocales por palabra, sin la «e» muda final; mínimo 1."""
    n = 0
    for p in re.findall(r"[a-z']+", re.sub(r'\d[\d,.]*', ' number ', texto.lower())):
        g = len(re.findall(r'[aeiouy]+', p))
        if p.endswith('e') and not p.endswith(('le', 'ee')) and g > 1: g -= 1
        n += max(1, g)
    return n


MIN_VOZ_S = 1.5          # con menos voz que esto el tono no es fiable: la línea «no es medible» (hipótesis de Producción, 2026-12-06)


def medir(x, sr, texto=None, ganancia=1.0):
    n, paso = int(sr * 0.04), int(sr * 0.01); f0, db = [], []
    lo, hi = int(sr / 400), int(sr / 60); ven = np.hanning(n); espectro = np.zeros(n // 2 + 1)
    for i in range(0, len(x) - n, paso):
        t = x[i:i + n] * ven; rms = float(np.sqrt(np.mean(t ** 2)))
        if rms < 0.02: db.append(None); continue          # sin voz
        db.append(20 * np.log10(rms)); espectro += np.abs(np.fft.rfft(t)) ** 2
        ac = np.correlate(t, t, 'full')[n - 1:]; k = lo + int(np.argmax(ac[lo:hi]))
        if ac[k] / (ac[0] + 1e-9) > 0.45: f0.append(sr / k)
    f0 = np.array(f0); con = np.array([d for d in db if d is not None])
    if len(f0) < 5: return {'aviso': 'sin voz suficiente para medir', 'medible': False}
    # pausas: tramos sin voz de 0,15 s o más, sin contar el silencio de los extremos
    marcas = [d is not None for d in db]; a, b = marcas.index(True), len(marcas) - marcas[::-1].index(True)
    pausas, c = [], 0
    for m in marcas[a:b] + [True]:
        if not m: c += 1
        else:
            if c >= 15: pausas.append(c / 100)
            c = 0
    dura = (b - a) / 100; habla = dura - sum(pausas)
    fr = np.fft.rfftfreq(n, 1 / sr); alto, bajo = espectro[(fr >= 1000) & (fr <= 5000)].sum(), espectro[(fr >= 50) & (fr < 1000)].sum()
    st = 12 * np.log2(f0 / np.median(f0))
    med = float(np.median(f0)); fuera = float(((f0 > 1.8 * med) | (f0 < 0.55 * med)).mean())          # sospecha de salto de octava
    r = {'f0_mediana_hz': round(float(np.median(f0)), 1),
         'rango_f0_st': round(float(12 * np.log2(np.percentile(f0, 95) / np.percentile(f0, 5))), 1),
         'desviacion_f0_st': round(float(st.std()), 2),
         'intensidad_desv_db': round(float(con.std()), 1),
         'intensidad_p95_p10_db': round(float(np.percentile(con, 95) - np.percentile(con, 10)), 1),
         'pausas': len(pausas), 'pausa_pct': round(100 * sum(pausas) / dura), 'duracion_s': round(dura, 2),
         'brillo_db': round(float(10 * np.log10((alto + 1e-12) / (bajo + 1e-12))), 1),
         # nivel del archivo tal como llegó (sin igualar el pico). Solo sirve para comparar líneas si es la salida CRUDA del motor,
         # antes de recortar, comprimir o normalizar.
         'nivel_db': round(float(con.mean() + 20 * np.log10(ganancia)), 1),
         'voz_s': round(len(con) / 100, 2), 'medible': bool(len(con) / 100 >= MIN_VOZ_S),
         'saltos_octava_pct': round(100 * fuera)}
    if not r['medible']: r['aviso'] = f'no medible: {r["voz_s"]} s de voz (mínimo {MIN_VOZ_S})'
    elif fuera > 0.1: r['aviso'] = f'tono sospechoso: {round(100 * fuera)} % de los tramos a una octava de la mediana'
    if texto: r['silabas_por_s'] = round(silabas(texto) / max(habla, 0.1), 2)
    return r


def junta(filas):
    """Resumen de varias líneas de una misma voz: la mediana de cada medida y cuánto cambia de una línea a otra."""
    todas = [f for f in filas if 'f0_mediana_hz' in f]; filas = [f for f in todas if f.get('medible')]
    r = {'lineas': len(todas), 'medibles': len(filas)}
    for k in ('f0_mediana_hz', 'rango_f0_st', 'desviacion_f0_st', 'intensidad_desv_db', 'intensidad_p95_p10_db', 'nivel_db', 'silabas_por_s', 'brillo_db'):
        v = [f[k] for f in filas if k in f]
        if v: r[k] = round(float(np.median(v)), 2); r[k + '_entre_lineas'] = round(float(np.std(v)), 2)
    if filas:          # cuánto sube o baja de registro de una línea a otra, en semitonos
        m = np.array([f['f0_mediana_hz'] for f in filas]); r['registro_entre_lineas_st'] = round(float((12 * np.log2(m / np.median(m))).std()), 2)
    return r


def main():
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    texto = a[a.index('--texto') + 1] if '--texto' in a else None
    sale = a[a.index('--json') + 1] if '--json' in a else None
    res = {}
    if '--proyecto' in a:
        au = pathlib.Path(__file__).resolve().parent.parent / 'proyectos' / a[a.index('--proyecto') + 1] / '05_audio'
        por = {}
        for l in json.load(open(au / 'linea_de_tiempo.json', encoding='utf-8'))['lineas']:
            f = au / f"voz_{int(l['id']):02d}_{l['quien'].lower()}.wav"
            if not f.exists(): print(f'falta {f.name}'); continue
            x, sr, g = leer(f); m = medir(x, sr, l['texto'], g); res[f.name] = m; por.setdefault(l['quien'], []).append(m)
            print(f"{f.name:22} {l['texto'][:38]:38} " + ' '.join(f'{k}={v}' for k, v in m.items() if k in ('f0_mediana_hz', 'rango_f0_st', 'intensidad_desv_db', 'nivel_db', 'silabas_por_s', 'voz_s', 'aviso')))
        for q, filas in por.items(): res['RESUMEN ' + q] = junta(filas); print('RESUMEN', q, res['RESUMEN ' + q])
    else:
        for f in [x for i, x in enumerate(a) if x.lower().endswith('.wav') and (i == 0 or a[i - 1] != '--json')]:
            x, sr, g = leer(f); res[pathlib.Path(f).name] = m = medir(x, sr, texto, g); print(pathlib.Path(f).name, m)
    if sale: json.dump(res, open(sale, 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=1)
    print('MEDIDA DE VOZ: solo informa (no hay cortes validados; se compara con el neutro del mismo personaje y motor)')


if __name__ == '__main__':
    main()
