#!/usr/bin/env python3
"""Mueve la cámara sobre un tramo YA pintado, antes de subtítulos (que no se corren ni se ablandan). Sin repintar. Gratis.

  python herramientas/camara_de_edicion.py <plan.json> <tramo> <carpeta del render> <carpeta nueva>

plan.json: {"tramos": {"05": {"desfase": 975, "movs": [{"de": 1075, "a": 1090, "marco": [cx, cy, ancho] | null, "motivo": "…"}],
"encadenado": {"corte": 177, "antes": 4, "despues": 4}}}}. Los fotogramas son de la pieza; desfase = fotograma de la pieza del 0
del render. marco null = cuadro entero. Todo movimiento lleva su motivo (lo que nombra la voz o lo que pasa): sin motivo no corre.
El encadenado funde un corte que salta de luz. La carpeta original no se toca. Después se vuelve a medir (`movimiento.json` es nuevo)."""
import json, os, shutil, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from PIL import Image, ImageFilter


def marco_en(movs, f, W):
    """(cx, cy, ancho) en el fotograma f; None = cuadro entero."""
    lleno = (W / 2, W * 9 / 32, W); act = lleno
    for m in movs:
        meta = tuple(m["marco"]) if m["marco"] else lleno
        if f >= m["a"]: act = meta; continue
        if f > m["de"]:
            u = (f - m["de"]) / (m["a"] - m["de"]); u = u * u * (3 - 2 * u); act = tuple(p + (q - p) * u for p, q in zip(act, meta))
        break
    return None if act == lleno else act


def uno(x):
    p, d, marco, mezcla = x; im = Image.open(p).convert("RGB"); W, H = im.size
    if mezcla: im = Image.blend(im, Image.open(mezcla[0]).convert("RGB"), mezcla[1])
    if marco:
        cx, cy, w = marco; h = w * H / W; x0 = min(max(cx - w / 2, 0), W - w); y0 = min(max(cy - h / 2, 0), H - h)
        im = im.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + w, y0 + h)).filter(ImageFilter.UnsharpMask(1.2, int(90 * (W / w - 1)), 2))
    im.save(d, quality=95)


def main():
    plan = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))["tramos"][sys.argv[2]]; de, a = Path(sys.argv[3]), Path(sys.argv[4])
    movs = sorted(plan["movs"], key=lambda m: m["de"])
    if any(not m.get("motivo") for m in movs): raise SystemExit("NO PASA: hay un movimiento de cámara sin motivo")
    if any(q["de"] < p["a"] for p, q in zip(movs, movs[1:])): raise SystemExit("NO PASA: dos movimientos de cámara se pisan")
    shutil.rmtree(a, ignore_errors=True); (a / "fotogramas").mkdir(parents=True)
    for j in de.glob("*.json"):
        if j.name not in ("movimiento.json", "control_previo.json"): shutil.copy(j, a)
    off, enc, T = plan["desfase"], plan.get("encadenado"), []
    nom = lambda f: de / "fotogramas" / f"f_{f - off:04d}.jpg"
    for p in sorted((de / "fotogramas").glob("f_*.jpg")):
        f = int(p.stem[2:]) + off; d = a / "fotogramas" / p.name; mz = None
        with Image.open(p) as im: mk = marco_en(movs, f, im.size[0])
        if enc and enc["corte"] - enc["antes"] <= f < enc["corte"] + enc["despues"]:
            u = (f - enc["corte"] + enc["antes"] + 1) / (enc["antes"] + enc["despues"] + 1); u = u * u * (3 - 2 * u)          # entra de a poco: si no, lo claro asoma de golpe
            mz = (nom(enc["corte"]), u) if f < enc["corte"] else (nom(enc["corte"] - 1), 1 - u)
        if mk or mz: T.append((p, d, mk, mz))
        else: os.link(p, d)
    with ProcessPoolExecutor(max_workers=3) as ex: list(ex.map(uno, T, chunksize=8))
    print(f"CÁMARA {sys.argv[2]}: {len(T)} fotogramas movidos, {len(movs)} movimientos")


if __name__ == "__main__": main()
