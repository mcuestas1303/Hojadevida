#!/usr/bin/env python3
"""Línea de tiempo de un short de acción con la voz real. Una sola copia para todos los videos.

Corta cada línea de las voces (una generación cada una; NO se regeneran) por sus pausas medidas, la acelera sin cambiar el
tono, cierra las pausas internas y coloca cada línea en su fotograma. Escribe 05_audio/dialogo_110.wav (la voz colocada),
05_audio/linea_de_tiempo.json y .md, los subtítulos de trabajo de 02_prompt/ (no se suben a YouTube) y la copia del JSON
para el motor (guiones/<GUION>.tiempos.json). Gratis: ffmpeg y numpy.

Lo propio de cada video va en `<proyecto>/codigo/video.py`: LINEAS (texto, subtítulo, archivo de voz y tramos), TEMPO,
RESPIRO, `plan(d, corte)` (dónde cae cada línea y cada fotograma clave), `post(K)`, PORTADA y `decisiones()`; opcional,
`SUBTITULO_DESDE = {id: fotograma}` para un subtítulo que debe esperar; `SUBTITULO_HASTA = {id: fotograma}` para uno que
debe salir antes (ese fotograma ya no lo lleva).

Uso: python herramientas/linea_de_tiempo.py <proyecto> [--salida <carpeta>]     (con --salida no toca el proyecto ni el motor)
"""
import importlib.util
import json
import sys
import math
import subprocess
import tempfile
import wave
from pathlib import Path

import numpy as np

AQUI = Path(__file__).resolve().parent
PROY = (Path(sys.argv[1]) if Path(sys.argv[1]).is_dir() else AQUI.parent / "proyectos" / sys.argv[1]).resolve()
_s = importlib.util.spec_from_file_location("video", PROY / "codigo" / "video.py")
V = importlib.util.module_from_spec(_s); _s.loader.exec_module(V)      # lo propio de este video
AUDIO = PROY / "05_audio"
SAL = Path(sys.argv[sys.argv.index("--salida") + 1]) if "--salida" in sys.argv else None
MOTOR = AQUI.parent / "motor_de_accion" / "guiones"
SR, FPS, TEMPO, MARGEN, FUNDIDO = 48000, 30, V.TEMPO, 0.03, 0.008
G = V.RESPIRO              # respiro entre líneas, en fotogramas
LINEAS, QUITADA, PORTADA = V.LINEAS, getattr(V, "QUITADA", None), V.PORTADA
VOCES = sorted({l[4] for l in LINEAS})


def ff(*a):
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *a], check=True)


def leer(ruta):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", str(ruta), "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"],
                       capture_output=True, check=True)
    return np.frombuffer(r.stdout, dtype=np.float32).astype(np.float64)


def guardar(ruta, x):
    y = np.clip(np.round(x * 32767.0), -32768, 32767).astype("<i2")
    with wave.open(str(ruta), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(y.tobytes())


def trozo(x, desde, hasta, fundido_fin):
    a, b = int(max(0, desde - MARGEN) * SR), min(len(x), int((hasta + MARGEN) * SR))
    y = x[a:b].copy()
    n = int(FUNDIDO * SR); y[:n] *= np.linspace(0, 1, n)
    n = int(fundido_fin * SR); y[-n:] *= np.linspace(1, 0, n)
    return y


def cortar():
    """Devuelve {id: (muestras al 110 %, [inicio de cada tramo en s dentro de la línea])}."""
    out = {}
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp); normal = {}
        for n in VOCES:
            ff("-i", str(AUDIO / n), "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", str(SR), "-ac", "1", str(tmp / n))
            normal[n] = leer(tmp / n)
        for lid, _, _, _, archivo, tramos, fin in LINEAS:
            piezas, cortes = [], [0.0]
            for j, (a, b, pausa) in enumerate(tramos):
                if j:
                    piezas.append(np.zeros(int(max(0.0, pausa * TEMPO - 2 * MARGEN) * SR)))
                    cortes.append((sum(len(p) for p in piezas) + MARGEN * SR) / SR / TEMPO)
                piezas.append(trozo(normal[archivo], a, b, (fin or FUNDIDO) if j == len(tramos) - 1 else FUNDIDO))
            guardar(tmp / "c.wav", np.concatenate(piezas))
            ff("-i", str(tmp / "c.wav"), "-af", f"atempo={TEMPO}", "-ar", str(SR), str(tmp / "l.wav"))
            out[lid] = (leer(tmp / "l.wav"), cortes)
    return out


def srt(filas, campo):
    def t(f):
        ms = round(f / FPS * 1000); return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
    return "\n".join(f"{i}\n{t(f['f0'])} --> {t(f['f1'])}\n{f[campo]}\n" for i, f in enumerate(filas, 1))


def main():
    clips = cortar()
    d = {k: math.ceil(len(v[0]) / SR * FPS) for k, v in clips.items()}
    corte = {k: [round(c * FPS) for c in v[1]] for k, v in clips.items()}
    L, K = V.plan(d, corte, G)
    N = K["N"]
    assert V.DURACION_F[0] <= N <= V.DURACION_F[1], f"el video dura {N} f ({N / FPS:.2f} s): fuera de {V.DURACION_F[0] / FPS:.0f} a {V.DURACION_F[1] / FPS:.0f} s"
    pista = np.zeros(int(N / FPS * SR) + SR // 10)
    filas = []
    for lid, quien, texto, es, archivo, tramos, _ in LINEAS:
        x = clips[lid][0]; a = int(L[lid] / FPS * SR); pista[a:a + len(x)] += x
        filas.append({"id": lid, "quien": quien, "texto": texto, "es": es, "f0": L[lid], "f1": L[lid] + d[lid], "dura_f": d[lid],
                      "tramos_f": [L[lid] + c for c in corte[lid]], "archivo": archivo, "origen": [(a_, b_) for a_, b_, _ in tramos]})
    for f in filas:                                   # subtítulo que espera (opcional): SUBTITULO_DESDE = {id: fotograma}
        if f["id"] in getattr(V, "SUBTITULO_DESDE", {}):
            f["sub_f0"] = max(f["f0"], V.SUBTITULO_DESDE[f["id"]])
        if f["id"] in getattr(V, "SUBTITULO_HASTA", {}):
            f["sub_f1"] = V.SUBTITULO_HASTA[f["id"]]
    filas.sort(key=lambda f: f["f0"])
    for a, b in zip(filas, filas[1:]):
        assert b["f0"] >= a["f1"], f"las líneas {a['id']} y {b['id']} se pisan"
    assert filas[-1]["f1"] <= N - 17, "la voz pisa la suelta del lápiz (c -17)"
    a_audio = SAL or AUDIO; a_prompt = SAL or PROY / "02_prompt"
    if SAL: SAL.mkdir(parents=True, exist_ok=True)
    guardar(a_audio / "dialogo_110.wav", pista[:int(N / FPS * SR)])
    post = V.post(K)
    pl = [dict(f0=0, nombre="P1 portada", **PORTADA, tipo="firma"), dict(f0=K["cierre"], nombre="P22 portada", **PORTADA, tipo="firma")]
    datos = {"planos": pl, "post": post, "portada": PORTADA, "fps": FPS, "N": N, "duracion_s": round(N / FPS, 3), "tempo": TEMPO, "respiro_f": G, "lineas": filas, "K": K}
    if QUITADA: datos["quitada"] = {"id": QUITADA[0], "texto": QUITADA[2], "origen": QUITADA[3]}
    txt = json.dumps(datos, indent=1, ensure_ascii=False) + "\n"
    (a_audio / "linea_de_tiempo.json").write_text(txt, encoding="utf-8")
    (SAL / "motor.tiempos.json" if SAL else MOTOR / f"{V.GUION}.tiempos.json").write_text(txt, encoding="utf-8")
    # subtítulos: sin subtítulo en los planos de portada (f0–f29 y cierre)
    # cada subtítulo sale cuando entra el siguiente (antes se pisaban 67 ms: dos textos encimados 2 o 3 fotogramas)
    sub = [dict(f, f0=max(f.get("sub_f0", f["f0"]), 30), f1=min(f.get("sub_f1", f["f1"] + 4), K["cierre"], filas[i + 1]["f0"] if i + 1 < len(filas) else N)) for i, f in enumerate(filas)]
    (a_prompt / "subtitulos_es.srt").write_text(srt(sub, "es"), encoding="utf-8")
    (a_prompt / "subtitulos.srt").write_text(srt(sub, "texto"), encoding="utf-8")
    md = [f"# Línea de tiempo con la voz real — {V.TITULO_CORTO} ({N} f = {N / FPS:.2f} s)", "",
          "Hecha por `herramientas/linea_de_tiempo.py` con " + " y ".join(f"`{v}`" for v in VOCES) + " (una generación cada una; no se",
          f"regeneran). Cada línea al {TEMPO * 100:.0f} % (`atempo={TEMPO:.2f}`), pausas internas cerradas, respiro de "
          f"{G} f entre líneas. **Ninguna persona ha escuchado el audio.**", "",
          "| Línea | Quién | f inicio | f fin | s inicio | Dura (f) | Texto | Subtítulo |", "|---|---|---|---|---|---|---|---|"]
    md += [f"| {f['id']} | {f['quien']} | {f['f0']} | {f['f1']} | {f['f0'] / FPS:.2f} | {f['dura_f']} | {f['texto']} | {f['es']} |" for f in filas]
    md += ["", "## Contactos y momentos (fotogramas)", "", "| Clave | f | s |", "|---|---|---|"]
    md += [f"| {k} | {v} | {v / FPS:.2f} |" for k, v in sorted(K.items(), key=lambda kv: kv[1])]
    md += ["", "## Decisiones del equipo (con su porqué)", ""] + V.decisiones(filas, K, N, FPS)
    (a_audio / "linea_de_tiempo.md").write_text("\n".join(md), encoding="utf-8")
    print(f"N = {N} f ({N / FPS:.2f} s)")
    for f in filas:
        print(f"  {f['id']:4s} {f['quien']} f{f['f0']}-f{f['f1']}  {f['tramos_f']}")
    print({k: v for k, v in sorted(K.items(), key=lambda kv: kv[1])})


if __name__ == "__main__":
    main()
