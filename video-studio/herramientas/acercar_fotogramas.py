#!/usr/bin/env python3
"""Abre un tramo ya pintado en un plano más cerrado y después abre hasta el cuadro entero, sin repintar. Gratis.

Sirve para una unión en que la cámara o la regla saltan: el primer segundo se ve de cerca (la regla queda afuera) y al abrir ya
se lee el número que toca. Deja una carpeta nueva con los mismos nombres, lista para `armar_tramo.py`; la original no se toca.

  python herramientas/acercar_fotogramas.py <carpeta del render> <carpeta nueva> <x> <y> <ancho> [quieto=30] [abre=15]

x, y, ancho: el recorte en píxeles del fotograma pintado (el alto sale solo, con la misma proporción). Un recorte de menos de
1200 de 1920 amplía más de 1,6 veces: mirar que no se vea borroso.
"""
import os, shutil, sys
from pathlib import Path
from PIL import Image, ImageFilter


def main():
    de, a = Path(sys.argv[1]), Path(sys.argv[2]); x, y, w = map(float, sys.argv[3:6]); q, ab = (int(v) for v in (sys.argv[6:8] + ["30", "15"][len(sys.argv[6:8]):]))
    shutil.rmtree(a, ignore_errors=True); (a / "fotogramas").mkdir(parents=True); shutil.copy(de / "eventos.json", a)
    for k, p in enumerate(sorted((de / "fotogramas").glob("f_*.jpg"))):
        d = a / "fotogramas" / p.name; u = min(1, max(0, (k - q + 1) / (ab + 1))); u = u * u * (3 - 2 * u)
        if u >= 1: os.link(p, d); continue
        im = Image.open(p).convert("RGB"); W, H = im.size; cw = w + (W - w) * u; cx, cy = x * (1 - u), y * (1 - u); z = W / cw
        im.resize((W, H), Image.LANCZOS, box=(cx, cy, min(W, cx + cw), min(H, cy + cw * H / W))).filter(ImageFilter.UnsharpMask(1.2, int(90 * (z - 1)), 2)).save(d, quality=95)


if __name__ == "__main__":
    main()
