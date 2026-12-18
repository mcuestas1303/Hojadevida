#!/usr/bin/env python3
"""Nivela la voz frase por frase: un susurro conserva su efecto, pero no obliga a subir el volumen.

Regla del dueño (2026-12-16): «cuando susurren no hay que bajar mucho el volumen que se mantenga el efecto pero que evite
que la persona que esta viendo el video tenga que subir el volumen».

Uso: python herramientas/nivelar_voz.py <voz.wav mono de 16 bits> <salida.wav> [--margen 2] [--medir]
Parte la voz por silencios (≥ 0,25 s), deja fuera los respiros y ruidos sueltos (menos de 0,45 s y 12 dB o más por debajo), mide cada frase y sube las que quedan a más de <margen> dB por debajo de la mediana
hasta ese margen. Nunca baja ni cambia el timbre: el susurro sigue siendo susurro. Sube como mucho 18 dB por frase.
Los tres armadores (`unir_tramos.py`, `armar_tramo.py`, `montar_toma.py`) la llaman solos con `lista(x, sr)` y se niegan a armar si
una frase queda a más de 4 dB por debajo de la mediana: no hay que acordarse de nada.
No juzga cómo suena (al subir un susurro sube también su soplo): lo oye una persona.
"""
import sys, wave
import numpy as np


TOPE_BAJA = 4.0            # dB por debajo de la mediana que ninguna frase de la pieza puede pasar
SUBE_MAX = 18.0
RUIDO = (0.45, 12.0)       # más corto que 0,45 s y 12 dB o más bajo la mediana: respiro o ruido, no frase (toma g2 del océano, 2026-12-17)


def frases(x, sr):
    """[(inicio, fin, nivel en dB)] en muestras: la voz partida por silencios de 0,25 s o más."""
    h = int(sr * 0.02); n = len(x) // h
    e = 10 * np.log10((x[:n * h].reshape(n, h) ** 2).mean(1) + 1e-12)
    voz = e > np.percentile(e, 95) - 32                       # un susurro queda unos 10-20 dB bajo la voz plena
    fr, i = [], 0
    while i < n:
        if not voz[i]: i += 1; continue
        j = k = i
        while k < n and k - j < 13:                           # 13 ventanas = 0,26 s de silencio cierran la frase
            if voz[k]: j = k
            k += 1
        if j - i >= 5: fr.append((i * h, (j + 1) * h, float(10 * np.log10((10 ** (e[i:j + 1][voz[i:j + 1]] / 10)).mean()))))
        i = k
    if fr:                                                    # fuera respiros y ruidos sueltos: no se suben ni frenan el armado
        med = float(np.median([v for *_, v in fr])); fr = [f for f in fr if not ((f[1] - f[0]) / sr < RUIDO[0] and med - f[2] >= RUIDO[1])]
    return fr


def nivelar(x, sr, margen=2.0):
    """Devuelve (voz nivelada, [dB subidos por frase])."""
    fr = frases(x, sr)
    if not fr: raise SystemExit('NIVELAR: no se encontró voz')
    med = float(np.median([v for *_, v in fr])); db = [min(SUBE_MAX, max(0.0, med - margen - v)) for *_, v in fr]
    c = [0.0] + [(fr[k][1] + fr[k + 1][0]) / 2 for k in range(len(fr) - 1)] + [len(x)]        # cambia en mitad del silencio
    p, q = [], []
    for k, g in enumerate(db): r = min(0.04 * sr, (c[k + 1] - c[k]) / 4); p += [c[k] + r, c[k + 1] - r]; q += [g, g]
    y = x * 10 ** (np.interp(np.arange(len(x)), p, q) / 20); pico = float(np.abs(y).max())
    return (y * 0.89 / pico if pico > max(0.89, float(np.abs(x).max())) else y), db


def bajas(x, sr, solo=None):
    """Frases que obligarían a subir el volumen: [(segundo, dB bajo la mediana)].
    solo: las frases de la toma SIN nivelar; un respiro que la rampa de su vecina subió un poco no pasa a contar como frase (toma g2 del océano, 2026-12-17)."""
    fr = frases(x, sr); med = float(np.median([v for *_, v in fr])) if fr else 0
    if solo is not None: fr = [f for f in fr if any(a <= (f[0] + f[1]) / 2 <= b for a, b, _ in solo)]
    return [(round(a / sr, 2), round(med - v, 1)) for a, _, v in fr if med - v > TOPE_BAJA]


def lista(x, sr):
    """Lo que llaman los armadores: nivela y, si aun así queda una frase demasiado baja, no deja armar."""
    y, db = nivelar(x, sr); m = bajas(y, sr, frases(x, sr))
    if m: raise SystemExit(f'NO PASA: frases de voz demasiado bajas (segundo de la toma, dB bajo la mediana): {m}')
    print(f'VOZ NIVELADA: {sum(g > 0.5 for g in db)} de {len(db)} frases subidas, {max(db):.1f} dB como mucho', file=sys.stderr)
    return y


def main():
    a = sys.argv[1:]
    try: sys.stdout.reconfigure(encoding='utf-8')
    except Exception: pass
    if len(a) < 2: sys.exit(__doc__)
    with wave.open(a[0], 'rb') as w:
        if w.getnchannels() != 1 or w.getsampwidth() != 2: sys.exit('NIVELAR: hace falta un WAV mono de 16 bits')
        sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(float) / 32768
    y, db = nivelar(x, sr, float(a[a.index('--margen') + 1]) if '--margen' in a else 2.0); fr = frases(x, sr); med = float(np.median([v for *_, v in fr]))
    for (i, j, v), g in zip(fr, db): print(f'{i / sr:6.2f}–{j / sr:6.2f} s · {v - med:+5.1f} dB frente a la mediana · sube {g:.1f}')
    print('Quedan demasiado bajas:', bajas(x if '--medir' in a else y, sr) or 'ninguna')
    if '--medir' in a: return
    with wave.open(a[1], 'wb') as w: w.setparams((1, 2, sr, 0, 'NONE', '')); w.writeframes((y * 32767).astype('<i2').tobytes())
    print(f'NIVELAR: {a[1]}')


if __name__ == '__main__':
    main()
