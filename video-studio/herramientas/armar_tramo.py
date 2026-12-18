#!/usr/bin/env python3
"""Arma la prueba de UN tramo ya pintado: subtítulos quemados, la voz de la toma en su sitio y el sonido que nace de las marcas.

Para producir por partes sin mostrar nada a medias (dueño: las pruebas llevan todo; 2026-12-14: también el sonido). 0 créditos.
Lee del proyecto `05_audio/toma_voz.wav`, `tiempos_de_toma.json` (dónde está cada línea en la toma), `tiempos_para_acciones.json`
(en qué fotograma de la pieza va cada línea) y `02_prompt/subtitulos_es.txt` («NN · texto»).

  python herramientas/armar_tramo.py <proyecto> <carpeta del render> <f0 del tramo en la pieza> <salida.mp4> [--subtitulo x,y]

`--subtitulo x,y`: centro y borde de arriba del subtítulo, en píxeles, cuando abajo cruza un dibujo (por defecto, centrado abajo).

La carpeta del render trae `fotogramas/f_NNNN.jpg` (numerados desde 0 dentro del tramo) y `eventos.json`.
"""
import json, re, subprocess, sys, textwrap, wave
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import nivelar_voz as NV
import sonidos_de_accion as SA

FPS, SR = 30, 48000


def parejos(t, tope=52):
    """Renglones de largo parecido: el ancho más chico que no suma renglones (así no queda una palabra suelta al final)."""
    n = len(textwrap.wrap(t, tope))
    return "\n".join(next(w for w in (textwrap.wrap(t, a) for a in range(10, tope + 1)) if len(w) <= n))


def pantallas(t, f0, f1):
    """Un subtítulo que no cabe en dos renglones se parte en pantallas seguidas donde termina una oración, sin cambiar palabras;
    cada pantalla dura lo que le toca por su largo (Motor, 2026-12-17: tres renglones de una vez son demasiado en un teléfono)."""
    if len(parejos(t).splitlines()) <= 2: return [(f0, f1, t)]
    o = [x for x in re.split(r"(?<=[.!?…])\s+", t) if x]; P = []
    for x in o:
        if P and len(parejos(P[-1] + " " + x).splitlines()) <= 2: P[-1] += " " + x
        else: P.append(x)
    if len(P) == 1: return [(f0, f1, t)]
    L = sum(len(x) for x in P); r, a = [], f0
    for i, x in enumerate(P):
        b = f1 if i == len(P) - 1 else a + round((f1 - f0) * len(x) / L); r.append((a, b, x)); a = b + 1
    return r


def main():
    proy = Path(sys.argv[1]) if Path(sys.argv[1]).is_dir() else AQUI.parent / "proyectos" / sys.argv[1]
    car, f0, sal = Path(sys.argv[2]), int(sys.argv[3]), Path(sys.argv[4])
    pos = [int(v) for v in sys.argv[sys.argv.index("--subtitulo") + 1].split(",")] if "--subtitulo" in sys.argv else None
    fotos = sorted((car / "fotogramas").glob("f_*.jpg")); n = len(fotos)
    toma = {l["n"]: l for l in json.loads((proy / "05_audio/tiempos_de_toma.json").read_text(encoding="utf-8"))["lineas"]}
    pieza = [l for l in json.loads((proy / "05_audio/tiempos_para_acciones.json").read_text(encoding="utf-8"))["lineas"] if l["f1"] > f0 and l["f0"] < f0 + n]
    sub = {int(x.split("·", 1)[0]): x.split("·", 1)[1].strip() for x in (proy / "02_prompt/subtitulos_es.txt").read_text(encoding="utf-8").splitlines() if "·" in x}
    # 1) subtítulos quemados (dos renglones como mucho; raya de diálogo cuando habla el segundo)
    F = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 40); (car / "sub").mkdir(exist_ok=True)
    for p in fotos:
        k = int(p.stem[2:]) + f0; im = Image.open(p).convert("RGB"); l = next((x for x in pieza if x["f0"] <= k <= x["f1"]), None)
        if l:
            t = parejos(next(x for a, b, x in pantallas(sub[l["n"]], l["f0"], l["f1"]) if a <= k <= b)); d = ImageDraw.Draw(im); W, H = im.size
            b = d.multiline_textbbox((0, 0), t, font=F, align="center", spacing=8)
            an = b[2] - b[0]; d.multiline_text((pos[0] - an // 2, pos[1]) if pos else ((W - an) // 2, H - (b[3] - b[1]) - 70), t, font=F, fill=(255, 255, 255), align="center", spacing=8, stroke_width=4, stroke_fill=(10, 14, 22))
        im.save(car / "sub" / p.name, quality=93)
    # 2) la voz: cada línea de la toma, en el fotograma que le toca dentro del tramo
    with wave.open(str(proy / "05_audio/toma_voz.wav")) as w:
        sr0, ch = w.getframerate(), w.getnchannels(); x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(float) / 32768
    x = x.reshape(-1, ch).mean(axis=1)
    if sr0 != SR: x = np.interp(np.arange(int(len(x) * SR / sr0)) * sr0 / SR, np.arange(len(x)), x)
    x = NV.lista(x, SR)          # un susurro no obliga a subir el volumen (dueño, 2026-12-16)
    voz = np.zeros(int(n / FPS * SR))
    for l in pieza:
        a, b = int(toma[l["n"]]["t0"] * SR), int(toma[l["n"]]["t1"] * SR); i = int((l["f0"] - f0) / FPS * SR); s = x[a:b][:max(0, len(voz) - i)]
        if i >= 0: voz[i:i + len(s)] += s
    # 3) el sonido que nace de las marcas; una marca obligada sin sonido no pasa
    m = json.loads((car / "eventos.json").read_text(encoding="utf-8")).get("medidas", {}).get("marcas", [])
    ev = SA.eventos_de_marcas(m)
    if SA.faltan(m, ev): raise SystemExit(f"NO PASA: marcas sin sonido: {[q['nombre'] for q in SA.faltan(m, ev)]}")
    fx = SA.pista(ev, n, SR); k = int(0.06 * SR); e = np.convolve(np.abs(voz), np.ones(k) / k, mode="same")
    mez = np.clip(voz + fx * (1 - 0.5 * np.clip(e / 0.05, 0, 1)), -0.98, 0.98)
    wv = car / "mezcla.wav"
    with wave.open(str(wv), "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mez * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-r", str(FPS), "-i", str(car / "sub" / "f_%04d.jpg"), "-i", str(wv), "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", str(sal)], check=True)
    print(json.dumps({"fotogramas": n, "lineas": [l["n"] for l in pieza], "sonidos": [(q["cuadro"], q["nombre"]) for q in ev], "salida": str(sal)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
