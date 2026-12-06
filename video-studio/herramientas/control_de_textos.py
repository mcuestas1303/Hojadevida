#!/usr/bin/env python3
"""Control automático: ninguna tarjeta de datos ni subtítulo tapa a un personaje. Común a todos los videos.

Cruza las cajas que pondrá `componer_canal.py` (tarjetas de `datos()` y el panel de cada subtítulo, según
05_audio/linea_de_tiempo.json) con las pistas del motor (`pistas.json`: cabeza, manos y pies de cada personaje en píxeles).
Se corre en seco, antes del render largo. Gratis.

Uso: python herramientas/control_de_textos.py <proyecto> <carpeta del motor con pistas.json>
"""
import json
import sys
from pathlib import Path

carpeta = Path(sys.argv[2])
sys.argv = [sys.argv[0], sys.argv[1], str(carpeta / "fotogramas")]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import componer_canal as cc  # noqa: E402

pistas = json.loads((carpeta / "pistas.json").read_text(encoding="utf-8"))
pistas = pistas["pistas"] if isinstance(pistas, dict) else pistas
MARGEN = 12


def cajas(f):
    out = []
    for f0, f1, y, rens, nombre in cc.DATOS:
        if f0 <= f < f1:
            img, m, _ = cc.bloque(rens(f) if callable(rens) else rens)
            out.append(("tarjeta " + nombre, (cc.X0 - 30, y - 16, cc.X0 + img.width - 2 * m + 37, y + img.height - 2 * m + 25)))
    if cc.FIRMA_EN_MOTOR and cc.PORTADA_F[0] <= f < cc.PORTADA_F[1]:
        img, m, _ = cc.bloque(cc.PORTADA_TXT, 3)
        out.append(("portada", (cc.X0 - 30, cc.PORTADA_Y - 16, cc.X0 + img.width - 2 * m + 37, cc.PORTADA_Y + img.height - 2 * m + 25)))
    ls = cc.TL["lineas"]
    for i, l in enumerate(ls):
        sig = ls[i + 1]["f0"] if i + 1 < len(ls) else cc.N
        a, b = max(l.get("sub_f0", l["f0"]), cc.SUB_DESDE), min(l.get("sub_f1", l["f1"] + 4), cc.K["cierre"], sig)
        if a <= f < b:
            img = cc.panel_subtitulo(l["es"]); x, y = cc.lugar_subtitulo(img)
            out.append(("subtítulo " + l["id"], (x, y, x + img.width, y + img.height)))
    return out


malos = {}
for p in pistas:
    cs = cajas(p["f"])
    if not cs:
        continue
    for q in ("tin", "tan", "duda"):
        d = p.get(q)
        if not d or not d.get("v"):
            continue
        r = d["r"]; puntos = [(d["c"], r)] + [(d[k], 0.3 * r) for k in ("m", "mb", "pie", "pa", "k") if k in d]
        for nombre, (x0, y0, x1, y1) in cs:
            if any(x0 - rr - MARGEN < x < x1 + rr + MARGEN and y0 - rr - MARGEN < y < y1 + rr + MARGEN for (x, y), rr in puntos):
                malos.setdefault(f"{nombre} / {q}", []).append(p["f"])
ok = not malos
print(("PASA" if ok else "NO PASA") + " · ninguna tarjeta ni subtítulo tapa a un personaje" + ("" if ok else ": " + "; ".join(f"{k} en f{min(v)}–f{max(v)} ({len(v)} f)" for k, v in malos.items())))
sys.exit(0 if ok else 1)
