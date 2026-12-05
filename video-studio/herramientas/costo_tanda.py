#!/usr/bin/env python3
"""Resume video-studio/costos/registro.csv: costo por video, por oficio y por fase, y la partida más cara.

Uso:  python video-studio/herramientas/costo_tanda.py [--tanda NN] [--base TIN-EN-S-005]
Método: MOTOR_DE_CONTENIDO.md, sección 9c. Una celda vacía significa «sin medir», no cero.
"""
import argparse
import csv
import collections
import pathlib
import sys

RUTA = pathlib.Path(__file__).resolve().parent.parent / "costos" / "registro.csv"
CAMPOS = ("tokens", "creditos", "minutos", "pasadas")


def num(x):
    x = (x or "").strip()
    return float(x) if x else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tanda")
    ap.add_argument("--base", default="TIN-EN-S-005", help="video contra el que se compara")
    a = ap.parse_args()
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    filas = list(csv.DictReader(RUTA.open(encoding="utf-8")))
    por_video = collections.defaultdict(lambda: {c: 0.0 for c in CAMPOS})
    sin_medir = collections.defaultdict(set)
    partidas = []
    for f in filas:
        v = f["video"]
        for c in CAMPOS:
            n = num(f[c])
            if n is None:
                if c in ("tokens", "minutos"):
                    sin_medir[v].add(f"{f['oficio']}/{f['fase']}: {c}")
            else:
                por_video[v][c] += n
        if num(f["tokens"]):
            partidas.append((num(f["tokens"]), f["tanda"], v, f["oficio"], f["fase"]))
    base = por_video.get(a.base)
    print("Video | tanda | tokens | créditos | minutos | pasadas | tokens frente a la base")
    tandas = {f["video"]: f["tanda"] for f in filas}
    for v, t in sorted(por_video.items()):
        if a.tanda and tandas[v] != a.tanda:
            continue
        rel = ""
        if base and base["tokens"] and t["tokens"]:
            rel = f"{100 * t['tokens'] / base['tokens']:.0f} %"
        print(f"{v} | {tandas[v]} | {t['tokens']:,.0f} | {t['creditos']:.1f} | {t['minutos']:.0f} | {t['pasadas']:.0f} | {rel}")
    sel = [p for p in partidas if not a.tanda or p[1] == a.tanda]
    print("\nLas tres partidas más caras en tokens (la primera es la que se ataca en la tanda siguiente):")
    for tok, _, v, o, fa in sorted(sel, reverse=True)[:3]:
        print(f"  {tok:,.0f} · {v} · {o} · {fa}")
    faltan = {v: s for v, s in sin_medir.items() if not a.tanda or tandas[v] == a.tanda}
    if faltan:
        print("\nSin medir (hay que anotarlo; sin medida no se puede abaratar):")
        for v, s in sorted(faltan.items()):
            print(f"  {v}: {len(s)} renglones sin tokens o sin minutos")


if __name__ == "__main__":
    main()
