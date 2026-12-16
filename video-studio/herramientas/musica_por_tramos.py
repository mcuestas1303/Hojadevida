#!/usr/bin/env python3
"""Música y mezcla de una pieza larga, por código (numpy + ffmpeg): sin descargas, sin licencias, 0 créditos.

La partitura emocional manda: cada sección dice qué suena entre dos fotogramas, y la música cambia con la historia. La usa
`unir_tramos.py` cuando la lista trae `musica`. Nadie ha oído el resultado: lo valida un oído humano.

musica: [{"desde": 0, "hasta": 105, "acorde": [146.8, 220], "db": 0, "brillo": 1, "capas": 3, "entra": 0.3, "sale": 0.02}, …]
  acorde: notas sostenidas en Hz ([] = ninguna) · db: nivel del acorde y de la percusión de esa sección
  brillo: 0 a 1; menos armónicos agudos (bajo el agua suena tapado) · capas: 0 a 4 de percusión, a 120 pulsos por minuto
  entra, sale: segundos que tarda en aparecer y en irse. Lo que no cubre ninguna sección es silencio de música.
"""
import re, subprocess, wave
import numpy as np

FPS, SR = 30, 48000
SEPARACION = 16.0      # cuánto queda la música por debajo de la voz mientras se habla (LU); el rango del estudio es 13 a 19


def _guardar(ruta, x):
    with wave.open(str(ruta), "w") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())


def _leer(ruta):
    with wave.open(str(ruta)) as w: return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768


def suaviza(x, k):      # promedio de k muestras con suma acumulada (np.convolve tarda minutos en una pieza larga)
    s = np.cumsum(np.concatenate([np.zeros(k // 2 + 1), x, np.zeros(k)])); return (s[k:] - s[:-k])[:len(x)] / k


def medir(ruta):      # (LUFS integrado, pico real en dBTP)
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(ruta), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8").stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1]), float(re.findall(r"Peak:\s+(-?[\d.]+|-inf) dBFS", r)[-1])


def pista(secciones, N):
    n = int(N / FPS * SR); p = np.zeros(n); rng = np.random.default_rng(120)
    t_ = lambda d: np.arange(int(d * SR)) / SR; baja = lambda d, c: np.exp(-c * t_(d) / d) * np.minimum(1, t_(d) / 0.001)
    def ruido(d, a, b):
        x = np.fft.rfft(rng.standard_normal(int(d * SR))); f = np.fft.rfftfreq(int(d * SR), 1 / SR); x[(f < a) | (f > b)] = 0; y = np.fft.irfft(x, int(d * SR)); return y / np.abs(y).max()
    bombo = np.sin(2 * np.pi * np.cumsum(110 * (42 / 110) ** (t_(0.16) / 0.16)) / SR) * baja(0.16, 5)
    palo = np.sin(2 * np.pi * 420 * t_(0.05)) * baja(0.05, 6); plato = ruido(0.04, 6000, 13000) * baja(0.04, 5); caja = ruido(0.09, 900, 6000) * baja(0.09, 5)
    for s in secciones:
        a, b = int(s["desde"] / FPS * SR), min(n, int(s["hasta"] / FPS * SR)); m = b - a; t = np.arange(m) / SR; y = np.zeros(m); br = s.get("brillo", 1)
        for i, f0 in enumerate(s.get("acorde", ())):
            for h in range(1, 7):      # cada nota con sus armónicos, dos voces apenas desafinadas y un vaivén lento
                g = (0.2 + 0.55 * br) ** (h - 1) / h ** 0.6
                y += 0.05 * g * sum(np.sin(2 * np.pi * f0 * h * (1 + q) * t + 1.7 * i + h) for q in (-0.0012, 0.0012)) * (1 + 0.18 * np.sin(2 * np.pi * (0.09 + 0.03 * i) * t + i))
        c = s.get("capas", 0)
        for k, f in enumerate(range(0, int(s["hasta"] - s["desde"]), 15)) if c else ():
            for x, df, g, si in ((bombo, 0, 0.5 if k % 2 == 0 else 0.28, True), (plato, 7.5, 0.10, c >= 2), (caja, 0, 0.18, c >= 3 and k % 2), (palo, 3.75, 0.11, c >= 4), (palo, 11.25, 0.11, c >= 4)):
                i = int((f + df) / FPS * SR)
                if si and i < m: z = x[:m - i]; y[i:i + len(z)] += g * z
        e = np.minimum(1, np.minimum((t + 1e-4) / max(s.get("entra", 0.5), 1e-3), (m / SR - t) / max(s.get("sale", 0.5), 1e-3)))
        p[a:b] += y * np.sin(np.pi / 2 * e) ** 2 * 10 ** (s.get("db", 0) / 20)
    return p


def mezclar(voz, fx, mus, wv, objetivo=-14.0):
    """Voz pareja, música a SEPARACION por debajo mientras se habla (y algo más arriba cuando no), y todo a −14 LUFS sin saturar."""
    tmp = wv.with_name(wv.stem + "_tmp.wav"); k = int(0.25 * SR); hab = suaviza((np.abs(voz) > 0.01).astype(float), k); dentro = hab > 0.2
    _guardar(tmp, voz); c = tmp.with_name(wv.stem + "_c.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(tmp), "-af", "acompressor=threshold=0.09:ratio=3:attack=4:release=90", "-c:a", "pcm_s16le", "-ar", str(SR), str(c)], check=True)
    voz = _leer(c)[:len(voz)]; c.unlink(); voz = np.pad(voz, (0, len(fx) - len(voz)))
    _guardar(tmp, voz[dentro]); lv = medir(tmp)[0]; voz = voz * 10 ** ((-16 - lv) / 20); fx = fx * 10 ** (4 / 20)
    suave = suaviza(dentro.astype(float), k); agacha = 10 ** (-5 * suave / 20)      # la música cede 5 dB al hablar
    mus = mus * agacha; esc = 0.3 / (np.abs(mus).max() + 1e-9); _guardar(tmp, (mus * esc)[dentro]); lm = medir(tmp)[0]; mus = mus * esc * 10 ** ((-16 - SEPARACION - lm) / 20)
    seco = voz + fx * (1 - 0.5 * suave) + mus; g = 1.0
    for _ in range(5):
        _guardar(tmp, seco * 0.25)      # con aire: el limitador trabaja antes de que nada se recorte
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(tmp), "-af", f"volume={4 * g:.5f}:precision=double,aresample=192000,alimiter=limit=0.80:attack=3:release=60:level=disabled,aresample={SR}", "-c:a", "pcm_s16le", str(wv)], check=True)
        l, tp = medir(wv)
        if abs(l - objetivo) <= 0.2: break
        g *= 10 ** ((objetivo - l) / 20)
    sep = []
    for q in (voz, mus, fx * (1 - 0.5 * suave)): _guardar(tmp, (q * 0.5)[dentro]); sep.append(medir(tmp)[0])
    tmp.unlink(); return _leer(wv), {"lufs": l, "pico_dbtp": tp, "voz_sobre_musica_lu": round(sep[0] - sep[1], 1), "voz_sobre_efectos_lu": round(sep[0] - sep[2], 1)}
