"""Arranque de TIN-EN-L-002: pone los fotogramas sin la hoja en blanco y la portada de adentro «Would You / Survive Hades?».
La portada va en el cielo, del fotograma 0 al 98, lejos de las caras, del lápiz y del subtítulo. Gratis.
Uso: python portada_de_adentro.py <fotogramas sin hoja> <fotogramas subtitulados> <salida.mp4>"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parents[3]
N, NUEVOS, SUB_F0, FIN = 110, 18, 14, 98          # fotogramas del trozo · los que se cambian · primer subtítulo · fin de la portada
TINTA, CREMA, FUEGO = (20, 14, 22), (255, 246, 226), (255, 196, 48)


def portada():
    c = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    ruta = str(RAIZ / "herramientas/fuentes/InterDisplay-Medium.otf")
    for s, tam, y, col in (("Would You", 84, 84, CREMA), ("Survive Hades?", 118, 196, FUEGO)):
        f = ImageFont.truetype(ruta, tam)
        for ancho, tinta in ((13, TINTA), (3, col)):
            d.text((800, y), s, font=f, anchor="mm", fill=col, stroke_width=ancho, stroke_fill=tinta)
    print("caja de la portada", c.getbbox())
    return c


def main():
    nuevos, viejos, sal = (Path(a) for a in sys.argv[1:4])
    tmp = Path(tempfile.mkdtemp())
    t = portada()
    for k in range(N):
        im = Image.open(viejos / f"f_{k:04d}.jpg").convert("RGB")
        if k < NUEVOS:
            n = Image.open(nuevos / f"f_{k:04d}.jpg").convert("RGB")
            if k >= SUB_F0:          # el subtítulo ya grabado se conserva: muro igual en los dos
                caja = (420, 915, 1280, 1080)
                n.paste(im.crop(caja), caja[:2])
            im = n
        op = min(1, (FIN - k) / 5)
        if op > 0:
            c = t.copy()
            c.putalpha(t.getchannel("A").point(lambda v: int(v * op)))
            im.paste(c, (0, 0), c)
        im.save(tmp / f"f_{k:04d}.png", compress_level=1)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-r", "30", "-i", str(tmp / "f_%04d.png"), "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p", str(sal)], check=True)
    shutil.rmtree(tmp)


main()
